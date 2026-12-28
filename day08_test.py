
import time

from studybuddy.loaders import load_all
from studybuddy.chains import get_llm

try:
    from langchain_classic.chains.summarize import load_summarize_chain
except ImportError:
    from langchain.chains.summarize import load_summarize_chain


print("Loading documents...")

documents = load_all("data")

print("Documents loaded:", len(documents))

if not documents:
    print("No documents found. Add a PDF or TXT file to data/")
    raise SystemExit


# Create both summarisation chains
llm = get_llm()

stuff_chain = load_summarize_chain(
    llm,
    chain_type="stuff"
)

map_reduce_chain = load_summarize_chain(
    llm,
    chain_type="map_reduce"
)


# Use the same documents for a fairer comparison
print("\nRunning Stuff method...")

start = time.perf_counter()

stuff_summary = stuff_chain.invoke(
    {"input_documents": documents}
)

stuff_time = time.perf_counter() - start

print("Stuff time:", round(stuff_time, 2), "seconds")


print("\nRunning Map-Reduce method...")

start = time.perf_counter()

map_reduce_summary = map_reduce_chain.invoke(
    {"input_documents": documents}
)

map_reduce_time = time.perf_counter() - start

print("Map-Reduce time:", round(map_reduce_time, 2), "seconds")


# Display summaries
print("\n===== STUFF SUMMARY =====")
print(stuff_summary["output_text"])

print("\n===== MAP-REDUCE SUMMARY =====")
print(map_reduce_summary["output_text"])


# Performance comparison
print("\n===== PERFORMANCE COMPARISON =====")

print("Stuff:", round(stuff_time, 2), "seconds")

print("Map-Reduce:", round(map_reduce_time, 2), "seconds")

if stuff_time < map_reduce_time:
    print("\nStuff method was faster.")
elif map_reduce_time < stuff_time:
    print("\nMap-Reduce method was faster.")
else:
    print("\nBoth methods took approximately the same time.")
