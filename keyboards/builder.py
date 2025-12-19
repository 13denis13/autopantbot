# keyboards/inline_kb.py
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def get_main_kb() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    
    builder.add(
        InlineKeyboardButton(text="📝 Записаться", callback_data='sign_up'),
        InlineKeyboardButton(text="📋 Мои записи", callback_data="my_notes"),
        InlineKeyboardButton(text='🌐 Наши соцсети', callback_data='social_networks'),
        InlineKeyboardButton(text='🤖 Консультация с ИИ', callback_data='consultation'),
        InlineKeyboardButton(text='ℹ️ О сервисе', callback_data='about'),
        InlineKeyboardButton(text='📞 Контакты', callback_data='contacts')
    )
    builder.adjust(2, 2, 1, 1)  # Более гибкое расположение
    return builder.as_markup()

def get_cancel_keyboard() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="❌ Отмена", callback_data="cancel"))
    return builder.as_markup()

def get_back_keyboard() -> InlineKeyboardMarkup:
    """Дополнительная клавиатура с кнопкой Назад"""
    builder = InlineKeyboardBuilder()
    builder.add(InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main"))
    return builder.as_markup()