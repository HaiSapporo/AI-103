"""Plain-language lessons for Domain 4 (text analysis, translation and speech).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from dom4.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"
AS = "https://learn.microsoft.com/en-us/azure/ai-services/"


def node(title, body="", cls=""):
    return f'<div class="node {cls}"><b>{title}</b>{body}</div>'


def flow(*parts):
    out = []
    for i, p in enumerate(parts):
        if i:
            out.append('<div class="arr" aria-hidden="true">→</div>')
        out.append(p)
    return '<div class="flow">' + "".join(out) + "</div>"


def html():
    glossary = """
<section class="plain" id="plain-words">
<div class="eyebrow"><b>Start here</b>Domain 4, in plain words<span class="vi">Bắt đầu tại đây · Domain 4, diễn giải dễ hiểu</span></div>
<h2>Read these lessons first<span class="vi">Hãy đọc các bài học này trước</span></h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em><span class="vi">Các thẻ ở phía dưới là ghi chú ngắn để ôn tập nhanh và giả định bạn đã quen với thuật ngữ. Những bài học này giải thích cùng nội dung đó từng bước một kèm sơ đồ trực quan. <em>Hãy đọc theo thứ tự, sau đó làm ngân hàng câu hỏi luyện tập.</em></span></p>
<div class="frame"><b>Why the old cards were hard to read.</b> They were written as compressed notes: arrows instead of sentences, terms used before they were explained, and comparisons to other products you may not remember. These lessons fix that. Each one starts with the problem, defines the words, shows a picture, then lists what the exam asks.<span class="vi"><b>Vì sao các thẻ cũ khó đọc.</b> Chúng được viết dưới dạng ghi chú nén: dùng mũi tên thay cho câu hoàn chỉnh, dùng thuật ngữ trước khi giải thích và so sánh với các sản phẩm khác mà bạn có thể không nhớ. Các bài học này khắc phục điều đó: mỗi bài bắt đầu từ bài toán thực tế, định nghĩa thuật ngữ, minh họa bằng sơ đồ rồi liệt kê những gì đề thi hay hỏi.</span></div>

