from src.loader import load_pdf
from src.splitter import split_documents
from src.embedding import get_embedding_model
from src.vector_store import create_vector_store
from src.llm import get_llm   # 👈 thêm dòng này

def main():
    # 1. Load
    documents = load_pdf("data/test.pdf")

    # 2. Split
    chunks = split_documents(documents)

    # 3. Embedding
    embedding_model = get_embedding_model()

    # 4. Vector DB
    vector_store = create_vector_store(chunks, embedding_model)

    # 5. Query
    query = "SmartDoc AI là gì?"

    results = vector_store.similarity_search(query, k=3)

    print("\n===== SEARCH RESULT =====")
    context = ""

    for i, doc in enumerate(results):
        print(f"\n--- Result {i} ---")
        print(doc.page_content[:300])

        # 👇 gom context lại
        context += doc.page_content + "\n"

    # =========================
    # 🔥 PHẦN QUAN TRỌNG (LLM)
    # =========================

    llm = get_llm()

    context = "\n\n".join([doc.page_content for doc in results])
    context = context[:2000]

    prompt = f"""
    Bạn là một trợ lý AI thông minh.

    Chỉ được trả lời dựa trên thông tin trong CONTEXT.
    Nếu không tìm thấy câu trả lời, hãy nói: "Không tìm thấy thông tin trong tài liệu."

    LUÔN trả lời bằng TIẾNG VIỆT.

    ---------------------
    CONTEXT:
    {context}
    ---------------------

    CÂU HỎI:
    {query}

    TRẢ LỜI:
    """

    answer = llm.invoke(prompt)

    print("\n===== AI ANSWER =====")
    print(answer.strip())


if __name__ == "__main__":
    main()