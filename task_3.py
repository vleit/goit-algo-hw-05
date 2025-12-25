import time

#
# --KMP (Knuth-Morris-Pratt)--

def kmp_prefix_function(pattern):
    m = len(pattern)
    pi = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
            pi[i] = j
    return pi

def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    pi = kmp_prefix_function(pattern)
    j = 0
    positions = []
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            positions.append(i - m + 1)
            j = pi[j - 1]
    return positions


# --Rabin-Karp--

def rabin_karp_search(text, pattern, base=256, mod=101):
    n, m = len(text), len(pattern)
    hpattern = 0
    htext = 0
    h = 1
    result = []

    for i in range(m-1):
        h = (h * base) % mod

    for i in range(m):
        hpattern = (base * hpattern + ord(pattern[i])) % mod
        htext = (base * htext + ord(text[i])) % mod

    for i in range(n - m + 1):
        if hpattern == htext:
            if text[i:i+m] == pattern:
                result.append(i)
        if i < n - m:
            htext = (base * (htext - ord(text[i]) * h) + ord(text[i + m])) % mod
            if htext < 0:
                htext += mod
    return result


# --Boyer-Moore--

def bm_bad_char_table(pattern):
    table = {}
    m = len(pattern)
    for i in range(m - 1):
        table[pattern[i]] = m - i - 1
    return table

def bm_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return []
    table = bm_bad_char_table(pattern)
    result = []
    i = 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        if j < 0:
            result.append(i)
            i += m
        else:
            shift = table.get(text[i + j], m)
            i += shift
    return result


# --Benchmark--

def benchmark(texts, pattern):
    results = []
    for idx, text in enumerate(texts, 1):
        times = {}
        for algo_name, algo in [("Boyer-Moore", bm_search),
                                ("KMP", kmp_search),
                                ("Rabin-Karp", rabin_karp_search)]:
            start = time.time()
            algo(text, pattern)
            end = time.time()
            times[algo_name] = (end - start) * 1000 
        fastest = min(times, key=times.get)
        results.append({
            "text": f"Text {idx}",
            "times": times,
            "fastest": fastest
        })
    return results


# --Generate Markdown Report--

def generate_markdown(results):
    md = "# Порівняння алгоритмів пошуку підрядка\n\n"
    md += "У цьому звіті наведено результати виконання алгоритмів **Boyer-Moore**, **KMP** та **Rabin-Karp**.\n\n"
    
    for res in results:
        md += f"## {res['text']}\n\n"
        md += "| Алгоритм | Час виконання (ms) |\n"
        md += "|-----------|-----------------|\n"
        for algo, t in res["times"].items():
            md += f"| {algo} | {t:.4f} |\n"
        md += f"\n**Найшвидший алгоритм:** {res['fastest']}\n\n"
    
    md += "### Висновки\n\n"
    md += "- **Boyer-Moore** зазвичай найшвидший на коротких та середніх текстах.\n"
    md += "- **KMP** стабільно ефективний на великих текстах.\n"
    md += "- **Rabin-Karp** корисний для пошуку багатьох шаблонів одночасно або при використанні хешів.\n"
    return md



if __name__ == "__main__":
    text1 = "This is a simple example text for testing algorithms."
    text2 = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " \
            "Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."
    pattern = "text"

    results = benchmark([text1, text2], pattern)
    markdown_report = generate_markdown(results)

    print(markdown_report)

    with open("report.md", "w", encoding="utf-8") as f:
        f.write(markdown_report)
