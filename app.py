import streamlit as st

st.set_page_config(
    page_title="Calculator",
    page_icon="🧮",
    layout="centered"
)

if "display" not in st.session_state:
    st.session_state.display = "0"

if "first_operand" not in st.session_state:
    st.session_state.first_operand = None

if "operator" not in st.session_state:
    st.session_state.operator = None

if "waiting" not in st.session_state:
    st.session_state.waiting = False

if "expression" not in st.session_state:
    st.session_state.expression = ""


def format_number(number):
    if number == int(number):
        return str(int(number))
    return str(number)


def calculate(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "×":
        return a * b
    elif operator == "÷":
        if b == 0:
            raise ZeroDivisionError
        return a / b


def handle_button(value):

    display = st.session_state.display

    if value == "C":
        st.session_state.display = "0"
        st.session_state.first_operand = None
        st.session_state.operator = None
        st.session_state.waiting = False
        st.session_state.expression = ""
        return

    if value == "⌫":
        if st.session_state.waiting:
            return

        st.session_state.display = display[:-1] or "0"

        if st.session_state.display == "-":
            st.session_state.display = "0"
        return

    if value == "±":
        if display != "0":
            st.session_state.display = (
                display[1:] if display.startswith("-")
                else "-" + display
            )
        return

    if value == "%":
        st.session_state.display = format_number(
            float(display) / 100
        )
        return

    if value == ".":
        if st.session_state.waiting:
            st.session_state.display = "0."
            st.session_state.waiting = False
        elif "." not in display:
            st.session_state.display += "."
        return

    if value.isdigit():
        if st.session_state.waiting or display == "0":
            st.session_state.display = value
            st.session_state.waiting = False
        else:
            st.session_state.display += value
        return

    if value in ["+", "-", "×", "÷"]:

        current = float(display)

        if (
            st.session_state.operator
            and not st.session_state.waiting
        ):
            try:
                current = calculate(
                    st.session_state.first_operand,
                    current,
                    st.session_state.operator
                )
            except ZeroDivisionError:
                st.session_state.display = "Error"
                st.session_state.operator = None
                st.session_state.first_operand = None
                st.session_state.waiting = True
                return

            st.session_state.display = format_number(current)

        st.session_state.first_operand = current
        st.session_state.operator = value
        st.session_state.expression = (
            f"{format_number(current)} {value}"
        )
        st.session_state.waiting = True
        return

    if value == "=":
        if (
            st.session_state.operator is not None
            and not st.session_state.waiting
        ):
            first = st.session_state.first_operand
            second = float(display)
            operator = st.session_state.operator

            st.session_state.expression = (
                f"{format_number(first)} {operator} "
                f"{format_number(second)} ="
            )

            try:
                result = calculate(first, second, operator)
                st.session_state.display = format_number(result)

            except ZeroDivisionError:
                st.session_state.display = "Error"

            st.session_state.first_operand = None
            st.session_state.operator = None
            st.session_state.waiting = True

st.title("🧮 Calculator")

with st.container(border=True):
    st.caption(st.session_state.expression or " ")
    st.title(st.session_state.display)

buttons = [
    ["C", "⌫", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["±", "0", ".", "="]
]
for row in buttons:
    columns = st.columns(4)

    for i, button_value in enumerate(row):
        with columns[i]:
            st.button(
                button_value,
                key=f"btn_{button_value}",
                on_click=handle_button,
                args=(button_value,)
            )