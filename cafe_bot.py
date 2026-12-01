from aiogram import Bot,Dispatcher,F,types
import asyncio
from aiogram.types import (KeyboardButton,ReplyKeyboardMarkup,InlineKeyboardButton,InlineKeyboardMarkup,CallbackQuery,Message)
# from database import connect,create_table,add_item,show_item_by_id,show_items,ordered_product,ordered
from database import add_event,connect,create_table,show_events,mini_registration
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from dotenv import load_dotenv
import os

bot =Bot(os.getenv('TOKEN'))

load_dotenv()

dp=Dispatcher()


# # @dp.message(F.text=='/start')
# # async def begin(message:Message):
# #     user=message.from_user
# #     buttons=ReplyKeyboardMarkup(
# #         keyboard=[
# #             [KeyboardButton(text='🍔 Menu')],[KeyboardButton(text='📞 Contacts')],
# #             [KeyboardButton(text='🌐 Language')],[KeyboardButton(text='ℹ️ About')]
# #         ]
# #     )
   
# #     await message.answer(f'Hello <b>@{user.username} </b>',reply_markup=buttons,parse_mode='HTML')
# #     await bot.send_message(chat_id='7821060578',text=f'{user.full_name},{user.username},{user.id}')


# # @dp.message(F.text=='📞 Contacts')
# # async def contacts(message:Message):
# #     await message.answer('''
# # wellcome to cafe after university!!!
# # our contacts:+9920000000
# # addres:st.efijrfrhj in dushanbe
# # we work from 2 p.m. to 11 a.m.
# # ''')


# # @dp.message(F.text=='ℹ️ About')
# # async def about(message:Message):
# #     await message.answer('''
# # We maybe the best cafe in Your dreams 
# # you can eat fast food , coffee, and cakes
# # ''')

# # @dp.message(F.text=='🌐 Language')
# # async def lang(message:Message):
# #     language=InlineKeyboardMarkup(
# #         inline_keyboard=[
# #             [InlineKeyboardButton(text='Russian',callback_data='rus')],
# #             [InlineKeyboardButton(text='Tajik',callback_data='tjk')],
# #             [InlineKeyboardButton(text='English',callback_data='eng')],

# #         ]
# #     )
# #     await message.answer('Choose language',reply_markup=language)

# # @dp.callback_query(F.data=='rus')
# # async def lang(call:CallbackQuery):
# #     await call.message.answer('Вы выбрали русский язык')
# #     await call.message.delete()
# #     await call.answer()


# # @dp.callback_query(F.data=='eng')
# # async def russian(call:CallbackQuery):
# #     await call.message.answer('You choose English language')
# #     await call.message.delete()
# #     await call.answer()


# # @dp.callback_query(F.data=='tjk')
# # async def russian(call:CallbackQuery):
# #     await call.message.answer('Шумо забони точикиро интихоб кардед')
# #     await call.message.delete()
# #     await call.answer()


# # @dp.message(F.text=='🍔 Menu')
# # async def menu(message:Message):
# #     menu=InlineKeyboardMarkup(
# #         inline_keyboard=[
# #             [InlineKeyboardButton(text='Pizza - 45Tjs',callback_data='pizza')],
# #             [InlineKeyboardButton(text='Burger - 30Tjs',callback_data='burger')],
# #             [InlineKeyboardButton(text='Chicken - 50Tjs',callback_data='chicken')],

# #         ]
# #     )
# #     await message.answer('choose the smth to eat',reply_markup=menu)


# # @dp.callback_query(F.data=='pizza')
# # async def pizza(call:CallbackQuery):
# #     await call.message.answer('You ordered pizza pls wait')
# #     await call.message.delete()
# #     await call.answer()
# # @dp.callback_query(F.data=='burger')
# # async def pizza(call:CallbackQuery):
# #     await call.message.answer('You ordered burger  pls wait')
# #     await call.message.delete()
# #     await call.answer()


# # @dp.callback_query(F.data=='chicken')
# # async def pizza(call:CallbackQuery):
# #     await call.message.answer('You ordered chicken pls wait')
# #     await call.message.delete()
# #     await call.answer()