<div class="box"><h4>Words used on this page<span class="vi">Thuật ngữ dùng trên trang này</span></h4>
<dl class="gloss">
<dt>Structured output<span class="vi">Đầu ra có cấu trúc</span></dt><dd>An answer from a language model that follows a fixed shape you describe in advance, so that your code can read it without guessing. The shape is written as a JSON schema.<span class="vi">Câu trả lời từ mô hình ngôn ngữ tuân theo một cấu trúc cố định mà bạn mô tả trước, giúp mã nguồn đọc trực tiếp mà không phải đoán. Cấu trúc này được viết dưới dạng JSON Schema.</span></dd>
<dt>JSON schema<span class="vi">Lược đồ JSON (JSON Schema)</span></dt><dd>A written description of the fields an answer must have and the type of each field, for example a text field named "summary".<span class="vi">Bản mô tả quy định các trường bắt buộc phải có trong câu trả lời và kiểu dữ liệu của từng trường, ví dụ một trường văn bản tên là "summary".</span></dd>
<dt>Entity<span class="vi">Thực thể</span></dt><dd>A specific thing named in text, such as a person, a place, an organisation, a date or a phone number.<span class="vi">Một đối tượng cụ thể được nhắc tên trong văn bản, chẳng hạn như người, địa điểm, tổ chức, ngày tháng hoặc số điện thoại.</span></dd>
<dt>PII<span class="vi">Thông tin định danh cá nhân (PII)</span></dt><dd>Personally identifiable information. This is data that can point to a real person, such as a name, a phone number or a card number.<span class="vi">Thông tin có thể nhận dạng cá nhân (Personally identifiable information) — dữ liệu có thể chỉ ra một con người cụ thể như họ tên, số điện thoại hoặc số thẻ.</span></dd>
<dt>Redaction<span class="vi">Che giấu / xóa ẩn dữ liệu nhạy cảm</span></dt><dd>Replacing or hiding sensitive pieces of text so that the rest can still be stored or shared.<span class="vi">Thay thế hoặc ẩn đi các đoạn văn bản nhạy cảm để phần nội dung còn lại vẫn có thể lưu trữ hoặc chia sẻ an toàn.</span></dd>
<dt>Azure Language<span class="vi">Dịch vụ Azure AI Language</span></dt><dd>An Azure service with ready-made text analysis features such as PII detection and entity recognition. You send text and it returns results. You do not write a prompt.<span class="vi">Dịch vụ Azure cung cấp sẵn các tính năng phân tích văn bản như PII detection và nhận dạng thực thể (NER). Bạn chỉ cần gửi văn bản để nhận kết quả mà không cần viết prompt.</span></dd>
<dt>Legacy feature<span class="vi">Tính năng cũ (Legacy)</span></dt><dd>A feature that still works today but has a planned retirement date. Microsoft advises against starting new work on it.<span class="vi">Tính năng hiện vẫn hoạt động nhưng đã có lịch ngừng cung cấp (retirement date). Microsoft khuyến cáo không nên xây dựng dự án mới dựa trên nó.</span></dd>
<dt>Retirement<span class="vi">Ngừng cung cấp (Retirement)</span></dt><dd>The date after which a service or feature stops working. A feature that is already retired must never be chosen.<span class="vi">Thời điểm mà sau đó một dịch vụ hoặc tính năng sẽ ngừng hoạt động hoàn toàn. Không bao giờ được chọn một tính năng đã retired.</span></dd>
<dt>Translator<span class="vi">Dịch vụ Azure AI Translator</span></dt><dd>The Azure service that translates text and documents between languages.<span class="vi">Dịch vụ của Azure dùng để dịch văn bản và tài liệu giữa các ngôn ngữ.</span></dd>
<dt>NMT<span class="vi">Dịch máy nơ-ron (NMT)</span></dt><dd>Neural machine translation. This is the classic translation engine inside Translator. It is the default.<span class="vi">Neural Machine Translation — bộ máy dịch thuật cổ điển tích hợp trong Translator và là lựa chọn mặc định.</span></dd>
<dt>Deployment<span class="vi">Bản triển khai mô hình</span></dt><dd>A language model that you have set up in Foundry and given a name, so that your apps can call it.<span class="vi">Một mô hình ngôn ngữ bạn đã thiết lập và đặt tên trong Foundry để các ứng dụng có thể gọi tới.</span></dd>
<dt>Glossary (in translation)<span class="vi">Bảng thuật ngữ (trong dịch thuật)</span></dt><dd>A list of terms you supply, with the exact translation each one must get, for example a product name that must stay unchanged.<span class="vi">Danh sách các thuật ngữ bạn cung cấp kèm bản dịch chính xác bắt buộc phải dùng cho từng từ, ví dụ tên sản phẩm phải giữ nguyên không dịch.</span></dd>
<dt>Blob Storage<span class="vi">Lưu trữ Blob Storage</span></dt><dd>Azure's storage for files. Files are kept in named containers.<span class="vi">Dịch vụ lưu trữ tệp tin của Azure, trong đó các tệp được sắp xếp trong các container có tên riêng.</span></dd>
<dt>Speech to text<span class="vi">Chuyển giọng nói thành văn bản (STT)</span></dt><dd>Turning spoken audio into written text. It is also called transcription.<span class="vi">Chuyển đổi âm thanh lời nói thành văn bản viết, còn gọi là chép lời (transcription).</span></dd>
<dt>Text to speech<span class="vi">Chuyển văn bản thành giọng nói (TTS)</span></dt><dd>Turning written text into spoken audio, using a computer voice.<span class="vi">Chuyển đổi văn bản viết thành âm thanh lời nói bằng giọng đọc máy tính.</span></dd>
<dt>Neural voice<span class="vi">Giọng đọc nơ-ron (Neural Voice)</span></dt><dd>A computer voice made by a neural network, which sounds natural. You choose one by its name, for example en-GB-SoniaNeural.<span class="vi">Giọng đọc máy tính được tạo bằng mạng nơ-ron cho âm sắc tự nhiên. Bạn chọn giọng bằng tên cụ thể, ví dụ en-GB-SoniaNeural.</span></dd>
<dt>SSML<span class="vi">Ngôn ngữ đánh dấu tổng hợp giọng nói (SSML)</span></dt><dd>Speech Synthesis Markup Language. It is text with tags that tell a voice how to speak: how fast, how high, where to pause and how to pronounce a word.<span class="vi">Speech Synthesis Markup Language — văn bản gắn thẻ đánh dấu để chỉ dẫn giọng đọc cách phát âm: tốc độ nhanh hay chậm, cao độ, vị trí ngắt nghỉ và cách đọc từng từ.</span></dd>
<dt>Phrase list<span class="vi">Danh sách cụm từ (Phrase List)</span></dt><dd>A short list of words and names that you give to speech to text so that it recognises them more easily. It needs no training.<span class="vi">Một danh sách ngắn các từ và tên riêng cung cấp cho Speech-to-Text để hệ thống nhận dạng dễ dàng hơn mà không cần huấn luyện.</span></dd>
<dt>Custom speech<span class="vi">Nhận dạng giọng nói tùy chỉnh (Custom Speech)</span></dt><dd>A speech to text model that you train on your own audio and text, so that it handles your special words and accents. It changes how speech is <em>recognised</em>.<span class="vi">Mô hình Speech-to-Text bạn tự huấn luyện bằng âm thanh và văn bản của riêng mình để xử lý tốt thuật ngữ chuyên ngành và giọng địa phương. Nó cải thiện cách lời nói được <em>nhận dạng</em>.</span></dd>
<dt>Custom voice<span class="vi">Giọng nói tùy chỉnh (Custom Neural Voice)</span></dt><dd>A computer voice made for your brand from recordings you supply. It changes how speech is <em>spoken</em>. It is a limited access feature, which means Microsoft must approve your use first.<span class="vi">Giọng đọc máy tính tạo riêng cho thương hiệu của bạn từ các bản ghi âm bạn cung cấp. Nó thay đổi cách lời nói được <em>phát ra</em>. Đây là tính năng limited access, nghĩa là cần Microsoft phê duyệt trước khi sử dụng.</span></dd>
<dt>Voice Live<span class="vi">Dịch vụ hội thoại giọng nói Voice Live</span></dt><dd>An Azure service that runs a whole spoken conversation for an agent: it listens, decides when the person has finished speaking, gets an answer from a model, and speaks it.<span class="vi">Dịch vụ Azure vận hành trọn gói cuộc hội thoại bằng giọng nói cho agent: lắng nghe, nhận biết khi nào người dùng nói xong, lấy câu trả lời từ mô hình và đọc lại thành tiếng.</span></dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Analyse text<span class="vi">Bài 1 · Phân tích văn bản</span></div>
<h2>Getting sentiment, topics and summaries as reliable JSON<span class="vi">Trích xuất sắc thái, chủ đề và tóm tắt dưới dạng JSON đáng tin cậy</span></h2>
<p><b>The problem.</b> A company receives thousands of claim emails. Your code needs, for each email, the policy number, the sentiment (how positive or negative it sounds), the topic and a short summary. If a language model writes these as free text, your code has to guess where each value is. Sometimes the model adds extra words or leaves out a field, and the code breaks. For new work, the way to get sentiment, topics, entities and summaries is to ask a language model and make it return JSON that matches a schema you wrote.<span class="vi"><b>Bài toán.</b> Một công ty nhận hàng nghìn email yêu cầu bồi thường. Mã nguồn của bạn cần trích ra từ mỗi email: số hợp đồng bảo hiểm, sắc thái cảm xúc (tích cực hay tiêu cực), chủ đề và một bản tóm tắt ngắn. Nếu mô hình ngôn ngữ trả về văn bản tự do, chương trình phải tự dò tìm từng giá trị; đôi khi mô hình thêm chữ thừa hoặc bỏ sót trường khiến mã nguồn bị lỗi. Với các hệ thống xây mới, cách chuẩn để lấy sắc thái, chủ đề, thực thể và tóm tắt là yêu cầu mô hình ngôn ngữ trả về JSON tuân thủ chặt chẽ JSON Schema bạn định nghĩa.</span></p>
""" + flow(
        node("1. Write the schema<span class='vi'>1. Viết JSON Schema</span>", "List every field and its type. In Python this can be a Pydantic model, which is a class that describes the fields.<span class='vi'>Liệt kê mọi trường dữ liệu và kiểu của chúng. Trong Python, bạn có thể dùng một Pydantic model — một lớp mô tả cấu trúc các trường.</span>"),
        node("2. Call the model<span class='vi'>2. Gọi mô hình</span>", "Use <span class='k'>responses.parse</span> with <span class='k'>text_format</span> set to your model. Or send <span class='k'>response_format</span> with a JSON schema and <span class='k'>strict: true</span>.<span class='vi'>Dùng <span class='k'>responses.parse</span> với <span class='k'>text_format</span> trỏ tới model của bạn. Hoặc gửi <span class='k'>response_format</span> kèm JSON Schema và <span class='k'>strict: true</span>.</span>", "n2"),
        node("3. Read typed fields<span class='vi'>3. Đọc các trường đã định kiểu</span>", "The answer is checked against the schema, so your code can rely on the fields. Handle the case where the model refuses to answer.<span class='vi'>Câu trả lời đã được kiểm tra khớp với schema nên mã nguồn có thể tin cậy các trường dữ liệu. Đừng quên xử lý trường hợp mô hình từ chối trả lời (refusal).</span>", "n3"),
    ) + """
