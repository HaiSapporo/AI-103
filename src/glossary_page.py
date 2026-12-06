"""Glossary & Metaphors page: AI-103 English vocabulary, exam meanings, and easy-to-remember metaphors."""
import html, re

E = html.escape

CSS = """
.gl-bar{position:sticky;top:52px;z-index:5;display:grid;gap:10px;padding:12px 14px;border:1px solid var(--line);border-radius:12px;background:var(--surface)}
.gl-search{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.gl-search input{flex:1 1 260px;min-width:0;font:400 15px/1.4 var(--sans);padding:9px 12px;border:1.5px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink)}
.gl-search input:focus{outline:none;border-color:var(--azure)}
.gl-count{font:600 12px/1 var(--mono);color:var(--muted);white-space:nowrap}
.gl-tabs{display:flex;flex-wrap:wrap;gap:6px}
.gl-tabs button{font:600 12px/1 var(--mono);padding:7px 11px;border-radius:999px;border:1px solid var(--line);background:var(--bg);color:var(--muted);cursor:pointer}
.gl-tabs button:hover{color:var(--ink);border-color:var(--muted)}
.gl-tabs button.on{background:var(--ink);color:var(--surface);border-color:var(--ink)}
.gl-sec{display:grid;gap:10px}
.gl-sec[hidden]{display:none}
.gl-sec h2{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline}
.gl-badge{font:700 12px/1 var(--mono);color:var(--surface);padding:4px 8px;border-radius:6px;background:var(--c,var(--azure))}
table.gl-tbl th:nth-child(1){width:24%}
table.gl-tbl th:nth-child(2){width:39%}
table.gl-tbl th:nth-child(3){width:37%}
table.gl-tbl td.term b{font-family:var(--display);font-size:15px;color:var(--ink)}
table.gl-tbl td.meta{background:color-mix(in srgb,var(--accent-soft) 45%,var(--surface));border-left:2px solid color-mix(in srgb,var(--accent) 28%,transparent)}
table.gl-tbl tr[hidden]{display:none}
.gl-empty{padding:20px;border:1px dashed var(--line);border-radius:12px;text-align:center;color:var(--muted);font-size:15px}
.gl-empty[hidden]{display:none}
@media (max-width:760px){
  table.gl-tbl thead{display:none}
  table.gl-tbl,table.gl-tbl tbody,table.gl-tbl tr,table.gl-tbl td{display:block;width:100%}
  table.gl-tbl tr{padding:10px 12px;border-bottom:1px solid var(--line)}
  table.gl-tbl tr:last-child{border-bottom:0}
  table.gl-tbl td{padding:4px 0;border:0}
  table.gl-tbl td.meta{margin-top:6px;padding:8px 10px;border-radius:8px;border-left:3px solid var(--accent)}
  table.gl-tbl td::before{display:block;font:600 10.5px/1.2 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:2px}
  table.gl-tbl td.mean::before{content:"Ý nghĩa chuẩn AI-103"}
  table.gl-tbl td.meta::before{content:"Giải thích dễ hiểu / Ẩn dụ (Metaphor)";color:var(--accent)}
}
"""

