import customtkinter as ctk
from pyswip import Prolog

prolog = Prolog()
prolog.consult("career_expert.pl")

# 1. QUESTIONS
questions = [
    ("What interests you the most?", {
        "a": ("Science, Mathematics and Physics", ["mathematics", "physics"]),
        "b": ("Healthcare and Helping People", ["biology", "healthcare", "helping_people"]),
        "c": ("Business and Management", ["business", "management", "marketing"]),
        "d": ("Technology and Computers", ["technology", "programming"]),
        "e": ("Art, Design and Creativity", ["art", "design", "creativity"]),
        "f": ("Communication and Media", ["communication", "journalism", "content_creation"])
    }),
    ("How do you prefer to solve problems?", {
        "a": ("Using logic and calculations", ["logical_thinking", "analytical_thinking"]),
        "b": ("Understanding people and their needs", ["communication", "observation"]),
        "c": ("Planning and making decisions", ["decision_making", "leadership"]),
        "d": ("Creating new ideas and solutions", ["creativity", "innovation"])
    }),
    ("What type of work environment do you prefer?", {
        "a": ("Working with machines and equipment", ["hands_on", "technical_skills"]),
        "b": ("Working directly with people", ["direct_contact", "teamwork"]),
        "c": ("Working with computers and data", ["computer_based", "data_analysis"]),
        "d": ("Working in a creative environment", ["creative_environment", "visual_thinking"])
    }),
    ("Which description matches your personality?", {
        "a": ("Logical and analytical", ["logical", "analytical_thinking"]),
        "b": ("Patient and caring", ["patient", "caring"]),
        "c": ("Ambitious and a natural leader", ["ambitious", "leadership"]),
        "d": ("Creative and imaginative", ["creative", "imaginative"]),
        "e": ("Social and communicative", ["social", "communication"])
    }),
    ("Which activity would you enjoy the most?", {
        "a": ("Building or designing something", ["design", "innovation", "technical_skills"]),
        "b": ("Researching scientific topics", ["research", "biology", "physics"]),
        "c": ("Creating a business project", ["business", "management"]),
        "d": ("Developing an application", ["programming", "technology"]),
        "e": ("Creating videos or visual content", ["content_creation", "creativity"])
    })
]

# 2. CALL PROLOG
def calculate_recommendations(features_list):
    unique_features = list(set(features_list))
    query = f"run([{','.join(unique_features)}], Results)"
    output = list(prolog.query(query))

    results = []
    if output:
        for item in output[0]["Results"]:
            parts = str(item).split(", [")
            matched = [m.strip().strip("'") for m in parts[1].rstrip("])").split(",") if m.strip()]
            score_str, spec_str = parts[0].replace("-(", "").replace(")", "").split(",", 1)
            results.append({
                "specialization": spec_str.strip().strip("'"),
                "score": float(score_str.strip()),
                "matched_features": matched
            })
    return results

# 3. GUI DESIGN
ctk.set_appearance_mode("dark")

class CareerGuidanceApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Career Guidance System")
        self.geometry("1000x650")
        self.configure(fg_color="#0B1020")
        self.current_q = 0
        self.answers = {}
        self.main_frame = ctk.CTkFrame(self, fg_color="#0B1020")
        self.main_frame.pack(fill="both", expand=True)
        self.show_welcome()

    def clear(self):
        for w in self.main_frame.winfo_children():
            w.destroy()

    def show_welcome(self):
        self.clear()
        ctk.CTkLabel(self.main_frame, text="Discover Your\nPerfect Career Path", font=("Arial", 44, "bold"), text_color="#FFFFFF").pack(pady=(140, 20))
        ctk.CTkLabel(self.main_frame, text="Answer 5 quick questions powered by Prolog Logic Engine", font=("Arial", 16), text_color="#A1A1AA").pack(pady=10)
        ctk.CTkButton(self.main_frame, text="GET STARTED →", font=("Arial", 16, "bold"), width=220, height=50, fg_color="#7C3AED", command=self.start).pack(pady=40)

    def start(self):
        self.current_q = 0
        self.answers = {}
        self.show_question()

    def show_question(self):
        self.clear()
        q_text, options = questions[self.current_q]
        total = len(questions)

        ctk.CTkLabel(self.main_frame, text=f"QUESTION {self.current_q + 1} OF {total}", font=("Arial", 13, "bold"), text_color="#A78BFA").pack(pady=(35, 10))
        progress = ctk.CTkProgressBar(self.main_frame, width=800, progress_color="#8B5CF6")
        progress.pack(pady=10)
        progress.set((self.current_q + 1) / total)

        ctk.CTkLabel(self.main_frame, text=q_text, font=("Arial", 28, "bold"), text_color="#FFFFFF").pack(pady=(35, 25))

        selected = self.answers.get(self.current_q)
        for key, (opt_text, _) in options.items():
            is_sel = (key == selected)
            ctk.CTkButton(
                self.main_frame, text=f"   {key.upper()})   {opt_text}", font=("Arial", 15), height=50, anchor="w",
                fg_color="#38266B" if is_sel else "#171E32", border_width=2 if is_sel else 1,
                border_color="#A78BFA" if is_sel else "#30384F",
                command=lambda k=key: self.select(k)
            ).pack(fill="x", padx=120, pady=6)

        nav = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        nav.pack(side="bottom", fill="x", padx=120, pady=30)
        ctk.CTkButton(nav, text="← BACK", width=130, height=40, fg_color="#252B40", state="normal" if self.current_q > 0 else "disabled", command=self.prev_q).pack(side="left")
        ctk.CTkButton(nav, text="NEXT →" if self.current_q + 1 < total else "FINISH", width=150, height=40, fg_color="#7C3AED", command=self.next_q).pack(side="right")

    def select(self, key):
        self.answers[self.current_q] = key
        self.show_question()

    def prev_q(self):
        self.current_q -= 1
        self.show_question()

    def next_q(self):
        if self.current_q not in self.answers:
            return
        if self.current_q + 1 < len(questions):
            self.current_q += 1
            self.show_question()
        else:
            all_features = []
            for q_idx, ans_key in self.answers.items():
                all_features.extend(questions[q_idx][1][ans_key][1])
            self.show_results(calculate_recommendations(all_features))

    def show_results(self, results):
        self.clear()
        ctk.CTkLabel(self.main_frame, text="TOP 3 CAREER MATCHES", font=("Arial", 30, "bold"), text_color="#FFFFFF").pack(pady=(35, 20))

        for i, res in enumerate(results[:3], 1):
            card = ctk.CTkFrame(self.main_frame, fg_color="#171E32", corner_radius=12, border_width=1, border_color="#30384F")
            card.pack(fill="x", padx=120, pady=8)
            ctk.CTkLabel(card, text=f"#{i}  {res['specialization']}  —  {res['score']}%", font=("Arial", 18, "bold"), text_color="#C4B5FD").pack(anchor="w", padx=20, pady=(12, 4))
            ctk.CTkLabel(card, text=f"Matched: {', '.join(res['matched_features'])}", font=("Arial", 13), text_color="#94A3B8").pack(anchor="w", padx=20, pady=(0, 12))

        ctk.CTkButton(self.main_frame, text="TRY AGAIN", width=160, height=45, fg_color="#7C3AED", command=self.show_welcome).pack(pady=25)

if __name__ == "__main__":
    CareerGuidanceApp().mainloop()
