import streamlit as st

st.set_page_config(
    page_title="Python Data Types Explorer",
    page_icon="🐍",
    layout="wide"
)

st.title("🐍 Python Data Types Explorer")

st.write(
    "Welcome! Learn all Python data types "
    "with examples and practical demonstrations."
)

st.sidebar.title("Python Data Types")

option = st.sidebar.selectbox(
    "Choose Data Type",
    [
        "Home",
        "Integer",
        "Float",
        "Complex",
        "String",
        "Boolean",
        "List",
        "Tuple",
        "Range",
        "Dictionary",
        "Set",
        "Frozen Set",
        "Bytes",
        "Bytearray",
        "Memoryview",
        "NoneType"
    ]
)

if option == "Home":
    st.subheader("Introduction to Python Data Types")

    st.write("""
    Python Data Types define the type of value
    stored in a variable.

    Python supports different data types such as:

    1. Numeric
    2. Text
    3. Boolean
    4. Sequence
    5. Mapping
    6. Set
    7. Binary
    8. NoneType
    """)

elif option == "Integer":
    st.subheader("Integer Data Type")

    a = 100

    st.code("a = 100")
    st.write("Output:", a)
    st.write("Data Type:", type(a))

elif option == "Float":
    st.subheader("Float Data Type")

    a = 25.5

    st.code("a = 25.5")
    st.write("Output:", a)
    st.write("Data Type:", type(a))

elif option == "Complex":
    st.subheader("Complex Data Type")

    a = 2 + 3j

    st.code("a = 2 + 3j")
    st.write("Output:", a)
    st.write("Data Type:", type(a))

elif option == "String":
    st.subheader("String Data Type")

    name = "Python Programming"

    st.code('name = "Python Programming"')
    st.write(name)
    st.write("Data Type:", type(name))

elif option == "Boolean":
    st.subheader("Boolean Data Type")

    a = True

    st.code("a = True")
    st.write(a)
    st.write("Data Type:", type(a))
elif option == "List":
    st.subheader("List Data Type")

    a = [10, 20, 30]

    st.code("a = [10, 20, 30]\na.append(40)")
    a.append(40)

    st.write("Output:", a)
    st.write("Data Type:", type(a))
    st.info("List stores multiple values and is mutable.")


elif option == "Tuple":
    st.subheader("Tuple Data Type")

    a = (10, 20, 30)

    st.code("a = (10, 20, 30)")
    st.write("Output:", a)
    st.write("Data Type:", type(a))
    st.info("Tuple stores multiple values and is immutable.")


elif option == "Range":
    st.subheader("Range Data Type")

    a = range(1, 6)

    st.code("a = range(1, 6)\nprint(list(a))")
    st.write("Output:", list(a))
    st.write("Data Type:", type(a))
    st.info("Range generates a sequence of numbers.")


elif option == "Dictionary":
    st.subheader("Dictionary Data Type")

    a = {
        "name": "Ramya",
        "age": 19,
        "branch": "CSE"
    }

    st.code('''a = {
    "name": "Ramya",
    "age": 19,
    "branch": "CSE"
}''')

    st.write("Output:", a)
    st.write("Student Name:", a["name"])
    st.write("Data Type:", type(a))
    st.info("Dictionary stores data in key-value pairs.")


elif option == "Set":
    st.subheader("Set Data Type")

    a = {10, 20, 30, 10}

    st.code("a = {10, 20, 30, 10}")
    st.write("Output:", a)
    st.write("Data Type:", type(a))
    st.info("Set stores unique values without duplicates.")


elif option == "Frozen Set":
    st.subheader("Frozen Set Data Type")

    a = frozenset([10, 20, 30])

    st.code("a = frozenset([10, 20, 30])")
    st.write("Output:", a)
    st.write("Data Type:", type(a))
    st.info("Frozen set is immutable.")


elif option == "Bytes":
    st.subheader("Bytes Data Type")

    a = bytes([65, 66, 67])

    st.code("a = bytes([65, 66, 67])")
    st.write("Output:", a)
    st.write("Data Type:", type(a))
    st.info("Bytes stores immutable binary data.")
