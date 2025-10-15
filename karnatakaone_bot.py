import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = "8309310669:AAFS6q_qNwHaR3mfUUmQVUnqKGSkjkvrWfc"
BOT_OWNER_ID = 932336329  # Replace with your Telegram ID

# --- Welcome Board ---
WELCOME_BOARD = (
    "🏛️🏢 *Welcome to Karnataka One Sindagi*\n"
    "📍 Prop: Vidyasagar Maradi\n"
    "📞 Contact: 9945945125\n\n"
)

WHATSAPP_LINK = "https://chat.whatsapp.com/LychIwzfzCf42oCYgkjgYH?mode=wwt"
TELEGRAM_BOT_LINK = "https://t.me/KarnatakOne_bot"
TELEGRAM_GROUP_LINK = "https://t.me/+gF8p_OGadd03YjQ1"

# --- Services Data ---
services = {
    "aadhaar": {
        "label": "🆔 Aadhaar Services",
        "options": {
            "enrollment": "📝 Enrollment & Update",
            "ekyc": "🔑 e-KYC",
            "pvc": "💳 PVC Card",
            "authentication": "✔️ Authentication"
        },
        "documents": {
            "enrollment": "Aadhaar Form, Proof of Address, Proof of Identity",
            "ekyc": "Aadhaar Number, ID Proof",
            "pvc": "Aadhaar Number",
            "authentication": "Aadhaar Number"
        }
    },
    "certificates": {
        "label": "📜 Government Certificates",
        "options": {
            "income": "💰 Income Certificate",
            "caste": "🏷️ Caste Certificate",
            "domicile": "🏠 Domicile Certificate"
        },
        "documents": {
            "income": "ID Proof, Proof of Residence",
            "caste": "ID Proof, Proof of Caste",
            "domicile": "ID Proof, Proof of Residence"
        }
    },
    "utility": {
        "label": "💡 Utility Payments",
        "options": {
            "electricity": "⚡ Electricity Bill Payment",
            "water": "💧 Water Bill Payment",
            "property_tax": "🏠 Property Tax Payment"
        },
        "documents": {
            "electricity": "Bill/Account Details, ID Proof",
            "water": "Bill/Account Details, ID Proof",
            "property_tax": "Bill/Account Details, ID Proof"
        }
    },
    "licenses": {
        "label": "🛂 Licenses & Registrations",
        "options": {
            "driving": "🚗 Driving License",
            "vehicle": "🛵 Vehicle Registration",
            "trade": "🏪 Trade License"
        },
        "documents": {
            "driving": "ID Proof, Address Proof, Application Form",
            "vehicle": "ID Proof, Vehicle Documents",
            "trade": "ID Proof, Trade Documents"
        }
    },
    "land": {
        "label": "🏡 Land & Property",
        "options": {
            "land_records": "📄 Land Records",
            "mutation": "🖊️ Mutation Certificates",
            "property_tax": "🏠 Property Tax Certificates"
        },
        "documents": {
            "land_records": "Sale Deed, ID Proof",
            "mutation": "Sale Deed, ID Proof",
            "property_tax": "Property Details, ID Proof"
        }
    },
    "welfare": {
        "label": "🎗️ Social Welfare",
        "options": {
            "widow_pension": "👩 Widow Pension",
            "disability": "♿ Disability Benefits",
            "senior": "👴 Senior Citizen Benefits"
        },
        "documents": {
            "widow_pension": "ID Proof, Age Proof, Widow Certificate",
            "disability": "ID Proof, Disability Certificate",
            "senior": "ID Proof, Age Proof"
        }
    },
    "pension": {
        "label": "💼 Pension & Benefits",
        "options": {
            "employee_pension": "👨‍💼 Employee Pension",
            "gov_pension": "🏛️ Government Pension Schemes"
        },
        "documents": {
            "employee_pension": "ID Proof, Bank Details, Previous Pension Records",
            "gov_pension": "ID Proof, Bank Details"
        }
    },
    "education": {
        "label": "🎓 Education Services",
        "options": {
            "scholarship": "🎒 Scholarship Application",
            "student_cert": "📚 Student Certificates",
            "admissions": "🏫 School/College Admissions"
        },
        "documents": {
            "scholarship": "Marksheets, ID Proof, School/College Form",
            "student_cert": "Marksheets, ID Proof",
            "admissions": "Marksheets, ID Proof, Admission Form"
        }
    },
    "health": {
        "label": "🏥 Health Services",
        "options": {
            "insurance": "🩺 Health Insurance Enrollment",
            "medical": "💊 Medical Assistance Programs"
        },
        "documents": {
            "insurance": "ID Proof, Insurance Form",
            "medical": "Medical Reports, ID Proof"
        }
    },
    "ration": {
        "label": "🥫 Ration Card Services",
        "options": {
            "new_card": "🆕 New Ration Card",
            "update_card": "🔄 Update Ration Card"
        },
        "documents": {
            "new_card": "ID Proof, Address Proof, Family Details",
            "update_card": "Old Ration Card, Updated Documents"
        }
    },
    "bank": {
        "label": "🏦 Bank Services",
        "options": {
            "withdrawal": "💵 Cash Withdrawal",
            "deposit": "🏧 Cash Deposit",
            "account_open": "📝 New Account Opening"
        },
        "documents": {
            "withdrawal": "Bank Account Details, ID Proof",
            "deposit": "Bank Account Details, ID Proof",
            "account_open": "ID Proof, Address Proof, Initial Deposit"
        }
    },
    "contact": {
        "label": "📍 Contact / Location",
        "info": (
            "🏢 Karnataka One Center\n"
            "📍 4th Cross, Vidyanagar, Sindagi\n"
            "📞 Contact: +91-9945945125, 7411461213\n"
            "🕒 Open: 9:00 AM – 8:00 PM (Mon–Sat)\n\n"
            "[🗺️ Open Map](https://www.google.com/maps?q=16.907326,76.228694)"
        )
    }
}

