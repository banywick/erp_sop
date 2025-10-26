# main.py
import tkinter as tk
from tkinter import ttk, messagebox
from logic import BoltGenerator, BoltParameters

class BoltGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор обозначений винтов")
        self.root.geometry("1000x700")  # Уменьшили высоту окна
        self.root.configure(bg='#f0f0f0')
        
        self.generator = BoltGenerator()
        self.setup_styles()
        self.setup_ui()
    
    def setup_styles(self):
        """Настраивает стили для цветового выделения"""
        style = ttk.Style()
        
        # Стили для разных типов стандартов
        style.configure('variant_din.Treeview', rowbackground='#e8ffe8')  # Зеленый для DIN
        style.configure('variant_gost.Treeview', rowbackground='#e8f4fd')  # Голубой для ГОСТ
        style.configure('variant_iso.Treeview', rowbackground='#f8e8ff')  # Фиолетовый для ISO
    
    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Настройка веса строк и столбцов для растягивания
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Заголовок и кнопка "О программе"
        header_frame = ttk.Frame(main_frame)
        header_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        header_frame.columnconfigure(0, weight=1)
        
        title_label = ttk.Label(header_frame, text="Генератор обозначений винтов", 
                            font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, sticky=tk.W)
        
        # Кнопка "О программе" в правом верхнем углу
        about_btn = ttk.Button(header_frame, text="О программе", 
                            command=self.show_about, width=15)
        about_btn.grid(row=0, column=1, sticky=tk.E)
        
        # ОБЛАСТЬ 1: Ввод стандартов
        standards_frame = ttk.LabelFrame(main_frame, text="Стандарты (через запятую в порядке: DIN, ГОСТ, ISO)", padding="10")
        standards_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        standards_frame.columnconfigure(0, weight=1)
        
        # Поле ввода стандартов
        self.standards_var = tk.StringVar()
        standards_entry = ttk.Entry(standards_frame, textvariable=self.standards_var, font=('Arial', 11))
        standards_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Подсказка для стандартов
        help_label1 = ttk.Label(standards_frame, text="Пример: 912,11738,4762 (DIN,ГОСТ,ISO)", 
                            font=('Arial', 9), foreground='gray')
        help_label1.grid(row=1, column=0, sticky=tk.W)
        
        
        # Кнопка сохранения стандартов
        self.save_standards_btn = ttk.Button(standards_frame, text="Сохранить стандарты", 
                                        command=self.save_standards)
        self.save_standards_btn.grid(row=3, column=0, pady=(10, 0))
        
        # ОБЛАСТЬ 2: Ввод параметров винта
        params_frame = ttk.LabelFrame(main_frame, text="Параметры винта", padding="10")
        params_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 10))
        
        # Поля ввода параметров
        ttk.Label(params_frame, text="M").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.m_size_var = tk.StringVar()
        m_entry = ttk.Entry(params_frame, textvariable=self.m_size_var, width=10)
        m_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 15))
        
        ttk.Label(params_frame, text="X").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.x_size_var = tk.StringVar()
        x_entry = ttk.Entry(params_frame, textvariable=self.x_size_var, width=10)
        x_entry.grid(row=0, column=3, sticky=tk.W, padx=(0, 15))
        
        ttk.Label(params_frame, text="Прочность 1:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.strength1_var = tk.StringVar()
        strength1_entry = ttk.Entry(params_frame, textvariable=self.strength1_var, width=10)
        strength1_entry.grid(row=0, column=5, sticky=tk.W, padx=(0, 15))
        
        ttk.Label(params_frame, text="Прочность 2:").grid(row=0, column=6, sticky=tk.W, padx=(0, 5))
        self.strength2_var = tk.StringVar()
        strength2_entry = ttk.Entry(params_frame, textvariable=self.strength2_var, width=10)
        strength2_entry.grid(row=0, column=7, sticky=tk.W)
        
        
        # Кнопка генерации
        self.generate_btn = ttk.Button(params_frame, text="Сгенерировать варианты", 
                                    command=self.generate_variants)
        self.generate_btn.grid(row=2, column=0, columnspan=8, pady=(10, 0))
        
        # ОБЛАСТЬ 3: Легенда типов стандартов (простая, без фильтров)
        legend_frame = ttk.LabelFrame(main_frame, text="Типы стандартов", padding="10")
        legend_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 5))
        
        # Создаем простую легенду
        self.create_simple_legend(legend_frame)
        
        # ОБЛАСТЬ 4: Вывод результатов
        output_frame = ttk.LabelFrame(main_frame, text="Сгенерированные варианты", padding="10")
        output_frame.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        main_frame.rowconfigure(4, weight=1)
        
        # Таблица для вывода результатов
        columns = ('description', 'display', 'copy')
        self.tree = ttk.Treeview(output_frame, columns=columns, show='headings', height=15)
        
        # Настройка столбцов
        self.tree.heading('description', text='Тип стандарта и формат')
        self.tree.heading('display', text='Обозначение винта')
        self.tree.heading('copy', text='Действие')
        
        self.tree.column('description', width=300, anchor=tk.W)
        self.tree.column('display', width=500, anchor=tk.W)
        self.tree.column('copy', width=100, anchor=tk.CENTER)
        
        # Scrollbar для таблицы
        scrollbar = ttk.Scrollbar(output_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Привязка события двойного клика
        self.tree.bind('<Double-1>', self.on_double_click)
        
        # Статус бар
        self.status_var = tk.StringVar()
        self.status_var.set("Готов к работе. Сначала сохраните стандарты.")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
    
    def create_simple_legend(self, parent_frame):
        """Создает простую легенду без фильтров"""
        variant_descriptions = self.generator.get_variant_descriptions()
        
        for i, (short, full, style_name) in enumerate(variant_descriptions):
            col = i
            
            # Цветной квадратик
            color_canvas = tk.Canvas(parent_frame, width=20, height=20, 
                                bg=self.get_color_for_style(style_name), 
                                highlightthickness=1, 
                                highlightbackground='#cccccc')
            color_canvas.grid(row=0, column=col*2, padx=(10, 5), pady=2, sticky=tk.W)
            
            # Описание
            desc_label = ttk.Label(parent_frame, text=full, font=('Arial', 9))
            desc_label.grid(row=0, column=col*2+1, padx=(0, 20), pady=2, sticky=tk.W)
    
    def get_color_for_style(self, style_name):
        """Возвращает цвет для стиля"""
        colors = {
            'variant_din': '#e8ffe8',  # Зеленый для DIN
            'variant_gost': '#e8f4fd',  # Голубой для ГОСТ
            'variant_iso': '#f8e8ff'   # Фиолетовый для ISO
        }
        return colors.get(style_name, '#ffffff')
    
    def show_about(self):
        """Показывает информацию о программе"""
        about_text = """
Генератор обозначений винтов

Версия: 2.1
Разработано: Системный администратор
            ОКБТСП/Белоус Алексей

📞 Контакты:
• Email: belousan@okbtsp.com

⚙️ Функциональность:
• Генерация обозначений винтов по стандартам
• Поддержка 3 типов стандартов: DIN, ГОСТ, ISO
• Автоматическое определение формата для каждого стандарта
• Удобное копирование в буфер обмена

📋 Соответствие стандартов:
• DIN - AA формат (м-английская, х-английский)
• ГОСТ - Р без х (м-русская) без х
• ISO - РР формат (м-русская, х-русская)

🎛️ Параметры ввода:
• M и X размеры - обязательные поля
• Прочность 1 и 2 - необязательные поля
• Можно вводить только размеры или размеры с прочностью

📄 Лицензия: Бесплатное программное обеспечение

Благодарим за использование нашей программы!
        """
        
        about_window = tk.Toplevel(self.root)
        about_window.title("О программе")
        about_window.geometry("500x500")
        about_window.resizable(False, False)
        about_window.transient(self.root)
        about_window.grab_set()
        
        # Центрирование окна
        about_window.update_idletasks()
        x = (about_window.winfo_screenwidth() // 2) - (500 // 2)
        y = (about_window.winfo_screenheight() // 2) - (500 // 2)
        about_window.geometry(f"500x500+{x}+{y}")
        
        # Основной фрейм
        about_frame = ttk.Frame(about_window, padding="20")
        about_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        title_label = ttk.Label(about_frame, text="Генератор обозначений винтов", 
                            font=('Arial', 16, 'bold'))
        title_label.pack(pady=(0, 15))
        
        # Версия
        version_label = ttk.Label(about_frame, text="Версия 2.1", 
                                font=('Arial', 12))
        version_label.pack(pady=(0, 10))
        
        # Текст информации
        info_text = tk.Text(about_frame, wrap=tk.WORD, width=50, height=20, 
                        font=('Arial', 10), bg=about_window.cget('bg'), 
                        relief=tk.FLAT, padx=10, pady=10)
        info_text.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        info_text.insert(tk.END, about_text.strip())
        info_text.config(state=tk.DISABLED)  # Делаем текст только для чтения
        
        # Кнопка закрытия
        close_btn = ttk.Button(about_frame, text="Закрыть", 
                            command=about_window.destroy)
        close_btn.pack()
    
    def save_standards(self):
        """Сохраняет стандарты"""
        standards_text = self.standards_var.get().strip()
        if not standards_text:
            messagebox.showwarning("Предупреждение", "Введите стандарты через запятую!")
            return
        
        self.generator.parse_standards_input(standards_text)
        standards_count = self.generator.get_standards_count()
        standards_info = self.generator.get_standards_info()
        
        self.status_var.set(f"Сохранено стандартов: {standards_count}. {standards_info}")
        messagebox.showinfo("Успех", f"Стандарты сохранены!\n{standards_info}")
    
    def generate_variants(self):
        """Генерирует варианты на основе введенных параметров"""
        # Проверяем, есть ли стандарты
        if self.generator.get_standards_count() == 0:
            messagebox.showwarning("Предупреждение", "Сначала сохраните стандарты!")
            return
        
        # Проверяем обязательные параметры
        m_size = self.m_size_var.get().strip()
        x_size = self.x_size_var.get().strip()
        
        if not all([m_size, x_size]):
            messagebox.showwarning("Предупреждение", "Заполните обязательные параметры (M и X размеры)!")
            return
        
        # Создаем параметры
        params = BoltParameters(
            m_size=m_size,
            x_size=x_size,
            strength1=self.strength1_var.get().strip(),
            strength2=self.strength2_var.get().strip()
        )
        
        # Обновляем вывод
        self.update_output(params)
        
        standards_count = self.generator.get_standards_count()
        variants_count = len(self.generator.generate_variants(params))
        self.status_var.set(f"Сгенерировано вариантов: {variants_count}")
    
    def update_output(self, params: BoltParameters):
        """Обновляет область вывода"""
        # Очищаем текущие данные
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Генерируем новые варианты
        variants = self.generator.generate_variants(params)
        
        # Заполняем таблицу с цветовым выделением
        for variant in variants:
            item_id = self.tree.insert('', tk.END, 
                                    values=(variant.description, variant.display_text, "📋 Копировать"),
                                    tags=(variant.variant_type,))
            
            # Применяем стиль к строке
            self.tree.tag_configure(variant.variant_type, 
                                background=self.get_color_for_style(variant.variant_type))
    
    def on_double_click(self, event):
        """Обрабатывает двойной клик по строке для копирования"""
        item = self.tree.selection()[0] if self.tree.selection() else None
        if item:
            item_index = self.tree.index(item)
            
            # Регенерируем варианты для получения актуальных данных
            m_size = self.m_size_var.get().strip()
            x_size = self.x_size_var.get().strip()
            
            if all([m_size, x_size]):
                params = BoltParameters(
                    m_size=m_size,
                    x_size=x_size,
                    strength1=self.strength1_var.get().strip(),
                    strength2=self.strength2_var.get().strip()
                )
                variants = self.generator.generate_variants(params)
                
                if item_index < len(variants):
                    copy_text = variants[item_index].copy_text
                    self.root.clipboard_clear()
                    self.root.clipboard_append(copy_text)
                    self.status_var.set(f"Скопировано: {copy_text}")
                    
                    # Временное выделение
                    self.tree.set(item, 'copy', '✓ Скопировано!')
                    self.root.after(1000, lambda: self.tree.set(item, 'copy', "📋 Копировать"))

def main():
    root = tk.Tk()
    app = BoltGeneratorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()