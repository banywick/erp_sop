# logic.py
from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Standard:
    code: str
    standard_type: str  # 'din', 'gost', 'iso'

@dataclass
class BoltParameters:
    m_size: str  # 8
    x_size: str  # 65
    strength1: str  # 8 (необязательное)
    strength2: str  # 8 (необязательное)

@dataclass
class GeneratedVariant:
    display_text: str
    copy_text: str
    description: str
    variant_type: str

class BoltGenerator:
    def __init__(self):
        self.standards = []
    
    def add_standard(self, standard_code: str, standard_type: str) -> None:
        """Добавляет новый стандарт с указанием типа"""
        standard = Standard(standard_code.strip(), standard_type.strip().lower())
        if standard.code and standard not in self.standards:
            self.standards.append(standard)
    
    def parse_standards_input(self, input_text: str) -> None:
        """Парсит строку со стандартами в порядке: din, гост, iso"""
        standards_list = [s.strip() for s in input_text.split(',') if s.strip()]
        self.standards.clear()
        
        if len(standards_list) >= 1:
            self.add_standard(standards_list[0], 'din')
        if len(standards_list) >= 2:
            self.add_standard(standards_list[1], 'gost')
        if len(standards_list) >= 3:
            self.add_standard(standards_list[2], 'iso')
    
    def get_variant_descriptions(self) -> List[Tuple[str, str, str]]:
        """Возвращает описания всех вариантов"""
        return [
            ("DIN", "DIN - АА (м-английская, х-английский)", "variant_din"),
            ("ГОСТ", "ГОСТ - Р (м-русская) без х", "variant_gost"),
            ("ISO", "ISO - РР (м-русская, х-русская)", "variant_iso")
        ]
    
    def get_standard_type_name(self, standard_type: str) -> str:
        """Возвращает читаемое имя типа стандарта"""
        type_names = {
            'din': 'DIN',
            'gost': 'ГОСТ', 
            'iso': 'ISO'
        }
        return type_names.get(standard_type, standard_type)
    
    def format_strength(self, strength1: str, strength2: str) -> str:
        """Форматирует прочность для отображения"""
        parts = []
        if strength1:
            parts.append(strength1)
        if strength2:
            parts.append(strength2)
        return " ".join(parts)
    
    def generate_variants(self, params: BoltParameters) -> List[GeneratedVariant]:
        """Генерирует варианты для всех стандартов с заданными параметрами"""
        variants = []
        
        # Форматируем прочность
        strength_display = self.format_strength(params.strength1, params.strength2)
        strength_copy = self.format_strength(params.strength1, params.strength2)
        
        for standard in self.standards:
            if standard.standard_type == 'din':
                # DIN: АА (м-английская, х-английский)
                display_text = f"винт m{params.m_size} x{params.x_size} {standard.code}"
                copy_text = f"винт m{params.m_size} x{params.x_size} {standard.code}"
                
                if strength_display:
                    display_text += f" {strength_display}"
                    copy_text += f" {strength_copy}"
                
                variants.append(GeneratedVariant(
                    display_text=display_text,
                    copy_text=copy_text,
                    description=f"DIN {standard.code} - АА (м-английская, х-английский)",
                    variant_type="variant_din"
                ))
            
            elif standard.standard_type == 'gost':
                # ГОСТ: Р (м-русская) без х
                display_text = f"винт m{params.m_size} {params.x_size} {standard.code}"
                copy_text = f"винт м{params.m_size} {params.x_size} {standard.code}"
                
                if strength_display:
                    display_text += f" {strength_display}"
                    copy_text += f" {strength_copy}"
                
                display_text += " Р"
                
                variants.append(GeneratedVariant(
                    display_text=display_text,
                    copy_text=copy_text,
                    description=f"ГОСТ {standard.code} - Р (м-русская) без х",
                    variant_type="variant_gost"
                ))
            
            elif standard.standard_type == 'iso':
                # ISO: РР (м-русская, х-русская)
                display_text = f"винт m{params.m_size} x{params.x_size} {standard.code}"
                copy_text = f"винт м{params.m_size} х{params.x_size} {standard.code}"
                
                if strength_display:
                    display_text += f" {strength_display}"
                    copy_text += f" {strength_copy}"
                
                variants.append(GeneratedVariant(
                    display_text=display_text,
                    copy_text=copy_text,
                    description=f"ISO {standard.code} - РР (м-русская, х-русская)",
                    variant_type="variant_iso"
                ))
        
        return variants
    
    def clear_standards(self):
        """Очищает все стандарты"""
        self.standards.clear()
    
    def get_standards_count(self) -> int:
        """Возвращает количество стандартов"""
        return len(self.standards)
    
    def get_standards_list(self) -> List[str]:
        """Возвращает список стандартов с их типами"""
        return [f"{self.get_standard_type_name(s.standard_type)} {s.code}" for s in self.standards]
    
    def get_standards_info(self) -> str:
        """Возвращает информацию о сохраненных стандартах"""
        if not self.standards:
            return "Стандарты не сохранены"
        
        info = []
        for standard in self.standards:
            type_name = self.get_standard_type_name(standard.standard_type)
            info.append(f"{type_name}: {standard.code}")
        
        return " | ".join(info)