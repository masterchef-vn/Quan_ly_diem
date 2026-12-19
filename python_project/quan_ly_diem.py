"""Quản lý điểm học tập - tkinter. Chạy: python quan_ly_diem.py
Dữ liệu lưu trong diem.json, nằm cùng thư mục với file này."""
import json
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

FILE = Path(__file__).with_name("diem.json")
# Thang điểm của PTIT: (điểm hệ 10 tối thiểu, điểm chữ, điểm hệ 4)
SCALE = [(9.0, "A+", 4.0), (8.5, "A", 3.7), (8.0, "B+", 3.5), (7.0, "B", 3.0), (6.5, "C+", 2.5),
         (5.5, "C", 2.0), (5.0, "D+", 1.5), (4.0, "D", 1.0), (0, "F", 0.0)]
RANKS = [(3.6, "Xuất sắc"), (3.2, "Giỏi"), (2.5, "Khá"), (2.0, "Trung bình"), (1.0, "Yếu"), (0, "Kém")]


def convert(score):
    """Đổi điểm hệ 10 sang (điểm chữ, điểm hệ 4)."""
    for minimum, letter, point4 in SCALE:
        if score >= minimum:
            return letter, point4


def rank(gpa4):
    """Xếp loại học lực theo GPA hệ 4."""
    return next(name for minimum, name in RANKS if gpa4 >= minimum)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Quản lý điểm học tập")
        self.courses = self.load()
        self.name, self.credits, self.score = tk.StringVar(), tk.StringVar(), tk.StringVar()
        self.build()
        self.refresh()

    def load(self):
        try:
            return json.loads(FILE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []                    # chưa có file hoặc file hỏng thì bắt đầu từ danh sách rỗng

    def save(self):
        FILE.write_text(json.dumps(self.courses, ensure_ascii=False, indent=2), encoding="utf-8")

    def build(self):
        form = ttk.LabelFrame(self, text="Thêm môn học", padding=8)
        form.pack(fill="x", padx=10, pady=8)
        fields = [("Tên môn", self.name, 24), ("Tín chỉ", self.credits, 6), ("Điểm (hệ 10)", self.score, 10)]
        for col, (label, var, width) in enumerate(fields):
            ttk.Label(form, text=label).grid(row=0, column=col, sticky="w", padx=4)
            ttk.Entry(form, textvariable=var, width=width).grid(row=1, column=col, padx=4)
        ttk.Button(form, text="Thêm", command=self.add).grid(row=1, column=3, padx=8)
        self.bind("<Return>", lambda event: self.add())

        cols = ("name", "credits", "score", "letter", "point4")
        heads = ("Môn học", "Tín chỉ", "Điểm 10", "Điểm chữ", "Điểm 4")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", height=10)
        for col, head in zip(cols, heads):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=220 if col == "name" else 80,
                             anchor="w" if col == "name" else "center")
        self.tree.tag_configure("fail", foreground="red")     # môn điểm F hiện màu đỏ
        self.tree.pack(fill="both", expand=True, padx=10)

        bottom = ttk.Frame(self, padding=10)
        bottom.pack(fill="x")
        ttk.Button(bottom, text="Xoá môn đã chọn", command=self.delete).pack(side="left")
        self.summary = ttk.Label(bottom, font=("Helvetica", 11, "bold"))
        self.summary.pack(side="right")

    def add(self):
        name = self.name.get().strip()
        try:
            credits, score = int(self.credits.get()), float(self.score.get().replace(",", "."))
        except ValueError:
            return messagebox.showwarning("Sai dữ liệu", "Tín chỉ phải là số nguyên, điểm phải là số.")
        if not name or credits <= 0 or not 0 <= score <= 10:
            return messagebox.showwarning("Sai dữ liệu", "Cần có tên môn, tín chỉ > 0 và điểm từ 0 đến 10.")
        self.courses.append({"name": name, "credits": credits, "score": score})
        self.save()
        for var in (self.name, self.credits, self.score):
            var.set("")
        self.refresh()

    def delete(self):
        selected = self.tree.selection()
        if selected and messagebox.askyesno("Xác nhận", f"Xoá {len(selected)} môn đã chọn?"):
            for index in sorted(map(int, selected), reverse=True):   # xoá từ cuối để không lệch vị trí
                del self.courses[index]
            self.save()
            self.refresh()

    def refresh(self):
        """Vẽ lại bảng và tính lại GPA."""
        self.tree.delete(*self.tree.get_children())
        for i, course in enumerate(self.courses):
            letter, point4 = convert(course["score"])
            self.tree.insert("", "end", iid=str(i), tags=("fail",) if letter == "F" else (),
                             values=(course["name"], course["credits"], course["score"], letter, point4))
        total = sum(c["credits"] for c in self.courses)
        if total == 0:
            self.summary.config(text="Chưa có môn học nào")
            return
        gpa10 = sum(c["credits"] * c["score"] for c in self.courses) / total
        gpa4 = sum(c["credits"] * convert(c["score"])[1] for c in self.courses) / total
        self.summary.config(text=f"Tín chỉ: {total}   GPA hệ 10: {gpa10:.2f}   "
                                 f"GPA hệ 4: {gpa4:.2f}   Xếp loại: {rank(gpa4)}")


if __name__ == "__main__":
    App().mainloop()
