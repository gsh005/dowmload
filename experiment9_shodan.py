#!/usr/bin/env python3
# Experiment 9 - Shodan IoT scanning
# Aim: find internet-connected (IoT) devices via Shodan, identify
#      vulnerabilities, suggest security enhancements.
#
# Setup:
#   pip install shodan
#   get a free API key at https://account.shodan.io
#   shodan init <YOUR_API_KEY>
# Run:
#   python3 experiment9_shodan.py
#
# Note: Shodan indexes devices by their service BANNERS (it is not Nmap -
#       Nmap actively scans a target you choose; Shodan queries a pre-built index).
#       Free accounts have limited search credits.

import shodan

API_KEY = "YOUR_API_KEY"      # <-- paste your key here (or rely on 'shodan init')
api = shodan.Shodan(API_KEY)

query = "webcam"              # try: "port:23", "RouterOS", "MQTT", "default password"

try:
    results = api.search(query)
    print(f"Total results: {results['total']}\n")
    for r in results["matches"][:10]:
        print("IP:   ", r["ip_str"])
        print("Port: ", r["port"])
        print("Org:  ", r.get("org", "n/a"))
        print("Data: ", r["data"][:120].strip())
        print("-" * 40)
except shodan.APIError as e:
    print("Error:", e)

# --- Single-host lookup (open ports, product/version, known CVEs) ---
# host = api.host("8.8.8.8")
# print(host["ip_str"], host.get("os"), host["ports"])
# print("Vulns:", host.get("vulns"))

# Vulnerabilities to flag: Telnet (23) open, default passwords, outdated firmware,
#   exposed admin panels, unauthenticated MQTT/databases, known CVE tags.
# Fixes: change default creds + MFA, close/firewall ports, disable Telnet (use SSH),
#   patch firmware, disable UPnP, separate IoT VLAN, VPN/firewall, TLS.