# # @dp.message(F.text.regexp(r'(?!)=|price|цена|нарх'))
# # async def eat(message:Message):
# #     menu=InlineKeyboardMarkup(
# #             inline_keyboard=[
# #                 [InlineKeyboardButton(text='Pizza - 45Tjs',callback_data='pizza')],
# #                 [InlineKeyboardButton(text='Burger - 30Tjs',callback_data='burger')],
# #                 [InlineKeyboardButton(text='Chicken - 50Tjs',callback_data='chicken')],
    
# #             ]
# #         )
# #     await message.answer('choose the smth to eat',reply_markup=menu)

# # @dp.message(F.text.regexp(r'(?!)=thanks|спасибо'))
# # async def stick(message:Message):
# #     await message.answer_sticker('CAACAgIAAxkBAAOXawhYQ4o_M1xawuO-vs6nCw_2XAoAAh-eAAKgG5lJWPe-_WYlogo9BA')



# # @dp.message()
# # async def mess(message:Message):
# #     await message.answer('Use buttons below')





# @dp.message(F.text=='/start')
# async def begin( message:Message):
#     user = message.from_user
#     start_but=ReplyKeyboardMarkup(
#         keyboard=[
#             [KeyboardButton(text='🎞 Жанры'),KeyboardButton(text='🔥 Топ 3')],
#             [KeyboardButton(text='✍️ Отзыв'),KeyboardButton(text='❓ Помощь')]
#         ], resize_keyboard=True
#     )
#     await message.answer(f'@{user.username} wellcome to my bot',reply_markup=start_but)
#     await bot.send_message(chat_id='7821060578',text=f'{user.full_name},{user.username},{user.id},')

# @dp.message(F.text=='🎞 Жанры')
# async def genres(message:Message):
#     g_but=InlineKeyboardMarkup(
#         inline_keyboard=[
#             [InlineKeyboardButton(text='😂 Комедия',callback_data='comedy'),InlineKeyboardButton(text='👻 Ужасы',callback_data='horror')],
#             [InlineKeyboardButton(text='🚀 Фантастика',callback_data='scifi'),InlineKeyboardButton(text='🧸 Мультфильмы',callback_data='mult')]  
#                             ]
#     )
#     await message.answer('This is our genres: ',reply_markup=g_but)



# #-----------

# @dp.callback_query(F.data=='comedy')
# async def comedy(call:CallbackQuery):
#     c_but=InlineKeyboardMarkup(
#         inline_keyboard=[
#         [InlineKeyboardButton(text='Один дома (1990)',callback_data='alone'),InlineKeyboardButton(text='Лысый нянька (2000)',callback_data='bald')],
#         [InlineKeyboardButton(text='Тупой и еще тупее тупого(1994)', callback_data='fool'), InlineKeyboardButton(text='Маска(1994)',callback_data='mask')]     
#         ])
#     await call.message.answer('This is comedy films: ',reply_markup=c_but)
#     await call.message.delete()
#     await call.answer()

# @dp.callback_query(F.data=='alone')
# async def alone(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANOawqatIm7QDQWyVCGG0VkVtPHcE4AAgYhaxvkr1lIHoC7wMY5RK4BAAMCAAN4AAM9BA',
#                               'Home alone')


# @dp.callback_query(F.data=='bald')
# async def bald(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANZawqcQYNk01ujcU5AQ-2rqlbZBSgAAgchaxvkr1lIRe2mmGnKZmEBAAMCAAN4AAM9BA',
#                                     'Лысый нянька')


# @dp.callback_query(F.data=='fool')
# async def bald(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANbawqc2pLTvQFgLJbCXN5MHfz6Ti4AAgohaxvkr1lImo03Z54xWdgBAAMCAAN4AAM9BA',
#                                     'Тупой и еще тупее тупого')


# @dp.callback_query(F.data=='mask')
# async def bald(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANcawqc8gfvB60Bqwh2AcRF-8nUXyIAAgshaxvkr1lIyWOaxALdI3sBAAMCAAN4AAM9BA',
#                                     'Маска')
# #-----------------




