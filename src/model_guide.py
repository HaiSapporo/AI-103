"""Choose the right model: mind map, decision tree, criteria, scenarios, category comparison. Exam skill D1:
'Choose an appropriate model for each task, including LLMs, small language models, multimodal models, and Foundry Tools.'"""
import html
E = html.escape
F = "https://learn.microsoft.com/en-us/azure/foundry/"

def bi(v):
    if isinstance(v, tuple):
        en, vi = v
        return f'{E(en)}<span class="vi">{E(vi)}</span>' if vi else E(en)
    return E(v)

# Eight categories: (key, name, colour token, examples, exam cue words)
CATS = [
 ("tool", "Foundry Tools (not a model)", "--d4", "Language · Translator · Speech · Document Intelligence · Content Understanding", "PII, translate a file, invoice, offline"),
 ("flag", "General-purpose LLM", "--d1", "gpt-5 · gpt-4.1 · Claude Sonnet · Llama · Mistral Large", "best quality, complex writing, agents"),
 ("small", "Small model (SLM)", "--good", "gpt-5-mini / nano · gpt-4.1-mini / nano · Phi-4-mini", "high volume, low cost, fast, proven"),
 ("reason", "Reasoning model", "--runner", "o3 · o4-mini · gpt-5 with reasoning_effort · DeepSeek-R1", "multi-step, planning, maths, code"),
 ("multi", "Multimodal (vision) model", "--d3", "gpt-5 · gpt-4.1 · Phi-4-multimodal", "photo, screenshot, chart, describe"),
 ("embed", "Embedding and rerank", "--d5", "text-embedding-3-large / small · Cohere Embed · Cohere Rerank", "vector, similarity, RAG retrieval"),
 ("gen", "Image, video and voice output", "--accent", "gpt-image-2 · sora-2 (preview) · gpt-realtime · gpt-4o-mini-tts", "make an image, mask edit, video, voice"),
 ("router", "Model router", "--azure", "model-router deployment (Balanced, Quality, Cost)", "mixed difficulty, don't pick, cut cost"),
]

# Vietnamese summary legend for the 8 mindmap categories: (name_vi, cue_vi)
CATS_VI = [
 ("Foundry Tools (không phải mô hình)", "PII, dịch tệp, hóa đơn, chạy ngoại tuyến (offline)"),
 ("General-purpose LLM (LLM đa dụng)", "chất lượng tốt nhất, viết phức tạp, agent"),
 ("Small model (SLM — mô hình nhỏ)", "khối lượng lớn, chi phí thấp, nhanh, đã được kiểm chứng"),
 ("Reasoning model (mô hình suy luận)", "nhiều bước, lập kế hoạch, toán học, lập trình"),
 ("Multimodal (vision) model (đa phương thức / thị giác)", "ảnh chụp, ảnh màn hình, biểu đồ, mô tả"),
 ("Embedding và rerank", "vector, độ tương đồng (similarity), truy xuất RAG"),
 ("Đầu ra hình ảnh, video và giọng nói", "tạo ảnh, chỉnh sửa bằng mặt nạ (mask edit), video, giọng nói"),
 ("Model router (bộ định tuyến mô hình)", "độ khó hỗn hợp, không tự chọn thủ công, cắt giảm chi phí"),
]