<div class="tbl"><table><thead><tr><th>Way of asking for JSON<span class="vi">Cách yêu cầu trả về JSON</span></th><th>What it guarantees<span class="vi">Mức độ đảm bảo</span></th></tr></thead><tbody>
<tr><td><b>Structured outputs with a JSON schema and strict mode</b><span class="vi"><b>Structured Outputs kèm JSON Schema và chế độ strict</b></span></td><td>The answer matches your schema.<span class="vi">Câu trả lời đảm bảo khớp chính xác với schema của bạn.</span></td></tr>
<tr><td>JSON mode<span class="vi">Chế độ JSON mode</span></td><td>The answer is valid JSON, but it is <b>not</b> guaranteed to match your schema.<span class="vi">Câu trả lời là JSON hợp lệ, nhưng <b>không</b> đảm bảo khớp với schema của bạn.</span></td></tr>
<tr><td>JSON mode with an example in the prompt<span class="vi">JSON mode kèm ví dụ trong prompt</span></td><td>The same as JSON mode. The example is only a hint.<span class="vi">Giống như JSON mode. Ví dụ trong prompt chỉ mang tính gợi ý.</span></td></tr>
</tbody></table></div>
<div class="box"><h4>Rules for strict mode<span class="vi">Quy tắc của chế độ strict</span></h4><ul>
<li>Every property must be listed in <span class="k">required</span>.<span class="vi">Mọi thuộc tính đều phải được liệt kê trong <span class="k">required</span>.</span></li>
<li><span class="k">additionalProperties</span> must be <span class="k">false</span>, which means no extra fields are allowed.<span class="vi"><span class="k">additionalProperties</span> phải đặt là <span class="k">false</span>, tức là không cho phép thêm trường ngoài schema.</span></li>
<li>If a field is optional, make its type nullable, which means it may be null. Do not leave it out of <span class="k">required</span>.<span class="vi">Nếu một trường là tùy chọn, hãy đặt kiểu của nó là nullable (cho phép nhận giá trị null), tuyệt đối không bỏ nó khỏi danh sách <span class="k">required</span>.</span></li>
</ul></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"A new service must return sentiment, topic and a two-line summary as JSON that code can rely on. What do you build on?" A language model with structured outputs and a JSON schema.<span class="vi">“Một dịch vụ mới cần trả về sắc thái, chủ đề và tóm tắt hai dòng dưới dạng JSON mà mã nguồn có thể tin cậy tuyệt đối. Bạn xây dựng dựa trên gì?” → Mô hình ngôn ngữ sử dụng Structured Outputs kèm JSON Schema.</span></li>
<li>"In the Responses API, which method and argument turn a Pydantic model into checked output?" The method is <span class="k">responses.parse</span>, and the argument is <span class="k">text_format</span>. You then read <span class="k">output_parsed</span>.<span class="vi">“Trong Responses API, phương thức và tham số nào biến một Pydantic model thành đầu ra đã kiểm định?” → Phương thức là <span class="k">responses.parse</span>, tham số là <span class="k">text_format</span>, sau đó đọc kết quả từ <span class="k">output_parsed</span>.</span></li>
<li>"Which setting makes sure the reply has valid JSON that also matches your schema?" Strict mode with a JSON schema. JSON mode alone does not.<span class="vi">“Cấu hình nào đảm bảo phản hồi vừa là JSON hợp lệ vừa khớp với schema của bạn?” → Chế độ strict kèm JSON Schema. Riêng JSON mode thì không đảm bảo điều này.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li>When the question says that code must rely on the shape, JSON mode with an example is the tempting wrong answer. It only guarantees valid JSON, not your schema.<span class="vi">Khi đề nhấn mạnh mã nguồn phải tin cậy đúng cấu trúc đầu ra, “JSON mode kèm ví dụ” là phương án gây nhiễu rất dễ chọn nhầm — nó chỉ đảm bảo JSON hợp lệ chứ không đảm bảo đúng schema.</span></li>
<li>Azure Language sentiment analysis and summarisation are legacy features. Do not pick them for a new service. Lesson 2 gives the dates.<span class="vi">Sentiment analysis và summarisation của Azure AI Language đã là tính năng legacy. Đừng chọn chúng cho dịch vụ mới (xem các mốc thời gian ở Bài 2).</span></li>
<li>Asking for JSON in the prompt text is not enough. Use <span class="k">responses.parse</span> with a model.<span class="vi">Chỉ yêu cầu trả về JSON bằng lời trong prompt là chưa đủ; hãy dùng <span class="k">responses.parse</span> cùng với model định nghĩa schema.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q23">d4-q23</a> · <a href="practice.html#Q-d4-c1">d4-c1</a> · <a href="{L}openai/how-to/structured-outputs" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Analyse text<span class="vi">Bài 2 · Phân tích văn bản</span></div>
<h2>Azure Language: what is still core, what is legacy, what is retired<span class="vi">Azure AI Language: tính năng nào còn là cốt lõi (core), tính năng nào là legacy, tính năng nào đã ngừng hoạt động (retired)</span></h2>
<p><b>The problem.</b> Azure Language has many features, and Microsoft is retiring some of them. The exam likes to offer a feature that works today but is being retired as a wrong answer. You must know which features are core, which are legacy, and which are already gone. First, though, here is what the core features do.<span class="vi"><b>Bài toán.</b> Azure AI Language có rất nhiều tính năng và Microsoft đang lên lịch ngừng một số trong đó. Đề thi rất hay đưa một tính năng hiện vẫn chạy nhưng sắp ngừng hoạt động vào làm phương án nhiễu. Bạn cần phân biệt rõ đâu là tính năng core, đâu là legacy và đâu là tính năng đã retired. Trước hết, hãy xem các tính năng core làm được gì.</span></p>
<div class="tbl"><table><thead><tr><th>Core feature<span class="vi">Tính năng cốt lõi (Core)</span></th><th>What it does<span class="vi">Chức năng</span></th></tr></thead><tbody>
<tr><td><b>PII detection</b><span class="vi"><b>Phát hiện PII (PII detection)</b></span></td><td>Finds personal data in text. It returns the entities it found and also <span class="k">redacted_text</span>, which is your text with that data hidden. No language model is needed. You call <span class="k">recognize_pii_entities</span> with your documents and a language, then use the redacted text in later steps. You can narrow what is hidden with <span class="k">categories_filter</span>.<span class="vi">Tìm dữ liệu cá nhân trong văn bản. Dịch vụ trả về cả danh sách thực thể tìm thấy lẫn <span class="k">redacted_text</span> (văn bản đã che ẩn thông tin nhạy cảm) mà không cần dùng LLM. Bạn gọi <span class="k">recognize_pii_entities</span> kèm tài liệu và ngôn ngữ, sau đó dùng văn bản đã che ẩn cho các bước tiếp theo. Có thể thu hẹp các nhóm thông tin cần ẩn bằng <span class="k">categories_filter</span>.</span></td></tr>
<tr><td>Named entity recognition<span class="vi">Nhận dạng thực thể có tên (NER)</span></td><td>Finds people, places, organisations and similar things in text. It finds them. It does not hide them.<span class="vi">Tìm tên người, địa điểm, tổ chức và các đối tượng tương tự trong văn bản. Tính năng này chỉ phát hiện chứ không che ẩn (redact) dữ liệu.</span></td></tr>
<tr><td>Language detection<span class="vi">Nhận dạng ngôn ngữ (Language detection)</span></td><td>Says which language a piece of text is written in. It is often the step before translation.<span class="vi">Xác định một đoạn văn bản được viết bằng ngôn ngữ nào. Đây thường là bước đứng trước khi dịch thuật.</span></td></tr>
<tr><td>Text Analytics for health<span class="vi">Text Analytics for health</span></td><td>Finds medical entities and the relations between them.<span class="vi">Trích xuất các thực thể y tế và mối quan hệ giữa chúng trong văn bản y khoa.</span></td></tr>
<tr><td>Custom named entity recognition<span class="vi">Custom NER</span></td><td>Finds entity types that you define, after you train it on your own labelled examples.<span class="vi">Tìm các loại thực thể do chính bạn định nghĩa sau khi huấn luyện trên tập dữ liệu mẫu đã gán nhãn của bạn.</span></td></tr>
</tbody></table></div>
<p class="note">To use these features, create a <span class="k">TextAnalyticsClient</span> that signs in with Microsoft Entra ID.<span class="vi">Để sử dụng các tính năng này, hãy khởi tạo <span class="k">TextAnalyticsClient</span> và xác thực bằng Microsoft Entra ID.</span></p>

