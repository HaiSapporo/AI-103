"""Agent TCO calculator: itemised daily bill for running a Foundry agent, all-agent vs hybrid design, with business value.
Defaults = the worked claims-assistant example."""

BODY = '''<div class="eyebrow"><b>Cost</b>Total cost of ownership<span class="vi">Chi phí · Tổng chi phí sở hữu (TCO)</span></div>
<h1>What does an agent <span>cost to run?</span><span class="vi">Chi phí vận hành một agent là bao nhiêu?</span></h1>
<p class="lede">What the claims agent does, why only part of it needs an agentic loop, and an itemised daily bill from users and turns down to tokens, search, hosting and people. <em>Change any input; every line recalculates.</em><span class="vi">Trợ lý xử lý bồi thường làm gì, vì sao chỉ một phần cần agentic loop, và hóa đơn chi tiết hằng ngày từ số người dùng và lượt hội thoại đến token, tìm kiếm, lưu trữ (hosting) và nhân sự. <em>Thay đổi bất kỳ thông số nào; mọi dòng sẽ tự động tính lại.</em></span></p>
<div class="frame"><b>The example:</b> a claims assistant over 18,000 policy PDFs with an MCP server for claims data; 2,000 conversations a day, 6 turns each. Compare two designs:
<b>All-agent</b> sends every turn to the agent. <b>Hybrid</b> sorts each turn first: fixed flows (claim status, forms, payouts) use no model, policy questions go to a RAG workflow, and only mixed, multi-step questions reach the agent.
Prices are USD list prices for Global Standard; lines marked <i>est.</i> are estimates. Check your region in the <a href="https://azure.microsoft.com/pricing/calculator/" target="_blank" rel="noopener">Azure pricing calculator</a> before budgeting.<span class="vi"><b>Ví dụ minh họa:</b> trợ lý bồi thường trên 18.000 file PDF hợp đồng bảo hiểm cùng một MCP server truy xuất dữ liệu bồi thường; 2.000 cuộc hội thoại mỗi ngày, mỗi cuộc 6 lượt. So sánh hai thiết kế: <b>All-agent (toàn bộ dùng agent)</b> gửi mọi lượt hội thoại đến agent. <b>Hybrid (kết hợp)</b> phân loại từng lượt trước: các luồng cố định (trạng thái bồi thường, biểu mẫu, chi trả) không dùng mô hình, câu hỏi về điều khoản hợp đồng đi qua RAG workflow, và chỉ những câu hỏi hỗn hợp, nhiều bước mới đi tới agent. Giá niêm yết tính bằng USD theo gói Global Standard; các dòng đánh dấu <i>est.</i> là ước tính. Hãy kiểm tra khu vực (region) của bạn trên <a href="https://azure.microsoft.com/pricing/calculator/" target="_blank" rel="noopener">Azure pricing calculator</a> trước khi lập ngân sách.</span></div>

<nav class="tco-toc"><a href="#what">1 · What the agent does<span class="vi">1 · Agent làm gì</span></a><a href="#sort">2 · How the sorting step decides<span class="vi">2 · Bước phân loại quyết định ra sao</span></a><a href="#value">3 · How it helps the business<span class="vi">3 · Giá trị cho doanh nghiệp</span></a><a href="#loop">4 · Why the loop is a must (and where it isn't)<span class="vi">4 · Khi nào cần vòng lặp (và khi nào không)</span></a><a href="#calc">5 · Cost calculator<span class="vi">5 · Bảng tính chi phí</span></a></nav>

<h2 id="what">1 · What the agent does<span class="vi">1 · Agent làm gì</span></h2>
<p>Contoso's customers contact the claims assistant through the support web app. Every message is sorted first, then handled by the cheapest path that can do the job safely. Only one path is an agent.<span class="vi">Khách hàng của Contoso liên hệ với trợ lý bồi thường thông qua ứng dụng web hỗ trợ. Mỗi tin nhắn đều được phân loại trước, sau đó xử lý bằng lộ trình ít tốn kém nhất nhưng vẫn đảm bảo an toàn. Chỉ duy nhất một lộ trình là agent.</span></p>
<div class="frame"><b>"No model" means no model writes the answer.</b> Recognising the request can need a small model: "any news on my roof thing?" won't match a pattern, so the sorting step may use gpt-5-nano to label it <i>status</i>. That model can only pick a label from a fixed list. After that, code does everything: it finds the claim from the signed-in session, reads the claims system, and fills a reply template. <b>A model may recognise the request; code decides and answers.</b> A wrong label costs a re-route; a made-up claim fact would cost trust.<span class="vi"><b>"Không dùng mô hình" (No model) nghĩa là không có mô hình nào viết câu trả lời.</b> Việc nhận diện yêu cầu vẫn có thể cần một mô hình nhỏ: câu "có tin gì về vụ mái nhà của tôi không?" sẽ không khớp với mẫu từ khóa cố định, nên bước phân loại có thể dùng gpt-5-nano để gắn nhãn <i>status</i>. Mô hình đó chỉ được chọn một nhãn trong danh sách cố định. Sau đó, mã nguồn làm toàn bộ phần còn lại: tìm hồ sơ bồi thường từ phiên đã đăng nhập, đọc hệ thống bồi thường và điền vào mẫu trả lời. <b>Mô hình có thể nhận diện yêu cầu; mã nguồn mới là bên quyết định và trả lời.</b> Gắn sai nhãn chỉ tốn một lần định tuyến lại; nhưng bịa đặt thông tin bồi thường sẽ làm mất lòng tin.</span></div>
<figure class="mg-fig"><div class="mg-scroll">
<svg class="flow" viewBox="0 0 900 370" role="img" aria-label="Hybrid design: every customer message goes through a sorting step to one of three paths. Fixed flows handle status, forms and payouts with adjuster approval; a RAG workflow answers policy questions; the agent loop handles mixed, multi-step questions. All paths reply to the customer.">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="fl-head"/></marker></defs>
<rect x="16" y="150" width="130" height="64" rx="10" class="fl-box"/><text x="81" y="178" text-anchor="middle" class="fl-t">Customer</text><text x="81" y="196" text-anchor="middle" class="fl-s">message</text>
<rect x="186" y="150" width="150" height="64" rx="10" class="fl-box"/><text x="261" y="178" text-anchor="middle" class="fl-t">Sorting step</text><text x="261" y="196" text-anchor="middle" class="fl-s">rules or gpt-5-nano</text>
<line x1="146" y1="182" x2="184" y2="182" class="fl-line" marker-end="url(#ah)"/>
<rect x="420" y="20" width="230" height="84" rx="10" class="fl-box"/><text x="535" y="48" text-anchor="middle" class="fl-t">Fixed flows</text><text x="535" y="68" text-anchor="middle" class="fl-s">status · forms · payouts</text><text x="535" y="86" text-anchor="middle" class="fl-s">no model decides</text>
<rect x="420" y="140" width="230" height="84" rx="10" class="fl-box"/><text x="535" y="168" text-anchor="middle" class="fl-t">RAG workflow</text><text x="535" y="188" text-anchor="middle" class="fl-s">search policies → answer</text><text x="535" y="206" text-anchor="middle" class="fl-s">with citations</text>
<rect x="420" y="260" width="230" height="96" rx="10" class="fl-box fl-agent"/><text x="535" y="286" text-anchor="middle" class="fl-t">Agent loop</text><text x="535" y="306" text-anchor="middle" class="fl-s">plan → call tool → observe</text><text x="535" y="324" text-anchor="middle" class="fl-s">→ repeat (max 8 steps)</text><text x="535" y="342" text-anchor="middle" class="fl-s">or hand off to a person</text>
<path d="M336,170 C380,170 380,62 418,62" class="fl-line" marker-end="url(#ah)"/><text x="350" y="104" class="fl-l">45%</text>
<line x1="336" y1="182" x2="418" y2="182" class="fl-line" marker-end="url(#ah)"/><text x="364" y="176" class="fl-l">35%</text>
<path d="M336,196 C380,196 380,308 418,308" class="fl-line fl-agentline" marker-end="url(#ah)"/><text x="350" y="268" class="fl-l">20%</text>
<rect x="720" y="150" width="164" height="64" rx="10" class="fl-box"/><text x="802" y="178" text-anchor="middle" class="fl-t">Reply</text><text x="802" y="196" text-anchor="middle" class="fl-s">to the customer</text>
<line x1="650" y1="182" x2="718" y2="182" class="fl-line" marker-end="url(#ah)"/>
<path d="M650,62 C690,62 690,170 718,170" class="fl-line" marker-end="url(#ah)"/>
<path d="M650,308 C690,308 690,196 718,196" class="fl-line" marker-end="url(#ah)"/>
<rect x="720" y="20" width="164" height="64" rx="10" class="fl-box fl-human"/><text x="802" y="48" text-anchor="middle" class="fl-t">Adjuster</text><text x="802" y="66" text-anchor="middle" class="fl-s">approves payouts</text>
<line x1="650" y1="40" x2="718" y2="40" class="fl-line" marker-end="url(#ah)"/>
</svg></div>
<figcaption>Every message is sorted first. Fixed flows and the RAG workflow handle about 80% of turns; only mixed, multi-step questions reach the agent loop. Payouts always go through a fixed flow and an adjuster, never through the agent alone.<span class="vi">Mỗi tin nhắn đều được phân loại trước. Các luồng cố định (fixed flows) và RAG workflow xử lý khoảng 80% lượt hội thoại; chỉ những câu hỏi hỗn hợp, nhiều bước mới đi vào vòng lặp agent (agent loop). Các khoản chi trả luôn đi qua luồng cố định và được giám định viên (adjuster) phê duyệt, không bao giờ để agent tự thực hiện.</span></figcaption></figure>

<div class="tbl"><table><thead><tr><th>Path<span class="vi">Lộ trình</span></th><th>A customer says…<span class="vi">Khách hàng nói…</span></th><th>What happens<span class="vi">Điều gì xảy ra</span></th><th>Tools and model<span class="vi">Công cụ và mô hình</span></th></tr></thead><tbody>
<tr><td><b>Fixed flow:</b> status<span class="vi"><b>Luồng cố định:</b> trạng thái</span></td><td>"Where's my claim?"<span class="vi">"Hồ sơ bồi thường của tôi đến đâu rồi?"</span></td><td>The customer is already signed in, so the flow calls <span class="k">get_claim</span> and fills a reply template: stage, next step, expected date.<span class="vi">Khách hàng đã đăng nhập sẵn, nên luồng gọi <span class="k">get_claim</span> rồi điền vào mẫu trả lời: giai đoạn hiện tại, bước tiếp theo, ngày dự kiến.</span></td><td><span class="k">get_claim</span> + a reply template; no model writes the answer<span class="vi"><span class="k">get_claim</span> + mẫu trả lời cố định; không có mô hình nào viết câu trả lời</span></td></tr>
<tr><td><b>Fixed flow:</b> missing details<span class="vi"><b>Luồng cố định:</b> bổ sung hồ sơ</span></td><td>"Here are the photos and the plumber's invoice."<span class="vi">"Đây là ảnh chụp và hóa đơn thợ sửa ống nước."</span></td><td>A form checks which required fields and documents are still missing and asks only for those. A small model pulls dates and amounts out of free text.<span class="vi">Biểu mẫu kiểm tra các trường bắt buộc và giấy tờ còn thiếu, rồi chỉ hỏi đúng phần thiếu. Một mô hình nhỏ trích xuất ngày tháng và số tiền từ văn bản tự do.</span></td><td><span class="k">list_documents</span>; gpt-5-nano for extraction<span class="vi"><span class="k">list_documents</span>; dùng gpt-5-nano để trích xuất</span></td></tr>
<tr><td><b>Fixed flow:</b> payout<span class="vi"><b>Luồng cố định:</b> chi trả</span></td><td>"Can you pay the €640 for the plumber?"<span class="vi">"Bên bạn có thể thanh toán €640 tiền thợ sửa ống nước không?"</span></td><td>Rules check eligibility and the amount against the policy limit, then create a payout request that an adjuster approves in Teams.<span class="vi">Các quy tắc kiểm tra điều kiện hưởng và đối chiếu số tiền với hạn mức hợp đồng, sau đó tạo yêu cầu chi trả để giám định viên phê duyệt trên Teams.</span></td><td><span class="k">issue_payout</span> behind human approval; rules decide, no model<span class="vi"><span class="k">issue_payout</span> có bước duyệt của con người; quy tắc quyết định, không dùng mô hình</span></td></tr>
<tr><td><b>RAG workflow</b><span class="vi"><b>RAG workflow</b></span></td><td>"Am I covered if a pipe bursts while I'm on holiday?"<span class="vi">"Tôi có được bảo hiểm nếu đường ống vỡ khi đang đi nghỉ mát không?"</span></td><td>Search the policy wording (hybrid search plus semantic ranker), answer only from the retrieved clauses, and cite them.<span class="vi">Tìm kiếm nội dung hợp đồng (Hybrid search kết hợp Semantic ranker), chỉ trả lời dựa trên các điều khoản truy xuất được và trích dẫn nguồn rõ ràng.</span></td><td>AI Search; gpt-5-mini<span class="vi">Azure AI Search; gpt-5-mini</span></td></tr>
<tr><td><b>Agent loop</b><span class="vi"><b>Vòng lặp agent</b></span></td><td>"Why did you only pay part of my roof claim, and what do I need to send to get the rest?"<span class="vi">"Tại sao bên bạn chỉ chi trả một phần hồ sơ mái nhà của tôi, và tôi cần gửi gì để nhận phần còn lại?"</span></td><td>The next step depends on what each step finds; see the trace below.<span class="vi">Bước tiếp theo phụ thuộc vào kết quả tìm được ở từng bước trước; xem diễn tiến chi tiết bên dưới.</span></td><td><span class="k">get_claim</span>, <span class="k">list_documents</span>, policy search, hand-off; gpt-5-mini (gpt-5 if evaluations demand)<span class="vi"><span class="k">get_claim</span>, <span class="k">list_documents</span>, tìm kiếm hợp đồng, chuyển nhân viên; gpt-5-mini (dùng gpt-5 nếu kết quả đánh giá yêu cầu)</span></td></tr>
</tbody></table></div>

<h2 id="sort">2 · How the sorting step decides<span class="vi">2 · Bước phân loại quyết định ra sao</span></h2>
<p>The sorting step (also called an <b>intent router</b> or <b>triage step</b>) is a small piece of your application code that labels each customer message and sends it to a path. It isn't Foundry's model router: that picks <i>which model</i> answers; this picks <i>which path</i> handles the message. It tries the cheapest signal first, and the first confident layer wins.<span class="vi">Bước phân loại (còn gọi là <b>intent router</b> hay <b>bước sàng lọc/triage</b>) là một đoạn mã nhỏ trong ứng dụng của bạn dùng để gắn nhãn từng tin nhắn khách hàng và chuyển sang lộ trình phù hợp. Đây không phải model router của Microsoft Foundry: model router chọn <i>mô hình nào</i> trả lời, còn bước này chọn <i>lộ trình nào</i> xử lý tin nhắn. Hệ thống thử tín hiệu ít tốn kém nhất trước, và tầng đầu tiên đủ độ tin cậy sẽ quyết định.</span></p>
<div class="cgrid">
<div class="box"><h4>Layer 1 · Signals, no model<span class="vi">Tầng 1 · Tín hiệu trực tiếp, không dùng mô hình</span></h4><ul>
<li><b>Show it before they ask:</b> a signed-in customer with an open claim sees a status card first, so most "where is my claim" questions are never typed.<span class="vi"><b>Hiển thị trước khi khách hỏi:</b> khách đã đăng nhập có hồ sơ đang mở sẽ thấy thẻ trạng thái ngay lập tức, nên phần lớn câu hỏi "hồ sơ của tôi đến đâu rồi" thậm chí không cần gõ ra.</span></li>
<li><b>Buttons:</b> "Check my claim", "Upload documents", "Talk to someone" route directly.<span class="vi"><b>Nút bấm:</b> "Kiểm tra hồ sơ", "Tải tài liệu lên", "Gặp nhân viên" định tuyến thẳng đến luồng tương ứng.</span></li>
<li><b>State:</b> a form half filled → the next message continues the form; a payout awaiting approval → status questions go to the status flow.<span class="vi"><b>Trạng thái phiên:</b> biểu mẫu đang điền dở → tin nhắn kế tiếp tiếp tục điền biểu mẫu; khoản chi trả đang chờ duyệt → câu hỏi trạng thái đi thẳng vào luồng trạng thái.</span></li>
<li><b>Patterns:</b> a claim number plus "where" or "status" → status flow; "human", "complaint" → a person.<span class="vi"><b>Mẫu từ khóa:</b> mã hồ sơ kèm từ "where" hoặc "status" → luồng trạng thái; từ khóa "human", "complaint" → chuyển nhân viên.</span></li></ul></div>
<div class="box"><h4>Layer 2 · A small model labels it<span class="vi">Tầng 2 · Mô hình nhỏ gắn nhãn</span></h4><p>Only when Layer 1 can't decide. gpt-5-nano reads the message and the last few turns, with 2–3 examples per label, and must return a label from a fixed list (structured outputs):<span class="vi">Chỉ dùng khi Tầng 1 chưa quyết định được. gpt-5-nano đọc tin nhắn cùng vài lượt gần nhất, kèm 2–3 ví dụ cho mỗi nhãn, và bắt buộc trả về một nhãn trong danh sách cố định (structured outputs):</span></p>
<pre class="tco-code">{ "route": "status | provide_details | payout |
           policy_question | complex | human | out_of_scope",
  "confidence": 0.0-1.0,
  "multiple_intents": true | false }</pre></div>
</div>
<div class="tbl"><table><thead><tr><th>Layer 3 · When it's unsure<span class="vi">Tầng 3 · Khi chưa chắc chắn</span></th><th>Route<span class="vi">Lộ trình</span></th><th>Why<span class="vi">Lý do</span></th></tr></thead><tbody>
<tr><td>Confidence below about 0.7<span class="vi">Độ tin cậy dưới khoảng 0,7</span></td><td>Agent, or one clarifying question<span class="vi">Chuyển sang agent, hoặc hỏi lại một câu làm rõ</span></td><td>Better to over-serve than answer the wrong question<span class="vi">Thà xử lý dư sức còn hơn trả lời sai câu hỏi</span></td></tr>
<tr><td>Several questions in one message<span class="vi">Nhiều câu hỏi trong cùng một tin nhắn</span></td><td>Agent<span class="vi">Agent</span></td><td>Mixed questions are exactly its job<span class="vi">Câu hỏi hỗn hợp chính là việc dành cho agent</span></td></tr>
<tr><td>Asks for a person, angry, or complaining<span class="vi">Yêu cầu gặp người thật, bức xúc hoặc khiếu nại</span></td><td>Human hand-off<span class="vi">Chuyển nhân viên xử lý</span></td><td>Never trap a customer in automation<span class="vi">Không bao giờ giữ chân khách hàng trong hệ thống tự động</span></td></tr>
<tr><td>Off-topic<span class="vi">Ngoài phạm vi hỗ trợ</span></td><td>Polite fixed reply<span class="vi">Câu trả lời cố định lịch sự</span></td><td>Don't spend tokens<span class="vi">Tránh tốn token không cần thiết</span></td></tr>
<tr><td>Medium confidence on a fixed-flow route<span class="vi">Độ tin cậy mức trung bình cho một luồng cố định</span></td><td>Confirm with buttons: "Do you want the status of claim CL-88213?"<span class="vi">Xác nhận bằng nút bấm: "Bạn muốn xem trạng thái hồ sơ CL-88213 phải không?"</span></td><td>One tap turns the model's guess into a deterministic step<span class="vi">Một cú chạm biến phỏng đoán của mô hình thành bước tất định</span></td></tr>
</tbody></table></div>
<div class="tbl"><table><thead><tr><th>Example message<span class="vi">Tin nhắn ví dụ</span></th><th>Decided by<span class="vi">Bên quyết định</span></th><th>Route<span class="vi">Lộ trình</span></th></tr></thead><tbody>
<tr><td>Taps "Check my claim"<span class="vi">Nhấn nút "Check my claim"</span></td><td>Layer 1: button<span class="vi">Tầng 1: nút bấm</span></td><td>Fixed flow: status<span class="vi">Luồng cố định: trạng thái</span></td></tr>
<tr><td>"CL-88213 where is it now?"<span class="vi">"CL-88213 giờ đến đâu rồi?"</span></td><td>Layer 1: pattern<span class="vi">Tầng 1: mẫu từ khóa</span></td><td>Fixed flow: status<span class="vi">Luồng cố định: trạng thái</span></td></tr>
<tr><td>"Here's the plumber's invoice" (form in progress)<span class="vi">"Đây là hóa đơn thợ sửa ống nước" (đang điền dở biểu mẫu)</span></td><td>Layer 1: state<span class="vi">Tầng 1: trạng thái phiên</span></td><td>Fixed flow: details<span class="vi">Luồng cố định: bổ sung hồ sơ</span></td></tr>
<tr><td>"Am I covered if a pipe bursts while I'm away?"<span class="vi">"Tôi có được bảo hiểm nếu ống nước vỡ lúc vắng nhà không?"</span></td><td>Layer 2: policy_question, 0.93<span class="vi">Tầng 2: policy_question, độ tin cậy 0,93</span></td><td>RAG workflow<span class="vi">RAG workflow</span></td></tr>
<tr><td>"Why did you only pay part of my roof claim, and what do I send?"<span class="vi">"Tại sao chỉ chi trả một phần hồ sơ mái nhà, và tôi cần gửi gì thêm?"</span></td><td>Layer 2: complex, multiple intents<span class="vi">Tầng 2: complex, nhiều ý định</span></td><td>Agent loop<span class="vi">Vòng lặp agent</span></td></tr>
<tr><td>"This is the third time I've asked. I want to complain."<span class="vi">"Đây là lần thứ ba tôi hỏi rồi. Tôi muốn khiếu nại."</span></td><td>Layer 1: pattern<span class="vi">Tầng 1: mẫu từ khóa</span></td><td>Human hand-off<span class="vi">Chuyển nhân viên</span></td></tr>
</tbody></table></div>
<div class="frame"><b>Mistakes don't cost the same.</b> A simple question sent to the agent is answered correctly at a few cents more. A complex question sent to a fixed flow gets a canned reply that misses the point: a frustrated customer, a call, maybe a complaint. So when unsure, lean toward the agent, and give every path a way back: a fixed flow escalates to the agent when the customer says "that's not what I asked", and the RAG workflow escalates when no retrieved passage scores as relevant.<br><br><b>Prove it before launch:</b> label about 500 real messages with the right route, measure accuracy per route and which routes get confused, and watch the expensive mistake above all. After launch, sample routed messages weekly; phrasing shifts, for example during a storm.<br><br><b>Where it runs:</b> your application code (a few lines calling gpt-5-nano), or the first branching node of an Agent Framework workflow. Fixed flows are ordinary code; the agent is a Foundry prompt agent.<span class="vi"><b>Chi phí của các sai sót không giống nhau.</b> Một câu hỏi đơn giản bị chuyển nhầm sang agent vẫn được trả lời đúng, chỉ tốn thêm vài xu. Ngược lại, một câu hỏi phức tạp rơi vào luồng cố định sẽ nhận câu trả lời mẫu lạc đề: khách hàng bực bội, gọi tổng đài, thậm chí khiếu nại. Vì vậy, khi không chắc chắn, hãy ưu tiên đẩy sang agent và thiết kế lối thoát cho mọi lộ trình: luồng cố định tự chuyển lên agent khi khách nói "không phải thứ tôi hỏi", còn RAG workflow chuyển lên agent khi không có đoạn văn bản truy xuất nào đạt ngưỡng liên quan.<br><br><b>Kiểm chứng trước khi triển khai:</b> gắn nhãn đúng lộ trình cho khoảng 500 tin nhắn thực tế, đo độ chính xác theo từng lộ trình xem những lộ trình nào hay nhầm lẫn với nhau, và đặc biệt theo dõi loại lỗi tốn kém kể trên. Sau khi chạy thật, lấy mẫu tin nhắn đã định tuyến hằng tuần vì cách diễn đạt của khách hàng sẽ thay đổi, chẳng hạn trong mùa bão.<br><br><b>Nơi chạy bước phân loại:</b> ngay trong mã nguồn ứng dụng của bạn (chỉ vài dòng gọi gpt-5-nano), hoặc tại nút phân nhánh đầu tiên của một workflow trong Agent Framework. Các luồng cố định là mã nguồn thông thường; còn agent là một Prompt agent trên Microsoft Foundry.</span></div>

<h2 id="value">3 · How it helps the business<span class="vi">3 · Giá trị mang lại cho doanh nghiệp</span></h2>
<div class="tbl"><table><thead><tr><th>Who<span class="vi">Đối tượng</span></th><th>Before<span class="vi">Trước khi có trợ lý</span></th><th>With the assistant<span class="vi">Khi có trợ lý</span></th><th>Measure it with<span class="vi">Chỉ số đo lường</span></th></tr></thead><tbody>
<tr><td><b>Customers</b><span class="vi"><b>Khách hàng</b></span></td><td>Phone queues of 20+ minutes during storms; office hours only<span class="vi">Chờ điện thoại hơn 20 phút khi có bão; chỉ hỗ trợ giờ hành chính</span></td><td>Answers at any hour, in their language, with the policy clause quoted<span class="vi">Được trả lời bất cứ lúc nào, đúng ngôn ngữ của họ, kèm trích dẫn điều khoản hợp đồng</span></td><td>Satisfaction score, time to first answer<span class="vi">Điểm hài lòng, thời gian nhận phản hồi đầu tiên</span></td></tr>
<tr><td><b>Contact centre</b><span class="vi"><b>Tổng đài hỗ trợ</b></span></td><td>Five times the calls during storms; temporary staff hired at short notice<span class="vi">Cuộc gọi tăng gấp 5 lần khi có bão; phải tuyển gấp nhân sự thời vụ</span></td><td>Status and policy questions resolved without a person; peaks absorbed without hiring<span class="vi">Câu hỏi trạng thái và điều khoản được xử lý tự động; gánh được lưu lượng đỉnh mà không cần tuyển thêm người</span></td><td>Calls avoided, share resolved without a person<span class="vi">Số cuộc gọi giảm được, tỷ lệ giải quyết không cần nhân viên</span></td></tr>
<tr><td><b>Claims handlers</b><span class="vi"><b>Nhân viên xử lý bồi thường</b></span></td><td>Days of emails chasing missing documents<span class="vi">Mất nhiều ngày gửi email nhắc bổ sung giấy tờ thiếu</span></td><td>Missing details collected at the first contact; claims arrive complete<span class="vi">Thông tin thiếu được thu thập ngay từ lần liên hệ đầu tiên; hồ sơ đến tay đã đầy đủ</span></td><td>Time from first report to a handler's decision<span class="vi">Thời gian từ lúc báo tin đến khi nhân viên ra quyết định</span></td></tr>
<tr><td><b>Adjusters</b><span class="vi"><b>Giám định viên</b></span></td><td>Look-ups and explanations take time from decisions<span class="vi">Mất thời gian tra cứu và giải thích thay vì ra quyết định</span></td><td>Their time goes to approvals and real edge cases<span class="vi">Tập trung thời gian cho việc phê duyệt và các ca phức tạp thực sự</span></td><td>Approvals per adjuster per day<span class="vi">Số hồ sơ được duyệt mỗi giám định viên mỗi ngày</span></td></tr>
<tr><td><b>Compliance</b><span class="vi"><b>Tuân thủ pháp chế</b></span></td><td>Explanations vary by agent and aren't recorded<span class="vi">Cách giải thích khác nhau tùy từng nhân viên và không được lưu vết</span></td><td>Every coverage answer cites the clause and is traced<span class="vi">Mọi câu trả lời về phạm vi bảo hiểm đều trích dẫn điều khoản và có lưu trace đầy đủ</span></td><td>Complaints about wrong answers, audit sample pass rate<span class="vi">Khiếu nại về trả lời sai, tỷ lệ đạt kiểm toán mẫu</span></td></tr>
<tr><td><b>Finance</b><span class="vi"><b>Tài chính</b></span></td><td>Cost per call from the contact centre<span class="vi">Chi phí cho từng cuộc gọi tại tổng đài</span></td><td>A few cents per conversation; see the calculator<span class="vi">Chỉ vài xu mỗi cuộc hội thoại; xem bảng tính bên dưới</span></td><td>Total cost per resolved conversation<span class="vi">Tổng chi phí trên mỗi cuộc hội thoại giải quyết xong</span></td></tr>
</tbody></table></div>
<div class="frame"><b>Be honest about where the value comes from:</b> storm-peak capacity, calls avoided and cited answers come mostly from the fixed flows and the RAG workflow. The agent loop adds value for the complex 20%: questions that today need a handler to piece together the claim, the documents and the policy. Those are also the calls that take longest and generate complaints, which is why it's worth doing well.<span class="vi"><b>Thẳng thắn về nguồn gốc giá trị:</b> khả năng chịu tải mùa bão, số cuộc gọi giảm được và các câu trả lời có trích dẫn chủ yếu đến từ các luồng cố định và RAG workflow. Vòng lặp agent tạo giá trị cho 20% trường hợp phức tạp: những câu hỏi hiện cần nhân viên ghép nối thông tin giữa hồ sơ bồi thường, tài liệu đính kèm và điều khoản hợp đồng. Đó cũng là các cuộc gọi tốn thời gian nhất và dễ phát sinh khiếu nại nhất, nên rất đáng đầu tư làm cho chuẩn.</span></div>

<h2 id="loop">4 · Why the agentic loop is a must here, and only here<span class="vi">4 · Vì sao agentic loop là bắt buộc ở đây, và chỉ ở đây</span></h2>
<p>The question: <i>"Why did you only pay part of my roof claim, and what do I need to send to get the rest?"</i> Here's what the agent does, step by step.<span class="vi">Câu hỏi: <i>"Tại sao bên bạn chỉ chi trả một phần hồ sơ mái nhà của tôi, và tôi cần gửi gì để nhận phần còn lại?"</i> Dưới đây là những gì agent thực hiện theo từng bước.</span></p>
<ol class="tco-trace">
<li><span class="k">get_claim(CL-88213)</span> → roof claim, €2,400 claimed, €900 paid. Exclusion code <b>WR-3</b> applied to the rest. <em>The agent now knows which clause matters, which it couldn't know before this call.</em><span class="vi"><span class="k">get_claim(CL-88213)</span> → hồ sơ mái nhà, yêu cầu €2.400, đã chi trả €900. Phần còn lại áp dụng mã loại trừ <b>WR-3</b>. <em>Lúc này agent mới biết điều khoản nào liên quan — điều nó không thể biết trước khi gọi công cụ này.</em></span></li>
<li><b>Search policies</b> for clause WR-3 → "Gradual deterioration and wear and tear are excluded, unless the damage was caused by a single sudden event, such as a storm, evidenced at the time." <em>Now it knows what evidence would change the outcome.</em><span class="vi"><b>Tìm kiếm điều khoản hợp đồng</b> cho mã WR-3 → "Hao mòn tự nhiên và xuống cấp dần bị loại trừ, trừ khi hư hại do một sự kiện đột ngột duy nhất như bão gây ra và có bằng chứng tại thời điểm xảy ra." <em>Lúc này agent biết cần bằng chứng nào để thay đổi kết quả.</em></span></li>
<li><span class="k">list_documents(CL-88213)</span> → three photos (no dates in their data) and a roofer's quote that says "old flashing". No storm report, no dated photos. <em>Now it knows exactly what's missing.</em><span class="vi"><span class="k">list_documents(CL-88213)</span> → ba ảnh chụp (không có ngày trong metadata) và báo giá thợ mái ghi "viền tôn cũ". Không có báo cáo bão, không có ảnh ghi ngày. <em>Lúc này agent biết chính xác đang thiếu gì.</em></span></li>
<li><b>Decide</b>: the gap is evidence of a sudden event. The quote's wording supports the exclusion, so the agent mustn't promise anything. It explains clause WR-3 in plain words, quotes it, and asks for <b>dated photos from the storm night or a roofer's statement that the damage was storm-related</b>. It offers to hand the claim to a handler.<span class="vi"><b>Ra quyết định</b>: điểm thiếu là bằng chứng về sự kiện đột ngột. Câu chữ trong báo giá lại củng cố lý do loại trừ, nên agent không được hứa hẹn điều gì. Agent giải thích điều khoản WR-3 bằng ngôn ngữ dễ hiểu, trích dẫn nguyên văn và đề nghị bổ sung <b>ảnh chụp có ghi ngày từ đêm bão hoặc xác nhận của thợ mái rằng hư hại do bão gây ra</b>, đồng thời đề nghị chuyển hồ sơ cho nhân viên xử lý.</span></li>
</ol>
<p>A different customer asking the same question would take a different path: a payout cap instead of an exclusion (search the limits clause, no documents needed), or a document already uploaded but unread (no request, hand straight to a handler). <b>The steps can't be written down in advance</b>, because each one depends on what the last one returned.<span class="vi">Một khách hàng khác hỏi đúng câu đó có thể đi theo nhánh hoàn toàn khác: gặp trần chi trả thay vì điều khoản loại trừ (tìm điều khoản hạn mức, không cần thêm giấy tờ), hoặc tài liệu đã tải lên nhưng chưa được xem (không yêu cầu gửi lại, chuyển thẳng cho nhân viên). <b>Không thể viết cứng các bước từ trước</b>, vì mỗi bước phụ thuộc vào dữ liệu mà bước liền trước trả về.</span></p>
<div class="tbl"><table><thead><tr><th>Test (deterministic first)<span class="vi">Tiêu chí kiểm tra (ưu tiên tất định trước)</span></th><th>Status question<span class="vi">Câu hỏi trạng thái</span></th><th>Policy question<span class="vi">Câu hỏi điều khoản</span></th><th>"Why partial, what do I send?"<span class="vi">"Sao chi trả một phần, cần gửi gì?"</span></th></tr></thead><tbody>
<tr><td>Can you write the steps down in advance?<span class="vi">Có viết sẵn các bước từ trước được không?</span></td><td>Yes → fixed flow<span class="vi">Có → luồng cố định</span></td><td>Yes: search, then answer → workflow<span class="vi">Có: tìm kiếm rồi trả lời → workflow</span></td><td><b>No</b>: they depend on the claim<span class="vi"><b>Không</b>: phụ thuộc vào từng hồ sơ</span></td></tr>
<tr><td>Does the next tool depend on the last result?<span class="vi">Công cụ tiếp theo có phụ thuộc kết quả trước không?</span></td><td>No<span class="vi">Không</span></td><td>No<span class="vi">Không</span></td><td><b>Yes</b>: exclusion code → which clause → which evidence<span class="vi"><b>Có</b>: mã loại trừ → điều khoản nào → bằng chứng nào</span></td></tr>
<tr><td>Is the number of steps known?<span class="vi">Có biết trước số bước không?</span></td><td>Yes (1)<span class="vi">Có (1 bước)</span></td><td>Yes (2)<span class="vi">Có (2 bước)</span></td><td><b>No</b>: 2 to 6 depending on the case<span class="vi"><b>Không</b>: từ 2 đến 6 bước tùy trường hợp</span></td></tr>
<tr><td>Would coding every path be practical?<span class="vi">Lập trình hết mọi nhánh có khả thi không?</span></td><td>Yes<span class="vi">Có</span></td><td>Yes<span class="vi">Có</span></td><td><b>No</b>: about 40 exclusion codes × claim states × document states<span class="vi"><b>Không</b>: khoảng 40 mã loại trừ × trạng thái hồ sơ × trạng thái tài liệu</span></td></tr>
<tr><td>Is the cost of a wrong step bounded?<span class="vi">Thiệt hại nếu đi sai một bước có được giới hạn không?</span></td><td>—</td><td>—</td><td><b>Yes</b>: read-only tools; payouts need an adjuster; max 8 steps; hand-off available<span class="vi"><b>Có</b>: công cụ chỉ đọc; chi trả phải qua giám định viên; tối đa 8 bước; luôn có lối chuyển nhân viên</span></td></tr>
<tr><td><b>Verdict</b><span class="vi"><b>Kết luận</b></span></td><td><b>Fixed flow</b><span class="vi"><b>Luồng cố định</b></span></td><td><b>RAG workflow</b><span class="vi"><b>RAG workflow</b></span></td><td><b>Agent loop</b><span class="vi"><b>Vòng lặp agent</b></span></td></tr>
</tbody></table></div>
<div class="frame"><b>The rule, from CCA-F:</b> use a loop only when the path is decided by the data, the paths are too many to code, and a wrong step is cheap or caught. All three hold for the "why partial" question and for none of the others. The safeguards make the third one true: the agent's tools are read-only, payouts go through a fixed flow and an adjuster, there's a step limit, guardrails check tool results for hidden instructions, and the agent can always hand off to a person.<span class="vi"><b>Nguyên tắc từ CCA-F:</b> chỉ dùng vòng lặp agent khi lộ trình được quyết định bởi dữ liệu, có quá nhiều nhánh không thể lập trình hết, và hậu quả của một bước sai là nhỏ hoặc được chặn kịp thời. Cả ba điều kiện đều đúng với câu hỏi "sao chỉ chi trả một phần" và không đúng với các nhóm còn lại. Các cơ chế bảo vệ đảm bảo điều kiện thứ ba luôn đúng: công cụ của agent chỉ có quyền đọc, chi trả luôn đi qua luồng cố định và giám định viên, có giới hạn số bước, rào chắn an toàn (guardrails) kiểm tra kết quả công cụ để phát hiện chỉ thị ẩn (prompt injection), và agent luôn có thể chuyển sang nhân viên.</span></div>

<h2 id="calc">5 · Cost calculator<span class="vi">5 · Bảng tính chi phí</span></h2>
<div class="tco">
<form class="tco-in" id="tcoForm" onsubmit="return false">
 <fieldset><legend>Design<span class="vi">Thiết kế kiến trúc</span></legend>
  <label class="tco-radio"><input type="radio" name="design" id="dAgent" value="agent"> <span>All-agent: every turn goes to the agent<span class="vi">All-agent: mọi lượt hội thoại đều đi vào agent</span></span></label>
  <label class="tco-radio"><input type="radio" name="design" id="dHybrid" value="hybrid" checked> <span>Hybrid: sort first; agent only where needed<span class="vi">Hybrid: phân loại trước; chỉ dùng agent khi cần</span></span></label>
 </fieldset>
 <fieldset><legend>Traffic<span class="vi">Lưu lượng sử dụng</span></legend>
  <label>Conversations per day<span class="vi">Số cuộc hội thoại mỗi ngày</span><input type="number" id="conv" value="2000" min="0" step="100"></label>
  <label>User turns per conversation<span class="vi">Số lượt người dùng mỗi cuộc hội thoại</span><input type="number" id="turns" value="6" min="1" step="1"></label>
 </fieldset>
 <fieldset id="fsSplit"><legend>Hybrid: where turns go (%)<span class="vi">Hybrid: tỷ lệ phân bổ lượt hội thoại (%)</span></legend>
  <label>Fixed flows: status, forms, payouts (no model)<span class="vi">Luồng cố định: trạng thái, biểu mẫu, chi trả (không dùng mô hình)</span><input type="number" id="pFlow" value="45" min="0" max="100" step="5"></label>
  <label>RAG workflow: policy questions<span class="vi">RAG workflow: câu hỏi về điều khoản hợp đồng</span><input type="number" id="pRag" value="35" min="0" max="100" step="5"></label>
  <label>Agent: mixed, multi-step questions<span class="vi">Agent: câu hỏi hỗn hợp, nhiều bước</span><input type="number" id="pAgent" value="20" min="0" max="100" step="5"></label>
  <p class="note" id="splitWarn"></p>
  <label>Sorting step model<span class="vi">Mô hình bước phân loại</span><select id="mRoute" class="msel"></select></label>
  <label>RAG model<span class="vi">Mô hình RAG</span><select id="mRag" class="msel"></select></label>
  <label>RAG input tokens per call<span class="vi">Số input token RAG mỗi lần gọi</span><input type="number" id="ragIn" value="3500" min="0" step="100"></label>
  <label>RAG output + reasoning tokens per call<span class="vi">Số output + reasoning token RAG mỗi lần gọi</span><input type="number" id="ragOut" value="350" min="0" step="10"></label>
 </fieldset>
 <fieldset><legend>Agent path<span class="vi">Lộ trình agent</span></legend>
  <label>Agent model<span class="vi">Mô hình agent</span><select id="model" class="msel"></select></label>
  <label>Model calls per turn<span class="vi">Số lần gọi mô hình mỗi lượt</span><input type="number" id="calls" value="2" min="1" step="0.5"></label>
  <label>Input tokens per call<span class="vi">Số input token mỗi lần gọi</span><input type="number" id="tin" value="4500" min="0" step="100"></label>
  <label>Visible output tokens per call<span class="vi">Số output token hiển thị mỗi lần gọi</span><input type="number" id="tout" value="190" min="0" step="10"></label>
  <label>Reasoning tokens per call (billed as output)<span class="vi">Số reasoning token mỗi lần gọi (tính phí như output)</span><input type="number" id="treason" value="150" min="0" step="10"></label>
  <label>Prompt cache hit rate, % (all paths)<span class="vi">Tỷ lệ trúng prompt cache, % (mọi lộ trình)</span><input type="number" id="cache" value="60" min="0" max="100" step="5"></label>
 </fieldset>
 <fieldset><legend>Retrieval<span class="vi">Truy xuất dữ liệu (Retrieval)</span></legend>
  <label>AI Search tier<span class="vi">Gói dịch vụ Azure AI Search</span><select id="tier"><option value="0">None (Không dùng)</option><option value="73.73">Basic (~$74/mo · ~$74/tháng)</option><option value="245" selected>S1 ($245/mo · $245/tháng)</option><option value="981">S2 (~$981/mo · ~$981/tháng)</option></select></label>
  <label>Index copies (replicas)<span class="vi">Số bản sao chỉ mục (replicas)</span><input type="number" id="replicas" value="2" min="1" step="1"></label>
  <label><span><input type="checkbox" id="semantic" checked> Semantic ranker</span><span class="vi">Bộ xếp hạng ngữ nghĩa (Semantic ranker)</span></label>
  <label>New document pages per day (layout extraction)<span class="vi">Số trang tài liệu mới mỗi ngày (trích xuất bố cục)</span><input type="number" id="pages" value="500" min="0" step="100"></label>
 </fieldset>
 <fieldset><legend>Hosting and operations ($/day)<span class="vi">Lưu trữ và vận hành ($/ngày)</span></legend>
  <label>Conversation storage (Cosmos DB) <i>est.</i><span class="vi">Lưu trữ hội thoại (Cosmos DB) <i>ước tính</i></span><input type="number" id="cosmos" value="0.50" min="0" step="0.1"></label>
  <label>Web app hosting <i>est.</i><span class="vi">Lưu trữ ứng dụng web <i>ước tính</i></span><input type="number" id="web" value="3.70" min="0" step="0.1"></label>
  <label>MCP server hosting <i>est.</i><span class="vi">Lưu trữ MCP server <i>ước tính</i></span><input type="number" id="mcp" value="2.00" min="0" step="0.1"></label>
  <label>Trace data, GB per day<span class="vi">Dữ liệu trace, GB mỗi ngày</span><input type="number" id="logs" value="0.5" min="0" step="0.1"></label>
  <label>Continuous evaluation, % of model-answered turns<span class="vi">Đánh giá liên tục, % số lượt do mô hình trả lời</span><input type="number" id="ceval" value="5" min="0" max="100" step="1"></label>
  <label>Release evaluations per week<span class="vi">Số lần đánh giá trước phát hành mỗi tuần</span><input type="number" id="revals" value="1" min="0" step="1"></label>
  <label>Private endpoints<span class="vi">Số lượng private endpoint</span><input type="number" id="pe" value="4" min="0" step="1"></label>
 </fieldset>
 <fieldset><legend>People (not on the Azure bill)<span class="vi">Nhân sự (không nằm trên hóa đơn Azure)</span></legend>
  <label>Ongoing engineering, FTE<span class="vi">Kỹ sư vận hành thường xuyên (FTE)</span><input type="number" id="fte" value="0.2" min="0" step="0.05"></label>
  <label>Cost per FTE per year, $<span class="vi">Chi phí mỗi FTE mỗi năm ($)</span><input type="number" id="salary" value="100000" min="0" step="5000"></label>
 </fieldset>
 <fieldset><legend>Business value (your assumptions)<span class="vi">Giá trị doanh nghiệp (giả định của bạn)</span></legend>
  <label>Conversations that would otherwise be a call, %<span class="vi">Tỷ lệ hội thoại vốn sẽ thành cuộc gọi tổng đài, %</span><input type="number" id="callShare" value="50" min="0" max="100" step="5"></label>
  <label>Resolved without a person, %<span class="vi">Tỷ lệ giải quyết không cần nhân viên, %</span><input type="number" id="resolve" value="60" min="0" max="100" step="5"></label>
  <label>Cost of a handled call, $<span class="vi">Chi phí mỗi cuộc gọi có nhân viên xử lý ($)</span><input type="number" id="callCost" value="5" min="0" step="0.5"></label>
 </fieldset>
 <button type="button" class="act" id="reset">Reset to the example<span class="vi">Đặt lại về ví dụ mặc định</span></button>
</form>

<div class="tco-out">
 <div class="tco-kpis" id="kpis"></div>
 <div class="tco-compare" id="compare"></div>
 <div class="tbl"><table class="tco-bill"><thead><tr><th>#</th><th>Line item<span class="vi">Hạng mục</span></th><th>How it's worked out<span class="vi">Cách tính</span></th><th class="num">$/day<span class="vi">$/ngày</span></th></tr></thead><tbody id="bill"></tbody></table></div>
 <h3>Business value per day<span class="vi">Giá trị doanh nghiệp mỗi ngày</span></h3>
 <div class="tbl"><table class="tco-bill"><thead><tr><th>Line<span class="vi">Hạng mục</span></th><th>How it's worked out<span class="vi">Cách tính</span></th><th class="num">$/day<span class="vi">$/ngày</span></th></tr></thead><tbody id="value"></tbody></table></div>
 <p class="note">Value is an illustration from <b>your</b> assumptions, not an industry benchmark. Measure the real numbers: resolution without a person, calls avoided, time to a handler's decision, and complaints about wrong answers.<span class="vi">Giá trị này chỉ mang tính minh họa dựa trên giả định của <b>bạn</b>, không phải chuẩn chung của ngành. Hãy đo lường các con số thực tế: tỷ lệ giải quyết không cần nhân viên, số cuộc gọi giảm được, thời gian đến khi nhân viên ra quyết định, và số khiếu nại do trả lời sai.</span></p>
 <h3>One-time costs<span class="vi">Chi phí một lần (khởi tạo)</span></h3>
 <div class="tbl"><table class="tco-bill"><thead><tr><th>Item<span class="vi">Hạng mục</span></th><th>How it's worked out<span class="vi">Cách tính</span></th><th class="num">$</th></tr></thead><tbody id="once"></tbody></table></div>
 <label class="tco-inline">Pages in the initial corpus<span class="vi">Số trang trong kho tài liệu ban đầu</span><input type="number" id="corpus" value="180000" min="0" step="10000"></label>
 <h3>What moves the total<span class="vi">Yếu tố làm thay đổi tổng chi phí</span></h3>
 <div class="tbl"><table class="tco-bill"><thead><tr><th>If you…<span class="vi">Nếu bạn…</span></th><th class="num">Change per day<span class="vi">Thay đổi mỗi ngày</span></th></tr></thead><tbody id="sens"></tbody></table></div>
</div>
</div>

<h2>Reading the bill<span class="vi">Cách đọc hóa đơn</span></h2>
<div class="cgrid"><div class="box"><h4>Most of this app isn't an agent<span class="vi">Phần lớn ứng dụng này không phải là agent</span></h4><p>Claim status, forms and payouts are fixed flows; policy questions are a RAG workflow. Only mixed, multi-step questions, where the next step depends on what the last one found, need an agent. Hybrid cuts model cost and keeps money decisions away from a model. It also makes a stronger model affordable where it matters: with the agent on 20% of turns, moving it to gpt-5 costs far less than in the all-agent design.<span class="vi">Tra cứu trạng thái, biểu mẫu và chi trả là các luồng cố định; câu hỏi về điều khoản là RAG workflow. Chỉ những câu hỏi hỗn hợp, nhiều bước — nơi bước sau phụ thuộc vào kết quả bước trước — mới cần agent. Thiết kế Hybrid cắt giảm chi phí mô hình và tách hoàn toàn quyết định tiền bạc khỏi mô hình. Nó cũng giúp việc dùng mô hình mạnh hơn ở chỗ thực sự cần trở nên hợp lý về chi phí: khi agent chỉ xử lý 20% lượt hội thoại, nâng cấp agent lên gpt-5 rẻ hơn rất nhiều so với thiết kế All-agent.</span></p></div>
<div class="box"><h4>At this volume, the model isn't the biggest cost<span class="vi">Ở mức lưu lượng này, mô hình không phải khoản chi lớn nhất</span></h4><p>Fixed platform costs (Search, hosting, endpoints) are a large share of the Azure bill. Set conversations to 20,000 and the model takes over: fixed costs barely move.<span class="vi">Các chi phí nền tảng cố định (Azure AI Search, lưu trữ, private endpoint) chiếm tỷ trọng lớn trong hóa đơn Azure. Thử tăng số cuộc hội thoại lên 20.000, chi phí mô hình sẽ vươn lên chiếm ưu thế trong khi chi phí cố định hầu như không đổi.</span></p></div>
<div class="box"><h4>Output and reasoning tokens dominate the model cost<span class="vi">Output token và reasoning token chiếm phần lớn chi phí mô hình</span></h4><p>There are far fewer of them than input tokens, yet they cost more. Lower <span class="k">reasoning_effort</span> and ask for short answers before trimming input.<span class="vi">Số lượng của chúng ít hơn rất nhiều so với input token, nhưng đơn giá lại cao hơn nhiều. Hãy giảm <span class="k">reasoning_effort</span> và yêu cầu câu trả lời ngắn gọn trước khi cắt gọt input.</span></p></div>
<div class="box"><h4>Most of the value comes from the simple paths<span class="vi">Phần lớn giá trị đến từ các lộ trình đơn giản</span></h4><p>Storm-peak capacity, calls avoided and consistent cited answers come mainly from fixed flows and RAG. The agent adds value for the complex minority, and carries the most risk, so keep it narrow and evaluated.<span class="vi">Khả năng chịu tải mùa bão, lượng cuộc gọi giảm được và các câu trả lời nhất quán có trích dẫn chủ yếu đến từ luồng cố định và RAG. Agent mang lại giá trị cho nhóm câu hỏi phức tạp chiếm thiểu số và cũng mang rủi ro cao nhất, vì vậy hãy giữ phạm vi thật gọn và luôn đánh giá chặt chẽ.</span></p></div></div>

<h2>What's checked and what's estimated<span class="vi">Mục nào đã đối chiếu và mục nào là ước tính</span></h2>
<div class="tbl"><table><thead><tr><th>Item<span class="vi">Hạng mục</span></th><th>Status<span class="vi">Trạng thái</span></th><th>Source<span class="vi">Nguồn</span></th></tr></thead><tbody>
<tr><td>gpt-5-mini: $0.25 input, $0.025 cached, $2.00 output per million tokens<span class="vi">gpt-5-mini: $0,25 input, $0,025 cached, $2,00 output cho mỗi triệu token</span></td><td>Checked 8 Oct 2026<span class="vi">Đã đối chiếu 08/10/2026</span></td><td><a href="https://www.azurespeed.com/AzureAiModelPricing/Models/openai-gpt-5-mini" target="_blank" rel="noopener">azurespeed</a></td></tr>
<tr><td>Other model prices in the list<span class="vi">Giá các mô hình khác trong danh sách</span></td><td>List prices as last known; check before use<span class="vi">Giá niêm yết tại lần cập nhật gần nhất; hãy kiểm tra lại trước khi dùng</span></td><td><a href="https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/" target="_blank" rel="noopener">Azure OpenAI pricing</a></td></tr>
<tr><td>AI Search S1 $245 per search unit per month<span class="vi">Azure AI Search S1: $245 mỗi search unit mỗi tháng</span></td><td>Checked<span class="vi">Đã đối chiếu</span></td><td><a href="https://azure-cost-management-playbook.turbo360.com/docs/ai-search" target="_blank" rel="noopener">Search cost playbook</a></td></tr>
<tr><td>Semantic ranker: first 1,000 queries a month free, then $1 per 1,000<span class="vi">Semantic ranker: miễn phí 1.000 truy vấn đầu mỗi tháng, sau đó $1 mỗi 1.000 truy vấn</span></td><td>Checked<span class="vi">Đã đối chiếu</span></td><td><a href="https://learn.microsoft.com/azure/search/semantic-ranking" target="_blank" rel="noopener">Microsoft Learn</a></td></tr>
<tr><td>Standard agent setup: Cosmos DB at 3,000 RU/s minimum if provisioned, or serverless<span class="vi">Cấu hình agent tiêu chuẩn: Cosmos DB tối thiểu 3.000 RU/s nếu cấp phát sẵn (provisioned), hoặc serverless</span></td><td>Checked<span class="vi">Đã đối chiếu</span></td><td><a href="https://learn.microsoft.com/azure/ai-foundry/agents/concepts/standard-agent-setup" target="_blank" rel="noopener">Microsoft Learn</a></td></tr>
<tr><td>No separate charge for the prompt-agent runtime; guardrails included with the model<span class="vi">Không tính phí riêng cho prompt-agent runtime; guardrails đi kèm với mô hình</span></td><td>Believed true; verify<span class="vi">Nhiều khả năng đúng; cần xác minh lại</span></td><td>Foundry pricing page<span class="vi">Trang bảng giá Microsoft Foundry</span></td></tr>
<tr><td>Layout extraction $10 per 1,000 pages; trace data $2.30 per GB; private endpoint ~$0.24 a day<span class="vi">Trích xuất bố cục $10 mỗi 1.000 trang; dữ liệu trace $2,30 mỗi GB; private endpoint ~$0,24 mỗi ngày</span></td><td>Approximate list prices<span class="vi">Giá niêm yết xấp xỉ</span></td><td>Azure pricing pages<span class="vi">Các trang bảng giá Azure</span></td></tr>
<tr><td>Traffic split, resolution rate, call cost<span class="vi">Tỷ lệ phân bổ lưu lượng, tỷ lệ tự giải quyết, chi phí cuộc gọi</span></td><td>Your assumptions<span class="vi">Giả định của bạn</span></td><td>Measure in a pilot<span class="vi">Đo đạc thực tế khi chạy thử nghiệm (pilot)</span></td></tr>
</tbody></table></div>
<p class="note">Related: <a href="../Choose-Model/index.html">Choose the right model</a> has the ranked cost levers and the prompt-caching comparison.<span class="vi">Liên quan: <a href="../Choose-Model/index.html">Chọn đúng mô hình (Choose the right model)</a> có bảng xếp hạng các đòn bẩy giảm chi phí và so sánh prompt caching.</span></p>
'''

