"""Plain-language lessons for Domain 2 (implement generative AI and agentic solutions).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from lessons_d2.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"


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
    s = """
<section class="plain" id="plain-words-d2">
<div class="eyebrow"><b>Start here</b>Domain 2, in plain words<span class="vi">Bắt đầu tại đây · Miền kiến thức 2, diễn giải dễ hiểu</span></div>
<h2>Read these lessons first<span class="vi">Đọc các bài học này trước</span></h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em><span class="vi">Các thẻ ghi chú ở phía dưới được viết ngắn gọn để ôn tập và mặc định bạn đã nắm rõ các thuật ngữ. Những bài học này giải thích cùng nội dung đó theo từng bước, kèm sơ đồ minh họa. <em>Hãy đọc theo thứ tự, sau đó làm bài trong ngân hàng câu hỏi luyện tập.</em></span></p>
<div class="frame"><b>How each lesson is built.</b> It starts with the problem the feature solves, defines the words, shows a picture, then lists what the exam asks and the mistakes that cost marks.<span class="vi"><b>Cách xây dựng mỗi bài học.</b> Bài học bắt đầu từ vấn đề mà tính năng cần giải quyết, giải thích thuật ngữ, minh họa bằng sơ đồ, sau đó liệt kê những điểm đề thi hay hỏi và các lỗi dễ làm mất điểm.</span></div>

<div class="box"><h4>Words used in this domain<span class="vi">Thuật ngữ dùng trong miền kiến thức này</span></h4>
<dl class="gloss">
<dt>Model<span class="vi">Mô hình</span></dt><dd>The AI program that reads text (or images) and writes an answer.<span class="vi">Chương trình AI đọc văn bản (hoặc hình ảnh) và tạo ra câu trả lời.</span></dd>
<dt>Deployment<span class="vi">Bản triển khai (Deployment)</span></dt><dd>A running copy of a model that you create in your Foundry resource and give a name. Your code calls the deployment by that name.<span class="vi">Một bản sao đang chạy của mô hình mà bạn tạo trong tài nguyên Foundry và đặt tên cho nó. Mã nguồn của bạn sẽ gọi bản triển khai bằng chính tên đó.</span></dd>
<dt>Project endpoint<span class="vi">Điểm cuối dự án (Project endpoint)</span></dt><dd>The web address of one Foundry project. Your code connects to it.<span class="vi">Địa chỉ web của một dự án Microsoft Foundry. Mã nguồn của bạn kết nối trực tiếp tới địa chỉ này.</span></dd>
<dt>Entra ID<span class="vi">Hệ thống định danh Entra ID</span></dt><dd>Microsoft's sign-in system. Code that uses it proves who it is with a temporary token instead of a stored secret key.<span class="vi">Hệ thống đăng nhập của Microsoft. Mã nguồn sử dụng Entra ID để chứng minh danh tính bằng mã thông báo tạm thời (token) thay vì lưu trữ khóa bí mật (secret key).</span></dd>
<dt>Responses API<span class="vi">Giao diện Responses API</span></dt><dd>The call your code makes to ask a model or an agent for an answer.<span class="vi">Lệnh gọi API mà mã nguồn của bạn thực hiện để yêu cầu một mô hình hoặc một agent trả lời.</span></dd>
<dt>Agent<span class="vi">Tác tử (Agent)</span></dt><dd>A model that has instructions and tools and can decide which steps to take to finish a job.<span class="vi">Một mô hình được gắn hướng dẫn và các công cụ (tools), có khả năng tự quyết định các bước cần làm để hoàn thành một tác vụ.</span></dd>
<dt>Tool<span class="vi">Công cụ (Tool)</span></dt><dd>An action an agent can use, such as searching documents, running code or calling a web service.<span class="vi">Một hành động mà agent có thể sử dụng, chẳng hạn như tìm kiếm tài liệu, chạy mã nguồn hoặc gọi một dịch vụ web.</span></dd>
<dt>Conversation<span class="vi">Cuộc hội thoại (Conversation)</span></dt><dd>A stored record of one chat between a user and an agent. Each model answer inside it is called a response.<span class="vi">Bản ghi được lưu trữ của một phiên trò chuyện giữa người dùng và agent. Mỗi câu trả lời của mô hình bên trong đó được gọi là một response.</span></dd>
<dt>RAG (retrieval-augmented generation)<span class="vi">Tạo sinh tăng cường truy xuất (RAG)</span></dt><dd>First fetch the passages that matter from your own content, then ask the model to answer using only those passages.<span class="vi">Trước tiên truy xuất các đoạn nội dung liên quan từ dữ liệu của riêng bạn, sau đó yêu cầu mô hình chỉ trả lời dựa trên các đoạn đó.</span></dd>
<dt>MCP (Model Context Protocol)<span class="vi">Giao thức ngữ cảnh mô hình (MCP)</span></dt><dd>A standard way for an agent to connect to a server that offers tools.<span class="vi">Một chuẩn kết nối thống nhất giúp agent giao tiếp với máy chủ (server) cung cấp các công cụ.</span></dd>
<dt>Guardrail<span class="vi">Hàng rào bảo vệ (Guardrail)</span></dt><dd>A rule that checks what goes into or out of the AI while the app is running, and can block it.<span class="vi">Quy tắc kiểm tra dữ liệu đầu vào hoặc đầu ra của AI ngay khi ứng dụng đang chạy, và có thể chặn lại nếu vi phạm.</span></dd>
<dt>Evaluator<span class="vi">Bộ đánh giá (Evaluator)</span></dt><dd>A test that reads an AI answer and gives it a score or a pass or fail.<span class="vi">Bài kiểm thử đọc câu trả lời của AI rồi chấm điểm hoặc đánh giá đạt (pass) / không đạt (fail).</span></dd>
<dt>Trace<span class="vi">Dấu vết thực thi (Trace)</span></dt><dd>A record of every step a run took, saved so you can look at it later.<span class="vi">Bản ghi chi tiết mọi bước trong một lần chạy, được lưu lại để bạn kiểm tra và phân tích sau này.</span></dd>
<dt>Preview<span class="vi">Bản xem trước (Preview)</span></dt><dd>A feature that is not yet generally available. When an exam question asks for a fully released feature, a preview feature is the wrong answer.<span class="vi">Tính năng chưa phát hành chính thức rộng rãi (GA). Khi câu hỏi thi yêu cầu tính năng đã phát hành chính thức, mọi lựa chọn đang ở trạng thái preview đều là đáp án sai.</span></dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Build generative applications<span class="vi">Bài 1 · Xây dựng ứng dụng AI tạo sinh</span></div>
<h2>Connecting your code to Foundry and calling a model<span class="vi">Kết nối mã nguồn với Microsoft Foundry và gọi mô hình</span></h2>
<p><b>The problem.</b> Your application needs to ask a model a question. To do that, it must find the right Foundry project, prove who it is, and call a model that someone has deployed. Microsoft wants this done without secret keys wherever possible, because a key gives full access to whoever holds it.<span class="vi"><b>Vấn đề đặt ra.</b> Ứng dụng của bạn cần gửi câu hỏi cho một mô hình. Để làm được điều đó, ứng dụng phải tìm đúng dự án Foundry, xác thực danh tính và gọi một mô hình đã được triển khai. Microsoft khuyến nghị thực hiện việc này không dùng khóa bí mật (secret keys) bất cứ khi nào có thể, vì bất kỳ ai nắm giữ khóa đều có toàn quyền truy cập.</span></p>
""" + flow(
        node("Project endpoint<span class='vi'>Điểm cuối dự án</span>", "The address of your project, in the form <span class='k'>https://&lt;resource&gt;.services.ai.azure.com/api/projects/&lt;project&gt;</span>.<span class='vi'>Địa chỉ dự án của bạn, có dạng <span class='k'>https://&lt;resource&gt;.services.ai.azure.com/api/projects/&lt;project&gt;</span>.</span>"),
        node("Credential<span class='vi'>Thông tin xác thực</span>", "Your Entra ID identity, created with <span class='k'>DefaultAzureCredential()</span>. No key is stored.<span class='vi'>Danh tính Entra ID của bạn, được tạo bằng <span class='k'>DefaultAzureCredential()</span>. Không lưu trữ khóa bí mật nào.</span>", "check"),
        node("Project client<span class='vi'>Client của dự án</span>", "<span class='k'>AIProjectClient(endpoint, credential)</span> from the package <span class='k'>azure-ai-projects</span>.<span class='vi'><span class='k'>AIProjectClient(endpoint, credential)</span> thuộc gói <span class='k'>azure-ai-projects</span>.</span>"),
        node("OpenAI-compatible client<span class='vi'>Client tương thích OpenAI</span>", "Made with <span class='k'>project.get_openai_client()</span>.<span class='vi'>Được tạo bằng <span class='k'>project.get_openai_client()</span>.</span>"),
        node("Call<span class='vi'>Gọi mô hình</span>", "<span class='k'>client.responses.create(model=..., input=...)</span><span class='vi'>Gửi yêu cầu qua <span class='k'>client.responses.create(model=..., input=...)</span></span>"),
    ) + """
