from breezypythongui import EasyFrame

class TemperatureConverter(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title = "Temperature Converter")

        # Labels
        self.addLabel(text = "Fahrenheit", row = 0, column = 0)
        self.addLabel(text = "Celsius", row = 0, column = 1)

        # Entry fields with default values
        self.fahrenheitField = self.addFloatField(value = 32.0, row = 1, column = 0)
        self.celsiusField = self.addFloatField(value = 0.0, row = 1, column = 1)

        # Buttons
        self.addButton(text = ">>>>", row = 2, column = 0, command = self.fahrenheitToCelsius)
        self.addButton(text = "<<<<", row = 2, column = 1, command = self.celsiusToFahrenheit)

    def fahrenheitToCelsius(self):
        fahrenheit = self.fahrenheitField.getNumber()
        celsius = (fahrenheit - 32) * 5 / 9
        self.celsiusField.setNumber(round(celsius, 2))

    def celsiusToFahrenheit(self):
        celsius = self.celsiusField.getNumber()
        fahrenheit = (celsius * 9 / 5) + 32
        self.fahrenheitField.setNumber(round(fahrenheit, 2))

if __name__ == "__main__":
    TemperatureConverter().mainloop()


