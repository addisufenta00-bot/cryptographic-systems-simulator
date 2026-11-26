"""
========================================================================================
INJIBARA UNIVERSITY - COLLEGE OF ENGINEERING AND TECHNOLOGY
DEPARTMENT OF INFORMATION SYSTEMS
COURSE: INFORMATION SYSTEM SECURITY (ISS) - PROJECT WEIGHT: 30%
TITLE: ADVANCED CRYPTOGRAPHIC SYSTEMS SIMULATOR & COMPARATIVE ANALYZER

ARCHITECTURAL UPGRADES:
  • Modern Left-Side Navigation Rail / Sidebar (Replaces top tabs with sleek vertical menu)
  • Dedicated "Algorithm Comparison Dashboard" evaluating all 5 ciphers across:
      - Performance (Execution Speed & Latency)
      - Computational Efficiency (Time & Space Complexity)
      - Security Effectiveness (Keyspace Size, Brute-Force, Frequency Resistance)
      - Shannon's Confusion & Diffusion Rating
  • Dual-Mode Visualizer for both Encryption and Decryption
  • Interactive Performance Benchmark with Canvas-drawn Charts
  • Automated Caesar Brute-Force Cryptanalysis Cracker
  • High-DPI Windows Support, Clean Card Containers, and Keyboard Shortcuts
========================================================================================
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import time
import math

# Enable High-DPI awareness on Windows
try:
    import ctypes
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass


# ======================================================================================
# CRYPTOGRAPHIC ENGINE
# ======================================================================================

class CryptoCore:
    @staticmethod
    def calculate_entropy(text: str) -> float:
        if not text:
            return 0.0
        from collections import Counter
        counts = Counter(text)
        total = len(text)
        return -sum((c / total) * math.log2(c / total) for c in counts.values())

    @staticmethod
    def calculate_index_of_coincidence(text: str) -> float:
        letters = [c.upper() for c in text if c.isalpha()]
        n = len(letters)
        if n <= 1:
            return 0.0
        from collections import Counter
        counts = Counter(letters)
        return sum(f * (f - 1) for f in counts.values()) / (n * (n - 1))

    @staticmethod
    def caesar_encrypt(text: str, shift: int):
        res = []
        for c in text:
            if c.isalpha():
                base = 65 if c.isupper() else 97
                res.append(chr((ord(c) - base + shift) % 26 + base))
            else:
                res.append(c)
        return "".join(res)

    @staticmethod
    def caesar_decrypt(text: str, shift: int):
        return CryptoCore.caesar_encrypt(text, -shift)

    @staticmethod
    def caesar_brute_force(cipher: str):
        candidates = []
        for s in range(1, 26):
            candidates.append((s, CryptoCore.caesar_decrypt(cipher, s)))
        return candidates

    @staticmethod
    def get_playfair_matrix(key: str):
        key = key.upper().replace('J', 'I')
        seen = set()
        matrix_letters = []
        for c in key:
            if c.isalpha() and c not in seen:
                seen.add(c)
                matrix_letters.append(c)
        for c in 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
            if c not in seen:
                seen.add(c)
                matrix_letters.append(c)
        matrix = [matrix_letters[i*5:(i+1)*5] for i in range(5)]
        pos = {matrix[r][c]: (r, c) for r in range(5) for c in range(5)}
        return matrix, pos

    @staticmethod
    def playfair_prepare(text: str):
        text = text.upper().replace('J', 'I')
        clean = [c for c in text if c.isalpha()]
        pairs = []
        i = 0
        while i < len(clean):
            c1 = clean[i]
            if i + 1 < len(clean):
                c2 = clean[i+1]
                if c1 == c2:
                    pairs.append((c1, 'X'))
                    i += 1
                else:
                    pairs.append((c1, c2))
                    i += 2
            else:
                pairs.append((c1, 'X'))
                i += 1
        return pairs

    @staticmethod
    def playfair_encrypt(text: str, key: str):
        if not key.strip():
            key = "KEYWORD"
        matrix, pos = CryptoCore.get_playfair_matrix(key)
        pairs = CryptoCore.playfair_prepare(text)
        cipher_pairs = []
        for c1, c2 in pairs:
            r1, col1 = pos[c1]
            r2, col2 = pos[c2]
            if r1 == r2:
                cipher_pairs.append(matrix[r1][(col1 + 1) % 5] + matrix[r2][(col2 + 1) % 5])
            elif col1 == col2:
                cipher_pairs.append(matrix[(r1 + 1) % 5][col1] + matrix[(r2 + 1) % 5][col2])
            else:
                cipher_pairs.append(matrix[r1][col2] + matrix[r2][col1])
        return " ".join(cipher_pairs)

    @staticmethod
    def playfair_decrypt(cipher: str, key: str):
        if not key.strip():
            key = "KEYWORD"
        matrix, pos = CryptoCore.get_playfair_matrix(key)
        clean_cipher = [c for c in cipher.upper() if c.isalpha()]
        plain_pairs = []
        for i in range(0, len(clean_cipher), 2):
            if i + 1 < len(clean_cipher):
                c1, c2 = clean_cipher[i], clean_cipher[i+1]
                if c1 not in pos or c2 not in pos:
                    continue
                r1, col1 = pos[c1]
                r2, col2 = pos[c2]
                if r1 == r2:
                    plain_pairs.append(matrix[r1][(col1 - 1) % 5] + matrix[r2][(col2 - 1) % 5])
                elif col1 == col2:
                    plain_pairs.append(matrix[(r1 - 1) % 5][col1] + matrix[(r2 - 1) % 5][col2])
                else:
                    plain_pairs.append(matrix[r1][col2] + matrix[r2][col1])
        return "".join(plain_pairs)

    @staticmethod
    def vigenere_encrypt(text: str, key: str):
        key_shifts = [ord(c.upper()) - 65 for c in key if c.isalpha()]
        if not key_shifts:
            return text
        res = []
        ki = 0
        for c in text:
            if c.isalpha():
                base = 65 if c.isupper() else 97
                shift = key_shifts[ki % len(key_shifts)]
                res.append(chr((ord(c) - base + shift) % 26 + base))
                ki += 1
            else:
                res.append(c)
        return "".join(res)

    @staticmethod
    def vigenere_decrypt(text: str, key: str):
        key_shifts = [ord(c.upper()) - 65 for c in key if c.isalpha()]
        if not key_shifts:
            return text
        res = []
        ki = 0
        for c in text:
            if c.isalpha():
                base = 65 if c.isupper() else 97
                shift = key_shifts[ki % len(key_shifts)]
                res.append(chr((ord(c) - base - shift) % 26 + base))
                ki += 1
            else:
                res.append(c)
        return "".join(res)

    @staticmethod
    def rail_fence_encrypt(text: str, rails: int):
        if rails <= 1 or len(text) == 0:
            return text
        fence = [[] for _ in range(rails)]
        rail = 0
        direction = 1
        for c in text:
            fence[rail].append(c)
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction = -direction
        return "".join("".join(r) for r in fence)

    @staticmethod
    def rail_fence_decrypt(cipher: str, rails: int):
        if rails <= 1 or len(cipher) == 0:
            return cipher
        pattern = [[] for _ in range(rails)]
        rail = 0
        direction = 1
        for _ in cipher:
            for r in range(rails):
                pattern[r].append(1 if r == rail else 0)
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction = -direction
        idx = 0
        res_grid = [[""] * len(cipher) for _ in range(rails)]
        for r in range(rails):
            for c in range(len(cipher)):
                if pattern[r][c] == 1 and idx < len(cipher):
                    res_grid[r][c] = cipher[idx]
                    idx += 1
        rail = 0
        direction = 1
        res = []
        for c in range(len(cipher)):
            res.append(res_grid[rail][c])
            rail += direction
            if rail == rails - 1 or rail == 0:
                direction = -direction
        return "".join(res)

    @staticmethod
    def columnar_encrypt(text: str, key: str):
        clean_key = "".join([c.upper() for c in key if c.isalpha()])
        if not clean_key:
            clean_key = "KEY"
        key_order = sorted(range(len(clean_key)), key=lambda k: clean_key[k])
        cols = ["" for _ in range(len(clean_key))]
        for i, c in enumerate(text):
            cols[i % len(clean_key)] += c
        return "".join(cols[k] for k in key_order)

    @staticmethod
    def columnar_decrypt(cipher: str, key: str):
        clean_key = "".join([c.upper() for c in key if c.isalpha()])
        if not clean_key:
            return cipher
        key_order = sorted(range(len(clean_key)), key=lambda k: clean_key[k])
        num_cols = len(clean_key)
        num_rows = len(cipher) // num_cols
        rem = len(cipher) % num_cols
        col_lens = [num_rows + (1 if i < rem else 0) for i in range(num_cols)]
        cols = [""] * num_cols
        idx = 0
        for k in key_order:
            length = col_lens[k]
            cols[k] = cipher[idx:idx+length]
            idx += length
        res = []
        for r in range(num_rows + (1 if rem > 0 else 0)):
            for c in range(num_cols):
                if r < len(cols[c]):
                    res.append(cols[c][r])
        return "".join(res)


# ======================================================================================
# MODERN DESKTOP APPLICATION WITH LEFT SIDEBAR NAVIGATION
# ======================================================================================

class CryptoSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Injibara University - Cryptographic Simulator & Performance Benchmarking Studio")
        self.root.geometry("1180x760")
        self.root.minsize(1050, 700)
        self.root.configure(bg="#F1F5F9")

        # Color Scheme
        self.CLR_SIDEBAR = "#0F172A"         # Deep Slate / Navy Sidebar
        self.CLR_SIDEBAR_BTN = "#1E293B"     # Inactive Menu Button
        self.CLR_ACTIVE_BLUE = "#2563EB"     # Active Selection Accent
        self.CLR_HEADER = "#1E3A8A"          # Injibara Deep Navy
        self.CLR_SUCCESS = "#059669"         # Emerald Green
        self.CLR_DANGER = "#DC2626"          # Crimson Red
        self.CLR_CARD_BG = "#FFFFFF"         # Card Background
        self.CLR_TEXT_DARK = "#1E293B"       # Dark Text
        self.CLR_TEXT_MUTED = "#64748B"      # Muted Text

        self.setup_styles()
        self.create_header()
        self.create_status_bar()
        self.create_main_layout()
        self.setup_shortcuts()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#F1F5F9", foreground="#1E293B")
        style.configure("Treeview", font=("Segoe UI", 9), rowheight=26)

    def create_header(self):
        header = tk.Frame(self.root, bg=self.CLR_HEADER, height=75)
        header.pack(fill="x", side="top")

        title_box = tk.Frame(header, bg=self.CLR_HEADER)
        title_box.pack(side="left", padx=20, pady=10)

        tk.Label(
            title_box,
            text="INJIBARA UNIVERSITY  |  COLLEGE OF ENGINEERING & TECHNOLOGY",
            font=("Segoe UI", 9, "bold"),
            fg="#93C5FD",
            bg=self.CLR_HEADER
        ).pack(anchor="w")

        tk.Label(
            title_box,
            text="Department of Information Systems - Cryptographic Systems Simulator",
            font=("Segoe UI", 13, "bold"),
            fg="#FFFFFF",
            bg=self.CLR_HEADER
        ).pack(anchor="w", pady=(2, 0))

        badge_box = tk.Frame(header, bg=self.CLR_HEADER)
        badge_box.pack(side="right", padx=20, pady=10)

        tk.Label(
            badge_box,
            text=" ISS Project (30%) \n Academic Year 2019 E.C. ",
            font=("Segoe UI", 9, "bold"),
            bg="#1E40AF",
            fg="#FEF08A",
            bd=1,
            relief="solid",
            padx=10,
            pady=3
        ).pack()

    def create_status_bar(self):
        self.status_bar = tk.Frame(self.root, bg="#1E293B", height=28)
        self.status_bar.pack(fill="x", side="bottom")

        self.lbl_status = tk.Label(
            self.status_bar,
            text="Ready | Shortcuts: Ctrl+Enter (Encrypt) | Ctrl+D (Decrypt) | Ctrl+L (Clear)",
            font=("Segoe UI", 8),
            fg="#94A3B8",
            bg="#1E293B"
        )
        self.lbl_status.pack(side="left", padx=15, pady=4)

        self.lbl_char_stat = tk.Label(
            self.status_bar,
            text="Input Chars: 0 | Words: 0",
            font=("Segoe UI", 8),
            fg="#38BDF8",
            bg="#1E293B"
        )
        self.lbl_char_stat.pack(side="right", padx=15, pady=4)

    def setup_shortcuts(self):
        self.root.bind("<Control-Return>", lambda e: self.execute_encrypt())
        self.root.bind("<Control-d>", lambda e: self.execute_decrypt())
        self.root.bind("<Control-l>", lambda e: self.clear_fields())

    # ----------------------------------------------------------------------------------
    # MAIN TWO-COLUMN LAYOUT: LEFT SIDEBAR + RIGHT CONTENT VIEW
    # ----------------------------------------------------------------------------------
    def create_main_layout(self):
        self.main_container = tk.Frame(self.root, bg="#F1F5F9")
        self.main_container.pack(fill="both", expand=True)

        # 1. Left Vertical Navigation Rail (Sidebar)
        self.sidebar = tk.Frame(self.main_container, bg=self.CLR_SIDEBAR, width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        # Sidebar Header
        side_head = tk.Frame(self.sidebar, bg=self.CLR_SIDEBAR, padx=14, pady=16)
        side_head.pack(fill="x")
        tk.Label(side_head, text="NAVIGATION MENU", font=("Segoe UI", 8, "bold"), fg="#64748B", bg=self.CLR_SIDEBAR).pack(anchor="w")

        # Sidebar Buttons Definition
        self.nav_buttons = {}
        nav_items = [
            ("simulator", "🔐  Cipher Simulator"),
            ("benchmark", "📊  Performance Charts"),
            ("comparison", "⚖️  Algorithm Comparison"),
            ("cryptanalysis", "🕵️  Cryptanalysis Tool"),
            ("theory", "📘  Algorithm Theory")
        ]

        for view_key, label_text in nav_items:
            btn = tk.Button(
                self.sidebar,
                text=label_text,
                font=("Segoe UI", 10, "bold"),
                anchor="w",
                padx=16,
                pady=11,
                bg=self.CLR_SIDEBAR_BTN,
                fg="#94A3B8",
                bd=0,
                relief="flat",
                cursor="hand2",
                command=lambda k=view_key: self.switch_view(k)
            )
            btn.pack(fill="x", padx=10, pady=3)
            self.nav_buttons[view_key] = btn

        # Sidebar Footer Info
        side_footer = tk.Frame(self.sidebar, bg=self.CLR_SIDEBAR, padx=14, pady=15)
        side_footer.pack(side="bottom", fill="x")
        tk.Label(side_footer, text="Injibara University\nIS 4th Year - Security Lab", font=("Segoe UI", 8), fg="#475569", bg=self.CLR_SIDEBAR, justify="left").pack(anchor="w")

        # 2. Right Dynamic Viewport (Container for different screens)
        self.viewport = tk.Frame(self.main_container, bg="#F1F5F9")
        self.viewport.pack(side="right", fill="both", expand=True, padx=12, pady=12)

        # Create all Views
        self.views = {}
        self.create_simulator_view()
        self.create_benchmark_view()
        self.create_comparison_view()
        self.create_cryptanalysis_view()
        self.create_theory_view()

        # Default Active View
        self.switch_view("simulator")

    def switch_view(self, view_key):
        for name, frame in self.views.items():
            frame.pack_forget()

        # Update Sidebar Button Highlights
        for name, btn in self.nav_buttons.items():
            if name == view_key:
                btn.config(bg=self.CLR_ACTIVE_BLUE, fg="#FFFFFF")
            else:
                btn.config(bg=self.CLR_SIDEBAR_BTN, fg="#94A3B8")

        self.views[view_key].pack(fill="both", expand=True)

        # Automatic Bidirectional Text Sync to Comparison Dashboard
        if view_key == "comparison" and hasattr(self, "comp_input") and hasattr(self, "txt_input"):
            sim_txt = self.txt_input.get("1.0", tk.END).strip()
            if sim_txt:
                self.comp_input.delete(0, tk.END)
                self.comp_input.insert(0, sim_txt)
                self.calculate_dynamic_comparison()
                self.lbl_status.config(text=f"Active View: Comparison | Auto-Synced text ('{sim_txt[:25]}...') from Simulator Tab")
                return

        self.lbl_status.config(text=f"Active View: {view_key.capitalize()} | Injibara University ACSTMS")

    # ----------------------------------------------------------------------------------
    # VIEW 1: CIPHER SIMULATOR (WITH DEDICATED ALGORITHM BUTTONS STACKED VERTICALLY)
    # ----------------------------------------------------------------------------------
    def create_simulator_view(self):
        view = tk.Frame(self.viewport, bg="#F1F5F9")
        self.views["simulator"] = view

        pane = tk.PanedWindow(view, orient="horizontal", bg="#CBD5E1", sashwidth=5)
        pane.pack(fill="both", expand=True)

        # Left Card: Holds both the Vertical Algorithm Column and the I/O Workspace
        left_card = tk.Frame(pane, bg=self.CLR_CARD_BG, padx=14, pady=12, bd=1, relief="solid")
        pane.add(left_card, minsize=590)

        # 1. Sub-Column: Vertical Algorithm Selector (Stacked vertically under Caesar Cipher)
        algo_col = tk.Frame(left_card, bg="#F8FAFC", width=225, padx=8, pady=10, bd=1, relief="solid")
        algo_col.pack(side="left", fill="y", padx=(0, 12))
        algo_col.pack_propagate(False)

        tk.Label(
            algo_col,
            text="CIPHER ALGORITHMS",
            font=("Segoe UI", 8, "bold"),
            fg="#64748B",
            bg="#F8FAFC"
        ).pack(anchor="w", pady=(0, 8))

        self.algo_var = tk.StringVar(value="Caesar Cipher")
        self.algo_buttons = {}

        # All 5 algorithm buttons stacked vertically one after another:
        algo_defs = [
            ("Caesar Cipher", "🏛️  Caesar Cipher"),
            ("Playfair Cipher", "🔲  Playfair 5x5"),
            ("Vigenere Cipher", "🗝️  Vigenère Cipher"),
            ("Rail Fence Cipher", "🛤️  Rail Fence"),
            ("Columnar Transposition", "📊  Columnar Trans")
        ]

        for algo_key, display_txt in algo_defs:
            btn = tk.Button(
                algo_col,
                text=display_txt,
                font=("Segoe UI", 9, "bold"),
                anchor="w",
                padx=10,
                pady=10,
                bd=1,
                relief="solid",
                cursor="hand2",
                command=lambda k=algo_key: self.set_algorithm(k)
            )
            btn.pack(fill="x", pady=4)
            self.algo_buttons[algo_key] = btn

        # Algorithm Category Badge
        tk.Label(
            algo_col,
            text="CIPHER CATEGORY:",
            font=("Segoe UI", 7, "bold"),
            fg="#94A3B8",
            bg="#F8FAFC"
        ).pack(anchor="w", pady=(18, 2))

        self.algo_tag = tk.Label(
            algo_col,
            text="[SUBSTITUTION]",
            font=("Segoe UI", 8, "bold"),
            bg="#DCFCE7",
            fg="#15803D",
            padx=6,
            pady=4,
            bd=1,
            relief="solid"
        )
        self.algo_tag.pack(fill="x")

        # 2. Sub-Column: I/O Workspace
        work_col = tk.Frame(left_card, bg=self.CLR_CARD_BG)
        work_col.pack(side="left", fill="both", expand=True)

        # Key Input
        key_header = tk.Frame(work_col, bg=self.CLR_CARD_BG)
        key_header.pack(fill="x", pady=(0, 2))

        self.key_lbl = tk.Label(key_header, text="Cipher Key (Shift Number):", font=("Segoe UI", 10, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_TEXT_DARK)
        self.key_lbl.pack(side="left")

        self.key_hint_lbl = tk.Label(key_header, text="Integer shift (e.g. 3)", font=("Segoe UI", 8, "italic"), bg=self.CLR_CARD_BG, fg=self.CLR_TEXT_MUTED)
        self.key_hint_lbl.pack(side="right")

        self.key_entry = tk.Entry(work_col, font=("Segoe UI", 10), bd=1, relief="solid")
        self.key_entry.insert(0, "3")
        self.key_entry.pack(fill="x", pady=(0, 10))

        # Input Text Area
        in_header = tk.Frame(work_col, bg=self.CLR_CARD_BG)
        in_header.pack(fill="x", pady=(0, 2))

        tk.Label(in_header, text="Input Text (Plaintext or Ciphertext):", font=("Segoe UI", 10, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_TEXT_DARK).pack(side="left")

        samp_box = tk.Frame(in_header, bg=self.CLR_CARD_BG)
        samp_box.pack(side="right")
        btn_s1 = tk.Button(samp_box, text="Sample 1", font=("Segoe UI", 8), bg="#E2E8F0", relief="flat", command=lambda: self.load_custom_sample(1))
        btn_s1.pack(side="left", padx=2)
        btn_s2 = tk.Button(samp_box, text="Sample 2", font=("Segoe UI", 8), bg="#E2E8F0", relief="flat", command=lambda: self.load_custom_sample(2))
        btn_s2.pack(side="left")

        self.txt_input = tk.Text(work_col, height=5, font=("Consolas", 10), bd=1, relief="solid")
        self.txt_input.insert("1.0", "information system")
        self.txt_input.pack(fill="both", expand=True, pady=(0, 8))
        self.txt_input.bind("<KeyRelease>", self.update_char_stats)

        # Action Buttons
        btn_bar = tk.Frame(work_col, bg=self.CLR_CARD_BG)
        btn_bar.pack(fill="x", pady=(0, 6))

        btn_enc = tk.Button(btn_bar, text="🔒 ENCRYPT", font=("Segoe UI", 10, "bold"), bg=self.CLR_SUCCESS, fg="#FFFFFF", padx=14, pady=6, relief="flat", cursor="hand2", command=self.execute_encrypt)
        btn_enc.pack(side="left", padx=(0, 4))

        btn_dec = tk.Button(btn_bar, text="🔓 DECRYPT", font=("Segoe UI", 10, "bold"), bg=self.CLR_ACTIVE_BLUE, fg="#FFFFFF", padx=14, pady=6, relief="flat", cursor="hand2", command=self.execute_decrypt)
        btn_dec.pack(side="left", padx=(0, 4))

        btn_swap = tk.Button(btn_bar, text="⇅ Swap", font=("Segoe UI", 9, "bold"), bg="#E2E8F0", fg="#334155", padx=8, pady=6, relief="flat", cursor="hand2", command=self.swap_texts)
        btn_swap.pack(side="left", padx=(0, 4))

        btn_clear = tk.Button(btn_bar, text="🧹 Clear", font=("Segoe UI", 9), bg="#FEE2E2", fg="#B91C1C", padx=8, pady=6, relief="flat", cursor="hand2", command=self.clear_fields)
        btn_clear.pack(side="right")

        # Dynamic Operation Status Banner (Shows Mode, Key, and Execution Metrics clearly)
        self.lbl_op_banner = tk.Label(
            work_col,
            text="✨ Ready: Click [🔒 ENCRYPT] to convert Plaintext ➔ Ciphertext, or [🔓 DECRYPT] to recover Plaintext.",
            font=("Segoe UI", 8, "bold"),
            bg="#F1F5F9",
            fg="#475569",
            bd=1,
            relief="solid",
            pady=4
        )
        self.lbl_op_banner.pack(fill="x", pady=(0, 6))

        # Output Text Area with Clear Operation Badge
        out_header = tk.Frame(work_col, bg=self.CLR_CARD_BG)
        out_header.pack(fill="x", pady=(0, 2))

        self.lbl_out_title = tk.Label(out_header, text="Output Result:", font=("Segoe UI", 10, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_TEXT_DARK)
        self.lbl_out_title.pack(side="left")

        self.lbl_out_badge = tk.Label(
            out_header,
            text="[READY]",
            font=("Segoe UI", 8, "bold"),
            bg="#E2E8F0",
            fg="#475569",
            padx=6,
            pady=2,
            bd=1,
            relief="solid"
        )
        self.lbl_out_badge.pack(side="left", padx=(8, 0))

        btn_copy = tk.Button(out_header, text="📋 Copy Result", font=("Segoe UI", 8, "bold"), bg="#E2E8F0", relief="flat", cursor="hand2", command=self.copy_output)
        btn_copy.pack(side="right")

        self.txt_output = tk.Text(work_col, height=5, font=("Consolas", 10), bd=1, relief="solid", bg="#F8FAFC")
        self.txt_output.pack(fill="both", expand=True)

        # Right Card: Dual-Mode Step-by-Step Mathematical Visualizer
        right_card = tk.Frame(pane, bg=self.CLR_CARD_BG, padx=16, pady=14, bd=1, relief="solid")
        pane.add(right_card, minsize=430)

        right_head = tk.Frame(right_card, bg=self.CLR_CARD_BG)
        right_head.pack(fill="x", pady=(0, 6))

        tk.Label(right_head, text="🔍 Step-by-Step Mathematical Visualizer", font=("Segoe UI", 11, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_HEADER).pack(side="left")

        self.txt_vis = tk.Text(right_card, font=("Consolas", 9), wrap="word", bg="#F8FAFC", bd=1, relief="solid", padx=10, pady=10)
        self.txt_vis.pack(fill="both", expand=True)

        # Configure High-Contrast Color Tags for Step-by-Step Visualizer
        self.txt_vis.tag_configure("banner_enc", background="#065F46", foreground="#FFFFFF", font=("Segoe UI", 10, "bold"), justify="center")
        self.txt_vis.tag_configure("banner_dec", background="#1E40AF", foreground="#FFFFFF", font=("Segoe UI", 10, "bold"), justify="center")
        self.txt_vis.tag_configure("sec_hdr", foreground="#1E3A8A", font=("Consolas", 9, "bold"))
        self.txt_vis.tag_configure("math_txt", foreground="#0369A1", font=("Consolas", 9, "bold"))
        self.txt_vis.tag_configure("table_txt", foreground="#0F172A", font=("Consolas", 9))
        self.txt_vis.tag_configure("note_txt", foreground="#475569", font=("Consolas", 9, "italic"))

        self.set_algorithm("Caesar Cipher")
        self.update_char_stats()

    def set_algorithm(self, algo_name):
        self.algo_var.set(algo_name)
        if hasattr(self, 'algo_buttons'):
            for name, btn in self.algo_buttons.items():
                if name == algo_name:
                    btn.config(bg=self.CLR_HEADER, fg="#FFFFFF", relief="solid", bd=2)
                else:
                    btn.config(bg="#F8FAFC", fg="#1E293B", relief="flat", bd=1)
        self.on_algo_change()

    def on_algo_change(self, event=None):
        algo = self.algo_var.get()
        if algo == "Caesar Cipher":
            self.algo_tag.config(text="[SUBSTITUTION]", bg="#DCFCE7", fg="#15803D")
            self.key_lbl.config(text="Shift Factor (Integer k):")
            self.key_hint_lbl.config(text="e.g. 3 or 7")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "3")
        elif algo == "Playfair Cipher":
            self.algo_tag.config(text="[DIGRAPHIC SUB]", bg="#DCFCE7", fg="#15803D")
            self.key_lbl.config(text="Secret Keyword:")
            self.key_hint_lbl.config(text="e.g. MONARCHY (creates 5x5 matrix)")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "MONARCHY")
        elif algo == "Vigenere Cipher":
            self.algo_tag.config(text="[POLYALPHABETIC]", bg="#DCFCE7", fg="#15803D")
            self.key_lbl.config(text="Keystream Keyword:")
            self.key_hint_lbl.config(text="e.g. INJIBARA")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "INJIBARA")
        elif algo == "Rail Fence Cipher":
            self.algo_tag.config(text="[TRANSPOSITION]", bg="#F3E8FF", fg="#7E22CE")
            self.key_lbl.config(text="Number of Rails (Depth d):")
            self.key_hint_lbl.config(text="e.g. 3 or 4")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "3")
        elif algo == "Columnar Transposition":
            self.algo_tag.config(text="[PERMUTATION]", bg="#F3E8FF", fg="#7E22CE")
            self.key_lbl.config(text="Column Keyword:")
            self.key_hint_lbl.config(text="e.g. ZEBRAS (determines column order)")
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, "ZEBRAS")

    def update_char_stats(self, event=None):
        text = self.txt_input.get("1.0", tk.END).strip()
        chars = len(text)
        words = len(text.split()) if chars > 0 else 0
        if hasattr(self, 'lbl_char_stat'):
            self.lbl_char_stat.config(text=f"Input Chars: {chars} | Words: {words}")

    def load_custom_sample(self, num):
        self.txt_input.delete("1.0", tk.END)
        if num == 1:
            self.txt_input.insert("1.0", "SECURITY IN INJIBARA UNIVERSITY")
        else:
            self.txt_input.insert("1.0", "CRYPTOGRAPHY GUARDS INFORMATION ASSETS AGAINST MALICIOUS ATTACKS")
        self.update_char_stats()

    def swap_texts(self):
        out = self.txt_output.get("1.0", tk.END).strip()
        if out:
            self.txt_input.delete("1.0", tk.END)
            self.txt_input.insert("1.0", out)
            self.txt_output.delete("1.0", tk.END)
            self.update_char_stats()
            self.lbl_status.config(text="Swapped Output to Input successfully.")

    def clear_fields(self):
        self.txt_input.delete("1.0", tk.END)
        self.txt_output.delete("1.0", tk.END)
        self.txt_vis.delete("1.0", tk.END)
        self.update_char_stats()
        self.lbl_status.config(text="All fields cleared.")

    def copy_output(self):
        out = self.txt_output.get("1.0", tk.END).strip()
        if out:
            self.root.clipboard_clear()
            self.root.clipboard_append(out)
            self.lbl_status.config(text="✅ Output result copied to clipboard!")
            messagebox.showinfo("Clipboard", "Cipher output successfully copied!")

    def execute_encrypt(self):
        text = self.txt_input.get("1.0", tk.END).strip()
        key = self.key_entry.get().strip()
        algo = self.algo_var.get()

        if not text:
            messagebox.showwarning("Warning", "Please enter input text to encrypt!")
            return

        try:
            t0 = time.perf_counter()
            if algo == "Caesar Cipher":
                shift = int(key)
                res = CryptoCore.caesar_encrypt(text, shift)
                self.vis_caesar(text, shift, res, encrypt=True)
            elif algo == "Playfair Cipher":
                res = CryptoCore.playfair_encrypt(text, key)
                self.vis_playfair(text, key, res, encrypt=True)
            elif algo == "Vigenere Cipher":
                res = CryptoCore.vigenere_encrypt(text, key)
                self.vis_vigenere(text, key, res, encrypt=True)
            elif algo == "Rail Fence Cipher":
                rails = int(key)
                if rails <= 1:
                    raise ValueError("Rails depth must be 2 or greater!")
                res = CryptoCore.rail_fence_encrypt(text, rails)
                self.vis_rail_fence(text, rails, res, encrypt=True)
            elif algo == "Columnar Transposition":
                res = CryptoCore.columnar_encrypt(text, key)
                self.vis_columnar(text, key, res, encrypt=True)
            t_us = (time.perf_counter() - t0) * 1_000_000

            self.txt_output.delete("1.0", tk.END)
            self.txt_output.insert("1.0", res)
            self.txt_output.config(bg="#F0FDF4")

            self.lbl_op_banner.config(
                text=f"🔒 ENCRYPTION COMPLETE | {algo} | Input: {len(text)} chars ➔ Ciphertext: {len(res)} chars | ⚡ {t_us:.1f} µs",
                bg="#ECFDF5",
                fg="#065F46"
            )
            self.lbl_out_title.config(text="Output Result (Encrypted Ciphertext):")
            self.lbl_out_badge.config(text="[🔒 CIPHERTEXT CREATED]", bg="#DCFCE7", fg="#15803D")
            self.lbl_status.config(text=f"✅ ENCRYPTED using {algo} | Transformed {len(res)} characters in {t_us:.1f} µs")
        except ValueError as ve:
            messagebox.showerror("Key Format Error", f"Invalid key entered:\n{str(ve)}")
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed:\n{str(e)}")

    def execute_decrypt(self):
        text = self.txt_input.get("1.0", tk.END).strip()
        key = self.key_entry.get().strip()
        algo = self.algo_var.get()

        if not text:
            messagebox.showwarning("Warning", "Please enter ciphertext to decrypt!")
            return

        try:
            t0 = time.perf_counter()
            if algo == "Caesar Cipher":
                shift = int(key)
                res = CryptoCore.caesar_decrypt(text, shift)
                self.vis_caesar(text, shift, res, encrypt=False)
            elif algo == "Playfair Cipher":
                res = CryptoCore.playfair_decrypt(text, key)
                self.vis_playfair(text, key, res, encrypt=False)
            elif algo == "Vigenere Cipher":
                res = CryptoCore.vigenere_decrypt(text, key)
                self.vis_vigenere(text, key, res, encrypt=False)
            elif algo == "Rail Fence Cipher":
                rails = int(key)
                if rails <= 1:
                    raise ValueError("Rails depth must be 2 or greater!")
                res = CryptoCore.rail_fence_decrypt(text, rails)
                self.vis_rail_fence(text, rails, res, encrypt=False)
            elif algo == "Columnar Transposition":
                res = CryptoCore.columnar_decrypt(text, key)
                self.vis_columnar(text, key, res, encrypt=False)
            t_us = (time.perf_counter() - t0) * 1_000_000

            self.txt_output.delete("1.0", tk.END)
            self.txt_output.insert("1.0", res)
            self.txt_output.config(bg="#F8FAFC")

            self.lbl_op_banner.config(
                text=f"🔓 DECRYPTION COMPLETE | {algo} | Ciphertext: {len(text)} chars ➔ Plaintext: {len(res)} chars | ⚡ {t_us:.1f} µs",
                bg="#EFF6FF",
                fg="#1E40AF"
            )
            self.lbl_out_title.config(text="Output Result (Decrypted Plaintext):")
            self.lbl_out_badge.config(text="[🔓 PLAINTEXT RESTORED]", bg="#DBEAFE", fg="#1D4ED8")
            self.lbl_status.config(text=f"✅ DECRYPTED using {algo} | Recovered {len(res)} characters in {t_us:.1f} µs")
        except ValueError as ve:
            messagebox.showerror("Key Format Error", f"Invalid key entered:\n{str(ve)}")
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed:\n{str(e)}")

    # ----------------------------------------------------------------------------------
    # RICH STEP-BY-STEP MATHEMATICAL VISUALIZERS
    # ----------------------------------------------------------------------------------
    # ----------------------------------------------------------------------------------
    # RICH STEP-BY-STEP MATHEMATICAL VISUALIZERS
    # ----------------------------------------------------------------------------------
    def vis_caesar(self, text, shift, res, encrypt=True):
        self.txt_vis.delete("1.0", tk.END)
        action = "ENCRYPTION" if encrypt else "DECRYPTION"
        formula = "C = (P + k) mod 26" if encrypt else "P = (C - k) mod 26"
        banner_tag = "banner_enc" if encrypt else "banner_dec"

        def p(s="", tag=None):
            if tag:
                self.txt_vis.insert(tk.END, str(s) + chr(10), tag)
            else:
                self.txt_vis.insert(tk.END, str(s) + chr(10))

        p(f"  {'🔒' if encrypt else '🔓'} CAESAR CIPHER STEP-BY-STEP {action} BREAKDOWN  ", banner_tag)
        p()
        p("[STEP 1] CONFIGURATION & MATHEMATICAL RULE:", "sec_hdr")
        p(f"  • Operation Mode   : {action} ({'Forward Modular Shift' if encrypt else 'Reverse Modular Shift'})")
        p(f"  • Shift Factor (k) : {shift}")
        p(f"  • Math Formula     : {formula}", "math_txt")
        p()

        alpha = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        s = shift if encrypt else -shift
        shifted = alpha[s % 26:] + alpha[:s % 26]
        p("[STEP 2] ALPHABET TRANSFORMATION RULE:", "sec_hdr")
        p(f"  Plain Alphabet : {' '.join(list(alpha))}")
        p(f"  Shift Map ({'+' if encrypt else '-'}{abs(shift)}): {' '.join(list(shifted))}", "math_txt")
        p()

        p("[STEP 3] CHARACTER-BY-CHARACTER MODULAR MATH:", "sec_hdr")
        p("  Pos  | In Char | Pos (0-25) | Modular Computation         | Out Char")
        p("  -----+---------+------------+-----------------------------+----------")

        limit = min(len(text), 16)
        for i in range(limit):
            char_in = text[i]
            char_out = res[i] if i < len(res) else "?"
            if char_in.isalpha():
                base = 65 if char_in.isupper() else 97
                pos_in = ord(char_in) - base
                if encrypt:
                    calc_str = f"({pos_in:02d} + {shift}) mod 26 = {(pos_in + shift) % 26:02d}"
                else:
                    calc_str = f"({pos_in:02d} - {shift}) mod 26 = {(pos_in - shift) % 26:02d}"
                p(f"  {i:02d}   |   '{char_in}'   |     {pos_in:02d}     | {calc_str:<27} |   '{char_out}'")
            else:
                p(f"  {i:02d}   |   '{char_in}'   |     --     | (Non-alpha preserved)       |   '{char_out}'")

        if len(text) > 16:
            p(f"  ... ({len(text) - 16} more characters transformed using same rule)", "note_txt")

        p()
        p("[STEP 4] RESULT SUMMARY:", "sec_hdr")
        p(f"  • Input String  : \"{text}\"")
        p(f"  • Output String : \"{res}\"")
        p(f"  • Total Length  : {len(text)} characters ({'Ciphertext Generated' if encrypt else 'Plaintext Recovered'}).")

    def vis_playfair(self, text, key, res, encrypt=True):
        self.txt_vis.delete("1.0", tk.END)
        action = "ENCRYPTION" if encrypt else "DECRYPTION"
        matrix, pos = CryptoCore.get_playfair_matrix(key)
        banner_tag = "banner_enc" if encrypt else "banner_dec"

        def p(s="", tag=None):
            if tag:
                self.txt_vis.insert(tk.END, str(s) + chr(10), tag)
            else:
                self.txt_vis.insert(tk.END, str(s) + chr(10))

        p(f"  {'🔒' if encrypt else '🔓'} PLAYFAIR 5x5 MATRIX {action} BREAKDOWN  ", banner_tag)
        p()
        p("[STEP 1] 5x5 KEY MATRIX CONSTRUCTION:", "sec_hdr")
        p(f"  • Keyword: \"{key.upper()}\" (Note: 'I' and 'J' share one cell)")
        p("  +---+---+---+---+---+")
        for row in matrix:
            p("  | " + " | ".join(row) + " |")
            p("  +---+---+---+---+---+")

        pairs = CryptoCore.playfair_prepare(text)
        p()
        p(f"[STEP 2] DIGRAPH PREPARATION ({len(pairs)} Pairs Formed):", "sec_hdr")
        p("  Pairs: " + " ".join([f"({c1}{c2})" for c1, c2 in pairs]))
        p()

        p("[STEP 3] GEOMETRIC SUBSTITUTION RULES APPLIED:", "sec_hdr")
        p("  Pair | Input Pos (r, c)    | Rule Applied             | Output Digraph")
        p("  -----+---------------------+--------------------------+---------------")

        for idx, (c1, c2) in enumerate(pairs[:12]):
            r1, col1 = pos.get(c1, (0, 0))
            r2, col2 = pos.get(c2, (0, 0))
            if r1 == r2:
                rule_name = "Same Row -> Shift Right" if encrypt else "Same Row -> Shift Left"
                out_p = matrix[r1][(col1 + (1 if encrypt else -1)) % 5] + matrix[r2][(col2 + (1 if encrypt else -1)) % 5]
            elif col1 == col2:
                rule_name = "Same Col -> Shift Down" if encrypt else "Same Col -> Shift Up"
                out_p = matrix[(r1 + (1 if encrypt else -1)) % 5][col1] + matrix[(r2 + (1 if encrypt else -1)) % 5][col2]
            else:
                rule_name = "Rectangle -> Corner Swap"
                out_p = matrix[r1][col2] + matrix[r2][col1]

            p(f"  {idx+1:02d}   | ({c1}:{r1},{col1}) ({c2}:{r2},{col2}) | {rule_name:<24} |  ➔  ({out_p})")

        if len(pairs) > 12:
            p(f"  ... ({len(pairs) - 12} more digraph pairs processed)", "note_txt")

        p()
        p("[STEP 4] RESULT:", "sec_hdr")
        p(f"  • Final Result : \"{res}\"")

    def vis_vigenere(self, text, key, res, encrypt=True):
        self.txt_vis.delete("1.0", tk.END)
        action = "ENCRYPTION" if encrypt else "DECRYPTION"
        banner_tag = "banner_enc" if encrypt else "banner_dec"

        def p(s="", tag=None):
            if tag:
                self.txt_vis.insert(tk.END, str(s) + chr(10), tag)
            else:
                self.txt_vis.insert(tk.END, str(s) + chr(10))

        p(f"  {'🔒' if encrypt else '🔓'} VIGENÈRE POLYALPHABETIC {action} BREAKDOWN  ", banner_tag)
        p()
        p("[STEP 1] KEYSTREAM ALIGNMENT & FORMULA:", "sec_hdr")
        p(f"  • Keyword         : \"{key.upper()}\"")
        p(f"  • Formula         : {'C[i] = (P[i] + K[i]) mod 26' if encrypt else 'P[i] = (C[i] - K[i]) mod 26'}", "math_txt")
        p()

        p("[STEP 2] MODULAR MATH COMPUTATION TABLE:", "sec_hdr")
        p("  Pos | In Char | Key Char | Key Shift | Modular Computation         | Out Char")
        p("  ----+---------+----------+-----------+-----------------------------+---------")

        clean_key = [c.upper() for c in key if c.isalpha()]
        if not clean_key:
            clean_key = ["A"]
        ki = 0
        limit = min(len(text), 16)
        for i in range(limit):
            c = text[i]
            r_char = res[i] if i < len(res) else "?"
            if c.isalpha():
                k_char = clean_key[ki % len(clean_key)]
                shift = ord(k_char) - 65
                base = 65 if c.isupper() else 97
                pos_in = ord(c) - base
                if encrypt:
                    calc = f"({pos_in:02d} + {shift:02d}) mod 26 = {(pos_in + shift) % 26:02d}"
                else:
                    calc = f"({pos_in:02d} - {shift:02d}) mod 26 = {(pos_in - shift) % 26:02d}"
                p(f"  {i:02d}  |   '{c}'   |   '{k_char}'    |    +{shift:02d}    | {calc:<27} |   '{r_char}'")
                ki += 1
            else:
                p(f"  {i:02d}  |   '{c}'   |    --    |    --     | (Non-alphabetic preserved)  |   '{c}'")

        if len(text) > 16:
            p(f"  ... ({len(text) - 16} more characters transformed)", "note_txt")

        p()
        p("[STEP 3] RESULT:", "sec_hdr")
        p(f"  • Final Result : \"{res}\"")

    def vis_rail_fence(self, text, rails, res, encrypt=True):
        self.txt_vis.delete("1.0", tk.END)
        action = "ENCRYPTION" if encrypt else "DECRYPTION"
        banner_tag = "banner_enc" if encrypt else "banner_dec"

        def p(s="", tag=None):
            if tag:
                self.txt_vis.insert(tk.END, str(s) + chr(10), tag)
            else:
                self.txt_vis.insert(tk.END, str(s) + chr(10))

        p(f"  {'🔒' if encrypt else '🔓'} RAIL FENCE (ZIG-ZAG) {action} BREAKDOWN  ", banner_tag)
        p()
        p(f"[STEP 1] ZIG-ZAG FENCE WAVE GRID (Depth = {rails} Tracks):", "sec_hdr")

        sample = text[:24]
        grid = [["·" for _ in range(len(sample))] for _ in range(rails)]
        rail = 0
        d = 1
        for col, c in enumerate(sample):
            grid[rail][col] = c
            rail += d
            if rail == rails - 1 or rail == 0:
                d = -d

        for r_idx, row in enumerate(grid):
            p(f"  Track {r_idx + 1:<2}: " + " ".join(row))

        p()
        p("[STEP 2] TRANSPOSITION READOUT ORDER:", "sec_hdr")
        p("  Characters bounce in a zig-zag wave and are read off row-by-row sequentially.")
        p()

        p("[STEP 3] RESULT:", "sec_hdr")
        p(f"  • Final Result: \"{res}\"")

    def vis_columnar(self, text, key, res, encrypt=True):
        self.txt_vis.delete("1.0", tk.END)
        action = "ENCRYPTION" if encrypt else "DECRYPTION"
        banner_tag = "banner_enc" if encrypt else "banner_dec"

        def p(s="", tag=None):
            if tag:
                self.txt_vis.insert(tk.END, str(s) + chr(10), tag)
            else:
                self.txt_vis.insert(tk.END, str(s) + chr(10))

        clean_key = "".join([c.upper() for c in key if c.isalpha()])
        if not clean_key:
            clean_key = "KEY"
        key_order = sorted(range(len(clean_key)), key=lambda k: clean_key[k])

        p(f"  {'🔒' if encrypt else '🔓'} COLUMNAR TRANSPOSITION {action} BREAKDOWN  ", banner_tag)
        p()
        p("[STEP 1] COLUMN KEY PERMUTATION ORDER:", "sec_hdr")
        p("  Key Word   : " + "  ".join(list(clean_key)))
        p("  Read Order : " + "  ".join([str(key_order.index(i) + 1) for i in range(len(clean_key))]), "math_txt")
        p()

        num_cols = len(clean_key)
        sample = text[:(num_cols * 5)]
        p("[STEP 2] RECTANGULAR MATRIX WRITE-IN (Row-by-Row):", "sec_hdr")
        for r in range(math.ceil(len(sample) / num_cols)):
            row_chars = []
            for c in range(num_cols):
                idx = r * num_cols + c
                row_chars.append(sample[idx] if idx < len(sample) else "·")
            p(f"  Row {r+1:<2}    : " + "  ".join(row_chars))

        p()
        p("[STEP 3] COLUMNAR EXTRACTION:", "sec_hdr")
        p("  Columns are extracted according to alphabetical key sequence.")
        p()

        p("[STEP 4] RESULT:", "sec_hdr")
        p(f"  • Final Result: \"{res}\"")

    def create_benchmark_view(self):
        view = tk.Frame(self.viewport, bg="#F1F5F9")
        self.views["benchmark"] = view

        ctrl = tk.Frame(view, bg=self.CLR_CARD_BG, padx=16, pady=12, bd=1, relief="solid")
        ctrl.pack(fill="x", pady=(0, 10))

        tk.Label(ctrl, text="Benchmark Dataset & Parameters:", font=("Segoe UI", 11, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_HEADER).grid(row=0, column=0, columnspan=5, sticky="w", pady=(0, 8))

        tk.Label(ctrl, text="Dataset Size:", font=("Segoe UI", 10), bg=self.CLR_CARD_BG).grid(row=1, column=0, sticky="w")
        self.bench_size_var = tk.StringVar(value="Medium (1,000 chars)")
        combo_size = ttk.Combobox(ctrl, textvariable=self.bench_size_var, state="readonly", width=22, values=[
            "Small (100 chars)",
            "Medium (1,000 chars)",
            "Large (5,000 chars)"
        ])
        combo_size.grid(row=1, column=1, padx=6, sticky="w")

        tk.Label(ctrl, text="Repetitions:", font=("Segoe UI", 10), bg=self.CLR_CARD_BG).grid(row=1, column=2, sticky="w", padx=(12, 0))
        self.bench_iter_var = tk.IntVar(value=200)
        spin_iter = ttk.Spinbox(ctrl, from_=50, to=1000, increment=50, textvariable=self.bench_iter_var, width=8)
        spin_iter.grid(row=1, column=3, padx=6, sticky="w")

        btn_run = tk.Button(ctrl, text="🚀 RUN BENCHMARK & DRAW CHARTS", font=("Segoe UI", 10, "bold"), bg=self.CLR_HEADER, fg="#FFFFFF", padx=14, pady=6, relief="flat", cursor="hand2", command=self.run_benchmark)
        btn_run.grid(row=1, column=4, padx=(15, 6))

        btn_export = tk.Button(ctrl, text="💾 Export Report", font=("Segoe UI", 9, "bold"), bg="#E2E8F0", fg="#1E293B", padx=10, pady=6, relief="flat", cursor="hand2", command=self.export_benchmark_report)
        btn_export.grid(row=1, column=5)

        # Display Frame
        disp = tk.Frame(view, bg=self.CLR_CARD_BG, padx=10, pady=10, bd=1, relief="solid")
        disp.pack(fill="both", expand=True)

        self.chart_canvas = tk.Canvas(disp, bg="#FFFFFF", bd=0, highlightthickness=0, height=320)
        self.chart_canvas.pack(fill="both", expand=True, side="top")

        tree_box = tk.Frame(disp, bg=self.CLR_CARD_BG)
        tree_box.pack(fill="x", side="bottom", pady=(8, 0))

        cols = ("Algorithm", "Category", "Enc Time (μs)", "Dec Time (μs)", "Total Runtime (μs)", "Speed Ranking")
        self.bench_tree = ttk.Treeview(tree_box, columns=cols, show="headings", height=5)
        for col in cols:
            self.bench_tree.heading(col, text=col)
            self.bench_tree.column(col, anchor="center", width=140)
        self.bench_tree.pack(fill="x")

        self.last_benchmark_results = []
        self.draw_placeholder_chart()

    def draw_placeholder_chart(self):
        self.chart_canvas.delete("all")
        self.chart_canvas.create_text(
            480, 150,
            text="Click 'RUN BENCHMARK & DRAW CHARTS' to measure execution speeds and generate visual graphs.",
            font=("Segoe UI", 11, "italic"),
            fill=self.CLR_TEXT_MUTED
        )

    def run_benchmark(self):
        size_str = self.bench_size_var.get()
        iterations = max(10, self.bench_iter_var.get())

        char_count = 1000
        if "100 chars" in size_str:
            char_count = 100
        elif "5,000" in size_str:
            char_count = 5000

        base_phrase = "INJIBARA UNIVERSITY COLLEGE OF ENGINEERING TECHNOLOGY DEPARTMENT OF INFORMATION SYSTEMS "
        sample_text = (base_phrase * (char_count // len(base_phrase) + 1))[:char_count]

        algorithms = [
            ("Caesar Cipher", "Substitution", lambda t: CryptoCore.caesar_encrypt(t, 3), lambda c: CryptoCore.caesar_decrypt(c, 3)),
            ("Playfair Cipher", "Digraph Sub", lambda t: CryptoCore.playfair_encrypt(t, "MONARCHY"), lambda c: CryptoCore.playfair_decrypt(c, "MONARCHY")),
            ("Vigenere Cipher", "Polyalphabetic", lambda t: CryptoCore.vigenere_encrypt(t, "INJIBARA"), lambda c: CryptoCore.vigenere_decrypt(c, "INJIBARA")),
            ("Rail Fence Cipher", "Transposition", lambda t: CryptoCore.rail_fence_encrypt(t, 4), lambda c: CryptoCore.rail_fence_decrypt(c, 4)),
            ("Columnar Transposition", "Permutation", lambda t: CryptoCore.columnar_encrypt(t, "SECURITY"), lambda c: CryptoCore.columnar_decrypt(c, "SECURITY"))
        ]

        results = []
        for name, cat, enc_fn, dec_fn in algorithms:
            t0 = time.perf_counter()
            for _ in range(iterations):
                c = enc_fn(sample_text)
            t1 = time.perf_counter()
            enc_us = ((t1 - t0) / iterations) * 1_000_000

            t0 = time.perf_counter()
            for _ in range(iterations):
                dec_fn(c)
            t1 = time.perf_counter()
            dec_us = ((t1 - t0) / iterations) * 1_000_000

            results.append({
                "name": name,
                "cat": cat,
                "enc_us": enc_us,
                "dec_us": dec_us,
                "total_us": enc_us + dec_us
            })

        sorted_ranks = sorted(results, key=lambda x: x["total_us"])
        for idx, item in enumerate(sorted_ranks):
            item["rank"] = f"#{idx + 1} ({'Fastest' if idx == 0 else ('Slowest' if idx == 4 else '')})"

        self.last_benchmark_results = results

        for item in self.bench_tree.get_children():
            self.bench_tree.delete(item)

        for item in results:
            self.bench_tree.insert("", "end", values=(
                item["name"],
                item["cat"],
                f"{item['enc_us']:.2f} μs",
                f"{item['dec_us']:.2f} μs",
                f"{item['total_us']:.2f} μs",
                item["rank"]
            ))

        self.render_bar_chart(results, char_count, iterations)
        self.lbl_status.config(text=f"✅ Benchmark finished for {char_count} chars across {iterations} iterations.")

    def render_bar_chart(self, results, char_count, iterations):
        canvas = self.chart_canvas
        canvas.delete("all")
        w = canvas.winfo_width()
        h = canvas.winfo_height()
        if w < 100:
            w, h = 900, 320

        pad_left = 95
        pad_right = 60
        pad_top = 45
        pad_bottom = 60

        plot_w = w - pad_left - pad_right
        plot_h = h - pad_top - pad_bottom

        canvas.create_text(
            w // 2, 20,
            text=f"Benchmark Execution Time ({char_count} Chars, Repetitions: {iterations})",
            font=("Segoe UI", 11, "bold"),
            fill=self.CLR_HEADER
        )

        canvas.create_rectangle(w - 290, 12, w - 275, 24, fill=self.CLR_ACTIVE_BLUE, outline="")
        canvas.create_text(w - 220, 18, text="Encryption (μs)", font=("Segoe UI", 9), fill="#1E293B")

        canvas.create_rectangle(w - 150, 12, w - 135, 24, fill=self.CLR_SUCCESS, outline="")
        canvas.create_text(w - 80, 18, text="Decryption (μs)", font=("Segoe UI", 9), fill="#1E293B")

        max_val = max(max(r["enc_us"], r["dec_us"]) for r in results) * 1.18
        if max_val == 0:
            max_val = 100

        for i in range(6):
            val = (max_val / 5) * i
            y = pad_top + plot_h - (val / max_val) * plot_h
            canvas.create_line(pad_left, y, pad_left + plot_w, y, fill="#E2E8F0", dash=(2, 2))
            canvas.create_text(pad_left - 10, y, text=f"{val:.0f} μs", font=("Segoe UI", 8), fill=self.CLR_TEXT_MUTED, anchor="e")

        canvas.create_line(pad_left, pad_top, pad_left, pad_top + plot_h, fill="#94A3B8", width=2)
        canvas.create_line(pad_left, pad_top + plot_h, pad_left + plot_w, pad_top + plot_h, fill="#94A3B8", width=2)

        group_w = plot_w / len(results)
        bar_w = min(28, group_w * 0.35)

        for i, item in enumerate(results):
            cx = pad_left + i * group_w + group_w / 2

            enc_h = (item["enc_us"] / max_val) * plot_h
            bx1 = cx - bar_w - 2
            by1 = pad_top + plot_h - enc_h
            bx2 = cx - 2
            by2 = pad_top + plot_h
            canvas.create_rectangle(bx1, by1, bx2, by2, fill=self.CLR_ACTIVE_BLUE, outline="")
            canvas.create_text((bx1 + bx2) / 2, by1 - 8, text=f"{item['enc_us']:.0f}", font=("Segoe UI", 7, "bold"), fill=self.CLR_ACTIVE_BLUE)

            dec_h = (item["dec_us"] / max_val) * plot_h
            dx1 = cx + 2
            dy1 = pad_top + plot_h - dec_h
            dx2 = cx + bar_w + 2
            dy2 = pad_top + plot_h
            canvas.create_rectangle(dx1, dy1, dx2, dy2, fill=self.CLR_SUCCESS, outline="")
            canvas.create_text((dx1 + dx2) / 2, dy1 - 8, text=f"{item['dec_us']:.0f}", font=("Segoe UI", 7, "bold"), fill="#047857")

            label_text = item["name"].replace(" Cipher", "").replace(" Transposition", "\nTranspos")
            canvas.create_text(cx, pad_top + plot_h + 18, text=label_text, font=("Segoe UI", 8, "bold"), fill="#334155", justify="center")

    def export_benchmark_report(self):
        if not self.last_benchmark_results:
            messagebox.showwarning("Warning", "Please run the benchmark first before exporting!")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Report", "*.txt"), ("CSV File", "*.csv")],
            initialfile="Injibara_Crypto_Benchmark_Report.txt"
        )
        if not filepath:
            return

        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("INJIBARA UNIVERSITY - DEPARTMENT OF INFORMATION SYSTEMS\n")
                f.write("INFORMATION SYSTEM SECURITY (ISS) PROJECT (30%) - BENCHMARK REPORT\n")
                f.write("=" * 80 + "\n\n")
                f.write(f"Generated On : {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Dataset Size : {self.bench_size_var.get()}\n")
                f.write(f"Iterations   : {self.bench_iter_var.get()}\n\n")
                f.write(f"{'Algorithm':<24}{'Category':<16}{'Enc (μs)':<12}{'Dec (μs)':<12}{'Total (μs)':<12}{'Rank'}\n")
                f.write("-" * 85 + "\n")
                for r in self.last_benchmark_results:
                    f.write(f"{r['name']:<24}{r['cat']:<16}{r['enc_us']:<12.2f}{r['dec_us']:<12.2f}{r['total_us']:<12.2f}{r['rank']}\n")
                f.write("=" * 80 + "\n")
            messagebox.showinfo("Export Successful", f"Benchmark report successfully saved to:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ----------------------------------------------------------------------------------
    # VIEW 3: DYNAMIC MULTI-CRITERIA ALGORITHM COMPARISON DASHBOARD (LIVE CALCULATED)
    # ----------------------------------------------------------------------------------
    def create_comparison_view(self):
        view = tk.Frame(self.viewport, bg="#F1F5F9")
        self.views["comparison"] = view

        # Top Header Card with Interactive Input Area
        top_card = tk.Frame(view, bg=self.CLR_CARD_BG, padx=16, pady=10, bd=1, relief="solid")
        top_card.pack(fill="x", pady=(0, 8))

        head_line = tk.Frame(top_card, bg=self.CLR_CARD_BG)
        head_line.pack(fill="x", pady=(0, 4))

        tk.Label(
            head_line,
            text="⚖️ Dynamic Multi-Criteria Cryptographic Comparison Dashboard",
            font=("Segoe UI", 12, "bold"),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_HEADER
        ).pack(side="left")

        tk.Label(
            head_line,
            text="[REAL-TIME BENCHMARK & ENTROPY ENGINE]",
            font=("Segoe UI", 8, "bold"),
            bg="#EFF6FF",
            fg=self.CLR_ACTIVE_BLUE,
            padx=6,
            pady=2,
            bd=1,
            relief="solid"
        ).pack(side="right")

        tk.Label(
            top_card,
            text="Enter any word, sentence, or phrase below. The system will dynamically execute all 5 ciphers and calculate live Performance, Efficiency, and Effectiveness metrics in real-time.",
            font=("Segoe UI", 8),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_TEXT_MUTED
        ).pack(anchor="w", pady=(0, 8))

        # Dynamic Input Bar
        input_bar = tk.Frame(top_card, bg=self.CLR_CARD_BG)
        input_bar.pack(fill="x")

        tk.Label(
            input_bar,
            text="Compare Text:",
            font=("Segoe UI", 9, "bold"),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_TEXT_DARK
        ).pack(side="left", padx=(0, 8))

        self.comp_input = tk.Entry(input_bar, font=("Consolas", 10), bd=1, relief="solid")
        self.comp_input.insert(0, "INJIBARA UNIVERSITY INFORMATION SYSTEMS SECURITY")
        self.comp_input.pack(side="left", fill="x", expand=True, padx=(0, 8))
        self.comp_input.bind("<KeyRelease>", self.calculate_dynamic_comparison)

        btn_calc = tk.Button(
            input_bar,
            text="⚡ Re-Calculate",
            font=("Segoe UI", 9, "bold"),
            bg=self.CLR_SUCCESS,
            fg="#FFFFFF",
            padx=12,
            pady=4,
            relief="flat",
            cursor="hand2",
            command=self.calculate_dynamic_comparison
        )
        btn_calc.pack(side="left", padx=(0, 6))

        btn_sync = tk.Button(
            input_bar,
            text="🔄 Sync from Simulator",
            font=("Segoe UI", 8, "bold"),
            bg="#E2E8F0",
            fg="#334155",
            padx=8,
            pady=4,
            relief="flat",
            cursor="hand2",
            command=self.sync_comp_from_simulator
        )
        btn_sync.pack(side="left")

        # Quick Sample Buttons
        samp_bar = tk.Frame(top_card, bg=self.CLR_CARD_BG)
        samp_bar.pack(fill="x", pady=(6, 0))

        tk.Label(
            samp_bar,
            text="Quick Load Samples:",
            font=("Segoe UI", 8, "bold"),
            bg=self.CLR_CARD_BG,
            fg="#64748B"
        ).pack(side="left", padx=(0, 6))

        samples = [
            ("Word", "CRYPTOGRAPHY"),
            ("Sentence", "INJIBARA UNIVERSITY INFORMATION SYSTEMS SECURITY"),
            ("Long Paragraph", "CLASSICAL CIPHERS COMBINE SUBSTITUTION AND TRANSPOSITION TO ACHIEVE SHANNON CONFUSION AND DIFFUSION AGAINST MODERN CYBER THREATS")
        ]
        for s_label, s_text in samples:
            btn_s = tk.Button(
                samp_bar,
                text=s_label,
                font=("Segoe UI", 8),
                bg="#F1F5F9",
                fg="#1E293B",
                relief="flat",
                cursor="hand2",
                command=lambda t=s_text: self.set_comp_sample(t)
            )
            btn_s.pack(side="left", padx=2)

        # Main Dynamic Table Card
        table_card = tk.Frame(view, bg=self.CLR_CARD_BG, padx=12, pady=10, bd=1, relief="solid")
        table_card.pack(fill="x", pady=(0, 8))

        tk.Label(
            table_card,
            text="📊 Dynamic Multi-Criteria Evaluation Matrix (Live Measured for Current Text)",
            font=("Segoe UI", 10, "bold"),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_HEADER
        ).pack(anchor="w", pady=(0, 6))

        cols = (
            "Algorithm",
            "Cipher Type",
            "Live Latency (µs)",
            "Complexity",
            "Buffer / Ratio",
            "Shannon Entropy (H)",
            "Index Coinc (IC)",
            "Avalanche / Shift",
            "Effectiveness Verdict"
        )

        self.comp_tree = ttk.Treeview(table_card, columns=cols, show="headings", height=5)
        col_widths = {
            "Algorithm": 140,
            "Cipher Type": 105,
            "Live Latency (µs)": 115,
            "Complexity": 90,
            "Buffer / Ratio": 100,
            "Shannon Entropy (H)": 110,
            "Index Coinc (IC)": 105,
            "Avalanche / Shift": 100,
            "Effectiveness Verdict": 145
        }

        for col in cols:
            self.comp_tree.heading(col, text=col)
            self.comp_tree.column(col, anchor="center", width=col_widths.get(col, 110))
        self.comp_tree.pack(fill="x")

        # Bottom Split Cards: Analytical Metrics & Live Visual Meters
        bot_frame = tk.Frame(view, bg="#F1F5F9")
        bot_frame.pack(fill="both", expand=True)

        # Card 1: Performance & Computational Efficiency
        c1 = tk.Frame(bot_frame, bg=self.CLR_CARD_BG, padx=12, pady=8, bd=1, relief="solid")
        c1.pack(side="left", fill="both", expand=True, padx=(0, 4))

        tk.Label(
            c1,
            text="⚡ Live Performance & Computational Efficiency",
            font=("Segoe UI", 10, "bold"),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_HEADER
        ).pack(anchor="w")

        self.lbl_comp_perf = tk.Label(
            c1,
            text="Calculating live performance...",
            font=("Segoe UI", 8),
            bg=self.CLR_CARD_BG,
            fg="#334155",
            justify="left"
        )
        self.lbl_comp_perf.pack(anchor="w", pady=(3, 6))

        tk.Label(
            c1,
            text="Execution Latency Comparison (Microseconds µs - Lower is Faster):",
            font=("Segoe UI", 8, "bold"),
            bg=self.CLR_CARD_BG,
            fg="#64748B"
        ).pack(anchor="w", pady=(0, 2))

        self.canvas_comp_speed = tk.Canvas(c1, bg="#F8FAFC", height=115, bd=1, relief="solid")
        self.canvas_comp_speed.pack(fill="both", expand=True)

        # Card 2: Cryptographic Effectiveness & Security
        c2 = tk.Frame(bot_frame, bg=self.CLR_CARD_BG, padx=12, pady=8, bd=1, relief="solid")
        c2.pack(side="right", fill="both", expand=True, padx=(4, 0))

        tk.Label(
            c2,
            text="🛡️ Live Cryptographic Effectiveness & Entropy",
            font=("Segoe UI", 10, "bold"),
            bg=self.CLR_CARD_BG,
            fg=self.CLR_HEADER
        ).pack(anchor="w")

        self.lbl_comp_sec = tk.Label(
            c2,
            text="Calculating security effectiveness...",
            font=("Segoe UI", 8),
            bg=self.CLR_CARD_BG,
            fg="#334155",
            justify="left"
        )
        self.lbl_comp_sec.pack(anchor="w", pady=(3, 6))

        tk.Label(
            c2,
            text="Shannon Entropy Comparison (Bits / Symbol - Higher is More Random):",
            font=("Segoe UI", 8, "bold"),
            bg=self.CLR_CARD_BG,
            fg="#64748B"
        ).pack(anchor="w", pady=(0, 2))

        self.canvas_comp_entropy = tk.Canvas(c2, bg="#F8FAFC", height=115, bd=1, relief="solid")
        self.canvas_comp_entropy.pack(fill="both", expand=True)

        # Initial Run
        self.calculate_dynamic_comparison()

    def set_comp_sample(self, sample_text):
        self.comp_input.delete(0, "end")
        self.comp_input.insert(0, sample_text)
        self.calculate_dynamic_comparison()

    def sync_comp_from_simulator(self):
        sim_text = self.txt_input.get("1.0", "end").strip()
        if sim_text:
            self.set_comp_sample(sim_text)
            self.lbl_status.config(text="Synced text from Simulator Tab to Dynamic Comparison Dashboard.")

    def calculate_dynamic_comparison(self, event=None):
        text = self.comp_input.get().strip()
        if not text:
            text = "INJIBARA"

        p_ent = CryptoCore.calculate_entropy(text)
        p_ic = CryptoCore.calculate_index_of_coincidence(text)

        ciphers = [
            ("🏛️ Caesar Cipher", "Substitution", lambda t: CryptoCore.caesar_encrypt(t, 3), "O(n) - Fast", "O(1) Const", "❌ Vulnerable (0% Keyspace)"),
            ("🔲 Playfair 5x5", "Digraphic Sub", lambda t: CryptoCore.playfair_encrypt(t, "MONARCHY"), "O(n) - Moderate", "O(1) Matrix", "⚠️ Moderate (Digraph)"),
            ("🗝️ Vigenère Cipher", "Polyalphabetic", lambda t: CryptoCore.vigenere_encrypt(t, "SECURITYKEY"), "O(n) - Fast", "O(m) Stream", "✅ High (Polyalphabetic)"),
            ("🛤️ Rail Fence", "Transposition", lambda t: CryptoCore.rail_fence_encrypt(t, 3), "O(n) - Fast", "O(n) Buffer", "⚠️ Moderate (Anagram)"),
            ("📊 Columnar Transpos", "Permutation", lambda t: CryptoCore.columnar_encrypt(t, "ZEBRAS"), "O(n) - Moderate", "O(n) Grid", "✅ High Diffusion")
        ]

        results = []
        for name, c_type, enc_fn, t_comp, s_comp, sec_verdict in ciphers:
            # Measure Live Latency across 40 runs
            reps = 40
            t0 = time.perf_counter()
            for _ in range(reps):
                c_text = enc_fn(text)
            t_us = ((time.perf_counter() - t0) / reps) * 1_000_000

            ent = CryptoCore.calculate_entropy(c_text)
            ic = CryptoCore.calculate_index_of_coincidence(c_text)

            min_l = min(len(text), len(c_text))
            changed = sum(1 for i in range(min_l) if text[i] != c_text[i])
            diff_pct = (changed / min_l * 100) if min_l > 0 else 0.0

            ratio_str = f"{len(c_text)} B ({len(c_text)/len(text):.2f}x)" if len(text) > 0 else "1.0x"

            results.append({
                "name": name,
                "type": c_type,
                "latency_us": round(t_us, 1),
                "t_comp": t_comp,
                "buffer": ratio_str,
                "entropy": round(ent, 3),
                "ic": round(ic, 4),
                "diff_pct": round(diff_pct, 1),
                "verdict": sec_verdict
            })

        # Update Treeview rows
        for item in self.comp_tree.get_children():
            self.comp_tree.delete(item)

        min_time = min(r["latency_us"] for r in results)
        max_ent = max(r["entropy"] for r in results)

        for r in results:
            speed_txt = f"{r['latency_us']} µs ⚡" if r["latency_us"] == min_time else f"{r['latency_us']} µs"
            ent_txt = f"{r['entropy']} 🟢" if r["entropy"] == max_ent else f"{r['entropy']}"
            self.comp_tree.insert("", "end", values=(
                r["name"],
                r["type"],
                speed_txt,
                r["t_comp"],
                r["buffer"],
                ent_txt,
                f"{r['ic']:.4f}",
                f"{r['diff_pct']}%",
                r["verdict"]
            ))

        # Dynamic Verdict Summaries
        fastest = min(results, key=lambda x: x["latency_us"])
        slowest = max(results, key=lambda x: x["latency_us"])
        highest_ent = max(results, key=lambda x: x["entropy"])

        self.lbl_comp_perf.config(
            text=(
                f"• Current Text: {len(text)} characters | Base Plaintext Entropy: {p_ent:.3f} bits | Baseline IC: {p_ic:.4f}\n"
                f"• Fastest Execution: {fastest['name']} at {fastest['latency_us']} µs (direct arithmetic O(n) mapping).\n"
                f"• Highest Overhead: {slowest['name']} at {slowest['latency_us']} µs due to coordinate/matrix lookups.\n"
                f"• Buffer Consumption: Rail Fence & Columnar require O(n) temporary buffers proportional to message length."
            )
        )

        self.lbl_comp_sec.config(
            text=(
                f"• Highest Cryptographic Randomness: {highest_ent['name']} (Entropy = {highest_ent['entropy']} bits).\n"
                f"• Frequency Attack Vulnerability: Caesar, Rail Fence & Columnar retain exact letter counts (IC = {p_ic:.4f}).\n"
                f"• Polyalphabetic Shielding: Vigenère flattens the Index of Coincidence to {results[2]['ic']:.4f}.\n"
                f"• Recommendation: Classical ciphers must be composed into Modern Product Ciphers (like AES) to be secure."
            )
        )

        # Draw Live Graphical Visual Meters
        self.draw_comparison_meters(results, p_ent)

    def draw_comparison_meters(self, results, p_ent):
        # 1. Draw Speed Meter Canvas
        self.canvas_comp_speed.delete("all")
        w1 = self.canvas_comp_speed.winfo_width() or 380
        h1 = self.canvas_comp_speed.winfo_height() or 115

        max_t = max(r["latency_us"] for r in results) or 1.0
        bar_h = 15
        y = 8

        for r in results:
            short_name = r["name"].split()[1] if len(r["name"].split()) > 1 else r["name"]
            avail_w = max(w1 - 130, 80)
            bar_w = int((r["latency_us"] / max_t) * avail_w)
            bar_w = max(bar_w, 6)

            self.canvas_comp_speed.create_text(65, y + 7, text=short_name, font=("Segoe UI", 8, "bold"), anchor="e", fill="#1E293B")
            is_fastest = (r["latency_us"] == min(x["latency_us"] for x in results))
            bar_color = "#059669" if is_fastest else "#3B82F6"
            self.canvas_comp_speed.create_rectangle(75, y, 75 + bar_w, y + bar_h, fill=bar_color, outline="")
            self.canvas_comp_speed.create_text(80 + bar_w, y + 7, text=f"{r['latency_us']} µs", font=("Segoe UI", 7, "bold"), anchor="w", fill="#475569")
            y += 20

        # 2. Draw Entropy Meter Canvas
        self.canvas_comp_entropy.delete("all")
        w2 = self.canvas_comp_entropy.winfo_width() or 380
        h2 = self.canvas_comp_entropy.winfo_height() or 115

        max_e = 5.0
        y2 = 8

        for r in results:
            short_name = r["name"].split()[1] if len(r["name"].split()) > 1 else r["name"]
            avail_w = max(w2 - 130, 80)
            bar_w = int((r["entropy"] / max_e) * avail_w)
            bar_w = max(bar_w, 6)

            self.canvas_comp_entropy.create_text(65, y2 + 7, text=short_name, font=("Segoe UI", 8, "bold"), anchor="e", fill="#1E293B")
            if r["entropy"] > p_ent + 0.05:
                e_color = "#10B981"  # Emerald for increased entropy
            elif r["entropy"] < p_ent - 0.05:
                e_color = "#64748B"  # Muted Slate
            else:
                e_color = "#F59E0B"  # Amber for unchanged entropy (Caesar / Transposition)
            self.canvas_comp_entropy.create_rectangle(75, y2, 75 + bar_w, y2 + bar_h, fill=e_color, outline="")
            self.canvas_comp_entropy.create_text(80 + bar_w, y2 + 7, text=f"{r['entropy']} bits", font=("Segoe UI", 7, "bold"), anchor="w", fill="#475569")
            y2 += 20

    # ----------------------------------------------------------------------------------
    # VIEW 4: CRYPTANALYSIS (CAESAR BRUTE-FORCE CRACKER)
    # ----------------------------------------------------------------------------------
    def create_cryptanalysis_view(self):
        view = tk.Frame(self.viewport, bg="#F1F5F9")
        self.views["cryptanalysis"] = view

        card = tk.Frame(view, bg=self.CLR_CARD_BG, padx=18, pady=16, bd=1, relief="solid")
        card.pack(fill="both", expand=True)

        tk.Label(card, text="🕵️ Automated Caesar Cipher Brute-Force Cracker (Cryptanalysis Tool)", font=("Segoe UI", 12, "bold"), bg=self.CLR_CARD_BG, fg=self.CLR_HEADER).pack(anchor="w", pady=(0, 4))
        tk.Label(card, text="Enter any intercepted Caesar ciphertext. The tool will calculate all 25 possible shift keys in 1 millisecond.", font=("Segoe UI", 9), bg=self.CLR_CARD_BG, fg=self.CLR_TEXT_MUTED).pack(anchor="w", pady=(0, 10))

        input_box = tk.Frame(card, bg=self.CLR_CARD_BG)
        input_box.pack(fill="x", pady=(0, 10))

        tk.Label(input_box, text="Intercepted Ciphertext:", font=("Segoe UI", 10, "bold"), bg=self.CLR_CARD_BG).pack(side="left")
        self.entry_crack = tk.Entry(input_box, font=("Consolas", 10), bd=1, relief="solid", width=50)
        self.entry_crack.insert(0, "LQMLEDUD XQLYHUVLWB LQIRUPDWLRQ VBVWHPV")
        self.entry_crack.pack(side="left", padx=10)

        btn_crack = tk.Button(input_box, text="🔓 CRACK ALL 25 SHIFTS", font=("Segoe UI", 9, "bold"), bg=self.CLR_DANGER, fg="#FFFFFF", padx=12, pady=4, relief="flat", cursor="hand2", command=self.run_caesar_crack)
        btn_crack.pack(side="left")

        cols = ("Shift (k)", "Decrypted Candidate Text")
        self.crack_tree = ttk.Treeview(card, columns=cols, show="headings", height=14)
        self.crack_tree.heading("Shift (k)", text="Shift Key (k)")
        self.crack_tree.column("Shift (k)", width=100, anchor="center")
        self.crack_tree.heading("Decrypted Candidate Text", text="Decrypted Candidate Text (Readable Plaintext)")
        self.crack_tree.column("Decrypted Candidate Text", width=700, anchor="w")
        self.crack_tree.pack(fill="both", expand=True)

    def run_caesar_crack(self):
        cipher = self.entry_crack.get().strip()
        if not cipher:
            messagebox.showwarning("Warning", "Please enter ciphertext to crack!")
            return

        candidates = CryptoCore.caesar_brute_force(cipher)
        for item in self.crack_tree.get_children():
            self.crack_tree.delete(item)

        for s, cand in candidates:
            tag = "target" if s == 3 else "normal"
            self.crack_tree.insert("", "end", values=(f"Shift {s}", cand), tags=(tag,))

        self.crack_tree.tag_configure("target", background="#DCFCE7", foreground="#15803D")
        self.lbl_status.config(text=f"✅ Caesar cryptanalysis complete! 25 candidates generated.")

    # ----------------------------------------------------------------------------------
    # VIEW 5: ALGORITHM THEORY & REFERENCES
    # ----------------------------------------------------------------------------------
    def create_theory_view(self):
        view = tk.Frame(self.viewport, bg="#F1F5F9")
        self.views["theory"] = view

        txt_theory = tk.Text(view, font=("Segoe UI", 10), wrap="word", bg="#FFFFFF", padx=20, pady=20, bd=1, relief="solid")
        txt_theory.pack(fill="both", expand=True)

        theory_content = """INJIBARA UNIVERSITY - COLLEGE OF ENGINEERING AND TECHNOLOGY