<p class="note">The picture shows the five steps in order. The model is named by its deployment name, so a model must be deployed before the last step works.<span class="vi">Sơ đồ trên minh họa 5 bước theo đúng thứ tự. Mô hình được gọi thông qua tên bản triển khai (deployment name), vì vậy bạn phải triển khai mô hình trước khi bước cuối cùng có thể hoạt động.</span></p>

<h3>Choosing and deploying a model<span class="vi">Lựa chọn và triển khai mô hình</span></h3>
<p>The model catalogue holds several kinds of model: small, large, reasoning, multimodal (able to work with more than text) and code. You pick one, then create a deployment of it. Global Standard is a good deployment type to start with. Only the preview instant models skip the deployment step.<span class="vi">Danh mục mô hình (model catalogue) có nhiều loại: mô hình nhỏ, mô hình lớn, mô hình suy luận (reasoning), đa phương thức (multimodal — xử lý nhiều dạng dữ liệu ngoài văn bản) và mô hình lập trình (code). Bạn chọn một mô hình rồi tạo bản triển khai (deployment) cho nó. Global Standard là kiểu triển khai phù hợp để bắt đầu. Chỉ các instant models đang ở bản preview mới bỏ qua bước triển khai.</span></p>
<p>Which model you pick depends on the limit in the question: cost, speed, or the kind of input. A bigger model is not the default right answer.<span class="vi">Việc chọn mô hình nào phụ thuộc vào ràng buộc nêu trong câu hỏi: chi phí, tốc độ hay loại dữ liệu đầu vào. Mô hình lớn hơn không mặc nhiên là đáp án đúng.</span></p>
<div class="box"><h4>Reasoning models behave differently<span class="vi">Reasoning models hoạt động khác biệt</span></h4>
<div class="tbl"><table><thead><tr><th></th><th>Classic model<span class="vi">Mô hình truyền thống</span></th><th>Reasoning model<span class="vi">Mô hình suy luận</span></th></tr></thead><tbody>
<tr><td><b>Settings that work<span class="vi">Tham số hợp lệ</span></b></td><td>temperature, top_p, max_tokens<span class="vi">temperature, top_p, max_tokens</span></td><td><span class="k">max_output_tokens</span> and <span class="k">reasoning_effort</span><span class="vi"><span class="k">max_output_tokens</span> và <span class="k">reasoning_effort</span></span></td></tr>
<tr><td><b>Setting that causes an error<span class="vi">Tham số gây lỗi</span></b></td><td>None of these<span class="vi">Không có tham số nào trong số trên</span></td><td>temperature, top_p and max_tokens are rejected<span class="vi">temperature, top_p và max_tokens đều bị từ chối</span></td></tr>
<tr><td><b>Billing<span class="vi">Cách tính phí</span></b></td><td>Output tokens<span class="vi">Tính theo output tokens</span></td><td>Reasoning tokens are billed as output tokens<span class="vi">Reasoning tokens được tính phí như output tokens</span></td></tr>
</tbody></table></div>
<p class="note">A developer message does the same job as a system message. Send one or the other, not both.<span class="vi">Developer message có cùng vai trò với system message. Chỉ gửi một trong hai, không gửi cả hai cùng lúc.</span></p></div>

<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Which authentication should the code use to connect to a project?" Entra ID, through DefaultAzureCredential. Agents and evaluations do not work with keys at all.<span class="vi">“Mã nguồn nên dùng cơ chế xác thực nào để kết nối tới project?” Dùng Entra ID thông qua DefaultAzureCredential. Agents và evaluations hoàn toàn không hoạt động với API keys.</span></li>
<li>"A call to a reasoning model fails after you added max_tokens. What is wrong?" Reasoning models reject max_tokens. Use max_output_tokens.<span class="vi">“Lệnh gọi tới reasoning model bị lỗi sau khi thêm max_tokens. Nguyên nhân là gì?” Reasoning models từ chối tham số max_tokens; hãy dùng max_output_tokens.</span></li>
<li>"A team must pick a model for a low-cost, fast task." Match the model to the stated limit, not to size.<span class="vi">“Một nhóm cần chọn mô hình cho tác vụ chi phí thấp, tốc độ nhanh.” Hãy chọn mô hình khớp với ràng buộc đã nêu, không chạy theo kích thước lớn.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>The class <span class="k">AzureOpenAI()</span> with an <span class="k">api-version</span> is the older pattern. The newer pattern uses the project client, or <span class="k">OpenAI(base_url=".../openai/v1/")</span> with an Entra token and no api-version.<span class="vi">Lớp <span class="k">AzureOpenAI()</span> kèm tham số <span class="k">api-version</span> là mẫu cũ. Mẫu mới dùng project client hoặc <span class="k">OpenAI(base_url=".../openai/v1/")</span> với Entra token và không cần api-version.</span></li>
<li>Code written for version 1.x of azure-ai-projects does not run on version 2.x.<span class="vi">Mã nguồn viết cho phiên bản 1.x của azure-ai-projects không thể chạy trên phiên bản 2.x.</span></li>
<li>Choosing the biggest model because it sounds best.<span class="vi">Chọn mô hình lớn nhất chỉ vì nghe có vẻ mạnh nhất.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-c1">d2-c1</a> · <a href="practice.html#Q-d2-q18">d2-q18</a> · <a href="practice.html#Q-d2-q12">d2-q12</a> · <a href="{L}quickstarts/get-started-code" target="_blank" rel="noopener">Microsoft Learn: quickstart</a> · <a href="{L}openai/how-to/reasoning" target="_blank" rel="noopener">Microsoft Learn: reasoning models</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Build generative applications and agents<span class="vi">Bài 2 · Xây dựng ứng dụng AI tạo sinh và Agent</span></div>
<h2>Giving the AI your own knowledge: RAG and memory<span class="vi">Cung cấp tri thức riêng cho AI: RAG và Memory</span></h2>
<p><b>The problem.</b> A model knows nothing about your company's documents, and nothing about the person it is talking to. If you ask anyway, it may invent an answer. The fix is to find the right information first and hand it to the model. Foundry offers four ways to do that, and each fits a different source of information.<span class="vi"><b>Vấn đề đặt ra.</b> Mô hình không biết gì về tài liệu nội bộ của công ty bạn, cũng không biết gì về người đang trò chuyện với nó. Nếu vẫn hỏi, mô hình có thể tự bịa ra câu trả lời. Cách giải quyết là tìm đúng thông tin trước rồi đưa cho mô hình. Microsoft Foundry cung cấp bốn cách làm điều này, mỗi cách phù hợp với một nguồn thông tin khác nhau.</span></p>
""" + flow(
        node("1. Index<span class='vi'>1. Lập chỉ mục</span>", "Put your content into Azure AI Search so it can be searched.<span class='vi'>Đưa nội dung của bạn vào Azure AI Search để có thể tìm kiếm được.</span>"),
        node("2. Attach<span class='vi'>2. Gắn công cụ</span>", "Give the agent the Search tool, or a knowledge base.<span class='vi'>Cấp cho agent công cụ Azure AI Search hoặc một cơ sở tri thức (knowledge base).</span>"),
        node("3. Retrieve<span class='vi'>3. Truy xuất</span>", "The agent fetches the best passages for the question.<span class='vi'>Agent lấy ra những đoạn văn bản phù hợp nhất với câu hỏi.</span>"),
        node("4. Answer<span class='vi'>4. Trả lời</span>", "The agent answers from those passages and cites them.<span class='vi'>Agent trả lời dựa trên các đoạn đó và kèm trích dẫn nguồn.</span>"),
    ) + """
