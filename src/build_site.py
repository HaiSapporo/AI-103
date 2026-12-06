"""Build the AzureAIEngineer site.  Run:  python3 src/build_site.py"""
import html, json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from d12 import LESSONS as L12
from d345 import LESSONS345
import big_picture, d1_plain, d2_plain, d3_plain, d4_plain, d5_plain, memory_lookup
import importlib
def extra_html(names):
    out = []
    for n in names:
        try:
            out.append(importlib.import_module(n).html())
        except ModuleNotFoundError:
            pass
    return "\n".join(out)
PLAIN = {1: d1_plain, 2: d2_plain, 3: d3_plain, 4: d4_plain, 5: d5_plain}
import bank_d1, bank_d2, lessons_d1, lessons_d2, mock1, mock2, dom3, dom4, dom5, model_guide, tco_page, glossary_page

LESSONS = [l for l in L12 + LESSONS345]
E = html.escape
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@500;600&display=swap">'

def _md_inline(s):
    s = E(s)
    s = re.sub(r"`([^`]+)`", r'<span class="k">\1</span>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)

def md(s):
    if "\n::vi::" in s:
        en, vi = s.split("\n::vi::", 1)
        return f'{_md_inline(en)}<span class="vi">{_md_inline(vi)}</span>'
    return _md_inline(s)

def page(title, rel, body, extra_head="", scripts=""):
    nav = [("Home", "index.html"), ("Study guide", "AI-103/index.html"), ("Glossary", "Glossary/index.html"), ("Big picture", "Big-Picture/index.html"), ("Remember or look up", "Memory-vs-Lookup/index.html"), ("D1", "D1-Plan-Manage/index.html"), ("D2", "D2-GenAI-Agents/index.html"), ("D3", "D3-Vision/index.html"), ("D4", "D4-Text/index.html"), ("D5", "D5-Extraction/index.html"), ("Choose a model", "Choose-Model/index.html"), ("Agent TCO", "Agent-TCO/index.html"), ("Mock #1", "Mock-Exam-1/index.html"), ("Mock #2", "Mock-Exam-2/index.html")]
    links = "".join(f'<li><a href="{rel}{h}">{t}</a></li>' for t, h in nav)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>{FONTS}<link rel="stylesheet" href="{rel}assets/site.css">{extra_head}</head>
<body><div class="bar"><div class="bar-in"><a class="brand" href="{rel}index.html">Azure AI Engineer · AI-103</a><ul class="nav">{links}</ul><button type="button" class="vi-toggle" id="viToggle" aria-pressed="true" title="Bật/tắt bản dịch tiếng Việt">VN: Bật</button></div></div>
<main>{body}</main>
<footer>Original study material for Microsoft exam AI-103. Not affiliated with Microsoft. Practice items are original and are not real exam questions. Facts checked against Microsoft Learn on 8 October 2026.<span class="vi">Tài liệu học tập tự biên soạn cho kỳ thi Microsoft AI-103. Không liên kết với Microsoft. Các câu hỏi luyện tập được viết mới, không phải đề thi thật. Kiến thức được đối chiếu theo Microsoft Learn ngày 8/10/2026.</span></footer>
<script src="{rel}assets/bilingual.js"></script>{scripts}</body></html>"""

# ---------- validation ----------
def best_seed(bank):
    """Pick the shuffle seed that balances answer positions and keeps length strategies near chance."""
    import copy
    def score(seed):
        b = copy.deepcopy(bank); r = random.Random(seed); sg = []
        for q in b["items"]:
            if q["type"] in ("single", "multi"):
                idx = list(range(len(q["options"]))); r.shuffle(idx); q["options"] = [q["options"][i] for i in idx]
                if q["type"] == "single": q["answer"] = idx.index(q["answer"]); sg.append(q)
        pos = [sum(q["answer"] == k for q in sg) for k in range(4)]
        lo = sum(max(range(4), key=lambda k: (len(q["options"][k]), -k)) == q["answer"] for q in sg)
        sh = sum(min(range(4), key=lambda k: (len(q["options"][k]), k)) == q["answer"] for q in sg)
        return (max(pos) - min(pos)) * 3 + max(lo, sh)
    return min(range(1, 600), key=score)

def validate(bank):
    rng = random.Random(best_seed(bank)); fail = []
    singles = [q for q in bank["items"] if q["type"] == "single"]
    for q in bank["items"]:
        if q["type"] in ("single", "multi"):
            idx = list(range(len(q["options"]))); rng.shuffle(idx)
            q["options"] = [q["options"][i] for i in idx]
            if q["type"] == "single": q["answer"] = idx.index(q["answer"])
            else: q["answer"] = sorted(idx.index(a) for a in q["answer"])
            if q.get("runner") is not None: q["runner"] = idx.index(q["runner"])
    def rate(pick): return sum(pick(q) == q["answer"] for q in singles) / max(1, len(singles))
    longest = rate(lambda q: max(range(4), key=lambda k: (len(q["options"][k]), -k)))
    shortest = rate(lambda q: min(range(4), key=lambda k: (len(q["options"][k]), k)))
    pos = [sum(q["answer"] == k for q in singles) for k in range(4)]
    if max(pos) - min(pos) > max(2, len(singles) // 4): fail.append(f"answer positions skewed {pos}")
    if longest > .35: fail.append(f"pick-longest {longest:.0%}")
    if shortest > .35: fail.append(f"pick-shortest {shortest:.0%}")
    for q in bank["items"]:
        if q["type"] == "multi":
            right = [len(q["options"][a]) for a in q["answer"]]; wrong = [len(o) for k, o in enumerate(q["options"]) if k not in q["answer"]]
            if min(right) > max(wrong): fail.append(f"{q['id']}: correct options are the longest")
        if q["type"] == "yesno":
            ys = sum(s["answer"] for s in q["statements"])
            if ys in (0, len(q["statements"])): fail.append(f"{q['id']}: all statements share one answer")
    sol = [q["answer"] for q in bank["items"] if q["type"] == "solution"]
    if sol and (all(sol) or not any(sol)): fail.append("solution series all one answer")
    kinds = {}
    for q in bank["items"]: kinds[q["type"]] = kinds.get(q["type"], 0) + 1
    print(f"{bank['id']}: {len(bank['items'])} items {kinds} · singles pick-longest={longest:.0%} pick-shortest={shortest:.0%} positions={pos}")
    print("  VALIDATION:", "PASS" if not fail else fail)
    return not fail

# ---------- pages ----------
def lessons_html(d):
    out = []
    for l in [x for x in LESSONS if str(x["d"]) == str(d)]:
        facts = "".join(f"<li>{md(f)}</li>" for f in l["facts"])
        traps = "".join(f"<li>{md(f)}</li>" for f in l.get("traps", []))
        code = f'<div class="box"><h4>In code<span class="vi">Trong mã nguồn</span></h4><pre class="code">{E(l["code"])}</pre></div>' if l.get("code") else ""
        src = " · ".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(u.replace("https://learn.microsoft.com/en-us/", "learn: "))}</a>' for u in l.get("src", []))
        out.append(f'''<details class="tile" id="L-{l["id"]}"><summary><b>{md(l["title"])}</b> <span class="note">· {md(l["skill"])}</span></summary>
<div style="display:grid;gap:10px;margin-top:10px"><p class="lede" style="font-size:16.5px">{md(l["plain"])}</p>
<div class="tiles"><div class="box"><h4>Key facts<span class="vi">Kiến thức trọng tâm</span></h4><ul>{facts}</ul></div>{code}</div>
{f'<div class="box" style="border-color:var(--bad)"><h4 style="color:var(--bad)">Exam traps<span class="vi">Bẫy thường gặp trong đề thi</span></h4><ul>{traps}</ul></div>' if traps else ''}
{f'<div class="frame"><b>Hands-on / Thực hành:</b> {md(l["lab"])}</div>' if l.get("lab") else ''}
<p class="note">Source: {src}</p></div></details>''')
    return "\n".join(out)

def d1_more():
    body = extra_html(["d1_plain_a", "d1_plain_b", "d1_plain_c"])
    if not body: return ""
    return '<div class="eyebrow"><b>More Domain 1</b>Setup, security, Content Safety settings and monitoring<span class="vi">Bổ sung Domain 1 · Thiết lập, bảo mật, cấu hình Content Safety và giám sát</span></div>\n' + body

def build():
    ok = validate(bank_d1.BANK)
    os.makedirs(os.path.join(ROOT, "D1-Plan-Manage"), exist_ok=True)
    open(os.path.join(ROOT, "D1-Plan-Manage", "bank.js"), "w", encoding="utf-8").write("window.BANK=" + json.dumps(bank_d1.BANK, ensure_ascii=False) + ";")
    practice = page("D1 practice · AI-103", "../", f'''<div class="eyebrow"><b>Domain 1 · 25–30%</b>Plan and manage an Azure AI solution</div>
<h1>D1 practice <span>bank</span></h1>
<p class="lede">{len(bank_d1.BANK["items"])} original items in the exam's formats: choose one, choose two, yes/no statements, put in order, complete the code, and a problem/solution series. <em>Practice mode explains each answer; exam mode is timed and scores at the end.</em></p>
<p class="note">In the real exam, problem/solution items can't be revisited once answered; exam mode here locks them the same way. Microsoft Learn is open during the real exam, so each explanation links the page where the answer lives.</p>
<div id="bank"></div>''', scripts='<script src="bank.js"></script><script src="../assets/practice.js"></script>')
    open(os.path.join(ROOT, "D1-Plan-Manage", "practice.html"), "w", encoding="utf-8").write(practice)
    hub = page("D1 lessons · AI-103", "../", f'''<div class="eyebrow"><b>Domain 1 · 25–30%</b>Plan and manage an Azure AI solution<span class="vi">Miền kiến thức 1 · 25–30% · Lập kế hoạch và quản lý giải pháp Azure AI</span></div>
<h1>Plan and <span>manage</span><span class="vi">Lập kế hoạch và quản lý</span></h1>
<p class="lede">Choosing models and services, setting up Foundry, managing and securing it, and responsible AI. <em>Read a lesson, then test it in the practice bank.</em><span class="vi">Lựa chọn mô hình và dịch vụ, thiết lập Microsoft Foundry, quản lý và bảo mật hệ thống, cùng AI có trách nhiệm (Responsible AI). <em>Đọc bài học trước, sau đó tự kiểm tra với ngân hàng câu hỏi luyện tập.</em></span></p>
<div class="tiles"><a class="tile" href="practice.html"><span class="lv">Practice · Luyện tập</span><b>D1 practice bank →<span class="vi">Ngân hàng câu hỏi D1 →</span></b><p>{len(bank_d1.BANK["items"])} items, all formats, practice or timed exam mode.<span class="vi">{len(bank_d1.BANK["items"])} câu hỏi đủ mọi định dạng đề thi, có chế độ luyện tập và thi bấm giờ.</span></p></a>
<a class="tile" href="../Labs/week-01-keyless-call.html"><span class="lv">Lab · Thực hành</span><b>Week 1 lab →<span class="vi">Bài lab Tuần 1 →</span></b><p>Keyless call to a Foundry model, with a break-it exercise.<span class="vi">Gọi mô hình Foundry không cần API key, kèm bài tập cố tình tạo lỗi để hiểu cơ chế.</span></p></a></div>
{d1_plain.html()}
{d1_more()}
<h2>Condensed revision notes<span class="vi">Ghi chú ôn tập rút gọn</span></h2>
<p class="note">Short notes for the last days before the exam. Read the plain lessons above first.<span class="vi">Tóm tắt ngắn gọn để ôn nhanh những ngày sát kỳ thi. Nên đọc các bài học diễn giải dễ hiểu ở trên trước.</span></p>
{cards_html(lessons_d1, "d1")}
<h2>All D1 lessons<span class="vi">Tất cả bài học cốt lõi của D1</span></h2>
<div style="display:grid;gap:10px">{lessons_html(1)}</div>''')
    open(os.path.join(ROOT, "D1-Plan-Manage", "index.html"), "w", encoding="utf-8").write(hub)
    return ok

def cards_html(mod, prefix):
    out = []
    for cid, cname in mod.CLUSTERS:
        cards = [c for c in mod.CARDS if c["c"] == cid]
        items = []
        for c in cards:
            steps = "".join(f"<li>{md(x)}</li>" for x in c["steps"])
            facts = "".join(f"<li>{md(x)}</li>" for x in c["facts"])
            traps = "".join(f"<li>{md(x)}</li>" for x in c["traps"])
            checks = " · ".join(f'<a href="practice.html#Q-{q}">{q}</a>' for q in c["checks"])
            t = c.get("table")
            table = ('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{md(h)}</th>" for h in t["head"]) + '</tr></thead><tbody>' +
                     "".join("<tr>" + "".join(f"<td>{md(x)}</td>" for x in r) + "</tr>" for r in t["rows"]) + '</tbody></table></div>') if t else ""
            bridge = f'<div class="bridge"><b>Bridge / Liên hệ:</b> {md(c["bridge"])}</div>' if c.get("bridge") else ""
            items.append(f'''<article class="card" id="C-{c["id"]}"><header><span class="cid">{c["id"]}</span><h3>{md(c["title"])}</h3></header>
<p class="one">{md(c["one"])}</p>
{bridge}
<div class="cgrid"><div class="box"><h4>How it works<span class="vi">Cách hoạt động</span></h4><ol>{steps}</ol></div><div class="box"><h4>Must know<span class="vi">Cần nhớ</span></h4><ul>{facts}</ul></div></div>
{table}<div class="box trapbox"><h4>Traps<span class="vi">Bẫy dễ nhầm</span></h4><ul>{traps}</ul></div>
<p class="note">Check yourself / Tự kiểm tra: {checks} · <a href="{E(c["src"])}" target="_blank" rel="noopener">Microsoft Learn</a></p></article>''')
        out.append(f'<section class="cluster"><h2><span class="cl">{cid}</span>{md(cname)}</h2>{"".join(items)}</section>')
    return "\n".join(out)

def build_domain2():
    validate(bank_d2.BANK)
    d = os.path.join(ROOT, "D2-GenAI-Agents"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "bank.js"), "w", encoding="utf-8").write("window.BANK=" + json.dumps(bank_d2.BANK, ensure_ascii=False) + ";")
    n = len(bank_d2.BANK["items"])
    open(os.path.join(d, "practice.html"), "w", encoding="utf-8").write(page("D2 practice · AI-103", "../", f'''<div class="eyebrow"><b>Domain 2 · 30–35%</b>Implement generative AI and agentic solutions</div>
<h1>D2 practice <span>bank</span></h1>
<p class="lede">{n} original items in the exam's formats. <em>Practice mode explains each answer; exam mode is timed and scores at the end.</em></p>
<p class="note">Problem/solution items lock once answered in exam mode, as in the real exam. Each explanation links the Microsoft Learn page where the answer lives.</p>
<div id="bank"></div>''', scripts='<script src="bank.js"></script><script src="../assets/practice.js"></script>'))
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("D2 lessons · AI-103", "../", f'''<div class="eyebrow"><b>Domain 2 · 30–35%</b>Implement generative AI and agentic solutions<span class="vi">Miền kiến thức 2 · 30–35% · Triển khai giải pháp AI tạo sinh và Agent</span></div>
<h1>Generative AI <span>and agents</span><span class="vi">AI tạo sinh và tác tử (Agents)</span></h1>
<p class="lede">The biggest domain, and the one closest to CCA-F. <em>Plain lessons first, then short revision notes.</em><span class="vi">Miền kiến thức chiếm tỷ trọng lớn nhất và gần với CCA-F nhất. <em>Đọc các bài học diễn giải dễ hiểu trước, rồi đến ghi chú ôn tập ngắn.</em></span></p>
<div class="frame"><b>How the exam asks:</b> about 80% of questions are Azure-specific (which service, setting, role, SDK call, or GA vs preview) and about 20% are concept-led. CCA-F gives you the why; these cards give you Azure's names, defaults, limits and traps.<span class="vi"><b>Cách đề thi đặt câu hỏi:</b> khoảng 80% câu hỏi gắn trực tiếp với Azure (dịch vụ nào, cấu hình nào, vai trò nào, lệnh SDK nào, hay trạng thái GA so với preview) và khoảng 20% kiểm tra khái niệm nền tảng. CCA-F cho bạn hiểu “tại sao”; các thẻ này cung cấp tên dịch vụ, giá trị mặc định, giới hạn và bẫy thi của Azure.</span></div>
<div class="tiles"><a class="tile" href="practice.html"><span class="lv">Practice · Luyện tập</span><b>D2 practice bank →<span class="vi">Ngân hàng câu hỏi D2 →</span></b><p>{n} items, all formats, practice or timed exam mode.<span class="vi">{n} câu hỏi đủ mọi định dạng, chế độ luyện tập hoặc thi bấm giờ.</span></p></a></div>
{d2_plain.html()}
<h2>Condensed revision notes<span class="vi">Ghi chú ôn tập rút gọn</span></h2>
<p class="note">Short notes for the last days before the exam. Read the plain lessons above first.<span class="vi">Tóm tắt ngắn gọn cho những ngày cuối trước kỳ thi. Hãy đọc các bài học diễn giải dễ hiểu ở trên trước.</span></p>
{cards_html(lessons_d2, "d2")}'''))

def build_lab():
    code = open(os.path.join(ROOT, "skeletons", "01-keyless-call", "main.py"), encoding="utf-8").read()
    def brk(n, title, title_vi, do, do_vi, see, see_vi, why, why_vi, q):
        return f'''<div class="box"><h4>Break it {n} · {title}<span class="vi">Thử phá hỏng {n} · {title_vi}</span></h4>
<p><b>Do:</b> {do}<span class="vi"><b>Thực hiện:</b> {do_vi}</span></p>
<p><b>You will see:</b> {see}<span class="vi"><b>Kết quả bạn sẽ thấy:</b> {see_vi}</span></p>
<p><b>Why it matters for the exam:</b> {why}<span class="vi"><b>Vì sao quan trọng khi đi thi:</b> {why_vi}</span></p>
<p class="note">Practice / Luyện tập: <a href="../D1-Plan-Manage/practice.html#Q-{q}">{q}</a></p></div>'''
    body = f'''<div class="eyebrow"><b>Lab · Week 1</b>Plan and manage · Foundry foundations<span class="vi">Bài thực hành · Tuần 1 · Lập kế hoạch và quản lý · Nền tảng Microsoft Foundry</span></div>
<h1>A keyless call to a <span>Foundry model</span><span class="vi">Gọi mô hình Foundry không cần API key</span></h1>
<p class="lede">Create a project, deploy a small model, and call it from Python with no API key. <em>Then break it four ways, the ways the exam asks about.</em><span class="vi">Tạo một project, triển khai một mô hình nhỏ và gọi nó từ Python mà không dùng API key. <em>Sau đó cố tình làm hỏng theo bốn cách — đúng bốn tình huống đề thi hay hỏi.</em></span></p>
<div class="tiles">
<div class="tile"><span class="lv">Time · Thời lượng</span><b>45 minutes<span class="vi">45 phút</span></b><p>Portal setup, one Python script, four break-it exercises.<span class="vi">Thiết lập trên cổng portal, một script Python và bốn bài tập cố tình tạo lỗi.</span></p></div>
<div class="tile"><span class="lv">Cost · Chi phí</span><b>A few cents<span class="vi">Vài xu USD</span></b><p>Pay-per-token on a small model. Delete the resource group afterwards.<span class="vi">Trả theo token trên một mô hình nhỏ. Xóa resource group ngay sau khi làm xong.</span></p></div>
<div class="tile"><span class="lv">Subscription · Gói đăng ký</span><b>Pay-as-you-go needed<span class="vi">Cần gói Pay-as-you-go</span></b><p>Free-trial subscriptions have zero model quota. Upgrading to pay-as-you-go unlocks it and keeps the free credit.<span class="vi">Gói dùng thử miễn phí (Free trial) có hạn mức model bằng 0. Nâng cấp lên Pay-as-you-go sẽ mở khóa quota mà vẫn giữ lại phần credit miễn phí.</span></p></div>
<div class="tile"><span class="lv">No subscription? · Không có tài khoản Azure?</span><b>Read along<span class="vi">Đọc theo hướng dẫn</span></b><p>Every step shows the expected result, so you can follow without running it.<span class="vi">Mọi bước đều ghi sẵn kết quả kỳ vọng để bạn vẫn theo dõi và hiểu rõ mà không cần chạy thật.</span></p></div>
</div>
<h2>Steps<span class="vi">Các bước thực hiện</span></h2>
<div class="box"><ul>
<li><b>1.</b> In the Foundry portal (ai.azure.com), create a project. This creates a Foundry resource with the project inside it.<span class="vi"><b>1.</b> Trong cổng Foundry portal (ai.azure.com), tạo một project. Thao tác này sẽ tạo một Foundry resource kèm project nằm bên trong.</span></li>
<li><b>2.</b> Deploy <span class="k">gpt-5-mini</span> with the <b>Global Standard</b> deployment type.<span class="vi"><b>2.</b> Triển khai mô hình <span class="k">gpt-5-mini</span> với kiểu triển khai <b>Global Standard</b>.</span></li>
<li><b>3.</b> In the project's Access control (IAM), assign yourself <b>Foundry User</b>. Note the least-privilege choice: not Owner, not Azure AI Developer.<span class="vi"><b>3.</b> Trong mục Access control (IAM) của project, gán cho chính bạn vai trò <b>Foundry User</b>. Chú ý nguyên tắc đặc quyền tối thiểu (least-privilege): không dùng Owner, không dùng Azure AI Developer.</span></li>
<li><b>4.</b> Copy the project endpoint: <span class="k">https://&lt;resource&gt;.services.ai.azure.com/api/projects/&lt;project&gt;</span>.<span class="vi"><b>4.</b> Sao chép project endpoint: <span class="k">https://&lt;resource&gt;.services.ai.azure.com/api/projects/&lt;project&gt;</span>.</span></li>
<li><b>5.</b> On your machine: <span class="k">pip install "azure-ai-projects&gt;=2.3" azure-identity openai</span>, then <span class="k">az login</span>, then set <span class="k">PROJECT_ENDPOINT</span> and <span class="k">MODEL_DEPLOYMENT</span>.<span class="vi"><b>5.</b> Trên máy của bạn: chạy <span class="k">pip install "azure-ai-projects&gt;=2.3" azure-identity openai</span>, tiếp theo chạy <span class="k">az login</span>, rồi thiết lập biến môi trường <span class="k">PROJECT_ENDPOINT</span> và <span class="k">MODEL_DEPLOYMENT</span>.</span></li>
<li><b>6.</b> Run the script below.<span class="vi"><b>6.</b> Chạy đoạn mã Python bên dưới.</span></li></ul></div>
<pre class="code">{E(code)}</pre>
<div class="box"><h4>Expected output (illustrative; wording varies run to run)<span class="vi">Kết quả kỳ vọng (minh họa; câu chữ có thể thay đổi giữa các lần chạy)</span></h4><pre class="code">Rear-end collision in Pune on 6 Oct; no injuries; bumper and tail light damaged.
Third party admitted fault; photos are on file.

[tokens] input=74 output=152</pre><p class="note">Output tokens include the model's reasoning tokens, which are billed as output.<span class="vi">Token đầu ra (output tokens) bao gồm cả token suy luận (reasoning tokens) của mô hình, và chúng được tính phí như output tokens.</span></p></div>
<h2>Break it on purpose<span class="vi">Cố tình tạo lỗi để nắm vững bản chất</span></h2>
<div class="tiles">
{brk(1, "Remove your role", "Gỡ bỏ vai trò của bạn",
     "In IAM, remove your Foundry User assignment and run again (role changes can take a few minutes).",
     "Trong IAM, gỡ quyền Foundry User của bạn rồi chạy lại (thay đổi quyền có thể mất vài phút để có hiệu lực).",
     "an HTTP 403 permission error for your identity.",
     "một lỗi phân quyền HTTP 403 đối với danh tính (identity) của bạn.",
     "keyless access is only as good as the role behind it; Foundry User is the least privilege for building.",
     "truy cập không cần key chỉ hoạt động khi có đúng vai trò đứng sau; Foundry User là vai trò đặc quyền tối thiểu để phát triển ứng dụng.",
     "d1-q1")}
{brk(2, "Use the old length parameter", "Dùng tham số giới hạn độ dài kiểu cũ",
     "Replace max_output_tokens=300 with max_tokens=300.",
     "Thay max_output_tokens=300 bằng max_tokens=300.",
     "an HTTP 400 error: the parameter isn't supported for this model.",
     "lỗi HTTP 400: tham số này không được hỗ trợ cho mô hình này.",
     "reasoning models reject max_tokens and temperature; the Responses API uses max_output_tokens.",
     "các mô hình suy luận (reasoning models) từ chối max_tokens và temperature; Responses API sử dụng max_output_tokens.",
     "d1-c1")}
{brk(3, "Use an API key instead", "Dùng API key thay thế",
     "Create the client with the resource key instead of DefaultAzureCredential, then try to create an agent or run an evaluation.",
     "Khởi tạo client bằng resource key thay vì DefaultAzureCredential, sau đó thử tạo một agent hoặc chạy evaluation.",
     "model calls may work, but agents and evaluations fail: they require Entra ID.",
     "gọi mô hình có thể chạy được, nhưng agent và evaluation sẽ thất bại: chúng bắt buộc dùng Entra ID.",
     "keys grant full access with no role scoping, and Foundry's agent and evaluation features don't accept them.",
     "API key cấp toàn quyền mà không giới hạn theo vai trò RBAC, và các tính năng agent cũng như evaluation của Foundry không chấp nhận API key.",
     "d1-y2")}
{brk(4, "Hit the rate limit", "Chạm ngưỡng giới hạn tốc độ (rate limit)",
     "Lower the deployment's TPM to the minimum and send 30 requests in parallel.",
     "Hạ giới hạn TPM của deployment xuống mức tối thiểu rồi gửi đồng thời 30 yêu cầu song song.",
     "some requests return HTTP 429 with a Retry-After value.",
     "một số yêu cầu trả về lỗi HTTP 429 kèm tiêu đề Retry-After.",
     "a 429 means wait and back off; then check quota per model and deployment type.",
     "lỗi 429 nghĩa là cần chờ và lùi thời gian thử lại (backoff); sau đó kiểm tra hạn mức quota theo từng mô hình và từng kiểu triển khai.",
     "d1-o1")}
</div>
<h2>Clean up<span class="vi">Dọn dẹp tài nguyên</span></h2>
<div class="frame">Delete the resource group that holds the Foundry resource. Deployments and quota are released with it.<span class="vi">Xóa resource group đang chứa Foundry resource. Các bản triển khai (deployments) và hạn mức quota sẽ tự động được giải phóng theo.</span></div>'''
    os.makedirs(os.path.join(ROOT, "Labs"), exist_ok=True)
    open(os.path.join(ROOT, "Labs", "week-01-keyless-call.html"), "w", encoding="utf-8").write(page("Week 1 lab · AI-103", "../", body))

def build_mock(b, folder, n):
    ok = validate(b)
    stems = [len(q["stem"].split()) for q in b["items"] if not q.get("case") and q["type"] not in ("yesno", "solution")]
    case_words = {k: len(" ".join(x for t in c["tabs"] for x in t["items"]).split()) for k, c in b["cases"].items()}
    lvl = sum(stems) / len(stems) >= 40 and min(stems) >= 35 and min(case_words.values()) >= 700
    print(f"  EXAM LEVEL: stem mean {sum(stems)/len(stems):.0f} min {min(stems)} · case words {case_words} →", "PASS" if lvl else "FAIL")
    ok = ok and lvl
    d = os.path.join(ROOT, folder); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "bank.js"), "w", encoding="utf-8").write("window.BANK=" + json.dumps(b, ensure_ascii=False) + ";")
    dom = {}
    for q in b["items"]: k = q["skill"].split(" ·")[0]; dom[k] = dom.get(k, 0) + 1
    rows = "".join(f"<tr><td><b>{k}</b></td><td>{v}</td></tr>" for k, v in sorted(dom.items()))
    cases = " and ".join(E(c["title"]) for c in b["cases"].values())
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(f"Mock Exam #{n} · AI-103", "../", f'''<div class="eyebrow"><b>Mock exam</b>AI-103 · full length</div>
<h1>Mock Exam <span>#{n}</span></h1>
<p class="lede">{len(b["items"])} original items in 100 minutes, weighted like the real exam, with two case studies and a problem/solution series. <em>It opens in practice mode: each answer and its explanation show as soon as you answer. For a real timed run, switch to exam mode, which hides answers until you finish.</em></p>
<p class="note">Case studies: {cases}.</p>
<div class="tbl"><table><thead><tr><th>Domain</th><th>Items</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">As in the real exam: problem/solution items lock once answered, and each correct selection in a yes/no or code item is worth one point. Scores are scaled to 1000; 700 passes. Switch to practice mode for explanations as you go. These are original questions, not real exam content.</p>
<div id="bank"></div>''', scripts='<script src="bank.js"></script><script src="../assets/practice.js"></script>'))
    return ok

def build_mock1(): return build_mock(mock1.BANK, "Mock-Exam-1", 1)
def build_mock2(): return build_mock(mock2.BANK, "Mock-Exam-2", 2)

DOMS = [(dom3, "D3-Vision", 3, "10–15%", "Implement computer vision solutions", "Triển khai giải pháp thị giác máy tính", "Computer <span>vision</span>", "Thị giác máy tính",
         "Generate and edit images and video, understand images with vision models and Content Understanding, and keep it safe. <em>CCA-F overlap is small here (about 20%): most cards are marked New for you.</em>",
         "Tạo và chỉnh sửa hình ảnh lẫn video, phân tích hình ảnh bằng các mô hình thị giác và Content Understanding, đồng thời đảm bảo an toàn nội dung. <em>Phần giao thoa với CCA-F khá ít ở miền này (khoảng 20%): hầu hết các thẻ là kiến thức mới.</em>"),
        (dom4, "D4-Text", 4, "10–15%", "Implement text analysis solutions", "Triển khai giải pháp phân tích văn bản", "Text <span>analysis</span>", "Phân tích văn bản",
         "Structured outputs, Azure Language, Translator and Speech. <em>The traps are retirement dates and look-alike names (custom speech vs custom voice).</em>",
         "Đầu ra có cấu trúc (Structured outputs), Azure Language, Translator và Speech. <em>Bẫy thi thường rơi vào mốc ngừng hỗ trợ (retirement dates) và các tên dễ gây nhầm lẫn (custom speech so với custom voice).</em>"),
        (dom5, "D5-Extraction", 5, "10–15%", "Implement information extraction solutions", "Triển khai giải pháp trích xuất thông tin", "Information <span>extraction</span>", "Trích xuất thông tin",
         "Azure AI Search pipelines and queries, knowledge bases for agents, and document extraction. <em>Closest to CCA-F RAG, with Azure's names for every stage.</em>",
         "Pipeline lập chỉ mục và truy vấn của Azure AI Search, kho tri thức (knowledge bases) cho agent, và trích xuất tài liệu. <em>Gần với RAG của CCA-F nhất, nhưng dùng đúng tên gọi của Azure cho từng giai đoạn.</em>")]

def build_dom(mod, folder, n, w, full, full_vi, h1, h1_vi, lede, lede_vi):
    ok = validate(mod.BANK)
    d = os.path.join(ROOT, folder); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "bank.js"), "w", encoding="utf-8").write("window.BANK=" + json.dumps(mod.BANK, ensure_ascii=False) + ";")
    k = len(mod.BANK["items"])
    ey = f'<div class="eyebrow"><b>Domain {n} · {w}</b>{full}</div>'
    ey_bi = f'<div class="eyebrow"><b>Domain {n} · {w}</b>{full}<span class="vi">Miền kiến thức {n} · {w} · {full_vi}</span></div>'
    open(os.path.join(d, "practice.html"), "w", encoding="utf-8").write(page(f"D{n} practice · AI-103", "../", f'''{ey}
<h1>D{n} practice <span>bank</span></h1>
<p class="lede">{k} original items in the exam's formats. <em>Practice mode explains each answer; exam mode is timed and scores at the end.</em></p>
<p class="note">Problem/solution items lock once answered in exam mode, as in the real exam. Each explanation links the Microsoft Learn page where the answer lives.</p>
<div id="bank"></div>''', scripts='<script src="bank.js"></script><script src="../assets/practice.js"></script>'))
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(f"D{n} lessons · AI-103", "../", f'''{ey_bi}
<h1>{h1}<span class="vi">{h1_vi}</span></h1>
<p class="lede">{lede}<span class="vi">{lede_vi}</span></p>
<div class="tiles"><a class="tile" href="practice.html"><span class="lv">Practice · Luyện tập</span><b>D{n} practice bank →<span class="vi">Ngân hàng câu hỏi D{n} →</span></b><p>{k} items, all formats, practice or timed exam mode.<span class="vi">{k} câu hỏi đủ mọi định dạng, chế độ luyện tập hoặc thi bấm giờ.</span></p></a></div>
{PLAIN[n].html()}{extra_html(["d5_plain_extra"]) if n == 5 else ""}
<h2>Condensed revision notes<span class="vi">Ghi chú ôn tập rút gọn</span></h2>
<p class="note">Short notes for the last days before the exam. Read the plain lessons above first.<span class="vi">Tóm tắt ngắn gọn cho những ngày cuối trước kỳ thi. Hãy đọc các bài học diễn giải dễ hiểu ở trên trước.</span></p>
{cards_html(mod, f"d{n}")}'''))
    return ok

def build_memory():
    d = os.path.join(ROOT, "Memory-vs-Lookup"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("Remember or look up · AI-103", "../", memory_lookup.body()))

def build_big_picture():
    d = os.path.join(ROOT, "Big-Picture"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("Big picture · AI-103", "../", big_picture.body(), extra_head="<style>" + big_picture.CSS + "</style>"))

def build_model_guide():
    d = os.path.join(ROOT, "Choose-Model"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("Choose a model · AI-103", "../", model_guide.body(), extra_head="<style>" + model_guide.CSS + "</style>"))

def build_tco():
    d = os.path.join(ROOT, "Agent-TCO"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("Agent TCO · AI-103", "../", tco_page.BODY, extra_head="<style>" + tco_page.CSS + "</style>", scripts="<script>" + tco_page.JS + "</script>"))

def build_glossary():
    d = os.path.join(ROOT, "Glossary"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page("Glossary & Metaphors · AI-103", "../", glossary_page.body(), extra_head="<style>" + glossary_page.CSS + "</style>", scripts="<script>" + glossary_page.JS + "</script>"))

def build_home():
    n = len(bank_d1.BANK["items"])
    def t(href, lv, title, title_vi, desc, desc_vi, live=True):
        tag = '' if live else ' <span class="chip">coming</span>'
        return (f'<a class="tile" href="{href}">' if live else '<div class="tile" style="opacity:.6">') + f'<span class="lv">{lv}</span><b>{title}{tag}<span class="vi">{title_vi}</span></b><p>{desc}<span class="vi">{desc_vi}</span></p>' + ('</a>' if live else '</div>')
    body = f'''<div class="eyebrow"><b>Azure AI Engineer</b>Microsoft exam AI-103<span class="vi">Kỹ sư Azure AI · Kỳ thi Microsoft AI-103</span></div>
<h1>Pass <span>AI-103</span>, and know Azure AI for real<span class="vi">Vượt qua kỳ thi AI-103 và làm chủ Azure AI thực chiến</span></h1>
<p class="lede">Study material for <b>AI-103: Developing AI Apps and Agents on Azure</b>. <em>Lessons, exam-format practice, timed mocks and hands-on labs.</em><span class="vi">Tài liệu học tập cho kỳ thi <b>AI-103: Phát triển ứng dụng và tác tử AI trên Azure</b>. <em>Gồm bài học lý thuyết, luyện tập theo đúng định dạng đề thi, đề thi thử bấm giờ và bài lab thực hành.</em></span></p>
<div class="tbl"><table><thead><tr><th>The exam<span class="vi">Thông tin kỳ thi</span></th><th></th></tr></thead><tbody>
<tr><td><b>Certification<span class="vi">Chứng chỉ</span></b></td><td>Azure AI Apps and Agents Developer Associate (replaced AI-102, retired 30 June 2026)<span class="vi">Azure AI Apps and Agents Developer Associate (thay thế cho AI-102 đã ngừng tổ chức từ ngày 30/06/2026)</span></td></tr>
<tr><td><b>Format<span class="vi">Định dạng</span></b></td><td>Typically 40–60 questions, 100 minutes; pass mark 700; Python<span class="vi">Thường gồm 40–60 câu hỏi trong 100 phút; điểm đạt 700/1000; ngôn ngữ lập trình Python</span></td></tr>
<tr><td><b>Question types<span class="vi">Dạng câu hỏi</span></b></td><td>Multiple choice, multiple response, drag and drop, hot area, build list, case studies, problem/solution sets (no going back)<span class="vi">Chọn một đáp án, chọn nhiều đáp án, kéo thả, chọn vùng (hot area), sắp xếp thứ tự (build list), tình huống dài (case studies), chuỗi vấn đề/giải pháp (không được quay lại câu đã trả lời)</span></td></tr>
<tr><td><b>Open book<span class="vi">Tài liệu mở</span></b></td><td>Microsoft Learn is available during the exam (not Q&amp;A or practice assessments); the clock keeps running<span class="vi">Được mở Microsoft Learn trong lúc thi (trừ mục Q&amp;A và Practice Assessments); đồng hồ vẫn tiếp tục đếm giờ</span></td></tr>
<tr><td><b>Renewal<span class="vi">Gia hạn chứng chỉ</span></b></td><td>Yearly, with a free online assessment<span class="vi">Hằng năm, thông qua bài kiểm tra trực tuyến miễn phí</span></td></tr></tbody></table></div>
<h2>Start here<span class="vi">Bắt đầu từ đây</span></h2>
<div class="tiles">
{t("AI-103/index.html", "Study guide · Cẩm nang ôn thi", "AI-103 study guide", "Cẩm nang ôn thi AI-103", "Roadmap, exam weights, the services map by exam depth, all 19 lessons, 30 practice questions, glossary of renames.", "Lộ trình học, tỷ trọng điểm thi, bản đồ dịch vụ theo mức độ sâu, đủ 19 bài học cốt lõi, 30 câu hỏi luyện tập và bảng thuật ngữ đổi tên.")}
{t("Glossary/index.html", "Glossary · Từ vựng & Ẩn dụ", "Glossary & Metaphors", "Từ vựng & Ẩn dụ AI-103", "87 core English AI-103 terms with exam meanings, everyday metaphors, instant search and domain filters.", "87 thuật ngữ tiếng Anh cốt lõi của AI-103 kèm ý nghĩa chuẩn thi, ẩn dụ dễ nhớ, tìm kiếm tức thì và bộ lọc theo từng Domain.")}
{t("Big-Picture/index.html", "Architecture · Kiến trúc tổng thể", "The big picture", "Bức tranh tổng thể", "One agent request end to end: where Foundry, models, tools, guardrails and AI gateways fit.", "Theo dõi một yêu cầu gửi tới agent từ đầu đến cuối: vị trí của Foundry, mô hình, công cụ, guardrail và AI gateway.")}
{t("Memory-vs-Lookup/index.html", "Exam strategy · Chiến lược làm bài", "Remember or look up", "Nên nhớ hay tra cứu", "What to hold in your head vs what to look up on Microsoft Learn during the exam.", "Phân tách rõ phần kiến thức bắt buộc nhớ trong đầu với phần có thể tra cứu an toàn trên Microsoft Learn lúc thi.")}
{t("Choose-Model/index.html", "Decision guide · Hướng dẫn chọn lựa", "Choose the right model", "Chọn đúng mô hình AI", "Mind map of eight model categories, a decision tree, criteria, scenario table and category comparison.", "Sơ đồ tư duy 8 nhóm mô hình, cây quyết định, tiêu chí lựa chọn, bảng tình huống và so sánh từng nhóm.")}
{t("Agent-TCO/index.html", "Cost calculator · Công cụ tính chi phí", "What does an agent cost to run?", "Chi phí vận hành một Agent là bao nhiêu?", "Interactive TCO: users, turns and tokens in; an itemised daily bill, one-time costs and what moves the total out.", "Công cụ tính tổng chi phí sở hữu (TCO) tương tác: nhập người dùng, lượt hội thoại và token để xem hóa đơn chi tiết từng ngày, chi phí một lần và các yếu tố tác động mạnh nhất.")}
{t("Labs/week-01-keyless-call.html", "Lab · Week 1 · Thực hành Tuần 1", "Keyless call to a Foundry model", "Gọi mô hình Foundry không dùng API key", "Setup, expected output, four break-it exercises.", "Hướng dẫn thiết lập, kết quả mẫu và bốn bài tập cố tình tạo lỗi đúng chuẩn đề thi.")}
</div>
<h2>Domains<span class="vi">Các miền kiến thức &amp; Đề thi thử</span></h2>
<div class="tiles">
{t("D1-Plan-Manage/index.html", "D1 · 25–30%", "Plan and manage", "Lập kế hoạch và quản lý", f"Lessons and a {n}-item practice bank in every exam format.", f"Bài học lý thuyết và ngân hàng {n} câu hỏi luyện tập đủ mọi định dạng đề thi.")}
{t("D2-GenAI-Agents/index.html", "D2 · 30–35%", "Generative AI and agents", "AI tạo sinh và tác tử (Agents)", f"16 teaching cards with CCA-F bridges, and a {len(bank_d2.BANK['items'])}-item practice bank.", f"Bài học diễn giải, 16 thẻ ôn tập liên hệ CCA-F và ngân hàng {len(bank_d2.BANK['items'])} câu hỏi.")}
{t("D3-Vision/index.html", "D3 · 10–15%", "Computer vision", "Thị giác máy tính", f"{len(dom3.CARDS)} teaching cards and a {len(dom3.BANK['items'])}-item practice bank.", f"Bài học diễn giải, {len(dom3.CARDS)} thẻ ôn tập và ngân hàng {len(dom3.BANK['items'])} câu hỏi.")}
{t("D4-Text/index.html", "D4 · 10–15%", "Text analysis", "Phân tích văn bản", f"{len(dom4.CARDS)} teaching cards and a {len(dom4.BANK['items'])}-item practice bank.", f"Bài học diễn giải, {len(dom4.CARDS)} thẻ ôn tập và ngân hàng {len(dom4.BANK['items'])} câu hỏi.")}
{t("D5-Extraction/index.html", "D5 · 10–15%", "Information extraction", "Trích xuất thông tin", f"{len(dom5.CARDS)} teaching cards and a {len(dom5.BANK['items'])}-item practice bank.", f"Bài học diễn giải, {len(dom5.CARDS)} thẻ ôn tập và ngân hàng {len(dom5.BANK['items'])} câu hỏi.")}
{t("Mock-Exam-1/index.html", "Mock · 100 min", "Mock Exam #1", "Đề thi thử số 1", f"{len(mock1.BANK['items'])} items, all formats, two long case studies, exam-level stems.", f"{len(mock1.BANK['items'])} câu hỏi đủ mọi định dạng, 2 case study dài với độ khó chuẩn đề thi thật.")}
{t("Mock-Exam-2/index.html", "Mock · 100 min", "Mock Exam #2", "Đề thi thử số 2", f"{len(mock2.BANK['items'])} new items, all formats, two new case studies: a retailer's multilingual support agent and a manufacturer's document pipeline.", f"{len(mock2.BANK['items'])} câu hỏi mới đủ mọi định dạng, 2 case study mới: agent hỗ trợ đa ngôn ngữ của hãng bán lẻ và pipeline xử lý tài liệu của doanh nghiệp sản xuất.")}
</div>
<div class="frame"><b>About the questions:</b> every practice item is original, written to the exam's style and objectives. None is a real exam question. Each has a deliberate runner-up and a plain-language explanation, and the build checks that mechanical strategies like "pick the longest option" score near chance.<span class="vi"><b>Về ngân hàng câu hỏi:</b> mọi câu hỏi luyện tập đều được tự biên soạn theo đúng phong cách và mục tiêu đề thi, không phải câu hỏi rò rỉ từ đề thật. Mỗi câu đều có một phương án gây nhiễu sát nhất (runner-up) cùng lời giải thích dễ hiểu, và hệ thống build tự động kiểm tra để các mẹo đoán máy móc như “chọn đáp án dài nhất” chỉ đạt tỷ lệ ngang đoán mò.</span></div>'''
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page("Azure AI Engineer · AI-103", "", body))

if __name__ == "__main__":
    ok = build(); build_domain2(); ok = build_mock1() and ok; ok = build_mock2() and ok
    for m in DOMS: ok = build_dom(*m) and ok
    build_model_guide(); build_memory(); build_big_picture(); build_tco(); build_glossary(); build_lab(); build_home()
    sys.exit(0 if ok else 1)
