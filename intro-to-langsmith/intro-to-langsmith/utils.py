def get_vector_db_retriever():
    # Dummy retriever for testing
    class Retriever:
        def invoke(self, question):
            class Doc:
                def __init__(self, content):
                    self.page_content = content
            return [Doc("Sample context about LangSmith.")]
    return Retriever()