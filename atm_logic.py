class MealyATM:
    def __init__(self):
        self.current_state = "IDLE"
        self.pin = "1234"
        self.balance = 1000

        # Словарь, представляющий таблицу переходов состояний
        self.transitions = {
            "IDLE": {
                "insert_card": ("CARD_INSERTED", "Карта вставлена. Введите ПИН-код.")
            },
            "OPTION_SELECTION": {
                "select_withdraw": ("AMOUNT_INPUT", "Выберите сумму для снятия."),
                "cancel": ("CARD_EJECTION", "Операция отменена. Карта возвращена.")
            },
            "CASH_DISPENSING": {
                "take_cash": ("RECEIPT_PRINTING", "Деньги выданы. Печатается чек.")
            },
            "RECEIPT_PRINTING": {
                "take_receipt": ("CARD_EJECTION", "Чек напечатан. Возьмите карту.")
            },
            "CARD_EJECTION": {
                "take_card": ("IDLE", "Карта возвращена. Спасибо за использование нашего банкомата.")
            }
        }

    def transition(self, action, **kwargs):
        # 1. Обработка комплексных переходов (с условиями)
        if self.current_state == "CARD_INSERTED" and action == "enter_pin":
            pin = kwargs.get("pin")
            if pin == self.pin:
                self.current_state = "OPTION_SELECTION"
                return "ПИН-код верный. Выберите опцию."
            else:
                self.current_state = "CARD_EJECTION"
                return "Неверный ПИН-код. Карта возвращена."

        if self.current_state == "AMOUNT_INPUT" and action == "enter_amount":
            amount = kwargs.get("amount")
            if amount is not None and amount > 0:
                if amount <= self.balance:
                    self.balance -= amount
                    self.current_state = "CASH_DISPENSING"
                    return f"Запрошена сумма: {amount}. Сервер подтвердил операцию. Возьмите деньги."
                else:
                    self.current_state = "OPTION_SELECTION"
                    return "Недостаточно средств. Попробуйте еще раз."
            else:
                return "Пожалуйста, введите сумму больше нуля."

        # 2. Обработка простых переходов по словарю
        if self.current_state in self.transitions and action in self.transitions[self.current_state]:
            next_state, message = self.transitions[self.current_state][action]
            self.current_state = next_state
            return message

        return "Недопустимое действие для текущего состояния."