# #----------------
# @dp.callback_query(F.data=='horror')
# async def horror(call:CallbackQuery):
#     h_but=InlineKeyboardMarkup(
#             inline_keyboard=[
#             [InlineKeyboardButton(text='ОНО (2017)',callback_data='it'),InlineKeyboardButton(text='Гори гори ясно (2019)',callback_data='fire')],
#             [InlineKeyboardButton(text='Астрал (2011)', callback_data='astral'), InlineKeyboardButton(text='Одно целое (2025)',callback_data='one')]     
#             ])
#     await call.message.answer('This is horror films: ',reply_markup=h_but)
#     await call.message.delete()
#     await call.answer()

# @dp.callback_query(F.data=='it')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANjawqeuBWUimjzOH2uJviQBjEzlK4AAhkhaxvkr1lIKALM2rCBobkBAAMCAAN4AAM9BA','IT')


# @dp.callback_query(F.data=='fire')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANkawqfHrwSAAHah6r4fNcZffYNV3FoAAIbIWsb5K9ZSNTOl9Hzh1UKAQADAgADeQADPQQ','Brightburn')


# @dp.callback_query(F.data=='astral')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANlawqfV6fJd1oICToL1j2-hxRklsMAAhwhaxvkr1lInuGtxou93PgBAAMCAAN4AAM9BA','Astral')


# @dp.callback_query(F.data=='one')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANmawqffTmRrJZeRixSFBVxqKHocl0AAh0haxvkr1lIhnxj3paD_J0BAAMCAAN5AAM9BA','Together')

# #------------


# @dp.callback_query(F.data=='scifi')
# async def horror(call:CallbackQuery):
#     h_but=InlineKeyboardMarkup(
#             inline_keyboard=[
#             [InlineKeyboardButton(text='Avengers: Endgame (2019)',callback_data='final'),InlineKeyboardButton(text='First avenger: winter soldier (2014)',callback_data='winter')],
#             [InlineKeyboardButton(text='Batman vs Superman', callback_data='BvS'), InlineKeyboardButton(text='Robocop',callback_data='cop')]     
#             ])
#     await call.message.answer('This is sci-fi films: ',reply_markup=h_but)
#     await call.message.delete()
#     await call.answer()

# @dp.callback_query(F.data=='final')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANvawqhEH4eyUeIpfM8Zun0VMG5540AAiEhaxvkr1lIuvrzzN3waPwBAAMCAAN5AAM9BA','AVENGERS: ENDGAME')


# @dp.callback_query(F.data=='winter')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANwawqhZHcgiWpFZw0Eb7EB4K1xiYEAAiIhaxvkr1lIS9M3nUmO514BAAMCAAN5AAM9BA','Avengers:Winter soldier')


# @dp.callback_query(F.data=='BvS')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANxawqhpvMpVKJ_4D3NES7R4Mi9XKQAAiMhaxvkr1lIK6v-nLY2AAHFAQADAgADeAADPQQ','Batman vs Superman')


# @dp.callback_query(F.data=='cop')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAANyawqiOKGLRICt2L_NNI4Hug0Lf-QAAiUhaxvkr1lI3LvzjWv7XWIBAAMCAAN5AAM9BA','Robocop (2014)')

# #-------------------











# @dp.callback_query(F.data=='mult')
# async def horror(call:CallbackQuery):
#     h_but=InlineKeyboardMarkup(
#             inline_keyboard=[
#             [InlineKeyboardButton(text='Invincible (2021)',callback_data='invincible'),InlineKeyboardButton(text='Avatar:The last airbender (2026)',callback_data='avatar')],
#             [InlineKeyboardButton(text='Big hero (2014)', callback_data='hero'), InlineKeyboardButton(text='Despicable me (2024)',callback_data='me')]     
#             ])
#     await call.message.answer('This is multfilms: ',reply_markup=h_but)
#     await call.message.delete()
#     await call.answer()

# @dp.callback_query(F.data=='invincible')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAAN0awqjKDwUBDN8GJ7R4-TPeyFcWOAAAichaxvkr1lIsgABFM-ifpoEAQADAgADeQADPQQ','INVINCIBLE')


# @dp.callback_query(F.data=='avatar')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAAN1awqjw6ula68DE2-TUnnnd_ovQ54AAighaxvkr1lIQkp1BXk1yU4BAAMCAAN5AAM9BA','AVATAR: Aang')