CSS = """

.tco-toc{display:flex;flex-wrap:wrap;gap:6px}.tco-toc a{font:600 12.5px var(--mono);padding:6px 10px;border:1px solid var(--line);border-radius:999px;text-decoration:none;background:var(--surface)}
.mg-fig{margin:0;display:grid;gap:8px}.mg-fig figcaption{font-size:14px;color:var(--muted)}
.mg-scroll{overflow-x:auto;border:1px solid var(--line);border-radius:14px;background:var(--surface);padding:8px}
.flow{display:block;width:100%;min-width:720px;height:auto;color:var(--ink)}
.fl-box{fill:var(--surface);stroke:var(--line);stroke-width:1.5}.fl-agent{stroke:var(--accent);stroke-width:2.5;fill:var(--accent-soft)}.fl-human{stroke:var(--good);stroke-width:2}
.fl-t{fill:var(--ink);font:700 15px var(--display)}.fl-s{fill:var(--muted);font:400 12.5px var(--sans)}.fl-l{fill:var(--muted);font:600 12px var(--mono)}
.fl-line{stroke:var(--muted);stroke-width:1.6;fill:none}.fl-agentline{stroke:var(--accent);stroke-width:2.2}.fl-head{fill:var(--muted)}
.tco-code{font:500 12.5px/1.5 var(--mono);background:var(--soft);border-radius:8px;padding:8px 10px;overflow-x:auto;margin:6px 0 0}
.tco-trace{display:grid;gap:8px;padding-left:22px}.tco-trace li{padding-left:4px}.tco-trace em{color:var(--muted)}
.tco{display:grid;grid-template-columns:minmax(0,320px) minmax(0,1fr);gap:20px;align-items:start}
@media (max-width:860px){.tco{grid-template-columns:1fr}}
.tco-in{display:grid;gap:12px}
.tco-in fieldset{border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:10px 12px;display:grid;gap:8px;margin:0}
.tco-in fieldset[hidden]{display:none}
.tco-in legend{font:600 12px var(--mono);color:var(--muted);padding:0 4px}
.tco-in label,.tco-inline{display:grid;gap:3px;font-size:13.5px;color:var(--ink)}
.tco-in .tco-radio{display:flex;gap:8px;align-items:flex-start}
.tco-in input[type=number],.tco-in select,.tco-inline input{font:500 14px var(--mono);padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);width:100%;font-variant-numeric:tabular-nums}
.tco-in .note{margin:0;color:var(--bad)}
.tco-inline{max-width:280px;margin-top:6px}
.tco-out{display:grid;gap:12px;min-width:0}
.tco-kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}
.tco-kpi{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.tco-kpi b{display:block;font:700 22px var(--display);font-variant-numeric:tabular-nums}
.tco-kpi span{font-size:12.5px;color:var(--muted)}
.tco-kpi.main{border-color:var(--accent);background:var(--accent-soft)}
.tco-compare{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:8px}
.tco-cmp{border:1px solid var(--line);border-radius:12px;padding:10px 12px;background:var(--surface);display:grid;gap:2px}
.tco-cmp.on{border:2px solid var(--azure)}
.tco-cmp b{font:700 18px var(--display);font-variant-numeric:tabular-nums}
.tco-cmp span{font-size:13px;color:var(--muted)}
.tco-bill td.num,.tco-bill th.num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.tco-bill tr.grp td{font:600 12px var(--mono);color:var(--muted);background:var(--soft)}
.tco-bill tr.sub td{font-weight:600}
.tco-bill tr.tot td{font-weight:700;border-top:2px solid var(--ink)}
.tco-bill td.how{color:var(--muted);font-size:13.5px}
.tco-bill td.up{color:var(--bad)}.tco-bill td.down{color:var(--good)}
.tco-toc a .vi{font-size:11px;line-height:1.25;margin-top:2px}
.tco-in legend .vi{font-size:11px;margin-top:1px;color:#476585}
.tco-in label .vi,.tco-inline .vi{font-size:12px;line-height:1.35;margin-top:1px}
.tco-in .act .vi{color:rgba(255,255,255,.92);font-size:11.5px;margin-top:3px}
.tco-kpi span .vi,.tco-cmp span .vi{font-size:11.5px;color:#2E4C6D;margin-top:2px;line-height:1.3}
.tco-bill td.how .vi{font-size:12.5px;color:#4E6580}
.tco-bill td.num .vi{font-size:11.5px;color:#4E6580}
"""

