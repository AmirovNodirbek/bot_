from aiogram import Bot, html
from aiogram.types import Message
from mystates import ArizaState, AdmingaMurojaatState
from aiogram.fsm.context import FSMContext
from buttons import start_button, admin_murojaat_tasdiq

async def bot_ishga_tushganda(bot: Bot):
    await bot.send_message(7467814898, "Bot ishga tushdi...")

async def bot_toxtaganda(bot:Bot):
    await bot.send_message(7467814898, "Bot to'xtatildi...")

async def start_bosganda(message: Message):
    await message.answer(f"Assalomu alaykum {message.from_user.full_name}\n", reply_markup=start_button)

async def ariza_bosganda(message: Message, state: FSMContext):
    await message.answer("Ariza topshirishga xush kelebsiz\nIsm familyangizni kiriting!")
    await state.set_state(ArizaState.ism_familya)

async def ariza_ism_familya(message: Message, state: FSMContext):
    await state.update_data(ism_familya = message.text)
    await message.answer("Ism familyangiz qabul qilindi.\nYoshingizni kiriting!...\n\nMasalan: 15...")
    await state.set_state(ArizaState.yosh)

async def ariza_yosh(message: Message, state: FSMContext):
    await state.update_data(yosh = message.text)
    await message.answer("Yoshingiz qabul qilindi.\nQaysi texnologiyalarni bilasiz?")
    await state.set_state(ArizaState.texnologiya)

async def ariza_texnologiya(message: Message, state: FSMContext):
    await state.update_data(texnologiya = message.text)
    await message.answer("Texnik bilimlaringiz qabul qilindi.\nTelefon raqamingizni kiritig")
    await state.set_state(ArizaState.tel_raqam)

async def ariza_tel_raqam(message: Message, state: FSMContext):
    await state.update_data(tel_raqam = message.text)
    await message.answer("Telefon raqamingiz qabul qilindi.\nManzilingizni kiritig...")
    await state.set_state(ArizaState.manzil)

async def ariza_manzil(message: Message, state: FSMContext):
    await state.update_data(manzil=message.text)
    await message.answer("Manzilingiz qabul qilindi.\nQanchaga ishlamoqchisiz?...")
    await state.set_state(ArizaState.narx)

async def ariza_narx(message: Message, state: FSMContext):
    await state.update_data(narx = message.text)
    await message.answer("Fikringiz qabul qilindi.\nTalabamisiz yoki ishchimisiz?...\n\nMasalan: Talaba yoki ishchi!")
    await state.set_state(ArizaState.kasb)

async def ariza_kasb(message: Message, state: FSMContext):
    await state.update_data(kasb= message.text)
    await message.answer("Kasbingiz qabul qilindi.\nVaqtingizni kiritig...\n\nmasalan: 19:00 - 20:00...")
    await state.set_state(ArizaState.mur_vaqt)

async def ariza_mur_vaqt(message: Message, state: FSMContext):
    await state.update_data(mur_vaqt= message.text)
    await message.answer("Fikringiz qabul qilindi qabul qilindi.\nMaqsadingizni kiritig...\n\nMasalan: Pul topish...")
    await state.set_state(ArizaState.maqsad)

async def ariza_maqsad(message: Message, state: FSMContext):
    await state.update_data(maqsad=message.text)

    malumotlar = await state.get_data()
    elon = f"""
    Ish joyi kerak:

    👨‍💼 Xodim: {malumotlar['ism_familya']}
    🕑 Yosh: {malumotlar['yosh']}
    📚 Texnologiya: {malumotlar['texnologiya']}
    🇺🇿 Telegram: @{message.from_user.username}
    📞 Aloqa: {malumotlar['tel_raqam']}
    🌐 Hudud: {malumotlar['manzil']}
    💰 Narxi: {malumotlar['narx']}
    👨🏻‍💻 Kasbi: {malumotlar['kasb']}
    🕰 Murojaat qilish vaqti: {malumotlar['mur_vaqt']}
    🔎 Maqsad: {malumotlar['maqsad']}
    """
    await message.answer(elon)
    await message.answer("Maqsadingiz qabul qilindi.\n\nArizani tasdiqlaysizmi[Ha/Yo'q]...\n\nMasalan: Ha yoki Yo'q")
    await state.set_state(ArizaState.tasdiq)


async def ariza_tasdiq(message: Message, state: FSMContext, bot: Bot):
    if message.text.lower() == 'ha':
        await message.answer("Arizangiz qabul qilindi. Tasdiqdan o'tsa 24-48 soat aralig'ida e'loningiz kanalga tashlanadi!")
        malumotlar = await state.get_data()
        elon = f"""
    Sizga {message.from_user.mention_html(message.from_user.first_name)}dan yangi ariza keldi!
    Ish joyi kerak:

    👨‍💼 Xodim: {malumotlar['ism_familya']}
    🕑 Yosh: {malumotlar['yosh']}
    📚 Texnologiya: {malumotlar['texnologiya']}
    🇺🇿 Telegram: @{message.from_user.username}
    📞 Aloqa: {malumotlar['tel_raqam']}
    🌐 Hudud: {malumotlar['manzil']}
    💰 Narxi: {malumotlar['narx']}
    👨🏻‍💻 Kasbi: {malumotlar['kasb']}
    🕰 Murojaat qilish vaqti: {malumotlar['mur_vaqt']}
    🔎 Maqsad: {malumotlar['maqsad']}
    """
        await bot.send_message(7467814898, elon)

async def stop_bosganda(message: Message, state:FSMContext):
    mystate = await state.get_state()
    await message.answer("Ariza topshirish bekor qilindi!")
    await state.clear()


async def help_bosganda(message: Message):
    matn = f"""
/start - botni ishga tushuradi
/ariza - Ariza yozadi
/stop - Ariza yozishni bekor qiladi

Hamda yuqoridagi knopkalar orqali boshqa amallar bajarsangiz bo'ladi!
"""
    await message.answer(matn)

async def admiga_murojaat_funcsion(message: Message, state: FSMContext):
    await message.answer("Adminga yubormoqchi bo'lgan fikringizni bildiring!")
    await state.set_state(AdmingaMurojaatState.matn)

async def admin_m_matn(message: Message, state: FSMContext):
    await state.update_data(matn=message.text)
    await message.answer("Shu matnni yuborishga ishonchiz komilmi?", reply_markup=admin_murojaat_tasdiq)
    await state.set_state(AdmingaMurojaatState.tasdiq)

async def adminga_m_tasdiq(message: Message, state: FSMContext, bot: Bot):
    malumotlar = await state.get_data()
    if message.text == 'HA':
        await bot.send_message(7467814898, f"{message.from_user.mention_html(message.from_user.first_name)} dan murojaat keldi [{message.chat.id}]\n\nText: " + malumotlar['matn'])
        await message.answer("Xabaringiz muvaffaqiyatli yetqazildi ✅")
        await state.clear()
    else:
        await message.answer("Xabaringiz yuborilmadi ❌")
        await state.clear()