# --- Keyboards ---
def main_menu_keyboard(selected_service=None):
    services_list = [
        ("🆔 Aadhaar Services", 'aadhaar'),
        ("📜 Government Certificates", 'certificates'),
        ("💡 Utility Payments", 'utility'),
        ("🛂 Licenses & Registrations", 'licenses'),
        ("🏡 Land & Property", 'land'),
        ("🎗️ Social Welfare", 'welfare'),
        ("💼 Pension & Benefits", 'pension'),
        ("🎓 Education Services", 'education'),
        ("🏥 Health Services", 'health'),
        ("🥫 Ration Card Services", 'ration'),
        ("🏦 Bank Services", 'bank'),
        ("📍 Contact / Location", 'contact')
    ]
    keyboard = []
    for label, key in services_list:
        display_label = f"👉 {label}" if key == selected_service else label
        keyboard.append([InlineKeyboardButton(display_label, callback_data=key)])
    keyboard.append([InlineKeyboardButton("💬 Join WhatsApp Group", url=WHATSAPP_LINK)])
    keyboard.append([InlineKeyboardButton("🤖 Share Bot", url=TELEGRAM_BOT_LINK)])
    keyboard.append([InlineKeyboardButton("📢 Join Telegram Group", url=TELEGRAM_GROUP_LINK)])
    return InlineKeyboardMarkup(keyboard)

def back_to_main_keyboard():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🏠 Home", callback_data='home')],
        [InlineKeyboardButton("💬 Join WhatsApp Group", url=WHATSAPP_LINK)],
        [InlineKeyboardButton("🤖 Share Bot", url=TELEGRAM_BOT_LINK)],
        [InlineKeyboardButton("📢 Join Telegram Group", url=TELEGRAM_GROUP_LINK)]
    ])

def options_keyboard(service_key):
    keyboard = []
    for key, label in services[service_key]["options"].items():
        keyboard.append([InlineKeyboardButton(label, callback_data=f"{service_key}_{key}")])
    keyboard.append([InlineKeyboardButton("🏠 Home", callback_data='home')])
    keyboard.append([InlineKeyboardButton("💬 Join WhatsApp Group", url=WHATSAPP_LINK)])
    keyboard.append([InlineKeyboardButton("🤖 Share Bot", url=TELEGRAM_BOT_LINK)])
    keyboard.append([InlineKeyboardButton("📢 Join Telegram Group", url=TELEGRAM_GROUP_LINK)])
    return InlineKeyboardMarkup(keyboard)

# --- Safe Edit Function ---
async def safe_edit_message(query, text, reply_markup):
    try:
        if query.message.text != text or query.message.reply_markup != reply_markup:
            await query.edit_message_text(text=text, reply_markup=reply_markup, parse_mode="Markdown")
    except Exception as e:
        print(f"⚠️ Edit message failed: {e}")

# --- Handlers ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        WELCOME_BOARD + "Please choose a service:",
        reply_markup=main_menu_keyboard(),
        parse_mode="Markdown"
    )

async def menu_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "home":
        await safe_edit_message(query, WELCOME_BOARD + "🏛️ Main Menu:", main_menu_keyboard())
        return

    if "_" in data:
        service_key, option_key = data.split("_", 1)
        doc_text = services[service_key]["documents"].get(option_key, "No documents found")
        await safe_edit_message(query,
            WELCOME_BOARD + f"📄 Required Documents for {services[service_key]['options'][option_key]}:\n{doc_text}",
            back_to_main_keyboard()
        )
        return

    if data in services:
        if "options" in services[data]:
            await safe_edit_message(query,
                WELCOME_BOARD + f"🔹 {services[data]['label']} - Choose an Option:",
                options_keyboard(data)
            )
        else:
            await safe_edit_message(query,
                WELCOME_BOARD + services[data].get("info", "No info available"),
                back_to_main_keyboard()
            )
    else:
        await safe_edit_message(query,
            WELCOME_BOARD + "❌ Unknown option.",
            back_to_main_keyboard()
        )

# --- New Message Handler: Delete user text and reply links ---
async def delete_and_reply_links(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        # Delete user message
        await update.message.delete()
    except Exception as e:
        print(f"⚠️ Failed to delete message: {e}")

    # Reply with links
    await update.message.reply_text(
        "⚠️ Please use the buttons to interact with the bot.\n\n"
        "💬 Join WhatsApp Group: [Click Here]({})\n"
        "🤖 Share Bot: [Click Here]({})\n"
        "📢 Join Telegram Group: [Click Here]({})".format(WHATSAPP_LINK, TELEGRAM_BOT_LINK, TELEGRAM_GROUP_LINK),
        parse_mode="Markdown",
        disable_web_page_preview=True
    )

# --- Main Async Function ---
async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(menu_handler))
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), delete_and_reply_links))

    print("🤖 Karnataka One Kendra Bot is running...")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await asyncio.Event().wait()

if __name__ == "__main__":
    asyncio.run(main())
    
# ---------- KEEP ALIVE WEB SERVER FOR RENDER ----------
from flask import Flask
import threading, os

app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Karnataka One Bot is Running 24/7 on Render!"

def run():
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    thread = threading.Thread(target=run)
    thread.start()

# --- Start the web server in background thread ---
keep_alive()