<div class="box"><h4>Three statuses<span class="vi">Ba trạng thái vòng đời</span></h4>
""" + flow(
        node("Core<span class='vi'>Cốt lõi (Core)</span>", "Safe to use for new work. PII detection, named entities, language detection, health text, custom named entity recognition.<span class='vi'>An toàn để xây dựng dự án mới: PII detection, NER, language detection, Text Analytics for health, Custom NER.</span>", "n3"),
        node("Legacy<span class='vi'>Cũ (Legacy)</span>", "Still works, but is due to retire. Do not choose it for new work.<span class='vi'>Hiện vẫn hoạt động nhưng đã có lịch ngừng hỗ trợ. Không chọn cho hệ thống xây mới.</span>", "n4"),
        node("Retired<span class='vi'>Đã ngừng (Retired)</span>", "Already stopped. Never choose it. LUIS retired on 31 March 2026.<span class='vi'>Đã ngừng hoạt động hoàn toàn. Tuyệt đối không chọn. LUIS đã retired vào ngày 31/03/2026.</span>", "n5"),
    ) + """</div>
<div class="tbl"><table><thead><tr><th>Feature<span class="vi">Tính năng</span></th><th>Status<span class="vi">Trạng thái</span></th><th>Retirement date<span class="vi">Ngày ngừng hoạt động</span></th></tr></thead><tbody>
<tr><td>LUIS (an older service for understanding what a user wants)<span class="vi">LUIS (dịch vụ cũ giúp hiểu ý định người dùng)</span></td><td>Retired<span class="vi">Đã ngừng (Retired)</span></td><td>31 March 2026<span class="vi">31/03/2026</span></td></tr>
<tr><td>Sentiment analysis and opinion mining<span class="vi">Sentiment analysis và opinion mining</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td>Key phrase extraction<span class="vi">Trích xuất cụm từ khóa (Key phrase extraction)</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td>Summarisation<span class="vi">Tóm tắt văn bản (Summarisation)</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td>Conversational language understanding (CLU)<span class="vi">Conversational language understanding (CLU)</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td>Custom question answering<span class="vi">Custom Question Answering (CQA)</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td>Custom text classification<span class="vi">Phân loại văn bản tùy chỉnh (Custom text classification)</span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td>31 March 2029<span class="vi">31/03/2029</span></td></tr>
<tr><td><b>Entity linking</b><span class="vi"><b>Liên kết thực thể (Entity linking)</b></span></td><td>Legacy<span class="vi">Cũ (Legacy)</span></td><td><b>1 September 2028</b>, which is earlier than the others<span class="vi"><b>01/09/2028</b> — sớm hơn các tính năng legacy khác</span></td></tr>
</tbody></table></div>
<p class="note">Language Studio, the web tool for these features, is moving into Foundry. Language Studio itself retires on 20 March 2027.<span class="vi">Language Studio — công cụ web dành cho các tính năng này — đang được tích hợp vào Foundry. Bản thân Language Studio sẽ ngừng hoạt động vào ngày 20/03/2027.</span></p>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Support transcripts must be stored with names, phone numbers and card numbers hidden, but addresses kept for routing. What do you use?" Language PII detection with a category filter. With default settings it would hide addresses as well.<span class="vi">“Bản ghi hội thoại hỗ trợ cần lưu trữ sao cho tên, số điện thoại và số thẻ bị ẩn đi nhưng địa chỉ vẫn giữ lại để định tuyến. Bạn dùng gì?” → Azure AI Language PII detection kèm category filter (<span class="k">categories_filter</span>), vì cấu hình mặc định sẽ ẩn luôn cả địa chỉ.</span></li>
<li>"Is PII detection a legacy feature?" No. It is core.<span class="vi">“PII detection có phải là tính năng legacy không?” → Không, nó là tính năng core.</span></li>
<li>"Which retires first, entity linking or key phrase extraction?" Entity linking, on 1 September 2028. Key phrase extraction retires on 31 March 2029.<span class="vi">“Tính năng nào ngừng hoạt động trước: entity linking hay key phrase extraction?” → Entity linking (01/09/2028), còn key phrase extraction ngừng vào 31/03/2029.</span></li>
<li>"You need a new model that works out what a user intends. Do you use CLU?" No, CLU is legacy. The forward path is a language model with structured outputs, or an agent.<span class="vi">“Bạn cần xây mới một mô hình xác định ý định người dùng. Có dùng CLU không?” → Không, CLU là legacy. Hướng đi mới là dùng mô hình ngôn ngữ với Structured Outputs hoặc một agent.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li>Do not use a language model to redact PII. Language already returns the redacted text.<span class="vi">Đừng dùng LLM chỉ để che ẩn PII — Azure AI Language đã trực tiếp trả về <span class="k">redacted_text</span> một cách xác định.</span></li>
<li>Do not assume that all Language features are retiring. PII detection and named entities are core.<span class="vi">Đừng mặc định rằng mọi tính năng của Azure AI Language đều sắp ngừng hoạt động; PII detection và NER vẫn là tính năng core.</span></li>
<li>Do not forget that entity linking has its own, earlier date.<span class="vi">Đừng quên entity linking có mốc ngừng hoạt động riêng và sớm hơn các tính năng legacy khác (01/09/2028).</span></li>
<li>Named entity recognition finds entities. It does not redact them.<span class="vi">Named entity recognition (NER) chỉ phát hiện thực thể chứ không che ẩn (redact) chúng.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-n1">d4-n1</a> · <a href="practice.html#Q-d4-y1">d4-y1</a> · <a href="{AS}language-service/personally-identifiable-information/overview" target="_blank" rel="noopener">PII on Microsoft Learn</a> · <a href="{AS}language-service/overview" target="_blank" rel="noopener">Language overview on Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Translate<span class="vi">Bài 3 · Dịch thuật</span></div>
<h2>Translating text and documents<span class="vi">Dịch văn bản và dịch tài liệu</span></h2>
<p><b>The problem.</b> Translator can translate in two different ways, and it can handle a short piece of text or a whole file. A bad choice gives the wrong tone, loses a brand name, or loses the layout of a document. So you need to choose the engine first, then choose how the files are sent.<span class="vi"><b>Bài toán.</b> Azure AI Translator có hai cách dịch khác nhau và có thể xử lý từ đoạn văn bản ngắn đến nguyên tệp tài liệu. Chọn sai phương án sẽ khiến văn phong lệch tông, mất tên thương hiệu hoặc vỡ bố cục tài liệu. Vì vậy, trước tiên cần chọn bộ máy dịch (engine), sau đó chọn cách gửi tệp.</span></p>
<h3>Step 1: choose the engine for each target language<span class="vi">Bước 1: chọn bộ máy dịch cho từng ngôn ngữ đích</span></h3>
<p>The text translation API (version <span class="k">2026-06-06</span>, generally available) lets each target language name its own engine.<span class="vi">Text translation API (phiên bản <span class="k">2026-06-06</span>, đã GA) cho phép từng ngôn ngữ đích chỉ định bộ máy dịch riêng của nó.</span></p>
""" + flow(
        node("Do you need a tone such as formal?<span class='vi'>Có cần văn phong như trang trọng (formal) không?</span>", "Tone is only available with a language model.<span class='vi'>Tùy chọn tone chỉ khả dụng khi dùng mô hình ngôn ngữ (LLM).</span>", "check"),
        node("Yes: use your LLM deployment<span class='vi'>Có: dùng LLM deployment của bạn</span>", "Add <span class='k'>deployment_name</span> to the target. Then add <span class='k'>tone=&quot;formal&quot;</span>. You can also set gender.<span class='vi'>Thêm <span class='k'>deployment_name</span> vào target, sau đó thêm <span class='k'>tone=&quot;formal&quot;</span>. Bạn cũng có thể chỉ định giới tính (gender).</span>", "n2"),
        node("No: use NMT<span class='vi'>Không: dùng NMT</span>", "A target such as <span class='k'>TranslationTarget(language=&quot;hi&quot;)</span> uses NMT, the default engine, with the <span class='k'>general</span> category.<span class='vi'>Một target như <span class='k'>TranslationTarget(language=&quot;hi&quot;)</span> sẽ dùng NMT — bộ máy mặc định — với danh mục <span class='k'>general</span>.</span>", "n3"),
    ) + """