<div class="box"><h4>Which source goes with which feature<span class="vi">Nguồn dữ liệu nào đi với tính năng nào</span></h4>
<div class="tbl"><table><thead><tr><th>The information is…<span class="vi">Loại thông tin là…</span></th><th>Use<span class="vi">Sử dụng</span></th><th>Status<span class="vi">Trạng thái</span></th></tr></thead><tbody>
<tr><td>Facts the agent learned about one user, kept across chats<span class="vi">Thông tin mà agent học được về một người dùng, lưu giữ xuyên suốt các cuộc trò chuyện</span></td><td>Memory<span class="vi">Memory</span></td><td>Preview<span class="vi">Bản xem trước</span></td></tr>
<tr><td>Curated knowledge that belongs to the whole organisation<span class="vi">Tri thức đã được tuyển chọn thuộc về toàn bộ tổ chức</span></td><td>Foundry IQ, which connects agents to knowledge bases over MCP<span class="vi">Foundry IQ — kết nối các agent tới cơ sở tri thức thông qua MCP</span></td><td></td></tr>
<tr><td>Files the user brings into this chat<span class="vi">Tệp tin mà người dùng tải lên trong cuộc trò chuyện hiện tại</span></td><td>File search<span class="vi">File Search</span></td><td></td></tr>
<tr><td>Your own indexed content<span class="vi">Nội dung do chính bạn lập chỉ mục</span></td><td>The Azure AI Search tool<span class="vi">Công cụ Azure AI Search</span></td><td></td></tr>
</tbody></table></div></div>
<h3>Facts about the Search tool<span class="vi">Kiến thức cần nhớ về công cụ Azure AI Search</span></h3>
<ul>
<li>The setting <span class="k">query_type</span> defaults to <span class="k">vector_semantic_hybrid</span>. Hybrid means it combines meaning-based search with exact keyword matching.<span class="vi">Tham số <span class="k">query_type</span> mặc định là <span class="k">vector_semantic_hybrid</span>. Tìm kiếm lai (hybrid) kết hợp tìm kiếm theo ngữ nghĩa với khớp từ khóa chính xác.</span></li>
<li>The setting <span class="k">top_k</span>, the number of passages returned, defaults to 5.<span class="vi">Tham số <span class="k">top_k</span> (số đoạn văn bản trả về) mặc định là 5.</span></li>
<li>The project's managed identity needs the roles Search Index Data Contributor and Search Service Contributor on the search service.<span class="vi">Managed identity của dự án cần hai vai trò Search Index Data Contributor và Search Service Contributor trên dịch vụ tìm kiếm.</span></li>
</ul>
<h3>Facts about memory<span class="vi">Kiến thức cần nhớ về Memory</span></h3>
<ul>
<li>There are three memory types: user profile, chat summary and procedural.<span class="vi">Có ba loại memory: user profile (hồ sơ người dùng), chat summary (tóm tắt hội thoại) và procedural (quy trình/thao tác).</span></li>
<li>The limits are 100 scopes per store and 10,000 memories per scope.<span class="vi">Giới hạn là 100 scope mỗi store và 10.000 memory mỗi scope.</span></li>
<li>Memory does not support virtual networks (VNet).<span class="vi">Memory không hỗ trợ mạng ảo (VNet).</span></li>
</ul>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Employees need answers from shared company policies." Foundry IQ, not file search.<span class="vi">“Nhân viên cần tra cứu câu trả lời từ chính sách chung của công ty.” Chọn Foundry IQ, không chọn File Search.</span></li>
<li>"The agent should remember a user's preferences next week." Memory.<span class="vi">“Agent cần ghi nhớ sở thích của người dùng cho tuần sau.” Chọn Memory.</span></li>
<li>"Users upload a contract and ask about it." File search.<span class="vi">“Người dùng tải lên một hợp đồng và đặt câu hỏi về nó.” Chọn File Search.</span></li>
<li>"Searches for product code X-4471 keep missing." Pure vector search misses exact codes. Use hybrid search.<span class="vi">“Tìm kiếm mã sản phẩm X-4471 liên tục bị bỏ sót.” Tìm kiếm vector thuần túy dễ bỏ lỡ mã chính xác; hãy dùng hybrid search.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Using pure vector search for exact codes and IDs. Hybrid catches them.<span class="vi">Dùng tìm kiếm vector thuần túy cho mã sản phẩm và ID chính xác. Hybrid search mới bắt trúng được chúng.</span></li>
<li>Using file search for shared company knowledge. It is for documents the user uploads.<span class="vi">Dùng File Search cho tri thức dùng chung của công ty. Tính năng này chỉ dành cho tài liệu người dùng tự tải lên.</span></li>
<li>Choosing memory when the question demands a generally available feature. Memory is preview.<span class="vi">Chọn Memory khi câu hỏi yêu cầu tính năng đã phát hành chính thức (GA). Memory vẫn đang ở bản preview.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-n1">d2-n1</a> · <a href="practice.html#Q-d2-m2">d2-m2</a> · <a href="{L}agents/how-to/tools/ai-search" target="_blank" rel="noopener">Microsoft Learn: Search tool</a> · <a href="{L}agents/concepts/what-is-memory" target="_blank" rel="noopener">Microsoft Learn: memory</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Build agents<span class="vi">Bài 3 · Xây dựng Agent</span></div>
<h2>Two kinds of agent, and how a conversation is stored<span class="vi">Hai loại Agent và cách lưu trữ cuộc hội thoại</span></h2>
<p><b>The problem.</b> You must decide who runs the agent's logic. Sometimes a description is enough: which model, which instructions, which tools. Other times you need your own program with its own logic. Foundry supports both. You also need somewhere to keep the chat history between turns.<span class="vi"><b>Vấn đề đặt ra.</b> Bạn cần quyết định bên nào chạy logic của agent. Đôi khi chỉ cần một bản khai báo là đủ: dùng mô hình nào, hướng dẫn gì, công cụ nào. Nhưng nhiều lúc bạn cần chạy chương trình tự viết với logic riêng. Microsoft Foundry hỗ trợ cả hai. Bạn cũng cần một nơi để lưu lịch sử trò chuyện giữa các lượt hỏi đáp.</span></p>
<div class="tbl"><table><thead><tr><th></th><th>Prompt agent<span class="vi">Prompt agent</span></th><th>Hosted agent<span class="vi">Hosted agent</span></th></tr></thead><tbody>
<tr><td><b>What it is<span class="vi">Bản chất</span></b></td><td>A declaration of a model, instructions and tools. Foundry runs it.<span class="vi">Bản khai báo gồm mô hình, hướng dẫn và công cụ. Microsoft Foundry tự vận hành nó.</span></td><td>Your own code, packaged in a container.<span class="vi">Mã nguồn do bạn tự viết, đóng gói bên trong một container.</span></td></tr>
<tr><td><b>Built with<span class="vi">Cách xây dựng</span></b></td><td><span class="k">project.agents.create_version(agent_name, PromptAgentDefinition(...))</span><span class="vi">Tạo bằng <span class="k">project.agents.create_version(agent_name, PromptAgentDefinition(...))</span></span></td><td>A container using Agent Framework, LangGraph or other frameworks<span class="vi">Một container chạy Agent Framework, LangGraph hoặc các framework khác</span></td></tr>
<tr><td><b>Status<span class="vi">Trạng thái</span></b></td><td>Generally available<span class="vi">Đã phát hành chính thức (GA)</span></td><td></td></tr>
</tbody></table></div>
<p>Every change you make to a prompt agent creates a new <b>agent version</b>. Versions are saved automatically, which helps with release pipelines. A Responses call made without a stored agent is called an ephemeral agent.<span class="vi">Mỗi thay đổi bạn thực hiện trên một Prompt agent sẽ tạo ra một <b>agent version</b> mới. Các phiên bản được lưu tự động, rất thuận tiện cho quy trình phát hành (release pipelines). Một lệnh gọi Responses API mà không gắn với agent đã lưu trước được gọi là ephemeral agent (agent tức thời).</span></p>

