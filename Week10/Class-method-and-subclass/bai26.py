class BaseLogger:
    def log(self, msg: str):
        print(msg)

class ErrorLogger(BaseLogger):
    def log(self, msg: str):
        print(f"ERROR: {msg}")

msg = input()
ErrorLogger().log(msg)