<div class="tbl"><table><thead><tr><th></th><th>NMT (default)<span class="vi">NMT (mặc định)</span></th><th>LLM deployment<span class="vi">Triển khai LLM</span></th></tr></thead><tbody>
<tr><td><b>How you choose it</b><span class="vi"><b>Cách chọn</b></span></td><td>Name only the language<span class="vi">Chỉ cần chỉ định ngôn ngữ đích</span></td><td>Add <span class="k">deployment_name</span> to the target<span class="vi">Thêm <span class="k">deployment_name</span> vào target</span></td></tr>
<tr><td><b>Tone</b><span class="vi"><b>Văn phong (Tone)</b></span></td><td>Ignored<span class="vi">Bị bỏ qua</span></td><td>Supported, for example formal<span class="vi">Được hỗ trợ, ví dụ trang trọng (formal)</span></td></tr>
<tr><td><b>Needs your own model</b><span class="vi"><b>Cần mô hình riêng</b></span></td><td>No<span class="vi">Không</span></td><td>Yes, a deployment<span class="vi">Có, cần một deployment</span></td></tr>
</tbody></table></div>
<ul>
<li>If you leave out the source language, Translator detects it for you.<span class="vi">Nếu bạn bỏ trống ngôn ngữ nguồn, Translator sẽ tự động nhận dạng giúp bạn.</span></li>
<li>Adaptive custom translation adjusts the output using reference sentence pairs, which are your sentences next to the translation you want. It does not need full training. You do not need custom training to get a tone.<span class="vi">Adaptive custom translation điều chỉnh bản dịch bằng các cặp câu tham chiếu (câu gốc đi kèm bản dịch mẫu mong muốn) mà không cần huấn luyện đầy đủ. Bạn cũng không cần huấn luyện tùy chỉnh chỉ để lấy văn phong (tone).</span></li>
<li>To keep exact terms, such as a product name, use a glossary. Tone changes the style of the writing. It does not protect particular words.<span class="vi">Để giữ nguyên chính xác các thuật ngữ như tên sản phẩm, hãy dùng glossary. Tham số tone chỉ đổi phong cách viết chứ không bảo vệ các từ cụ thể.</span></li>
</ul>

<h3>Step 2: choose how the files are sent<span class="vi">Bước 2: chọn cách gửi tệp tài liệu</span></h3>
<p>Document translation (version <span class="k">2026-03-01</span>, generally available) translates whole files and keeps the layout. It handles Word, PDF, PowerPoint and other formats. Glossaries work here too.<span class="vi">Document Translation (phiên bản <span class="k">2026-03-01</span>, đã GA) dịch toàn bộ tệp và giữ nguyên bố cục định dạng. Dịch vụ hỗ trợ Word, PDF, PowerPoint cùng nhiều định dạng khác, và cũng áp dụng được glossary.</span></p>
""" + flow(
        node("How many files, and when?<span class='vi'>Bao nhiêu tệp và cần khi nào?</span>", "", "check"),
        node("One file, needed now<span class='vi'>Một tệp, cần ngay lập tức</span>", "Synchronous. Send the file in the request and get the translated file back in the same request.<span class='vi'>Dịch đồng bộ (Synchronous): gửi tệp trong request và nhận lại tệp đã dịch ngay trong cùng request đó.</span>", "n2"),
        node("Many files, can wait<span class='vi'>Nhiều tệp, có thể chờ xử lý nền</span>", "Batch. Source and target containers in Blob Storage. The job runs in the background and you poll it.<span class='vi'>Dịch theo lô (Batch): dùng container nguồn và đích trong Blob Storage. Tác vụ chạy nền và bạn truy vấn (poll) trạng thái cho đến khi xong.</span>", "n3"),
    ) + """