<h3>Conversations<span class="vi">Cuộc hội thoại (Conversations)</span></h3>
<p>In the current agent system, called agents v2, the chat history is kept in a <b>conversation</b> object. Each model turn inside it is a <b>response</b>.<span class="vi">Trong hệ thống agent hiện tại (gọi là agents v2), lịch sử trò chuyện được lưu trong một đối tượng <b>conversation</b>. Mỗi lượt trả lời của mô hình bên trong đó là một <b>response</b>.</span></p>
""" + flow(
        node("Get a client for the agent<span class='vi'>Lấy client cho agent</span>", "<span class='k'>project.get_openai_client(agent_name=...)</span><span class='vi'>Khởi tạo bằng <span class='k'>project.get_openai_client(agent_name=...)</span></span>"),
        node("Create a conversation<span class='vi'>Tạo cuộc hội thoại</span>", "<span class='k'>conversations.create()</span><span class='vi'>Tạo mới qua <span class='k'>conversations.create()</span></span>"),
        node("Send a turn<span class='vi'>Gửi một lượt hội thoại</span>", "<span class='k'>responses.create(conversation=conv.id, input=...)</span><span class='vi'>Gọi <span class='k'>responses.create(conversation=conv.id, input=...)</span></span>"),
    ) + """
<div class="box"><h4>Old words and new words<span class="vi">Thuật ngữ cũ và thuật ngữ mới</span></h4>
<div class="tbl"><table><thead><tr><th>Classic API<span class="vi">API cổ điển (Classic)</span></th><th>Current API (v2)<span class="vi">API hiện tại (v2)</span></th></tr></thead><tbody>
<tr><td>Thread<span class="vi">Thread (luồng hội thoại cũ)</span></td><td>Conversation<span class="vi">Conversation (cuộc hội thoại)</span></td></tr>
<tr><td>Run<span class="vi">Run (lượt chạy cũ)</span></td><td>Response<span class="vi">Response (phản hồi)</span></td></tr>
<tr><td>Assistant<span class="vi">Assistant (trợ lý cũ)</span></td><td>Agent version<span class="vi">Agent version (phiên bản agent)</span></td></tr>
</tbody></table></div></div>
<ul>
<li>Agents in one project share conversation storage. Other projects cannot see it.<span class="vi">Các agent trong cùng một dự án dùng chung kho lưu trữ conversation. Các dự án khác không thể nhìn thấy dữ liệu này.</span></li>
<li>The standard setup stores conversations in your own Cosmos DB account.<span class="vi">Cấu hình Standard setup lưu các conversation vào tài khoản Cosmos DB của riêng bạn.</span></li>
</ul>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"You need your own orchestration code inside a container." A hosted agent.<span class="vi">“Bạn cần chạy mã điều phối (orchestration) tự viết bên trong container.” Chọn Hosted agent.</span></li>
<li>"You need to roll back an agent after a bad change." Each change made an agent version, so go back to the earlier one.<span class="vi">“Bạn cần khôi phục (roll back) một agent sau một thay đổi bị lỗi.” Mỗi lần thay đổi đều tạo ra một agent version, nên chỉ cần quay về phiên bản trước đó.</span></li>
<li>"Which object holds the chat history in agents v2?" A conversation.<span class="vi">“Đối tượng nào lưu lịch sử trò chuyện trong agents v2?” Đối tượng conversation.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li><span class="k">create_agent</span> and assistants belong to the classic API. Version 2 uses <span class="k">create_version</span>.<span class="vi"><span class="k">create_agent</span> và assistants thuộc về API cổ điển (classic). Phiên bản v2 dùng <span class="k">create_version</span>.</span></li>
<li>If an answer option talks about threads and runs, it is describing the classic API.<span class="vi">Nếu một đáp án nhắc đến threads và runs thì nó đang nói về API cổ điển (classic).</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q9">d2-q9</a> · <a href="practice.html#Q-d2-o1">d2-o1</a> · <a href="{L}agents/overview" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Build agents<span class="vi">Bài 4 · Xây dựng Agent</span></div>
<h2>Tools: how an agent takes action<span class="vi">Công cụ (Tools): cách Agent thực hiện hành động</span></h2>
<p><b>The problem.</b> A model on its own can only write text. To search, calculate, or change a record, it needs tools. Each tool has a name, a description and a JSON schema, which lists the arguments the tool accepts. The model reads these and decides when to call it.<span class="vi"><b>Vấn đề đặt ra.</b> Bản thân mô hình chỉ có thể tạo văn bản. Để tìm kiếm, tính toán hay cập nhật bản ghi, nó cần các công cụ (tools). Mỗi công cụ gồm có tên, mô tả và một lược đồ JSON (JSON schema) liệt kê các tham số đầu vào. Mô hình đọc các thông tin này để quyết định khi nào cần gọi công cụ.</span></p>
<h3>Function calling: your code does the work<span class="vi">Function calling: mã nguồn của bạn là bên thực thi</span></h3>
""" + flow(
        node("1. You define<span class='vi'>1. Bạn định nghĩa</span>", "A function name, description and argument schema.<span class='vi'>Tên hàm, mô tả và lược đồ tham số (schema).</span>"),
        node("2. Model asks<span class='vi'>2. Mô hình đề nghị gọi</span>", "It returns a function-call item with the arguments.<span class='vi'>Mô hình trả về một mục function-call kèm các tham số.</span>"),
        node("3. Your app runs it<span class='vi'>3. Ứng dụng của bạn chạy hàm</span>", "The function runs in your code, not in Foundry.<span class='vi'>Hàm được thực thi trong mã nguồn của bạn, không chạy trong Foundry.</span>", "check"),
        node("4. You reply<span class='vi'>4. Bạn gửi kết quả lại</span>", "Send the output back so the model can finish.<span class='vi'>Trả kết quả về để mô hình hoàn tất câu trả lời.</span>"),
    ) + """
