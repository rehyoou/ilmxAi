# app.py
import gradio as gr
from search import load_vectorstore

retriever = load_vectorstore()


def search_ui(q: str):
    docs = retriever.get_relevant_documents(q)
    outputs = []
    for d in docs:
        meta = d.metadata
        snippet = d.page_content[:1200]
        outputs.append({
            "source": meta.get("source"),
            "page": meta.get("page"),
            "text": snippet,
        })
    html = ""
    for i, o in enumerate(outputs, 1):
        html += f"<h4>{i}. {o['source']} — page {o['page']}</h4>"
        html += f"<pre style='white-space:pre-wrap'>{o['text']}</pre><hr/>"
    return html


def main():
    iface = gr.Interface(fn=search_ui, inputs="text", outputs="html", title="Books-only Search")
    iface.launch(server_name="0.0.0.0", server_port=7860)


if __name__ == "__main__":
    main()
