import streamlit as st


def main() -> None:
    st.set_page_config(
        page_title="QuantCorner Monte Carlo Lab",
        page_icon="QC",
        layout="wide",
    )
    st.title("Monte Carlo Lab")


if __name__ == "__main__":
    main()
