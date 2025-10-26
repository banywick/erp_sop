# build.py
import PyInstaller.__main__
import os
import sys

def build_app():
    # Проверяем существование иконки
    icon_path = "icon.ico"
    if not os.path.exists(icon_path):
        print("⚠️  Внимание: Файл icon.ico не найден!")
        print("Создайте иконку и сохраните как icon.ico в папке с проектом")
        return
    
    print("🚀 Начинаем сборку приложения...")
    
    # Параметры для PyInstaller
    params = [
        'main.py',               # Главный файл
        '--name=BoltGenerator',  # Имя приложения
        '--windowed',            # Без консоли
        '--onefile',             # Один EXE файл
        f'--icon={icon_path}',   # Иконка
        '--add-data=logic.py;.', # Добавляем logic.py
        '--clean',               # Очистка перед сборкой
        '--noconfirm',           # Без подтверждения перезаписи
    ]
    
    try:
        PyInstaller.__main__.run(params)
        print("✅ Сборка завершена успешно!")
        print("📁 EXE файл находится в папке 'dist'")
    except Exception as e:
        print(f"❌ Ошибка при сборке: {e}")

if __name__ == "__main__":
    build_app()