# @dp.callback_query(F.data=='hero')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAAN2awqkuxBxX3G_MRYXMGCFDYDjrPkAAiwhaxvkr1lIJPiUuMD_pRYBAAMCAAN4AAM9BA','BIG HERO')


# @dp.callback_query(F.data=='me')
# async def it(call:CallbackQuery):
#     await call.message.answer_photo('AgACAgIAAxkBAAN3awqlZ8T7ISHVCPBGBrsF-Gd6crIAAjEhaxvkr1lIj2YvMdnpBasBAAMCAAN5AAM9BA','Descpicable')


# #-------------


# @dp.message(F.text=='🔥 Топ 3')
# async def top(message:Message):
#     await message.answer('''
# 1.Avengers : Endgame
# 2.INVINCIBLE
# 3.Luntik    
#     ''')

# #------------
# @dp.message(F.text=='✍️ Отзыв')
# async def feedback_(message:Message):
#     await message.answer('Напишите отзыв начните со слова <b>отзыв</b>: ',parse_mode='HTML')




# @dp.message(F.text.lower().startswith('отзыв'))
# async def feedback(message:Message):
#     user= message.from_user
#     await message.answer('Send feedabck: ')
#     await bot.send_message(chat_id='7821060578',text=f'@{user.username} send you message <b>{message.text}</b>',parse_mode='HTML')
#     await message.answer('Thank you, we appriciate it) ❤️!!!')
#     await message.answer_sticker('CAACAgIAAxkBAAOsawqugr-Mpn4AAfhRCUenLuJdqBP5AAKYHwACx4ToS4FDfKhoqzHiPQQ')




# @dp.message(F.text.lower().contains('помощь'))
# async def support(message:Message):
#     message.answer('''
# </b>Я кино бот</b> 
# я могу помочь выбрать фильм по категория 
# показать свой топ 3 лучших
# можешь написать отзыв я отправлю его админу
# ''',parse_mode='HTML')






# @dp.message(F.text.lower().startswith('попкорн'))
# async def sticker(message:Message):
#      await message.answer_sticker('CAACAgIAAxkBAAOtawqwPhQc7oC_R49OgAQx5NJz0TIAAutYAAKrgflLHPb0nNpUwcQ9BA')

# @dp.message()
# async def other(message:Message):
#     await message.answer('Я не понимаю 🤷 Используйте кнопки.')

# @dp.message(F.photo)
# async def photo(message:Message):
#     print(message.photo[-1].file_id)


# @dp.message(F.sticker)
# async def stick(message:Message):
#     print(message.sticker.file_id)












# async def main():
#     print('bot started')
#     await dp.start_polling(bot)

# if __name__=='__main__':
#     asyncio.run(main())




# class AddItems(StatesGroup):
#     title=State()
#     category=State()
#     price=State()
#     photo_id=State()




# @dp.message(F.text=='/start')
# async def beginning(message:Message):
#    but= ReplyKeyboardMarkup(
#        keyboard=[
#           [ KeyboardButton(text='Add product'),KeyboardButton(text='Show all my products')],
#           [KeyboardButton(text='Ordered'),KeyboardButton(text='Help')]
#        ],resize_keyboard=True
#    )
#    await message.answer(f'Hello @{message.from_user.username}',reply_markup=but)


# @dp.message(F.text=='Add product')
# async def add_title(message:Message,state:FSMContext):
#     await message.answer('Send name for product')
#     await state.set_state(AddItems.title)


# @dp.message(AddItems.title)
# async def add_category(message:Message,state:FSMContext):
#     await state.update_data(title=message.text)
#     await message.answer(f'Enter category for yout product')
#     await state.set_state(AddItems.category)


# @dp.message(AddItems.category)
# async def category(message:Message, state:FSMContext):
#     await state.update_data(category=message.text)
#     await message.answer(f'Text price')
#     await state.set_state(AddItems.price)


# @dp.message(AddItems.price)
# async def price(message:Message,state:FSMContext):
#     await state.update_data(price=message.text)
#     await message.answer(f'Send photo')
#     await state.set_state(AddItems.photo_id)


