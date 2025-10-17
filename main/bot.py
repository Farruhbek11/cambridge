import requests
import time
from django.conf import settings

def send_telegram_message(name, phone, email, message):
    """
    Отправляет сообщение в Telegram бот
    """
    bot_token = getattr(settings, 'TELEGRAM_BOT_TOKEN', '')
    chat_id = getattr(settings, 'TELEGRAM_CHAT_ID', '')
    
    if not bot_token or not chat_id:
        return False, "Telegram bot token yoki chat ID topilmadi"
    
    # Форматируем сообщение
    text = f"🎓 *Cambridge O'quv Markazidan Yangi Murojaat* 🎓\n\n"
    text += f"👤 *Ism:* {name}\n"
    text += f"📱 *Telefon:* `{phone}`\n"
    text += f"📧 *Email:* {email if email else 'Ko\'rsatilmagan'}\n"
    text += f"💬 *Xabar:* {message}\n"
    text += f"\n⏰ *Yuborilgan vaqt:* {time.strftime('%d.%m.%Y %H:%M')}"
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'Markdown',
        'disable_web_page_preview': True
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        response_data = response.json()
        
        if response.status_code == 200 and response_data.get('ok'):
            return True, "Xabar muvaffaqiyatli yuborildi!"
        else:
            error_description = response_data.get('description', 'Noma\'lum xatolik')
            return False, f"Telegram xatosi: {error_description}"
            
    except requests.exceptions.Timeout:
        return False, "Vaqt tugadi: Telegram serveriga ulanish uchun"
    except requests.exceptions.ConnectionError:
        return False, "Internet aloqasi yo'q"
    except Exception as e:
        return False, f"Kutilmagan xatolik: {str(e)}"