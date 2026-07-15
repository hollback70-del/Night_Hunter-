import pexpect
import re
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from telegram import Update

# നിങ്ങളുടെ ബോട്ട് ടോക്കൺ ഇവിടെ നൽകുക
TOKEN = '8687465478:AAGeD7XSVEC2vaKG-aU5cZ0mTJOrbyUAbKo'

# ഒരു പെർസിസ്റ്റന്റ് ഷെൽ തുടങ്ങുന്നു
shell = pexpect.spawn('/bin/bash', encoding='utf-8')

async def execute_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    raw_text = update.message.text
    
    # കമാൻഡ് വാലിഡേഷൻ
    if not (raw_text.startswith("co ") or raw_text.startswith("ex ")):
        return
        
    command = raw_text[3:]
    mode = "file" if raw_text.startswith("co ") else "text"

    try:
        # കമാൻഡ് ഷെല്ലിലേക്ക് അയക്കുന്നു
        shell.sendline(command)
        
        # പ്രോംപ്റ്റ് വരുന്നത് വരെ കാത്തിരിക്കുന്നു (timeout=5 സെക്കൻഡ്)
        shell.expect(r'\$ |# ', timeout=5)
        
        # ANSI കോഡുകൾ നീക്കം ചെയ്യുന്നു
        output = re.sub(r'\x1b\[[0-9;]*[a-zA-Z]', '', shell.before)
        
        # നമ്മൾ അടിച്ച കമാൻഡ് മാത്രം ഔട്ട്‌പുട്ടിൽ നിന്ന് നീക്കം ചെയ്യുന്നു
        output = output.replace(command, "").strip()

        if not output:
            await update.message.reply_text("ഔട്ട്‌പുട്ട് ഒന്നുമില്ല (No output).")
            return

        # ഫയൽ ആണെങ്കിൽ ഫയലായി അയക്കുന്നു
        if mode == "file":
            with open("output.txt", "w") as f:
                f.write(output)
            with open("output.txt", "rb") as doc:
                await update.message.reply_document(document=doc, caption=f"Command: {command}")
        
        # ടെക്സ്റ്റ് ആണെങ്കിൽ മെസ്സേജായി അയക്കുന്നു
        else:
            if len(output) > 4000:
                await update.message.reply_text("ഔട്ട്‌പുട്ട് വലുതാണ്, 'co' കമാൻഡ് ഉപയോഗിക്കുക.")
            else:
                await update.message.reply_text(f"Output:\n{output}")
                
    except Exception as e:
        await update.message.reply_text(f"Error: {str(e)}")

if __name__ == '__main__':
    application = ApplicationBuilder().token(TOKEN).build()
    # എല്ലാ ടെക്സ്റ്റ് മെസ്സേജുകളും ഈ ഫംഗ്ഷനിലേക്ക് വരുന്നു
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, execute_command))
    
    print("Bot is running...")
    application.run_polling()