# @dp.message(AddItems.photo_id)
# async def photo_id(message:Message, state:FSMContext):

#     photo_id= message.photo[-1].file_id
#     data=await state.get_data()
#     result= await add_item(data['title'],data['category'],float(data['price']),photo_id)
#     if result:
#         await message.answer(f'product added to your shopping cart')
#     else:
#         await message.answer(f'product dont added to your shopping cart')
#     await state.clear()

# @dp.message(F.text=='Show all my products')
# async def menu(message:Message):
#     items=await show_items()
#     buttons=[]
#     for i in items:
#         button=InlineKeyboardButton(text=f"{i['title']}||{i['price']}$", callback_data=f'items:{i["id"]}')
#         buttons.append([button])
#     markup=InlineKeyboardMarkup(inline_keyboard=buttons)
#     await message.answer('This is your products from bagg',reply_markup=markup)


# @dp.callback_query(F.data.startswith('items'))
# async def show_product(call:CallbackQuery):
#     id = int(call.data.split(':')[-1])
#     show=await show_item_by_id(id)
#     await call.message.delete()
#     order_button=InlineKeyboardMarkup(
#         inline_keyboard=[
#             [InlineKeyboardButton(text='Order now ✅', callback_data=f'order:{show['id']}')]
#         ]
#     )
#     await call.message.answer_photo(photo=show['photo_id'],
#                                 caption=f"{show['title']} || {show['price']}$",reply_markup=order_button)


# @dp.callback_query(F.data.startswith('order:'))
# async def order(call:CallbackQuery):
#     id= int(call.data.split(':')[-1])
#     user= call.from_user
#     orders= await ordered_product(user.id,id)
#     await call.message.delete()
#     if not orders:
#         await call.message.answer('U dont have orders')
#     else:
#         await call.message.answer('ur order has been accepted')

# @dp.message(F.text=='Ordered')
# async def menu(message:Message):
#     user=message.from_user
#     orders=await ordered(user.id)
#     if not orders:
#         await message.answer('u dont have orders ')
#     else:
#         text=''
#         for order in orders:
#             text+=f'NAME: {order['title']} || PRICE: {order['price']}$ \n\n'

#         await message.answer(text)

class Addevent(StatesGroup):
    title=State()
    description=State()
    ticket_price=State()



@dp.message(F.text=='/start')
async def begining(message:Message):
    start_button=ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='📅 View Events'),KeyboardButton(text='🎟 My Bookings')],
            [KeyboardButton(text='➕ Add Event')]
        ],resize_keyboard=True
    )
    user=message.from_user
    await message.answer(f'Hello @{user.username}',reply_markup=start_button)


@dp.message(F.text=='➕ Add Event')
async def add(message:Message, state:FSMContext):
    await message.answer('Text event name')
    await state.set_state(Addevent.title)


@dp.message(Addevent.title)
async def title(message:Message, state:FSMContext):
    await state.update_data(title=message.text)
    await message.answer('Write smth about event')
    await state.set_state(Addevent.description)


@dp.message(Addevent.description)
async def descr(message:Message, state:FSMContext):
    await state.update_data(description=message.text)
    await message.answer('How much costs tickets')
    await state.set_state(Addevent.ticket_price)


@dp.message(Addevent.ticket_price)
async def price(message:Message, state:FSMContext):
    data=await state.get_data()
    result=await add_event(data['title'],data['description'],float(message.text))
    if result:
        await message.answer('Saved')
    else:
        await message.answer('dont saved')
    await state.clear()



@dp.message(F.text=='📅 View Events')
async def show_all(message:Message):
    event=await show_events()
    buttons=[]
    for i in event:
        button=[InlineKeyboardButton(text=f'{i['title']}--{i['ticket_price']}',callback_data=f'event:{i['id']}')]
        buttons.append(button)
    markup=InlineKeyboardMarkup(inline_keyboard=buttons)
    await message.answer('Here list of events',reply_markup=markup)


# class Booking:
#     full_name = State()
#     phone = State()

# @dp.callback_query(F.data.startswith('event'))
# async def book(call:CallbackQuery):
    


async def main():
    print('Bot started')
    await connect()
    await create_table()
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())