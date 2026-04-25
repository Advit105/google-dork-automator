from googlesearch import search
import time

def run_dork_scan(target_domain):
    # A list of common Google Dorks
    dorks = [
        f"site:{target_domain} filetype:log",
        f"site:{target_domain} filetype:env",
        f"site:{target_domain} filetype:sql",
        f"site:{target_domain} intitle:\"index of\" admin",
        f"site:{target_domain} inurl:config",
        f"site:{target_domain} \"PHP Parse error\"",
    ]

    print(f"--- Starting Scan for: {target_domain} ---")
    
    for dork in dorks:
        print(f"\n[🔍] Testing Dork: {dork}")
        
        try:
            # We fetch the first 5 results for each dork
            # 'sleep_interval' helps avoid getting blocked by Google
            for result in search(dork, num_results=5, sleep_interval=2):
                print(f"    [!] Potential Leak: {result}")
        
        except Exception as e:
            print(f"    [X] Error: {e}")
            print("Google might be blocking your IP. Use a VPN or wait a while.")
            break
            
        # Standard safety delay
        time.sleep(5)

if __name__ == "__main__":
    target = input("Enter the domain to scan (e.g., example.com): ")
    run_dork_scan(target)