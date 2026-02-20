import math

def find_total(ledger):
    total = 0
    for entry in ledger:
        total += entry['amount']
    return total

class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    
    def deposit(self, amount, description = ''):
        self.ledger.append({'amount': amount, 'description': description})
        return
    
    def withdraw(self, amount, description = ''):
        if self.check_funds(amount):
            self.ledger.append({'amount': (-1 * amount), 'description': description})
            return True
        else:
            return False
    
    def get_balance(self):
        return find_total(self.ledger)

    def transfer(self, amount, instance):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {instance.name}')
            instance.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False

    def check_funds(self, amount):
        if find_total(self.ledger) < amount:
            return False
        else:
            return True

    def __str__(self):
        stars = int((30-len(self.name))/2) * '*'
        if len(self.name) % 2 == 1:
            ending_stars = stars + '*'
        else:
            ending_stars = stars
        final_message = f'{stars}{self.name}{ending_stars}\n'
        for entry in self.ledger:
            str_amount = f'{entry["amount"]:.2f}'
            short_entry = entry['description']
            while True:
                if len(short_entry) > 23:
                    short_entry = short_entry[:-1]
                else:
                    break
            final_message += short_entry
            spaces = (30 - len(str_amount) - len(short_entry)) * " "
            final_message += spaces + str_amount + "\n"
        final_message += f'Total: {find_total(self.ledger):.2f}'
        return final_message

def create_spend_chart(categories):
    final_text = "Percentage spent by category\n"
    total_spent = 0
    percentages = []
    categories_spent_dollars = []
    for cat in categories:
        category_spent = 0
        for entry in cat.ledger:
            if entry['amount'] < 0:
                category_spent += -entry['amount']
                total_spent += -entry['amount']
        categories_spent_dollars.append(category_spent)
    i = 0
    for cat in categories:
        percentages.append({'percentage': round(math.floor((categories_spent_dollars[i] / total_spent) * 10) * 10), 'name': cat.name})
        i += 1

    i = 0
    for i in range(0, 11):
        title = str((10-i) * 10)
        while True:
            if len(title) < 3:
                title = " " + title
            else:
                break
        title += "| "

        for data in percentages:
            if data['percentage'] >= (10 - i) * 10:
                title += "o  "
            else:
                title += "   "

        final_text += title + "\n"

    final_text += "    "
    for cat in categories:
        final_text += "---"
    final_text += "-"

    longest_name = ""
    for entry in percentages:
        if len(entry['name']) > len(longest_name):
            longest_name = entry['name']
    for i in range(len(longest_name)):
        line = "\n     "
        for entry in percentages:
            try: 
                line += entry['name'][i] + "  "
            except IndexError:
                line += "   "
        final_text += line

    return final_text

