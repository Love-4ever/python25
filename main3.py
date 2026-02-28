class South_Korea():

    def capital(self):
        print("Seoul is the capital of South Korea")

    def language(self):
        print("Hanguel is the language used in South Korea")

    def type(self):
        print("South Korea is a developed country")

class North_Korea():

    def capital(self):
        print("Pyongyang is the capital of North Korea")

    def language(self):
        print("Chosono is the language used in North Korea")

    def type(self):
        print("North Korea is a developing country")

obj_sth = South_Korea()
obj_nth = North_Korea()

for country in (obj_sth, obj_nth):
    country.capital()
    country.language()
    country.type()