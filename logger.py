import datetime

class Logger:
    def __init__(self, logfile="logs.txt"):
        self.logfile = logfile

    def log(self, prompt, status, user):
        with open(self.logfile, "a") as f:
            f.write(f"{datetime.datetime.now()} | {user} | {status} | {prompt}\n")
