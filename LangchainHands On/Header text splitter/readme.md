### HTMLHeaderTextSplitter

# HTMLHeaderTextSplitter splits HTML documents based on header tags (<h1>, <h2>, etc.). It uses the headers to organize the content and stores the header hierarchy in the document metadata, while the associated body text becomes the page_content. It is commonly used to preserve the logical structure of HTML documents for RAG applications.

## The second value in headers_to_split_on is the metadata key name. HTMLHeaderTextSplitter stores the text inside HTML header tags (<h1>, <h2>, etc.) in the document's metadata using those keys, while the body text becomes page_content. This preserves the hierarchical structure of the HTML document and makes retrieval more informative.

## HTMLHeaderTextSplitter does not keep the header text in page_content. Instead, it stores the header values as metadata, allowing you to preserve the structure of the HTML document while keeping the content clean and well-organized. This is especially useful in RAG systems, where metadata can help with filtering, ranking, or displaying the source of retrieved information.