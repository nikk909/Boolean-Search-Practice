import os
import re
import sys
from collections import defaultdict

# ==========================
# fixed folder: home/docs
# ==========================
DOCS_FOLDER = os.path.expanduser("~/docs")  # 自动定位到 home/docs

# ==========================
# text preprocessing: lowercase + tokenization
# ==========================
def preprocess(text):
    words = re.findall(r"\w+", text.lower())
    return words

# ==========================
# build inverted index for home/docs
# ==========================
def build_index():
    inverted_index = defaultdict(set)
    all_documents = set()

    if not os.path.exists(DOCS_FOLDER):
        print(f"Error: folder {DOCS_FOLDER} does not exist!")
        sys.exit(1)

    # traverse all files in home/docs
    for filename in os.listdir(DOCS_FOLDER):
        file_path = os.path.join(DOCS_FOLDER, filename)

        # only process text files (can add .md / .csv etc.)
        if not filename.endswith((".txt", ".md", ".csv")):
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
        except:
            continue

        words = preprocess(content)
        all_documents.add(filename)

        # build inverted index
        for word in words:
            inverted_index[word].add(filename)

    return inverted_index, all_documents

# ==========================
# boolean search engine
# ==========================
def search(query, index, all_docs):
    """
    simple boolean search (no parentheses):
    - space means AND: words in the same segment must hit
    - OR use keyword OR to segment (case-insensitive): segment and segment result do union
    - NOT use -term: exclude documents in the segment (equivalent to AND NOT term)
    """

    # ---- 1) preprocessing: segment OR ----
    # for example: "a b OR c -d" => groups = [["a","b"], ["c","-d"]]
    tokens = query.split()
    groups = [[]]  # each group use AND; group between use OR
    for tok in tokens:
        t = tok.strip()
        if not t:
            continue

        # allow write AND, but not mandatory (space is already AND)
        if t.upper() == "AND":
            continue

        if t.upper() == "OR":
            # new group: next group and previous group do OR
            if groups[-1]:
                groups.append([])
            else:
                # continuous OR or OR at the beginning: ignore extra OR
                pass
            continue

        groups[-1].append(t)

    # ---- 2) execute each segment: segment AND + segment NOT ----
    # finally: OR (union)
    result = set()

    for group in groups:
        # for a group:
        # - positive words (a,b) => must all appear => intersection
        # - negative words (-c) => exclude appear => subtraction
        #
        # if there is no positive words in the group, result starts from all_docs, then only NOT exclusion will be executed.
        include = []
        exclude = []

        for tok in group:
            if tok.startswith("-"):
                # -xxx means NOT xxx (only for the current group)
                exclude.append(tok[1:].lower())
            else:
                include.append(tok.lower())

        # calculate the matching set for the group
        group_result = set(all_docs)

        # first do AND (intersection): each include must hit
        for word in include:
            group_result &= index.get(word, set())

        # then do NOT (subtraction): exclude each exclude
        for word in exclude:
            group_result -= index.get(word, set())

        # group and group between do OR (union)
        result |= group_result

    return sorted(result)

# ==========================
# command line main program
# ==========================
def main():
    print("Supported: a and b or c -d")
    # ---- print docs preview (doc1/doc2/doc3) ----
    print("---- Docs Preview ----")
    for fn in ["doc1.txt", "doc2.txt", "doc3.txt"]:
        file_path = os.path.join(DOCS_FOLDER, fn)
        if not os.path.exists(file_path):
            print(f"--- {fn}: not found ---")  # document not found
            continue

        print(f"--- {fn} ---")  # document found
        with open(file_path, "r", encoding="utf-8") as f:
            print(f.read().strip())
            
    query = sys.argv[1]
    print(f"Indexing folder: {DOCS_FOLDER}")

    index, all_docs = build_index()
    print(f"Searching query: {query}")

    matches = search(query, index, all_docs)
    print("\n=== Matching documents ===")
    if matches:
        for doc in matches:
            print(f"- {doc}")
    else:
        print("No matching documents")
if __name__ == "__main__":
    main()