<div class="box"><h4>The batch steps, in order<span class="vi">Các bước dịch Batch theo đúng thứ tự</span></h4><ol>
<li>Create the source container, where the files are, and the target container, where the results go.<span class="vi">Tạo source container (chứa tệp nguồn) và target container (lưu tệp kết quả).</span></li>
<li>Give access to those containers, using the Translator resource's managed identity or a SAS, which is a link with built-in permission.<span class="vi">Cấp quyền truy cập các container đó bằng managed identity của tài nguyên Translator hoặc dùng SAS (liên kết có nhúng sẵn quyền).</span></li>
<li>Start the batch job.<span class="vi">Khởi chạy tác vụ Batch Document Translation.</span></li>
<li>Poll the job until it finishes, then read the translated files from the target container.<span class="vi">Truy vấn (poll) trạng thái tác vụ cho đến khi hoàn tất, rồi đọc các tệp đã dịch từ target container.</span></li>
</ol></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Claim letters must be translated into Hindi in a formal tone, choosing the engine per request. Which setup?" Text translation with an LLM deployment and the tone set.<span class="vi">“Thư bồi thường cần dịch sang tiếng Hindi với văn phong trang trọng và chọn bộ máy dịch theo từng request. Cấu hình nào phù hợp?” → Text translation kèm LLM deployment và thiết lập tham số tone.</span></li>
<li>"Product descriptions must keep the brand term 'ClaimSnap' exactly. What do you add?" A glossary.<span class="vi">“Mô tả sản phẩm phải giữ nguyên tên thương hiệu 'ClaimSnap'. Cần bổ sung gì?” → Một glossary.</span></li>
<li>"Every night, hundreds of Word files in Blob Storage must be translated into French and Spanish. Put the actions in order." Create the containers, give access, start the batch job, poll and read the results. Using synchronous translation for each file, or training custom speech, are the wrong actions.<span class="vi">“Mỗi đêm cần dịch hàng trăm tệp Word trong Blob Storage sang tiếng Pháp và Tây Ban Nha. Sắp xếp các bước theo thứ tự.” → Tạo các container, cấp quyền truy cập, chạy batch job, poll và đọc kết quả. Gọi Synchronous từng tệp hay huấn luyện Custom Speech đều là phương án sai.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li>NMT ignores tone. A formal tone needs the LLM option.<span class="vi">NMT bỏ qua tham số tone; muốn chỉnh văn phong trang trọng bắt buộc phải dùng tùy chọn LLM.</span></li>
<li>Custom training is not needed for tone.<span class="vi">Không cần huấn luyện Custom Translator chỉ để thiết lập văn phong (tone).</span></li>
<li>A language model does not always keep brand terms. A glossary enforces them.<span class="vi">Mô hình ngôn ngữ không phải lúc nào cũng giữ nguyên tên thương hiệu; chỉ có glossary mới cưỡng chế chính xác thuật ngữ.</span></li>
<li>Batch is the wrong mode when one file is needed in the same request.<span class="vi">Batch là chế độ sai khi chỉ có một tệp và cần kết quả ngay trong cùng một request.</span></li>
<li>Translating text that you extracted from a document loses the formatting. Use document translation.<span class="vi">Trích xuất văn bản ra khỏi tài liệu rồi mới dịch sẽ làm mất định dạng gốc; hãy dùng Document Translation.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q24">d4-q24</a> · <a href="practice.html#Q-d4-n2">d4-n2</a> · <a href="practice.html#Q-d4-o1">d4-o1</a> · <a href="{AS}translator/whats-new" target="_blank" rel="noopener">Text translation on Microsoft Learn</a> · <a href="{AS}translator/document-translation/overview" target="_blank" rel="noopener">Document translation on Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Speech<span class="vi">Bài 4 · Giọng nói (Speech)</span></div>
<h2>Speech to text: choosing the mode, and improving accuracy<span class="vi">Speech-to-Text: chọn đúng chế độ và nâng cao độ chính xác</span></h2>
<p><b>The problem.</b> Audio comes in different shapes: one short phrase, a long live conversation, a single recorded file, or thousands of recordings. The Speech service has a separate mode for each. If you choose the wrong one, you get only part of the text, or you wait for a result that is not ready. Separately, speech to text often mishears special words, so you also need to know how to improve accuracy.<span class="vi"><b>Bài toán.</b> Dữ liệu âm thanh có nhiều dạng: một câu nói ngắn, một cuộc hội thoại trực tiếp dài, một tệp ghi âm đơn lẻ hay hàng nghìn bản ghi âm. Azure AI Speech có chế độ riêng cho từng tình huống. Nếu chọn sai, bạn sẽ chỉ thu được một phần văn bản hoặc phải chờ kết quả chưa sẵn sàng. Ngoài ra, Speech-to-Text thường nghe nhầm các từ đặc thù nên bạn cũng cần biết cách tăng độ chính xác.</span></p>
<div class="box"><h4>Which mode?<span class="vi">Chọn chế độ nào?</span></h4>
""" + flow(
        node("One short phrase<span class='vi'>Một cụm từ ngắn</span>", "<span class='k'>recognize_once</span>. It stops at the first pause, after about 15 seconds at most.<span class='vi'><span class='k'>recognize_once</span> — dừng ngay ở khoảng lặng đầu tiên, tối đa khoảng 15 giây.</span>", "n1"),
        node("Live, long audio<span class='vi'>Âm thanh trực tiếp, kéo dài</span>", "Continuous recognition. It keeps listening and returns text as people speak.<span class='vi'>Continuous recognition (Real-time Speech-to-Text) — liên tục lắng nghe và trả về văn bản theo thời gian thực khi người dùng nói.</span>", "n2"),
        node("One file, result quickly<span class='vi'>Một tệp, cần kết quả nhanh</span>", "Fast transcription.<span class='vi'>Fast Transcription — xử lý nhanh một tệp âm thanh.</span>", "n3"),
        node("Many stored files, result later<span class='vi'>Nhiều tệp lưu sẵn, lấy kết quả sau</span>", "Batch transcription. It reads files from storage URLs and runs in the background.<span class='vi'>Batch Transcription — đọc các tệp từ URL lưu trữ và chạy bất đồng bộ ở chế độ nền.</span>", "n4"),
    ) + """</div>
<h3>Improving accuracy<span class="vi">Cải thiện độ chính xác nhận dạng</span></h3>
""" + flow(
        node("Does the recogniser mishear words?<span class='vi'>Bộ nhận dạng có nghe nhầm từ không?</span>", "", "check"),
        node("A few known names, fix needed now<span class='vi'>Vài tên riêng đã biết, cần sửa ngay</span>", "Add a <b>phrase list</b>. No training.<span class='vi'>Thêm một <b>Phrase List</b>. Không cần huấn luyện.</span>", "n3"),
        node("Whole domain, accents, you have time and data<span class='vi'>Cả chuyên ngành, giọng địa phương, có thời gian và dữ liệu</span>", "Train <b>custom speech</b> on your audio and text.<span class='vi'>Huấn luyện <b>Custom Speech</b> bằng dữ liệu âm thanh và văn bản của bạn.</span>", "n4"),
    ) + """