<ul>
<li>Built-in tools: code interpreter, file search, Azure AI Search, OpenAPI, MCP, Azure Functions, Bing grounding, web search and A2A.<span class="vi">Các công cụ tích hợp sẵn (built-in tools): Code Interpreter, File Search, Azure AI Search, OpenAPI tool, MCP, Azure Functions tool, Bing grounding, web search và A2A.</span></li>
<li>Computer use and memory are preview.<span class="vi">Computer use và Memory hiện đang ở trạng thái preview.</span></li>
<li>The setting <span class="k">tool_choice</span> takes one of three values: <span class="k">auto</span> (the model decides), <span class="k">required</span> (it must call a tool) or <span class="k">none</span> (it may not).<span class="vi">Tham số <span class="k">tool_choice</span> nhận một trong ba giá trị: <span class="k">auto</span> (mô hình tự quyết định), <span class="k">required</span> (bắt buộc phải gọi một công cụ) hoặc <span class="k">none</span> (không được phép gọi).</span></li>
</ul>

<h3>MCP tools and the toolbox<span class="vi">Công cụ MCP và Toolbox</span></h3>
<p>MCP is a standard way to connect an agent to a server that offers tools. You add one with <span class="k">MCPTool(server_label, server_url, require_approval=...)</span>. A <b>toolbox</b> lets you share a curated set of tools with many agents through one MCP endpoint.<span class="vi">MCP là chuẩn kết nối giúp agent giao tiếp với máy chủ cung cấp công cụ (MCP server). Bạn thêm công cụ này bằng <span class="k">MCPTool(server_label, server_url, require_approval=...)</span>. Một <b>toolbox</b> cho phép bạn chia sẻ bộ công cụ đã tuyển chọn cho nhiều agent thông qua duy nhất một MCP endpoint.</span></p>
""" + flow(
        node("Model wants a tool<span class='vi'>Mô hình muốn gọi công cụ</span>", "It sends an approval request first.<span class='vi'>Trước tiên nó gửi một yêu cầu phê duyệt.</span>"),
        node("A person decides<span class='vi'>Con người quyết định</span>", "You approve or reject.<span class='vi'>Bạn phê duyệt hoặc từ chối.</span>", "check"),
        node("Call runs<span class='vi'>Thực thi lệnh gọi</span>", "Only after approval.<span class='vi'>Chỉ chạy sau khi đã được phê duyệt.</span>"),
    ) + """
<ul>
<li><span class="k">require_approval</span> defaults to <span class="k">always</span>.<span class="vi">Tham số <span class="k">require_approval</span> có giá trị mặc định là <span class="k">always</span>.</span></li>
<li>A non-streaming MCP call times out after 100 seconds. Use background mode for longer work.<span class="vi">Một lệnh gọi MCP không dùng streaming sẽ hết thời gian chờ (timeout) sau 100 giây. Hãy dùng background mode cho các tác vụ chạy lâu hơn.</span></li>
<li>A private MCP server needs the Standard setup with your own virtual network.<span class="vi">MCP server nội bộ (private) yêu cầu cấu hình Standard setup gắn với mạng ảo (VNet) của riêng bạn.</span></li>
</ul>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Who executes a function-calling tool?" Your application, not Foundry.<span class="vi">“Ai là bên thực thi công cụ function calling?” Ứng dụng của bạn, không phải Foundry.</span></li>
<li>"An MCP tool can change customer records, and a person must confirm each change." Keep <span class="k">require_approval</span> on its default of always.<span class="vi">“Một công cụ MCP có thể thay đổi hồ sơ khách hàng, và cần có người xác nhận từng thay đổi.” Giữ nguyên <span class="k">require_approval</span> ở giá trị mặc định là always.</span></li>
<li>"An MCP call to a slow server fails at about 100 seconds." Use background mode.<span class="vi">“Lệnh gọi MCP tới một máy chủ phản hồi chậm bị lỗi ở khoảng giây thứ 100.” Hãy dùng background mode.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Setting <span class="k">require_approval="never"</span> on a tool that writes data. That removes the human check.<span class="vi">Đặt <span class="k">require_approval="never"</span> cho công cụ có quyền ghi dữ liệu. Điều đó loại bỏ bước kiểm duyệt của con người.</span></li>
<li>Bing grounding and web search send queries outside the Azure compliance boundary.<span class="vi">Bing grounding và web search gửi truy vấn ra ngoài ranh giới tuân thủ (compliance boundary) của Azure.</span></li>
<li>The Azure Functions tool needs the Standard agent setup.<span class="vi">Azure Functions tool yêu cầu cấu hình Standard agent setup.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q14">d2-q14</a> · <a href="practice.html#Q-d2-m1">d2-m1</a> · <a href="practice.html#Q-d2-q11">d2-q11</a> · <a href="practice.html#Q-d2-q16">d2-q16</a> · <a href="practice.html#Q-d2-y2">d2-y2</a> · <a href="{L}agents/overview" target="_blank" rel="noopener">Microsoft Learn: agents</a> · <a href="{L}agents/how-to/tools/model-context-protocol" target="_blank" rel="noopener">Microsoft Learn: MCP</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Workflows and multi-agent solutions<span class="vi">Bài 5 · Workflow và giải pháp đa tác tử (Multi-agent)</span></div>
<h2>Fixed pipelines, and agents that hand work to each other<span class="vi">Quy trình cố định và các Agent chuyển giao công việc cho nhau</span></h2>
<p><b>The problem.</b> Some jobs have the same steps every time. Others need the model to choose the steps. Some need several agents with different skills. Choosing the wrong structure makes the system either rigid or unpredictable.<span class="vi"><b>Vấn đề đặt ra.</b> Có những công việc luôn lặp lại đúng một chuỗi bước cố định. Có những công việc lại cần mô hình tự chọn bước đi. Một số bài toán khác cần nhiều agent với kỹ năng chuyên biệt khác nhau. Chọn sai cấu trúc sẽ khiến hệ thống trở nên cứng nhắc hoặc khó đoán định.</span></p>
""" + flow(
        node("Are the steps always the same?<span class='vi'>Các bước có luôn cố định không?</span>", "", "check"),
        node("Yes: workflow<span class='vi'>Có: dùng Workflow</span>", "A fixed graph of model calls, tools and rules.<span class='vi'>Một đồ thị cố định gồm các lệnh gọi mô hình, công cụ và quy tắc.</span>"),
        node("No: agent<span class='vi'>Không: dùng Agent</span>", "The model chooses the steps.<span class='vi'>Mô hình tự quyết định các bước thực hiện.</span>"),
        node("Work must pass between agents<span class='vi'>Cần chuyển việc giữa các agent</span>", "Use the A2A tool.<span class='vi'>Sử dụng công cụ A2A.</span>", "n5"),
    ) + """
