#!/usr/bin/env 
import os
import sys
from bee_chroma import BeeChroma

YELLOW  = "\033[93m"
RESET   = "\033[0m"
GREEN   = "\033[92m"
BOLD    = "\033[1m"

def main():
    kb_base = os.path.expanduser("~/Bee/KB")
    if not os.path.exists(kb_base):
        print(f"{YELLOW}[Bee Ingest]: Folder KB di {kb_base} tidak ditemukan!{RESET}")
        return

    print(f"{BOLD}{YELLOW}[Bee Ingest]: Menginisialisasi Otak Vektor (ChromaDB)...{RESET}")
    brain = BeeChroma()
    
    folders = ["parameter", "payload", "script", "pengertian"]
    total_ingested = 0

    print(f"{YELLOW}[Bee Ingest]: Memulai scanning file di folder KB...{RESET}")
    print("-" * 50)

    for folder in folders:
        folder_path = os.path.join(kb_base, folder)
        if not os.path.exists(folder_path):
            continue

        print(f"\n{BOLD}[Kategori: {folder.upper()}]{RESET}")
        files = [f for f in os.listdir(folder_path) if f.endswith(".md")]
        
        if not files:
            print("  (Tidak ada file .md)")
            continue

        for file_name in files:
            file_path = os.path.join(folder_path, file_name)
            print(f" -> Memproses: {file_name} ... ", end="", flush=True)
            
            success = brain.ingest_document(file_path)
            
            if success:
                print(f"{YELLOW}SUKSES{RESET}")
                total_ingested += 1
            else:
                print(f"{YELLOW}GAGAL{RESET}")

    print("-" * 50)
    print(f"{BOLD}{YELLOW}Bee: Selesai! {total_ingested} dokumen berhasil dimasukkan ke ChromaDB.{RESET}\n")

if __name__ == "__main__":
    main()
