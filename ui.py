import tkinter as tk
from storage import save_to_db
import logging
from tkinter import filedialog, messagebox
from data_loader import load_data
from reports import report_by_period, export_csv, export_excel
import pandas as pd

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Учет продаж")

        self.df = None
        self.current_report_df = None  

        # Кнопки
        tk.Button(root, text="Загрузить CSV", command=self.load_file).pack(pady=5)
        tk.Button(root, text="Показать отчет", command=self.show_report).pack(pady=5)
        tk.Button(root, text="Экспорт CSV", command=self.export_csv).pack(pady=5)
        tk.Button(root, text="Экспорт Excel", command=self.export_excel).pack(pady=5)

        # поле выводв
        self.text = tk.Text(root, height=15, width=60)
        self.text.pack()

        # фильтры
        tk.Label(root, text="Дата от (YYYY-MM-DD)").pack()
        self.start_entry = tk.Entry(root)
        self.start_entry.pack()

        tk.Label(root, text="Дата до").pack()
        self.end_entry = tk.Entry(root)
        self.end_entry.pack()

        tk.Label(root, text="Продукт").pack()
        self.product_entry = tk.Entry(root)
        self.product_entry.pack()

        tk.Label(root, text="Регион").pack()
        self.region_entry = tk.Entry(root)
        self.region_entry.pack()

    def load_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            try:
                self.df = load_data(file_path)
                save_to_db(self.df)
                logging.info("Файл загружен")
                messagebox.showinfo("Успех", "Файл загружен")

                self.show_report()  # автообновление

            except Exception as e:
                logging.error(f"Ошибка: {e}")
                messagebox.showerror("Ошибка", str(e))

    def show_report(self):
        if self.df is None:
            messagebox.showerror("Ошибка", "Нет данных")
            return

        try:
            start = self.start_entry.get().strip()
            end = self.end_entry.get().strip()
            product = self.product_entry.get().strip()
            region = self.region_entry.get().strip()

            df = self.df.copy()

            # проверка дат
            if start:
                try:
                    start = pd.to_datetime(start)
                except:
                    messagebox.showerror("Ошибка", "Неверный формат даты 'от'")
                    return

            if end:
                try:
                    end = pd.to_datetime(end)
                except:
                    messagebox.showerror("Ошибка", "Неверный формат даты 'до'")
                    return

            # нормализация регистра
            if product:
                df = df[df['product'].str.lower() == product.lower()]

            if region:
                df = df[df['region'].str.lower() == region.lower()]

            # фильтр по дате
            if start and end:
                df = df[(df['date'] >= start) & (df['date'] <= end)]

            if df.empty:
                messagebox.showinfo("Результат", "Нет данных по заданным фильтрам")
                return

            report = report_by_period(df, df['date'].min(), df['date'].max())

            self.text.delete(1.0, tk.END)

            self.text.insert(tk.END, "=== ОТЧЕТ ===\n")
            for k, v in report.items():
                self.text.insert(tk.END, f"{k}: {v:,.2f}\n")

            logging.info("Отчет сформирован")
            self.current_report_df = df

        except Exception as e:
            logging.error(f"Ошибка отчета: {e}")
            messagebox.showerror("Ошибка", str(e))

    def export_csv(self):
        if self.current_report_df is None:
            messagebox.showerror("Ошибка", "Сначала сформируйте отчет")
            return

        export_csv(self.current_report_df)
        logging.info("Экспорт CSV")
        messagebox.showinfo("Успех", "CSV отчет сохранен")

    def export_excel(self):
        if self.current_report_df is None:
            messagebox.showerror("Ошибка", "Сначала сформируйте отчет")
            return

        export_excel(self.current_report_df)
        logging.info("Экспорт Excel")
        messagebox.showinfo("Успех", "Excel отчет сохранен")