JS = r"""
(function () {
  var MODELS = [
    ['gpt-5-mini', 0.25, 0.025, 2.00],
    ['gpt-5-nano', 0.05, 0.005, 0.40],
    ['gpt-5', 1.25, 0.125, 10.00],
    ['gpt-4.1-mini', 0.40, 0.10, 1.60],
    ['gpt-4.1', 2.00, 0.50, 8.00]
  ];
  var D = 365 / 12, $ = function (id) { return document.getElementById(id); };
  var INIT = { model: 0, mRag: 0, mRoute: 1 };
  document.querySelectorAll('.msel').forEach(function (sel) {
    MODELS.forEach(function (m, i) { var o = document.createElement('option'); o.value = i;
      o.textContent = m[0] + ' ($' + m[1] + ' / $' + m[2] + ' / $' + m[3] + ')'; sel.appendChild(o); });
    sel.value = INIT[sel.id];
  });
  var FIELDS = Array.prototype.slice.call(document.querySelectorAll('#tcoForm input, #tcoForm select, #corpus'));
  var defaults = {};
  FIELDS.forEach(function (el) { defaults[el.id] = (el.type === 'checkbox' || el.type === 'radio') ? el.checked : el.value; });
  function params() {
    var p = {};
    FIELDS.forEach(function (el) { p[el.id] = (el.type === 'checkbox' || el.type === 'radio') ? el.checked : (parseFloat(el.value) || 0); });
    p.design = p.dHybrid ? 'hybrid' : 'agent'; return p;
  }
  function money(x) { return Math.abs(x) >= 100 ? x.toLocaleString('en-US', { maximumFractionDigits: 0 }) : x.toFixed(2); }
  function fmt(n) { return n >= 1e6 ? (n / 1e6).toFixed(n >= 1e8 ? 0 : 2) + 'M' : n >= 1e3 ? (n / 1e3).toFixed(1) + 'k' : String(Math.round(n)); }
  function bi(en, vi) { return en + '<span class="vi">' + vi + '</span>'; }
  function tokCost(m, tin, tout, cache) { var c = tin * cache / 100; return ((tin - c) * m[1] + c * m[2] + tout * m[3]) / 1e6; }

  function compute(p) {
    var mA = MODELS[p.model], turns = p.conv * p.turns, L = [], hy = p.design === 'hybrid';
    var share = hy ? { flow: p.pFlow / 100, rag: p.pRag / 100, agent: p.pAgent / 100 } : { flow: 0, rag: 0, agent: 1 };
    var tFlow = turns * share.flow, tRag = turns * share.rag, tAgent = turns * share.agent;
    L.push(['g', bi('Model', 'Mô hình')]);
    if (hy) {
      var mR = MODELS[p.mRoute], mG = MODELS[p.mRag];
      L.push([bi('Sorting step (' + mR[0] + ')', 'Bước phân loại (' + mR[0] + ')'), bi(fmt(turns) + ' turns × 400 in, 10 out', fmt(turns) + ' lượt × 400 vào, 10 ra'), tokCost(mR, turns * 400, turns * 10, 0), 1]);
      L.push([bi('Fixed flows: status, forms, payouts', 'Luồng cố định: trạng thái, biểu mẫu, chi trả'), bi(fmt(tFlow) + ' turns, no model', fmt(tFlow) + ' lượt, không dùng mô hình'), 0, 1]);
      L.push([bi('RAG workflow (' + mG[0] + ')', 'RAG workflow (' + mG[0] + ')'), bi(fmt(tRag) + ' turns × 1 call × ' + p.ragIn + ' in (' + p.cache + '% cached), ' + p.ragOut + ' out', fmt(tRag) + ' lượt × 1 lần gọi × ' + p.ragIn + ' vào (' + p.cache + '% cache), ' + p.ragOut + ' ra'), tokCost(mG, tRag * p.ragIn, tRag * p.ragOut, p.cache), 1]);
    }
    var aCalls = tAgent * p.calls, aIn = aCalls * p.tin, aOut = aCalls * (p.tout + p.treason), aCached = aIn * p.cache / 100;
    var lbl = hy ? 'Agent path (' + mA[0] + '): ' : '';
    var lblVi = hy ? 'Lộ trình agent (' + mA[0] + '): ' : '';
    L.push([bi(lbl + 'input, not cached', lblVi + 'input chưa cache'), fmt(aIn - aCached) + ' × $' + mA[1] + '/M', (aIn - aCached) * mA[1] / 1e6, 1]);
    L.push([bi(lbl + 'input, cached', lblVi + 'input đã cache'), fmt(aCached) + ' × $' + mA[2] + '/M', aCached * mA[2] / 1e6, 1]);
    L.push([bi(lbl + 'output and reasoning', lblVi + 'output và reasoning'), bi(fmt(aCalls) + ' calls × ' + (p.tout + p.treason) + ' = ' + fmt(aOut) + ' × $' + mA[3] + '/M', fmt(aCalls) + ' lần gọi × ' + (p.tout + p.treason) + ' = ' + fmt(aOut) + ' × $' + mA[3] + '/M'), aOut * mA[3] / 1e6, 1]);
    var searchTurns = tRag + tAgent;
    L.push([bi('Query embeddings', 'Embedding truy vấn'), bi(fmt(searchTurns) + ' searches × 50 tokens × $0.02/M', fmt(searchTurns) + ' truy vấn × 50 token × $0.02/M'), searchTurns * 50 * 0.02 / 1e6, 1]);
    L.push(['g', bi('Retrieval', 'Truy xuất dữ liệu (Retrieval)')]);
    L.push([bi('AI Search service', 'Dịch vụ Azure AI Search'), p.tier ? bi(p.replicas + ' × $' + p.tier + '/month ÷ 30.4', p.replicas + ' × $' + p.tier + '/tháng ÷ 30,4') : bi('none', 'không dùng'), p.tier * p.replicas / D]);
    var semQ = p.semantic && p.tier >= 245 ? searchTurns : 0;
    L.push([bi('Semantic ranker', 'Bộ xếp hạng ngữ nghĩa (Semantic ranker)'), semQ ? bi(fmt(semQ * D) + ' queries/month, first 1,000 free, $1 per 1,000', fmt(semQ * D) + ' truy vấn/tháng, miễn phí 1.000 đầu, $1 mỗi 1.000') : (p.semantic ? bi('needs S1 or above', 'cần gói S1 trở lên') : bi('off', 'đang tắt')), Math.max(0, semQ * D - 1000) / 1000 / D]);
    L.push([bi('Document updates (layout extraction)', 'Cập nhật tài liệu (trích xuất bố cục)'), bi(fmt(p.pages) + ' pages × $10 per 1,000', fmt(p.pages) + ' trang × $10 mỗi 1.000'), p.pages * 0.01]);
    L.push(['g', bi('Agent platform', 'Nền tảng agent')]);
    L.push([bi('Agent runtime', 'Môi trường chạy agent (Agent runtime)'), bi('no separate charge for prompt agents (verify)', 'không tính phí riêng cho prompt agent (cần xác minh)'), 0]);
    L.push([bi('Conversation storage (Cosmos DB)', 'Lưu trữ hội thoại (Cosmos DB)'), bi('est.', 'ước tính'), p.cosmos]);
    L.push([bi('Agent file storage', 'Lưu trữ tệp cho agent'), bi('est.', 'ước tính'), 0.10]);
    L.push([bi('Guardrails and content filtering', 'Rào chắn an toàn và lọc nội dung (Guardrails)'), bi('included with the model (verify)', 'đã bao gồm cùng mô hình (cần xác minh)'), 0]);
    L.push(['g', bi('Your hosting', 'Hạ tầng lưu trữ của bạn')]);
    L.push([bi('Web app', 'Ứng dụng web'), bi('est.', 'ước tính'), p.web]);
    L.push([bi('MCP server', 'MCP server'), bi('est.', 'ước tính'), p.mcp]);
    L.push(['g', bi('Operations', 'Vận hành')]);
    L.push([bi('Trace storage (Application Insights)', 'Lưu trữ trace (Application Insights)'), p.logs + ' GB × $2.30', p.logs * 2.30]);
    var ev = searchTurns * p.ceval / 100;
    L.push([bi('Continuous evaluation', 'Đánh giá liên tục'), bi(fmt(ev) + ' turns × judge (6k in, 300 out)', fmt(ev) + ' lượt × mô hình chấm điểm (6k vào, 300 ra)'), ev * (6000 * mA[1] + 300 * mA[3]) / 1e6]);
    var run = 300 * p.turns * (share.agent * p.calls * (p.tin * mA[1] + (p.tout + p.treason) * mA[3]) + share.rag * (p.ragIn * mA[1] + p.ragOut * mA[3])) / 1e6 + 300 * (6000 * mA[1] + 300 * mA[3]) / 1e6;
    L.push([bi('Release evaluations', 'Đánh giá trước phát hành'), bi(p.revals + ' × $' + run.toFixed(2) + ' per run ÷ 7', p.revals + ' × $' + run.toFixed(2) + ' mỗi lần chạy ÷ 7'), run * p.revals / 7]);
    L.push([bi('Private endpoints', 'Private endpoint'), p.pe + ' × $0.24', p.pe * 0.24]);
    L.push([bi('Key Vault, network, other', 'Key Vault, mạng và chi phí khác'), bi('est.', 'ước tính'), 0.05]);
    var model = 0, azure = 0;
    L.forEach(function (r) { if (r[0] !== 'g') { azure += r[2]; if (r[3]) model += r[2]; } });
    var people = p.fte * p.salary / 365;
    var calls = p.conv * p.callShare / 100, avoided = calls * p.resolve / 100, value = avoided * p.callCost;
    var resolved = p.conv * p.resolve / 100;
    return { L: L, azure: azure, model: model, people: people, turns: turns, value: value, avoided: avoided, calls: calls, resolved: resolved };
  }

  function render() {
    var p = params(), r = compute(p), rows = '', n = 0;
    $('fsSplit').hidden = p.design !== 'hybrid';
    var sum = p.pFlow + p.pRag + p.pAgent;
    $('splitWarn').innerHTML = p.design === 'hybrid' && Math.abs(sum - 100) > 0.01 ? bi('The three shares add up to ' + sum + '%, not 100%.', 'Tổng ba tỷ lệ đang là ' + sum + '%, không phải 100%.') : '';
    r.L.forEach(function (x) {
      if (x[0] === 'g') rows += '<tr class="grp"><td colspan="4">' + x[1] + '</td></tr>';
      else rows += '<tr><td>' + (++n) + '</td><td>' + x[0] + '</td><td class="how">' + x[1] + '</td><td class="num">' + money(x[2]) + '</td></tr>';
    });
    rows += '<tr class="sub"><td></td><td colspan="2">' + bi('Azure total per day', 'Tổng chi phí Azure mỗi ngày') + '</td><td class="num">' + money(r.azure) + '</td></tr>';
    rows += '<tr><td></td><td>' + bi('People', 'Nhân sự') + '</td><td class="how">' + p.fte + ' FTE × $' + money(p.salary) + ' ÷ 365</td><td class="num">' + money(r.people) + '</td></tr>';
    rows += '<tr class="tot"><td></td><td colspan="2">' + bi('Total cost of ownership per day', 'Tổng chi phí sở hữu (TCO) mỗi ngày') + '</td><td class="num">' + money(r.azure + r.people) + '</td></tr>';
    $('bill').innerHTML = rows;
    var tco = r.azure + r.people;
    $('kpis').innerHTML =
      '<div class="tco-kpi main"><b>$' + money(r.azure) + '</b><span>' + bi('Azure per day', 'Chi phí Azure mỗi ngày') + '</span></div>' +
      '<div class="tco-kpi"><b>$' + money(r.azure * D) + '</b><span>' + bi('Azure per month', 'Chi phí Azure mỗi tháng') + '</span></div>' +
      '<div class="tco-kpi"><b>' + (r.azure / Math.max(1, p.conv) * 100).toFixed(1) + '¢</b><span>' + bi('per conversation', 'mỗi cuộc hội thoại') + '</span></div>' +
      '<div class="tco-kpi"><b>' + Math.round(r.model / Math.max(0.01, r.azure) * 100) + '%</b><span>' + bi('of the Azure bill is models', 'hóa đơn Azure là chi phí mô hình') + '</span></div>' +
      '<div class="tco-kpi"><b>$' + money(tco) + '</b><span>' + bi('TCO per day, with people', 'TCO mỗi ngày, gồm nhân sự') + '</span></div>' +
      '<div class="tco-kpi"><b>' + (tco / Math.max(1, r.resolved) * 100).toFixed(1) + '¢</b><span>' + bi('TCO per resolved conversation', 'TCO mỗi hội thoại giải quyết xong') + '</span></div>';
    var ag = compute(Object.assign({}, p, { design: 'agent' })), hy = compute(Object.assign({}, p, { design: 'hybrid' }));
    var savePct = Math.round((ag.azure - hy.azure) / Math.max(0.01, ag.azure) * 100);
    $('compare').innerHTML =
      '<div class="tco-cmp' + (p.design === 'agent' ? ' on' : '') + '"><span>' + bi('All-agent design', 'Thiết kế All-agent') + '</span><b>$' + money(ag.azure) + ' / day</b><span>' + bi('models: $' + money(ag.model), 'mô hình: $' + money(ag.model)) + '</span></div>' +
      '<div class="tco-cmp' + (p.design === 'hybrid' ? ' on' : '') + '"><span>' + bi('Hybrid design', 'Thiết kế Hybrid') + '</span><b>$' + money(hy.azure) + ' / day</b><span>' + bi('models: $' + money(hy.model), 'mô hình: $' + money(hy.model)) + '</span></div>' +
      '<div class="tco-cmp"><span>' + bi('Hybrid saves', 'Hybrid tiết kiệm') + '</span><b>$' + money(ag.azure - hy.azure) + ' / day</b><span>' + bi(savePct + '% of the Azure bill', savePct + '% hóa đơn Azure') + '</span></div>';
    $('value').innerHTML =
      '<tr><td>' + bi('Calls that would have reached the contact centre', 'Số cuộc gọi vốn sẽ đổ về tổng đài') + '</td><td class="how">' + fmt(p.conv) + ' × ' + p.callShare + '%</td><td class="num">' + bi(fmt(r.calls) + ' calls', fmt(r.calls) + ' cuộc gọi') + '</td></tr>' +
      '<tr><td>' + bi('Calls avoided', 'Số cuộc gọi giảm được') + '</td><td class="how">' + bi(fmt(r.calls) + ' × ' + p.resolve + '% resolved without a person', fmt(r.calls) + ' × ' + p.resolve + '% giải quyết không cần nhân viên') + '</td><td class="num">' + bi(fmt(r.avoided) + ' calls', fmt(r.avoided) + ' cuộc gọi') + '</td></tr>' +
      '<tr><td>' + bi('Value of calls avoided', 'Giá trị từ số cuộc gọi giảm được') + '</td><td class="how">' + fmt(r.avoided) + ' × $' + p.callCost + '</td><td class="num">' + money(r.value) + '</td></tr>' +
      '<tr><td>' + bi('Total cost of ownership', 'Tổng chi phí sở hữu (TCO)') + '</td><td class="how">' + bi('Azure + people', 'Azure + nhân sự') + '</td><td class="num">−' + money(tco) + '</td></tr>' +
      '<tr class="tot"><td>' + bi('Net value per day', 'Giá trị ròng mỗi ngày') + '</td><td class="how">' + (tco > 0 ? bi((r.value / tco).toFixed(1) + '× return on cost', 'lợi ích gấp ' + (r.value / tco).toFixed(1) + '× chi phí') : '') + '</td><td class="num">' + money(r.value - tco) + '</td></tr>';
    var pages = parseFloat($('corpus').value) || 0, embed = pages * 600 * 0.02 / 1e6;
    $('once').innerHTML =
      '<tr><td>' + bi('Initial indexing, layout extraction', 'Lập chỉ mục ban đầu, trích xuất bố cục') + '</td><td class="how">' + bi(fmt(pages) + ' pages × $10 per 1,000 (plain-text PDFs: built-in reading is free)', fmt(pages) + ' trang × $10 mỗi 1.000 (PDF văn bản thuần: đọc mặc định miễn phí)') + '</td><td class="num">' + money(pages * 0.01) + '</td></tr>' +
      '<tr><td>' + bi('Embedding the corpus', 'Tạo embedding cho kho tài liệu') + '</td><td class="how">' + bi(fmt(pages * 600) + ' tokens × $0.02/M', fmt(pages * 600) + ' token × $0.02/M') + '</td><td class="num">' + money(embed) + '</td></tr>' +
      '<tr><td>' + bi('Red-team runs and load testing', 'Chạy kiểm thử red-team và kiểm thử chịu tải') + '</td><td class="how">' + bi('est.', 'ước tính') + '</td><td class="num">50–100</td></tr>' +
      '<tr><td>' + bi('Build (people)', 'Xây dựng hệ thống (nhân sự)') + '</td><td class="how">' + bi('for example 2–3 engineers for 6–10 weeks; hybrid adds the fixed flows and the sorting step', 'ví dụ 2–3 kỹ sư trong 6–10 tuần; thiết kế hybrid cần thêm các luồng cố định và bước phân loại') + '</td><td class="num">' + bi('people time', 'công nhân sự') + '</td></tr>';
    function delta(ch) { return compute(Object.assign({}, p, ch)).azure - r.azure; }
    var S = [], big = 2, small = 1;
    if (p.model !== big) S.push([bi('Agent path on gpt-5', 'Chuyển lộ trình agent sang gpt-5'), delta({ model: big })]);
    if (p.model !== small) S.push([bi('Agent path on gpt-5-nano (if it passes your evaluation)', 'Chuyển lộ trình agent sang gpt-5-nano (nếu vượt qua đánh giá của bạn)'), delta({ model: small })]);
    if (p.design === 'hybrid') S.push([bi('Agent share doubles (' + p.pAgent + '% → ' + Math.min(100, p.pAgent * 2) + '%, taken from fixed flows)', 'Tỷ lệ lượt vào agent tăng gấp đôi (' + p.pAgent + '% → ' + Math.min(100, p.pAgent * 2) + '%, chuyển từ luồng cố định)'), delta({ pAgent: Math.min(100, p.pAgent * 2), pFlow: Math.max(0, p.pFlow - p.pAgent) })]);
    else S.push([bi('Switch to the hybrid design', 'Chuyển sang thiết kế hybrid'), delta({ design: 'hybrid' })]);
    if (p.cache > 0) S.push([bi('Lose prompt caching (prompt start keeps changing)', 'Mất prompt caching (phần đầu prompt liên tục thay đổi)'), delta({ cache: 0 })]);
    S.push([bi('Double the turns per conversation (history also grows ~50%)', 'Tăng gấp đôi số lượt mỗi cuộc hội thoại (lịch sử hội thoại cũng tăng ~50%)'), delta({ turns: p.turns * 2, tin: p.tin * 1.5, ragIn: p.ragIn * 1.5 })]);
    S.push([bi('Halve reasoning tokens (lower reasoning_effort)', 'Giảm một nửa reasoning token (hạ reasoning_effort)'), delta({ treason: p.treason / 2 })]);
    if (p.semantic) S.push([bi('Turn the semantic ranker off', 'Tắt semantic ranker'), delta({ semantic: false })]);
    S.push([bi('10× the conversations', 'Tăng gấp 10 lần số cuộc hội thoại'), delta({ conv: p.conv * 10 })]);
    $('sens').innerHTML = S.map(function (s) { var d = s[1];
      return '<tr><td>' + s[0] + '</td><td class="num ' + (d > 0 ? 'up' : 'down') + '">' + (d > 0 ? '+' : '−') + '$' + money(Math.abs(d)) + '</td></tr>'; }).join('');
  }
  FIELDS.forEach(function (el) { el.addEventListener('input', render); el.addEventListener('change', render); });
  $('reset').onclick = function () { FIELDS.forEach(function (el) { if (el.type === 'checkbox' || el.type === 'radio') el.checked = defaults[el.id]; else el.value = defaults[el.id]; }); render(); };
  render();
})();
"""