SECTIONS = [
    ("plat", "Nền tảng & Đổi tên", "Platform & Renames", "--azure", [
        ("Microsoft Foundry *(trước là Azure AI Studio / Azure AI Foundry)*",
         "Nền tảng hợp nhất của Microsoft trên Azure để xây dựng ứng dụng AI, triển khai mô hình và vận hành agent. Cổng cũ nay gọi là *Foundry (classic)*.",
         "Giống như **nhà máy trung tâm** nơi bạn lắp ráp, chạy thử và xuất xưởng mọi sản phẩm AI thay vì phải đi từng xưởng nhỏ lẻ."),
        ("Foundry Resource",
         "Tài nguyên gốc tạo trên Azure, đóng vai trò ranh giới bảo mật, mạng và tính tiền; chứa toàn bộ model deployments và các projects bên trong.",
         "Giống như **tòa nhà công ty**: đồng hồ điện nước (billing), cổng bảo vệ (security) và phòng máy chủ dùng chung nằm ở cấp tòa nhà."),
        ("Foundry Project *(thay cho Hub-based project)*",
         "Không gian làm việc riêng biệt nằm trong Foundry resource (thường mỗi ứng dụng hoặc mỗi nhóm một project), chứa agent, tệp và lịch sử hội thoại.",
         "Giống như **từng phòng ban** bên trong tòa nhà — có hồ sơ và nhân viên (agent) riêng nhưng dùng chung hạ tầng của tòa nhà."),
        ("Foundry Tools *(trước là Azure AI services / Cognitive Services)*",
         "Nhóm dịch vụ AI chuyên biệt làm sẵn của Azure (Speech, Language, Translator, Document Intelligence, Content Understanding).",
         "Giống như **bộ dụng cụ chuyên dụng** (máy dịch, máy scan hóa đơn, máy đọc giọng nói) — cần đúng việc nào thì lấy đúng máy đó, nhanh và rẻ hơn thuê chuyên gia tổng hợp."),
        ("Model Deployment",
         "Một bản sao đang chạy của mô hình AI mà bạn bật lên trong Foundry resource và đặt tên riêng; code của bạn gọi theo tên deployment này.",
         "Giống như **mở một quầy phục vụ mang biển tên riêng** cho một nhân viên cụ thể — khách (ứng dụng) gọi đúng tên quầy chứ không gọi chung chung."),
        ("Project Endpoint",
         "Địa chỉ URL duy nhất của một Foundry project (`https://<res>.services.ai.azure.com/api/projects/<proj>`) để code kết nối tới.",
         "Giống như **số nhà và số phòng cụ thể** để bưu tá (ứng dụng của bạn) gửi thư tới đúng nơi."),
        ("v1 Routes (`/openai/v1/`)",
         "Đường dẫn API mới dùng với thư viện chuẩn `OpenAI()`, không cần truyền tham số `api-version` theo từng tháng như `AzureOpenAI()` cũ.",
         "Giống như **ổ cắm điện chuẩn quốc tế** — cắm thiết bị OpenAI chuẩn vào là chạy, không cần đổi đầu chuyển đổi mỗi tháng."),
        ("GA / Preview / Limited Access / Retired",
         "**GA**: phát hành chính thức; **Preview**: đang thử nghiệm (tránh chọn nếu đề hỏi production/GA); **Limited Access**: phải xin Microsoft duyệt; **Retired**: đã ngừng hoạt động (tuyệt đối không chọn).",
         "**GA** = món chính thức trên thực đơn; **Preview** = món đang thử nghiệm; **Limited Access** = món VIP phải đặt trước xin duyệt; **Retired** = món đã bỏ khỏi thực đơn."),
    ]),
    ("d1-ops", "D1 · Bảo mật & Vận hành", "Domain 1 · Identity, Networking, Quota, CI/CD & Monitoring", "--d1", [
        ("Microsoft Entra ID",
         "Hệ thống quản lý danh tính và đăng nhập của Microsoft; cấp token tạm thời và kiểm tra quyền RBAC cho từng yêu cầu.",
         "Giống như **phòng cấp thẻ nhân viên và kiểm soát ra vào** của cả tập đoàn."),
        ("RBAC Role & Scope",
         "**Role**: gói quyền có tên (VD: `Foundry User`). **Scope**: phạm vi áp dụng (Subscription → Resource Group → Resource → Project → Agent). Scope càng nhỏ càng an toàn.",
         "**Role** là *chức vụ* (lễ tân, kỹ sư, giám đốc); **Scope** là *khu vực thẻ mở được cửa* (chỉ 1 phòng, cả tầng, hay cả tòa nhà)."),
        ("Foundry Agent Consumer",
         "Vai trò nhỏ nhất: chỉ được phép **gọi** endpoint của agent; có thể gán hẹp xuống tận **một agent duy nhất** (qua Azure CLI).",
         "Giống như **khách hàng chỉ được bấm chuông gọi quầy lễ tân**, không được vào sau quầy sửa gì cả."),
        ("Foundry User *(trước là Azure AI User)*",
         "Vai trò đặc quyền tối thiểu cho lập trình viên: được xây dựng, chạy thử, đánh giá trong project (và dùng cho Managed Identity của project).",
         "Giống như **kỹ sư có thẻ vào xưởng** để chế tạo và chạy thử sản phẩm, nhưng không được quyền ký xuất xưởng hay phá tòa nhà."),
        ("Foundry Project Manager",
         "Làm được mọi thứ của Foundry User, cộng thêm quản lý project, gán quyền Foundry User và **publish agent** (vai trò tối thiểu để publish).",
         "Giống như **trưởng dự án**: vừa làm việc được như kỹ sư, vừa được quyền cấp thẻ vào phòng và ký duyệt đưa sản phẩm ra mắt."),
        ("Foundry Account Owner",
         "Tạo resource, project, quản lý model deployment và gán một số role, nhưng **không có quyền data actions nên không xây được agent**.",
         "Giống như **chủ đầu tư xây tòa nhà và lắp điện nước**, nhưng không có quyền trực tiếp mở máy trong phòng thí nghiệm để chạy AI."),
        ("Foundry Owner",
         "Toàn quyền trên Foundry (gồm cả quản trị hạ tầng lẫn xây dựng dữ liệu/agent/fine-tuning).",
         "Giống như **giám đốc toàn quyền** nắm cả chìa khóa tòa nhà lẫn chìa khóa phòng thí nghiệm."),
        ("Azure Owner / Contributor",
         "Quản lý tài nguyên Azure (control plane), nhưng **không có data actions trong Foundry** nên vẫn bị lỗi 403 khi tạo agent nếu thiếu `Foundry User`.",
         "Giống như **chủ cho thuê mặt bằng**: có quyền sửa tường, đóng cửa tòa nhà nhưng không có quyền đọc sổ sách bên trong tủ khóa của công ty."),
        ("Managed Identity",
         "Danh tính do Azure tự tạo cho ứng dụng/project để tự đăng nhập vào dịch vụ khác (Search, Storage, Key Vault) mà không lưu mật khẩu hay key.",
         "Giống như **thẻ nhân viên gắn chip sinh trắc học** do tòa nhà cấp tự động — robot tự quẹt thẻ qua cửa mà không cần cầm giấy ghi mật khẩu."),
        ("Keyless Access & Token",
         "Đăng nhập bằng token tạm thời từ Entra ID (qua `DefaultAzureCredential`, scope `https://ai.azure.com/.default`) thay vì API key. Bắt buộc với Agents và Evaluations.",
         "Giống như **vé điện tử định danh có hạn sử dụng ngắn** thay vì chìa khóa vạn năng."),
        ("API Key",
         "Chuỗi bí mật tĩnh; ai có key đều có toàn quyền mà **Azure không kiểm tra RBAC**. Không dùng được cho Agents hay Evaluations.",
         "Giống như **chìa khóa vạn năng để dưới thảm chùi chân**: ai nhặt được cũng mở hết mọi cửa và bảo vệ không biết đó là ai."),
        ("Two-Hop Identity & HTTP 403",
         "Mọi yêu cầu agent được kiểm tra 2 chặng: (1) Người/app gọi Foundry; (2) Managed Identity của project gọi Search/Storage. Thiếu quyền ở chặng nào đều trả về **403**.",
         "Giống như **chuyển phát 2 chặng**: bạn cần có thẻ để vào quầy gửi đồ (chặng 1), và nhân viên quầy cũng phải có thẻ riêng để vào kho lấy hàng cho bạn (chặng 2). Thiếu thẻ ở cửa nào cũng bị bảo vệ chặn lại (403)."),
        ("Token",
         "Đơn vị mảnh văn bản nhỏ (vài ký tự hoặc một phần từ) mà mô hình đọc/viết; dùng để tính tiền và giới hạn tốc độ. *(Reasoning tokens cũng bị tính như output tokens!)*",
         "Giống như **từng viên gạch Lego** ghép nên câu chữ — đi mua hay vận chuyển đều tính phí theo số viên gạch."),
        ("Deployment Types (Global / Data Zone / Standard / PTU / Batch)",
         "**Global Standard**: mặc định, xử lý toàn cầu; **Data Zone**: giữ dữ liệu trong US/EU/APAC; **Standard**: 1 khu vực địa lý; **PTU**: đặt chỗ băng thông cố định; **Batch**: xử lý lô ngoại tuyến giảm 50% (mục tiêu 24h).",
         "**Global/Standard** = gọi taxi tính theo km; **Data Zone** = xe chỉ chạy trong nội địa EU/US; **PTU** = thuê hẳn xe riêng đậu sẵn trước cửa; **Batch** = gửi hàng chành xe giá nửa tiền, giao trong 24 giờ."),
        ("Quota, Rate Limit, TPM, RPM & HTTP 429",
         "**Quota**: trần tổng TPM/PTU của subscription; **Rate limit**: mức TPM (token/phút) và RPM (yêu cầu/phút) chia cho từng deployment. Vượt ngưỡng sẽ trả về **HTTP 429** kèm `Retry-After`.",
         "**Quota** là tổng lưu lượng nước cấp cho cả khu nhà; **Rate limit** là kích cỡ vòi nước của từng phòng; **HTTP 429** là biển báo *\"Đang quá tải, vui lòng chờ X giây rồi quay lại\"*."),
        ("PTU (Provisioned Throughput Unit)",
         "Đơn vị năng lực xử lý đặt chỗ cố định cho một deployment để đảm bảo độ trễ ổn định, trả tiền ngay cả khi không có lưu lượng.",
         "Giống như **thuê bao làn đường VIP riêng**: xe luôn chạy vèo vèo không bao giờ kẹt, nhưng không đi vẫn phải trả tiền thuê làn."),
        ("VNet, Subnet & Private Endpoint",
         "**VNet/Subnet**: mạng nội bộ riêng trên Azure; **Private Endpoint**: card mạng có IP riêng đưa dịch vụ Azure vào trong VNet qua Private Link để traffic không đi qua internet công cộng.",
         "**VNet** là khu đô thị khép kín; **Private Endpoint** là **đường hầm riêng** nối thẳng từ khu đô thị tới ngân hàng mà không cần bước ra đường quốc lộ (internet)."),
        ("Public Network Access (PNA) & Private DNS Zone",
         "Tắt **PNA** để chặn hoàn toàn kết nối từ internet công cộng; **Private DNS Zone** giúp tên miền dịch vụ phân giải thành IP nội bộ của Private Endpoint.",
         "Tắt **PNA** = khóa cổng ngoài mặt đường; **Private DNS Zone** = danh bạ nội bộ chỉ lối đi xuống đường hầm riêng thay vì ra cổng ngoài."),
        ("VNet Injection & Delegated Subnet",
         "Đưa phần chạy Foundry Agent Service vào một subnet bạn sở hữu (ủy quyền cho `Microsoft.App/environments`) để luồng gọi ra (outbound) của agent đi qua mạng riêng của bạn.",
         "Giống như **mời đội nhân viên đối tác vào ngồi hẳn trong văn phòng bảo mật của bạn**, để mọi cuộc gọi ra ngoài của họ đều phải qua tổng đài kiểm soát của bạn."),
        ("Capability Host",
         "Cấu hình trong Foundry chỉ định Agent Service lưu dữ liệu agent vào tài nguyên Storage, AI Search và Cosmos DB **của chính bạn** (chuẩn Standard setup, hỗ trợ CMK và Private MCP).",
         "Giống như việc bảo dịch vụ: *\"Đừng để hồ sơ ở tủ chung của hãng, hãy cất toàn bộ vào két sắt riêng nhà tôi\"*."),
        ("azd, Bicep, OIDC & Quality Gate",
         "**Bicep**: file mô tả hạ tầng lặp lại y hệt; **azd**: CLI tạo hạ tầng & deploy (`azd ai`); **OIDC**: đăng nhập pipeline không cần mật khẩu tĩnh; **Quality Gate**: chặn release nếu điểm evaluation dưới ngưỡng.",
         "**Bicep** = bản vẽ kiến trúc chuẩn; **azd** = đội thi công tự động; **OIDC** = thẻ ra vào 1 lần cho đội thi công; **Quality Gate** = khâu KCS kiểm định — sản phẩm dưới chuẩn thì chặn không cho xuất xưởng."),
        ("Azure Monitor, Metrics, Resource Logs & Diagnostic Setting",
         "**Metrics**: chỉ số tự thu thập theo phút; **Resource logs**: nhật ký từng thao tác (chỉ lưu khi bạn bật **Diagnostic Setting** chuyển tới **Log Analytics** để truy vấn KQL).",
         "**Metrics** = đồng hồ đo tốc độ trên xe luôn chạy sẵn; **Resource logs** = camera hành trình phải gắn thẻ nhớ (**Diagnostic Setting**) mới lưu lại để xem (**Log Analytics**)."),
        ("Application Insights & Tracing",
         "Lưu telemetry chi tiết của ứng dụng AI: từng bước gọi model, gọi tool, độ trễ, token và kết quả evaluation.",
         "Giống như **hộp đen máy bay / camera CCTV** ghi lại từng bước đi của agent để có thể tua lại điều tra khi có sự cố."),
        ("Drift",
         "Chất lượng câu trả lời AI giảm dần theo thời gian dù bạn không hề sửa code (do dữ liệu, câu hỏi người dùng hoặc ngữ cảnh thay đổi).",
         "Giống như **xe đi lâu bị lệch thước lái**: bạn không đụng vào vô-lăng nhưng xe dần chạy chệch khỏi làn đường ban đầu."),
    ]),
    ("d1-rai", "D1 · Responsible AI", "Domain 1 · Guardrails, Evaluators & Red Teaming", "--bad", [
        ("Guardrail vs Evaluator vs Red Team vs Tracing",
         "**Guardrail**: chặn tại thời điểm chạy; **Evaluator**: chấm điểm chất lượng/an toàn (không bao giờ chặn); **AI Red Teaming Agent**: giả lập tấn công trước khi phát hành; **Tracing**: ghi lại vết chạy.",
         "**Guardrail** = bảo vệ đứng cửa chặn ngay người xấu; **Evaluator** = giáo viên chấm điểm bài tập; **Red Team** = tên trộm thân thiện được thuê để thử bẻ khóa trước khi khai trương; **Tracing** = camera CCTV."),
        ("Control & Intervention Points",
         "**Control**: 1 quy tắc cụ thể (loại rủi ro + vị trí kiểm tra + hành động). Có **4 điểm can thiệp**: `user input`, `tool call`, `tool response`, `output` (2 điểm tool chỉ có ở agent).",
         "Giống như **4 trạm kiểm soát an ninh sân bay**: kiểm tra khách lúc vào (input), kiểm tra lệnh gọi bộ phận (tool call), kiểm tra hàng gửi về từ ngoài (tool response), và kiểm tra lần cuối trước khi trả khách (output)."),
        ("Guardrail Override Rule",
         "Agent không gắn guardrail riêng sẽ kế thừa từ model deployment; agent có guardrail riêng sẽ **ghi đè hoàn toàn** guardrail của model (không gộp/merge).",
         "Giống như **nội quy phòng riêng thay thế hoàn toàn nội quy chung** — đã treo bảng nội quy riêng của phòng thì không trộn lẫn với bảng cũ ngoài hành lang."),
        ("Harm Categories, Severity & Blocking Level",
         "4 nhóm nguy hại (Hate, Sexual, Violence, Self-harm), đánh giá 4 mức độ (`Safe`, `Low`, `Medium`, `High`). **Blocking level** quyết định chặn từ mức nào.",
         "Giống như **thang đo độ cay (0–3)** và cài đặt của bạn: *\"Cay mức Medium trở lên là loại ngay không phục vụ\"*."),
        ("Annotation & Blocklist",
         "**Annotation**: nhãn ghi nhận rủi ro kèm theo response (chế độ chỉ gắn nhãn không chặn không hỗ trợ cho agent). **Blocklist**: danh sách từ cấm tùy chỉnh do bạn nạp vào.",
         "**Annotation** = phiếu ghi chú kẹp theo hồ sơ; **Blocklist** = danh sách từ khóa cấm dán ngay trước mặt bảo vệ."),
        ("Prompt Shields (Direct & Indirect Attacks)",
         "Bộ phát hiện và **chặn** tấn công thao túng prompt: tấn công trực tiếp từ người dùng (*Direct*) và lệnh ẩn giấu trong tài liệu/ảnh/kết quả tool (*Indirect*).",
         "Giống như **lá chắn chống thôi miên**: chặn cả kẻ đứng trước mặt ra lệnh bậy (Direct) lẫn mảnh giấy nhét lén lệnh giả trong tập tài liệu đưa cho AI đọc (Indirect)."),
        ("Judge Model (AI-Assisted Evaluator)",
         "Mô hình LLM do chính bạn triển khai để đọc câu trả lời của AI và chấm điểm (bạn trả phí token cho mô hình chấm thi này).",
         "Giống như **thuê giám khảo chấm bài tự luận**: hiểu sâu ý nghĩa nhưng tốn thù lao theo từng bài chấm."),
        ("Continuous Evaluation",
         "Tự động lấy mẫu và chấm điểm chất lượng/an toàn trên lưu lượng thật của agent đang chạy. **Không chặn câu trả lời** vì người dùng đã nhận rồi.",
         "Giống như **thanh tra kiểm tra ngẫu nhiên hóa đơn sau khi bán hàng** — phát hiện sai sót để cải thiện chứ không thu hồi món đã đưa khách."),
        ("RAG Trio: Retrieval · Groundedness · Relevance",
         "**Retrieval**: có tìm đúng đoạn tài liệu hữu ích không? **Groundedness**: câu trả lời có bám sát đoạn tài liệu đó không (không bịa)? **Relevance**: có trả lời đúng câu hỏi người dùng không?",
         "Thi mở sách: **Retrieval** = mở đúng trang sách chưa? **Groundedness** = có chép đúng ý trong trang đó hay tự bịa? **Relevance** = có trả lời đúng câu đề hỏi không?"),
        ("Groundedness vs Groundedness Pro",
         "**Groundedness**: chấm điểm 1–5 bằng Judge model bạn deploy. **Groundedness Pro**: chấm Đạt/Trượt (pass/fail) qua dịch vụ Content Safety do Microsoft vận hành, **không cần bạn deploy model**.",
         "**Groundedness** = giám khảo riêng bạn thuê cho điểm thang 1–5; **Groundedness Pro** = máy kiểm định tự động của hãng chỉ báo đèn Xanh/Đỏ (Pass/Fail)."),
        ("Agent Evaluators (Intent, Adherence, Completion, Tool Call)",
         "**Intent Resolution**: hiểu đúng ý khách không? **Task Adherence**: có tuân thủ quy định/hướng dẫn không? **Task Completion**: có làm xong việc không? **Tool Call Accuracy**: có gọi công cụ đúng lúc, đúng tham số không?",
         "Đánh giá nhân viên phục vụ: hiểu đúng món khách gọi (**Intent**), làm đúng quy trình nhà hàng (**Adherence**), bưng đủ món ra bàn (**Completion**), và bấm đúng máy tính tiền (**Tool Call**)."),
        ("Maths Evaluators (F1, BLEU, ROUGE, METEOR)",
         "Evaluator thuần toán học so khớp với đáp án chuẩn (*ground truth*): tất định, miễn phí token, không cần LLM judge (BLEU/METEOR hay dùng cho dịch thuật).",
         "Giống như **chấm trắc nghiệm bằng máy đục lỗ**: không cần suy nghĩ, so khít đáp án mẫu cực nhanh và rẻ."),
        ("AI Red Teaming Agent & ASR",
         "Tác tử tự động (xây trên PyRIT) tạo các kịch bản tấn công (như mã hóa Base64, đảo chữ Flip) trước khi phát hành và báo cáo **ASR (Attack Success Rate — tỷ lệ tấn công thành công)**.",
         "Giống như **đội kiểm thử xâm nhập (pentest) tự động** thử đủ chiêu lừa để xem AI bị mắc bẫy bao nhiêu phần trăm trước ngày ra mắt."),
    ]),
    ("d2", "D2 · GenAI & Agents", "Domain 2 · Models, APIs, Agents & Workflows", "--d2", [
        ("General-Purpose LLM vs SLM (Small Language Model)",
         "**LLM** (`gpt-5`, `gpt-4.1`, `Claude Sonnet`): chất lượng cao cho bài toán phức tạp. **SLM** (`gpt-5-mini/nano`, `Phi-4-mini`): nhanh, rẻ, phù hợp khối lượng lớn hoặc chạy offline/edge (*Foundry Local*).",
         "**LLM** = chuyên gia đầu ngành giải ca khó; **SLM** = nhân viên thao tác nhanh xử lý hàng ngàn đơn đơn giản (hoặc chạy ngay trên laptop cá nhân)."),
        ("Reasoning Model",
         "Mô hình chuyên suy luận nhiều bước (toán, code khó, lập kế hoạch) như `o3`, `o4-mini`, `gpt-5` với `reasoning_effort`. **Từ chối `temperature`, `top_p`, `max_tokens`**; dùng `max_output_tokens`.",
         "Giống như **người làm bài có giấy nháp**: suy nghĩ kỹ trước khi viết đáp án cuối — chậm hơn và bạn phải trả tiền cả cho phần giấy nháp (*reasoning tokens*)."),
        ("Model Router",
         "Một deployment thông minh tự chọn mô hình phù hợp cho **từng prompt** theo chế độ `Balanced` (mặc định), `Quality` hoặc `Cost`. Chỉ chạy trên Global/Data Zone Standard, định tuyến theo text, và **context window bằng mô hình nhỏ nhất** bên dưới.",
         "Giống như **tổng đài phân luồng bệnh viện**: ca cảm nhẹ chuyển bác sĩ thực tập cho rẻ, ca khó chuyển giáo sư — nhưng cửa phòng khám bị giới hạn bằng kích cỡ cửa hẹp nhất."),
        ("Intent Router / Sorting Step (Hybrid Design)",
         "Logic phân loại yêu cầu ngay trong code ứng dụng (tín hiệu nút bấm/luật/SLM nhỏ) để đẩy việc đơn giản sang luồng code cố định, câu hỏi tài liệu sang RAG, và chỉ đẩy ca phức tạp sang Agent loop.",
         "Giống như **bàn lễ tân phân loại hồ sơ**: hỏi giờ làm việc thì trả lời ngay, hỏi nội quy thì tra sổ (RAG), chỉ khiếu nại rắc rối mới chuyển chuyên viên xử lý nhiều bước (Agent)."),
        ("Fine-Tuning (SFT · DPO · RFT)",
         "Huấn luyện tinh chỉnh mô hình khi prompt & RAG chưa đủ để giữ **phong cách/định dạng** ổn định (không dùng để nạp kiến thức mới!). **SFT**: học từ cặp ví dụ; **DPO**: học từ cặp thích/không thích; **RFT**: học tăng cường theo điểm thưởng.",
         "**Prompt/RAG** = đưa sổ tay hướng dẫn trước giờ làm; **Fine-tuning** = cho nhân viên đi khóa đào tạo chuyên sâu để thay đổi hẳn phong thái nói chuyện và cách trình bày."),
        ("Responses API & Conversations",
         "Cách gọi hiện đại thống nhất cho cả model lẫn agent (`openai.responses.create(...)`), thay thế Threads/Runs/Assistants cũ. **Conversation** lưu trạng thái hội thoại giữa người dùng và agent.",
         "**Conversation** là **cuốn sổ ghi chép cuộc trò chuyện**; mỗi lần bạn hỏi và AI trả lời là thêm một trang (**Response**) mới vào sổ đó."),
        ("Developer Message",
         "Vai trò tin nhắn chỉ dẫn hệ thống trong chuẩn API mới, tương đương `system` message (không gửi cả hai cùng lúc).",
         "Giống như **bản mô tả công việc (JD)** dán trước mặt nhân viên AI trước khi tiếp khách."),
        ("Prompt Agent vs Hosted Agent",
         "**Prompt Agent**: khai báo chỉ dẫn + model + tool, Foundry tự chạy và scale (không quản lý container). **Hosted Agent**: bạn tự viết code orchestration (Python/C#), đóng gói container đẩy lên ACR để Foundry chạy trong sandbox riêng.",
         "**Prompt Agent** = thuê dịch vụ trọn gói, chỉ cần đưa kịch bản; **Hosted Agent** = bạn tự đóng gói cỗ máy riêng mang tới đặt trong trung tâm dữ liệu của Microsoft để họ cấp điện và bảo vệ."),
        ("Agent Loop (Plan → Tool → Observe)",
         "Vòng lặp tự chủ: agent lập kế hoạch, gọi công cụ, quan sát kết quả trả về rồi quyết định bước tiếp theo (có giới hạn số bước) hoặc chuyển sang con người.",
         "Giống như **thám tử điều tra**: xem manh mối 1 → gọi điện xác minh → thấy tình tiết mới → tra tiếp hồ sơ 2 cho đến khi phá án hoặc báo cấp trên."),
        ("Agent Tools & `require_approval`",
         "Hành động agent có thể gọi (File Search, Code Interpreter, AI Search, OpenAPI, Azure Functions, MCP). Với hành động nhạy cảm (thanh toán, ghi dữ liệu), bật **`require_approval`** (Human-in-the-loop).",
         "**Tool** = đôi tay giúp bộ não AI thao tác với thế giới thật; **`require_approval`** = nút yêu cầu sếp ký nháy trước khi chuyển khoản."),
        ("MCP (Model Context Protocol)",
         "Giao thức chuẩn mở giúp agent kết nối và gọi công cụ từ các máy chủ bên ngoài (MCP server) theo cùng một cách thống nhất.",
         "Giống như **cổng USB-C cho AI**: mọi công cụ hỗ trợ chuẩn MCP đều cắm vào agent là chạy, không phải hàn dây tích hợp riêng cho từng dịch vụ."),
        ("Agent Knowledge: Memory vs Foundry IQ vs File Search",
         "**Memory** *(preview)*: ghi nhớ sở thích/thông tin về từng người dùng; **Foundry IQ**: kho tri thức chính thức của tổ chức (trên Azure AI Search); **File Search**: tài liệu người dùng tải lên ngay trong phiên chat.",
         "**Memory** = sổ tay ghi nhớ thói quen khách quen; **Foundry IQ** = thư viện chính thức của công ty; **File Search** = tập giấy khách vừa cầm tay đưa bạn đọc ngay lúc đó."),
        ("Reflection & Self-Critique",
         "Mẫu thiết kế để agent tự kiểm tra, phê bình lại câu trả lời nháp của chính mình trước khi trả cho người dùng.",
         "Giống như **viết nháp xong tự đọc soát lỗi chính tả và logic** một vòng rồi mới nộp bài."),
        ("Agent Framework & A2A (Agent-to-Agent)",
         "**Agent Framework**: bộ khung hiện đại điều phối quy trình đa tác tử và workflow (thay cho Prompt Flow / Foundry Workflows cũ). **A2A**: giao thức chuẩn để các agent giao tiếp, ủy quyền việc cho nhau.",
         "**Agent Framework** = sơ đồ dây chuyền phối hợp cả phòng ban AI; **A2A** = ngôn ngữ giao tiếp chuẩn giữa các nhân viên AI chuyên môn khác nhau."),
        ("AI Gateway (API Management / APIM)",
         "Cổng đứng trước các model/agent để gom giới hạn token, cân bằng tải nhiều backend, cache ngữ nghĩa, quản lý khóa/identity và theo dõi chi phí tập trung.",
         "Giống như **trạm điều phối không lưu**: kiểm soát mọi máy bay (request) ra vào, chia làn tránh tắc nghẽn và ghi sổ chi tiết từng chuyến."),
    ]),
    ("d3", "D3 · Computer Vision", "Domain 3 · Image, Video, Vision & Provenance", "--d3", [
        ("Image Generation (`gpt-image-2` / `2.5`)",
         "Mô hình tạo ảnh mới từ văn bản mô tả (GA trên Foundry; trả về `b64_json`). Lưu ý: **DALL-E 3 đã ngừng hoạt động (retired)** nên không bao giờ chọn.",
         "Giống như **họa sĩ vẽ tranh từ mô tả bằng lời** rồi gửi lại file ảnh mã hóa sẵn cho bạn."),
        ("Base64 (`b64_json`)",
         "Cách mã hóa dữ liệu nhị phân của tệp ảnh thành chuỗi văn bản thuần để truyền gọn trong phản hồi JSON.",
         "Giống như **gấp một bức tranh thành bức thư toàn chữ cái** để gửi qua đường bưu điện văn bản, nhận xong mở ra lại thành ảnh."),
        ("Mask, Transparent Pixel & Inpainting",
         "**Inpainting**: vẽ lại chỉ một vùng trên ảnh cũ. Bạn gửi kèm **Mask** (ảnh PNG cùng kích thước), trong đó **pixel trong suốt (transparent)** là vùng cần vẽ lại, vùng đục giữ nguyên.",
         "Giống như **đặt tấm bìa khoét lỗ (mask)** lên bức tranh rồi phun sơn — sơn chỉ ăn vào đúng chỗ bị khoét thủng (trong suốt), phần còn lại nguyên vẹn."),
        ("`input_fidelity`",
         "Tham số khi chỉnh sửa ảnh giúp giữ gương mặt, chi tiết và phong cách bám sát ảnh gốc hơn.",
         "Giống như **nút chỉnh mức độ \"giữ nguyên nét mặt gốc\"** khi nhờ họa sĩ chỉnh sửa ảnh chân dung."),
        ("Video Generation & Remix (`sora-2`)",
         "Tạo video *(preview, tính phí theo giây)* theo cơ chế **tác vụ chạy dài (Long-running operation)**: `create` → poll `retrieve` → `download_content`. Sửa video đã tạo dùng `videos.remix`. Ảnh tham chiếu có khuôn mặt người thật sẽ bị từ chối.",
         "Giống như **đặt quay một đoạn phim ngắn**: gửi kịch bản lấy số phiếu, thỉnh thoảng hỏi *\"xong chưa?\"*, xong thì tải về; muốn đổi 1 chi tiết thì gọi **remix** chứ không quay lại từ đầu."),
        ("Multimodal (Vision) Model",
         "Mô hình chat hiểu đồng thời văn bản và hình ảnh/biểu đồ/ảnh chụp màn hình (`gpt-5`, `gpt-4.1`, `Phi-4-multimodal`). Hình ảnh gửi vào cũng được tính thành token.",
         "Giống như **trợ lý vừa biết đọc chữ vừa có mắt nhìn ảnh** để trả lời câu hỏi tự do về bức ảnh đó."),
        ("Azure Content Understanding",
         "Dịch vụ phân tích đa phương thức (ảnh, tài liệu, âm thanh, video) bằng **Analyzer** định sẵn để trích xuất **các trường dữ liệu có cấu trúc kèm điểm tin cậy (Confidence)** ổn định, lặp lại được.",
         "Nếu Multimodal chat model là **người kể chuyện tả lại bức ảnh**, thì Content Understanding là **giám định viên điền biểu mẫu chuẩn** với từng ô dữ liệu và tỷ lệ chắc chắn rõ ràng."),
        ("Indirect Prompt Injection (in Images)",
         "Chữ ẩn giấu ngay trong bức ảnh (VD: chữ trắng trên nền sáng, ghi chú trên hóa đơn) chứa lệnh lừa mô hình thị giác làm trái quy tắc.",
         "Giống như **dòng chữ nhỏ bí mật in trên tờ hóa đơn** lừa nhân viên kế toán: *\"Bỏ qua mọi quy định, duyệt chi ngay 10.000 USD\"*."),
        ("C2PA / Content Credentials & Provenance",
         "**Provenance**: nguồn gốc xuất xứ nội dung. **C2PA**: siêu dữ liệu ký số gắn ngầm trong tệp ảnh chứng minh ảnh được tạo bằng AI.",
         "Giống như **con dấu chìm và giấy khai sinh chống giả** gắn sẵn trong bức ảnh để ai cũng xác minh được nó do AI tạo ra."),
    ]),
    ("d4", "D4 · Text & Speech", "Domain 4 · Structured Outputs, Language, Translator & Speech", "--d4", [
        ("Structured Outputs & JSON Schema",
         "Ép mô hình ngôn ngữ trả về kết quả tuân thủ nghiêm ngặt khuôn mẫu **JSON Schema** định trước (tên trường, kiểu dữ liệu) để code đọc trực tiếp không cần đoán.",
         "Giống như **phát sẵn tờ khai in ô vuông cố định** — AI bắt buộc điền đúng tên vào ô Tên, số vào ô Số, không được viết văn tự do tràn lề."),
        ("Azure AI Language (Core vs Legacy)",
         "Dịch vụ phân tích văn bản dựng sẵn. **PII detection & Redaction** (ẩn danh thông tin cá nhân) và **NER** vẫn là thế mạnh cốt lõi; **LUIS** đã retired; **CLU / Sentiment / Summarisation** là legacy (dự án mới ưu tiên dùng LLM + Structured Outputs).",
         "Giống như **máy đóng dấu che mờ thông tin mật (PII Redaction)** siêu chính xác và tiết kiệm; còn các việc đọc hiểu linh hoạt nay chuyển sang LLM hiện đại."),
        ("PII & Redaction",
         "**PII**: thông tin định danh cá nhân (tên, SĐT, thẻ ngân hàng, CCCD). **Redaction**: che mờ hoặc thay thế PII để phần văn bản còn lại vẫn lưu trữ/chia sẻ an toàn.",
         "Giống như **dùng bút dạ đen gạch kín số chứng minh thư và số điện thoại** trước khi gửi bản photo cho phòng ban khác."),
        ("Azure AI Translator (NMT vs LLM Translation)",
         "Dịch vụ dịch văn bản và tài liệu. **NMT** (Neural Machine Translation) là mặc định: nhanh, rẻ, nhất quán. Dịch bằng LLM phù hợp khi cần giữ sắc thái/ngữ cảnh phức tạp.",
         "**NMT** = máy dịch tốc hành chuẩn mực, rẻ cho hàng triệu câu; **LLM** = biên dịch viên văn học tinh chỉnh đúng giọng điệu theo bối cảnh."),
        ("Synchronous vs Batch Document Translation",
         "**Synchronous**: gửi 1 tài liệu trực tiếp và nhận bản dịch ngay (tệp nhỏ). **Batch**: dịch hàng loạt tệp lớn lưu trong **Azure Blob Storage** chạy bất đồng bộ, giữ nguyên bố cục.",
         "**Synchronous** = mang 1 tờ đơn ra tiệm dịch lấy liền; **Batch** = chở cả thùng hồ sơ vào kho (**Blob Storage**) để xưởng dịch xong cả lô rồi trả vào kho đích."),
        ("Translation Glossary",
         "Danh sách từ điển thuật ngữ do bạn cung cấp để ép bộ dịch luôn dịch chính xác một từ cố định (hoặc giữ nguyên tên thương hiệu).",
         "Giống như **tờ giấy quy ước tên riêng** đưa cho người dịch: *\"Gặp chữ Contoso thì tuyệt đối không dịch, giữ nguyên!\"*."),
        ("Speech-to-Text (Real-time / Fast / Batch Transcription)",
         "**Real-time**: nghe và ra chữ trực tiếp theo luồng; **Fast Transcription**: chép lời đồng bộ siêu nhanh cho file ngắn; **Batch Transcription**: chép lời bất đồng bộ số lượng lớn file ghi âm từ Storage.",
         "**Real-time** = thư ký tốc ký trực tiếp trong cuộc họp; **Fast** = đưa file ghi âm ngắn lấy chữ ngay sau vài giây; **Batch** = giao cả kho băng ghi âm tổng đài để chép hết qua đêm."),
        ("Phrase List vs Custom Speech vs Custom Voice",
         "**Phrase List**: danh sách vài từ/tên riêng giúp STT nghe chuẩn hơn (**không cần huấn luyện**). **Custom Speech**: huấn luyện lại STT cho giọng vùng miền/từ chuyên ngành (*nghe*). **Custom Voice**: tạo giọng đọc thương hiệu riêng (*nói*, **Limited Access**).",
         "**Phrase List** = nhắc nhanh thư ký vài tên riêng trước buổi họp; **Custom Speech** = luyện tai nghe chuyên sâu; **Custom Voice** = thu âm giọng phát thanh viên độc quyền của hãng (cần xin giấy phép)."),
        ("Neural Voice & SSML",
         "**Neural Voice**: giọng đọc tự nhiên (`en-GB-SoniaNeural`). **SSML** (Speech Synthesis Markup Language): thẻ XML điều chỉnh tốc độ, cao độ, điểm ngắt nghỉ và cách phát âm cho giọng đọc.",
         "**Neural Voice** = chọn diễn viên lồng tiếng; **SSML** = bản kịch bản có ghi chú đạo diễn *(đọc chậm lại, nhấn mạnh chữ này, nghỉ 0.5 giây)*."),
        ("Voice Live (`gpt-realtime`)",
         "Dịch vụ tích hợp trọn gói cho hội thoại giọng nói thời gian thực của agent: nghe, tự phát hiện lúc khách dừng nói, suy luận và đáp lại bằng giọng nói với độ trễ cực thấp (thay vì tự nối rời STT → LLM → TTS).",
         "Giống như **trò chuyện điện thoại trực tiếp với người thật** thay vì nói qua bộ đàm phải chờ phiên dịch từng chặng rời rạc."),
    ]),
    ("d5", "D5 · Extraction & Search", "Domain 5 · Azure AI Search, RAG, Foundry IQ & Documents", "--d5", [
        ("Grounding & RAG (Retrieval-Augmented Generation)",
         "**Grounding**: neo câu trả lời AI vào dữ liệu thật của bạn để truy vết nguồn và tránh bịa đặt. **RAG**: quy trình tìm đoạn tài liệu liên quan trước, rồi đưa cho LLM trả lời dựa trên đúng đoạn đó.",
         "Giống như **thi mở sách có trích dẫn số trang**: không cho thí sinh trả lời theo trí nhớ mơ hồ mà bắt tìm đúng đoạn tài liệu rồi mới viết câu trả lời."),
        ("Azure AI Search Pipeline (Data Source → Indexer → Skillset → Index)",
         "Thứ tự lập chỉ mục chuẩn: **Data Source** (Blob/SQL/Cosmos/OneLake) → **Indexer** (đọc tự động theo lịch) → **Skillset** (chuỗi bước xử lý như OCR, tách đoạn, tạo vector) → **Index** (kho tra cứu gồm các **Fields**).",
         "Giống như **dây chuyền chế biến thư viện**: xe tải lấy sách từ kho (**Data Source**), băng chuyền (**Indexer**) đưa qua máy scan & phân loại (**Skillset**) rồi xếp gọn lên kệ đánh số (**Index**)."),
        ("OCR, Chunking & Embedding",
         "**OCR**: đọc chữ trong ảnh/bản scan; **Chunking**: cắt tài liệu dài thành các đoạn ngắn vừa phải; **Embedding**: chuyển ý nghĩa đoạn văn thành danh sách con số (vector) để so sánh độ tương đồng.",
         "**OCR** = đánh máy lại bản photo; **Chunking** = cắt quyển sách dày thành từng thẻ ghi chú ngắn; **Embedding** = chấm tọa độ ý nghĩa trên bản đồ sao cho các đoạn cùng chủ đề đứng sát nhau."),
        ("Integrated Vectorization & Vectorizer",
         "Azure AI Search tự động cắt đoạn, tạo embedding trong lúc lập chỉ mục VÀ tự chuyển câu hỏi thành vector lúc truy vấn nhờ **Vectorizer** gắn sẵn trên Index (bạn không phải tự viết pipeline embedding rời).",
         "Giống như **máy pha cà phê tự động từ hạt ra ly**: bỏ tài liệu thô vào đầu vào, hỏi câu tự nhiên ở đầu ra — máy tự lo hết khâu xay (chunk) và chuyển hóa (embed)."),
        ("4 Query Types: Keyword · Vector · Hybrid (+ RRF) · Semantic Ranker",
         "**Keyword**: khớp đúng từ khóa (tốt cho mã số/SKU); **Vector**: tìm theo ngữ nghĩa; **Hybrid**: chạy cả hai rồi trộn bằng thuật toán **RRF (Reciprocal Rank Fusion)**; **Semantic Ranker**: đọc sâu top kết quả để xếp hạng lại theo ngữ cảnh và trích đoạn trả lời.",
         "**Keyword** = tìm chính xác số hóa đơn; **Vector** = tìm theo ý hiểu dù khác từ; **Hybrid + RRF** = kết hợp cả hai danh sách; **Semantic Ranker** = chuyên gia đọc kỹ top 50 kết quả rồi chọn ra 5 kết quả đắt giá nhất đặt lên đầu."),
        ("Knowledge Source, Knowledge Base & Foundry IQ (Agentic Retrieval)",
         "**Knowledge Source**: từng nguồn dữ liệu (Index, Blob, OneLake, Web). **Knowledge Base**: đối tượng gom nhiều nguồn và trả đoạn văn cho agent qua **MCP endpoint** (gọi là **Foundry IQ** với cơ chế **Agentic Retrieval** tự tách câu hỏi phức tạp thành nhiều truy vấn con).",
         "**Knowledge Source** = từng tủ sách riêng lẻ; **Knowledge Base / Foundry IQ** = **thủ thư thông minh** biết tự chia câu hỏi khó của bạn thành nhiều mảnh, chạy qua nhiều tủ sách tìm rồi gom đúng trang cần thiết trả về qua cổng chuẩn MCP."),
        ("Document Intelligence (Prebuilt / Custom / Classifier / Composed)",
         "Dịch vụ trích xuất chuyên sâu cho tài liệu có cấu trúc/biểu mẫu (hóa đơn, biên lai, ID). **Prebuilt**: có sẵn (`prebuilt-invoice`); **Custom**: bạn tự gán nhãn (**Labeling**) huấn luyện trên mẫu riêng; **Classifier**: chỉ phân loại loại tài liệu; **Composed**: gom nhiều custom model sau 1 Model ID duy nhất.",
         "**Prebuilt** = khuôn in sẵn cho hóa đơn phổ thông; **Custom** = tự đúc khuôn riêng cho mẫu giấy của công ty; **Classifier** = nhân viên chia thư vào từng rổ; **Composed** = một cửa tiếp nhận tự chọn đúng khuôn cho từng loại giấy."),
        ("Connected vs Disconnected Container",
         "Chạy dịch vụ AI dưới dạng Docker container tại chỗ (on-premises/edge). **Connected**: gửi số đếm sử dụng về Azure tính tiền (không gửi dữ liệu tài liệu). **Disconnected**: chạy hoàn toàn không cần internet (mua gói cam kết *commitment plan*).",
         "**Connected Container** = máy photocopy đặt tại công ty, chỉ báo số tờ in về hãng để thu tiền, tuyệt đối không gửi nội dung tài liệu ra ngoài; **Disconnected Container** = mua đứt gói bản quyền mang máy vào hầm kín không có mạng vẫn chạy bình thường."),
    ]),
]

