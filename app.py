import streamlit as st
from src.loader import load_pdf
from src.splitter import split_documents
from src.embedding import get_embedding_model
from src.vector_store import create_vector_store
from src.llm import get_llm

st.set_page_config(page_title="SmartDoc AI", layout="wide")
st.title("📄 SmartDoc AI - Hỏi đáp tài liệu")


# ✅ Cache vector store
@st.cache_resource
def build_vector_store(file_path):
    documents = load_pdf(file_path)
    chunks = split_documents(documents)
    embedding_model = get_embedding_model()
    return create_vector_store(chunks, embedding_model)


# Upload PDF
uploaded_file = st.file_uploader("Tải file PDF", type="pdf")

if uploaded_file is not None:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    st.success("Đã tải file!")

    # ✅ CHỈ build ở đây (sau khi có file)
    vector_store = build_vector_store("temp.pdf")

    # Nhập câu hỏi
    query = st.text_input("Nhập câu hỏi:")

    if st.button("Hỏi"):
        with st.spinner("Đang xử lý... ⏳"):

            results = vector_store.similarity_search(query, k=3)
            context = "\n\n".join([doc.page_content for doc in results])
            context = context[:2000]

            llm = get_llm()

            prompt = f"""
Bạn là một trợ lý AI thông minh.

Chỉ được trả lời dựa trên thông tin trong CONTEXT.
Nếu không tìm thấy, nói: "Không tìm thấy thông tin."

LUÔN trả lời bằng TIẾNG VIỆT.

CONTEXT:
{context}

CÂU HỎI:
{query}

TRẢ LỜI:
"""

            answer = llm.invoke(prompt)

        st.subheader("📌 Trả lời:")
        st.write(answer)

        with st.expander("📚 Xem context"):
            st.write(context)