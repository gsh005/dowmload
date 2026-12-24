Cybersecurity Lab - Experiment scripts & full instructions
==========================================================

Every experiment has a full step-by-step instruction file (.txt). The two Python
experiments also include the runnable script (.py).

  experiment2_iptables.txt            - firewall: full walkthrough + commands
  experiment4_snort.txt               - Snort IDS: full walkthrough + rules
  experiment5_apt_forensics.txt       - APT traffic analysis (Wireshark/NetworkMiner)
  experiment6_ddos.txt                - Slowloris/LOIC DDoS: full walkthrough
  experiment7_keylogger.txt           - keylogger: full instructions (both methods)
  experiment7_keylogger_pynput.py     - keylogger code, Method A (X11, no root)
  experiment7_keylogger_keyboard.py   - keylogger code, Method B (Wayland/root)
  experiment8_malware_analysis.txt    - malware analysis (Cuckoo/Wireshark)
  experiment9_shodan.txt              - Shodan IoT: full instructions
  experiment9_shodan.py               - Shodan scanning script

Each .txt has: Aim, key concepts, numbered steps with expected output, testing,
troubleshooting, and likely viva questions.

Experiments 5 and 8 are GUI analysis tasks (Wireshark / Cuckoo) - the .txt covers
the method, the exact filters to use, and the viva points; there is no script to run.

--------------------------------------------------------------------
PUSH TO GITHUB (from the computer where these files are)
--------------------------------------------------------------------
  cd cybersecurity-lab
  git init
  git add .
  git commit -m "cybersecurity lab experiments"
  git branch -M main
  git remote add origin https://github.com/<your-username>/<your-repo>.git
  git push -u origin main
(Create the empty <your-repo> on github.com first.)

--------------------------------------------------------------------
CLONE ONTO KALI
--------------------------------------------------------------------
  git clone https://github.com/<your-username>/<your-repo>.git
  cd <your-repo>

Set up a venv for the Python experiments (Kali blocks system-wide pip):
  python3 -m venv .venv
  source .venv/bin/activate
  pip install pynput keyboard shodan

Then open the matching .txt and follow it top to bottom.

--------------------------------------------------------------------
QUICK DECISIONS IN THE EXAM
--------------------------------------------------------------------
  echo $XDG_SESSION_TYPE   -> x11 = keylogger Method A ; wayland = Method B
  Reset iptables anytime:  sudo iptables -F && sudo iptables -P INPUT ACCEPT
  Do NOT run iptables default-DROP over SSH.
  DDoS tools: isolated host-only lab network ONLY.
  Malware: isolated snapshot VM ONLY.