<ul>
<li>For new code, use Microsoft Agent Framework for both workflows and agents. Version 1.0 exists for Python and .NET and succeeds Semantic Kernel and AutoGen.<span class="vi">Với mã nguồn viết mới, hãy dùng Microsoft Agent Framework cho cả workflow lẫn agent. Phiên bản 1.0 hỗ trợ Python và .NET, là thế hệ kế nhiệm của Semantic Kernel và AutoGen.</span></li>
<li>The A2A (agent-to-agent) tool lets one agent delegate work to another. Agent A gets an <span class="k">a2a</span> tool that points to agent B. A hands over the task, B answers, and both traces join in Application Insights. The A2A tool follows protocol version 1.0 and is generally available.<span class="vi">Công cụ A2A (agent-to-agent) cho phép một agent ủy thác công việc cho agent khác. Agent A được gắn công cụ <span class="k">a2a</span> trỏ tới agent B. A chuyển giao tác vụ, B trả kết quả, và dấu vết (traces) của cả hai được gộp liền mạch trong Application Insights. Công cụ A2A tuân theo giao thức phiên bản 1.0 và đã phát hành chính thức (GA).</span></li>
</ul>
<div class="box"><h4>Retirement dates to remember<span class="vi">Các mốc ngừng hỗ trợ (retirement dates) cần nhớ</span></h4>
<div class="tbl"><table><thead><tr><th>Feature<span class="vi">Tính năng</span></th><th>What happens<span class="vi">Trạng thái / Lộ trình</span></th></tr></thead><tbody>
<tr><td>Foundry Workflows (preview)<span class="vi">Foundry Workflows (bản xem trước)</span></td><td>Retires on 1 December 2026<span class="vi">Ngừng hỗ trợ vào ngày 01/12/2026</span></td></tr>
<tr><td>Prompt flow<span class="vi">Prompt flow</span></td><td>Retires on 20 April 2027<span class="vi">Ngừng hỗ trợ vào ngày 20/04/2027</span></td></tr>
<tr><td>Connected Agents<span class="vi">Connected Agents</span></td><td>Not available in the new Agent Service<span class="vi">Không còn khả dụng trong Agent Service mới</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"A new long-lived build needs a multi-step pipeline." Agent Framework workflows.<span class="vi">“Một hệ thống mới vận hành lâu dài cần quy trình xử lý nhiều bước.” Chọn Agent Framework workflows.</span></li>
<li>"One agent must pass a task to a specialist agent." The A2A tool.<span class="vi">“Một agent cần chuyển giao tác vụ cho một agent chuyên môn khác.” Chọn công cụ A2A.</span></li>
<li>"The steps are the same every time." A workflow, not an agent.<span class="vi">“Các bước thực hiện lần nào cũng giống nhau.” Chọn Workflow, không chọn Agent.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Choosing Prompt flow or Foundry Workflows for a new long-lived build. Those are the retiring answers.<span class="vi">Chọn Prompt flow hoặc Foundry Workflows cho dự án mới dùng lâu dài. Đây đều là các phương án sắp ngừng hỗ trợ.</span></li>
<li>Choosing Connected Agents. That is the classic answer.<span class="vi">Chọn Connected Agents. Đây là đáp án của thế hệ cũ (classic).</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q13">d2-q13</a> · <a href="practice.html#Q-d2-q10">d2-q10</a> · <a href="https://learn.microsoft.com/en-us/agent-framework/overview/" target="_blank" rel="noopener">Microsoft Learn: Agent Framework</a> · <a href="{L}agents/how-to/tools/agent-to-agent" target="_blank" rel="noopener">Microsoft Learn: A2A</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Build agents<span class="vi">Bài 6 · Xây dựng Agent</span></div>
<h2>Safeguards: keeping a person in charge of risky actions<span class="vi">Cơ chế bảo vệ: giữ con người kiểm soát các hành động rủi ro</span></h2>
<p><b>The problem.</b> An agent that can act can also act wrongly. Reading a record is low risk. Changing a record or sending money cannot easily be undone. You need a plan for which actions need a person to approve them.<span class="vi"><b>Vấn đề đặt ra.</b> Một agent có khả năng hành động thì cũng có thể hành động sai. Đọc một bản ghi có rủi ro thấp, nhưng sửa dữ liệu hay chuyển tiền thì rất khó hoàn tác. Bạn cần có kế hoạch rõ ràng xem những hành động nào bắt buộc phải có con người phê duyệt.</span></p>
""" + flow(
        node("1. Sort actions<span class='vi'>1. Phân loại hành động</span>", "Read, write, or cannot be undone.<span class='vi'>Chỉ đọc, ghi dữ liệu hay không thể hoàn tác.</span>"),
        node("2. Require approval on writes<span class='vi'>2. Yêu cầu duyệt khi ghi</span>", "Keep MCP approval on, or add a gate around function calls.<span class='vi'>Giữ bật cơ chế phê duyệt của MCP, hoặc thêm cổng kiểm duyệt quanh function calls.</span>", "check"),
        node("3. Add guardrails<span class='vi'>3. Thêm Guardrails</span>", "Check at the tool call and at the tool response.<span class='vi'>Kiểm tra cả tại thời điểm gọi công cụ (tool call) và khi công cụ trả kết quả (tool response).</span>"),
    ) + """
<div class="box"><h4>The four places a guardrail can check an agent<span class="vi">Bốn điểm can thiệp mà Guardrail có thể kiểm tra một Agent</span></h4>
<div class="tbl"><table><thead><tr><th>Place<span class="vi">Vị trí kiểm tra</span></th><th>What is checked<span class="vi">Nội dung được kiểm tra</span></th><th>Status<span class="vi">Trạng thái</span></th></tr></thead><tbody>
<tr><td>User input<span class="vi">Đầu vào người dùng</span></td><td>What the user sent<span class="vi">Nội dung người dùng gửi lên</span></td><td></td></tr>
<tr><td>Output<span class="vi">Đầu ra</span></td><td>What the agent answers<span class="vi">Câu trả lời của agent</span></td><td></td></tr>
<tr><td>Tool call<span class="vi">Lệnh gọi công cụ</span></td><td>What the agent is about to ask a tool to do<span class="vi">Yêu cầu mà agent sắp gửi tới công cụ</span></td><td>Preview<span class="vi">Bản xem trước</span></td></tr>
<tr><td>Tool response<span class="vi">Phản hồi từ công cụ</span></td><td>What the tool sent back<span class="vi">Dữ liệu mà công cụ trả về</span></td><td>Preview<span class="vi">Bản xem trước</span></td></tr>
</tbody></table></div></div>
<ul>
<li>Guardrails for agents are preview.<span class="vi">Guardrails dành cho agents hiện đang ở bản preview.</span></li>
<li>The annotate-only option, which records a finding without blocking, is not available for agents.<span class="vi">Tùy chọn annotate-only (chỉ ghi nhận cảnh báo mà không chặn) không khả dụng cho agents.</span></li>
<li>An agent's own guardrail fully replaces the guardrail of its model. It does not add to it.<span class="vi">Guardrail gắn trực tiếp trên agent sẽ thay thế hoàn toàn guardrail của mô hình, chứ không cộng gộp với nó.</span></li>
</ul>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Every claim update must be confirmed by a handler." Keep MCP approval on for the writing tool.<span class="vi">“Mọi cập nhật hồ sơ bồi thường phải được chuyên viên xác nhận.” Giữ bật phê duyệt MCP cho công cụ có thao tác ghi.</span></li>
<li>"A guardrail is set on both the model and the agent. Which applies to the agent?" The agent's own, fully.<span class="vi">“Guardrail được cấu hình trên cả mô hình lẫn agent. Cấu hình nào áp dụng cho agent?” Chỉ áp dụng hoàn toàn guardrail của riêng agent.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Treating a guardrail as a replacement for human approval. A guardrail detects risk. It does not replace a person.<span class="vi">Coi guardrail là phương án thay thế cho phê duyệt của con người. Guardrail chỉ phát hiện rủi ro chứ không thay thế con người.</span></li>
<li>Expecting annotate-only on agents.<span class="vi">Kỳ vọng chế độ annotate-only hoạt động trên agents.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q11">d2-q11</a> · <a href="practice.html#Q-d2-s1">d2-s1</a> · <a href="practice.html#Q-d2-s2">d2-s2</a> · <a href="practice.html#Q-d2-s3">d2-s3</a> · <a href="{L}guardrails/guardrails-overview" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p7">
<div class="eyebrow"><b>Lesson 7</b>Evaluate and improve<span class="vi">Bài 7 · Đánh giá và cải thiện</span></div>
<h2>Evaluating models, agents and answers<span class="vi">Đánh giá mô hình, Agent và chất lượng câu trả lời</span></h2>
<p><b>The problem.</b> You cannot tell by reading a few answers whether an AI app is good. Foundry ships built-in evaluators that score answers. You run them on a dataset before release, and on a sample of live traffic afterwards.<span class="vi"><b>Vấn đề đặt ra.</b> Chỉ đọc qua vài câu trả lời không thể kết luận một ứng dụng AI có hoạt động tốt hay không. Microsoft Foundry tích hợp sẵn các bộ đánh giá (built-in evaluators) để chấm điểm câu trả lời. Bạn chạy chúng trên một bộ dữ liệu trước khi phát hành, và trên một mẫu lưu lượng thực tế (live traffic) sau khi đưa vào vận hành.</span></p>
""" + flow(
        node("1. Upload<span class='vi'>1. Tải dữ liệu lên</span>", "A JSONL dataset.<span class='vi'>Một tập dữ liệu định dạng JSONL.</span>"),
        node("2. Pick evaluators<span class='vi'>2. Chọn bộ đánh giá</span>", "Named <span class='k'>builtin.&lt;name&gt;</span>.<span class='vi'>Đặt tên theo mẫu <span class='k'>builtin.&lt;name&gt;</span>.</span>"),
        node("3. Create the evaluation<span class='vi'>3. Tạo bài đánh giá</span>", "<span class='k'>evals.create</span><span class='vi'>Gọi <span class='k'>evals.create</span></span>"),
        node("4. Run it<span class='vi'>4. Chạy đánh giá</span>", "<span class='k'>evals.runs.create</span><span class='vi'>Gọi <span class='k'>evals.runs.create</span></span>"),
    ) + """
