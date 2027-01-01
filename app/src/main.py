from nicegui import app, ui

import db


db.cursor.execute("""
    SELECT * FROM subjects;
""")

for row in db.cursor.fetchall():
    print(row)


def onTextSelection():
    ui.notify("Text Selected")

@ui.page('/')
def page():
    # https://nicegui.io/documentation/query#modify_default_page_padding
    ui.query('.nicegui-content').classes('p-0 h-[100vh]')
    ui.dark_mode().enable()

    # https://nicegui.io/documentation/generic_events#custom_events
    ui.on('pdf-text-selected', onTextSelection)

    with ui.splitter(limits=(25,75)).classes('w-full h-full') as splitter:
        with splitter.before:
            ui.html('<div id="viewer" style="height: 100%;"></div>', tag = 'div').classes('w-full h-full')
        with splitter.after:
            with ui.element('div').classes('p-3 w-full h-full'):
                ui.label("Second part")

    ui.add_body_html('<script type="module" src="static/viewer.js" defer></script>')


app.add_static_files("/static", "src/static")
app.add_static_files("/node_modules", "node_modules")
app.add_media_files("/media", "src/media")

@app.on_shutdown
async def shutdown():
    db.connection.commit()
    db.connection.close()
    print("Database connection closed")
    print("Shutting Down")

ui.run()

