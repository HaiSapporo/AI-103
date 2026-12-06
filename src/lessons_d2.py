"""Domain 2 teaching cards: Implement generative AI and agentic solutions (30-35%).
Each card: one-liner, bridge from CCA-F, how it works (steps), must-know facts, traps, checks (practice item ids)."""
L = "https://learn.microsoft.com/en-us/azure/foundry/"
CLUSTERS = [
 ("A", "Build generative applications with Foundry\n::vi::Xây dựng ứng dụng AI tạo sinh với Microsoft Foundry"),
 ("B", "Build agents with Foundry\n::vi::Xây dựng tác tử (Agents) với Microsoft Foundry"),
 ("C", "Optimise and operationalise\n::vi::Tối ưu hóa và vận hành"),
]
CARDS = [
# ---- A ----
dict(id="2.1", c="A", title="Connect an app to a Foundry project\n::vi::Kết nối ứng dụng với một dự án Foundry",
 one="One project endpoint, one keyless credential, and you get an OpenAI-compatible client for models and agents.\n::vi::Một project endpoint và một thông tin xác thực không dùng khóa (keyless credential) là đủ để tạo client tương thích OpenAI dùng cho cả mô hình lẫn agent.",
 bridge="Like creating an `Anthropic()` client with an API key, except Azure prefers your Entra identity over a key, and the client is bound to a **project**.\n::vi::Giống như tạo client `Anthropic()` với API key, chỉ khác là Azure ưu tiên danh tính Entra ID thay cho key, và client được gắn với một **project**.",
 steps=[
  "`AIProjectClient(endpoint, DefaultAzureCredential())`\n::vi::Khởi tạo `AIProjectClient(endpoint, DefaultAzureCredential())`",
  "`project.get_openai_client()`\n::vi::Lấy client tương thích OpenAI qua `project.get_openai_client()`",
  "`client.responses.create(model=..., input=...)`\n::vi::Gọi mô hình bằng `client.responses.create(model=..., input=...)`",
 ],
 facts=[
  "Endpoint: `https://<resource>.services.ai.azure.com/api/projects/<project>`.\n::vi::Định dạng endpoint: `https://<resource>.services.ai.azure.com/api/projects/<project>`.",
  "Package `azure-ai-projects` 2.x; 1.x code doesn't run on it.\n::vi::Dùng gói `azure-ai-projects` phiên bản 2.x; mã nguồn viết cho bản 1.x không chạy được trên bản này.",
  "Direct model calls can also use `OpenAI(base_url=\".../openai/v1/\")` with an Entra token: no `api-version`.\n::vi::Gọi trực tiếp mô hình cũng có thể dùng `OpenAI(base_url=\".../openai/v1/\")` kèm Entra token, không cần `api-version`.",
 ],
 traps=[
  "`AzureOpenAI()` with an `api-version` is the older pattern.\n::vi::`AzureOpenAI()` kèm `api-version` là mẫu lập trình cũ.",
  "Agents and evaluations need Entra ID; keys fail there.\n::vi::Agents và evaluations bắt buộc dùng Entra ID; dùng API key sẽ lỗi.",
 ],
 checks=["d2-c1","d2-q18"], src=L+"quickstarts/get-started-code"),
dict(id="2.2", c="A", title="Deploy and consume models\n::vi::Triển khai và sử dụng mô hình",
 one="Pick a model from the catalogue, deploy it with a deployment type, then call it through the Responses API.\n::vi::Chọn mô hình từ danh mục, triển khai theo một kiểu deployment phù hợp, rồi gọi thông qua Responses API.",
 bridge="Same as choosing Haiku, Sonnet or Opus for a job; here the catalogue also has GPT, Llama, Phi and Claude, and each needs a **deployment** first (except preview instant models).\n::vi::Tương tự chọn Haiku, Sonnet hay Opus cho từng tác vụ; tại đây danh mục còn có GPT, Llama, Phi và Claude, và mỗi mô hình đều cần tạo **deployment** trước (trừ các instant models bản preview).",
 steps=[
  "Choose a model (small, large, reasoning, multimodal, code)\n::vi::Chọn mô hình (nhỏ, lớn, reasoning, đa phương thức, lập trình)",
  "Deploy it (Global Standard to start)\n::vi::Triển khai mô hình (bắt đầu với Global Standard)",
  "Call it by deployment name\n::vi::Gọi mô hình bằng tên bản triển khai (deployment name)",
 ],
 facts=[
  "Reasoning models reject `temperature`, `top_p`, `max_tokens`; use `max_output_tokens` and `reasoning_effort`.\n::vi::Reasoning models từ chối `temperature`, `top_p`, `max_tokens`; hãy dùng `max_output_tokens` và `reasoning_effort`.",
  "Reasoning tokens are billed as output tokens.\n::vi::Reasoning tokens được tính phí như output tokens.",
  "A developer message equals a system message; don't send both.\n::vi::Developer message có vai trò tương đương system message; không gửi cả hai cùng lúc.",
 ],
 traps=[
  "`max_tokens` on a reasoning model is an error.\n::vi::Truyền `max_tokens` cho reasoning model sẽ gây lỗi.",
  "Bigger isn't the default answer: the stem's constraint (cost, latency, modality) decides.\n::vi::Mô hình lớn hơn không mặc nhiên là đáp án đúng: ràng buộc trong đề (chi phí, độ trễ, dạng dữ liệu) mới là yếu tố quyết định.",
 ],
 checks=["d2-q12"], src=L+"openai/how-to/reasoning"),
dict(id="2.3", c="A", title="Implement RAG\n::vi::Triển khai RAG",
 one="Retrieve the right passages first, then ask the model to answer only from them.\n::vi::Truy xuất đúng các đoạn tài liệu liên quan trước, sau đó yêu cầu mô hình chỉ trả lời dựa trên chúng.",
 bridge="Exactly the RAG pattern from CCA-F context management; Azure supplies the retriever (Azure AI Search, Foundry IQ, file search).\n::vi::Đúng chuẩn mẫu RAG trong quản lý ngữ cảnh của CCA-F; Azure cung cấp bộ truy xuất (Azure AI Search, Foundry IQ, File Search).",
 steps=[
  "Index content in Azure AI Search\n::vi::Lập chỉ mục nội dung trong Azure AI Search",
  "Attach the Search tool (or a knowledge base) to the agent\n::vi::Gắn công cụ Azure AI Search (hoặc một knowledge base) vào agent",
  "The agent retrieves, then answers with citations\n::vi::Agent truy xuất thông tin rồi trả lời kèm trích dẫn",
 ],
 facts=[
  "Search tool `query_type` defaults to `vector_semantic_hybrid`; `top_k` defaults to 5.\n::vi::Công cụ tìm kiếm có `query_type` mặc định là `vector_semantic_hybrid`; `top_k` mặc định là 5.",
  "The project's managed identity needs Search Index Data Contributor and Search Service Contributor.\n::vi::Managed identity của dự án cần hai vai trò Search Index Data Contributor và Search Service Contributor.",
  "File search = documents the user uploads; Foundry IQ = curated organisational knowledge.\n::vi::File Search = tài liệu người dùng tải lên; Foundry IQ = tri thức đã tuyển chọn của toàn tổ chức.",
 ],
 traps=[
  "Pure vector search misses exact codes and IDs; hybrid catches them.\n::vi::Tìm kiếm vector thuần túy dễ bỏ sót mã sản phẩm và ID chính xác; hybrid search bắt trúng được chúng.",
  "File search isn't for shared company knowledge.\n::vi::File Search không dùng cho kho tri thức dùng chung của công ty.",
 ],
 checks=["d2-n1","d2-m2"], src=L+"agents/how-to/tools/ai-search"),
dict(id="2.4", c="A", title="Design workflows and multi-step pipelines\n::vi::Thiết kế Workflow và quy trình nhiều bước",
 one="Chain model calls, tools and rules into a defined flow; build new ones on Microsoft Agent Framework.\n::vi::Kết nối các lệnh gọi mô hình, công cụ và quy tắc thành luồng xác định sẵn; xây dựng hệ thống mới trên Microsoft Agent Framework.",
 bridge="The workflow-vs-agent choice from CCA-F: a fixed sequence (workflow) vs the model choosing steps (agent). Same decision here.\n::vi::Bài toán chọn Workflow hay Agent trong CCA-F: chuỗi bước cố định (workflow) so với mô hình tự chọn bước (agent) — nguyên tắc quyết định hoàn toàn tương tự.",
 steps=[
  "Fixed steps → a workflow (graph)\n::vi::Các bước cố định → dùng Workflow (đồ thị)",
  "Model chooses steps → an agent\n::vi::Mô hình tự chọn bước → dùng Agent",
  "Use Agent Framework for both in new code\n::vi::Dùng Microsoft Agent Framework cho cả hai khi viết mã mới",
 ],
 facts=[
  "Agent Framework 1.0 (Python, .NET) succeeds Semantic Kernel and AutoGen.\n::vi::Agent Framework 1.0 (Python, .NET) kế nhiệm Semantic Kernel và AutoGen.",
  "Prompt flow retires 20 April 2027.\n::vi::Prompt flow ngừng hỗ trợ vào ngày 20/04/2027.",
  "Foundry Workflows (preview) retire 1 December 2026.\n::vi::Foundry Workflows (preview) ngừng hỗ trợ vào ngày 01/12/2026.",
 ],
 traps=[
  "Prompt flow or Workflows for a new long-lived build = the retiring answer.\n::vi::Chọn Prompt flow hoặc Foundry Workflows cho hệ thống mới vận hành lâu dài = đáp án sắp ngừng hỗ trợ.",
 ],
 checks=["d2-q13"], src="https://learn.microsoft.com/en-us/agent-framework/overview/"),
dict(id="2.5", c="A", title="Evaluate models and apps\n::vi::Đánh giá mô hình và ứng dụng",
 one="Score quality, groundedness, relevance and safety on a dataset before release, with built-in evaluators.\n::vi::Chấm điểm chất lượng, groundedness, relevance và độ an toàn trên tập dữ liệu trước khi phát hành bằng các built-in evaluators.",
 bridge="LLM-as-judge and golden sets from CCA-F; Foundry ships the judges and runs them in the cloud.\n::vi::Tương tự mô hình LLM-as-judge và bộ dữ liệu chuẩn (golden sets) trong CCA-F; Microsoft Foundry tích hợp sẵn các giám khảo và chạy chúng trên đám mây.",
 steps=[
  "Upload a JSONL dataset\n::vi::Tải lên tập dữ liệu JSONL",
  "Pick evaluators (`builtin.<name>`)\n::vi::Chọn các bộ đánh giá (`builtin.<name>`)",
  "`evals.create`, then `evals.runs.create`\n::vi::Gọi `evals.create`, sau đó gọi `evals.runs.create`",
 ],
 facts=[
  "RAG evaluators: retrieval, groundedness (1–5), relevance; Groundedness Pro is pass/fail and needs no judge deployment.\n::vi::Bộ đánh giá RAG: retrieval, groundedness (1–5), relevance; Groundedness Pro chấm đạt/không đạt (pass/fail) và không cần triển khai judge model.",
  "Safety evaluators (violence, protected material, indirect attack…) need no model parameter.\n::vi::Safety evaluators (violence, protected material, indirect attack…) không cần truyền tham số mô hình.",
  "Default pass threshold is 3 on the 1–5 scale.\n::vi::Ngưỡng đạt (pass threshold) mặc định là 3 trên thang điểm 1–5.",
 ],
 traps=[
  "Fabrication = groundedness, not relevance or coherence.\n::vi::Bịa đặt thông tin = vấn đề của groundedness, không phải relevance hay coherence.",
 ],
 checks=["d2-n2"], src=L+"concepts/built-in-evaluators"),
# ---- B ----
dict(id="2.6", c="B", title="Prompt agents and hosted agents\n::vi::Prompt agents và Hosted agents",
 one="A prompt agent is declared (model + instructions + tools) and Foundry runs it; a hosted agent is your own code in a container.\n::vi::Prompt agent được khai báo (mô hình + hướng dẫn + công cụ) và do Foundry vận hành; Hosted agent là mã nguồn riêng của bạn chạy trong container.",
 bridge="A prompt agent is like a Claude agent defined only by system prompt and tools; a hosted agent is like running your own Agent SDK loop, but hosted by Foundry.\n::vi::Prompt agent giống một Claude agent chỉ khai báo system prompt và tools; Hosted agent giống việc tự chạy vòng lặp Agent SDK của riêng bạn nhưng được Foundry lưu trữ và vận hành.",
 steps=[
  "`project.agents.create_version(agent_name, PromptAgentDefinition(...))`\n::vi::Tạo Prompt agent qua `project.agents.create_version(agent_name, PromptAgentDefinition(...))`",
  "Each change creates a new **agent version**\n::vi::Mỗi thay đổi sẽ tạo một **agent version** mới",
  "Hosted agents: container with Agent Framework, LangGraph or others\n::vi::Hosted agents: container sử dụng Agent Framework, LangGraph hoặc framework khác",
 ],
 facts=[
  "Prompt agents are GA.\n::vi::Prompt agents đã phát hành chính thức (GA).",
  "Agent versions are snapshotted automatically, handy for CI/CD.\n::vi::Các agent version được chụp bản lưu (snapshot) tự động, rất thuận tiện cho CI/CD.",
  "A Responses call without a stored agent is an 'ephemeral agent'.\n::vi::Lệnh gọi Responses API không dùng agent đã lưu được gọi là 'ephemeral agent' (agent tức thời).",
 ],
 traps=[
  "`create_agent` and assistants are the classic API; v2 is `create_version`.\n::vi::`create_agent` và assistants thuộc API cổ điển (classic); bản v2 dùng `create_version`.",
 ],
 checks=["d2-q9","d2-o1"], src=L+"agents/overview"),
dict(id="2.7", c="B", title="Conversations: tracking state\n::vi::Conversations: theo dõi trạng thái hội thoại",
 one="Agents v2 keep history in **conversations**; each model turn is a **response**.\n::vi::Agents v2 lưu lịch sử hội thoại trong các **conversations**; mỗi lượt trả lời của mô hình là một **response**.",
 bridge="In the Claude Messages API you resend the whole history yourself; here a conversation object can hold it server-side for you.\n::vi::Ở Claude Messages API bạn phải tự gửi lại toàn bộ lịch sử; ở đây đối tượng conversation lưu giữ lịch sử phía máy chủ thay bạn.",
 steps=[
  "`oa = project.get_openai_client(agent_name=...)`\n::vi::Lấy client theo tên agent: `oa = project.get_openai_client(agent_name=...)`",
  "`conv = oa.conversations.create()`\n::vi::Tạo cuộc hội thoại mới: `conv = oa.conversations.create()`",
  "`oa.responses.create(conversation=conv.id, input=...)`\n::vi::Gửi lượt hội thoại: `oa.responses.create(conversation=conv.id, input=...)`",
 ],
 facts=[
  "Threads → conversations; runs → responses; assistants → agent versions.\n::vi::Threads → conversations; runs → responses; assistants → agent versions.",
  "Agents in one project share conversation storage; other projects can't see it.\n::vi::Các agent trong cùng một dự án dùng chung kho lưu trữ conversation; dự án khác không nhìn thấy được.",
  "Standard setup puts conversations in your own Cosmos DB.\n::vi::Cấu hình Standard setup lưu các conversation trong Cosmos DB của riêng bạn.",
 ],
 traps=[
  "Thread and run vocabulary in an answer option signals the classic API.\n::vi::Từ khóa thread và run xuất hiện trong đáp án là dấu hiệu của API cổ điển (classic).",
 ],
 checks=["d2-q9"], src=L+"agents/overview"),
dict(id="2.8", c="B", title="Tools and tool schemas\n::vi::Công cụ (Tools) và lược đồ công cụ",
 one="Tools give an agent actions; each has a name, a description and a JSON schema for its arguments.\n::vi::Tools giúp agent thực hiện hành động; mỗi công cụ gồm tên, mô tả và một JSON schema quy định các tham số.",
 bridge="Same as CCA-F tool design: name + description + input schema. Function calling runs in **your** code, like `tool_use` handled by your loop.\n::vi::Giống thiết kế tool trong CCA-F: tên + mô tả + lược đồ đầu vào. Function calling chạy trong mã nguồn **của bạn**, tương tự `tool_use` do vòng lặp ứng dụng xử lý.",
 steps=[
  "Define the function schema\n::vi::Định nghĩa lược đồ (schema) cho hàm",
  "Model returns a function-call item\n::vi::Mô hình trả về một mục function-call",
  "Your app runs it and sends the output back\n::vi::Ứng dụng của bạn thực thi hàm và gửi kết quả trở lại",
 ],
 facts=[
  "Built-in tools: code interpreter, file search, Azure AI Search, OpenAPI, MCP, Azure Functions, Bing grounding, web search, A2A.\n::vi::Các công cụ tích hợp sẵn: Code Interpreter, File Search, Azure AI Search, OpenAPI tool, MCP, Azure Functions tool, Bing grounding, web search, A2A.",
  "Computer use and memory are preview.\n::vi::Computer use và Memory đang ở bản preview.",
  "`tool_choice`: `auto`, `required` or `none`.\n::vi::`tool_choice` có 3 giá trị: `auto`, `required` hoặc `none`.",
 ],
 traps=[
  "Bing grounding and web search send queries outside the Azure compliance boundary.\n::vi::Bing grounding và web search gửi truy vấn ra ngoài ranh giới tuân thủ (compliance boundary) của Azure.",
  "Azure Functions tool needs the Standard agent setup.\n::vi::Azure Functions tool yêu cầu cấu hình Standard agent setup.",
 ],
 checks=["d2-q14","d2-m1"], src=L+"agents/overview"),
dict(id="2.9", c="B", title="MCP tools and the toolbox\n::vi::Công cụ MCP và Toolbox",
 one="Connect MCP servers as tools; a toolbox shares curated tools with many agents through one MCP endpoint.\n::vi::Kết nối các MCP server như những công cụ; toolbox chia sẻ bộ công cụ đã tuyển chọn cho nhiều agent qua duy nhất một MCP endpoint.",
 bridge="The same Model Context Protocol from CCA-F, unchanged. New: approval is built into the tool definition.\n::vi::Vẫn là chuẩn Model Context Protocol từ CCA-F không thay đổi. Điểm mới: cơ chế phê duyệt được tích hợp sẵn ngay trong định nghĩa công cụ.",
 steps=[
  "`MCPTool(server_label, server_url, require_approval=...)`\n::vi::Khai báo `MCPTool(server_label, server_url, require_approval=...)`",
  "Model returns an approval request\n::vi::Mô hình trả về một yêu cầu phê duyệt (approval request)",
  "You approve or reject; the call runs\n::vi::Bạn phê duyệt hoặc từ chối; lệnh gọi được thực thi nếu duyệt",
 ],
 facts=[
  "`require_approval` defaults to `always`.\n::vi::`require_approval` mặc định là `always`.",
  "Non-streaming MCP calls time out at 100 seconds; use background mode for longer.\n::vi::Lệnh gọi MCP không dùng streaming bị timeout sau 100 giây; dùng background mode nếu chạy lâu hơn.",
  "Private MCP servers need the Standard setup with your VNet.\n::vi::MCP server nội bộ (private) yêu cầu cấu hình Standard setup gắn với VNet của bạn.",
 ],
 traps=[
  "`require_approval=\"never\"` on a write tool removes the human.\n::vi::Đặt `require_approval=\"never\"` trên công cụ có thao tác ghi sẽ loại bỏ bước kiểm duyệt của con người.",
 ],
 checks=["d2-q11","d2-q16","d2-y2"], src=L+"agents/how-to/tools/model-context-protocol"),
dict(id="2.10", c="B", title="Memory and knowledge for agents\n::vi::Memory và tri thức cho Agents",
 one="Pick by source: memory for what the agent learns about a user, Foundry IQ for organisational knowledge, file search for uploaded files.\n::vi::Chọn theo nguồn dữ liệu: Memory cho thông tin agent học được về người dùng, Foundry IQ cho tri thức tổ chức, File Search cho tệp người dùng tải lên.",
 bridge="CCA-F's context-management choices (what to keep, what to retrieve), turned into three Azure services.\n::vi::Các lựa chọn quản lý ngữ cảnh của CCA-F (giữ lại gì, truy xuất gì) được ánh xạ thành ba dịch vụ cụ thể trên Azure.",
 steps=[
  "About the user, across chats → memory (preview)\n::vi::Thông tin về người dùng, xuyên suốt nhiều cuộc chat → Memory (preview)",
  "Curated company content → Foundry IQ\n::vi::Nội dung tuyển chọn của công ty → Foundry IQ",
  "Files brought into this chat → file search\n::vi::Tệp tin đưa vào ngay trong cuộc chat này → File Search",
 ],
 facts=[
  "Memory types: user profile, chat summary, procedural.\n::vi::Các loại memory: user profile, chat summary, procedural.",
  "Memory limits: 100 scopes per store, 10,000 memories per scope; no VNet support.\n::vi::Giới hạn của Memory: 100 scopes mỗi store, 10.000 memories mỗi scope; không hỗ trợ VNet.",
  "Foundry IQ connects agents to knowledge bases over MCP.\n::vi::Foundry IQ kết nối các agent với cơ sở tri thức thông qua MCP.",
 ],
 traps=[
  "Memory is preview; it won't be the answer when the stem demands GA.\n::vi::Memory đang ở bản preview; đây sẽ không phải đáp án khi đề yêu cầu tính năng GA.",
 ],
 checks=["d2-m2"], src=L+"agents/concepts/what-is-memory"),
dict(id="2.11", c="B", title="Multi-agent solutions\n::vi::Giải pháp đa tác tử (Multi-agent)",
 one="When one agent hands work to another, use the A2A tool; for fixed multi-step flows, use Agent Framework workflows.\n::vi::Khi một agent chuyển việc cho agent khác, dùng công cụ A2A; với luồng nhiều bước cố định, dùng Agent Framework workflows.",
 bridge="CCA-F's orchestrator–subagent pattern. Here the 'call another agent' primitive is the A2A tool.\n::vi::Tương ứng mẫu orchestrator–subagent trong CCA-F. Ở đây cơ chế 'gọi agent khác' chính là công cụ A2A.",
 steps=[
  "Agent A gets an `a2a` tool pointing at agent B\n::vi::Agent A được gắn công cụ `a2a` trỏ tới agent B",
  "A delegates; B answers\n::vi::A ủy thác công việc; B xử lý và trả lời",
  "Both traces join in App Insights\n::vi::Dấu vết (traces) của cả hai được gộp chung trong Application Insights",
 ],
 facts=[
  "A2A tool (protocol v1.0) is GA.\n::vi::Công cụ A2A (giao thức v1.0) đã phát hành chính thức (GA).",
  "Connected Agents isn't available in the new Agent Service.\n::vi::Connected Agents không còn khả dụng trong Agent Service mới.",
  "Workflows are preview and retire 1 Dec 2026.\n::vi::Foundry Workflows đang ở bản preview và ngừng hỗ trợ ngày 01/12/2026.",
 ],
 traps=[
  "'Connected Agents' is the classic answer.\n::vi::'Connected Agents' là đáp án của thế hệ cũ (classic).",
 ],
 checks=["d2-q10"], src=L+"agents/how-to/tools/agent-to-agent"),
dict(id="2.12", c="B", title="Safeguards and approvals\n::vi::Cơ chế bảo vệ và phê duyệt",
 one="Keep a human in the loop for risky actions: MCP approvals, gates around function calls, and guardrails on tool calls.\n::vi::Giữ con người tham gia kiểm soát các hành động rủi ro: phê duyệt MCP, cổng kiểm duyệt quanh function calls và guardrails trên tool calls.",
 bridge="Claude Code's permission modes and hooks, in agent form: the agent proposes, a person or rule approves.\n::vi::Giống chế độ phân quyền và hooks của Claude Code ở dạng agent: agent đề xuất hành động, còn con người hoặc quy tắc sẽ phê duyệt.",
 steps=[
  "Classify actions: read vs write vs irreversible\n::vi::Phân loại hành động: chỉ đọc, ghi dữ liệu hay không thể hoàn tác",
  "Require approval on writes\n::vi::Yêu cầu phê duyệt đối với các thao tác ghi",
  "Add guardrail checks at tool call and tool response\n::vi::Thêm bước kiểm tra guardrail tại tool call và tool response",
 ],
 facts=[
  "Guardrail intervention points for agents: user input, output, tool call, tool response (tool points are preview).\n::vi::Các điểm can thiệp guardrail cho agent: đầu vào người dùng, đầu ra, tool call, tool response (hai điểm công cụ đang ở bản preview).",
  "Guardrails for agents are preview; annotate-only isn't available for agents.\n::vi::Guardrails cho agents đang ở bản preview; chế độ annotate-only không khả dụng cho agents.",
  "An agent's own guardrail fully overrides its model's.\n::vi::Guardrail riêng của agent ghi đè hoàn toàn guardrail của mô hình.",
 ],
 traps=[
  "A guardrail detects risk; it doesn't replace a human approval.\n::vi::Guardrail chỉ phát hiện rủi ro; nó không thay thế cho phê duyệt của con người.",
 ],
 checks=["d2-q11","d2-s1","d2-s2","d2-s3"], src=L+"guardrails/guardrails-overview"),
dict(id="2.13", c="B", title="Monitor and evaluate agents\n::vi::Giám sát và đánh giá Agents",
 one="Agent evaluators score whether it understood the user, followed instructions and used tools correctly.\n::vi::Các bộ đánh giá agent chấm điểm xem agent có hiểu người dùng, tuân thủ hướng dẫn và sử dụng công cụ chính xác hay không.",
 bridge="CCA-F trajectory evaluation (was the right tool called with the right arguments?), as built-in evaluators.\n::vi::Tương tự đánh giá quỹ đạo (trajectory evaluation) trong CCA-F (có gọi đúng công cụ với đúng tham số không?), nay có sẵn dạng built-in evaluators.",
 steps=[
  "Intent resolution: did it understand?\n::vi::Intent resolution: agent có hiểu đúng ý định không?",
  "Task adherence: did it follow instructions?\n::vi::Task adherence: agent có tuân theo hướng dẫn không?",
  "Tool call accuracy: right tool, right arguments?\n::vi::Tool call accuracy: có chọn đúng công cụ và đúng tham số không?",
 ],
 facts=[
  "Agent evaluators include task adherence, intent resolution, tool call accuracy, tool selection, tool input accuracy, task completion.\n::vi::Các bộ đánh giá agent gồm: task adherence, intent resolution, tool call accuracy, tool selection, tool input accuracy và task completion.",
  "Evaluation level: `turn` (default) or `conversation`.\n::vi::Cấp độ đánh giá: `turn` (mặc định) hoặc `conversation`.",
  "Continuous evaluation samples live traffic; alerts go through Azure Monitor.\n::vi::Continuous evaluation lấy mẫu trên lưu lượng thực tế; cảnh báo được gửi qua Azure Monitor.",
 ],
 traps=[
  "Coherence and fluency don't tell you whether tools were used correctly.\n::vi::Coherence và fluency không cho bạn biết công cụ có được sử dụng đúng cách hay không.",
 ],
 checks=["d2-y1"], src=L+"concepts/built-in-evaluators"),
# ---- C ----
dict(id="2.14", c="C", title="Tune generation: prompts and parameters\n::vi::Tinh chỉnh đầu ra: prompt và tham số",
 one="Improve answers with prompt changes first; then adjust parameters; reasoning models use effort instead of temperature.\n::vi::Cải thiện câu trả lời bằng cách chỉnh prompt trước; sau đó mới điều chỉnh tham số; reasoning models dùng mức effort thay cho temperature.",
 bridge="Prompt engineering from CCA-F applies as-is; extended thinking's budget maps to `reasoning_effort`.\n::vi::Kỹ thuật tối ưu prompt từ CCA-F áp dụng nguyên vẹn; ngân sách suy nghĩ mở rộng (extended thinking budget) tương ứng với `reasoning_effort`.",
 steps=[
  "Clear instructions and examples\n::vi::Viết hướng dẫn rõ ràng và bổ sung ví dụ",
  "Classic models: temperature / top_p\n::vi::Mô hình truyền thống: điều chỉnh temperature / top_p",
  "Reasoning models: `reasoning_effort`, `max_output_tokens`\n::vi::Reasoning models: điều chỉnh `reasoning_effort`, `max_output_tokens`",
 ],
 facts=[
  "`reasoning_effort` ranges from `none` to `max`, depending on the model.\n::vi::`reasoning_effort` nằm trong khoảng từ `none` đến `max`, tùy theo từng mô hình.",
  "`max_output_tokens` includes reasoning tokens.\n::vi::`max_output_tokens` bao gồm cả reasoning tokens.",
  "Parallel tool calls aren't supported at `minimal` effort.\n::vi::Gọi nhiều công cụ song song (parallel tool calls) không được hỗ trợ ở mức `minimal` effort.",
 ],
 traps=[
  "Raising effort before measuring is the costly answer.\n::vi::Tăng reasoning_effort trước khi đo lường là đáp án gây tốn kém không cần thiết.",
 ],
 checks=["d2-q12","d2-q17"], src=L+"openai/how-to/reasoning"),
dict(id="2.15", c="C", title="Reflection and self-critique\n::vi::Phản tư và tự kiểm duyệt (Reflection & self-critique)",
 one="Add a critic step: an evaluator or a second pass checks the answer before it's used.\n::vi::Thêm một bước kiểm duyệt (critic step): một bộ đánh giá hoặc lượt chạy thứ hai kiểm tra câu trả lời trước khi sử dụng.",
 bridge="CCA-F's evaluator–optimizer pattern.\n::vi::Tương ứng mẫu evaluator–optimizer trong CCA-F.",
 steps=[
  "Generate\n::vi::Tạo câu trả lời (Generate)",
  "Critique with an evaluator (e.g. groundedness, task adherence)\n::vi::Kiểm duyệt bằng bộ đánh giá (ví dụ: groundedness, task adherence)",
  "Revise or hand off if it fails\n::vi::Chỉnh sửa lại hoặc chuyển cho con người xử lý nếu không đạt",
 ],
 facts=[
  "Docs favour evaluating before raising effort.\n::vi::Tài liệu chính thức khuyến nghị đánh giá trước khi tăng reasoning_effort.",
  "A judge needs its own model deployment, except Groundedness Pro and safety evaluators.\n::vi::Bộ đánh giá dùng giám khảo cần một model deployment riêng, ngoại trừ Groundedness Pro và safety evaluators.",
 ],
 traps=[
  "Calling the model twice on every request doubles cost before you know what's wrong.\n::vi::Gọi mô hình hai lần cho mọi yêu cầu sẽ nhân đôi chi phí ngay cả trước khi bạn biết lỗi nằm ở đâu.",
 ],
 checks=["d2-q17"], src=L+"concepts/built-in-evaluators"),
dict(id="2.16", c="C", title="Observability and orchestration\n::vi::Khả năng quan sát (Observability) và điều phối",
 one="Connect Application Insights for tracing with no code change; orchestrate several models with model router or rules-first logic.\n::vi::Kết nối Application Insights để bật tracing mà không cần sửa mã nguồn; điều phối nhiều mô hình bằng model router hoặc logic ưu tiên quy tắc (rules-first).",
 bridge="CCA-F's tracing and cost-awareness; here OpenTelemetry GenAI traces land in App Insights automatically.\n::vi::Tương ứng tư duy tracing và tối ưu chi phí của CCA-F; tại đây OpenTelemetry GenAI traces được đổ tự động vào Application Insights.",
 steps=[
  "Connect App Insights to the project\n::vi::Kết nối Application Insights với dự án",
  "Server-side traces appear (90 days in the portal)\n::vi::Traces phía máy chủ tự động xuất hiện (lưu hiển thị 90 ngày trên portal)",
  "Add client-side spans for extra detail\n::vi::Thêm client-side spans nếu cần xem chi tiết sâu hơn",
 ],
 facts=[
  "Tracing is GA for prompt and hosted agents; preview for workflow and external agents.\n::vi::Tracing đã GA cho Prompt agents và Hosted agents; đang ở bản preview cho workflow agents và external agents.",
  "Querying traces needs Log Analytics Reader.\n::vi::Truy vấn traces yêu cầu vai trò Log Analytics Reader.",
  "Model router: Balanced/Quality/Cost modes; smallest model's context window.\n::vi::Model router có các chế độ Balanced/Quality/Cost và dùng context window của mô hình nhỏ nhất trong nhóm.",
 ],
 traps=[
  "'Add OpenTelemetry spans in code' is wrong when the stem says no code changes.\n::vi::'Thêm OpenTelemetry spans vào mã nguồn' là sai khi đề bài yêu cầu không sửa code.",
 ],
 checks=["d2-q15"], src=L+"observability/how-to/trace-agent-setup"),
]
