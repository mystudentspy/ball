from aiogram import types, Router
rt = Router()
a =78
@rt.message()
async def hand(msg: types.Message):
    if msg.new_chat_members:
        for i in msg.new_chat_members:
            n = "barcha ma'lumot\n"
            n += f"ism: {i.first_name}\n"
            n += f"id: {i.id}\n"
            if i.id == msg.from_user.id:
                n += "o'zingiz qo'shildingiz"
            else:
                n += f"sizni {msg.from_user.first_name}\n qo'shdi"
            await msg.answer(n)