def mindmap():
    W, H = 980, 600
    cx, cy = W / 2, H / 2
    bw, bh = 290, 132
    xs = [16, W - 16 - bw]
    ys = [14, 160, 306, 452]
    out = [f'<svg class="mm" viewBox="0 0 {W} {H}" role="img" aria-label="Mind map: eight categories of model choice in Foundry, from Foundry Tools to model router, each with example models and the exam cue words that point to it.">']
    hub_w, hub_h = 250, 92
    for i, (k, name, tok, ex, cue) in enumerate(CATS):
        col, row = i % 2, i // 2
        x, y = xs[col], ys[row]
        ex_x = x + bw if col == 0 else x
        out.append(f'<line x1="{cx + (-hub_w/2 if col == 0 else hub_w/2):.0f}" y1="{cy:.0f}" x2="{ex_x}" y2="{y + bh/2:.0f}" style="stroke:var({tok})" class="mm-edge"/>')
    out.append(f'<rect x="{cx-hub_w/2}" y="{cy-hub_h/2}" width="{hub_w}" height="{hub_h}" rx="14" class="mm-hub"/>')
    out.append(f'<text x="{cx}" y="{cy-8}" text-anchor="middle" class="mm-hubt">Which model?</text>')
    out.append(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" class="mm-sub">8 categories · cue words</text>')
    for i, (k, name, tok, ex, cue) in enumerate(CATS):
        col, row = i % 2, i // 2
        x, y = xs[col], ys[row]
        out.append(f'<rect x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10" class="mm-box" style="stroke:var({tok})"/>')
        out.append(f'<rect x="{x}" y="{y}" width="6" height="{bh}" rx="3" style="fill:var({tok})"/>')
        out.append(f'<text x="{x+18}" y="{y+24}" class="mm-t">{i+1} · {E(name)}</text>')
        lines = wrap(ex, 40)[:3]
        for j, ln in enumerate(lines):
            out.append(f'<text x="{x+18}" y="{y+46+j*17}" class="mm-ex">{E(ln)}</text>')
        out.append(f'<text x="{x+18}" y="{y+bh-14}" class="mm-cue">cue: {E(cue)}</text>')
    out.append('</svg>')
    return "".join(out)

def wrap(s, n):
    words, lines, cur = s.split(" "), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + [cur]

# Decision tree: ask in order, first Yes wins.
TREE = [
 (("Does a Foundry Tool already do this job (PII redaction, translating a document, reading an invoice, transcribing audio, offline extraction)?",
   "Đã có sẵn một Foundry Tool làm đúng công việc này chưa (ẩn dữ liệu PII, dịch tài liệu, đọc hóa đơn, chép lời âm thanh, trích xuất ngoại tuyến)?"),
  "tool",
  ("Use the Foundry Tool", "Dùng Foundry Tool"),
  ("Language PII · Translator · Speech · Document Intelligence", "Ví dụ: Language PII · Translator · Speech · Document Intelligence"),
  ("Deterministic, cheaper, and the exam's 'least effort' answer. An LLM is the runner-up.", "Kết quả ổn định (deterministic), chi phí rẻ hơn và là đáp án 'ít công sức nhất' (least effort) của đề thi. Một LLM chỉ là phương án xếp sau (runner-up).")),
 (("Is the output something other than text: an image, a video, a voice, or vectors?",
   "Đầu ra có phải là thứ gì khác ngoài văn bản không: hình ảnh, video, giọng nói hay vector?"),
  "gen",
  ("Use a generation or embedding model", "Dùng mô hình tạo sinh đa phương tiện hoặc Embedding model"),
  ("gpt-image-2 · sora-2 · gpt-realtime / Voice Live · text-embedding-3-large", "Ví dụ: gpt-image-2 (ảnh) · sora-2 (video) · gpt-realtime / Voice Live (giọng nói) · text-embedding-3-large (vector)"),
  ("Match the model to the output type; chat models don't make images or vectors.", "Chọn mô hình khớp với loại đầu ra; các mô hình chat không tạo được hình ảnh hay vector.")),
 (("Does the input include images, screenshots or charts that the model must read?",
   "Đầu vào có chứa ảnh chụp, ảnh màn hình hoặc biểu đồ mà mô hình phải đọc hiểu không?"),
  "multi",
  ("Use a multimodal model", "Dùng Multimodal model (mô hình đa phương thức)"),
  ("gpt-5 · gpt-4.1 · Phi-4-multimodal", "Ví dụ: gpt-5 · gpt-4.1 · Phi-4-multimodal"),
  ("For repeatable fields with confidence, Content Understanding beats a chat model.", "Nếu cần trích xuất lặp lại các trường dữ liệu kèm điểm tin cậy (confidence score), Content Understanding vượt trội hơn mô hình chat.")),
 (("Does the task need multi-step reasoning: planning, maths, tricky code, or rules with many conditions?",
   "Tác vụ có cần suy luận nhiều bước không: lập kế hoạch, toán học, lập trình phức tạp hoặc bộ quy tắc nhiều điều kiện?"),
  "reason",
  ("Use a reasoning model", "Dùng Reasoning model (mô hình suy luận)"),
  ("o4-mini · o3 · gpt-5 (reasoning_effort)", "Ví dụ: o4-mini · o3 · gpt-5 (với tham số reasoning_effort)"),
  ("Slower, and reasoning tokens bill as output. No temperature; use reasoning_effort and max_output_tokens.", "Chậm hơn và token suy luận (reasoning tokens) được tính phí như token đầu ra. Không dùng tham số temperature; hãy dùng reasoning_effort và max_output_tokens.")),
 (("Must it run on a device or offline?",
   "Mô hình có bắt buộc phải chạy trực tiếp trên thiết bị (on-device) hoặc ngoại tuyến (offline) không?"),
  "small",
  ("Use a small model on the edge", "Dùng mô hình nhỏ (SLM) chạy biên (edge)"),
  ("Phi-4-mini (Foundry Local)", "Ví dụ: Phi-4-mini chạy trên Foundry Local"),
  ("Small open-weight models fit edge hardware; cloud-only models don't.", "Các mô hình trọng số mở (open-weight) cỡ nhỏ chạy được trên phần cứng biên; các mô hình chỉ chạy trên đám mây thì không.")),
 (("Is the task simple, high-volume, and has a small model been proven accurate enough?",
   "Tác vụ có đơn giản, lưu lượng lớn và đã chứng minh được mô hình nhỏ (SLM) đạt đủ độ chính xác chưa?"),
  "small",
  ("Use a small model", "Dùng Small model (SLM)"),
  ("gpt-5-mini · gpt-5-nano · gpt-4.1-mini", "Ví dụ: gpt-5-mini · gpt-5-nano · gpt-4.1-mini"),
  ("The cheapest model that passes your evaluation wins.", "Mô hình rẻ nhất vượt qua bài đánh giá (evaluation) của bạn sẽ là lựa chọn tối ưu.")),
 (("Do prompts vary from trivial to hard, and you'd rather not choose per request?",
   "Các prompt có độ khó dao động từ rất đơn giản đến rất phức tạp và bạn không muốn tự chọn mô hình cho từng yêu cầu?"),
  "router",
  ("Use model router", "Dùng Model router"),
  ("model-router: Balanced (default), Quality, or Cost mode", "Ví dụ: model-router với chế độ Balanced (mặc định), Quality hoặc Cost"),
  ("Picks a model per prompt. Smallest context window of its models; Global or Data Zone Standard only.", "Tự động chọn mô hình cho từng prompt. Cửa sổ ngữ cảnh (context window) giới hạn theo mô hình nhỏ nhất trong nhóm; chỉ hỗ trợ triển khai Global Standard hoặc Data Zone Standard.")),
 (("Has prompting failed to get a consistent style or format, and you have hundreds of good examples?",
   "Viết prompt đã thất bại trong việc giữ văn phong hay định dạng nhất quán, và bạn có sẵn hàng trăm ví dụ mẫu chuẩn?"),
  "flag",
  ("Fine-tune a model", "Tinh chỉnh (Fine-tune) một mô hình"),
  ("gpt-4.1-mini (SFT, DPO) · o4-mini (RFT)", "Ví dụ: gpt-4.1-mini (SFT, DPO) · o4-mini (RFT)"),
  ("Try prompts and RAG first. Fine-tuning teaches style and format, not fresh facts.", "Hãy thử tối ưu prompt và RAG trước. Fine-tuning dạy văn phong và định dạng, không dùng để nạp kiến thức mới.")),
]
FALLBACK = (
 "flag",
 ("Otherwise: a general-purpose LLM", "Ngược lại: dùng General-purpose LLM (LLM đa dụng)"),
 ("gpt-5 · gpt-4.1 · Claude Sonnet", "Ví dụ: gpt-5 · gpt-4.1 · Claude Sonnet"),
 ("Start here, evaluate, then move down to a cheaper model if quality holds.", "Bắt đầu từ đây, chạy đánh giá (evaluate), sau đó hạ dần xuống mô hình rẻ hơn nếu chất lượng vẫn đảm bảo."),
)

CRITERIA = [
 (("Task and modality", "Tác vụ và phương thức (modality)"),
  ("What goes in and comes out: text, image, audio, video, vectors.", "Đầu vào và đầu ra thuộc dạng nào: văn bản, hình ảnh, âm thanh, video hay vector."),
  ("Rules out whole categories at once.", "Loại trừ ngay hàng loạt nhóm không phù hợp chỉ trong một bước.")),
 (("Quality needed", "Mức chất lượng yêu cầu"),
  ("How hard is the task? Does it need reasoning, or is it classification?", "Tác vụ khó đến mức nào? Cần suy luận sâu hay chỉ là phân loại đơn giản?"),
  ("Proven by evaluation, not guessed.", "Phải được chứng minh bằng đánh giá (evaluation), không đoán cảm tính.")),
 (("Latency", "Độ trễ (Latency)"),
  ("Is a person waiting? Reasoning and large models are slower.", "Có người dùng đang chờ trực tiếp không? Mô hình suy luận và mô hình lớn phản hồi chậm hơn."),
  ("Real-time → small or router; batch → anything.", "Thời gian thực → SLM hoặc Model router; xử lý theo lô (batch) → dùng loại nào cũng được.")),
 (("Cost and volume", "Chi phí và lưu lượng"),
  ("Price per token × requests per day.", "Đơn giá mỗi token × số yêu cầu mỗi ngày."),
  ("Reasoning tokens bill as output.", "Token suy luận (reasoning tokens) được tính phí như token đầu ra (output).")),
 (("Context length", "Độ dài ngữ cảnh (Context length)"),
  ("How much text per request?", "Mỗi yêu cầu gửi kèm bao nhiêu văn bản?"),
  ("Model router uses its smallest model's window.", "Model router dùng cửa sổ ngữ cảnh của mô hình nhỏ nhất trong tập định tuyến.")),
 (("Availability", "Tính sẵn có (Availability)"),
  ("GA, preview, or limited access? Available in your region and deployment type?", "Trạng thái GA, preview hay truy cập giới hạn? Có sẵn tại region và kiểu triển khai của bạn không?"),
  ("\"GA only\" in a stem rules out preview models.", "Cụm \"GA only\" (chỉ dùng bản chính thức) trong đề bài sẽ loại ngay mọi mô hình preview.")),
 (("Data residency", "Lưu trú dữ liệu (Data residency)"),
  ("Must data stay in a geography?", "Dữ liệu có bắt buộc phải nằm trong một khu vực địa lý cụ thể không?"),
  ("That's the deployment type (Data Zone), not the model, but it limits which models you can pick.", "Đây là yếu tố của kiểu triển khai (Data Zone), không phải của bản thân mô hình, nhưng nó giới hạn danh sách mô hình bạn được chọn.")),
 (("Customisation", "Tùy biến (Customisation)"),
  ("Does it need your style or format, consistently?", "Mô hình có cần tuân thủ nhất quán văn phong hoặc định dạng riêng của bạn không?"),
  ("Prompt → RAG → fine-tune, in that order.", "Thứ tự ưu tiên chuẩn: Prompt → RAG → fine-tune.")),
 (("Where it runs", "Nơi thực thi"),
  ("Cloud, or a device, or offline?", "Chạy trên đám mây, trên thiết bị biên hay ngoại tuyến (offline)?"),
  ("Offline → small open-weight model or a container.", "Chạy ngoại tuyến → dùng mô hình trọng số mở cỡ nhỏ (SLM) hoặc container.")),
]

SCEN = [
 (("Classify 5,000 claim emails an hour into six fixed categories", "Phân loại 5.000 email yêu cầu bồi thường mỗi giờ vào 6 danh mục cố định"),
  ("Small model", "Small model (SLM)"),
  "gpt-5-mini",
  ("Simple and high volume; a small model was proven accurate.", "Tác vụ đơn giản, lưu lượng cao; mô hình nhỏ đã chứng minh đủ độ chính xác."),
  ("Reasoning model: slower and dearer for no gain.", "Reasoning model: chậm và đắt hơn mà không mang lại lợi ích thêm.")),
 (("Hide names and card numbers in transcripts", "Ẩn họ tên và số thẻ tín dụng trong bản ghi hội thoại (transcript)"),
  ("Foundry Tool", "Foundry Tool"),
  ("Language PII detection", "Phát hiện PII của Azure Language"),
  ("Built for it, returns redacted text.", "Được thiết kế chuyên biệt, trả về trực tiếp văn bản đã che ẩn thông tin."),
  ("An LLM prompted to redact: less reliable, costs tokens.", "Dùng prompt nhờ LLM che ẩn: kém ổn định hơn và tốn phí token.")),
 (("Plan a multi-step claims investigation with many rules", "Lập kế hoạch điều tra hồ sơ bồi thường nhiều bước với hàng loạt quy tắc"),
  ("Reasoning model", "Reasoning model"),
  "o4-mini",
  ("Multi-step logic.", "Đòi hỏi suy luận logic nhiều bước."),
  ("General LLM: fine for writing, weaker at long chains of rules.", "LLM đa dụng: giỏi viết lách nhưng yếu hơn khi xử lý chuỗi quy tắc dài.")),
 (("Describe a damage photo for an adjuster", "Mô tả ảnh chụp hiện trường hư hại cho giám định viên"),
  ("Multimodal model", "Multimodal model"),
  "gpt-4.1",
  ("Reads images and answers in text.", "Đọc hiểu hình ảnh đầu vào và trả lời bằng văn bản."),
  ("Image Analysis 4.0: deprecated.", "Image Analysis 4.0: đã ngừng phát triển (deprecated).")),
 (("Extract fields with confidence from varied repair estimates", "Trích xuất trường dữ liệu kèm điểm tin cậy từ nhiều mẫu báo giá sửa chữa khác nhau"),
  ("Foundry Tool", "Foundry Tool"),
  ("Content Understanding analyzer", "Bộ phân tích Content Understanding"),
  ("Schema, confidence, no training.", "Có lược đồ (schema), điểm tin cậy (confidence) và không cần huấn luyện lại."),
  ("A vision chat model: no confidence scores.", "Mô hình chat thị giác (vision chat): không trả về điểm tin cậy.")),
 (("Retrieve policy clauses by meaning", "Truy xuất điều khoản hợp đồng theo ngữ nghĩa"),
  ("Embedding model", "Embedding model"),
  "text-embedding-3-large",
  ("Vectors for search.", "Tạo vector phục vụ tìm kiếm ngữ nghĩa."),
  ("A chat model can't produce index vectors.", "Mô hình chat không thể sinh ra vector để lập chỉ mục tìm kiếm.")),
 (("Generate a product image with a transparent background", "Tạo ảnh sản phẩm có nền trong suốt"),
  ("Image generation", "Tạo sinh hình ảnh"),
  "gpt-image-2",
  ("GA image model.", "Mô hình tạo ảnh đã phát hành chính thức (GA)."),
  ("DALL-E 3: retired.", "DALL-E 3: đã ngừng hỗ trợ (retired).")),
 (("A live phone agent that can be interrupted", "Tác tử tổng đài giọng nói trực tiếp cho phép người gọi ngắt lời"),
  ("Realtime audio", "Âm thanh thời gian thực (Realtime audio)"),
  ("gpt-realtime via Voice Live", "gpt-realtime qua Voice Live"),
  ("Speech to speech in one service.", "Xử lý trực tiếp giọng nói sang giọng nói trong cùng một dịch vụ."),
  ("STT + LLM + TTS chained: more latency.", "Ghép nối STT + LLM + TTS tuần tự: độ trễ cao hơn nhiều.")),
 (("A support chat with mixed easy and hard questions, cut cost", "Chatbot hỗ trợ có cả câu hỏi dễ lẫn khó xen kẽ, cần tối ưu chi phí"),
  ("Model router", "Model router"),
  ("model-router (Cost mode)", "model-router (chế độ Cost)"),
  ("Picks per prompt.", "Tự động chọn mô hình phù hợp theo từng prompt."),
  ("Model subset limited to small models: blocks hard questions.", "Giới hạn tập con chỉ gồm mô hình nhỏ: làm giảm chất lượng hoặc tắc ở câu hỏi khó.")),
 (("Run on a technician's laptop with no internet", "Chạy trên laptop của kỹ thuật viên khi không có kết nối internet"),
  ("Small model on the edge", "Small model chạy biên (edge)"),
  ("Phi-4-mini on Foundry Local", "Phi-4-mini trên Foundry Local"),
  ("Runs locally.", "Chạy hoàn toàn cục bộ trên máy."),
  ("Any cloud deployment.", "Mọi kiểu triển khai trên đám mây (cloud deployment).")),
 (("Replies must match the house style; prompting is inconsistent", "Câu trả lời phải chuẩn văn phong doanh nghiệp; viết prompt vẫn không ổn định"),
  ("Fine-tuned model", "Mô hình tinh chỉnh (Fine-tuned)"),
  ("gpt-4.1-mini (SFT)", "gpt-4.1-mini (tinh chỉnh SFT)"),
  ("Teaches style from examples.", "Học văn phong nhất quán từ tập ví dụ mẫu."),
  ("Bigger model: costs more and still drifts.", "Dùng mô hình lớn hơn: tốn kém hơn mà văn phong vẫn bị lệch.")),
]

COMPARE = [
 (("General-purpose LLM", "General-purpose LLM (LLM đa dụng)"),
  ("Writing, broad knowledge, tool use, agents", "Viết lách, kiến thức rộng, gọi công cụ (tool use), agent"),
  ("Cost at volume; slower than small models", "Tốn kém ở lưu lượng lớn; chậm hơn mô hình nhỏ"),
  "$$$",
  ("Medium", "Trung bình"),
  "gpt-5, gpt-4.1, Claude Sonnet, Llama, Mistral Large"),
 (("Small model (SLM)", "Small model (SLM — mô hình nhỏ)"),
  ("Classification, extraction, routing, high volume", "Phân loại, trích xuất, định tuyến, xử lý lưu lượng cao"),
  ("Hard reasoning, long nuanced writing", "Suy luận khó, viết bài dài đòi hỏi sắc thái tinh tế"),
  "$",
  ("Fast", "Nhanh"),
  "gpt-5-mini/nano, gpt-4.1-mini/nano, Phi-4-mini"),
 (("Reasoning model", "Reasoning model (mô hình suy luận)"),
  ("Multi-step logic, maths, code, planning", "Logic nhiều bước, toán học, lập trình, lập kế hoạch"),
  ("Latency; reasoning tokens bill as output; no temperature", "Độ trễ cao; reasoning tokens tính phí như output; không hỗ trợ temperature"),
  "$$–$$$$",
  ("Slow", "Chậm"),
  "o3, o4-mini, gpt-5 (reasoning_effort), DeepSeek-R1"),
 (("Multimodal model", "Multimodal model (mô hình đa phương thức)"),
  ("Images in, text out: captions, visual Q&A, charts", "Đầu vào ảnh, đầu ra chữ: chú thích ảnh, hỏi đáp thị giác, đọc biểu đồ"),
  ("Repeatable fields with confidence (use Content Understanding)", "Trích xuất trường lặp lại cần điểm tin cậy (nên dùng Content Understanding)"),
  "$$",
  ("Medium", "Trung bình"),
  "gpt-5, gpt-4.1, Phi-4-multimodal"),
 (("Embedding / rerank", "Embedding / rerank"),
  ("Vectors for search, similarity, clustering; reranking", "Tạo vector tìm kiếm, đo độ tương đồng, phân cụm; xếp hạng lại (reranking)"),
  ("Doesn't generate text", "Không sinh văn bản"),
  "¢",
  ("Fast", "Nhanh"),
  "text-embedding-3-large/small, Cohere Embed, Cohere Rerank"),
 (("Image / video generation", "Tạo sinh hình ảnh / video"),
  ("Create and edit images; generate and remix video", "Tạo và chỉnh sửa ảnh; tạo mới và phối lại (remix) video"),
  ("Faces in video inputs; real people", "Hạn chế với khuôn mặt trong video đầu vào và người thật"),
  ("$$ per image / per second", "$$ mỗi ảnh / mỗi giây"),
  ("Seconds to minutes", "Vài giây đến vài phút"),
  "gpt-image-2, sora-2 (preview)"),
 (("Realtime audio / speech", "Âm thanh thời gian thực / giọng nói"),
  ("Live voice conversations, transcription, voices", "Hội thoại giọng nói trực tiếp, chuyển giọng nói thành văn bản, tổng hợp giọng nói"),
  ("Content filters don't apply to audio", "Bộ lọc nội dung (content filters) không áp dụng cho âm thanh"),
  "$$",
  ("Real-time", "Thời gian thực"),
  "gpt-realtime, gpt-4o-transcribe, gpt-4o-mini-tts"),
 (("Model router", "Model router (bộ định tuyến mô hình)"),
  ("Mixed difficulty without choosing", "Xử lý prompt độ khó hỗn hợp mà không cần chọn thủ công"),
  ("Smallest context window of its models; limited deployment types", "Cửa sổ ngữ cảnh bằng mô hình nhỏ nhất trong nhóm; giới hạn kiểu triển khai"),
  ("Varies", "Thay đổi"),
  ("Varies", "Thay đổi"),
  "model-router"),
 (("Foundry Tools", "Foundry Tools"),
  ("PII, translation, OCR, forms, speech, offline containers", "Ẩn PII, dịch thuật, OCR, biểu mẫu, giọng nói, container chạy ngoại tuyến"),
  ("Open-ended reasoning", "Không dùng cho suy luận mở"),
  "$",
  ("Fast", "Nhanh"),
  "Language, Translator, Speech, Document Intelligence, Content Understanding"),
]

# Models for agents: (agent role, choose, example, why, watch out)
AGENTS = [
 (("Default prompt agent (tools, RAG, a few steps)", "Prompt agent mặc định (dùng công cụ, RAG, vài bước xử lý)"),
  ("General-purpose model with strong tool calling", "LLM đa dụng có khả năng gọi công cụ (tool calling) mạnh"),
  ("gpt-5-mini → move to gpt-5 or gpt-4.1 if evaluations fail", "gpt-5-mini → nâng lên gpt-5 hoặc gpt-4.1 nếu evaluation không đạt"),
  ("Agents live or die on tool-call accuracy and following instructions; start mid-size and let the evaluations decide.", "Sự thành bại của agent phụ thuộc vào độ chính xác khi gọi công cụ và tuân thủ chỉ dẫn; hãy bắt đầu ở cỡ trung bình rồi để kết quả đánh giá quyết định."),
  ("Check the Agent Service supported-models list: not every catalogue model supports tools.", "Kiểm tra danh sách mô hình được Agent Service hỗ trợ: không phải mọi mô hình trong catalogue đều hỗ trợ gọi công cụ (tools).")),
 (("Orchestrator in a multi-agent system", "Agent điều phối (Orchestrator) trong hệ thống đa tác tử"),
  ("Larger general-purpose or reasoning model", "LLM đa dụng cỡ lớn hoặc Reasoning model"),
  "gpt-5 · o4-mini",
  ("It plans, delegates and merges results: the hardest job in the system.", "Nó đảm nhiệm lập kế hoạch, phân việc và tổng hợp kết quả — phần việc khó nhất toàn hệ thống."),
  ("Reasoning models are slower; use them where planning, not chatting, is the work.", "Reasoning model phản hồi chậm hơn; chỉ dùng ở khâu lập kế hoạch chứ không phải trò chuyện thông thường.")),
 (("Worker / subagent with one narrow job", "Agent thực thi (Worker / subagent) đảm nhiệm một việc hẹp"),
  ("Small model", "Small model (SLM)"),
  "gpt-5-mini · gpt-5-nano · gpt-4.1-mini",
  ("Narrow, repeated tasks with clear tools: cheap and fast.", "Tác vụ hẹp, lặp lại nhiều lần với bộ công cụ rõ ràng: rẻ và nhanh."),
  ("Prove it with task adherence and tool-call accuracy evaluations first.", "Phải kiểm chứng trước bằng bộ đánh giá task adherence và tool-call accuracy.")),
 (("Planning-heavy agent (many rules, multi-step decisions)", "Agent nặng về lập kế hoạch (nhiều quy tắc, quyết định nhiều bước)"),
  ("Reasoning model", "Reasoning model"),
  ("o4-mini · o3 · gpt-5 with reasoning_effort", "o4-mini · o3 · gpt-5 với tham số reasoning_effort"),
  ("Thinks before choosing tools.", "Suy nghĩ kỹ trước khi quyết định gọi công cụ nào."),
  ("No temperature; set reasoning_effort and max_output_tokens. No parallel tool calls at minimal effort.", "Không dùng temperature; thiết lập reasoning_effort và max_output_tokens. Không hỗ trợ gọi công cụ song song (parallel tool calls) ở mức minimal effort.")),
 (("Triage or routing step in front of agents", "Bước phân loại hoặc định tuyến đặt trước các agent"),
  ("Small model, or rules first", "Small model, hoặc ưu tiên bộ quy tắc (rules) trước"),
  ("gpt-5-nano · a rules engine", "gpt-5-nano · một bộ máy quy tắc (rules engine)"),
  ("Classifying a request is simple; fixed answers belong in rules.", "Phân loại yêu cầu là việc đơn giản; các câu trả lời cố định nên xử lý bằng quy tắc."),
  ("Don't put a large model on a classification job.", "Đừng lãng phí mô hình lớn cho tác vụ phân loại.")),
 (("Voice agent", "Voice agent (tác tử giọng nói)"),
  ("Realtime audio model through Voice Live", "Mô hình âm thanh thời gian thực qua Voice Live"),
  "gpt-realtime",
  ("Speech in, speech out, with interruptions.", "Đầu vào giọng nói, đầu ra giọng nói, hỗ trợ ngắt lời tự nhiên."),
  ("Content filters don't apply to audio models.", "Bộ lọc nội dung (content filters) không áp dụng cho các mô hình âm thanh.")),
 (("Agent that reads screenshots, photos or forms", "Agent đọc ảnh màn hình, ảnh chụp hoặc biểu mẫu"),
  ("Multimodal model", "Multimodal model"),
  "gpt-5 · gpt-4.1",
  ("Images go straight into the conversation.", "Hình ảnh đi thẳng vào ngữ cảnh hội thoại."),
  ("Repeatable fields with confidence: give the agent a Content Understanding tool instead.", "Nếu cần trích xuất lặp lại các trường kèm điểm tin cậy: hãy cấp cho agent công cụ Content Understanding thay thế.")),
 (("Your own agent code (LangGraph, Agent Framework)", "Mã nguồn agent tự xây dựng (LangGraph, Agent Framework)"),
  ("Any deployed model; run it as a hosted agent", "Bất kỳ mô hình nào đã triển khai; chạy dưới dạng hosted agent"),
  ("the deployment your code calls", "bản triển khai (deployment) mà mã nguồn của bạn gọi tới"),
  ("Hosted agents run your code; the model is your code's choice.", "Hosted agents chạy mã nguồn của bạn; việc gọi mô hình nào do mã nguồn của bạn quyết định."),
  ("The model choice rules above still apply inside your code.", "Các nguyên tắc chọn mô hình ở trên vẫn áp dụng y nguyên bên trong mã nguồn của bạn.")),
]

# Cost levers, biggest first: (lever, how, typical effect, Azure mechanism)
LEVERS = [
 (("1 · Don't call a model", "1 · Không gọi mô hình"),
  ("Answer fixed questions with rules; use a Foundry Tool for PII, OCR, translation; cache whole responses for repeat questions.", "Trả lời câu hỏi cố định bằng quy tắc; dùng Foundry Tool cho PII, OCR, dịch thuật; lưu đệm (cache) nguyên câu trả lời cho các câu hỏi lặp lại."),
  ("Up to 100% for that traffic", "Tiết kiệm tới 100% cho lượng truy cập đó"),
  ("Rules step, Language, Translator, Document Intelligence", "Bước quy tắc (Rules step), Language, Translator, Document Intelligence")),
 (("2 · Right-size the model", "2 · Chọn đúng cỡ mô hình"),
  ("Use the smallest model that passes your evaluation; flagships only where they earn it.", "Dùng mô hình nhỏ nhất vượt qua bài đánh giá; chỉ dùng mô hình đầu bảng (flagship) ở nơi thật sự xứng đáng."),
  ("Often 5–25× cheaper per token", "Thường rẻ hơn 5–25 lần trên mỗi token"),
  ("gpt-5-nano / mini, Phi; model router in Cost mode", "gpt-5-nano / mini, Phi; Model router ở chế độ Cost")),
 (("3 · Cut output and reasoning tokens", "3 · Cắt giảm token đầu ra và token suy luận"),
  ("Output costs several times input, and reasoning tokens bill as output. Lower reasoning_effort, cap max_output_tokens, ask for short structured answers.", "Token đầu ra đắt gấp nhiều lần đầu vào, và reasoning tokens tính phí như output. Hãy hạ reasoning_effort, giới hạn max_output_tokens và yêu cầu câu trả lời ngắn có cấu trúc."),
  ("Large on reasoning-heavy apps", "Rất lớn trên ứng dụng dùng nhiều suy luận"),
  ("reasoning_effort, max_output_tokens, structured outputs", "reasoning_effort, max_output_tokens, structured outputs")),
 (("4 · Prompt caching", "4 · Prompt caching (lưu đệm prompt)"),
  ("Stable content first (instructions, tools, documents), changing content last; append-only history.", "Đặt nội dung cố định lên đầu (chỉ dẫn, định nghĩa tool, tài liệu), nội dung thay đổi ở cuối; chỉ nối thêm (append-only) vào lịch sử hội thoại."),
  ("Cached input at about 10% of the input price on GPT-5-family models; doesn't touch output", "Đầu vào trúng cache chỉ khoảng 10% giá input trên họ GPT-5; không giảm giá phần output"),
  ("Automatic from 1,024 tokens; prompt_cache_key; 24h retention on supported models", "Tự động từ 1.024 token; prompt_cache_key; lưu giữ 24 giờ trên các mô hình hỗ trợ")),
 (("5 · Batch what can wait", "5 · Xử lý theo lô (Batch) các việc chờ được"),
  ("Overnight scoring, bulk extraction, evaluations.", "Chấm điểm qua đêm, trích xuất hàng loạt, chạy đánh giá (evaluations)."),
  ("About 50% off", "Giảm khoảng 50% chi phí"),
  ("Global Batch / Data Zone Batch deployments", "Triển khai Global Batch / Data Zone Batch")),
 (("6 · Send less input", "6 · Gửi ít dữ liệu đầu vào hơn"),
  ("Fewer RAG chunks (top_k), summarise old turns, trim large tool results.", "Giảm số đoạn RAG (top_k), tóm tắt các lượt hội thoại cũ, cắt gọn kết quả quá dài từ công cụ."),
  ("Proportional to tokens removed", "Giảm tỷ lệ thuận với số token lược bớt"),
  ("Search top_k, conversation compaction", "Tham số top_k của Search, nén lịch sử hội thoại (conversation compaction)")),
 (("7 · Fewer agent turns", "7 · Giảm số lượt vòng lặp của agent"),
  ("Every turn resends the conversation and tool results. Cap turns, give tools that return exactly what's needed.", "Mỗi lượt đều gửi lại toàn bộ hội thoại và kết quả công cụ. Hãy giới hạn số lượt và thiết kế công cụ chỉ trả về đúng dữ liệu cần thiết."),
  ("Multiplies with every lever above", "Nhân cộng hưởng với mọi đòn bẩy phía trên"),
  ("Clear tool schemas, tool_choice, max turns in your loop", "Schema công cụ rõ ràng, tool_choice, giới hạn max turns trong vòng lặp")),
 (("8 · Commit capacity at steady volume", "8 · Cam kết công suất khi lưu lượng ổn định"),
  ("Provisioned throughput or reservations when utilisation stays high.", "Dùng Provisioned throughput hoặc gói đặt trước (reservations) khi mức sử dụng luôn cao."),
  ("Cheaper per token when busy; waste when idle", "Rẻ hơn mỗi token khi chạy tải cao; lãng phí nếu để rỗi"),
  ("Provisioned deployments (cached input up to 100% off)", "Triển khai Provisioned (đầu vào trúng cache giảm tới 100%)")),
]

# Prompt caching across providers, checked 8 Oct 2026: (provider, turn it on, saving, lifetime, writes cost)
CACHE = [
 ("Azure OpenAI (Foundry)",
  ("Automatic, on by default. GPT-5.6+: optional explicit breakpoints and prompt_cache_key", "Tự động bật mặc định. Từ GPT-5.6+: tùy chọn điểm ngắt tường minh (explicit breakpoints) và prompt_cache_key"),
  ("Discount on Standard; up to 100% on Provisioned", "Giảm giá trên Standard; lên tới 100% trên Provisioned"),
  ("In-memory 5–10 min idle (max 1 h); 24 h extended on GPT-4.1 / GPT-5.x; GPT-5.6+: 30 min minimum", "Trong bộ nhớ 5–10 phút không hoạt động (tối đa 1 giờ); mở rộng 24 giờ trên GPT-4.1 / GPT-5.x; GPT-5.6+: tối thiểu 30 phút"),
  ("Free before GPT-5.6; can be charged from GPT-5.6", "Miễn phí trước bản GPT-5.6; có thể tính phí từ GPT-5.6")),
 ("OpenAI",
  ("Automatic from 1,024 tokens; prompt_cache_key", "Tự động từ 1.024 token; hỗ trợ prompt_cache_key"),
  ("Cached input at 0.1× on GPT-5 family", "Đầu vào trúng cache còn 0,1× trên họ GPT-5"),
  ("5–10 min idle; 24 h extended option", "5–10 phút nhàn rỗi; tùy chọn mở rộng 24 giờ"),
  ("Free on most models", "Miễn phí trên hầu hết mô hình")),
 ("Anthropic (Claude)",
  ("Top-level cache_control (automatic) or up to 4 explicit breakpoints", "cache_control ở cấp cao nhất (tự động) hoặc tối đa 4 điểm ngắt tường minh"),
  ("Reads 0.1× (lower on newest models)", "Đọc cache chỉ 0,1× (thấp hơn nữa trên các mô hình mới nhất)"),
  ("5 min default; 1 h option", "Mặc định 5 phút; tùy chọn 1 giờ"),
  ("1.25× (5 min) or 2× (1 h)", "1,25× (loại 5 phút) hoặc 2× (loại 1 giờ)")),
 ("Google Gemini",
  ("Implicit on 2.5 and newer (automatic); explicit cache objects too", "Ngầm định trên bản 2.5 trở lên (tự động); đồng thời hỗ trợ đối tượng cache tường minh"),
  ("Discount on hits (see pricing)", "Giảm giá khi trúng cache (xem bảng giá)"),
  ("Explicit: you set the lifetime", "Cache tường minh: bạn tự đặt thời gian sống"),
  ("Explicit caches charge storage", "Cache tường minh có tính phí lưu trữ")),
]

def body():
    tok = {k: t for k, _, t, _, _ in CATS}
    legend = "".join(
        f'<div class="mg-leg-i" style="--c:var({tok[k]})"><b>{i} · {E(name_vi)}</b><span>Từ khóa thi (cue): {E(cue_vi)}</span></div>'
        for i, ((k, _, _, _, _), (name_vi, cue_vi)) in enumerate(zip(CATS, CATS_VI), 1)
    )
    tree = []
    for i, (q, k, choose, ex, why) in enumerate(TREE, 1):
        tree.append(f'''<li class="mg-step"><div class="mg-q"><span class="mg-n">{i}</span><p>{bi(q)}</p></div>
<div class="mg-yes" style="--c:var({tok[k]})"><span class="mg-lab">Yes →<span class="vi">Có →</span></span><b>{bi(choose)}</b><span class="mg-ex">{bi(ex)}</span><span class="mg-why">{bi(why)}</span></div></li>''')
    k, choose, ex, why = FALLBACK
    tree.append(f'<li class="mg-step mg-last"><div class="mg-q"><span class="mg-n">✓</span><p>No to everything?<span class="vi">Không khớp câu hỏi nào ở trên?</span></p></div><div class="mg-yes" style="--c:var({tok[k]})"><span class="mg-lab">Then →<span class="vi">Khi đó →</span></span><b>{bi(choose)}</b><span class="mg-ex">{bi(ex)}</span><span class="mg-why">{bi(why)}</span></div></li>')
    crit = "".join(f"<tr><td><b>{bi(a)}</b></td><td>{bi(b)}</td><td>{bi(c)}</td></tr>" for a, b, c in CRITERIA)
    scen = "".join(f"<tr><td>{bi(a)}</td><td><b>{bi(b)}</b></td><td><span class=\"k\">{bi(c)}</span></td><td>{bi(d)}</td><td class=\"mg-trap\">{bi(e)}</td></tr>" for a, b, c, d, e in SCEN)
    agt = "".join(f"<tr><td>{bi(a)}</td><td><b>{bi(b)}</b></td><td><span class=\"k\">{bi(c)}</span></td><td>{bi(d)}</td><td class=\"mg-trap\">{bi(e)}</td></tr>" for a, b, c, d, e in AGENTS)
    lev = "".join(f"<tr><td><b>{bi(a)}</b></td><td>{bi(b)}</td><td>{bi(c)}</td><td><span class=\"k\">{bi(d)}</span></td></tr>" for a, b, c, d in LEVERS)
    cch = "".join(f"<tr><td><b>{bi(a)}</b></td><td>{bi(b)}</td><td>{bi(c)}</td><td>{bi(d)}</td><td>{bi(e)}</td></tr>" for a, b, c, d, e in CACHE)
    comp = "".join(f"<tr><td><b>{bi(a)}</b></td><td>{bi(b)}</td><td>{bi(c)}</td><td class=\"num\">{bi(d)}</td><td>{bi(e)}</td><td>{bi(f)}</td></tr>" for a, b, c, d, e, f in COMPARE)
    return f'''<div class="eyebrow"><b>Domain 1 · Plan and manage</b>Choose the right model<span class="vi">Miền kiến thức 1 · Lập kế hoạch và quản lý · Chọn đúng mô hình</span></div>
<h1>Choose the right <span>model</span><span class="vi">Chọn đúng mô hình</span></h1>
<p class="lede">The exam skill: choose an appropriate model for each task, including LLMs, small models, multimodal models and Foundry Tools. <em>Exam questions test the category; model names are examples.</em><span class="vi">Kỹ năng được kiểm tra trong đề thi: chọn mô hình phù hợp cho từng tác vụ, bao gồm LLM, mô hình nhỏ (SLM), mô hình đa phương thức (Multimodal) và Foundry Tools. <em>Đề thi kiểm tra việc chọn đúng nhóm (category); tên mô hình chỉ là ví dụ minh họa.</em></span></p>
<div class="frame"><b>From CCA-F:</b> the same idea as choosing Haiku, Sonnet or Opus: the cheapest model that passes your evaluation wins. Azure adds three things: a catalogue with many vendors, Foundry Tools that aren't LLMs at all, and a model router that chooses for you.<span class="vi"><b>Liên hệ từ CCA-F:</b> cùng tư duy như khi chọn giữa Haiku, Sonnet hay Opus: mô hình rẻ nhất vượt qua bài đánh giá (evaluation) sẽ chiến thắng. Azure bổ sung thêm ba điểm: một danh mục (catalogue) đa nhà cung cấp, bộ Foundry Tools vốn không phải LLM, và Model router tự động chọn mô hình thay cho bạn.</span></div>

<h2>1 · The mind map: eight categories<span class="vi">1 · Sơ đồ tư duy: tám nhóm lựa chọn</span></h2>
<p class="note">Each branch is a category, with example models and the words in a question stem that point to it.<span class="vi">Mỗi nhánh tương ứng một nhóm lựa chọn, kèm các mô hình ví dụ và những từ khóa gợi ý trong đề bài trỏ thẳng tới nhóm đó.</span></p>
<figure class="mg-fig"><div class="mg-scroll">{mindmap()}</div>
<figcaption>Every model choice in Foundry falls into one of eight categories. Learn the cue words; they're how a question tells you which branch it wants.<span class="vi">Mọi lựa chọn mô hình trong Foundry đều rơi vào một trong tám nhóm. Hãy học thuộc các từ khóa gợi ý (cue words) — đó là cách đề bài ra hiệu cho bạn biết cần chọn nhánh nào.</span></figcaption>
<div class="mg-legend vi">{legend}</div></figure>

<h2>2 · The decision tree<span class="vi">2 · Cây quyết định</span></h2>
<p class="note">Ask the questions in order. <b>The first Yes wins.</b> The order matters: a Foundry Tool beats any model, and a cheaper model beats a bigger one once it passes evaluation.<span class="vi">Đặt các câu hỏi theo đúng thứ tự. <b>Câu trả lời "Có" (Yes) đầu tiên sẽ thắng.</b> Thứ tự rất quan trọng: một Foundry Tool luôn ưu tiên hơn mọi mô hình, và một mô hình rẻ hơn luôn thắng mô hình lớn hơn miễn là vượt qua đánh giá (evaluation).</span></p>
<ol class="mg-tree">{"".join(tree)}</ol>

<h2>3 · The criteria to weigh<span class="vi">3 · Các tiêu chí cần cân nhắc</span></h2>
<div class="tbl"><table><thead><tr><th>Criterion<span class="vi">Tiêu chí</span></th><th>Ask<span class="vi">Câu hỏi cần đặt</span></th><th>Exam angle<span class="vi">Góc độ đề thi</span></th></tr></thead><tbody>{crit}</tbody></table></div>

<h2>4 · In this scenario, choose this<span class="vi">4 · Gặp tình huống này, chọn phương án nào</span></h2>
<div class="tbl"><table><thead><tr><th>Scenario<span class="vi">Tình huống</span></th><th>Choose<span class="vi">Lựa chọn</span></th><th>Example<span class="vi">Ví dụ</span></th><th>Why<span class="vi">Lý do</span></th><th>Runner-up trap<span class="vi">Bẫy phương án dễ nhầm (Runner-up)</span></th></tr></thead><tbody>{scen}</tbody></table></div>

<h2>5 · Categories compared<span class="vi">5 · So sánh các nhóm mô hình</span></h2>
<div class="tbl"><table><thead><tr><th>Category<span class="vi">Nhóm</span></th><th>Best at<span class="vi">Mạnh nhất ở</span></th><th>Weak at<span class="vi">Điểm yếu / Hạn chế</span></th><th>Cost<span class="vi">Chi phí</span></th><th>Speed<span class="vi">Tốc độ</span></th><th>Examples<span class="vi">Ví dụ tiêu biểu</span></th></tr></thead><tbody>{comp}</tbody></table></div>
<p class="note">Costs are relative per request, not prices. Model names change fast; check the <a href="{F}concepts/foundry-models-overview" target="_blank" rel="noopener">Foundry Models catalogue</a> (open during the exam) for current names, regions and GA status.<span class="vi">Mức chi phí chỉ mang tính tương đối trên mỗi yêu cầu, không phải đơn giá cụ thể. Tên mô hình thay đổi rất nhanh; hãy tra cứu <a href="{F}concepts/foundry-models-overview" target="_blank" rel="noopener">danh mục Foundry Models</a> (được phép mở trong phòng thi) để xem tên hiện hành, khu vực hỗ trợ và trạng thái GA.</span></p>

<h2>6 · Which model for developing agents<span class="vi">6 · Chọn mô hình nào khi phát triển Agent</span></h2>
<div class="frame"><b>Recommendation:</b> start a new prompt agent on a <b>mid-size general-purpose model with strong tool calling</b> (for example gpt-5-mini). Run the agent evaluators: task adherence, tool call accuracy, intent resolution. Move <b>up</b> (gpt-5, or a reasoning model) only if those fail, and move narrow subagents <b>down</b> to small models once they pass.<br><br><b>From CCA-F:</b> the same split as Opus or Sonnet orchestrating and Haiku subagents doing narrow work. The model is the agent's brain; the tools, instructions and guardrails make it an agent, and they don't change with the model.<span class="vi"><b>Khuyến nghị:</b> khi xây dựng một prompt agent mới, hãy bắt đầu với <b>mô hình đa dụng cỡ trung có khả năng gọi công cụ (tool calling) mạnh</b> (ví dụ gpt-5-mini). Chạy các bộ đánh giá agent: task adherence (tuân thủ tác vụ), tool call accuracy (độ chính xác gọi công cụ) và intent resolution (giải quyết đúng ý định). Chỉ nâng cấp <b>lên</b> (gpt-5 hoặc Reasoning model) khi các chỉ số này không đạt, và hạ các subagent chuyên biệt <b>xuống</b> mô hình nhỏ (SLM) sau khi chúng đã vượt qua đánh giá.<br><br><b>Liên hệ từ CCA-F:</b> cùng cách phân tầng như dùng Opus hoặc Sonnet để điều phối và các subagent Haiku xử lý tác vụ hẹp. Mô hình là bộ não của agent; còn công cụ (tools), chỉ dẫn (instructions) và rào chắn an toàn (guardrails) mới tạo nên một agent và không thay đổi khi bạn đổi mô hình.</span></div>
<div class="tbl"><table><thead><tr><th>Agent role<span class="vi">Vai trò của Agent</span></th><th>Choose<span class="vi">Lựa chọn</span></th><th>Example<span class="vi">Ví dụ</span></th><th>Why<span class="vi">Lý do</span></th><th>Watch out<span class="vi">Lưu ý / Cần tránh</span></th></tr></thead><tbody>{agt}</tbody></table></div>
<p class="note">What makes a model good for agents, in order: reliable <b>tool calling</b> (right tool, valid arguments), <b>instruction following</b> over many turns, <b>structured outputs</b>, enough <b>context</b> for tool results, and <b>latency</b> per turn, since an agent makes several model calls per answer. Exam cue: a stem about an agent picking the wrong tool points to tool_choice, tool descriptions or a stronger model, not to temperature.<span class="vi">Những yếu tố tạo nên một mô hình tốt cho agent, theo thứ tự ưu tiên: <b>gọi công cụ (tool calling)</b> tin cậy (đúng công cụ, đúng tham số hợp lệ), <b>tuân thủ chỉ dẫn</b> xuyên suốt nhiều lượt hội thoại, <b>đầu ra có cấu trúc (structured outputs)</b>, đủ <b>ngữ cảnh (context)</b> cho kết quả trả về từ công cụ, và <b>độ trễ (latency)</b> thấp mỗi lượt vì một câu trả lời của agent cần gọi mô hình nhiều lần. Từ khóa thi: đề bài nhắc việc agent chọn sai công cụ sẽ trỏ tới tool_choice, mô tả công cụ (tool descriptions) hoặc mô hình mạnh hơn, không phải tham số temperature.</span></p>

<h2>7 · The biggest cost levers<span class="vi">7 · Các đòn bẩy giảm chi phí lớn nhất</span></h2>
<div class="frame"><b>Is prompt caching the biggest lever?</b> Usually not: <b>not calling a model</b> and <b>choosing a smaller one</b> come first, because they cut every token. Caching only discounts <i>repeated input</i>. <b>For agents it's often the biggest single lever</b>, because every turn resends the instructions, tools and history, so input dwarfs output.<br><br><b>Order of attack:</b> avoid the call, then pick the smaller model, then trim output, then cache, then batch.<span class="vi"><b>Prompt caching có phải là đòn bẩy lớn nhất không?</b> Thường là không: <b>không gọi mô hình</b> và <b>chọn mô hình nhỏ hơn</b> luôn đứng trước, vì chúng cắt giảm toàn bộ mọi token. Caching chỉ giảm giá cho phần <i>đầu vào lặp lại</i>. Tuy nhiên, <b>với agent, caching thường là đòn bẩy đơn lẻ lớn nhất</b> vì mỗi lượt đều gửi lại chỉ dẫn, danh sách công cụ và lịch sử hội thoại nên lượng token đầu vào áp đảo đầu ra.<br><br><b>Thứ tự tối ưu:</b> tránh gọi mô hình, sau đó chọn mô hình nhỏ hơn, rồi cắt gọn đầu ra, kế tiếp là cache, và cuối cùng là chạy theo lô (batch).</span></div>
<div class="tbl"><table><thead><tr><th>Lever<span class="vi">Đòn bẩy</span></th><th>How<span class="vi">Cách thực hiện</span></th><th>Typical effect<span class="vi">Hiệu quả điển hình</span></th><th>Azure mechanism<span class="vi">Cơ chế trên Azure</span></th></tr></thead><tbody>{lev}</tbody></table></div>
<p class="note">Hidden costs to watch: playground evaluations (on by default, billed), idle Provisioned capacity, AI Search tier, and trace and log storage in Application Insights.<span class="vi">Các chi phí ẩn cần đề phòng: đánh giá trong playground (bật mặc định và có tính phí), công suất Provisioned để nhàn rỗi, bậc dịch vụ (tier) của AI Search, và chi phí lưu trữ trace cùng log trong Application Insights.</span></p>

<h3>Prompt caching across providers<span class="vi">So sánh Prompt caching giữa các nhà cung cấp</span></h3>
<div class="tbl"><table><thead><tr><th>Provider<span class="vi">Nhà cung cấp</span></th><th>Turn it on<span class="vi">Cách bật</span></th><th>Saving<span class="vi">Mức tiết kiệm</span></th><th>Lifetime<span class="vi">Thời gian lưu</span></th><th>Writing the cache<span class="vi">Chi phí ghi cache</span></th></tr></thead><tbody>{cch}</tbody></table></div>
<p class="note">Checked on 8 October 2026 against <a href="https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/prompt-caching" target="_blank" rel="noopener">Azure prompt caching</a>, <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching" target="_blank" rel="noopener">Claude prompt caching</a> and <a href="https://ai.google.dev/gemini-api/docs/caching" target="_blank" rel="noopener">Gemini caching</a>. Same rule everywhere: the cache matches the <b>start</b> of the prompt, so one changed character early on (a timestamp, a user ID) is a miss. Check hits in <span class="k">usage.prompt_tokens_details.cached_tokens</span>.<span class="vi">Đã đối chiếu ngày 8/10/2026 theo tài liệu <a href="https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/prompt-caching" target="_blank" rel="noopener">Azure prompt caching</a>, <a href="https://platform.claude.com/docs/en/build-with-claude/prompt-caching" target="_blank" rel="noopener">Claude prompt caching</a> và <a href="https://ai.google.dev/gemini-api/docs/caching" target="_blank" rel="noopener">Gemini caching</a>. Quy tắc chung ở mọi nơi: bộ đệm so khớp từ phần <b>đầu</b> của prompt, nên chỉ cần một ký tự thay đổi ở đầu (như dấu thời gian timestamp hay user ID) sẽ gây trượt cache (miss). Kiểm tra lượng trúng cache qua trường <span class="k">usage.prompt_tokens_details.cached_tokens</span>.</span></p>
<div class="frame"><b>Exam traps:</b> there's no "enable caching" switch on an Azure deployment: it's on by default for GPT-4o and newer. A prompt under 1,024 tokens never caches. Caching makes repeated input cheaper and faster; it never changes the answer.<span class="vi"><b>Bẫy đề thi:</b> không hề có nút công tắc "enable caching" trên một Azure deployment — tính năng này mặc định được bật sẵn từ GPT-4o trở lên. Prompt dưới 1.024 token sẽ không bao giờ được cache. Caching giúp đầu vào lặp lại rẻ và nhanh hơn; nó không bao giờ làm thay đổi nội dung câu trả lời.</span></div>

<h2>8 · Model choice isn't deployment choice<span class="vi">8 · Chọn mô hình không phải là chọn kiểu triển khai (deployment)</span></h2>
<div class="frame">Picking the <b>model</b> answers "what can do this job?". Picking the <b>deployment type</b> answers "where is it processed, and how do I pay?" (Global, Data Zone, Standard, Provisioned, Batch). A stem about residency or throughput is asking about the deployment, not the model. See D1.<span class="vi">Chọn <b>mô hình (model)</b> trả lời câu hỏi "cái nào làm được việc này?". Chọn <b>kiểu triển khai (deployment type)</b> trả lời câu hỏi "dữ liệu được xử lý ở đâu và tôi trả phí theo cách nào?" (Global, Data Zone, Standard, Provisioned, Batch). Một câu hỏi nhắc đến lưu trú dữ liệu (residency) hay thông lượng (throughput) đang hỏi về kiểu triển khai, không phải về mô hình. Xem thêm ở D1.</span></div>
<div class="tiles"><a class="tile" href="../D1-Plan-Manage/practice.html"><span class="lv">Practice<span class="vi">Luyện tập</span></span><b>D1 practice bank →<span class="vi">Ngân hàng câu hỏi D1 →</span></b><p>Includes model-choice questions with runner-ups.<span class="vi">Bao gồm các câu hỏi chọn mô hình kèm phương án gây nhiễu (runner-up).</span></p></a>
<a class="tile" href="../Mock-Exam-1/index.html"><span class="lv">Mock<span class="vi">Đề thi thử</span></span><b>Mock Exam #1 →<span class="vi">Đề thi thử số 1 →</span></b><p>Q1 and Q17 test model choice.<span class="vi">Câu Q1 và Q17 kiểm tra kỹ năng chọn mô hình.</span></p></a></div>'''

CSS = """
.mg-fig{margin:0;display:grid;gap:8px}.mg-fig figcaption{font-size:14px;color:var(--muted)}
.mg-scroll{overflow-x:auto;border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:8px}
.mg-legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:6px 10px;margin-top:2px}
.mg-leg-i{display:grid;gap:1px;padding:6px 10px;border:1px solid var(--line);border-left:4px solid var(--c);border-radius:8px;background:var(--surface);font-size:12.5px;line-height:1.4}
.mg-leg-i b{color:#1E3A5F;font-weight:600}.mg-leg-i span{color:#4E6580}
.mm{display:block;width:100%;min-width:760px;height:auto;color:var(--ink)}
.mm-edge{stroke-width:2;fill:none;opacity:.7}
.mm-hub{fill:var(--ink)}.mm-hubt{fill:var(--surface);font:700 20px var(--display)}.mm-sub{fill:var(--surface);font:500 12.5px var(--sans);opacity:.85}
.mm-box{fill:var(--surface);stroke-width:1.5}
.mm-t{fill:var(--ink);font:700 14px var(--display)}.mm-ex{fill:var(--ink);font:400 12.5px var(--sans)}.mm-cue{fill:var(--muted);font:italic 400 12px var(--sans)}
.mg-tree{list-style:none;margin:0;padding:0;display:grid;gap:0}
.mg-step{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:12px;align-items:stretch;padding-bottom:22px;position:relative}
.mg-step:not(.mg-last)::after{content:"No ↓";position:absolute;left:18px;bottom:2px;font:600 12px var(--mono);color:var(--muted)}
.mg-q{display:flex;gap:10px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.mg-q p{margin:0}
.mg-n{flex:none;width:26px;height:26px;border-radius:50%;background:var(--ink);color:var(--surface);display:grid;place-items:center;font:700 13px var(--mono)}
.mg-yes{display:grid;gap:3px;border:1px solid var(--line);border-left:5px solid var(--c);border-radius:12px;padding:10px 14px;background:color-mix(in srgb,var(--c) 7%,var(--surface))}
.mg-lab{font:600 12px var(--mono);color:var(--c)}.mg-ex{font:500 13px var(--mono);overflow-wrap:anywhere}.mg-why{font-size:14px;color:var(--muted)}
.mg-trap{color:var(--runner)}
@media (max-width:700px){.mg-step{grid-template-columns:1fr;gap:6px}}
"""
