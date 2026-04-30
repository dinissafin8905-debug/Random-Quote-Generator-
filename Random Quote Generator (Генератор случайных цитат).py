import json
import random
import os
from tkinter import *
from tkinter import ttk, messagebox

class QuoteGenerator:
    def __init__(self, r):
        self.r = r
        self.r.title("Генератор цитат")
        self.r.geometry("800x600")
        
        # Список цитат
        self.q = [
            {"t": "Будь изменением, которое хочешь видеть в мире", "a": "Махатма Ганди", "tm": "мотивация"},
            {"t": "Жизнь - это то, что с тобой происходит, пока ты строишь планы", "a": "Джон Леннон", "tm": "жизнь"},
            {"t": "Люби то, что делаешь", "a": "Стив Джобс", "tm": "работа"},
            {"t": "Не останавливайся", "a": "Конфуций", "tm": "мотивация"},
            {"t": "Знание - сила", "a": "Бэкон", "tm": "образование"},
            {"t": "Всё гениальное просто", "a": "Эйнштейн", "tm": "мудрость"},
        ]
        
        self.h = []  # история
        self.f = "history.json"  # файл
        
        self.load()
        self.make()
        self.upd()
    
    def make(self):
        # Рамка с цитатой
        f1 = LabelFrame(self.r, text="Текущая цитата", padx=10, pady=10)
        f1.pack(pady=10, padx=10, fill="x")
        
        self.l = Label(f1, text="Нажми кнопку!", wraplength=700, font=("Arial", 12))
        self.l.pack(pady=20)
        
        self.b1 = Button(f1, text="Сгенерировать цитату", command=self.gen, bg="blue", fg="white")
        self.b1.pack(pady=10)
        
        # Рамка для добавления
        f2 = LabelFrame(self.r, text="Добавить свою цитату", padx=10, pady=10)
        f2.pack(pady=5, padx=10, fill="x")
        
        Label(f2, text="Текст:").grid(row=0, column=0)
        self.t1 = Text(f2, height=3, width=50)
        self.t1.grid(row=0, column=1, padx=5, pady=5)
        
        Label(f2, text="Автор:").grid(row=1, column=0)
        self.e1 = Entry(f2, width=30)
        self.e1.grid(row=1, column=1, padx=5, pady=5)
        
        Label(f2, text="Тема:").grid(row=2, column=0)
        self.e2 = Entry(f2, width=20)
        self.e2.grid(row=2, column=1, padx=5, pady=5)
        
        self.b2 = Button(f2, text="Добавить", command=self.add, bg="green", fg="white")
        self.b2.grid(row=3, column=0, columnspan=2, pady=10)
        
        # Рамка для фильтров
        f3 = LabelFrame(self.r, text="Фильтры", padx=10, pady=10)
        f3.pack(pady=5, padx=10, fill="x")
        
        Label(f3, text="Автор:").grid(row=0, column=0)
        self.f_a = Entry(f3, width=20)
        self.f_a.grid(row=0, column=1, padx=5)
        self.f_a.bind("<KeyRelease>", self.och)
        
        Label(f3, text="Тема:").grid(row=0, column=2)
        self.f_t = Entry(f3, width=20)
        self.f_t.grid(row=0, column=3, padx=5)
        self.f_t.bind("<KeyRelease>", self.och)
        
        self.b3 = Button(f3, text="Сбросить", command=self.clr)
        self.b3.grid(row=0, column=4, padx=10)
        
        # Таблица истории
        f4 = LabelFrame(self.r, text="История", padx=10, pady=10)
        f4.pack(pady=5, padx=10, fill="both", expand=True)
        
        self.tbl = ttk.Treeview(f4, columns=("t", "a", "tm"), show="headings")
        self.tbl.heading("t", text="Цитата")
        self.tbl.heading("a", text="Автор")
        self.tbl.heading("tm", text="Тема")
        
        self.tbl.column("t", width=400)
        self.tbl.column("a", width=150)
        self.tbl.column("tm", width=150)
        self.tbl.pack(fill="both", expand=True)
        
        self.b4 = Button(f4, text="Очистить историю", command=self.clr_h, bg="orange", fg="white")
        self.b4.pack(pady=5)
    
    def gen(self):
        n = random.randint(0, len(self.q) - 1)
        c = self.q[n]
        
        t = f"«{c['t']}»\n\n- {c['a']}  (Тема: {c['tm']})"
        self.l.config(text=t)
        
        self.h.append(c)
        self.save()
        self.upd()
    
    def add(self):
        t = self.t1.get("1.0", END).strip()
        a = self.e1.get().strip()
        tm = self.e2.get().strip()
        
        if t == "":
            messagebox.showerror("Ошибка", "Текст не может быть пустым!")
            return
        if a == "":
            messagebox.showerror("Ошибка", "Автор не может быть пустым!")
            return
        if tm == "":
            messagebox.showerror("Ошибка", "Тема не может быть пустой!")
            return
        
        self.q.append({"t": t, "a": a, "tm": tm})
        
        self.t1.delete("1.0", END)
        self.e1.delete(0, END)
        self.e2.delete(0, END)
        
        messagebox.showinfo("Успех", f"Добавлено! Теперь {len(self.q)} цитат")
    
    def upd(self):
        # Очищаем таблицу
        for i in self.tbl.get_children():
            self.tbl.delete(i)
        
        af = self.f_a.get().strip().lower()
        tf = self.f_t.get().strip().lower()
        
        # Фильтруем
        res = []
        for c in self.h:
            if af != "":
                if af not in c["a"].lower():
                    continue
            if tf != "":
                if tf not in c["tm"].lower():
                    continue
            res.append(c)
        
        # Показываем
        for c in res:
            self.tbl.insert("", END, values=(c["t"], c["a"], c["tm"]))
    
    def och(self, e):
        self.upd()
    
    def clr(self):
        self.f_a.delete(0, END)
        self.f_t.delete(0, END)
        self.upd()
    
    def clr_h(self):
        if messagebox.askyesno("Подтверждение", "Очистить историю?"):
            self.h = []
            self.save()
            self.upd()
            messagebox.showinfo("Успех", "История очищена!")
    
    def load(self):
        if os.path.exists(self.f):
            try:
                f = open(self.f, "r", encoding="utf-8")
                self.h = json.load(f)
                f.close()
            except:
                self.h = []
    
    def save(self):
        f = open(self.f, "w", encoding="utf-8")
        json.dump(self.h, f, ensure_ascii=False, indent=4)
        f.close()

# Запуск
r = Tk()
app = QuoteGenerator(r)
r.mainloop()
