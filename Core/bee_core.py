#!/usr/bin/env 
import os
import sys
import subprocess
import time
import signal
import tempfile
import textwrap
import shutil
from bee_chroma import BeeChroma
from bee_engine import BeeEngine

# WARNA
YELLOW  = "\033[93m"
RESET   = "\033[0m"
WHITE   = "\033[97m"
BOLD    = "\033[1m"
CYAN    = "\033[96m"
CLEAR   = "\033[2J\033[H"
CLEAR_L = "\033[K"

# PATH 
BEE_BASE     = os.path.expanduser("~/Bee")
KB_PATH      = os.path.join(BEE_BASE, "KB")
SESSION_FILE = "/tmp/bee_session.tmp"
BEE_SEARCH   = os.path.join(BEE_BASE, "Core/bee_search.py")
BEE_SYNC     = os.path.join(BEE_BASE, "Core/bee_sync.sh")

brain = BeeChroma()
engine = BeeEngine(api_key=os.getenv("GROQ_API_KEY"))

for folder in ["parameter", "payload", "script", "pengertian"]:
    os.makedirs(os.path.join(KB_PATH, folder), exist_ok=True)


# COMMAND DETECTION

def _cmd_exists(cmd):
    try:
        return subprocess.run(
            ["which", cmd],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        ).returncode == 0
    except:
        return False

def _run_shell(cmd):
    try:
        # Menggunakan stderr=subprocess.PIPE supaya error bisa dibaca AI
        process = subprocess.Popen(
            cmd, shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )        
        stdout_output, stderr_output = process.communicate()
        if stdout_output:
            sys.stdout.write(stdout_output)
            sys.stdout.flush()
        if stderr_output:
            print(f"{YELLOW}\n[Bee Error Detect]:\n{stderr_output}{RESET}")
            return stderr_output             
        return None
    except Exception as e:
        print(f"{YELLOW}[Bee]: Gagal eksekusi — {e}{RESET}")
        return str(e)

def handle_command(user_input):
    parts = user_input.strip().split()
    if not parts:
        return False
    first = parts[0].lower()

    # cd
    if first == "cd":
        target = parts[1] if len(parts) > 1 else os.path.expanduser("~")
        try:
            os.chdir(os.path.expanduser(target))
        except FileNotFoundError:
            print(f"{YELLOW}[Bee]: Direktori '{target}' tidak ditemukan.{RESET}")
        except PermissionError:
            print(f"{YELLOW}[Bee]: Tidak punya izin akses '{target}'.{RESET}")
        return True

    # clear
    if first in ["cls", "clear"]:
        os.system('clear')
        curr_path = os.getcwd().replace(os.path.expanduser("~"), "~")
        print(f"{BOLD}{YELLOW}Bee: Ayo berikan sebuah perintah") 
        return True

    # binary 
    if _cmd_exists(first):
        _run_shell(user_input)
        return True


# SLOW PRINT

_interrupt_print = False

def _sigint_handler(sig, frame):
    global _interrupt_print
    _interrupt_print = True

def slow_print(text, delay=0.005):
    global _interrupt_print
    _interrupt_print = False

    # bersih kata kata hasil 
    columns, _ = shutil.get_terminal_size(fallback=(80, 20))
    wrapped_text = textwrap.fill(text, width=columns - 4)

    old = signal.signal(signal.SIGINT, _sigint_handler)
    
    try:
        sys.stdout.write(RESET)         
        for char in text:
            if _interrupt_print:
                break
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
            
        sys.stdout.write("\n")
        sys.stdout.flush()

    finally:
        signal.signal(signal.SIGINT, old)
        _interrupt_print = False

# STATUS LINE

def status(msg):
    sys.stdout.write(f"\r{CLEAR_L}{YELLOW}[Bee]: {msg}{RESET}")
    sys.stdout.flush()

def clear_status():
    sys.stdout.write(f"\r{CLEAR_L}")
    sys.stdout.flush()

# MEMORY