<div class="tbl"><table><thead><tr><th>Feature<span class="vi">Tính năng</span></th><th>What it changes<span class="vi">Tác động vào đâu</span></th><th>Needs training<span class="vi">Có cần huấn luyện không</span></th></tr></thead><tbody>
<tr><td>Phrase list<span class="vi">Phrase List</span></td><td>Makes listed words and names more likely to be recognised<span class="vi">Tăng khả năng nhận dạng đúng các từ và tên riêng nằm trong danh sách</span></td><td>No<span class="vi">Không</span></td></tr>
<tr><td>Custom speech<span class="vi">Custom Speech</span></td><td>Improves recognition of domain terms and accents<span class="vi">Cải thiện độ chính xác nhận dạng thuật ngữ chuyên ngành và giọng địa phương</span></td><td>Yes, with your audio and text<span class="vi">Có, bằng âm thanh và văn bản của bạn</span></td></tr>
<tr><td>Custom voice<span class="vi">Custom Neural Voice</span></td><td>Changes how the computer <em>speaks</em>. It has nothing to do with recognition.<span class="vi">Thay đổi cách máy tính <em>phát âm</em>, hoàn toàn không liên quan đến nhận dạng giọng nói.</span></td><td>Needs recordings and approval<span class="vi">Cần bản ghi âm và phê duyệt (limited access)</span></td></tr>
</tbody></table></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"You must transcribe recorded 20-minute claim calls overnight. A prototype using recognize_once returns only the first sentence. What do you switch to?" Batch transcription of the call files.<span class="vi">“Cần chuyển văn bản các cuộc gọi bồi thường dài 20 phút đã ghi âm qua đêm. Bản thử nghiệm dùng recognize_once chỉ trả về câu đầu tiên. Chuyển sang gì?” → Batch Transcription cho các tệp cuộc gọi.</span></li>
<li>"Transcripts keep misspelling vehicle model names and local place names. Which feature helps?" Custom speech trained on your audio and terms.<span class="vi">“Bản chép lời liên tục viết sai tên các dòng xe và địa danh địa phương. Tính năng nào giúp khắc phục?” → Custom Speech huấn luyện trên âm thanh và thuật ngữ của bạn.</span></li>
<li>"A call-centre app transcribes live calls and mishears 20 product names. You need a fix today with no training." A phrase list with the product names.<span class="vi">“Ứng dụng tổng đài chép lời cuộc gọi trực tiếp bị nghe nhầm 20 tên sản phẩm và cần khắc phục ngay hôm nay mà không cần huấn luyện.” → Dùng Phrase List chứa 20 tên sản phẩm đó.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li><span class="k">recognize_once</span> on a long recording returns only one sentence. Do not fix it with a longer timeout.<span class="vi">Dùng <span class="k">recognize_once</span> trên bản ghi dài sẽ chỉ trả về một câu duy nhất; đừng cố sửa bằng cách tăng timeout.</span></li>
<li>Custom speech is not custom voice. Custom speech improves listening. Custom voice changes speaking.<span class="vi">Custom Speech không phải Custom Neural Voice: Custom Speech cải thiện khả năng nghe/nhận dạng, còn Custom Voice thay đổi giọng nói phát ra.</span></li>
<li>When the question says "without training" or "today", the answer is a phrase list, not custom speech.<span class="vi">Khi đề nhắc “without training” (không huấn luyện) hoặc “today” (cần ngay hôm nay), đáp án là Phrase List chứ không phải Custom Speech.</span></li>
<li>Batch transcription does not give its result in the same call. It is asynchronous.<span class="vi">Batch Transcription không trả kết quả ngay trong cùng một lời gọi HTTP vì nó chạy bất đồng bộ (asynchronous).</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-q25">d4-q25</a> · <a href="practice.html#Q-d4-q26">d4-q26</a> · <a href="practice.html#Q-d4-n3">d4-n3</a> · <a href="{AS}speech-service/overview" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Speech<span class="vi">Bài 5 · Giọng nói (Speech)</span></div>
<h2>Text to speech and SSML<span class="vi">Chuyển văn bản thành giọng nói (Text-to-Speech) và SSML</span></h2>
<p><b>The problem.</b> A computer voice reading plain text may speak too fast, skip pauses or say a word wrongly. You need a way to control how the text is spoken. That is what SSML does. SSML is text with tags, so the same input always gives the same speech.<span class="vi"><b>Bài toán.</b> Giọng đọc máy tính khi đọc văn bản thuần có thể nói quá nhanh, bỏ qua chỗ ngắt nghỉ hoặc phát âm sai từ. Bạn cần cách kiểm soát chi tiết cách văn bản được đọc lên — đó chính là công dụng của SSML. Vì SSML là văn bản gắn thẻ đánh dấu nên cùng một đầu vào sẽ luôn tạo ra giọng đọc nhất quán.</span></p>
""" + flow(
        node("1. Pick a neural voice<span class='vi'>1. Chọn giọng đọc neural voice</span>", "Set <span class='k'>speech_synthesis_voice_name</span>, for example en-GB-SoniaNeural.<span class='vi'>Thiết lập <span class='k'>speech_synthesis_voice_name</span>, ví dụ en-GB-SoniaNeural.</span>"),
        node("2. Choose the call<span class='vi'>2. Chọn hàm gọi phù hợp</span>", "Plain text uses <span class='k'>speak_text_async</span>. SSML markup uses <span class='k'>speak_ssml_async</span>.<span class='vi'>Văn bản thuần dùng <span class='k'>speak_text_async</span>. Văn bản đánh dấu SSML dùng <span class='k'>speak_ssml_async</span>.</span>", "check"),
        node("3. Set the output format<span class='vi'>3. Chọn định dạng âm thanh đầu ra</span>", "Pick the audio format that suits your channel.<span class='vi'>Chọn định dạng âm thanh phù hợp với kênh phát của bạn.</span>"),
    ) + """
<div class="tbl"><table><thead><tr><th>SSML tag<span class="vi">Thẻ SSML</span></th><th>What it controls<span class="vi">Điều khiển yếu tố nào</span></th></tr></thead><tbody>
<tr><td>&lt;prosody rate pitch&gt;<span class="vi">Thẻ &lt;prosody rate pitch&gt;</span></td><td>How fast and how high the voice speaks. For example, <span class="k">rate="-20%"</span> speaks more slowly.<span class="vi">Tốc độ nói nhanh/chậm và cao độ giọng. Ví dụ, <span class="k">rate="-20%"</span> giúp đọc chậm lại.</span></td></tr>
<tr><td>&lt;break time&gt;<span class="vi">Thẻ &lt;break time&gt;</span></td><td>A pause of a length you choose.<span class="vi">Chèn khoảng ngắt nghỉ với thời lượng do bạn chỉ định.</span></td></tr>
<tr><td>&lt;phoneme&gt;<span class="vi">Thẻ &lt;phoneme&gt;</span></td><td>The exact pronunciation of a word.<span class="vi">Quy định cách phát âm chính xác cho một từ.</span></td></tr>
<tr><td>&lt;say-as&gt;<span class="vi">Thẻ &lt;say-as&gt;</span></td><td>How to read a value, such as a number, a date or a spelled-out word.<span class="vi">Cách đọc một giá trị cụ thể như con số, ngày tháng hoặc đánh vần từng chữ cái.</span></td></tr>
</tbody></table></div>
<ul>
<li>Custom voice is your own brand voice. It is limited access, so approval is needed.<span class="vi">Custom Neural Voice là giọng nói thương hiệu riêng của bạn; đây là tính năng limited access nên cần được phê duyệt trước.</span></li>
<li>Speech translation, which listens in one language and gives text in another, uses a <span class="k">TranslationRecognizer</span>. You choose each target with <span class="k">add_target_language</span>.<span class="vi">Dịch giọng nói (Speech translation — nghe một ngôn ngữ và xuất văn bản sang ngôn ngữ khác) sử dụng <span class="k">TranslationRecognizer</span> và chọn từng ngôn ngữ đích qua <span class="k">add_target_language</span>.</span></li>
</ul>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Complete the code to speak a reply slowly with a chosen neural voice." The tag is <span class="k">prosody</span> with a <span class="k">rate</span>, and the call is <span class="k">speak_ssml_async</span>.<span class="vi">“Hoàn thiện đoạn mã để đọc chậm một câu trả lời bằng giọng neural voice đã chọn.” → Thẻ là <span class="k">prosody</span> kèm thuộc tính <span class="k">rate</span>, và phương thức gọi là <span class="k">speak_ssml_async</span>.</span></li>
<li>"Does speak_ssml_async let you change speaking rate?" Yes, with the prosody tag.<span class="vi">“<span class="k">speak_ssml_async</span> có cho phép chỉnh tốc độ nói không?” → Có, thông qua thẻ <span class="k">prosody</span>.</span></li>
<li>"Does custom voice need approval?" Yes, because it is a limited access feature.<span class="vi">“Custom Neural Voice có cần phê duyệt không?” → Có, vì đây là tính năng limited access.</span></li>
<li>"Does batch transcription return its results in the same HTTP call?" No. It is asynchronous.<span class="vi">“Batch Transcription có trả kết quả trong cùng lời gọi HTTP không?” → Không, nó hoạt động bất đồng bộ.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li>If you send SSML to <span class="k">speak_text_async</span>, the voice reads the tags out loud as text. Use <span class="k">speak_ssml_async</span>.<span class="vi">Nếu gửi chuỗi SSML vào <span class="k">speak_text_async</span>, giọng đọc sẽ đọc to luôn các thẻ markup như văn bản thường; phải dùng <span class="k">speak_ssml_async</span>.</span></li>
<li>Custom voice changes the output voice. It does not change recognition.<span class="vi">Custom Neural Voice chỉ thay đổi giọng nói đầu ra, không ảnh hưởng đến nhận dạng giọng nói.</span></li>
<li>Content filters do not apply to audio models such as gpt-realtime.<span class="vi">Bộ lọc nội dung (content filters) không áp dụng cho các mô hình âm thanh như <span class="k">gpt-realtime</span>.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-c2">d4-c2</a> · <a href="practice.html#Q-d4-y2">d4-y2</a> · <a href="{AS}speech-service/speech-synthesis-markup" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Speech<span class="vi">Bài 6 · Giọng nói (Speech)</span></div>
<h2>Voice agents with Voice Live<span class="vi">Tác tử giọng nói (Voice agents) với Voice Live</span></h2>
<p><b>The problem.</b> A voice agent that talks with customers on the phone has to do several jobs at once. It must listen, work out when the person has finished, ask a model for an answer, speak it, and stop talking if the person interrupts. You can join separate services for each job, but then you have more parts to connect and more delay. Voice Live is one managed service that runs this whole spoken loop.<span class="vi"><b>Bài toán.</b> Một voice agent trò chuyện điện thoại với khách hàng phải làm đồng thời nhiều việc: lắng nghe, nhận biết khi nào khách nói xong, hỏi mô hình lấy câu trả lời, đọc thành tiếng và dừng ngay nếu khách ngắt lời. Bạn có thể tự ghép nhiều dịch vụ rời rạc cho từng khâu, nhưng sẽ phải nối nhiều thành phần hơn và độ trễ cao hơn. Voice Live là một dịch vụ quản lý trọn gói vận hành toàn bộ vòng lặp hội thoại giọng nói đó.</span></p>
<div class="box"><h4>Two ways to build it<span class="vi">Hai cách xây dựng</span></h4>
""" + flow(
        node("Chain separate services<span class='vi'>Ghép nối các dịch vụ riêng lẻ</span>", "Continuous recognition, then a model deployment, then neural text to speech. It works, but it is three services to connect.<span class='vi'>Continuous recognition → model deployment → neural Text-to-Speech. Cách này chạy được nhưng phải tự kết nối ba dịch vụ khác nhau.</span>", "n4"),
        node("Voice Live<span class='vi'>Voice Live</span>", "One service for listening, turn-taking and speaking. It is the answer when the question asks for the fewest parts and low latency.<span class='vi'>Một dịch vụ duy nhất lo lắng nghe, nhận diện lượt nói và phản hồi bằng giọng nói. Đây là đáp án chuẩn khi đề yêu cầu ít thành phần nhất và độ trễ thấp.</span>", "n3"),
    ) + """</div>
