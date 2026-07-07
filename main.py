from interface import App
from banco import criar_banco

criar_banco()

if __name__ == "__main__":
    app = App()
    app.mainloop()