<h3>Evaluators for a RAG answer<span class="vi">Bộ đánh giá cho câu trả lời RAG</span></h3>
<ul>
<li>Retrieval, groundedness and relevance. Groundedness asks whether every claim is supported by the retrieved passages and scores from 1 to 5.<span class="vi">Retrieval (truy xuất), Groundedness (tính bám sát nguồn) và Relevance (độ liên quan). Groundedness kiểm tra xem mọi khẳng định có được chứng minh bởi các đoạn văn bản đã truy xuất hay không, chấm theo thang 1 đến 5.</span></li>
<li>Groundedness Pro gives pass or fail and needs no judge model deployment.<span class="vi">Groundedness Pro trả về kết quả đạt/không đạt (pass/fail) và không cần triển khai mô hình giám khảo (judge model).</span></li>
<li>Safety evaluators, such as violence, protected material and indirect attack, need no model parameter.<span class="vi">Các bộ đánh giá an toàn (safety evaluators) như bạo lực (violence), tài liệu được bảo hộ (protected material) và tấn công gián tiếp (indirect attack) không cần truyền tham số mô hình.</span></li>
<li>The default pass threshold is 3 on the 1 to 5 scale.<span class="vi">Ngưỡng đạt (pass threshold) mặc định là 3 trên thang điểm từ 1 đến 5.</span></li>
</ul>
<h3>Evaluators for an agent<span class="vi">Bộ đánh giá dành cho Agent</span></h3>
<div class="tbl"><table><thead><tr><th>Evaluator<span class="vi">Bộ đánh giá</span></th><th>The question it answers<span class="vi">Câu hỏi mà nó trả lời</span></th></tr></thead><tbody>
<tr><td>Intent resolution<span class="vi">Intent resolution (Hiểu ý định)</span></td><td>Did the agent understand what the user wanted?<span class="vi">Agent có hiểu đúng điều người dùng muốn không?</span></td></tr>
<tr><td>Task adherence<span class="vi">Task adherence (Tuân thủ nhiệm vụ)</span></td><td>Did it follow its instructions?<span class="vi">Agent có tuân theo các hướng dẫn được giao không?</span></td></tr>
<tr><td>Task completion<span class="vi">Task completion (Hoàn thành nhiệm vụ)</span></td><td>Did it finish the job?<span class="vi">Agent có hoàn tất trọn vẹn công việc không?</span></td></tr>
<tr><td>Tool selection<span class="vi">Tool selection (Chọn công cụ)</span></td><td>Did it choose the right tool?<span class="vi">Agent có chọn đúng công cụ không?</span></td></tr>
<tr><td>Tool input accuracy<span class="vi">Tool input accuracy (Độ chính xác đầu vào công cụ)</span></td><td>Did it give the tool the right arguments?<span class="vi">Agent có truyền đúng tham số cho công cụ không?</span></td></tr>
<tr><td>Tool call accuracy<span class="vi">Tool call accuracy (Độ chính xác lệnh gọi công cụ)</span></td><td>Overall, were the calls right?<span class="vi">Nhìn chung, các lệnh gọi công cụ có chính xác không?</span></td></tr>
</tbody></table></div>
<ul>
<li>The setting for evaluation level is <span class="k">turn</span> (the default) or <span class="k">conversation</span>.<span class="vi">Mức độ đánh giá (evaluation level) được cấu hình là <span class="k">turn</span> (theo từng lượt — mặc định) hoặc <span class="k">conversation</span> (cả cuộc hội thoại).</span></li>
<li>Continuous evaluation scores a sample of live traffic. Alerts go through Azure Monitor.<span class="vi">Đánh giá liên tục (continuous evaluation) chấm điểm trên một mẫu lưu lượng thực tế; cảnh báo được gửi thông qua Azure Monitor.</span></li>
</ul>
<h3>Adding a critic step<span class="vi">Thêm bước tự kiểm duyệt (Critic step)</span></h3>
<p>A critic step means checking an answer before it is used. The agent generates an answer, an evaluator such as groundedness or task adherence checks it, and if it fails the answer is revised or handed to a person. A judge evaluator needs its own model deployment, except Groundedness Pro and the safety evaluators. The documentation favours evaluating before raising reasoning effort.<span class="vi">Bước kiểm duyệt (critic step) là kiểm tra câu trả lời trước khi đưa vào sử dụng. Agent tạo câu trả lời, một bộ đánh giá như groundedness hoặc task adherence kiểm tra lại, và nếu không đạt thì câu trả lời sẽ được chỉnh sửa hoặc chuyển cho con người xử lý. Bộ đánh giá dùng mô hình giám khảo (judge evaluator) cần một bản triển khai mô hình riêng, ngoại trừ Groundedness Pro và các safety evaluators. Tài liệu khuyến nghị nên đánh giá trước khi tăng reasoning_effort.</span></p>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"The model invents facts that are not in the retrieved passages." Groundedness, not relevance or coherence.<span class="vi">“Mô hình bịa ra thông tin không có trong các đoạn tài liệu đã truy xuất.” Chọn Groundedness, không chọn relevance hay coherence.</span></li>
<li>"You cannot deploy a judge model." Groundedness Pro or a safety evaluator.<span class="vi">“Bạn không thể triển khai thêm mô hình giám khảo (judge model).” Chọn Groundedness Pro hoặc safety evaluator.</span></li>
<li>"Did the agent call the right tool with the right arguments?" Tool call accuracy, tool selection and tool input accuracy.<span class="vi">“Agent có gọi đúng công cụ với đúng tham số không?” Dùng Tool call accuracy, Tool selection và Tool input accuracy.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Naming relevance or coherence for made-up content. Fabrication is a groundedness problem.<span class="vi">Chọn relevance hoặc coherence cho nội dung bịa đặt. Bịa thông tin là vấn đề của Groundedness.</span></li>
<li>Using coherence and fluency to judge tool use. They do not say whether tools were used correctly.<span class="vi">Dùng coherence và fluency để đánh giá việc gọi công cụ. Hai chỉ số này không cho biết công cụ có được dùng đúng hay không.</span></li>
<li>Calling the model twice on every request. That doubles cost before you know what is wrong.<span class="vi">Gọi mô hình hai lần cho mọi yêu cầu. Cách này làm chi phí tăng gấp đôi ngay cả trước khi bạn biết lỗi nằm ở đâu.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-n2">d2-n2</a> · <a href="practice.html#Q-d2-y1">d2-y1</a> · <a href="practice.html#Q-d2-q17">d2-q17</a> · <a href="{L}concepts/built-in-evaluators" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>

