import ollama

from config import CHAT_MODEL
from vector_store import search_documents
from rag_pipeline import summarize_document


def ask_agent(vector_store, question, document_names, history=None):

    used_sources = {}

    def remember_sources(docs):
        for doc in docs:
            key = (
                doc["metadata"]["source"],
                doc["metadata"]["page"]
            )
            used_sources[key] = doc

    def search_uploaded_documents(query: str) -> str:
        """
        Search uploaded PDFs for information related to a question.

        Args:
            query: The question or topic to search for.
        """
        docs = search_documents(
            vector_store,
            query,
            top_k=5
        )

        remember_sources(docs)

        if not docs:
            return "No relevant information found."

        results = []

        for doc in docs:
            results.append(
                f"Document: {doc['metadata']['source']}\n"
                f"Page: {doc['metadata']['page']}\n"
                f"Content: {doc['page_content']}"
            )

        return "\n\n".join(results)

    def compare_documents(
        document_one: str,
        document_two: str,
        topic: str
    ) -> str:
        """
        Compare two uploaded PDFs on a specified topic.

        Args:
            document_one: First PDF filename.
            document_two: Second PDF filename.
            topic: Topic to compare between the PDFs.
        """
        first_docs = search_documents(
            vector_store,
            topic,
            top_k=3,
            source_filter=document_one
        )

        second_docs = search_documents(
            vector_store,
            topic,
            top_k=3,
            source_filter=document_two
        )

        docs = first_docs + second_docs
        remember_sources(docs)

        if not docs:
            return "No matching content found."

        results = []

        for doc in docs:
            results.append(
                f"Document: {doc['metadata']['source']}\n"
                f"Page: {doc['metadata']['page']}\n"
                f"Content: {doc['page_content']}"
            )

        return "\n\n".join(results)

    def summarize_uploaded_document(document_name: str) -> str:
        """
        Summarize one uploaded PDF.

        Args:
            document_name: Exact uploaded PDF filename.
        """
        summary, docs = summarize_document(
            vector_store,
            document_name
        )

        remember_sources(docs)

        return summary

    available_functions = {
        "search_uploaded_documents": search_uploaded_documents,
        "compare_documents": compare_documents,
        "summarize_uploaded_document": summarize_uploaded_document
    }

    tools = list(available_functions.values())

    messages = [
        {
            "role": "system",
            "content": f"""
You are a PDF research AI agent.

Uploaded PDFs:
{", ".join(document_names)}

You have three tools:
- Search uploaded documents.
- Compare two uploaded documents.
- Summarize an uploaded document.

Instructions:
1. Use the search tool for questions about document content.
2. Use the comparison tool when asked to compare two documents.
3. Use the summary tool when asked to summarize a document.
4. Use exact uploaded filenames when calling tools.
5. Base your answer on tool results.
6. Mention document names and page numbers where available.
7. Never invent document content.
"""
        }
    ]

    if history:
        messages.extend([
    {
        "role": item["role"],
        "content": item["content"]
    }
    for item in history[-6:]
])

    messages.append({
        "role": "user",
        "content": question
    })

    # Allow a few tool-calling rounds.
    for _ in range(4):
        response = ollama.chat(
            model=CHAT_MODEL,
            messages=messages,
            tools=tools,
            options={"temperature": 0}
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls

        if not tool_calls:
            return (
                response.message.content,
                list(used_sources.values())
            )

        for tool_call in tool_calls:
            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            function_to_call = available_functions.get(function_name)

            if function_to_call:
                try:
                    output = function_to_call(**arguments)
                except Exception as error:
                    output = f"Tool error: {error}"
            else:
                output = "Unknown tool requested."

            messages.append({
                "role": "tool",
                "tool_name": function_name,
                "content": str(output)
            })

    return (
        "I could not complete the tool-calling process. Please try again.",
        list(used_sources.values())
    )