DEPARTMENT OF INFORMATION SYSTEMS
COURSE: INFORMATION SYSTEM SECURITY (ISS) - PROJECT WEIGHT: 30%
THEORETICAL FOUNDATIONS & COMPARATIVE TAXONOMY

========================================================================================
1. CAESAR CIPHER (Monoalphabetic Shift Substitution)
========================================================================================
• Classification: Symmetric Monoalphabetic Substitution Cipher.
• Historical Origin: Julius Caesar (circa 58 BC), shift k = 3.
• Mathematical Model:
    Encryption: C = E(P) = (P + k) mod 26
    Decryption: P = D(C) = (C - k) mod 26
• Vulnerability:
    1. Keyspace: Exactly 25 non-trivial keys.
    2. Frequency Analysis: Letter frequencies remain identical to English language distributions.

========================================================================================
2. PLAYFAIR CIPHER (Polygraphic Digram Substitution)
========================================================================================
• Classification: Digraphic Substitution Cipher (Charles Wheatstone, 1854).
• Matrix Architecture: 5x5 Grid containing 25 letters (Combining I and J).
• Transformation Rules:
    1. Identical Letters in Digraph: Insert filler 'X'.
    2. Same Row: Shift right by 1 position (Wrap around).
    3. Same Column: Shift down by 1 position (Wrap around).
    4. Rectangle: Swap column coordinates while maintaining row coordinates.