<section class="plain" id="p8">
<div class="eyebrow"><b>Lesson 8</b>Optimise and operationalise<span class="vi">Bài 8 · Tối ưu hóa và vận hành</span></div>
<h2>Tuning answers, tracing runs and routing between models<span class="vi">Tinh chỉnh câu trả lời, truy vết thực thi và định tuyến giữa các mô hình</span></h2>
<p><b>The problem.</b> Once an app works, you need to improve answers without spending too much, and you need to see what happened when something goes wrong.<span class="vi"><b>Vấn đề đặt ra.</b> Khi ứng dụng đã chạy được, bạn cần cải thiện chất lượng câu trả lời mà không tốn quá nhiều chi phí, đồng thời phải nhìn rõ chuyện gì đã xảy ra mỗi khi phát sinh sự cố.</span></p>
<h3>Tuning, in order<span class="vi">Tinh chỉnh theo đúng thứ tự</span></h3>
""" + flow(
        node("1. Prompt<span class='vi'>1. Tối ưu Prompt</span>", "Clear instructions and examples.<span class='vi'>Hướng dẫn rõ ràng và đưa thêm ví dụ minh họa.</span>"),
        node("2. Parameters<span class='vi'>2. Điều chỉnh tham số</span>", "Classic models: temperature and top_p. Reasoning models: <span class='k'>reasoning_effort</span> and <span class='k'>max_output_tokens</span>.<span class='vi'>Mô hình truyền thống: temperature và top_p. Reasoning models: <span class='k'>reasoning_effort</span> và <span class='k'>max_output_tokens</span>.</span>"),
        node("3. Measure first<span class='vi'>3. Đo lường trước</span>", "Raise effort only after evaluation shows a need.<span class='vi'>Chỉ tăng mức suy luận (effort) sau khi kết quả đánh giá cho thấy thực sự cần thiết.</span>", "check"),
    ) + """
<ul>
<li><span class="k">reasoning_effort</span> ranges from <span class="k">none</span> to <span class="k">max</span>, depending on the model.<span class="vi"><span class="k">reasoning_effort</span> có dải giá trị từ <span class="k">none</span> đến <span class="k">max</span>, tùy theo từng mô hình.</span></li>
<li><span class="k">max_output_tokens</span> includes reasoning tokens.<span class="vi"><span class="k">max_output_tokens</span> đã bao gồm cả reasoning tokens.</span></li>
<li>Parallel tool calls are not supported at <span class="k">minimal</span> effort.<span class="vi">Gọi nhiều công cụ song song (parallel tool calls) không được hỗ trợ ở mức <span class="k">minimal</span> effort.</span></li>
</ul>
<h3>Tracing with Application Insights<span class="vi">Truy vết (Tracing) với Application Insights</span></h3>
<p>Application Insights is Azure's monitoring service. Connect it to the project, and traces appear with no code change.<span class="vi">Application Insights là dịch vụ giám sát của Azure. Chỉ cần kết nối nó với dự án Foundry, các dấu vết (traces) sẽ tự động xuất hiện mà không cần sửa mã nguồn.</span></p>
""" + flow(
        node("Connect<span class='vi'>Kết nối</span>", "Link Application Insights to the project.<span class='vi'>Liên kết Application Insights với dự án.</span>"),
        node("Server-side traces<span class='vi'>Trace phía máy chủ</span>", "They appear on their own and show in the portal for 90 days.<span class='vi'>Tự động xuất hiện và được hiển thị trên cổng portal trong 90 ngày.</span>"),
        node("Optional<span class='vi'>Tùy chọn mở rộng</span>", "Add client-side spans in code for more detail.<span class='vi'>Thêm các client-side spans trong mã nguồn nếu cần chi tiết sâu hơn.</span>"),
    ) + """
<ul>
<li>Tracing is generally available for prompt and hosted agents. It is preview for workflow and external agents.<span class="vi">Tracing đã phát hành chính thức (GA) cho Prompt agents và Hosted agents; vẫn đang ở bản preview cho workflow agents và external agents.</span></li>
<li>Querying traces needs the Log Analytics Reader role.<span class="vi">Việc truy vấn traces yêu cầu vai trò Log Analytics Reader.</span></li>
</ul>
<h3>Model router<span class="vi">Bộ định tuyến mô hình (Model router)</span></h3>
<p>A model router picks among several models for you. It has Balanced, Quality and Cost modes, and it uses the context window of the smallest model in the group. Rules-first logic means you write fixed rules for the clear cases and use a model only where rules cannot decide.<span class="vi">Model router tự động chọn mô hình phù hợp trong nhóm nhiều mô hình thay cho bạn. Nó có ba chế độ Balanced (cân bằng), Quality (chất lượng) và Cost (chi phí), và sử dụng cửa sổ ngữ cảnh (context window) của mô hình nhỏ nhất trong nhóm. Logic ưu tiên quy tắc (rules-first logic) nghĩa là bạn viết quy tắc cố định cho các trường hợp rõ ràng và chỉ gọi mô hình khi quy tắc không thể tự quyết định.</span></p>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Answers are weak. What first?" Improve the prompt and measure, before raising reasoning effort.<span class="vi">“Câu trả lời còn yếu. Nên làm gì trước tiên?” Cải thiện prompt và đo lường trước khi tăng reasoning_effort.</span></li>
<li>"You need traces and the question says no code changes." Connect Application Insights.<span class="vi">“Bạn cần thu thập traces và đề bài yêu cầu không sửa mã nguồn.” Kết nối Application Insights.</span></li>
<li>"Who can query traces?" A person with Log Analytics Reader.<span class="vi">“Ai có quyền truy vấn traces?” Người được gán vai trò Log Analytics Reader.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Lỗi cần tránh</span></h4><ul>
<li>Raising effort before measuring. It is the costly answer.<span class="vi">Tăng reasoning_effort trước khi đo lường. Đây là phương án gây tốn kém không cần thiết.</span></li>
<li>Choosing "add OpenTelemetry spans in code" when the question says no code changes.<span class="vi">Chọn “thêm OpenTelemetry spans vào mã nguồn” khi câu hỏi nêu rõ không được sửa code.</span></li>
<li>Assuming tracing is generally available for every agent type. Workflow and external agents are preview.<span class="vi">Giả định rằng tracing đã phát hành chính thức (GA) cho mọi loại agent. Workflow agents và external agents mới chỉ ở bản preview.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d2-q12">d2-q12</a> · <a href="practice.html#Q-d2-q17">d2-q17</a> · <a href="practice.html#Q-d2-q15">d2-q15</a> · <a href="{L}openai/how-to/reasoning" target="_blank" rel="noopener">Microsoft Learn: reasoning</a> · <a href="{L}observability/how-to/trace-agent-setup" target="_blank" rel="noopener">Microsoft Learn: tracing</a><span class="vi">Luyện tập câu hỏi liên quan và xem tài liệu Microsoft Learn ở các liên kết trên.</span></p>
</section>
""".replace("{L}", L)
    return s
