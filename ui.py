import streamlit as st

# --- Функции для отрисовки UI для каждого состояния ---

def handle_action(atm, action, **kwargs):
    """Помощник: выполняет переход и обновляет UI."""
    st.session_state.message = atm.transition(action, **kwargs)
    st.rerun()

def ui_idle(atm):
    if st.button("Вставить карту", use_container_width=True):
        handle_action(atm, "insert_card")

def ui_card_inserted(atm):
    pin_input = st.text_input("Введите ПИН-код", type="password", key="pin_input")
    if st.button("Ввести ПИН", use_container_width=True):
        handle_action(atm, "enter_pin", pin=pin_input)

def ui_option_selection(atm):
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Снять наличные", use_container_width=True):
            handle_action(atm, "select_withdraw")
    with col2:
        if st.button("Отмена", use_container_width=True):
            handle_action(atm, "cancel")

def ui_amount_input(atm):
    amount_input = st.number_input("Введите сумму", min_value=0, step=100, key="amount_input")
    if st.button("Подтвердить сумму", use_container_width=True):
        handle_action(atm, "enter_amount", amount=amount_input)

def ui_cash_dispensing(atm):
    if st.button("Взять деньги", use_container_width=True):
        handle_action(atm, "take_cash")

def ui_receipt_printing(atm):
    if st.button("Взять чек", use_container_width=True):
        handle_action(atm, "take_receipt")

def ui_card_ejection(atm):
    if st.button("Взять карту", use_container_width=True):
        handle_action(atm, "take_card")

# Словарь-диспетчер для вызова нужной UI-функции
ui_handlers = {
    "IDLE": ui_idle,
    "CARD_INSERTED": ui_card_inserted,
    "OPTION_SELECTION": ui_option_selection,
    "AMOUNT_INPUT": ui_amount_input,
    "CASH_DISPENSING": ui_cash_dispensing,
    "RECEIPT_PRINTING": ui_receipt_printing,
    "CARD_EJECTION": ui_card_ejection,
}
