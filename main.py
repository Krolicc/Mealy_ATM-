import streamlit as st
from atm_logic import MealyATM
from ui import ui_handlers

def main():
    """Основная функция приложения."""
    st.title("Симулятор банкомата (Автомат Мили)")

    # Инициализация состояния при первом запуске
    if 'atm' not in st.session_state:
        st.session_state.atm = MealyATM()
        st.session_state.message = "Пожалуйста, вставьте карту."

    atm = st.session_state.atm

    # Отображение текущего состояния и сообщения
    st.write(f"**Текущее состояние:** `{atm.current_state}`")
    st.info(st.session_state.message)
    st.write("---")

    # Вызов функции отрисовки для текущего состояния
    handler = ui_handlers.get(atm.current_state)
    if handler:
        handler(atm)
    else:
        st.error("Обнаружено неизвестное состояние. Пожалуйста, перезапустите симулятор.")
        if st.button("Перезапустить"):
            del st.session_state.atm
            st.rerun()

if __name__ == "__main__":
    main()