• Effectiveness: Transforms 26x26 = 676 digraph pairs, flattening single-letter frequency curves.

========================================================================================
3. VIGENERE CIPHER (Polyalphabetic Keystream Substitution)
========================================================================================
• Classification: Polyalphabetic Substitution Cipher (Blaise de Vigenere, 1586).
• Mathematical Model:
    Ci = (Pi + Ki) mod 26
    Pi = (Ci - Ki) mod 26
• Security Mechanism: Uses a repeating keyword where each key letter represents a distinct shift.
• Cryptanalysis: Broken by Friedrich Kasiski in 1863 using periodic repetition analysis.

========================================================================================
4. RAIL FENCE CIPHER (Geometric Zig-Zag Transposition)
========================================================================================
• Classification: Transposition (Permutation) Cipher.
• Mechanism: Characters travel diagonally across d depth rails in a zig-zag trajectory.
• Property: Character frequencies are preserved 100%; only spatial positions change.

========================================================================================
5. COLUMNAR TRANSPOSITION CIPHER (Keyed Matrix Permutation)
========================================================================================
• Classification: Keyed Permutation Cipher.
• Operation:
    1. Plaintext is written horizontally in rows matching keyword length.
    2. Columns are extracted in the alphabetical sequence of the keyword letters.
• Shannon's Criterion: Provides strong Diffusion (spreading plaintext statistics).
"""
        txt_theory.insert("1.0", theory_content)
        txt_theory.config(state="disabled")


# ======================================================================================
# APPLICATION LAUNCHER
# ======================================================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = CryptoSimulatorApp(root)
    root.mainloop()