def read_mem(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except:
        return ""

def read_document(fpath):
    try:
        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            filtered = [l for l in lines if "kuota" not in l.lower() and "pengulangan" not in l.lower()]
            return "".join(filtered[:50]) 
    except:
        return ""
def get_directory_context():
    try:
        files = os.listdir('.')[:10]
        structure = "\n".join(files)
        return f"\nBee Context (Current Dir): \n{structure}\n"
    except:
        return ""

def save_session(q, a):
    try:
        with open(SESSION_FILE, "a", encoding="utf-8") as f:
            f.write(f"Q: {q}\nA: {a[:200]}\n")
        with open(SESSION_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
        with open(SESSION_FILE, "w", encoding="utf-8") as f:
            f.writelines(lines[-20:])
    except:
        pass

def sync_kb(keyword, content, sub_folder):
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                         suffix=".bee", delete=False) as tmp:
            tmp.write(content)
            tmp_path = tmp.name
        subprocess.run(
            ["zsh", BEE_SYNC, keyword, tmp_path, sub_folder],
            capture_output=True
        )
    except:
        pass

# KEYWORD EXTRACTOR

_SKIP_KEYWORDS = {
    "ls","cd","rm","mkdir","rmdir","pwd","cat","cp","mv","touch",
    "a","an","the","dan","ke","di","ada","ini","itu","apa",
    "ya","ok","oke","yuk","gw","gue","lu","loe","help","info","test",
}
MIN_KW_LEN = 4

def extract_keyword(user_input):
    clean = user_input.lower()
    sub_folder = "pengertian"
    if any(x in clean for x in ["parameter","opsi","flag","command"]):
        sub_folder = "parameter"
    elif any(x in clean for x in ["payload","exploit","attack","bypass","inject","sniff","vuln","remote"]):
        sub_folder = "payload"
    elif any(x in clean for x in ["script","kode","code","py","sh","tool","php","program"]):
        sub_folder = "script"

    stop_words = [
        "cari","buatkan","jelaskan","apa itu","berikan",
        "tampilkan","kasih","lihat","tunjukkan","daftar",
    ]
    keyword = clean
    for w in stop_words:
        keyword = keyword.replace(w, "").strip()

    cat_words = ["parameter","opsi","flag","command","payload","exploit",
                 "script","kode","code","scan"]
    file_keyword = keyword
    for w in cat_words:
        file_keyword = file_keyword.replace(w, "").strip()

    return keyword or clean, file_keyword or clean, sub_folder

def _valid_keyword(kw):
    k = kw.strip().lower()
    return len(k) >= MIN_KW_LEN and k not in _SKIP_KEYWORDS

# KB SEARCH

def search_kb(file_keyword, sub_folder):
    if not _valid_keyword(file_keyword):
        return ""

    local_data = ""

    try:
        res = subprocess.check_output(
            f"find {KB_PATH}/{sub_folder} -type f -iname '*{file_keyword}*' 2>/dev/null | head -n 3",
            shell=True, text=True
        ).strip()
        if res:
            print(f"{YELLOW}[Bee]: Menarik data dari database lokal...{RESET}")
            for fpath in res.splitlines():
                fname = os.path.basename(fpath)
                print(f"{YELLOW}[{fname}]{RESET}")
                local_data += f"\n[source: {fname}]\n{read_document(fpath)}"
    except:
        pass

    try:
        matches = subprocess.check_output(
            f"grep -ril '{file_keyword}' {KB_PATH} 2>/dev/null | head -n 3",
            shell=True, text=True
        ).strip()
        if matches:
            print(f"{YELLOW}[Bee]: Menemukan referensi terkait...{RESET}")
            for fpath in matches.splitlines():
                fname = os.path.basename(fpath)
                if fname not in local_data:
                    local_data += f"\n[REF: {fname}]\n{read_document(fpath)}"
    except:
        pass

    return local_data


# MAIN

def main():
    os.system('clear')
    print(f"{BOLD}{YELLOW}Bee: Ada yang bisa di bantu?")

    global_mem = read_mem(os.path.join(BEE_BASE, "BEE.md"))
    local_mem  = read_mem(os.path.join(BEE_BASE, "BEE.local"))

    while True:
        try:
            path = os.getcwd().replace(os.path.expanduser("~"), "~")
            user_input = input(f"{CYAN}{path}{RESET} {BOLD}{WHITE}›{RESET} ").strip()
        except KeyboardInterrupt:
            sys.stdout.write(f"\r{CLEAR_L}")
            print(f"{YELLOW}[Bee]: Gunakan 'exit' untuk keluar.{RESET}")
            continue
        except EOFError:
            break

        if not user_input:
            continue

        if user_input.lower() in ["exit", "quit", "keluar"]:
            os.system('clear')
            print("Sudah kembali.")
            break

        # 0. Command / trigger eksplisit
        if handle_command(user_input):
            continue

        # 0.1. Ambil Memori Semantik (ChromaDB)
        status("Bee sedang membongkar memori semantik...")
        konteks_memori, chroma_found = brain.retrieve_context(user_input)

        # 0.2. Jalankan Engine (Groq + Konteks)
        status("Bee sedang merangkai jawaban...")
        if chroma_found:
           res = engine.generate_response(user_input, konteks_memori)
        else:
            res = engine.generate_response(user_input, "Tidak ada memori semantik.")

        # 0.3. Filter
        if res:
            res_str = str(res)
 
            if "skip" in res_str.lower():
                if chroma_found:
                    clear_status()
                    keyword, file_keyword, sub_folder = extract_keyword(user_input)
                    print(f"{YELLOW}[Bee]: Ditemukan di memori semantik!{RESET}")
                    slow_print(f"{YELLOW}{konteks_memori}{RESET}")
                    save_session(user_input, konteks_memori)
                    sync_kb(keyword, konteks_memori, sub_folder)
                    continue
                else:
                   clear_status()
                   keyword, file_keyword, sub_folder = extract_keyword(user_input)
                   local_data = search_kb(file_keyword, sub_folder)
                   if local_data:
                       print(f"{YELLOW}[Bee]: Ketemu di database lokal via Fallback!{RESET}")
                       slow_print(f"{YELLOW}{local_data}{RESET}")
                       save_session(user_input, local_data)
                       continue
            else:
               clear_status()
               slow_print(f"{YELLOW}{res_str}{RESET}")
               save_session(user_input, res_str)
               keyword, file_keyword, sub_folder = extract_keyword(user_input)
               sync_kb(keyword, res_str, sub_folder)
               continue

        clear_status()
        keyword, file_keyword, sub_folder = extract_keyword(user_input)
        session_mem = read_mem(SESSION_FILE)

        # 1. KB lokal
        local_data = search_kb(file_keyword, sub_folder)
        if local_data:
            print(f"{YELLOW}[Bee]: Ketemu di database lokal!{RESET}")
            slow_print(f"{YELLOW}{local_data}{RESET}")
            save_session(user_input, local_data)
            continue

        # 2. Web search
        status("Menelusuri internet...")
        web_data = ""
        try:
            proc = subprocess.run(
                ["python3", "-u", BEE_SEARCH, user_input],
                text=True, capture_output=True, timeout=30
            )
            web_data = proc.stdout.strip()
        except:
            pass
        clear_status()

        if web_data and "ERROR_" not in web_data:
            print(f"{YELLOW}[Bee]: Analisa Web selesai!{RESET}")
            slow_print(f"{YELLOW}{web_data}{RESET}")
            save_session(user_input, web_data)
            sync_kb(keyword, web_data, sub_folder)
            continue

        # 3. Local AI
        status("Local AI Engine...")
        dir_context = get_directory_context()
        prompt_ai = f"""USER: Snowman
CONTEXT: {dir_context}
HISTORY: {session_mem}
GLOBAL: {global_mem}
OBJ: {user_input}
TUGAS: Gunakan CONTEXT untuk melihat file yang ada. 
Jika ada error atau instruksi jalankan project, sesuaikan dengan file di CONTEXT (misal: Java/Kotlin).
Berikan perintah dalam <bash>perintah</bash>."""

        try:
            ai_res = subprocess.check_output(
                ["ollama", "run", "Local Host Anda", prompt_ai],
                text=True, timeout=120
            ).strip()
            
            clear_status()
            if ai_res:
                slow_print(f"\n{YELLOW}{ai_res}{RESET}\n")
                save_session(user_input, ai_res)
                sync_kb(keyword, ai_res, sub_folder)

                if "<bash>" in ai_res:
                    cmd = ai_res.split("<bash>")[1].split("</bash>")[0].strip()
                    print(f"{YELLOW}[!] Command terdeteksi: {cmd}{RESET}")
                    confirm = input(f"{YELLOW}[Bee]: Jalankan? (y/n): {RESET}").strip().lower()
                    if confirm in ["y", "ya", "yes"]:
                        error_out = _run_shell(cmd)
                        if error_out:
                            print(f"{YELLOW}\n[Bee]: Deteksi kegagalan. Mau Bee carikan solusinya? (y/n){RESET}")
                            if input(" › ").lower() in ["y", "ya"]:
                                pass
        except Exception as e:
            clear_status()
            print(f"{YELLOW}[Bee]: AI gagal merespon — {e}{RESET}")

if __name__ == "__main__":
    main()
