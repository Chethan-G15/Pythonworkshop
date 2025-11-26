class Notification:
    def get_notification(self):
        pass

class Instagram(Notification):
    def get_notification(self):
        print("Notification from Instagram")

class Twitter(Notification):
    def get_notification(self):
        print("Notification from Twitter")

insta=Instagram()
insta.get_notification()
twitter=Twitter()
twitter.get_notification()