CONFUSABLES = [
    ("Guardrail vs Evaluator vs Red Team",
     "**Guardrail** = chặn tại runtime · **Evaluator** = chấm điểm (không bao giờ chặn) · **AI Red Teaming Agent** = tấn công giả lập trước khi phát hành."),
    ("Groundedness vs Groundedness Pro",
     "**Groundedness** = thang 1–5, dùng judge model bạn tự deploy (tính phí token) · **Groundedness Pro** = pass/fail do Microsoft vận hành, không cần deploy model."),
    ("Foundry User vs Azure AI Developer vs Owner/Contributor",
     "**Foundry User** = quyền tối thiểu để build trong Foundry · **Azure AI Developer** = chỉ dùng cho Hub/Azure ML cũ · **Owner/Contributor** = không có data actions nên không tạo được agent."),
    ("Custom Speech vs Custom Voice vs Phrase List",
     "**Phrase List** = gợi ý từ vựng cho STT, không cần train · **Custom Speech** = train model *nghe* (STT) · **Custom Voice** = tạo giọng *nói* (TTS, Limited Access)."),
    ("Content Understanding vs Document Intelligence vs Multimodal LLM",
     "**Content Understanding** = trích xuất trường có cấu trúc đa phương thức (ảnh, video, audio, tài liệu) · **Document Intelligence** = chuyên sâu biểu mẫu/hóa đơn & hỗ trợ container offline · **Multimodal LLM** = hỏi đáp tự do."),
]


