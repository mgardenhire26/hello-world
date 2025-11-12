from breezypythongui import EasyFrame

class TaxCalculator(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title = "Tax Calculator")

        # Input fields
        self.addLabel(text = "Income", row = 0, column = 0)
        self.incomeField = self.addFloatField(value = 0.0, row = 0, column = 1)

        self.addLabel(text = "Dependents", row = 1, column = 0)
        self.dependentsField = self.addIntegerField(value = 0, row = 1, column = 1)

        # Button
        self.addButton(text = "Compute", row = 2, column = 0, columnspan = 2,
                      command = self.computeTax)

        # Output field
        self.addLabel(text = "Tax", row = 3, column = 0)
        self.taxField = self.addFloatField(value = 0.0, row = 3, column = 1)
        self.taxField["state"] = "readonly"

    def computeTax(self):
        income = self.incomeField.getNumber()
        dependents = self.dependentsField.getNumber()


        # Constants
        STANDARD_DEDUCTION = 10000.0
        DEPENDENT_DEDUCTION = 3000.0
        TAX_RATE = 0.2

        taxable_income = max(0.0, income - STANDARD_DEDUCTION - DEPENDENT_DEDUCTION *
                             dependents)
        tax = taxable_income * TAX_RATE
        self.taxField.setNumber(tax)

if __name__ == "__main__":
    TaxCalculator().mainloop()
    

