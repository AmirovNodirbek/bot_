import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart, Command
import ariza
from aiogram.enums import ParseMode
from aiogram.types import BotCommand
from ariza import ArizaState, AdmingaMurojaatState


TOKEN = "8387932764:AAGU9YHZOOy2Y-orkaDUCwR-ymSIyjJtqpQ"
db = Dispatcher()


async def main():
    db.startup.register(ariza.bot_ishga_tushganda)
    db.message.register(ariza.start_bosganda, CommandStart())
    db.message.register(ariza.ariza_bosganda, Command('ariza'))
    db.message.register(ariza.stop_bosganda, Command('stop'))
    db.message.register(ariza.help_bosganda, F.text == '/help')
    db.message.register(ariza.admiga_murojaat_funcsion, F.text == "Adminga murojaat")
    db.message.register(ariza.admin_m_matn, AdmingaMurojaatState.matn)
    db.message.register(ariza.adminga_m_tasdiq, AdmingaMurojaatState.tasdiq)
    db.message.register(ariza.ariza_ism_familya, ArizaState.ism_familya)
    db.message.register(ariza.ariza_yosh, ArizaState.yosh)
    db.message.register(ariza.ariza_texnologiya, ArizaState.texnologiya)
    db.message.register(ariza.ariza_tel_raqam, ArizaState.tel_raqam)
    db.message.register(ariza.ariza_manzil, ArizaState.manzil)
    db.message.register(ariza.ariza_narx, ArizaState.narx)
    db.message.register(ariza.ariza_kasb, ArizaState.kasb)
    db.message.register(ariza.ariza_mur_vaqt, ArizaState.mur_vaqt)
    db.message.register(ariza.ariza_maqsad, ArizaState.maqsad)
    db.message.register(ariza.ariza_tasdiq, ArizaState.tasdiq)

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    db.shutdown.register(ariza.bot_toxtaganda)
    await bot.set_my_commands([
        BotCommand(command='/start', description="Botni ishga tushiradi..."),
        BotCommand(command='/ariza', description="Ariza yuborish..."),
        BotCommand(command='/stop', description="Botni to'xtatish...")
    ])
    await db.start_polling(bot)

asyncio.run(main())