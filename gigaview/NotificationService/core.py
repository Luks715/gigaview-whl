class NotificationService:
    def __init__(self, texto: str):
        self.notifcation = texto

    def notify(
        self,
    ):
        print(self.notifcation)
