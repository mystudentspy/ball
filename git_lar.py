from aiogram import types, Router
rt = Router()
a =78
@rt.message()
async def hand(msg: types.Message):
    if msg.new_chat_members:
        for i in msg.new_chat_members:
salom = "mustafo"
            