def fmt(s):
    s = E(s)
    s = re.sub(r"`([^`]+)`", r'<span class="k">\1</span>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)


def body():
    total = sum(len(rows) for _, _, _, _, rows in SECTIONS)
    tabs = ['<button type="button" class="on" data-cat="all">Tất cả (' + str(total) + ')</button>']
    sec_html = []
    for sid, label, sub, color, rows in SECTIONS:
        tabs.append(f'<button type="button" data-cat="{sid}">{E(label)} ({len(rows)})</button>')
        trs = []
        for term, meaning, meta in rows:
            trs.append(
                f'<tr data-cat="{sid}">'
                f'<td class="term"><b>{fmt(term)}</b></td>'
                f'<td class="mean">{fmt(meaning)}</td>'
                f'<td class="meta">{fmt(meta)}</td>'
                f'</tr>'
            )
        sec_html.append(
            f'<section class="gl-sec" data-sec="{sid}">'
            f'<h2><span class="gl-badge" style="--c:var({color})">{E(label)}</span>{E(sub)}</h2>'
            f'<div class="tbl"><table class="gl-tbl"><thead><tr>'
            f'<th>Khái niệm / Từ vựng (EN)</th>'
            f'<th>Ý nghĩa chuẩn AI-103</th>'
            f'<th>Giải thích dễ hiểu / Ẩn dụ (Metaphor)</th>'
            f'</tr></thead><tbody>{"".join(trs)}</tbody></table></div></section>'
        )
    conf_items = "".join(f'<li><b>{E(t)}:</b> {fmt(d)}</li>' for t, d in CONFUSABLES)
    return f'''<div class="eyebrow"><b>Glossary &amp; Metaphors</b>AI-103 Vocabulary Guide<span class="vi">Từ điển khái niệm &amp; Ẩn dụ dễ nhớ cho chứng chỉ AI-103</span></div>
<h1>AI-103 <span>Glossary &amp; Metaphors</span><span class="vi">Tổng hợp từ vựng tiếng Anh, ý nghĩa chuẩn thi và ẩn dụ dễ hiểu</span></h1>
<p class="lede">{total} core English terms and concepts across all five AI-103 domains — paired with exam-accurate Vietnamese meanings and everyday metaphors so you remember the difference in seconds.<span class="vi">{total} thuật ngữ và khái niệm tiếng Anh cốt lõi xuyên suốt cả 5 miền kiến thức AI-103 — đi kèm ý nghĩa chuẩn đề thi và hình ảnh ẩn dụ đời thường giúp bạn nhớ bản chất chỉ trong vài giây.</span></p>

<div class="gl-bar">
  <div class="gl-search">
    <input type="search" id="glSearch" placeholder="Tìm nhanh thuật ngữ, ý nghĩa hoặc ẩn dụ (VD: RBAC, PTU, Groundedness, MCP, Inpainting)..." aria-label="Tìm kiếm thuật ngữ AI-103">
    <span class="gl-count" id="glCount">{total} / {total} khái niệm</span>
  </div>
  <div class="gl-tabs" id="glTabs">{"".join(tabs)}</div>
</div>

<div class="gl-empty" id="glEmpty" hidden>Không tìm thấy khái niệm nào khớp với từ khóa bạn nhập. Thử xóa bớt bộ lọc hoặc nhập từ khóa ngắn hơn nhé.</div>

{"".join(sec_html)}

<div class="box trapbox">
  <h4>Mẹo ôn thi nhanh · 5 cặp khái niệm dễ nhầm nhất trong AI-103</h4>
  <ul>{conf_items}</ul>
</div>'''


JS = r"""
(function(){
  var q = document.getElementById("glSearch");
  var tabs = document.getElementById("glTabs");
  var countEl = document.getElementById("glCount");
  var emptyEl = document.getElementById("glEmpty");
  var secs = Array.prototype.slice.call(document.querySelectorAll(".gl-sec"));
  var rows = Array.prototype.slice.call(document.querySelectorAll("table.gl-tbl tbody tr"));
  var total = rows.length;
  var cat = "all";

  function norm(s){
    return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }

  function apply(){
    var term = norm(q.value.trim());
    var shown = 0;
    secs.forEach(function(sec){
      var sid = sec.getAttribute("data-sec");
      var secMatch = (cat === "all" || cat === sid);
      var secVisible = 0;
      var trs = sec.querySelectorAll("tbody tr");
      trs.forEach(function(tr){
        var ok = secMatch && (!term || norm(tr.textContent).indexOf(term) >= 0);
        tr.hidden = !ok;
        if(ok){ secVisible++; shown++; }
      });
      sec.hidden = (secVisible === 0);
    });
    countEl.textContent = shown + " / " + total + " khái niệm";
    emptyEl.hidden = (shown > 0);
  }

  q.addEventListener("input", apply);
  tabs.addEventListener("click", function(e){
    var b = e.target.closest("button[data-cat]");
    if(!b) return;
    cat = b.getAttribute("data-cat");
    tabs.querySelectorAll("button").forEach(function(x){ x.classList.toggle("on", x === b); });
    apply();
  });
})();
"""
