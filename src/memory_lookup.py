"""One page: what to hold in your head for AI-103, and what you can look up on Microsoft Learn during the exam.
Open-book rules are from Microsoft Learn, 'Exam duration and exam experience'."""
from d1_plain import node, flow

SRC = "https://learn.microsoft.com/credentials/support/exam-duration-exam-experience#accessing-microsoft-learn-during-your-certification-exam"


def body():
    decision = flow(
        node(
            '1. Read the question<span class="vi">1. Đọc câu hỏi</span>',
            'Work out what it is asking you to choose.<span class="vi">Xác định xem câu hỏi đang yêu cầu bạn chọn điều gì.</span>',
        ),
        node(
            '2. Is it a decision or a detail?<span class="vi">2. Đây là quyết định hay chi tiết?</span>',
            'Decision: which service, role, option or approach fits this situation. Detail: an exact name, value, limit, date or syntax.<span class="vi">Quyết định: dịch vụ, role, tùy chọn hay cách tiếp cận nào phù hợp với tình huống này. Chi tiết: tên chính xác, giá trị, giới hạn, ngày tháng hoặc cú pháp.</span>',
            "check",
        ),
        node(
            '3a. Decision<span class="vi">3a. Quyết định</span>',
            'Answer from memory. If you do not know the answer, you will not know what to search for.<span class="vi">Trả lời bằng trí nhớ. Nếu bạn không biết đáp án, bạn cũng sẽ không biết cần tìm kiếm từ khóa gì.</span>',
        ),
        node(
            '3b. Detail<span class="vi">3b. Chi tiết</span>',
            'Look it up on Microsoft Learn, but only if you know which page holds it.<span class="vi">Tra cứu trên Microsoft Learn, nhưng chỉ khi bạn biết trang nào chứa thông tin đó.</span>',
        ),
    )
    return f'''<div class="eyebrow"><b>Exam strategy</b>Remember or look up<span class="vi">Chiến lược làm bài thi · Ghi nhớ hay tra cứu</span></div>
<h1>What to <span>remember</span>, what to look up<span class="vi">Điều gì cần ghi nhớ, điều gì có thể tra cứu</span></h1>
<p class="lede">Microsoft Learn is open during the exam, but opening it costs time. <em>This page separates what must be in your head from what you can safely look up.</em><span class="vi">Bạn được mở Microsoft Learn trong lúc thi, nhưng việc tra cứu sẽ tốn thời gian. <em>Trang này phân tách rõ những gì bắt buộc phải nằm trong đầu bạn với những gì bạn có thể yên tâm tra cứu.</em></span></p>

<section class="plain">
<h2>How the open-book part works<span class="vi">Cơ chế tra cứu tài liệu mở (open-book) hoạt động như thế nào</span></h2>
<div class="tbl"><table><thead><tr><th>Rule<span class="vi">Quy định</span></th><th>What Microsoft says<span class="vi">Quy định từ Microsoft</span></th></tr></thead><tbody>
<tr><td><b>What you can open</b><span class="vi">Những gì bạn có thể mở</span></td><td>Everything on learn.microsoft.com, except Q&amp;A, Practice Assessments and your profile. Other websites, including GitHub, are blocked.<span class="vi">Mọi nội dung trên learn.microsoft.com, ngoại trừ Q&amp;A, Practice Assessments và hồ sơ cá nhân (profile) của bạn. Các trang web khác, bao gồm cả GitHub, đều bị chặn.</span></td></tr>
<tr><td><b>How you open it</b><span class="vi">Cách mở tài liệu</span></td><td>Select the Microsoft Learn button on the left of the exam screen. It opens beside the question, and you can open several tabs.<span class="vi">Chọn nút Microsoft Learn ở phía bên trái màn hình thi. Tài liệu sẽ mở ngay bên cạnh câu hỏi và bạn có thể mở nhiều tab cùng lúc.</span></td></tr>
<tr><td><b>The clock</b><span class="vi">Đồng hồ tính giờ</span></td><td>The timer keeps running while you read. No extra time is added.<span class="vi">Đồng hồ đếm ngược vẫn tiếp tục chạy trong lúc bạn đọc tài liệu. Bạn không được cộng thêm thời gian.</span></td></tr>
<tr><td><b>Searching</b><span class="vi">Tìm kiếm trên trang</span></td><td>Ctrl+F on Windows or Command+F on a Mac finds text on the Learn page you have open. It does not search the exam window.<span class="vi">Phím Ctrl+F trên Windows hoặc Command+F trên Mac dùng để tìm văn bản trên trang Microsoft Learn bạn đang mở. Phím này không tìm kiếm trong cửa sổ đề thi.</span></td></tr>
<tr><td><b>Intended use</b><span class="vi">Mục đích sử dụng</span></td><td>For questions where you may need to look something up. Microsoft says it is not meant for every question, and that you cannot finish the exam if you try, by design.<span class="vi">Dành cho những câu hỏi mà bạn có thể cần tra cứu một thông tin cụ thể. Microsoft nêu rõ tính năng này không dành cho mọi câu hỏi, và đề thi được thiết kế sao cho bạn sẽ không thể làm kịp bài nếu cố tra cứu tất cả.</span></td></tr>
<tr><td><b>Length</b><span class="vi">Thời lượng &amp; số câu hỏi</span></td><td>Most exams have 40 to 60 questions. A role-based exam without labs gives 100 minutes. One that may have labs gives 120.<span class="vi">Hầu hết các kỳ thi có từ 40 đến 60 câu hỏi. Bài thi theo vai trò (role-based) không có bài lab kéo dài 100 phút. Bài thi có thể có lab kéo dài 120 phút.</span></td></tr>
</tbody></table></div>
<p class="note">Source: <a href="{SRC}" target="_blank" rel="noopener">Microsoft Learn, exam duration and exam experience</a>. The AI-103 pass mark is 700 out of 1000.<span class="vi">Nguồn: Microsoft Learn, thời lượng thi và trải nghiệm thi (exam duration and exam experience). Điểm đậu kỳ thi AI-103 là 700 trên 1000.</span></p>
<div class="box"><h4>What this means for your time<span class="vi">Điều này có ý nghĩa gì với quỹ thời gian của bạn</span></h4><ul>
<li>With about 50 questions in 100 minutes, you have roughly two minutes per question, and case studies take longer.<span class="vi">Với khoảng 50 câu hỏi trong 100 phút, bạn chỉ có xấp xỉ 2 phút cho mỗi câu, và các phần case study còn tốn nhiều thời gian hơn.</span></li>
<li>A lookup that takes two minutes uses a whole question's time. Plan for only a few lookups in the entire exam.<span class="vi">Một lần tra cứu mất 2 phút là đã dùng hết quỹ thời gian của cả một câu hỏi. Hãy dự trù chỉ tra cứu vài lần trong suốt cả bài thi.</span></li>
<li>Look things up only for questions where you know the area and are missing one detail.<span class="vi">Chỉ nên tra cứu ở những câu hỏi mà bạn đã nắm rõ mảng kiến thức đó và chỉ còn thiếu đúng một chi tiết nhỏ.</span></li>
</ul></div>
</section>

<section class="plain">
<h2>The test to use on every question<span class="vi">Phép thử áp dụng cho mọi câu hỏi</span></h2>
{decision}
<div class="tbl"><table><thead><tr><th>Remember (in your head)<span class="vi">Ghi nhớ (trong đầu)</span></th><th>Look up (on Learn)<span class="vi">Tra cứu (trên Microsoft Learn)</span></th></tr></thead><tbody>
<tr><td>Which service solves which problem<span class="vi">Dịch vụ nào giải quyết bài toán nào</span></td><td>The exact name of a setting, parameter or field<span class="vi">Tên chính xác của một thiết lập, tham số (parameter) hoặc trường dữ liệu (field)</span></td></tr>
<tr><td>How the pieces connect and what each one is for<span class="vi">Các thành phần kết nối với nhau như thế nào và vai trò của từng thành phần</span></td><td>Lists and catalogues, such as every evaluator or every role<span class="vi">Các danh sách và danh mục đầy đủ, chẳng hạn toàn bộ danh sách evaluator hoặc toàn bộ role</span></td></tr>
<tr><td>Which of two look-alike options to pick, and why<span class="vi">Nên chọn tùy chọn nào giữa hai phương án na ná nhau, và vì sao</span></td><td>Numbers: limits, quotas, prices, thresholds, defaults you have not memorised<span class="vi">Các con số: giới hạn (limits), hạn mức (quotas), giá cả, ngưỡng (thresholds), giá trị mặc định chưa thuộc lòng</span></td></tr>
<tr><td>What is provided by Azure and what you build<span class="vi">Phần nào do Azure cung cấp sẵn và phần nào bạn tự xây dựng</span></td><td>Whether a feature is generally available or in preview<span class="vi">Một tính năng đang ở trạng thái phát hành chính thức (GA) hay đang thử nghiệm (preview)</span></td></tr>
<tr><td>The order of steps in a process<span class="vi">Thứ tự các bước trong một quy trình</span></td><td>Dates, such as retirements<span class="vi">Các mốc ngày tháng, chẳng hạn ngày ngừng hỗ trợ (retirement)</span></td></tr>
<tr><td>The security model: who needs which permission, and where<span class="vi">Mô hình bảo mật: ai cần quyền nào và gán ở phạm vi (scope) nào</span></td><td>Code syntax, SDK method names and API versions<span class="vi">Cú pháp mã nguồn, tên phương thức SDK và phiên bản API (API versions)</span></td></tr>
</tbody></table></div>
<p class="note">If you look up the same fact in three different practice questions, move it to the left column and learn it.<span class="vi">Nếu bạn phải tra cứu cùng một kiến thức trong ba câu hỏi luyện tập khác nhau, hãy chuyển nó sang cột bên trái và học thuộc.</span></p>
</section>

<section class="plain">
<h2>Domain by domain<span class="vi">Chi tiết theo từng Domain</span></h2>
<p>These lists are based on the lessons on this site. The exam may still ask you for a detail listed under look up. The point is that you can find those details, but you cannot find the decisions.<span class="vi">Các danh sách dưới đây được tổng hợp từ những bài học trên trang này. Đề thi vẫn có thể hỏi những chi tiết nằm ở cột Tra cứu. Điểm mấu chốt là bạn có thể tìm ra các chi tiết đó trên tài liệu, nhưng bạn không thể tra ra cách ra quyết định.</span></p>

<div class="tbl"><table><thead><tr><th>Domain<span class="vi">Miền kiến thức</span></th><th>Remember<span class="vi">Cần ghi nhớ</span></th><th>Look up<span class="vi">Có thể tra cứu</span></th></tr></thead><tbody>
<tr><td><b>1. Plan and manage</b><br>25–30%<span class="vi">1. Lập kế hoạch và quản lý (25–30%)</span></td><td><ul class="svc">
<li>The five Foundry roles and what each can do. Owner and Contributor cannot build.<span class="vi">Năm Foundry role và quyền hạn của từng role. Owner và Contributor không thể xây dựng (build) AI/agent.</span></li>
<li>Two checks on every request: the caller's role, then the project's managed identity on each service it uses<span class="vi">Hai bước kiểm tra trên mọi yêu cầu: role của người/ứng dụng gọi, sau đó là Managed Identity của project đối với từng dịch vụ mà nó sử dụng.</span></li>
<li>Keys give full access with no role checks. Agents and evaluations need Entra ID.<span class="vi">API key cấp toàn quyền mà không kiểm tra role. Agent và evaluation bắt buộc phải dùng Entra ID.</span></li>
<li>Evaluator, guardrail, red team and tracing: measure, block, attack, record<span class="vi">Evaluator, guardrail, red team và tracing: đo lường, chặn, tấn công kiểm thử, ghi nhận vết thực thi.</span></li>
<li>Azure provides built-in evaluators and guardrail detectors. You pick and configure them. Custom ones are optional.<span class="vi">Azure cung cấp sẵn built-in evaluator và guardrail detector. Bạn chọn và cấu hình chúng; bản tùy chỉnh (custom) chỉ là tùy chọn.</span></li>
<li>A guardrail is a collection of controls. The four intervention points. An agent's guardrail overrides its model's.<span class="vi">Guardrail là một tập hợp các cơ chế kiểm soát (controls). Nắm bốn điểm can thiệp (intervention points). Guardrail của agent sẽ ghi đè guardrail của model.</span></li>
<li>The evaluator families and the look-alike pairs: Groundedness and Groundedness Pro, Task Adherence and Task Completion, Tool Selection, Input Accuracy and Output Utilization<span class="vi">Các nhóm evaluator và những cặp dễ nhầm lẫn: Groundedness và Groundedness Pro; Task Adherence và Task Completion; Tool Selection, Input Accuracy và Output Utilization.</span></li>
<li>What a 429 error means: wait and retry, then check the quota<span class="vi">Ý nghĩa của lỗi HTTP 429: chờ và thử lại (retry), sau đó kiểm tra hạn mức (quota).</span></li></ul></td>
<td><ul class="svc">
<li>The full list of roles and their IDs<span class="vi">Danh sách đầy đủ các role và ID của chúng</span></li>
<li>The full evaluator catalogue, and which evaluators are preview<span class="vi">Danh mục đầy đủ các evaluator và evaluator nào đang ở trạng thái preview</span></li>
<li>The fields each evaluator needs<span class="vi">Các trường dữ liệu (fields) mà từng evaluator yêu cầu</span></li>
<li>The default guardrail settings table<span class="vi">Bảng cấu hình guardrail mặc định</span></li>
<li>Which tools support moderation at tool-call points<span class="vi">Công cụ (tool) nào hỗ trợ kiểm duyệt tại các điểm gọi công cụ (tool-call points)</span></li>
<li>Quota numbers, pricing and the token audience address<span class="vi">Các con số quota, biểu giá và địa chỉ token audience</span></li></ul></td></tr>
<tr><td><b>2. Generative AI and agents</b><br>30–35%<span class="vi">2. Generative AI và agent (30–35%)</span></td><td><ul class="svc">
<li>The steps of retrieval-augmented generation<span class="vi">Các bước của quy trình RAG (retrieval-augmented generation)</span></li>
<li>Prompt agents compared with hosted agents<span class="vi">So sánh prompt agent với hosted agent</span></li>
<li>How conversations hold state<span class="vi">Cách hội thoại (conversations) lưu giữ trạng thái (state)</span></li>
<li>The kinds of agent tools, and when a tool call needs approval<span class="vi">Các loại agent tool và khi nào một lượt gọi công cụ (tool call) cần được phê duyệt (approval)</span></li>
<li>What multi-agent solutions and workflows are for<span class="vi">Mục đích sử dụng của giải pháp đa tác tử (multi-agent solutions) và workflow</span></li>
<li>What the model router does<span class="vi">Chức năng của model router</span></li>
<li>Reasoning models reject some older parameters. The Responses API uses max_output_tokens.<span class="vi">Các mô hình suy luận (reasoning models) từ chối một số tham số cũ. Responses API sử dụng tham số max_output_tokens.</span></li>
<li>Reflection and self-critique: what they are and why you use them<span class="vi">Reflection và self-critique: chúng là gì và vì sao cần dùng chúng</span></li></ul></td>
<td><ul class="svc">
<li>SDK method and class names<span class="vi">Tên các phương thức (method) và lớp (class) trong SDK</span></li>
<li>API versions<span class="vi">Các phiên bản API (API versions)</span></li>
<li>The exact JSON for a tool definition<span class="vi">Cấu trúc JSON chính xác để định nghĩa một tool</span></li>
<li>Parameter ranges<span class="vi">Khoảng giá trị của các tham số (parameter ranges)</span></li>
<li>Details of preview features<span class="vi">Chi tiết về các tính năng preview</span></li></ul></td></tr>
<tr><td><b>3. Computer vision</b><br>10–15%<span class="vi">3. Thị giác máy tính (10–15%)</span></td><td><ul class="svc">
<li>Generating an image compared with editing one, and what a mask does (inpainting)<span class="vi">So sánh tạo ảnh mới với chỉnh sửa ảnh, và tác dụng của mặt nạ (mask / inpainting)</span></li>
<li>When to use a vision-capable chat model and when to use Content Understanding<span class="vi">Khi nào dùng chat model hỗ trợ thị giác (vision-capable) và khi nào dùng Content Understanding</span></li>
<li>Safety for images, and how hidden text in an image can carry a prompt injection<span class="vi">An toàn nội dung cho hình ảnh và cách văn bản ẩn trong ảnh có thể chứa tấn công prompt injection</span></li>
<li>What content credentials (C2PA) are for<span class="vi">Mục đích của chứng thực nguồn gốc nội dung Content Credentials (C2PA)</span></li></ul></td>
<td><ul class="svc">
<li>Model names and versions<span class="vi">Tên và phiên bản các model</span></li>
<li>Image sizes and file formats<span class="vi">Kích thước ảnh và các định dạng tệp hỗ trợ</span></li>
<li>The list of retired or restricted services<span class="vi">Danh sách các dịch vụ đã ngừng hỗ trợ (retired) hoặc bị giới hạn quyền truy cập (restricted)</span></li>
<li>Analyzer names and identifiers<span class="vi">Tên và mã định danh (identifier) của các analyzer</span></li></ul></td></tr>
<tr><td><b>4. Text analysis</b><br>10–15%<span class="vi">4. Phân tích văn bản (10–15%)</span></td><td><ul class="svc">
<li>When to use structured outputs from a model and when to use Azure Language<span class="vi">Khi nào dùng structured outputs từ mô hình ngôn ngữ và khi nào dùng Azure Language</span></li>
<li>Which Azure Language features are still core and which are retired<span class="vi">Tính năng nào của Azure Language vẫn là cốt lõi và tính năng nào đã ngừng hỗ trợ (retired)</span></li>
<li>Neural machine translation compared with LLM translation<span class="vi">So sánh dịch máy nơ-ron (neural machine translation) với dịch bằng LLM</span></li>
<li>Synchronous compared with batch document translation<span class="vi">So sánh dịch tài liệu đồng bộ (synchronous) với dịch theo lô (batch document translation)</span></li>
<li>Choosing a speech-to-text mode, and phrase lists compared with custom speech<span class="vi">Cách chọn chế độ speech-to-text, và so sánh phrase lists với Custom Speech</span></li>
<li>Voice Live compared with chaining speech services yourself<span class="vi">So sánh Voice Live với việc tự nối chuỗi các dịch vụ giọng nói (speech services)</span></li></ul></td>
<td><ul class="svc">
<li>Retirement dates<span class="vi">Ngày ngừng hỗ trợ (retirement dates)</span></li>
<li>Supported languages and voices<span class="vi">Các ngôn ngữ và giọng đọc được hỗ trợ</span></li>
<li>SSML tags<span class="vi">Các thẻ SSML</span></li>
<li>Limits and pricing<span class="vi">Giới hạn và biểu giá</span></li></ul></td></tr>
<tr><td><b>5. Information extraction</b><br>10–15%<span class="vi">5. Trích xuất thông tin (10–15%)</span></td><td><ul class="svc">
<li>The order of the indexing pipeline, from data source to index<span class="vi">Thứ tự của quy trình lập chỉ mục (indexing pipeline), từ nguồn dữ liệu (data source) đến chỉ mục (index)</span></li>
<li>The four query types and when each fits<span class="vi">Bốn loại truy vấn (query types) và trường hợp phù hợp cho từng loại</span></li>
<li>What integrated vectorization does<span class="vi">Chức năng của tích hợp vector hóa (integrated vectorization)</span></li>
<li>Knowledge bases and Foundry IQ for agents<span class="vi">Knowledge bases và Foundry IQ dành cho agent</span></li>
<li>Which roles the project identity needs on Search<span class="vi">Những role nào mà danh tính dự án (project identity) cần có trên Azure AI Search</span></li>
<li>Content Understanding compared with Document Intelligence<span class="vi">So sánh Content Understanding với Document Intelligence</span></li></ul></td>
<td><ul class="svc">
<li>Field attribute syntax<span class="vi">Cú pháp các thuộc tính trường (field attributes)</span></li>
<li>Skill names<span class="vi">Tên các skill (trong skillset)</span></li>
<li>Limits for each search tier<span class="vi">Giới hạn của từng gói dịch vụ Azure AI Search (search tier)</span></li>
<li>API versions<span class="vi">Các phiên bản API (API versions)</span></li>
<li>Analyzer identifiers and supported file types<span class="vi">Mã định danh analyzer và các loại tệp được hỗ trợ</span></li></ul></td></tr>
</tbody></table></div>
</section>

<section class="plain">
<h2>Pages worth knowing how to find<span class="vi">Những trang tài liệu nên biết cách tìm</span></h2>
<p>In the exam you cannot use bookmarks, so know these page titles. Use Ctrl+F or Command+F on the page to jump to the row you need.<span class="vi">Trong phòng thi bạn không thể dùng bookmark, vì vậy hãy nhớ tiêu đề các trang này. Dùng Ctrl+F hoặc Command+F trên trang để nhảy ngay đến dòng thông tin cần thiết.</span></p>
<div class="tbl"><table><thead><tr><th>You need<span class="vi">Khi bạn cần</span></th><th>Open the Learn page titled<span class="vi">Mở trang Microsoft Learn có tiêu đề</span></th></tr></thead><tbody>
<tr><td>Every built-in evaluator and what it measures<span class="vi">Toàn bộ built-in evaluator và chỉ số mà từng loại đo lường</span></td><td>Built-in evaluators reference<span class="vi">Tài liệu tham chiếu các built-in evaluator</span></td></tr>
<tr><td>Custom evaluator types<span class="vi">Các loại custom evaluator</span></td><td>Custom evaluators (preview)<span class="vi">Evaluator tùy chỉnh (preview)</span></td></tr>
<tr><td>The four intervention points and default or override rules<span class="vi">Bốn điểm can thiệp và quy tắc mặc định hoặc ghi đè</span></td><td>Guardrails and controls overview in Microsoft Foundry<span class="vi">Tổng quan về guardrail và kiểm soát trong Microsoft Foundry</span></td></tr>
<tr><td>Which tools support tool-call controls<span class="vi">Công cụ nào hỗ trợ kiểm soát ở bước gọi công cụ (tool-call controls)</span></td><td>Intervention points<span class="vi">Các điểm can thiệp (Intervention points)</span></td></tr>
<tr><td>Default guardrail settings and severity levels<span class="vi">Thiết lập guardrail mặc định và các mức độ nghiêm trọng (severity levels)</span></td><td>Default Guardrail policies for Microsoft Foundry<span class="vi">Các chính sách guardrail mặc định cho Microsoft Foundry</span></td></tr>
<tr><td>How to configure Prompt Shields<span class="vi">Cách cấu hình Prompt Shields</span></td><td>Prompt Shields in Microsoft Foundry<span class="vi">Prompt Shields trong Microsoft Foundry</span></td></tr>
<tr><td>The roles and what each can do<span class="vi">Các role và quyền hạn của từng role</span></td><td>Role-based access control for Microsoft Foundry<span class="vi">Kiểm soát truy cập dựa trên vai trò (RBAC) cho Microsoft Foundry</span></td></tr>
</tbody></table></div>
<p class="note">Each lesson on this site ends with a Microsoft Learn link for its topic. Those are the pages the facts came from.<span class="vi">Mỗi bài học trên trang này đều kết thúc bằng một liên kết Microsoft Learn tương ứng với chủ đề đó. Tất cả kiến thức đều được trích dẫn từ các trang đó.</span></p>
</section>

<section class="plain">
<h2>How to practise this<span class="vi">Cách luyện tập chiến lược này</span></h2>
<ol>
<li>Take Mock exam 1 and Mock exam 2 with Microsoft Learn open in another window, and allow yourself at most five lookups.<span class="vi">Làm bài thi thử Mock exam 1 và Mock exam 2 với cửa sổ Microsoft Learn mở bên cạnh, và chỉ cho phép bản thân tra cứu tối đa năm lần.</span></li>
<li>Mark every question where you opened Learn. After the mock, sort each one into "decision" or "detail".<span class="vi">Đánh dấu mọi câu hỏi mà bạn đã phải mở Microsoft Learn. Sau khi làm xong bài thi thử, phân loại từng câu vào nhóm "quyết định" (decision) hoặc "chi tiết" (detail).</span></li>
<li>Every decision goes onto your remember list and gets re-read the next day. Details can stay as lookups.<span class="vi">Mọi câu thuộc nhóm quyết định cần được đưa vào danh sách phải ghi nhớ và đọc lại vào ngày hôm sau. Những câu thuộc nhóm chi tiết có thể để lại làm nội dung tra cứu.</span></li>
<li>Try the free official practice assessment at aka.ms/AI103-PA, and the exam sandbox at aka.ms/examdemo to get used to the screen.<span class="vi">Thử làm bài đánh giá luyện tập chính thức miễn phí tại aka.ms/AI103-PA và trải nghiệm giao diện thi mẫu tại aka.ms/examdemo để làm quen với màn hình thi.</span></li>
</ol>
</section>'''
