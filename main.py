from fasthtml.common import *

app, rt = fast_app()

@rt("/")
def get():
    return H1("Hello, World!")

serve()