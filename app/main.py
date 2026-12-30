from nicegui import ui

@ui.page('/')
def page():
    # https://nicegui.io/documentation/query#modify_default_page_padding
    ui.query('.nicegui-content').classes('p-0 h-[100vh]')
    ui.dark_mode().enable()

    with ui.splitter(limits=(25,75)).classes('w-full h-full') as splitter:
        with splitter.before:
            with ui.element('div').classes('p-3 w-full h-full'):
                ui.label("First Part")
        with splitter.after:
            with ui.element('div').classes('p-3 w-full h-full'):
                ui.label("Second Part")

ui.run()

