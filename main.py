import streamlit as st

# Page Configuration
st.set_page_config(page_title="Calculator", layout="centered")

# Initialize session state
if 'display' not in st.session_state:
    st.session_state.display = "0"
    st.session_state.expression = ""
    st.session_state.first_num = None
    st.session_state.operator = None
    st.session_state.new_number = True

# Calculator Functions
def add_digit(digit):
    if st.session_state.new_number or st.session_state.display == "0":
        st.session_state.display = str(digit)
        st.session_state.new_number = False
    else:
        st.session_state.display += str(digit)

def add_decimal():
    if st.session_state.new_number:
        st.session_state.display = "0."
        st.session_state.new_number = False
    elif "." not in st.session_state.display:
        st.session_state.display += "."

def clear():
    st.session_state.display = "0"
    st.session_state.expression = ""
    st.session_state.first_num = None
    st.session_state.operator = None
    st.session_state.new_number = True

def toggle_sign():
    if st.session_state.display != "0":
        if st.session_state.display.startswith("-"):
            st.session_state.display = st.session_state.display[1:]
        else:
            st.session_state.display = "-" + st.session_state.display

def set_operator(op):
    st.session_state.first_num = float(st.session_state.display)
    st.session_state.operator = op
    st.session_state.expression = f"{st.session_state.display} {op}"
    st.session_state.new_number = True

def calculate():
    if st.session_state.first_num is not None and st.session_state.operator:
        second_num = float(st.session_state.display)
        
        if st.session_state.operator == "+":
            result = st.session_state.first_num + second_num
        elif st.session_state.operator == "-":
            result = st.session_state.first_num - second_num
        elif st.session_state.operator == "×":
            result = st.session_state.first_num * second_num
        elif st.session_state.operator == "÷":
            if second_num == 0:
                st.session_state.display = "Error"
                return
            result = st.session_state.first_num / second_num
        elif st.session_state.operator == "%":
            if second_num == 0:
                st.session_state.display = "Error"
                return
            result = st.session_state.first_num % second_num
        
        # Format result
        if result == int(result):
            st.session_state.display = str(int(result))
        else:
            st.session_state.display = f"{result:.8f}".rstrip('0').rstrip('.')
        
        st.session_state.expression = f"{st.session_state.first_num} {st.session_state.operator} {second_num} ="
        st.session_state.first_num = None
        st.session_state.operator = None
        st.session_state.new_number = True


st.markdown("""
<style>
    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container - Solid Black Background */
    .stApp {
        background: #000000;
    }
    
    /* Add spacing between button rows */
    div[data-testid="column"] {
        padding: 3px;
    }
    
    /* Calculator container with glassmorphism */
    .block-container {
        padding: 3rem 1rem !important;
        max-width: 380px !important;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-radius: 30px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    }
    
    /* Display styling */
    .display-box {
        background: rgba(0, 0, 0, 0.3);
        border-radius: 20px;
        padding: 25px;
        margin-bottom: 25px;
        box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.3);
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .expression-text {
        color: #999;
        font-size: 18px;
        min-height: 25px;
        text-align: right;
        margin-bottom: 8px;
        font-weight: 300;
    }
    
    .display-text {
        color: #ffffff;
        font-size: 56px;
        font-weight: 300;
        text-align: right;
        word-wrap: break-word;
        letter-spacing: -1px;
    }
    
    /* Button styling */
    .stButton > button {
        width: 75px !important;
        height: 75px !important;
        font-size: 26px;
        font-weight: 400;
        border-radius: 50% !important;
        border: none;
        margin: 5px auto;
        transition: all 0.3s ease;
        display: block;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        font-family: 'SF Pro Display', 'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Number buttons - Dark gray with white text */
    .stButton > button[kind="secondary"] {
        background: rgba(51, 51, 51, 0.95);
        color: #ffffff;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .stButton > button[kind="secondary"]:hover {
        background: rgba(71, 71, 71, 0.95);
        transform: scale(1.05);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* Operation buttons - Orange/Coral gradient */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #ff6b6b 0%, #ff8e53 100%);
        color: white;
        font-weight: 500;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #ff5252 0%, #ff7043 100%);
        transform: scale(1.08);
        box-shadow: 0 8px 25px rgba(255, 107, 107, 0.4);
    }
    
    /* Special styling for 0 button - make it wider and pill-shaped */
    div[data-testid="column"]:has(.stButton button[data-testid*="0"]) .stButton > button {
        width: 160px !important;
        border-radius: 40px !important;
    }
    
    /* Active/Focus state */
    .stButton > button:active {
        transform: scale(0.95);
    }
    
    .stButton > button:focus {
        outline: none;
        box-shadow: 0 0 0 3px rgba(255, 107, 107, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# Display
st.markdown(f"""
<div class="display-box">
    <div class="expression-text">{st.session_state.expression}</div>
    <div class="display-text">{st.session_state.display}</div>
</div>
""", unsafe_allow_html=True)

# Button Layout - Row 1
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.button("C", key="clear", type="secondary", on_click=clear)
with col2:
    st.button("±", key="sign", type="secondary", on_click=toggle_sign)
with col3:
    st.button("%", key="mod", type="primary", on_click=set_operator, args=("%",))
with col4:
    st.button("÷", key="div", type="primary", on_click=set_operator, args=("÷",))

# Row 2
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.button("7", key="7", type="secondary", on_click=add_digit, args=(7,))
with col2:
    st.button("8", key="8", type="secondary", on_click=add_digit, args=(8,))
with col3:
    st.button("9", key="9", type="secondary", on_click=add_digit, args=(9,))
with col4:
    st.button("×", key="mul", type="primary", on_click=set_operator, args=("×",))

# Row 3
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.button("4", key="4", type="secondary", on_click=add_digit, args=(4,))
with col2:
    st.button("5", key="5", type="secondary", on_click=add_digit, args=(5,))
with col3:
    st.button("6", key="6", type="secondary", on_click=add_digit, args=(6,))
with col4:
    st.button("-", key="sub", type="primary", on_click=set_operator, args=("-",))

# Row 4
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.button("1", key="1", type="secondary", on_click=add_digit, args=(1,))
with col2:
    st.button("2", key="2", type="secondary", on_click=add_digit, args=(2,))
with col3:
    st.button("3", key="3", type="secondary", on_click=add_digit, args=(3,))
with col4:
    st.button("+", key="add", type="primary", on_click=set_operator, args=("+",))

# Row 5 - Special layout for 0 button
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    st.button("0", key="0", type="secondary", on_click=add_digit, args=(0,))
with col2:
    st.button(".", key="dot", type="secondary", on_click=add_decimal)
with col3:
    st.button("=", key="equal", type="primary", on_click=calculate)