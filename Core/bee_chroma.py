import os
import sys
import io

os.environ['TQDM_DISABLE'] = '1'

old_stderr = sys.stderr
sys.stderr = io.StringIO()

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

sys.stderr = old_stderr

class BeeChroma:
    def __init__(self):
        self.base_path = os.path.expanduser("~/Bee")
        self.db_path = os.path.join(self.base_path, "DB/Chroma")

        # load model embedding
        self.embed_model = HuggingFaceEmbeddings(
             model_name="all-MiniLM-L6-v2",
             model_kwargs={'device': 'cpu'},
             encode_kwargs={'normalize_embeddings': False}
        )

        # inisialisasi database
        self.db = Chroma(
             persist_directory=self.db_path,
             embedding_function=self.embed_model
        )
    def retrieve_context(self, query, k=7):
        try:
           query_lower = query.lower()
           kata_kunci = None
           target_keywords = [
    "xss", "csrf", "sqli", "sql_injection", "lfi", "rfi", "rce", "idor",
    "ssrf", "clickjacking", "open_redirect", "cors", "subdomain_takeover",
    "host_header", "prototype_pollution", "ssti", "crlf", "xxe", "bac",
    "broken_auth", "jwt", "oauth", "deserialization", "smuggling", "graphql",
    "race_condition", "mass_assignment", "insecure_deserialization",
    "path_traversal", "directory_traversal", "cmd_injection", "command_injection",
    "code_injection", "html_injection", "css_injection", "xpath_injection",
    "ldap_injection", "nosql_injection", "xml_injection", "template_injection",
    "file_inclusion", "file_upload", "file_upload_bypass", "unrestricted_upload",
    "buffer_overflow", "heap_overflow", "stack_overflow", "format_string",
    "use_after_free", "null_pointer", "integer_overflow", "type_confusion",
    "double_free", "dangling_pointer", "out_of_bounds", "memory_corruption",
    "cache_poisoning", "web_cache_deception", "dns_rebinding", "request_forgery",
    "open_redirect", "url_redirection", "session_fixation", "session_hijacking",
    "clickjacking", "ui_redressing", "tabnabbing", "reverse_tabnabbing",
    "dom_clobbering", "dom_xss", "reflected_xss", "stored_xss", "blind_xss",
    "self_xss", "mutation_xss", "universal_xss", "persistent_xss",
    "second_order_sqli", "blind_sqli", "time_based_sqli", "error_based_sqli",
    "union_sqli", "stacked_sqli", "out_of_band_sqli", "oob",
    "waf_bypass", "filter_bypass", "blacklist_bypass", "whitelist_bypass",
    "encoding_bypass", "unicode_bypass", "double_encoding", "null_byte",
    "insecure_direct_object", "broken_access_control", "privilege_escalation",
    "vertical_privilege_escalation", "horizontal_privilege_escalation",
    "authentication_bypass", "authorization_bypass", "2fa_bypass",
    "mfa_bypass", "captcha_bypass", "rate_limit_bypass", "token_forgery",
    "token_reuse", "token_leak", "api_key_leak", "secret_exposure",
    "sensitive_data_exposure", "information_disclosure", "verbose_error",
    "stack_trace", "debug_mode", "source_code_disclosure", "backup_file",
    "git_exposure", "svn_exposure", "ds_store", "env_file", "config_exposure",
    "credential_exposure", "hardcoded_credential", "default_credential",
    "weak_password", "password_reuse", "password_spray", "credential_stuffing",
    "account_takeover", "ato", "business_logic", "logic_flaw", "race_condition",
    "time_of_check", "toctou", "insecure_randomness", "predictable_token",
    "weak_crypto", "weak_cipher", "md5", "sha1", "ecb_mode",
    "padding_oracle", "bleichenbacher", "lucky13", "beast", "crime", "breach",
    "poodle", "heartbleed", "shellshock", "logjam", "drown", "robot",
    "ssltls", "ssl_stripping", "certificate_error", "hostname_mismatch",
    "mixed_content", "content_sniffing", "mime_sniffing", "clickjacking",
    "csp_bypass", "csp", "hsts_bypass", "hsts", "x_frame_options",
    "nmap", "masscan", "rustscan", "zmap", "unicornscan", "netdiscover",
    "arp_scan", "fping", "hping3", "p0f", "xprobe2", "nuclei", "dalfox",
    "nikto", "dirsearch", "gobuster", "ffuf", "feroxbuster", "wfuzz",
    "dirb", "subfinder", "assetfinder", "amass", "findomain", "dnsx",
    "httpx", "burpsuite", "burp", "wireshark", "tshark", "tcpdump",
    "ncat", "netcat", "socat", "hydra", "john", "hashcat", "medusa",
    "ncrack", "patator", "crowbar", "spray", "brutespray", "kerbrute",
    "theHarvester", "maltego", "recon_ng", "shodan", "censys", "fofa",
    "zoomeye", "waybackurls", "gau", "katana", "hakrawler", "gospider",
    "photon", "metagoofil", "spiderfoot", "datasploit", "sherlock",
    "maigret", "holehe", "social_mapper", "twint", "gitrob", "trufflehog",
    "gitleaks", "dnsrecon", "fierce", "dnsenum", "sublist3r", "massdns",
    "puredns", "shuffledns", "altdns", "gotator", "dnsgen", "whatweb",
    "wafw00f", "skipfish", "vega", "arachni", "w3af", "jaeles",
    "xsstrike", "kxss", "xsser", "commix", "tplmap", "ssrfmap",
    "corscanner", "smuggler", "crlfsuite", "openredirex", "sqlmap",
    "sqlninja", "jsql", "bbqsql", "ghauri", "dsss",
    "metasploit", "msfvenom", "msfconsole", "meterpreter", "armitage",
    "empire", "covenant", "havoc", "sliver", "brute_ratel", "pwncat",
    "villain", "cobalt_strike", "cobaltstrike", "cs_beacon", "stageless",
    "staged", "shellcode", "payload_generation", "listener", "handler",
    "stager", "dropper", "loader", "c2", "command_control",
    "beacon", "malleable_profile", "sleep_mask", "process_injection",
    "dll_injection", "reflective_dll", "process_hollowing", "atom_bombing",
    "process_doppelganging", "ghostwriting", "heaven_gate",
    "mimikatz", "lazagne", "procdump", "winpeas", "linpeas", "pspy",
    "bloodhound", "sharphound", "adrecon", "powerview", "seatbelt",
    "watson", "rubeus", "impacket", "crackmapexec", "cme", "nxc",
    "evil_winrm", "psexec", "wmiexec", "smbexec", "dcomexec",
    "atexec", "secretsdump", "dumpsam", "hashdump", "lsass_dump",
    "ntds_dit", "sam_dump", "credential_dump", "token_impersonation",
    "impersonation", "potato_attack", "juicy_potato", "rogue_potato",
    "sweet_potato", "god_potato", "printspoofer", "token_manipulation",
    "privesc", "privilege_escalation", "suid", "sgid", "sticky_bit",
    "sudo_abuse", "sudoers", "capabilities", "cron_abuse", "crontab",
    "writeable_path", "nfs_no_root_squash", "weak_service", "unquoted_service",
    "dll_hijacking", "dll_search_order", "always_install_elevated",
    "scheduled_task", "registry_autorun", "autologon", "dpapi",
    "lsass", "sam", "ntds", "lxd_escape", "docker_escape", "kernel_exploit",
    "dirty_cow", "dirty_pipe", "polkit", "pwnkit", "sudo_cve",
    "active_directory", "ad", "kerberos", "ntlm", "ldap", "gpo",
    "acl", "dacl", "sacl", "domain_controller", "dc", "forest",
    "trust", "kerberoasting", "asreproasting", "as_rep", "tgs",
    "tgt", "pass_the_hash", "pth", "pass_the_ticket", "ptt",
    "overpass_the_hash", "golden_ticket", "silver_ticket", "diamond_ticket",
    "sapphire_ticket", "dcsync", "zerologon", "printnightmare",
    "nopac", "petitpotam", "shadow_credentials", "msds_allowedtodelegateto",
    "constrained_delegation", "unconstrained_delegation", "resource_based",
    "rbcd", "laps", "gmsa", "acl_abuse", "writedacl", "genericwrite",
    "genericall", "forcechangepassword", "addmember", "dcshadow",
    "skeleton_key", "ssp", "wdigest", "credential_caching", "dpapi_domain",
    "adidnsdump", "pingcastle", "bloodhound_query", "cypher_query",
    "aircrack", "aircrack_ng", "airodump", "aireplay", "airmon",
    "wifite", "hcxdumptool", "hcxtools", "kismet", "wpa2", "wpa3",
    "wep", "pmkid", "handshake_capture", "deauth", "evil_twin",
    "karma_attack", "rogue_ap", "wifi_phishing", "krack", "dragonblood",
    "bettercap_wifi", "fern_wifi", "wifi_pineapple", "wardriving",
    "wps_attack", "pixie_dust", "reaver",
    "bettercap", "ettercap", "arpspoof", "mitmproxy", "responder",
    "inveigh", "mitm6", "evilginx", "evilginx2", "modlishka",
    "arp_poisoning", "dns_poisoning", "ssl_strip", "sslstrip",
    "llmnr_poisoning", "nbt_ns_poisoning", "wpad_abuse",
    "dhcp_starvation", "dhcp_spoofing", "icmp_redirect",
    "bgp_hijacking", "rpki", "stp_attack", "vlan_hopping",
    "aws", "aws_iam", "aws_s3", "aws_ec2", "aws_lambda", "aws_rds",
    "aws_cli", "pacu", "scout_suite", "prowler", "cloudmapper",
    "cloudsploit", "s3scanner", "bucket_finder", "gcpbucketbrute",
    "lazys3", "gcp", "gcloud", "azure", "az_cli", "azure_ad",
    "aad", "managed_identity", "service_principal", "imds",
    "instance_metadata", "ssrf_cloud", "iam_misconfiguration",
    "privilege_escalation_cloud", "cross_account", "assume_role",
    "presigned_url", "bucket_acl", "public_bucket", "ecs_task",
    "eks_attack", "lambda_attack", "api_gateway", "cognito_attack",
    "docker", "docker_escape", "container_escape", "kubectl",
    "kubernetes", "k8s", "kubesec", "kube_hunter", "kube_bench",
    "falco", "deepce", "cdk", "botb", "pod_escape", "privileged_pod",
    "hostpath_mount", "service_account_token", "rbac_misconfiguration",
    "etcd_attack", "kubelet_attack", "tiller", "helm_attack",
    "volatility", "autopsy", "binwalk", "foremost", "bulk_extractor",
    "strings", "xxd", "hexdump", "exiftool", "pdf_parser", "peepdf",
    "oletools", "yara", "clamav", "radare2", "ghidra", "ida_pro",
    "ida", "gdb", "pwndbg", "peda", "memory_forensics", "disk_forensics",
    "network_forensics", "log_analysis", "timeline_analysis",
    "artifact", "registry_forensics", "event_log", "prefetch",
    "shimcache", "amcache", "lnk_file", "shellbag", "mft",
    "usn_journal", "browser_forensics", "email_forensics",
    "mobile_forensics", "cloud_forensics", "incident_response",
    "malware_analysis", "static_analysis", "dynamic_analysis",
    "behavioral_analysis", "sandbox", "cuckoo", "any_run", "hybrid_analysis",
    "virus_total", "pe_analysis", "elf_analysis", "disassembly",
    "decompilation", "obfuscation", "packing", "upx", "anti_debug",
    "anti_vm", "anti_sandbox", "evasion_technique", "process_injection",
    "hollowing", "dll_injection", "reflective_loading", "syscall",
    "direct_syscall", "indirect_syscall", "unhooking", "etw_bypass",
    "amsi_bypass", "applocker_bypass", "clm_bypass", "av_bypass",
    "edr_bypass", "uac_bypass", "firewall_bypass", "ids_bypass",
    "waf_bypass", "obfuscation", "encoding", "encryption_shellcode",
    "xor_encoding", "base64_encoding", "sleep_obfuscation",
    "string_obfuscation", "living_off_the_land", "lolbins", "lolbas",
    "gtfobins", "signed_binary", "proxy_execution", "mshta",
    "regsvr32", "rundll32", "certutil", "bitsadmin", "wmic",
    "powershell_bypass", "constrained_language", "execution_policy",
    "script_block_logging", "module_logging", "transcript_logging",
    "apktool", "jadx", "frida", "objection", "drozer", "mobsf",
    "adb", "fastboot", "apksigner", "dex2jar", "android_security",
    "ios_security", "certificate_pinning", "ssl_pinning_bypass",
    "root_detection_bypass", "jailbreak_detection_bypass",
    "smali", "dalvik", "android_manifest", "intent_hijacking",
    "deeplink_hijacking", "webview_attack", "backup_abuse",
    "content_provider", "broadcast_receiver", "exported_activity",
    "tapjacking", "clipboard_hijacking", "keystore_bypass",
    "steghide", "stegsolve", "zsteg", "stegoveritas", "outguess",
    "openstego", "snow", "steganography", "lsb", "dct_steganography",
    "audio_steganography", "image_steganography", "video_steganography",
    "text_steganography", "metadata_steganography",
    "openssl", "gpg", "hashid", "hash_identifier", "rsactftool",
    "factordb", "rainbow_table", "salt", "bcrypt", "argon2",
    "md5_crack", "sha1_crack", "sha256", "aes", "rsa", "ecc",
    "diffie_hellman", "dh", "ecdh", "ecdsa", "des", "3des",
    "rc4", "chacha20", "poly1305", "hmac", "pbkdf2", "scrypt",
    "xor", "caesar", "vigenere", "rot13", "base64", "base58",
    "base32", "hex", "binary", "ascii", "unicode", "utf8",
    "osint", "google_dork", "google_hacking", "dork", "inurl",
    "intext", "intitle", "filetype", "site", "cache", "link",
    "shodan_dork", "censys_dork", "fofa_dork", "zoomeye_dork",
    "passive_recon", "active_recon", "footprinting", "whois",
    "dns_enum", "email_osint", "social_media_osint", "username_osint",
    "phone_osint", "ip_osint", "domain_osint", "company_osint",
    "employee_osint", "linkedin_osint", "twitter_osint", "instagram_osint",
    "facebook_osint", "tiktok_osint", "reddit_osint", "dark_web_osint",
    "phishing", "spear_phishing", "whaling", "vishing", "smishing",
    "pretexting", "baiting", "tailgating", "quid_pro_quo", "watering_hole",
    "gophish", "setoolkit", "king_phisher", "zphisher", "blackeye",
    "socialfish", "evilginx_phishing", "o365_phishing", "teams_phishing",
    "qr_phishing", "quishing", "adversary_in_the_middle", "aitm",
    "business_email_compromise", "bec", "invoice_fraud", "ceo_fraud",
    "tcp", "udp", "icmp", "http", "https", "ftp", "sftp", "ssh",
    "telnet", "smtp", "pop3", "imap", "dns", "dhcp", "snmp",
    "smb", "rdp", "vnc", "nfs", "ldap", "kerberos", "radius",
    "tacacs", "bgp", "ospf", "rip", "eigrp", "stp", "vtp",
    "vlan", "dot1q", "mpls", "gre", "ipsec", "pptp", "l2tp",
    "openvpn", "wireguard", "ssl", "tls", "dtls", "quic",
    "grpc", "websocket", "mqtt", "amqp", "redis_protocol",
    "memcached_protocol", "mongodb_protocol", "elasticsearch",
    "mysql", "postgresql", "mssql", "oracle", "sqlite", "mariadb",
    "mongodb", "redis", "memcached", "cassandra", "couchdb", "neo4j",
    "influxdb", "elasticsearch", "dynamodb", "firestore", "cosmosdb",
    "db2", "sybase", "teradata", "hbase", "hive", "spark_sql",
    "php", "python", "nodejs", "java", "dotnet", "asp", "aspx",
    "ruby", "golang", "perl", "coldfusion", "flask", "django",
    "laravel", "symfony", "spring", "struts", "rails", "express",
    "fastapi", "gin", "echo", "wordpress", "joomla", "drupal",
    "magento", "shopify", "prestashop", "opencart", "typo3",
    "apache", "nginx", "iis", "tomcat", "jboss", "weblogic",
    "websphere", "glassfish", "jetty", "lighttpd", "haproxy",
    "traefik", "envoy", "istio",
    "buffer_overflow", "bof", "stack_bof", "heap_bof", "rop",
    "rop_chain", "ret2libc", "ret2plt", "ret2csu", "jop",
    "cop", "sigrop", "srop", "aslr", "dep", "nx", "pie",
    "stack_canary", "safe_stack", "cfi", "shadow_stack",
    "fortify_source", "relro", "got_overwrite", "plt_overwrite",
    "heap_grooming", "heap_spray", "tcache", "fastbin", "smallbin",
    "largebin", "unsorted_bin", "house_of_force", "house_of_spirit",
    "house_of_orange", "house_of_einherjar", "house_of_lore",
    "shellcode", "egghunter", "alphanumeric_shellcode", "encoder",
    "decoder", "msfvenom_shellcode", "custom_shellcode",
    "ctf", "capture_the_flag", "pwn", "pwnable", "reversing",
    "reverse_engineering", "forensics_ctf", "crypto_ctf", "web_ctf",
    "misc_ctf", "stego_ctf", "osint_ctf", "blockchain_ctf",
    "hardware_ctf", "kernel_pwn", "heap_pwn", "stack_pwn",
    "format_string_pwn", "rop_pwn", "ret2win",
    "wordlist", "rockyou", "seclist", "dirbuster_wordlist",
    "crunch", "cewl", "cupp", "mentalist", "hashcat_rule",
    "john_rule", "custom_wordlist", "mutation_wordlist",
    "proxychains", "tor", "chisel", "ligolo", "frp", "ngrok",
    "pwntools", "pycryptodome", "z3", "angr", "radare2",
    "ghidra_script", "ida_script", "binary_ninja",
    "scapy", "impacket_script", "paramiko", "requests",
    "beautifulsoup", "selenium", "playwright",
    "virus", "worm", "trojan", "ransomware", "spyware", "adware",
    "rootkit", "bootkit", "keylogger", "botnet", "rat",
    "fileless_malware", "polymorphic", "metamorphic", "dropper",
    "loader", "stager", "backdoor", "webshell", "reverse_shell",
    "bind_shell", "meterpreter_shell", "powershell_payload",
    "macro_malware", "vba_macro", "office_exploit",
    "iso27001", "nist", "pci_dss", "hipaa", "gdpr", "soc2",
    "cobit", "owasp_top10", "sans_top25", "mitre_attck",
    "cyber_kill_chain", "diamond_model", "stride", "dread",
    "pasta", "attack_tree", "threat_modeling", "risk_assessment",
    "vulnerability_management", "patch_management", "hardening",
    "baseline_security", "security_audit", "security_review",
    "code_review", "secure_coding", "sast", "dast", "iast",
    "sca", "devsecops", "shift_left", "appsec"]
            
           cleaned_words = query_lower.replace("?", "").replace("!", "").replace(",", "").split()
           for kata in cleaned_words:
               if kata in target_keywords:
                    kata_kunci = kata
                    break

           if kata_kunci:
               results = self.db.similarity_search_with_score(
                   query,
                   k=k,
                   search_kwargs={"filter": {"judul": {"$contains": kata_kunci}}}
               )
           else:
               results = self.db.similarity_search_with_score(query, k=k)
           if not results:
               return None, False
            
            #filter
           filtered = [(doc, score) for doc, score in results if score < 1.6]
           if not filtered:
              return None, False

            # Gabungkan konten dari dokumen-dokumen yang ditemukan
           context = "\n---\n".join([doc.page_content for doc, score in filtered])
           return context, True
        except Exception as e:
             return None, False
    
    def ingest_document(self, file_path):
        if not os.path.exists(file_path):
            return False
        try:
            file_name = os.path.basename(file_path)
            folder_name = os.path.basename(os.path.dirname(file_path))
            
            judul_bersih = file_name.replace(".md", "").replace("_", " ").lower()

            existing = self.db.get(where={"source": file_path})
            if existing and existing['ids']:
                print (f"[skip] Sudah ada: {file_name}")
                return True

            loader = TextLoader(file_path)
            documents = loader.load()

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=600,
                chunk_overlap=100,
                separators=["\n\n", "\n", " ", ""]
            )
            
            chunks = splitter.split_documents(documents)
            
            for chunk in chunks:
                chunk.metadata["judul"] = judul_bersih
                chunk.metadata["kategori"] = folder_name

            self.db.add_documents(chunks)
            return True
        except Exception as e:
            print(f"Ingest Error: {e}")
            return False
