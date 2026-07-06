### Recursive Json Text Splitter

## Why doesn't it have create_documents()? Because its input is already structured data (a Python dict/JSON). Its job is to recursively split that JSON into smaller JSON objects while preserving structure, not to convert text into Document objects.