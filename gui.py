from nicegui import ui

def login_submit():
    u = username.value
    print(u)

ui.label("Welcome to the bank of kids!")
username = ui.input(label='Username').props('clearable')
password = ui.input(label='Password',password_toggle_button=True,password=True).props('clearable')
ui.button('Submit', on_click=login_submit)
ui.run()