""" + flow(
        node("1. Open a session<span class='vi'>1. Mở phiên làm việc</span>", "Voice Live uses a WebSocket connection.<span class='vi'>Voice Live sử dụng kết nối WebSocket.</span>"),
        node("2. Choose model and voice<span class='vi'>2. Chọn mô hình và giọng đọc</span>", "Pick the model and the voice.<span class='vi'>Chọn mô hình ngôn ngữ/âm thanh và giọng đọc mong muốn.</span>"),
        node("3. Stream audio both ways<span class='vi'>3. Truyền luồng âm thanh hai chiều</span>", "Audio goes in and out together. It handles interruptions.<span class='vi'>Âm thanh đi vào và đi ra song song theo thời gian thực, hỗ trợ xử lý ngắt lời tự nhiên.</span>", "n3"),
    ) + """
<div class="box"><h4>What Voice Live provides<span class="vi">Voice Live cung cấp những gì</span></h4><ul>
<li>Noise suppression and echo cancellation.<span class="vi">Khử nhiễu (noise suppression) và triệt tiếng vọng (echo cancellation).</span></li>
<li>Semantic turn detection, which works out from the meaning of what is said when the person has finished their turn.<span class="vi">Phát hiện lượt nói theo ngữ nghĩa (semantic turn detection), dựa vào ý nghĩa câu nói để biết khi nào người dùng đã nói xong lượt của họ.</span></li>
<li>Avatars and telephony integrations.<span class="vi">Hỗ trợ avatar và tích hợp hệ thống tổng đài điện thoại (telephony).</span></li>
<li><span class="k">gpt-realtime</span> is generally available.<span class="vi"><span class="k">gpt-realtime</span> đã đạt trạng thái phát hành chính thức (GA).</span></li>
<li>Content filters do not apply to audio models.<span class="vi">Bộ lọc nội dung (content filters) không áp dụng cho các mô hình âm thanh.</span></li>
</ul></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"A bank's voice agent must talk on the phone with low latency, allow interruptions and use a formal register. Use the fewest services. Does Voice Live with telephony integration, with the register set in the agent's instructions, meet the goal?" Yes. Interruptions, low latency and phone calls are covered, and register is set in the instructions.<span class="vi">“Voice agent của ngân hàng cần trò chuyện qua điện thoại với độ trễ thấp, cho phép ngắt lời và dùng văn phong trang trọng với ít dịch vụ nhất. Dùng Voice Live tích hợp telephony và quy định văn phong trong hướng dẫn (instructions) của agent có đạt mục tiêu không?” → Có. Ngắt lời, độ trễ thấp và gọi điện đều được đáp ứng, còn văn phong được kiểm soát qua instructions.</span></li>
<li>"Does chaining continuous recognition, a model and neural text to speech meet the goal?" No. It works, but it uses three services, not the fewest.<span class="vi">“Ghép nối continuous recognition, một mô hình và neural Text-to-Speech có đạt mục tiêu không?” → Không. Cách này hoạt động nhưng cần tới ba dịch vụ, không thỏa mãn yêu cầu ít dịch vụ nhất.</span></li>
<li>"Does batch transcription of recorded calls with a text message reply meet the goal?" No. Batch is offline, and the goal is a live conversation.<span class="vi">“Dùng Batch Transcription cho cuộc gọi ghi âm rồi nhắn tin trả lời có đạt mục tiêu không?” → Không. Batch là xử lý ngoại tuyến (offline), trong khi mục tiêu là hội thoại trực tiếp.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi sai cần tránh</span></h4><ul>
<li>Chaining three services is the tempting runner-up when the question says low latency and fewest parts.<span class="vi">Ghép nối ba dịch vụ là phương án gây nhiễu sát nút nhất khi đề yêu cầu độ trễ thấp và ít thành phần nhất.</span></li>
<li>Working is not the same as meeting the goal. Check the goal for "fewest services".<span class="vi">“Chạy được” không đồng nghĩa với “đạt mục tiêu” — hãy đọc kỹ điều kiện “fewest services” (ít dịch vụ nhất) trong đề bài.</span></li>
<li>Do not expect content filters to apply to audio models.<span class="vi">Đừng kỳ vọng bộ lọc nội dung (content filters) sẽ tự động áp dụng cho các mô hình âm thanh.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d4-s1">d4-s1</a> · <a href="practice.html#Q-d4-s2">d4-s2</a> · <a href="practice.html#Q-d4-s3">d4-s3</a> · <a href="{AS}speech-service/voice-live" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập: bấm các mã câu hỏi và liên kết Microsoft Learn ở trên.</span></p>
</section>
""".replace("{L}", L).replace("{AS}", AS)
    return glossary
