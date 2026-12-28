from studybuddy.loaders import load_all
print("Loaders imported successfully!")

documents = load_all("data")

print("Total documents:", len(documents))

for i, document in enumerate(documents, start=1):
    print(f"\nDocument {i}")
    print("Metadata:", document.metadata)
    print("Content:", document.page_content[:200])



from studybuddy.loaders import load_all

