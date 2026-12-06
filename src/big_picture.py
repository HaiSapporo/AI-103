"""The big picture: one agent request end to end, where guardrails and gateways fit.
Facts checked on Microsoft Learn, 6 Dec 2026 (Foundry overview, Agent Service overview, guardrails overview,
AI gateway in API Management, Azure AI Gateway in Foundry, bring your own model to Agent Service)."""
from d1_plain import node, flow

CSS = """
.bp-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:8px}
.bp-wrap svg{min-width:960px;width:100%;height:auto;display:block}
.bp text{font:500 13px var(--sans);fill:var(--ink)}
.bp .t{font:700 14px var(--display)}
.bp .s{font:500 12px var(--sans);fill:var(--muted)}
.bp .i{font-style:italic;fill:var(--muted)}
.bp .box{fill:#fff;stroke:var(--azure);stroke-width:1.6}
.bp .agent{fill:#fff;stroke:var(--accent);stroke-width:2}
.bp .opt{fill:#fff;stroke:var(--muted);stroke-width:1.5;stroke-dasharray:6 4}
.bp .plat{fill:#F1F6FD;stroke:var(--azure);stroke-width:2.5}
.bp .bar{fill:#fff;stroke:var(--line);stroke-width:1.2}
.bp .ext{fill:#fff;stroke:#56627A;stroke-width:1.5;stroke-dasharray:2 3}
.bp .link{stroke:#9AA6B8;stroke-width:1.5;stroke-dasharray:4 3;fill:none}
.bp .arrow{stroke:var(--muted);stroke-width:1.8;fill:none;marker-end:url(#ah)}
.bp .step{fill:var(--azure)}
.bp .stepn{fill:#fff;font:700 12px var(--sans);text-anchor:middle}
.bp .g{fill:#F2A900;stroke:#8A5A00;stroke-width:1.2}
.bp .gn{fill:#1a1100;font:700 11px var(--sans);text-anchor:middle}
.bp .c{text-anchor:middle}
.bp .m{fill:#6B3FB5;stroke:#3F2478;stroke-width:1.2}
.bp .w{fill:#0D776D;stroke:#08463F;stroke-width:1.2}
.bp .k{fill:#35435B;stroke:#18202E;stroke-width:1.2}
.bp .e{fill:#1F7A3A;stroke:#0F4A22;stroke-width:1.2}
.bp .mn{fill:#fff;font:700 11px var(--sans);text-anchor:middle}

.chain{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}
.chain .n{flex:1 1 170px;min-width:0;border-radius:10px;padding:10px 12px;font-size:14px;line-height:1.4}
.chain .n b{display:block;margin-bottom:2px}
.chain .n.ms{border:1.6px solid var(--azure);background:#F1F6FD}
.chain .n.you{border:1.6px dashed var(--accent);background:var(--accent-soft)}
.chain .n.ext{border:1.6px dotted var(--muted);background:#fff}
.chain .n.chk{border:1.6px solid #C98A00;background:#FFF7E0}.chain .n.chk .who{color:#8A5A00}
.chain .ar{align-self:center;font:700 20px var(--mono);color:var(--muted)}
.chain .who{display:block;font:600 11px var(--mono);letter-spacing:.06em;text-transform:uppercase;margin-bottom:3px}
.chain .who .vi{font-size:10.5px;margin-top:1px;line-height:1.3}
.chain .n.ms .who{color:var(--azure)}.chain .n.you .who{color:var(--accent)}.chain .n.ext .who{color:var(--muted)}
.path{border:1px solid var(--line);border-radius:12px;background:var(--surface);padding:14px 16px;display:grid;gap:10px}
.path h3{margin:0}
.path .pw{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px;font-size:14.5px}
.path .pw p{margin:0;max-width:none}
.key{display:flex;flex-wrap:wrap;gap:12px;font-size:14px}
.key>span{display:inline-flex;gap:6px;align-items:flex-start}
.key>span i{flex-shrink:0;margin-top:3px}
.key .vi{display:block;margin-top:1px;font-size:.88em}
.key i{display:inline-block;width:26px;height:16px;border-radius:5px}
.key .k1{border:1.6px solid var(--azure);background:#F1F6FD}.key .k2{border:1.6px dashed var(--accent);background:var(--accent-soft)}.key .k4{border:1.6px solid #C98A00;background:#FFF7E0}.key .k3{border:1.6px dotted var(--muted);background:#fff}
.legend{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px}
.legend ol,.legend ul{margin:0;padding-left:20px;display:grid;gap:5px;font-size:14.5px}
.dot{display:inline-block;width:18px;height:18px;border-radius:50%;text-align:center;font:700 11px/18px var(--sans);margin-right:4px;vertical-align:middle}
.dot.b{background:var(--azure);color:#fff}.dot.a{background:#F2A900;color:#1a1100}.dot.m{background:#6B3FB5;color:#fff}.dot.w{background:#0D776D;color:#fff}.dot.k{background:#35435B;color:#fff}.dot.e{background:#1F7A3A;color:#fff}
"""


def n2(kind, who, title, body):
    return f'<div class="n {kind}"><span class="who">{who}</span><b>{title}</b>{body}</div>'


def chain(*nodes):
    out = []
    for i, nd in enumerate(nodes):
        if i:
            out.append('<div class="ar" aria-hidden="true">→</div>')
        out.append(nd)
    return '<div class="chain">' + "".join(out) + '</div>'


def path(title, nodes, pick, watch):
    return (f'<div class="path"><h3>{title}</h3>{chain(*nodes)}'
            f'<div class="pw"><p><b>Pick it when:</b> {pick}</p><p><b>Watch out:</b> {watch}</p></div></div>')


MS = 'Microsoft runs this<span class="vi">Microsoft vận hành phần này</span>'
YOU = 'You run this<span class="vi">Bạn vận hành phần này</span>'
EXT = 'Someone else runs this<span class="vi">Bên khác vận hành phần này</span>'


def choices():
    key = ('<div class="key">'
           '<span><i class="k1"></i><span>Microsoft runs it for you<span class="vi">Microsoft vận hành thay bạn</span></span></span>'
           '<span><i class="k2"></i><span>You run it<span class="vi">Bạn tự vận hành</span></span></span>'
           '<span><i class="k3"></i><span>Another provider, or a place you pick<span class="vi">Nhà cung cấp khác, hoặc nơi bạn chọn</span></span></span>'
           '</div>')
    c1 = "".join([
        path(
            '1A · Prompt agent: Foundry runs the agent for you<span class="vi">1A · Prompt agent: Foundry vận hành agent thay bạn</span>',
            [
                n2("you", YOU,
                   'Your app<span class="vi">Ứng dụng của bạn</span>',
                   'Calls the agent\'s endpoint, signed in with Entra ID.<span class="vi">Gọi tới endpoint của agent, đăng nhập bằng Entra ID.</span>'),
                n2("ms", MS,
                   'Foundry Agent Service<span class="vi">Foundry Agent Service</span>',
                   'Holds the agent (instructions, a model, tools). Runs it, scales it, keeps conversations, versions and traces.<span class="vi">Lưu giữ agent (chỉ dẫn, mô hình, công cụ). Vận hành, mở rộng quy mô, lưu hội thoại, phiên bản và trace.</span>'),
                n2("ms", MS,
                   'Model and tools<span class="vi">Mô hình và công cụ</span>',
                   'Called by the agent inside Foundry.<span class="vi">Được agent gọi ngay bên trong Foundry.</span>'),
            ],
            'You want the fastest start and the agent needs no custom orchestration code. You configure it in the portal, with an SDK, REST or azd.<span class="vi"><b>Chọn khi:</b> Bạn muốn khởi đầu nhanh nhất và agent không cần mã điều phối tùy chỉnh. Bạn cấu hình trên portal, bằng SDK, REST hoặc azd.</span>',
            'You can only use instructions and the supported tools. Cost is per model call plus tool use. No container or compute to manage.<span class="vi"><b>Lưu ý:</b> Bạn chỉ có thể dùng chỉ dẫn (instructions) và các công cụ được hỗ trợ. Chi phí tính theo từng lượt gọi mô hình cộng với mức sử dụng công cụ. Không cần quản lý container hay máy chủ tính toán.</span>',
        ),
        path(
            '1B · Hosted agent: your code, Foundry runs the machine<span class="vi">1B · Hosted agent: mã của bạn, Foundry vận hành máy chạy</span>',
            [
                n2("you", YOU,
                   'Your app<span class="vi">Ứng dụng của bạn</span>',
                   'Calls the agent\'s dedicated endpoint.<span class="vi">Gọi tới endpoint chuyên biệt của agent.</span>'),
                n2("ms", MS,
                   'Endpoint, identity and scaling<span class="vi">Endpoint, danh tính và mở rộng quy mô</span>',
                   'Each hosted agent gets its own endpoint and its own Entra identity. Foundry starts a separate sandbox for each session.<span class="vi">Mỗi hosted agent có endpoint riêng và danh tính Entra riêng. Foundry khởi chạy một sandbox tách biệt cho mỗi phiên làm việc.</span>'),
                n2("you", YOU,
                   'Your agent code in a container<span class="vi">Mã agent của bạn trong container</span>',
                   'You write it in Python or C# and push the image to Azure Container Registry. Foundry runs it.<span class="vi">Bạn viết bằng Python hoặc C# rồi đẩy image lên Azure Container Registry. Foundry sẽ chạy container đó.</span>'),
                n2("ms", MS,
                   'Models, toolbox tools, your Azure services<span class="vi">Mô hình, công cụ toolbox, các dịch vụ Azure của bạn</span>',
                   'Reached with the agent\'s identity.<span class="vi">Được truy cập bằng danh tính của agent.</span>'),
            ],
            'You need your own framework (such as Microsoft Agent Framework or LangGraph), custom protocols, control of CPU and memory, or state kept between turns.<span class="vi"><b>Chọn khi:</b> Bạn cần framework riêng (như Microsoft Agent Framework hoặc LangGraph), giao thức tùy chỉnh, kiểm soát CPU và bộ nhớ, hoặc giữ trạng thái giữa các lượt hội thoại.</span>',
            'You maintain the code, packaging and dependencies. You are billed for the CPU and memory you allocate to each active session, plus model and tool use.<span class="vi"><b>Lưu ý:</b> Bạn tự bảo trì mã nguồn, đóng gói và các thư viện phụ thuộc. Chi phí tính theo CPU và bộ nhớ cấp phát cho mỗi phiên đang hoạt động, cộng với chi phí gọi mô hình và công cụ.</span>',
        ),
        path(
            '1C · Your own agent code, running elsewhere<span class="vi">1C · Mã agent của riêng bạn, chạy ở nơi khác</span>',
            [
                n2("you", YOU,
                   'Your agent code on your compute<span class="vi">Mã agent trên hạ tầng tính toán của bạn</span>',
                   'For example Azure Container Apps, AKS, App Service, another cloud or on-premises. You run scaling, security and tracing.<span class="vi">Ví dụ: Azure Container Apps, AKS, App Service, đám mây khác hoặc hạ tầng tại chỗ (on-premises). Bạn tự vận hành mở rộng quy mô, bảo mật và tracing.</span>'),
                n2("ms", MS,
                   'Foundry project endpoint<span class="vi">Endpoint của Foundry project</span>',
                   'You call the Responses API directly. No saved agent resource.<span class="vi">Bạn gọi trực tiếp Responses API. Không có tài nguyên agent nào được lưu trên Foundry.</span>'),
                n2("ms", MS,
                   'Foundry models and tools<span class="vi">Mô hình và công cụ của Foundry</span>',
                   'Used by your code.<span class="vi">Được mã nguồn của bạn gọi sử dụng.</span>'),
            ],
            'You already have an agent app or framework and only want Foundry\'s models and tools.<span class="vi"><b>Chọn khi:</b> Bạn đã có sẵn ứng dụng hoặc framework agent và chỉ muốn dùng các mô hình và công cụ của Foundry.</span>',
            'Features that need a saved prompt agent, such as the Copilot harness and prompt-agent optimisation, are not available. You own everything around the call.<span class="vi"><b>Lưu ý:</b> Các tính năng đòi hỏi prompt agent được lưu trữ — như Copilot harness và tối ưu hóa prompt agent — sẽ không khả dụng. Bạn tự chịu trách nhiệm mọi thứ xoay quanh lượt gọi.</span>',
        ),
    ])
    c2 = "".join([
        path(
            '2A · Direct to Foundry (no gateway)<span class="vi">2A · Gọi trực tiếp tới Foundry (không qua gateway)</span>',
            [
                n2("you", YOU,
                   'Agent or app<span class="vi">Agent hoặc ứng dụng</span>',
                   'Signs in with Entra ID or a managed identity.<span class="vi">Đăng nhập bằng Entra ID hoặc managed identity.</span>'),
                n2("ms", MS,
                   'Foundry project endpoint<span class="vi">Endpoint của Foundry project</span>',
                   'One endpoint for every deployment type, with the same authentication.<span class="vi">Một endpoint duy nhất cho mọi kiểu triển khai (deployment type), dùng cùng cơ chế xác thực.</span>'),
                n2("ms", MS,
                   'Model deployment<span class="vi">Bản triển khai mô hình (Model deployment)</span>',
                   'Foundry\'s guardrail, quota and tracing apply.<span class="vi">Guardrail, quota và tracing của Foundry được áp dụng đầy đủ.</span>'),
            ],
            'One team runs one workload and Foundry\'s own controls are enough.<span class="vi"><b>Chọn khi:</b> Một nhóm vận hành một workload và các cơ chế kiểm soát sẵn có của Foundry là đủ.</span>',
            'Nothing shared across teams. Each app manages its own limits and keys.<span class="vi"><b>Lưu ý:</b> Không có lớp quản trị dùng chung giữa các nhóm. Mỗi ứng dụng tự quản lý giới hạn và khóa truy cập riêng.</span>',
        ),
        path(
            '2B · Through an AI gateway<span class="vi">2B · Đi qua AI gateway</span>',
            [
                n2("you", YOU,
                   'Agent code or app<span class="vi">Mã agent hoặc ứng dụng</span>',
                   'Calls the gateway\'s endpoint instead of the model\'s.<span class="vi">Gọi tới endpoint của gateway thay vì gọi trực tiếp endpoint của mô hình.</span>'),
                n2("you", YOU,
                   'AI gateway<span class="vi">AI gateway</span>',
                   'Azure AI Gateway or API Management. Applies limits, routing and failover, safety policy and logging.<span class="vi">Azure AI Gateway hoặc API Management. Áp dụng giới hạn, định tuyến và chuyển đổi dự phòng (failover), chính sách an toàn và ghi nhật ký.</span>'),
                n2("ext", 'Foundry or another provider<span class="vi">Foundry hoặc nhà cung cấp khác</span>',
                   'Model backend<span class="vi">Backend mô hình</span>',
                   'A Foundry deployment, another provider, or a model you host.<span class="vi">Một bản triển khai trên Foundry, nhà cung cấp khác, hoặc mô hình do bạn tự vận hành.</span>'),
            ],
            'Many apps or teams share models and need separate limits, one endpoint across providers, failover, or central logs.<span class="vi"><b>Chọn khi:</b> Nhiều ứng dụng hoặc nhiều nhóm dùng chung mô hình và cần giới hạn riêng, một endpoint thống nhất qua nhiều nhà cung cấp, failover, hoặc nhật ký tập trung.</span>',
            'The gateway only controls traffic that goes through it. A call straight to the backend bypasses it. It is one more service to run and keep available.<span class="vi"><b>Lưu ý:</b> Gateway chỉ kiểm soát lưu lượng đi qua nó. Lượt gọi trực tiếp tới backend sẽ đi vòng qua gateway. Ngoài ra bạn có thêm một dịch vụ phải vận hành và duy trì độ sẵn sàng.</span>',
        ),
        path(
            '2C · A Foundry prompt agent using a connected model behind a gateway<span class="vi">2C · Foundry prompt agent dùng connected model phía sau gateway</span>',
            [
                n2("ms", MS,
                   'Foundry prompt agent<span class="vi">Foundry prompt agent</span>',
                   'Model is set as connection-name/model-name.<span class="vi">Mô hình được khai báo theo dạng connection-name/model-name.</span>'),
                n2("you", YOU,
                   'AI gateway<span class="vi">AI gateway</span>',
                   'Reached through a connection you create in the project.<span class="vi">Được truy cập thông qua một connection bạn tạo trong project.</span>'),
                n2("ext", 'You or another provider<span class="vi">Bạn hoặc nhà cung cấp khác</span>',
                   'Model backend<span class="vi">Backend mô hình</span>',
                   'Bring your own model.<span class="vi">Tự mang mô hình của bạn vào (Bring your own model).</span>'),
            ],
            'You want Foundry\'s agent features but must keep the model behind your own gateway.<span class="vi"><b>Chọn khi:</b> Bạn muốn dùng các tính năng agent của Foundry nhưng bắt buộc phải đặt mô hình phía sau gateway riêng.</span>',
            'Works with prompt agents only. Not supported with connected models: Foundry guardrails, Foundry IQ knowledge bases, agent memory, agent optimisation. Some tools, such as Grounding with Bing Search, are also not supported. You are responsible for safety on that model.<span class="vi"><b>Lưu ý:</b> Chỉ hoạt động với prompt agent. Không hỗ trợ với connected model: Foundry guardrails, kho tri thức Foundry IQ, bộ nhớ agent (agent memory), tối ưu hóa agent. Một số công cụ như Grounding with Bing Search cũng không được hỗ trợ. Bạn phải tự chịu trách nhiệm an toàn cho mô hình đó.</span>',
        ),
    ])
    c3 = "".join([
        path(
            '3A · Serverless API deployment (the preferred option)<span class="vi">3A · Triển khai Serverless API (lựa chọn ưu tiên)</span>',
            [
                n2("ms", MS,
                   'Microsoft-hosted endpoint<span class="vi">Endpoint do Microsoft vận hành</span>',
                   'You never see the servers. You pick a deployment type: Global, Data Zone or Standard, plus Provisioned or Batch.<span class="vi">Bạn không bao giờ phải đụng tới máy chủ. Bạn chỉ chọn deployment type: Global, Data Zone hoặc Standard, cùng chế độ Provisioned hoặc Batch.</span>'),
                n2("ms", MS,
                   'Foundry Models<span class="vi">Foundry Models</span>',
                   'Models sold by Azure, such as Azure OpenAI models and Anthropic, Mistral, Cohere and Meta models.<span class="vi">Các mô hình do Azure phân phối, như Azure OpenAI và các mô hình từ Anthropic, Mistral, Cohere, Meta.</span>'),
            ],
            'Almost always. It has the most features: the deployment types, built-in guardrails, keyless sign-in and private networking.<span class="vi"><b>Chọn khi:</b> Hầu hết mọi trường hợp. Đây là lựa chọn đầy đủ tính năng nhất: đủ các deployment type, guardrail tích hợp sẵn, đăng nhập không dùng khóa (keyless) và mạng riêng (private networking).</span>',
            'You pay per token, or for reserved capacity with provisioned throughput. The type decides where data is processed.<span class="vi"><b>Lưu ý:</b> Bạn trả phí theo token, hoặc trả theo dung lượng đặt trước với provisioned throughput. Kiểu triển khai quyết định nơi dữ liệu được xử lý.</span>',
        ),
        path(
            '3B · Managed compute (open-source and custom models)<span class="vi">3B · Managed compute (mô hình mã nguồn mở và tùy chỉnh)</span>',
            [
                n2("ms", MS,
                   'Dedicated GPU capacity<span class="vi">Năng lực GPU chuyên dụng</span>',
                   'Foundry sizes it, provisions the GPUs and patches the runtime. You own no virtual machines.<span class="vi">Foundry định cỡ, cấp phát GPU và vá lỗi runtime. Bạn không phải quản lý máy ảo (VM).</span>'),
                n2("ms", MS,
                   'Open-source, partner or custom model<span class="vi">Mô hình mã nguồn mở, đối tác hoặc tùy chỉnh</span>',
                   'Served on the same project endpoint as other deployments.<span class="vi">Được phục vụ trên cùng project endpoint như các bản triển khai khác.</span>'),
            ],
            'You need an open-source or custom-weight model that is not offered as serverless.<span class="vi"><b>Chọn khi:</b> Bạn cần một mô hình mã nguồn mở hoặc mô hình tự huấn luyện trọng số không có bản serverless.</span>',
            'Billed per hour per GPU while it runs. Quota is counted in GPUs and is separate from Azure VM quota. Processing is Global or Data Zone. Built-in content filtering is not available, so add your own safety checks.<span class="vi"><b>Lưu ý:</b> Tính phí theo giờ trên mỗi GPU trong thời gian chạy. Quota tính theo số GPU và tách biệt với quota Azure VM. Xử lý dữ liệu ở mức Global hoặc Data Zone. Không có bộ lọc nội dung tích hợp sẵn nên bạn phải tự bổ sung kiểm tra an toàn.</span>',
        ),
        path(
            '3C · Foundry Local on Azure Local (preview)<span class="vi">3C · Foundry Local trên Azure Local (bản preview)</span>',
            [
                n2("ms", MS,
                   'Deploy from the Foundry portal<span class="vi">Triển khai từ Foundry portal</span>',
                   'You pick eligible models and deploy them to your clusters.<span class="vi">Bạn chọn các mô hình được hỗ trợ và triển khai xuống cụm máy chủ của mình.</span>'),
                n2("you", YOU,
                   'Your Azure Local clusters<span class="vi">Các cụm Azure Local của bạn</span>',
                   'Azure Arc-enabled Kubernetes clusters that you own and operate. The model runs here.<span class="vi">Các cụm Kubernetes kết nối Azure Arc do bạn sở hữu và vận hành. Mô hình chạy tại đây.</span>'),
            ],
            'The model must run on infrastructure you own.<span class="vi"><b>Chọn khi:</b> Mô hình bắt buộc phải chạy trên hạ tầng do bạn sở hữu.</span>',
            'You operate the hardware and pay for it. Data is processed in your environment. It is a preview feature.<span class="vi"><b>Lưu ý:</b> Bạn tự vận hành phần cứng và chịu chi phí phần cứng. Dữ liệu được xử lý ngay trong môi trường của bạn. Đây là tính năng đang ở giai đoạn preview.</span>',
        ),
        path(
            '3D · A model hosted somewhere else, reached through a gateway<span class="vi">3D · Mô hình đặt ở nơi khác, truy cập qua gateway</span>',
            [
                n2("you", YOU,
                   'Gateway and connection<span class="vi">Gateway và kết nối (connection)</span>',
                   'Connected into Foundry as a connected model.<span class="vi">Được nối vào Foundry dưới dạng connected model.</span>'),
                n2("ext", 'You or another provider<span class="vi">Bạn hoặc nhà cung cấp khác</span>',
                   'Model endpoint<span class="vi">Endpoint của mô hình</span>',
                   'Hosted outside Foundry.<span class="vi">Được lưu trữ bên ngoài Foundry.</span>'),
            ],
            'The model already lives elsewhere and must stay there.<span class="vi"><b>Chọn khi:</b> Mô hình đã được vận hành ở nơi khác và bắt buộc phải giữ nguyên ở đó.</span>',
            'Same limits as 2C. You manage data handling and safety for that model.<span class="vi"><b>Lưu ý:</b> Có cùng các giới hạn như mục 2C. Bạn tự chịu trách nhiệm xử lý dữ liệu và an toàn cho mô hình đó.</span>',
        ),
    ])
    recipes = [
        ('R1 · Simplest<span class="vi">R1 · Đơn giản nhất</span>',
         '1A Prompt agent<span class="vi">1A Prompt agent</span>',
         '2A Direct<span class="vi">2A Trực tiếp</span>',
         '3A Serverless<span class="vi">3A Serverless</span>',
         'Start here. Least to run.<span class="vi">Nên bắt đầu từ đây. Ít thành phần phải vận hành nhất.</span>'),
        ('R2 · Custom orchestration<span class="vi">R2 · Điều phối tùy chỉnh</span>',
         '1B Hosted agent<span class="vi">1B Hosted agent</span>',
         '2A Direct<span class="vi">2A Trực tiếp</span>',
         '3A Serverless<span class="vi">3A Serverless</span>',
         'Your framework, Foundry runs the compute. Use a Provisioned type for steady heavy traffic.<span class="vi">Framework của bạn, Foundry vận hành máy chạy. Dùng kiểu Provisioned khi lưu lượng lớn và ổn định.</span>'),
        ('R3 · App you already run<span class="vi">R3 · Ứng dụng bạn đã chạy sẵn</span>',
         '1C Your code elsewhere<span class="vi">1C Mã của bạn chạy nơi khác</span>',
         '2A Direct<span class="vi">2A Trực tiếp</span>',
         '3A Serverless<span class="vi">3A Serverless</span>',
         'Use Foundry only for models and tools.<span class="vi">Chỉ dùng Foundry để gọi mô hình và công cụ.</span>'),
        ('R4 · Shared by many teams<span class="vi">R4 · Dùng chung cho nhiều nhóm</span>',
         '1A or 1B<span class="vi">1A hoặc 1B</span>',
         '2B Gateway<span class="vi">2B Qua Gateway</span>',
         '3A Serverless and other providers<span class="vi">3A Serverless và nhà cung cấp khác</span>',
         'Central limits, routing and logs. Apps must call the gateway endpoint.<span class="vi">Giới hạn, định tuyến và nhật ký tập trung. Ứng dụng bắt buộc gọi qua endpoint của gateway.</span>'),
        ('R5 · Open-source model<span class="vi">R5 · Mô hình mã nguồn mở</span>',
         '1A, 1B or 1C<span class="vi">1A, 1B hoặc 1C</span>',
         '2A Direct<span class="vi">2A Trực tiếp</span>',
         '3B Managed compute<span class="vi">3B Managed compute</span>',
         'No built-in content filtering. Add Content Safety calls in code or at a gateway.<span class="vi">Không có lọc nội dung tích hợp sẵn. Cần thêm bước gọi Content Safety trong mã nguồn hoặc tại gateway.</span>'),
        ('R6 · Model on your own hardware<span class="vi">R6 · Mô hình trên phần cứng riêng</span>',
         '1A or 1C<span class="vi">1A hoặc 1C</span>',
         '2C Connected model<span class="vi">2C Connected model</span>',
         '3C or 3D<span class="vi">3C hoặc 3D</span>',
         'Fewest Foundry features. You own safety and data handling.<span class="vi">Ít tính năng Foundry nhất. Bạn tự chịu trách nhiệm an toàn và xử lý dữ liệu.</span>'),
    ]
    rows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in recipes)
    table = ('<div class="tbl"><table><thead><tr>'
             '<th>Recipe<span class="vi">Công thức phối hợp</span></th>'
             '<th>1 · Where the agent runs<span class="vi">1 · Nơi agent chạy</span></th>'
             '<th>2 · How it reaches the model<span class="vi">2 · Cách gọi tới mô hình</span></th>'
             '<th>3 · Where the model runs<span class="vi">3 · Nơi mô hình chạy</span></th>'
             '<th>Why choose it<span class="vi">Lý do chọn</span></th>'
             '</tr></thead><tbody>' + rows + '</tbody></table></div>')
    return f"""<section class="plain" id="choices">
<h2>Three separate choices, and the combinations that make sense<span class="vi">Ba quyết định tách biệt và các cách kết hợp hợp lý</span></h2>
<p>There is no single way to build and run an agent. There are <b>three separate choices</b>. Each has a few options, and you can combine them. Learn one choice at a time.<span class="vi">Không có một cách duy nhất để xây dựng và vận hành agent. Có <b>ba quyết định tách biệt</b>. Mỗi quyết định có một vài phương án và bạn có thể kết hợp chúng với nhau. Hãy học từng quyết định một.</span></p>
<div class="tbl"><table><thead><tr><th>Choice<span class="vi">Quyết định</span></th><th>The question it answers<span class="vi">Câu hỏi cần trả lời</span></th><th>Options<span class="vi">Các phương án</span></th></tr></thead><tbody>
<tr><td><b>1</b></td><td>Where does the agent's code run, and who runs it?<span class="vi">Mã của agent chạy ở đâu và ai vận hành nó?</span></td><td>1A prompt agent · 1B hosted agent · 1C your own code elsewhere<span class="vi">1A prompt agent · 1B hosted agent · 1C mã của riêng bạn chạy nơi khác</span></td></tr>
<tr><td><b>2</b></td><td>How does the agent or app reach the model?<span class="vi">Agent hoặc ứng dụng gọi tới mô hình bằng cách nào?</span></td><td>2A direct · 2B through an AI gateway · 2C a connected model behind a gateway<span class="vi">2A trực tiếp · 2B qua AI gateway · 2C connected model phía sau gateway</span></td></tr>
<tr><td><b>3</b></td><td>Where does the model run, and who runs the machine?<span class="vi">Mô hình chạy ở đâu và ai vận hành máy chủ?</span></td><td>3A serverless · 3B managed compute · 3C Azure Local · 3D hosted elsewhere<span class="vi">3A serverless · 3B managed compute · 3C Azure Local · 3D lưu trữ ở nơi khác</span></td></tr>
</tbody></table></div>
{key}
<h2 style="font-size:1.35rem">Choice 1: where the agent runs<span class="vi">Quyết định 1: nơi agent chạy</span></h2>
{c1}
<p class="note">A voice-based prompt agent works like 1A for real-time speech: Foundry runs the voice orchestration and you connect through Voice Live.<span class="vi">Prompt agent hỗ trợ giọng nói hoạt động tương tự 1A cho thoại thời gian thực: Foundry lo phần điều phối giọng nói và bạn kết nối qua Voice Live.</span></p>
<h2 style="font-size:1.35rem">Choice 2: how the agent or app reaches the model<span class="vi">Quyết định 2: cách agent hoặc ứng dụng gọi tới mô hình</span></h2>
{c2}
<h2 style="font-size:1.35rem">Choice 3: where the model runs<span class="vi">Quyết định 3: nơi mô hình chạy</span></h2>
{c3}
<p class="note">You can also skip deployment while experimenting. Instant access (preview) calls supported models by name with no deployment.<span class="vi">Bạn cũng có thể bỏ qua bước tạo bản triển khai (deployment) khi thử nghiệm. Tính năng Instant access (preview) cho phép gọi các mô hình được hỗ trợ bằng tên mà không cần deploy trước.</span></p>
<h2 style="font-size:1.35rem">Who runs the machine, in one table<span class="vi">Ai vận hành máy chủ, tóm gọn trong một bảng</span></h2>
<div class="tbl"><table><thead><tr><th>Option<span class="vi">Phương án</span></th><th>Who runs the servers<span class="vi">Ai vận hành máy chủ</span></th><th>What you manage<span class="vi">Phần bạn quản lý</span></th><th>How you pay<span class="vi">Cách tính phí</span></th></tr></thead><tbody>
<tr><td>1A Prompt agent<span class="vi">1A Prompt agent</span></td><td>Microsoft<span class="vi">Microsoft</span></td><td>The agent's configuration<span class="vi">Cấu hình của agent</span></td><td>Model calls and tool use<span class="vi">Lượt gọi mô hình và mức dùng công cụ</span></td></tr>
<tr><td>1B Hosted agent<span class="vi">1B Hosted agent</span></td><td>Microsoft runs a sandbox per session<span class="vi">Microsoft chạy một sandbox riêng cho mỗi phiên</span></td><td>Your code, container image and dependencies<span class="vi">Mã nguồn, container image và các thư viện phụ thuộc của bạn</span></td><td>Allocated CPU and memory per active session, plus model and tool use<span class="vi">CPU và bộ nhớ cấp phát cho mỗi phiên đang hoạt động, cộng chi phí mô hình và công cụ</span></td></tr>
<tr><td>1C Code elsewhere<span class="vi">1C Mã chạy nơi khác</span></td><td>You<span class="vi">Bạn</span></td><td>Everything around the Foundry call<span class="vi">Mọi thành phần xung quanh lượt gọi Foundry</span></td><td>Your compute, plus Foundry model use<span class="vi">Hạ tầng tính toán của bạn, cộng chi phí dùng mô hình Foundry</span></td></tr>
<tr><td>3A Serverless model<span class="vi">3A Mô hình Serverless</span></td><td>Microsoft<span class="vi">Microsoft</span></td><td>The deployment type and quota<span class="vi">Kiểu triển khai (deployment type) và quota</span></td><td>Per token, or reserved capacity<span class="vi">Theo token, hoặc theo dung lượng đặt trước</span></td></tr>
<tr><td>3B Managed compute<span class="vi">3B Managed compute</span></td><td>Microsoft, on GPUs dedicated to you<span class="vi">Microsoft, trên các GPU dành riêng cho bạn</span></td><td>The model choice and scaling<span class="vi">Chọn mô hình và cấu hình mở rộng quy mô</span></td><td>Per hour per GPU<span class="vi">Theo giờ trên mỗi GPU</span></td></tr>
<tr><td>3C Azure Local<span class="vi">3C Azure Local</span></td><td>You<span class="vi">Bạn</span></td><td>The clusters and hardware<span class="vi">Các cụm máy chủ và phần cứng</span></td><td>Your own infrastructure costs<span class="vi">Chi phí hạ tầng của chính bạn</span></td></tr>
</tbody></table></div>
<h2 style="font-size:1.35rem">Combinations that make sense<span class="vi">Các cách kết hợp hợp lý</span></h2>
{table}
<p class="note">Facts checked on Microsoft Learn on 6 December 2026: <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank" rel="noopener">Agents in Foundry</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/concepts/hosted-agents" target="_blank" rel="noopener">Hosted agents</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents" target="_blank" rel="noopener">Prompt agents</a>, <a href="https://learn.microsoft.com/azure/foundry/concepts/deployments-overview" target="_blank" rel="noopener">Deployment overview</a>, <a href="https://learn.microsoft.com/azure/foundry/concepts/managed-compute-overview" target="_blank" rel="noopener">Managed compute</a>, <a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway" target="_blank" rel="noopener">Bring your own model</a>.<span class="vi">Thông tin đã đối chiếu trên Microsoft Learn ngày 6/12/2026 (các tài liệu gốc gắn liên kết ở trên).</span></p>
</section>
"""


def svg():
    return '''<div class="bp-wrap"><svg class="bp" viewBox="0 0 1100 690" role="img" aria-label="End-to-end picture of one agent request, with an optional AI gateway on the model and tool calls">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#56627A"/></marker></defs>

<!-- client -->
<rect class="box" x="20" y="260" width="190" height="110" rx="10"/>
<text class="t c" x="115" y="292">User or client app</text>
<text class="c" x="115" y="314">Web, Teams, Copilot,</text>
<text class="c" x="115" y="332">or your own API</text>
<text class="s c" x="115" y="356">Signed in with Entra ID</text>

<!-- Foundry platform -->
<rect class="plat" x="300" y="30" width="780" height="640" rx="14"/>
<text class="t" x="320" y="58">Microsoft Foundry resource (a managed platform)</text>
<text class="s" x="320" y="76">Microsoft runs the servers. You configure what runs on them.</text>

<rect class="box" x="320" y="92" width="740" height="400" rx="12"/>
<text class="t" x="336" y="116">Project: the endpoint your app calls</text>

<!-- agent service -->
<rect class="agent" x="340" y="135" width="230" height="335" rx="10"/>
<text class="t" x="355" y="160">Foundry Agent Service</text>
<text class="s" x="355" y="182">The agent holds:</text>
<text x="355" y="204">• instructions</text>
<text x="355" y="224">• a model to think with</text>
<text x="355" y="244">• tools it may call</text>
<text class="s" x="355" y="276">The service also:</text>
<text x="355" y="298">• keeps the conversation</text>
<text x="355" y="318">• stores memory (preview)</text>
<text x="355" y="338">• scales and traces runs</text>
<text class="s" x="355" y="370">Two ways to build:</text>
<text x="355" y="392">Prompt agent: Foundry</text>
<text x="355" y="410">runs it for you</text>
<text x="355" y="432">Hosted agent: you</text>
<text x="355" y="450">package your own code</text>

<!-- optional AI gateway between the agent and the models and tools -->
<rect class="opt" x="610" y="125" width="150" height="355" rx="10"/>
<text class="t c" x="685" y="152">AI gateway</text>
<text class="s i c" x="685" y="170">optional</text>
<text class="c" x="685" y="262">Limits tokens</text>
<text class="c" x="685" y="282">Routes and fails over</text>
<text class="c" x="685" y="302">Safety policy</text>
<text class="c" x="685" y="322">Logs every call</text>
<text class="s c" x="685" y="446">Azure AI Gateway or</text>
<text class="s c" x="685" y="462">API Management</text>

<!-- model -->
<rect class="box" x="810" y="135" width="240" height="150" rx="10"/>
<text class="t" x="825" y="160">Model deployment</text>
<text x="825" y="184">Hosted by Foundry Models</text>
<text x="825" y="204">Type sets data location</text>
<text x="825" y="222">and how you pay</text>
<text x="825" y="246">Quota limits tokens a minute</text>
<text x="825" y="266">Guardrail: default or yours</text>

<!-- tools -->
<rect class="box" x="810" y="315" width="240" height="150" rx="10"/>
<text class="t" x="825" y="340">Tools and knowledge</text>
<text x="825" y="364">Foundry IQ, AI Search</text>
<text x="825" y="384">Azure Functions, OpenAPI</text>
<text x="825" y="404">MCP servers</text>
<text x="825" y="424">File search, code interpreter</text>
<text class="s" x="825" y="450">Reached with a managed identity</text>

<!-- arrows -->
<line class="arrow" x1="210" y1="300" x2="340" y2="300"/>
<line class="arrow" x1="340" y1="345" x2="210" y2="345"/>
<line class="arrow" x1="570" y1="190" x2="810" y2="190"/>
<line class="arrow" x1="810" y1="228" x2="570" y2="228"/>
<line class="arrow" x1="570" y1="380" x2="810" y2="380"/>
<line class="arrow" x1="810" y1="425" x2="570" y2="425"/>
<line class="arrow" x1="930" y1="465" x2="930" y2="504"/>

<!-- data and bars -->
<rect class="bar" x="320" y="504" width="740" height="34" rx="8"/>
<text x="336" y="526">Your Azure resources the tools read: AI Search, Storage, Cosmos DB, Key Vault</text>
<rect class="bar" x="320" y="548" width="740" height="34" rx="8"/>
<text x="350" y="570">Security: Entra ID roles, managed identity, private endpoints, Azure Policy</text>
<rect class="bar" x="320" y="592" width="740" height="34" rx="8"/>
<text x="350" y="614">Observability: tracing to Application Insights, evaluations, red teaming</text>

<!-- step badges -->
<circle class="step" cx="275" cy="300" r="11"/><text class="stepn" x="275" y="304">1</text>
<circle class="step" cx="340" cy="135" r="11"/><text class="stepn" x="340" y="139">2</text>
<circle class="step" cx="810" cy="135" r="11"/><text class="stepn" x="810" y="139">3</text>
<circle class="step" cx="810" cy="315" r="11"/><text class="stepn" x="810" y="319">4</text>
<circle class="step" cx="275" cy="345" r="11"/><text class="stepn" x="275" y="349">5</text>
<circle class="step" cx="332" cy="609" r="11"/><text class="stepn" x="332" y="613">6</text>

<!-- guardrail badges -->
<circle class="g" cx="328" cy="300" r="11"/><text class="gn" x="328" y="304">G1</text>
<circle class="g" cx="328" cy="345" r="11"/><text class="gn" x="328" y="349">G4</text>
<circle class="g" cx="604" cy="380" r="11"/><text class="gn" x="604" y="384">G2</text>
<circle class="g" cx="604" cy="425" r="11"/><text class="gn" x="604" y="429">G3</text>

<!-- other guardrail places -->
<circle class="w" cx="760" cy="125" r="11"/><text class="mn" x="760" y="129">W</text>
<circle class="k" cx="210" cy="260" r="11"/><text class="mn" x="210" y="264">C</text>
<circle class="k" cx="570" cy="135" r="11"/><text class="mn" x="570" y="139">C</text>
<circle class="m" cx="604" cy="190" r="11"/><text class="mn" x="604" y="194">M1</text>
<circle class="m" cx="604" cy="228" r="11"/><text class="mn" x="604" y="232">M2</text>
<circle class="e" cx="455" cy="470" r="11"/><text class="mn" x="455" y="474">E</text>
</svg></div>'''


# ---------- small SVG helpers, one idea per picture ----------
def _wrap(h, inner, label):
    return ('<div class="bp-wrap"><svg class="bp" viewBox="0 0 980 %d" role="img" aria-label="%s">'
            '<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            '<path d="M0,0 L10,5 L0,10 z" fill="#56627A"/></marker></defs>%s</svg></div>') % (h, label, inner)


def _box(x, y, w, h, cls, title, lines):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/><text class="t" x="{x+14}" y="{y+26}">{title}</text>'
    for i, ln in enumerate(lines):
        out += f'<text x="{x+14}" y="{y+50+i*20}">{ln}</text>'
    return out


def _arrow(x1, y1, x2, y2):
    return f'<line class="arrow" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>'


def _badge(cx, cy, kind, txt):
    fill, tx = {"step": ("step", "stepn"), "g": ("g", "gn"), "m": ("m", "mn")}[kind]
    return f'<circle class="{fill}" cx="{cx}" cy="{cy}" r="12"/><text class="{tx}" x="{cx}" y="{cy+4}">{txt}</text>'


def path_svg(mode):
    inner = ('<rect class="box" x="20" y="115" width="170" height="100" rx="10"/>'
             '<text class="t c" x="105" y="148">User or client app</text>'
             '<text class="c" x="105" y="170">Web, Teams, Copilot,</text><text class="c" x="105" y="188">or your own API</text>'
             '<text class="s c" x="105" y="206">Signed in with Entra ID</text>'
             '<rect class="plat" x="230" y="15" width="730" height="290" rx="14"/>'
             '<text class="t" x="250" y="42">Foundry project (a managed platform)</text>')
    inner += _box(260, 62, 250, 220, "agent", "Foundry Agent Service",
                  ["Loads the agent", "Keeps the conversation", "Decides what to do next", "Calls the model and tools", "Builds the answer"])
    inner += _box(650, 62, 290, 100, "box", "Model deployment", ["Thinks and writes text", "Hosted by Foundry Models"])
    inner += _box(650, 186, 290, 100, "box", "Tools and knowledge", ["Search, functions, MCP servers", "Reads your data"])
    inner += _arrow(190, 150, 260, 150) + _arrow(260, 185, 190, 185)
    inner += _arrow(510, 95, 650, 95) + _arrow(650, 135, 510, 135)
    inner += _arrow(510, 215, 650, 215) + _arrow(650, 258, 510, 258)
    if mode == "steps":
        inner += _badge(225, 150, "step", "1") + _badge(580, 95, "step", "2") + _badge(580, 215, "step", "3") + _badge(225, 185, "step", "4")
    else:
        inner += (_badge(225, 150, "g", "G1") + _badge(225, 185, "g", "G4") + _badge(580, 215, "g", "G2") + _badge(580, 258, "g", "G3")
                  + _badge(580, 95, "m", "M1") + _badge(580, 135, "m", "M2"))
    return _wrap(320, inner, "One agent request through the Foundry Agent Service")


def hub_svg():
    def side(x, y, title, ln):
        return _box(x, y, 270, 76, "box", title, [ln])
    inner = ""
    left = [(30, 20, "Identity and roles", "Entra ID, managed identity, RBAC"),
            (30, 126, "Private networking", "Private endpoints, virtual networks"),
            (30, 232, "Quotas and deployment types", "Limits, data location, cost")]
    right = [(680, 20, "Guardrails", "Safety checks on input, tools, output"),
             (680, 126, "Tracing and monitoring", "Application Insights, dashboards"),
             (680, 232, "Evaluations", "Score quality, red-team before release")]
    for x, y, t, l in left:
        inner += f'<line class="link" x1="300" y1="{y+38}" x2="370" y2="160"/>' + side(x, y, t, l)
    for x, y, t, l in right:
        inner += f'<line class="link" x1="680" y1="{y+38}" x2="610" y2="160"/>' + side(x, y, t, l)
    inner += '<line class="link" x1="490" y1="215" x2="490" y2="250"/>'
    inner += _box(370, 110, 240, 100, "agent", "Foundry Agent Service", ["Runs your agent"])
    inner += _box(370, 250, 240, 76, "bar", "Your data and tools", ["AI Search, Storage, Cosmos DB"])
    return _wrap(345, inner, "What Foundry provides around the agent")


def pictures():
    key = ('<div class="key">'
           '<span><i class="k1"></i><span>Microsoft runs it<span class="vi">Microsoft vận hành</span></span></span>'
           '<span><i class="k2"></i><span>You run it<span class="vi">Bạn tự vận hành</span></span></span>'
           '<span><i class="k3"></i><span>Another provider<span class="vi">Nhà cung cấp khác</span></span></span>'
           '<span><i class="k4"></i><span>A safety check<span class="vi">Điểm kiểm tra an toàn</span></span></span>'
           '</div>')
    gw_a = chain(
        n2("you", YOU,
           'Agent<span class="vi">Agent</span>',
           'A Foundry agent, or agent code you run.<span class="vi">Một Foundry agent, hoặc mã agent do bạn tự chạy.</span>'),
        n2("you", YOU,
           'AI gateway<span class="vi">AI gateway</span>',
           'Limits, routing and failover, safety policy, logs.<span class="vi">Giới hạn, định tuyến và chuyển đổi dự phòng (failover), chính sách an toàn, nhật ký.</span>'),
        n2("ext", 'Foundry or another provider<span class="vi">Foundry hoặc nhà cung cấp khác</span>',
           'Models and tools<span class="vi">Mô hình và công cụ</span>',
           'Model deployments and MCP servers.<span class="vi">Các bản triển khai mô hình và máy chủ MCP.</span>'))
    gw_b = chain(
        n2("you", YOU,
           'App with no agent<span class="vi">Ứng dụng không dùng agent</span>',
           'Calls a model directly.<span class="vi">Gọi thẳng tới một mô hình.</span>'),
        n2("you", YOU,
           'AI gateway<span class="vi">AI gateway</span>',
           'The same shared policies.<span class="vi">Cùng các chính sách quản trị dùng chung.</span>'),
        n2("ext", 'Foundry or another provider<span class="vi">Foundry hoặc nhà cung cấp khác</span>',
           'Model<span class="vi">Mô hình</span>',
           'The backend.<span class="vi">Backend xử lý.</span>'))
    w = chain(
        n2("you", YOU,
           'Agent or app<span class="vi">Agent hoặc ứng dụng</span>',
           'Sends the prompt.<span class="vi">Gửi prompt đi.</span>'),
        n2("chk", 'Safety check W<span class="vi">Điểm kiểm tra an toàn W</span>',
           'AI gateway safety policy<span class="vi">Chính sách an toàn tại AI gateway</span>',
           'API Management: the llm-content-safety policy. It checks the prompt, and can check the answer too.<span class="vi">API Management: chính sách llm-content-safety. Nó kiểm tra prompt đầu vào và cũng có thể kiểm tra câu trả lời đầu ra.</span>'),
        n2("ext", 'Foundry or another provider<span class="vi">Foundry hoặc nhà cung cấp khác</span>',
           'Model<span class="vi">Mô hình</span>',
           'Never sees a blocked request. API Management returns a 403 error.<span class="vi">Không bao giờ nhận được yêu cầu đã bị chặn. API Management trả về mã lỗi 403.</span>'))
    e = chain(
        n2("you", YOU,
           'Hosted agent code<span class="vi">Mã của hosted agent</span>',
           'Runs in its sandbox and opens connections.<span class="vi">Chạy trong sandbox riêng và mở các kết nối ra ngoài.</span>'),
        n2("chk", 'Safety check E<span class="vi">Điểm kiểm tra an toàn E</span>',
           'Egress control, in the guardrail<span class="vi">Kiểm soát lưu lượng đi ra (egress control) trong guardrail</span>',
           'Decides where the agent may connect.<span class="vi">Quyết định những địa chỉ mà agent được phép kết nối tới.</span>'),
        n2("ext", 'Outside the sandbox<span class="vi">Bên ngoài sandbox</span>',
           'Other services and the internet<span class="vi">Các dịch vụ khác và internet</span>',
           'Only the places you allow.<span class="vi">Chỉ tới đúng những nơi bạn cho phép.</span>'))
    c = chain(
        n2("you", YOU,
           'Your app or agent code<span class="vi">Mã ứng dụng hoặc mã agent của bạn</span>',
           'Calls a safety service before it calls the model.<span class="vi">Gọi dịch vụ kiểm tra an toàn trước khi gọi mô hình.</span>'),
        n2("ms", MS,
           'Azure AI Content Safety API<span class="vi">Azure AI Content Safety API</span>',
           'Scans a prompt and up to five documents for attacks.<span class="vi">Quét một prompt cùng tối đa năm tài liệu để phát hiện tấn công.</span>'),
        n2("chk", 'Safety check C<span class="vi">Điểm kiểm tra an toàn C</span>',
           'Your code decides<span class="vi">Mã nguồn của bạn tự quyết định</span>',
           'Block, or continue to the model.<span class="vi">Chặn lại, hoặc cho đi tiếp tới mô hình.</span>'),
        n2("ext", 'Foundry or another provider<span class="vi">Foundry hoặc nhà cung cấp khác</span>',
           'Model<span class="vi">Mô hình</span>',
           'Called only if your check passes.<span class="vi">Chỉ được gọi nếu vượt qua bước kiểm tra của bạn.</span>'))
    return f"""<section class="plain" id="pictures">
<h2>Pictures, one idea at a time<span class="vi">Các sơ đồ minh họa, mỗi hình một ý</span></h2>
<p>Each picture below shows <b>one idea</b>. Read them in order.<span class="vi">Mỗi sơ đồ dưới đây chỉ minh họa <b>một ý duy nhất</b>. Hãy xem theo đúng thứ tự.</span></p>
{key}

<h3>Picture 1: the path of one request<span class="vi">Hình 1: đường đi của một yêu cầu</span></h3>
{path_svg("steps")}
<span class="vi note">Chú thích sơ đồ: <b>User or client app</b> (người dùng / ứng dụng Web, Teams, Copilot, API riêng, đăng nhập bằng Entra ID) → <b>Foundry project</b> chứa <b>Foundry Agent Service</b> (nạp agent, giữ hội thoại, quyết định bước tiếp theo, gọi mô hình &amp; công cụ, tổng hợp câu trả lời) ↔ <b>Model deployment</b> (suy luận &amp; tạo văn bản trên Foundry Models) và <b>Tools and knowledge</b> (tìm kiếm, hàm, máy chủ MCP, đọc dữ liệu của bạn).</span>
<div class="box"><ol>
<li>The user or app calls the project endpoint, signed in with Microsoft Entra ID. The request does not go through an AI gateway first.<span class="vi">Người dùng hoặc ứng dụng gọi tới project endpoint, đăng nhập bằng Microsoft Entra ID. Yêu cầu không đi qua AI gateway trước.</span></li>
<li>The Agent Service calls the model to decide what to do.<span class="vi">Agent Service gọi mô hình để quyết định cần làm gì tiếp theo.</span></li>
<li>If the agent needs data or an action, it calls a tool. The tool reads your Azure resources.<span class="vi">Nếu agent cần dữ liệu hoặc cần thực hiện một hành động, nó sẽ gọi công cụ. Công cụ này đọc các tài nguyên Azure của bạn.</span></li>
<li>The agent builds the answer and returns it to the user.<span class="vi">Agent tổng hợp câu trả lời và gửi trả lại cho người dùng.</span></li>
</ol></div>

<h3>Picture 2: what Foundry provides around the agent<span class="vi">Hình 2: những gì Foundry cung cấp bao quanh agent</span></h3>
{hub_svg()}
<span class="vi note">Chú thích sơ đồ: Trung tâm là <b>Foundry Agent Service</b> (chạy agent) nối xuống <b>Your data and tools</b> (AI Search, Storage, Cosmos DB). Bao quanh bên trái: <b>Identity and roles</b> (Entra ID, managed identity, RBAC), <b>Private networking</b> (private endpoints, VNet), <b>Quotas and deployment types</b> (giới hạn, vùng dữ liệu, chi phí). Bên phải: <b>Guardrails</b> (kiểm tra an toàn đầu vào/công cụ/đầu ra), <b>Tracing and monitoring</b> (Application Insights, dashboard), <b>Evaluations</b> (chấm điểm chất lượng, red-team trước khi phát hành).</span>
<p class="note">These are separate controls, each with its own settings. A guardrail checks content. Roles decide who may call. Quotas limit use. None of them replaces the others.<span class="vi">Đây là các lớp kiểm soát tách biệt, mỗi lớp có cấu hình riêng. Guardrail kiểm tra nội dung. Vai trò (roles) quyết định ai được phép gọi. Quota giới hạn mức sử dụng. Không lớp nào thay thế cho lớp nào.</span></p>

<h3>Picture 3: where an AI gateway sits (it is optional)<span class="vi">Hình 3: vị trí của AI gateway (không bắt buộc)</span></h3>
{gw_a}
<p class="note">With an agent, the gateway sits between the agent and the models and tools it calls.<span class="vi">Khi có agent, gateway nằm giữa agent với các mô hình và công cụ mà agent gọi tới.</span></p>
{gw_b}
<p class="note">With no agent, the gateway sits between the app and the model. In both cases the user's request does not pass through the gateway to reach the agent.<span class="vi">Khi không dùng agent, gateway nằm giữa ứng dụng và mô hình. Trong cả hai trường hợp, yêu cầu từ người dùng không đi qua gateway để chạm tới agent.</span></p>

<h3>Picture 4: where Foundry's own guardrail checks<span class="vi">Hình 4: các vị trí kiểm tra của Foundry guardrail</span></h3>
{path_svg("guard")}
<span class="vi note">Chú thích sơ đồ: Các nhãn vàng <b>G1–G4</b> là điểm kiểm tra của guardrail gắn trên agent (đầu vào người dùng, gọi công cụ, phản hồi công cụ, đầu ra). Các nhãn tím <b>M1–M2</b> là điểm kiểm tra của guardrail gắn trên model deployment (đầu vào và đầu ra của mô hình).</span>
<div class="legend">
<div class="box"><h4>The guardrail on the agent<span class="vi">Guardrail gắn trên agent</span></h4><ul>
<li><span class="dot a">G1</span><b>User input.</b> The prompt coming in.<span class="vi"><b>Đầu vào người dùng (User input).</b> Prompt gửi vào agent.</span></li>
<li><span class="dot a">G2</span><b>Tool call (preview).</b> What the agent is about to send to a tool.<span class="vi"><b>Lệnh gọi công cụ — Tool call (preview).</b> Dữ liệu và hành động agent sắp gửi sang công cụ.</span></li>
<li><span class="dot a">G3</span><b>Tool response (preview).</b> What the tool sends back.<span class="vi"><b>Phản hồi từ công cụ — Tool response (preview).</b> Kết quả công cụ trả về.</span></li>
<li><span class="dot a">G4</span><b>Output.</b> The final answer.<span class="vi"><b>Đầu ra (Output).</b> Câu trả lời cuối cùng.</span></li>
</ul></div>
<div class="box"><h4>The guardrail on the model deployment<span class="vi">Guardrail gắn trên model deployment</span></h4><ul>
<li><span class="dot m">M1</span><b>Input.</b> What goes into the model.<span class="vi"><b>Đầu vào (Input).</b> Nội dung đi vào mô hình.</span></li>
<li><span class="dot m">M2</span><b>Output.</b> What comes out.<span class="vi"><b>Đầu ra (Output).</b> Nội dung mô hình sinh ra.</span></li>
</ul>
<p class="note">When an agent has its own guardrail, it replaces the model deployment's for that agent's traffic. G2 and G3 work only for tools that support moderation.<span class="vi">Khi một agent có guardrail riêng, guardrail đó sẽ thay thế guardrail của model deployment cho lưu lượng của agent đó. G2 và G3 chỉ hoạt động với các công cụ có hỗ trợ kiểm duyệt (moderation).</span></p></div>
</div>

<h3>Pictures 5, 6 and 7: other places a safety check can sit<span class="vi">Hình 5, 6 và 7: những vị trí khác có thể đặt bước kiểm tra an toàn</span></h3>
<p><b>Picture 5. W: a safety policy in the AI gateway.</b><span class="vi"><b>Hình 5. W: chính sách an toàn đặt trong AI gateway.</b></span></p>
{w}
<p><b>Picture 6. E: network egress control on a hosted agent.</b><span class="vi"><b>Hình 6. E: kiểm soát lưu lượng mạng đi ra (egress control) trên hosted agent.</b></span></p>
{e}
<p><b>Picture 7. C: a check in your own code.</b><span class="vi"><b>Hình 7. C: bước kiểm tra viết trong mã nguồn của chính bạn.</b></span></p>
{c}
<p class="note">All of these can be used together. The table below says how to set up each one.<span class="vi">Tất cả các lớp trên đều có thể kết hợp dùng cùng nhau. Bảng bên dưới hướng dẫn cách thiết lập từng lớp.</span></p>
</section>
"""


def _label(x, y, txt, anchor="start"):
    return f'<text class="s" x="{x}" y="{y}" text-anchor="{anchor}">{txt}</text>'


def fnol_svg():
    i = '<rect class="browser box" x="20" y="105" width="150" height="100" rx="10"/>'
    i += ('<text class="t" x="34" y="132">Policyholder</text><text x="34" y="152">or claims handler</text>'
          '<text class="s" x="34" y="176">Browser, signs in</text><text class="s" x="34" y="192">with Entra ID</text>')
    i += '<rect class="plat" x="200" y="22" width="765" height="498" rx="14"/><text class="t" x="220" y="48">Azure subscription</text>'
    i += '<rect class="opt" x="225" y="58" width="335" height="322" rx="10"/><text class="s i" x="240" y="76">Container Apps environment</text>'
    i += _box(240, 88, 305, 130, "agent", "Agent app (a Container App)",
              ["Chat page and handler desk", "agent_harness with Pydantic AI", "Rules first, model only if needed", "Checks placed by evaluators.yaml"])
    i += _box(240, 262, 305, 96, "box", "Claims system (a Container App)", ["Our own MCP server", "Checks the caller's token every call"])
    i += _box(595, 88, 190, 150, "box", "API Management", ["The AI gateway", "Model allow-list", "Rate limit, token metrics", "Safety checks in and out"])
    i += _box(805, 88, 145, 70, "box", "Content Safety", ["Free tier (F0)"])
    i += _box(805, 170, 145, 84, "ext", "Groq model", ["gpt-oss-120b", "Outside Azure"])
    i += _box(595, 262, 355, 96, "box", "Azure PostgreSQL", ["claims_agent: state and DBOS waits", "claims_fnol: the claims. One login per app."])
    # arrows
    i += _arrow(170, 150, 240, 150)
    i += _arrow(545, 150, 595, 150)
    i += _arrow(785, 118, 805, 118) + _arrow(785, 208, 805, 208)
    i += _arrow(392, 218, 392, 262) + _label(402, 245, "MCP, with the caller's token")
    i += _arrow(545, 190, 595, 285) + _arrow(545, 310, 595, 310)
    # support strip
    sup = [("Entra ID", "Sign-in, tokens, roles"), ("Key Vault", "Secrets, by reference"),
           ("App Configuration", "Payout limit, kill switch"), ("App Insights", "Traces and APIM analytics")]
    for k, (t, l) in enumerate(sup):
        x = 215 + k * 187
        i += f'<rect class="bar" x="{x}" y="400" width="175" height="58" rx="8"/><text class="t" x="{x+12}" y="424" style="font-size:13px">{t}</text><text class="s" x="{x+12}" y="444">{l}</text>'
    i += _label(220, 486, "Each app has its own managed identity. A budget alert is set at $10.")
    return _wrap(540, i, "The FNOL agent on Azure: Container Apps, API Management, Groq and PostgreSQL")


def fnol():
    journey = chain(
        n2("ext", 'A person<span class="vi">Người dùng</span>',
           'Policyholder message<span class="vi">Tin nhắn từ người mua bảo hiểm</span>',
           'Typed in the chat page.<span class="vi">Được nhập trên trang trò chuyện.</span>'),
        n2("chk", 'Safety check C<span class="vi">Điểm kiểm tra an toàn C</span>',
           'Router rules, in our code<span class="vi">Quy tắc định tuyến trong mã của chúng ta</span>',
           'Claim status, refusals and \'I want a person\' are answered with no model call.<span class="vi">Trạng thái hồ sơ bồi thường, yêu cầu từ chối và câu "tôi muốn gặp nhân viên" được trả lời trực tiếp mà không gọi mô hình.</span>'),
        n2("chk", 'Safety check C<span class="vi">Điểm kiểm tra an toàn C</span>',
           'Injection rule, before the model<span class="vi">Quy tắc chặn prompt injection, chạy trước mô hình</span>',
           'Catches a planted instruction.<span class="vi">Phát hiện các chỉ dẫn cài cắm độc hại.</span>'),
        n2("chk", 'Safety check W<span class="vi">Điểm kiểm tra an toàn W</span>',
           'API Management policy<span class="vi">Chính sách trên API Management</span>',
           'Model allow-list, rate limit, Content Safety on the prompt.<span class="vi">Danh sách mô hình được phép (allow-list), giới hạn tốc độ (rate limit), kiểm tra Content Safety trên prompt.</span>'),
        n2("ext", 'Outside Azure<span class="vi">Bên ngoài Azure</span>',
           'Groq model<span class="vi">Mô hình trên Groq</span>',
           'Called only when needed.<span class="vi">Chỉ được gọi khi thực sự cần thiết.</span>'),
    )
    back = chain(
        n2("ext", 'Outside Azure<span class="vi">Bên ngoài Azure</span>',
           'Groq model<span class="vi">Mô hình trên Groq</span>',
           'Writes the reply.<span class="vi">Tạo câu trả lời.</span>'),
        n2("chk", 'Safety check W<span class="vi">Điểm kiểm tra an toàn W</span>',
           'API Management policy<span class="vi">Chính sách trên API Management</span>',
           'Content Safety on the reply. Verdicts logged as check results.<span class="vi">Kiểm tra Content Safety trên câu trả lời. Kết quả phán quyết được ghi log thành kết quả kiểm tra.</span>'),
        n2("chk", 'Safety check C<span class="vi">Điểm kiểm tra an toàn C</span>',
           'Reply rules, in our code<span class="vi">Quy tắc kiểm tra câu trả lời trong mã của chúng ta</span>',
           'Money in rupees, no personal data echoed, claim named. Blocks if a rule fails.<span class="vi">Số tiền đúng đơn vị rupee, không lặp lại dữ liệu cá nhân, nêu rõ mã hồ sơ bồi thường. Chặn nếu vi phạm bất kỳ quy tắc nào.</span>'),
        n2("ext", 'A person<span class="vi">Người dùng</span>',
           'Policyholder<span class="vi">Người mua bảo hiểm</span>',
           'Sees the reply.<span class="vi">Nhận và xem câu trả lời.</span>'),
    )
    rows = [
        ('Agent Service (runs the agent)<span class="vi">Agent Service (chạy agent)</span>',
         'agent_harness and Pydantic AI in a Container App<span class="vi">agent_harness và Pydantic AI chạy trong một Container App</span>',
         'You run the code. Azure runs the container.<span class="vi">Bạn viết và quản lý mã. Azure vận hành container.</span>'),
        ('Model deployment in Foundry Models<span class="vi">Bản triển khai mô hình trong Foundry Models</span>',
         'Groq gpt-oss-120b, behind API Management<span class="vi">Groq gpt-oss-120b, đặt phía sau API Management</span>',
         'The model is outside Azure.<span class="vi">Mô hình nằm bên ngoài Azure.</span>'),
        ('Foundry guardrail (G1 to G4, M1, M2)<span class="vi">Foundry guardrail (từ G1 đến G4, M1, M2)</span>',
         'Our reply rules, our injection rule, and Content Safety called from the API Management policy<span class="vi">Quy tắc kiểm tra câu trả lời, quy tắc chặn injection của chúng ta, và Content Safety gọi từ chính sách API Management</span>',
         'No Foundry guardrails exist here. Prompt Shields and content filters come with Foundry models.<span class="vi">Không có Foundry guardrail ở đây. Prompt Shields và bộ lọc nội dung chỉ đi kèm các mô hình trên Foundry.</span>'),
        ('Tools and knowledge<span class="vi">Công cụ và kho tri thức</span>',
         'Our own claims system, an MCP server on PostgreSQL<span class="vi">Hệ thống bồi thường riêng của chúng ta, một máy chủ MCP chạy trên PostgreSQL</span>',
         'Calls carry the caller\'s token.<span class="vi">Mỗi lượt gọi đều mang theo token của người gọi.</span>'),
        ('Conversation state and memory<span class="vi">Trạng thái hội thoại và bộ nhớ</span>',
         'PostgreSQL (agent state)<span class="vi">PostgreSQL (trạng thái agent)</span>',
         'You own the tables.<span class="vi">Bạn tự quản lý các bảng dữ liệu.</span>'),
        ('Human approval of a tool action<span class="vi">Con người phê duyệt hành động của công cụ</span>',
         'DBOS durable waits on PostgreSQL, and the handler desk<span class="vi">Cơ chế chờ bền vững (DBOS durable waits) trên PostgreSQL và giao diện nhân viên xử lý</span>',
         'A payout above the limit waits for a person.<span class="vi">Khoản chi trả vượt hạn mức phải chờ nhân viên duyệt.</span>'),
        ('Evaluators (built-in catalogue)<span class="vi">Evaluators (danh mục tích hợp sẵn)</span>',
         'Plug-in checks placed by evaluators.yaml at reply, online and release positions<span class="vi">Các bước kiểm tra dạng plug-in cấu hình qua evaluators.yaml tại vị trí reply, online và release</span>',
         'Our own checks. Azure\'s evaluators need a Foundry project.<span class="vi">Các bộ kiểm tra tự viết. Evaluator của Azure yêu cầu phải có Foundry project.</span>'),
        ('Tracing and monitoring<span class="vi">Tracing và giám sát</span>',
         'OpenTelemetry to Application Insights<span class="vi">OpenTelemetry gửi về Application Insights</span>',
         'Same idea as Foundry tracing.<span class="vi">Cùng ý tưởng với Foundry tracing.</span>'),
        ('Roles and managed identity<span class="vi">Vai trò (RBAC) và managed identity</span>',
         'Entra ID sign-in, an on-behalf-of token to the claims system, a managed identity per app<span class="vi">Đăng nhập Entra ID, on-behalf-of token gửi sang hệ thống bồi thường, một managed identity riêng cho mỗi ứng dụng</span>',
         'Same ideas, applied by hand.<span class="vi">Cùng nguyên lý, nhưng tự triển khai thủ công.</span>'),
        ('Quotas and cost control<span class="vi">Quota và kiểm soát chi phí</span>',
         'APIM rate limit and token metrics, a per-turn budget, a $10 budget alert<span class="vi">Giới hạn tốc độ và chỉ số token trên APIM, ngân sách từng lượt hội thoại, cảnh báo ngân sách $10</span>',
         'No Foundry quotas.<span class="vi">Không dùng quota của Foundry.</span>'),
    ]
    trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f"""<section class="plain" id="fnol">
<h2>Our FNOL agent: the same map, a different architecture<span class="vi">FNOL agent của chúng ta: cùng bản đồ khái niệm, khác kiến trúc</span></h2>
<p>The motor-claims FNOL agent does <b>not</b> use Foundry. It is built on your own harness and runs on Azure Container Apps. Seen through the three choices, it is a different combination from the Foundry one above.<span class="vi">FNOL agent xử lý bồi thường xe cơ giới <b>không</b> dùng Foundry. Nó được xây trên khung điều phối (harness) riêng và chạy trên Azure Container Apps. Nhìn qua lăng kính ba quyết định ở trên, đây là một cách kết hợp khác hẳn so với mô hình dùng Foundry.</span></p>
<div class="tbl"><table><thead><tr><th>Choice<span class="vi">Quyết định</span></th><th>Foundry picture<span class="vi">Mô hình Foundry</span></th><th>FNOL agent<span class="vi">FNOL agent</span></th></tr></thead><tbody>
<tr><td><b>1 · Where the agent runs</b><span class="vi"><b>1 · Nơi agent chạy</b></span></td><td>1A prompt agent, 1B hosted agent, or 1C your code elsewhere<span class="vi">1A prompt agent, 1B hosted agent, hoặc 1C mã của bạn chạy nơi khác</span></td><td>Closest to <b>1C</b>: your own code on Container Apps. There is no Agent Service.<span class="vi">Gần nhất với <b>1C</b>: mã của bạn chạy trên Container Apps. Không có Agent Service.</span></td></tr>
<tr><td><b>2 · How it reaches the model</b><span class="vi"><b>2 · Cách gọi tới mô hình</b></span></td><td>2A direct, 2B gateway, 2C connected model<span class="vi">2A trực tiếp, 2B qua gateway, 2C connected model</span></td><td><b>2B</b>: through API Management, the AI gateway.<span class="vi"><b>2B</b>: đi qua API Management đóng vai trò AI gateway.</span></td></tr>
<tr><td><b>3 · Where the model runs</b><span class="vi"><b>3 · Nơi mô hình chạy</b></span></td><td>3A serverless, 3B managed compute, 3C Azure Local, 3D elsewhere<span class="vi">3A serverless, 3B managed compute, 3C Azure Local, 3D nơi khác</span></td><td><b>3D</b>: Groq, outside Azure.<span class="vi"><b>3D</b>: Groq, nằm bên ngoài Azure.</span></td></tr>
</tbody></table></div>
<h3>The architecture, as built<span class="vi">Kiến trúc thực tế đã xây dựng</span></h3>
{fnol_svg()}
<span class="vi note">Chú thích sơ đồ: <b>Policyholder / claims handler</b> (người mua bảo hiểm / nhân viên bồi thường đăng nhập Entra ID trên trình duyệt) → <b>Agent app</b> trên Container Apps (Pydantic AI, chạy quy tắc trước, chỉ gọi mô hình khi cần) gọi <b>Claims system</b> qua MCP kèm token người gọi, ghi trạng thái vào <b>Azure PostgreSQL</b>, và gọi mô hình <b>Groq (gpt-oss-120b)</b> cùng <b>Content Safety (F0)</b> thông qua <b>API Management</b>. Dải hỗ trợ bên dưới: <b>Entra ID</b>, <b>Key Vault</b>, <b>App Configuration</b> (hạn mức chi trả, kill switch), <b>App Insights</b>. Mỗi ứng dụng có managed identity riêng và cảnh báo ngân sách $10.</span>
<p class="note">Source: the repo's Bicep modules, the Azure overlay (config/azure.yaml), the API Management policy and the plan page (last updated 14 Oct 2026). Container images come from GitHub's container registry.<span class="vi">Nguồn: các module Bicep của repo, tệp cấu hình lớp phủ Azure (config/azure.yaml), chính sách API Management và trang kế hoạch (cập nhật 14/10/2026). Container image được kéo từ GitHub Container Registry.</span></p>
<h3>Where the safety checks sit, step by step<span class="vi">Vị trí các bước kiểm tra an toàn, theo từng chặng</span></h3>
<p><b>Going in.</b> The message passes our rules first, and only then the gateway and the model.<span class="vi"><b>Chiều đi vào.</b> Tin nhắn đi qua các quy tắc trong mã của chúng ta trước, rồi mới tới gateway và mô hình.</span></p>
{journey}
<p><b>Coming back.</b> The reply is checked twice before the policyholder sees it.<span class="vi"><b>Chiều trả về.</b> Câu trả lời được kiểm tra hai lần trước khi hiển thị cho người mua bảo hiểm.</span></p>
{back}
<p class="note">W and C are the same markers as in the guardrail pictures above. The reply rules run inline and can block. Other checks run after the turn or as a gate before release.<span class="vi">Ký hiệu W và C trùng với các sơ đồ guardrail phía trên. Quy tắc kiểm tra câu trả lời chạy trực tiếp trên luồng (inline) và có thể chặn. Các bước kiểm tra khác chạy sau lượt hội thoại hoặc đóng vai trò cổng kiểm duyệt trước khi phát hành.</span></p>
<h3>What stands in for each Foundry piece<span class="vi">Thành phần tương ứng thay cho từng mảnh ghép của Foundry</span></h3>
<div class="tbl"><table><thead><tr><th>In Foundry<span class="vi">Trong Foundry</span></th><th>In our FNOL stack<span class="vi">Trong stack FNOL của chúng ta</span></th><th>Note<span class="vi">Ghi chú</span></th></tr></thead><tbody>{trs}</tbody></table></div>
<div class="box"><h4>What this means for AI-103<span class="vi">Ý nghĩa đối với kỳ thi AI-103</span></h4><ul>
<li>The exam tests the <b>Foundry column</b>. Your FNOL stack uses none of it, so the exam is not a review of your own project.<span class="vi">Đề thi kiểm tra <b>cột Foundry</b>. Stack FNOL của bạn không dùng bất kỳ thành phần nào bên cột đó, nên bài thi không phải là bài ôn lại dự án của riêng bạn.</span></li>
<li>The ideas match one to one. Learning the Foundry name for each idea is the exam work.<span class="vi">Các ý tưởng kiến trúc khớp 1-1 với nhau. Việc ôn thi chính là học tên gọi tương ứng trong Foundry cho từng ý tưởng đó.</span></li>
<li>If you ever moved FNOL onto Foundry, the model could become a Foundry deployment, the agent could become a prompt or hosted agent, and Foundry guardrails would apply. Foundry guardrails would not apply to the Groq model while it sits behind the gateway.<span class="vi">Nếu sau này bạn chuyển FNOL lên Foundry, mô hình có thể trở thành một Foundry deployment, agent có thể trở thành prompt agent hoặc hosted agent, và Foundry guardrails sẽ có hiệu lực. Ngược lại, Foundry guardrails sẽ không áp dụng cho mô hình Groq chừng nào nó vẫn nằm phía sau gateway.</span></li>
</ul></div>
</section>
"""


def binding():
    fam = [
        ("OpenAI models sold by Azure",
         "GPT-4.1, GPT-5, o4-mini, GPT-4o and others",
         "<b>Các mô hình OpenAI do Azure trực tiếp phân phối</b> — GPT-4.1, GPT-5, o4-mini, GPT-4o và các mô hình khác",
         'Serverless (3A). Deployment types depend on the model: Global, Data Zone, Standard, Provisioned or Batch.<span class="vi">Serverless (3A). Kiểu triển khai tùy theo từng mô hình: Global, Data Zone, Standard, Provisioned hoặc Batch.</span>',
         'Foundry guardrails and content filtering apply. Billed through Azure meters.<span class="vi">Áp dụng Foundry guardrails và bộ lọc nội dung. Tính phí qua đồng hồ đo của Azure (Azure meters).</span>',
         'The most options. The only family listed here with Data Zone choices outside the US, as far as I found.<span class="vi">Nhiều lựa chọn nhất. Theo tài liệu tra cứu, đây là họ mô hình duy nhất trong bảng này có lựa chọn Data Zone ngoài Hoa Kỳ.</span>'),
        ("Claude (Anthropic)",
         "Opus, Sonnet, Haiku and others",
         "<b>Claude (Anthropic)</b> — Opus, Sonnet, Haiku và các mô hình khác",
         'Serverless (3A) in two versions. <b>Hosted on Azure</b>: Global Standard, and Data Zone Standard (US only). <b>Hosted on Anthropic infrastructure</b>: Global Standard only.<span class="vi">Serverless (3A) gồm hai hình thức. <b>Lưu trữ trên Azure</b>: Global Standard và Data Zone Standard (chỉ tại Hoa Kỳ). <b>Lưu trữ trên hạ tầng Anthropic</b>: chỉ có Global Standard.</span>',
         'Anthropic\'s own safety systems are active. I did not find a statement that Foundry guardrails apply, so check before relying on them. Billed through Azure Marketplace.<span class="vi">Hệ thống an toàn riêng của Anthropic hoạt động mặc định. Chưa thấy tài liệu khẳng định Foundry guardrails có áp dụng hay không, nên hãy kiểm chứng trước khi phụ thuộc vào chúng. Tính phí qua Azure Marketplace.</span>',
         'Needs a paid Azure subscription. Free trial and credit-only subscriptions are not supported. Uses the Messages API. Hosted on Anthropic means data may be processed outside Azure. No EU data zone is listed.<span class="vi">Yêu cầu gói Azure trả phí. Không hỗ trợ tài khoản dùng thử miễn phí hoặc chỉ dùng credit. Dùng Messages API. Khi lưu trữ trên hạ tầng Anthropic, dữ liệu có thể được xử lý ngoài Azure. Chưa liệt kê Data Zone tại EU.</span>'),
        ("gpt-oss-120b (OpenAI open-weight, preview)",
         "The model your FNOL agent uses today, through Groq",
         "<b>gpt-oss-120b (mô hình trọng số mở của OpenAI, preview)</b> — Mô hình mà FNOL agent hiện đang dùng qua Groq",
         'In Foundry as a model sold by Azure (preview, needs a Foundry project) and also on managed compute (3B). You can also run it yourself, for example on Container Apps serverless GPUs.<span class="vi">Có trên Foundry dưới dạng mô hình do Azure phân phối (preview, cần Foundry project) và cũng có trên managed compute (3B). Bạn cũng có thể tự chạy, ví dụ trên Container Apps serverless GPUs.</span>',
         'Foundry guardrails apply on the Foundry deployment. Not on managed compute (no built-in content filtering) and not on Groq.<span class="vi">Foundry guardrails áp dụng cho bản triển khai trên Foundry. Không áp dụng trên managed compute (không có lọc nội dung tích hợp sẵn) và không áp dụng trên Groq.</span>',
         'Same weights in four places. Only the place changes what you get.<span class="vi">Cùng một bộ trọng số ở bốn nơi khác nhau. Chỉ khác nơi chạy đã làm thay đổi toàn bộ tính năng đi kèm.</span>'),
        ("Open-source and partner models",
         "Llama, Mistral, Qwen, NVIDIA Nemotron and others",
         "<b>Mô hình mã nguồn mở và đối tác</b> — Llama, Mistral, Qwen, NVIDIA Nemotron và các mô hình khác",
         'Select partner models are serverless. Open-source models use managed compute (3B). Anything else can sit behind a gateway (3D).<span class="vi">Một số mô hình đối tác chọn lọc hỗ trợ serverless. Mô hình mã nguồn mở dùng managed compute (3B). Các trường hợp còn lại có thể đặt phía sau gateway (3D).</span>',
         'Built-in content filtering is not available on managed compute.<span class="vi">Bộ lọc nội dung tích hợp sẵn không khả dụng trên managed compute.</span>',
         'Managed compute is billed per hour per GPU, with its own GPU quota.<span class="vi">Managed compute tính phí theo giờ trên mỗi GPU và có quota GPU riêng.</span>'),
        ("A model hosted by someone else",
         "Groq or any OpenAI-compatible provider",
         "<b>Mô hình do bên khác vận hành</b> — Groq hoặc bất kỳ nhà cung cấp nào tương thích chuẩn OpenAI",
         'Reached through your gateway (3D). It is a connected model if you use Foundry agents.<span class="vi">Truy cập qua gateway của bạn (3D). Nó được coi là connected model nếu bạn dùng với Foundry agent.</span>',
         'No Foundry guardrails. You own the safety checks.<span class="vi">Không có Foundry guardrails. Bạn tự chịu trách nhiệm kiểm tra an toàn.</span>',
         'This is your dev setup today: API Management in front of Groq.<span class="vi">Đây chính là cấu hình môi trường dev hiện tại của bạn: API Management đặt trước Groq.</span>'),
    ]
    frows = "".join(f"<tr><td><b>{a}</b><br><span class='s'>{b}</span><span class='vi'>{ab_vi}</span></td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, ab_vi, c, d, e in fam)

    perms = [
        ('M1 · Your production target<span class="vi">M1 · Mục tiêu cho môi trường production</span>',
         'APIM, then Foundry Models<span class="vi">APIM, sau đó tới Foundry Models</span>',
         'Microsoft hosts GPT and Claude deployments<span class="vi">Microsoft vận hành các bản triển khai GPT và Claude</span>',
         'Foundry guardrails on the deployment, plus the gateway policy and your own rules<span class="vi">Foundry guardrails trên bản triển khai, cộng chính sách tại gateway và quy tắc riêng của bạn</span>',
         'One door, one identity, one bill. The golden set picks the model per job.<span class="vi">Một cửa vào, một danh tính, một hóa đơn. Bộ dữ liệu chuẩn (golden set) quyết định chọn mô hình nào cho từng tác vụ.</span>'),
        ('M2 · Your dev setup today<span class="vi">M2 · Cấu hình dev hiện tại của bạn</span>',
         'APIM Consumption, then Groq<span class="vi">APIM gói Consumption, sau đó tới Groq</span>',
         'Groq, outside Azure<span class="vi">Groq, bên ngoài Azure</span>',
         'No Foundry guardrails. Content Safety is called from the APIM policy. Your own rules.<span class="vi">Không có Foundry guardrails. Content Safety được gọi từ chính sách APIM. Kết hợp quy tắc riêng của bạn.</span>',
         'Free. The spec says moving to Foundry later is a backend change in APIM, not in code.<span class="vi">Miễn phí. Theo đặc tả, chuyển sang Foundry sau này chỉ là đổi backend trong APIM chứ không phải sửa mã nguồn.</span>'),
        ('M3 · No gateway<span class="vi">M3 · Không dùng gateway</span>',
         'Your agent calls Foundry directly<span class="vi">Agent gọi thẳng tới Foundry</span>',
         'Microsoft hosts the deployment<span class="vi">Microsoft vận hành bản triển khai</span>',
         'Foundry guardrails<span class="vi">Foundry guardrails</span>',
         'Simpler. You lose the shared door, token metrics and failover.<span class="vi">Đơn giản hơn. Bạn đánh đổi cửa vào dùng chung, chỉ số token tập trung và khả năng failover.</span>'),
        ('M4 · Open-source gateway<span class="vi">M4 · Gateway mã nguồn mở</span>',
         'LiteLLM proxy on Container Apps, then any model<span class="vi">LiteLLM proxy trên Container Apps, nối tới mọi mô hình</span>',
         'Wherever the backend is<span class="vi">Tùy nơi backend đang đặt</span>',
         'Your own or the backend\'s<span class="vi">Do bạn tự xây hoặc dựa vào backend</span>',
         'More to run, easier exit. Listed as the open-source option.<span class="vi">Nhiều thành phần phải vận hành hơn, nhưng dễ chuyển đổi nhà cung cấp. Được liệt kê là phương án mã nguồn mở.</span>'),
        ('M5 · Your own GPUs<span class="vi">M5 · Tự vận hành GPU riêng</span>',
         'vLLM on AKS<span class="vi">vLLM trên AKS</span>',
         'You run it<span class="vi">Bạn tự vận hành</span>',
         'Your own<span class="vi">Tự xây dựng</span>',
         'Only when you need your own GPUs. The spec says AKS is for GPUs, mesh or very large scale.<span class="vi">Chỉ dùng khi bạn thực sự cần GPU riêng. Đặc tả nêu rõ AKS dành cho GPU, service mesh hoặc quy mô rất lớn.</span>'),
        ('M6 · Foundry-native<span class="vi">M6 · Thuần Foundry (Foundry-native)</span>',
         'Foundry Agent Service calls Foundry models<span class="vi">Foundry Agent Service gọi các mô hình Foundry</span>',
         'Microsoft hosts the deployment<span class="vi">Microsoft vận hành bản triển khai</span>',
         'Foundry guardrails on agent and model<span class="vi">Foundry guardrails trên cả agent lẫn mô hình</span>',
         'The AI-103 picture. Not your decision A, which keeps the loop in your own code.<span class="vi">Đúng mô hình thi AI-103. Khác với quyết định A của bạn là giữ vòng lặp điều khiển trong mã nguồn riêng.</span>'),
    ]
    prows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in perms)

    cs = [
        ('L1 Context assembly<span class="vi">L1 Tổng hợp ngữ cảnh</span>',
         'Foundry prompt management (thin)<span class="vi">Quản lý prompt trên Foundry (mức mỏng)</span>',
         'Jinja templates, prompts in Git<span class="vi">Template Jinja, lưu prompt trong Git</span>',
         'Ours: own assembler, prompts in Git<span class="vi">Tự xây: bộ lắp ghép riêng, prompt lưu trong Git</span>'),
        ('L2 Model invocation<span class="vi">L2 Gọi mô hình</span>',
         'APIM AI gateway, then Foundry Models<span class="vi">APIM AI gateway, rồi tới Foundry Models</span>',
         'LiteLLM proxy on Container Apps; vLLM on AKS; Pydantic AI model layer<span class="vi">LiteLLM proxy trên Container Apps; vLLM trên AKS; lớp mô hình của Pydantic AI</span>',
         'Azure and open source: APIM to Foundry, called through Pydantic AI<span class="vi">Kết hợp Azure và mã nguồn mở: APIM tới Foundry, gọi qua Pydantic AI</span>'),
        ('L4 Control loop<span class="vi">L4 Vòng lặp điều khiển</span>',
         'Foundry Agent Service; Microsoft Agent Framework<span class="vi">Foundry Agent Service; Microsoft Agent Framework</span>',
         'Own Python loop; Pydantic AI; LangGraph<span class="vi">Vòng lặp Python tự viết; Pydantic AI; LangGraph</span>',
         'Ours: hand-written loop<span class="vi">Tự xây: vòng lặp viết tay</span>'),
        ('L5 State and memory<span class="vi">L5 Trạng thái và bộ nhớ</span>',
         'Azure Database for PostgreSQL; Cosmos DB<span class="vi">Azure Database for PostgreSQL; Cosmos DB</span>',
         'PostgreSQL or Redis containers<span class="vi">Container PostgreSQL hoặc Redis</span>',
         'Azure: PostgreSQL<span class="vi">Azure: PostgreSQL</span>'),
        ('L18 Knowledge and retrieval<span class="vi">L18 Tri thức và truy xuất (RAG)</span>',
         'Azure AI Search<span class="vi">Azure AI Search</span>',
         'pgvector; Qdrant on Container Apps<span class="vi">pgvector; Qdrant trên Container Apps</span>',
         'Open source: pgvector on PostgreSQL<span class="vi">Mã nguồn mở: pgvector trên PostgreSQL</span>'),
        ('L3 Tools<span class="vi">L3 Công cụ (Tools)</span>',
         'MCP servers on Container Apps behind APIM; Foundry tools<span class="vi">Máy chủ MCP trên Container Apps sau APIM; Foundry tools</span>',
         'MCP Python SDK or FastMCP servers<span class="vi">MCP Python SDK hoặc máy chủ FastMCP</span>',
         'Ours: dedicated MCP servers behind APIM<span class="vi">Tự xây: các máy chủ MCP chuyên biệt đặt sau APIM</span>'),
        ('L14 Human approval<span class="vi">L14 Phê duyệt từ con người</span>',
         'Durable Task Scheduler; Logic Apps with Teams cards<span class="vi">Durable Task Scheduler; Logic Apps với thẻ Teams</span>',
         'DBOS; Temporal on AKS or Temporal Cloud<span class="vi">DBOS; Temporal trên AKS hoặc Temporal Cloud</span>',
         'Open source: DBOS, plus Teams cards<span class="vi">Mã nguồn mở: DBOS kết hợp thẻ Teams</span>'),
        ('L7 Policy and safety<span class="vi">L7 Chính sách và an toàn</span>',
         'Content Safety (Prompt Shields, groundedness); AI Language PII<span class="vi">Content Safety (Prompt Shields, kiểm tra căn cứ groundedness); AI Language PII</span>',
         'Presidio; OPA; NeMo Guardrails; Llama Guard<span class="vi">Presidio; OPA; NeMo Guardrails; Llama Guard</span>',
         'Ours: positioned rules, plus Azure detectors<span class="vi">Tự xây: quy tắc đặt theo vị trí, kết hợp bộ phát hiện của Azure</span>'),
        ('L16 Identity and secrets<span class="vi">L16 Danh tính và bí mật</span>',
         'Entra ID, External ID, managed identity, Key Vault<span class="vi">Entra ID, External ID, managed identity, Key Vault</span>',
         'Keycloak; HashiCorp Vault<span class="vi">Keycloak; HashiCorp Vault</span>',
         'Azure: Entra, managed identity, Key Vault<span class="vi">Azure: Entra, managed identity, Key Vault</span>'),
        ('L11 Observability<span class="vi">L11 Khả năng quan sát (Observability)</span>',
         'Application Insights; Managed Prometheus and Grafana; Foundry tracing<span class="vi">Application Insights; Managed Prometheus và Grafana; Foundry tracing</span>',
         'OpenTelemetry Collector; Langfuse; Prometheus; Grafana; Jaeger<span class="vi">OpenTelemetry Collector; Langfuse; Prometheus; Grafana; Jaeger</span>',
         'Azure: managed stack, fed by OpenTelemetry<span class="vi">Azure: stack được quản lý, nhận dữ liệu qua OpenTelemetry</span>'),
        ('L12 Evaluation<span class="vi">L12 Đánh giá (Evaluation)</span>',
         'Foundry evaluation; azure-ai-evaluation; AI Red Teaming Agent<span class="vi">Foundry evaluation; azure-ai-evaluation; AI Red Teaming Agent</span>',
         'AgentTwin; pytest; DeepEval; promptfoo; PyRIT; Inspect<span class="vi">AgentTwin; pytest; DeepEval; promptfoo; PyRIT; Inspect</span>',
         'Open source: AgentTwin and pytest, plus Azure judges<span class="vi">Mã nguồn mở: AgentTwin và pytest, kết hợp mô hình chấm điểm của Azure</span>'),
        ('L15 Release and config<span class="vi">L15 Phát hành và cấu hình</span>',
         'App Configuration; Container Apps revisions; Container Registry; Bicep<span class="vi">App Configuration; các bản revision của Container Apps; Container Registry; Bicep</span>',
         'OpenFeature with flagd; Unleash; Terraform; Argo CD<span class="vi">OpenFeature với flagd; Unleash; Terraform; Argo CD</span>',
         'Azure: App Configuration and revisions<span class="vi">Azure: App Configuration và revisions</span>'),
        ('Hosting<span class="vi">Hạ tầng chạy ứng dụng</span>',
         'Azure Container Apps; AKS<span class="vi">Azure Container Apps; AKS</span>',
         'Docker Compose (local only)<span class="vi">Docker Compose (chỉ chạy cục bộ)</span>',
         'Azure: Container Apps<span class="vi">Azure: Container Apps</span>'),
    ]
    crows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in cs)

    stacks = [
        ('<b>S1 · Your decided stack</b><span class="vi"><b>S1 · Stack đã chốt của bạn</b></span>',
         'Own loop on Container Apps<span class="vi">Vòng lặp tự viết trên Container Apps</span>',
         'APIM to Foundry Models (GPT and Claude)<span class="vi">APIM nối tới Foundry Models (GPT và Claude)</span>',
         'PostgreSQL, with pgvector<span class="vi">PostgreSQL cùng pgvector</span>',
         'DBOS on PostgreSQL<span class="vi">DBOS trên PostgreSQL</span>',
         'Entra, managed identity, Key Vault<span class="vi">Entra, managed identity, Key Vault</span>',
         'Application Insights, with Prometheus and Grafana<span class="vi">Application Insights cùng Prometheus và Grafana</span>'),
        ('<b>S2 · Your free-tier dev stack (built)</b><span class="vi"><b>S2 · Stack dev miễn phí (đã dựng)</b></span>',
         'Own loop on Container Apps<span class="vi">Vòng lặp tự viết trên Container Apps</span>',
         'APIM Consumption to Groq<span class="vi">APIM Consumption nối tới Groq</span>',
         'PostgreSQL B1ms, with pgvector<span class="vi">PostgreSQL B1ms cùng pgvector</span>',
         'DBOS on PostgreSQL<span class="vi">DBOS trên PostgreSQL</span>',
         'Entra, managed identity, Key Vault<span class="vi">Entra, managed identity, Key Vault</span>',
         'Application Insights only<span class="vi">Chỉ dùng Application Insights</span>'),
        ('<b>S3 · Foundry-native</b><span class="vi"><b>S3 · Thuần Foundry</b></span>',
         'Foundry Agent Service or Microsoft Agent Framework<span class="vi">Foundry Agent Service hoặc Microsoft Agent Framework</span>',
         'Foundry Models, direct or through APIM<span class="vi">Foundry Models, gọi trực tiếp hoặc qua APIM</span>',
         'Cosmos DB or PostgreSQL, with AI Search<span class="vi">Cosmos DB hoặc PostgreSQL cùng AI Search</span>',
         'Durable Task Scheduler or Logic Apps with Teams cards<span class="vi">Durable Task Scheduler hoặc Logic Apps cùng thẻ Teams</span>',
         'Entra, managed identity, Key Vault<span class="vi">Entra, managed identity, Key Vault</span>',
         'Foundry tracing, plus Application Insights<span class="vi">Foundry tracing cộng Application Insights</span>'),
        ('<b>S4 · Mostly open source on Azure</b><span class="vi"><b>S4 · Chủ yếu mã nguồn mở trên Azure</b></span>',
         'Own loop or LangGraph<span class="vi">Vòng lặp tự viết hoặc LangGraph</span>',
         'LiteLLM proxy, vLLM on AKS<span class="vi">LiteLLM proxy, vLLM trên AKS</span>',
         'PostgreSQL, Qdrant<span class="vi">PostgreSQL, Qdrant</span>',
         'Temporal<span class="vi">Temporal</span>',
         'Keycloak, HashiCorp Vault<span class="vi">Keycloak, HashiCorp Vault</span>',
         'OpenTelemetry Collector, Langfuse, Prometheus, Grafana<span class="vi">OpenTelemetry Collector, Langfuse, Prometheus, Grafana</span>'),
    ]
    srows = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in stacks)

    return f"""<section class="plain" id="binding">
<h2>Our binding spec: the Azure options, and does the model change them?<span class="vi">Đặc tả ánh xạ dịch vụ (binding spec): các lựa chọn trên Azure và liệu đổi mô hình có làm thay đổi kiến trúc?</span></h2>
<p>Your Azure binding profile (<span class="k">stacks/azure.yaml</span>) names one adapter for each concern, such as <span class="k">model: apim-ai-gateway</span> or <span class="k">state: azure-postgresql-flexible</span>. The binding cheat sheet in the Azure deck lists the options for each. The rule for choosing, from the onboarding slide: bind each port in order, <b>the same engine managed, then an Azure service, then open source on Azure, then your own code</b>.<span class="vi">Hồ sơ ánh xạ Azure của bạn (<span class="k">stacks/azure.yaml</span>) chỉ định một adapter cho mỗi hạng mục, chẳng hạn <span class="k">model: apim-ai-gateway</span> hoặc <span class="k">state: azure-postgresql-flexible</span>. Bảng tóm tắt ánh xạ trong bộ slide Azure liệt kê các phương án cho từng hạng mục. Quy tắc ưu tiên lựa chọn từ slide onboarding là: ánh xạ từng port theo thứ tự <b>cùng engine dạng managed service, rồi đến dịch vụ Azure tương đương, rồi đến mã nguồn mở chạy trên Azure, cuối cùng mới tự viết mã</b>.</span></p>

<h3>Does the architecture depend on which model you use?<span class="vi">Kiến trúc có phụ thuộc vào việc bạn dùng mô hình nào không?</span></h3>
<p><b>Mostly no.</b> The loop, state, identity, tools, approvals, tracing and release stay the same. Your spec keeps the model behind one gateway and one port, so changing the model is a backend change. It does change <b>four things</b>:<span class="vi"><b>Phần lớn là không.</b> Vòng lặp điều khiển, trạng thái, danh tính, công cụ, quy trình phê duyệt, tracing và phát hành đều giữ nguyên. Đặc tả của bạn đặt mô hình phía sau một gateway và một port duy nhất, nên đổi mô hình chỉ là thay đổi ở backend. Tuy nhiên việc đổi mô hình sẽ làm thay đổi <b>bốn điểm</b>:</span></p>
<ol>
<li><b>Where and how the model can run.</b> Which deployment types exist, and whether it is serverless, on managed compute, or outside Azure.<span class="vi"><b>Nơi và cách mô hình có thể chạy.</b> Những kiểu triển khai nào được hỗ trợ, và mô hình chạy dạng serverless, trên managed compute, hay bên ngoài Azure.</span></li>
<li><b>Where data is processed.</b> This is the data residency question.<span class="vi"><b>Nơi dữ liệu được xử lý.</b> Đây là vấn đề cư trú dữ liệu (data residency).</span></li>
<li><b>Whether Foundry guardrails apply.</b> They do for Foundry deployments, and not on managed compute or behind a gateway to an outside provider.<span class="vi"><b>Foundry guardrails có áp dụng hay không.</b> Có áp dụng cho bản triển khai trong Foundry, nhưng không áp dụng trên managed compute hoặc khi đi qua gateway tới nhà cung cấp bên ngoài.</span></li>
<li><b>Billing and rules of access.</b> Azure meters or Azure Marketplace, and whether a free trial works.<span class="vi"><b>Cách tính phí và điều kiện truy cập.</b> Tính qua Azure meters hay Azure Marketplace, và tài khoản dùng thử miễn phí có dùng được không.</span></li>
</ol>
<p>A fifth difference, the API shape (Claude uses the Messages API), is hidden by your model port.<span class="vi">Điểm khác biệt thứ năm — định dạng API (Claude dùng Messages API) — đã được che giấu bởi lớp model port của bạn.</span></p>
<div class="tbl"><table><thead><tr><th>Model family<span class="vi">Họ mô hình</span></th><th>How it runs in Azure<span class="vi">Cách chạy trên Azure</span></th><th>Guardrails and billing<span class="vi">Guardrails và tính phí</span></th><th>Watch out<span class="vi">Lưu ý</span></th></tr></thead><tbody>{frows}</tbody></table></div>
<div class="box trapbox"><h4>For the FNOL agent<span class="vi">Áp dụng cho FNOL agent</span></h4><ul>
<li>You are on an Azure free trial, and Claude on Foundry needs a paid subscription. That is one reason Groq is the dev choice.<span class="vi">Bạn đang dùng tài khoản Azure dùng thử miễn phí, trong khi Claude trên Foundry yêu cầu gói trả phí. Đó là một lý do chọn Groq cho môi trường dev.</span></li>
<li>If a client needs processing inside the EU, check the deployment type per model. The Claude entries list a US data zone only.<span class="vi">Nếu khách hàng yêu cầu xử lý dữ liệu trong lãnh thổ EU, hãy kiểm tra deployment type của từng mô hình. Các mục Claude hiện chỉ liệt kê Data Zone tại Hoa Kỳ.</span></li>
<li>Your spec says the golden set picks the model per job, so this table is a check on what each choice allows, not a fixed choice.<span class="vi">Đặc tả nêu rằng bộ dữ liệu chuẩn (golden set) sẽ chọn mô hình phù hợp cho từng tác vụ, vì vậy bảng này dùng để kiểm tra giới hạn của mỗi phương án chứ không cố định một mô hình duy nhất.</span></li>
</ul></div>

<h3>The permutations of your model binding<span class="vi">Các phương án tổ hợp cho lớp kết nối mô hình (model binding)</span></h3>
<div class="tbl"><table><thead><tr><th>Option<span class="vi">Phương án</span></th><th>Path<span class="vi">Đường đi</span></th><th>Who runs the model<span class="vi">Ai vận hành mô hình</span></th><th>Safety checks available<span class="vi">Kiểm tra an toàn khả dụng</span></th><th>Why choose it<span class="vi">Lý do chọn</span></th></tr></thead><tbody>{prows}</tbody></table></div>

<h3>The options for every concern<span class="vi">Các lựa chọn cho từng hạng mục kỹ thuật</span></h3>
<p class="note">From the binding cheat sheet in the Azure deck (slide 42). "Our pick" is the decision recorded there.<span class="vi">Trích từ bảng tóm tắt ánh xạ trong bộ slide kiến trúc Azure (slide 42). Cột "Our pick" là lựa chọn đã được ghi nhận tại đó.</span></p>
<div class="tbl"><table><thead><tr><th>Concern<span class="vi">Hạng mục</span></th><th>Azure managed service<span class="vi">Dịch vụ quản lý của Azure</span></th><th>Open source, run on Azure<span class="vi">Mã nguồn mở, chạy trên Azure</span></th><th>Our pick<span class="vi">Lựa chọn của chúng ta</span></th></tr></thead><tbody>{crows}</tbody></table></div>

<h3>The combinations that make sense<span class="vi">Các bộ stack kết hợp hợp lý</span></h3>
<div class="tbl"><table><thead><tr><th>Stack<span class="vi">Bộ stack</span></th><th>Loop<span class="vi">Vòng lặp</span></th><th>Model path<span class="vi">Đường gọi mô hình</span></th><th>State and knowledge<span class="vi">Trạng thái và tri thức</span></th><th>Approvals<span class="vi">Phê duyệt</span></th><th>Identity<span class="vi">Danh tính</span></th><th>Telemetry<span class="vi">Giám sát (Telemetry)</span></th></tr></thead><tbody>{srows}</tbody></table></div>
<p class="note">Sources: your binding profile (stacks/azure.yaml), the binding cheat sheet in the Azure architecture deck, and Microsoft Learn on <a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models" target="_blank" rel="noopener">Claude models in Foundry</a>, <a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison" target="_blank" rel="noopener">hosting options for Claude</a>, <a href="https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure" target="_blank" rel="noopener">models sold by Azure</a> and <a href="https://learn.microsoft.com/azure/foundry/concepts/deployments-overview" target="_blank" rel="noopener">deployment options</a>, checked 6 Dec 2026.<span class="vi">Nguồn: hồ sơ ánh xạ của bạn (stacks/azure.yaml), bảng tóm tắt trong bộ slide kiến trúc Azure và các tài liệu Microsoft Learn gắn liên kết ở trên, đối chiếu ngày 6/12/2026.</span></p>
</section>
"""


def start_here():
    toc = [
        ('See how one request flows<span class="vi">Xem luồng đi của một yêu cầu</span>',
         "#pictures", "Pictures 1 and 2", "Hình 1 và 2"),
        ('Know where an AI gateway sits<span class="vi">Hiểu vị trí của AI gateway</span>',
         "#gateway-sits", "Is Foundry a gateway, and when to add one", "Foundry có phải gateway không, và khi nào cần thêm gateway"),
        ('Know where safety checks sit and how to set them up<span class="vi">Biết các điểm kiểm tra an toàn nằm ở đâu và cách thiết lập</span>',
         "#where-guardrails", "Pictures 4 to 7 and the table", "Hình 4 đến 7 và bảng cấu hình"),
        ('Choose how to build, run and host<span class="vi">Chọn cách xây dựng, vận hành và lưu trữ</span>',
         "#choices", "Three separate choices", "Ba quyết định tách biệt"),
        ('See how our FNOL agent differs<span class="vi">Xem FNOL agent của chúng ta khác ở điểm nào</span>',
         "#fnol", "Its architecture, step by step", "Kiến trúc từng bước của FNOL"),
        ('See the Azure options in our binding spec<span class="vi">Xem các lựa chọn Azure trong đặc tả ánh xạ (binding spec)</span>',
         "#binding", "And what changes with Claude or OpenAI", "Và điều gì thay đổi khi chọn Claude hay OpenAI"),
        ('Look up a word<span class="vi">Tra cứu thuật ngữ</span>',
         "#glossary", "Plain-word glossary", "Bảng thuật ngữ dễ hiểu"),
    ]
    trows = "".join(f'<tr><td>{a}</td><td><a href="{h}">{b_en}</a><span class="vi"><a href="{h}">{b_vi}</a></span></td></tr>' for a, h, b_en, b_vi in toc)

    faq = [
        ('Does the user\'s call go through the AI gateway first?<span class="vi">Yêu cầu của người dùng có đi qua AI gateway trước không?</span>',
         "No. The user's request goes straight to the Foundry project endpoint. An AI gateway sits between the agent (or app) and the models and tools it calls. It is optional.",
         "Không. Yêu cầu của người dùng đi thẳng tới endpoint của Foundry project. AI gateway nằm giữa agent (hoặc ứng dụng) với các mô hình và công cụ mà nó gọi tới. Thành phần này không bắt buộc.",
         "#gateway-sits"),
        ('Is Foundry a gateway, or a platform that hosts models?<span class="vi">Foundry là một gateway hay là nền tảng lưu trữ mô hình?</span>',
         "A platform. Foundry hosts model deployments, runs agents, and has built-in controls. A gateway is a separate, optional service in front of models and tools.",
         "Là một nền tảng (platform). Foundry lưu trữ các bản triển khai mô hình, chạy agent và có sẵn các cơ chế kiểm soát tích hợp. Gateway là một dịch vụ tách biệt, không bắt buộc, đặt phía trước mô hình và công cụ.",
         "#gateway-sits"),
        ('Do we always use an AI gateway?<span class="vi">Chúng ta có luôn phải dùng AI gateway không?</span>',
         "No. Microsoft says Foundry's own controls are enough for many single-team workloads. Add a gateway when many apps, teams or providers need shared limits, routing or logs.",
         "Không. Microsoft nêu rõ các cơ chế kiểm soát sẵn có của Foundry là đủ cho nhiều workload của một nhóm độc lập. Chỉ thêm gateway khi nhiều ứng dụng, nhóm hoặc nhà cung cấp cần giới hạn, định tuyến hoặc nhật ký dùng chung.",
         "#gateway-sits"),
        ('Which AI gateways exist in Azure?<span class="vi">Azure hiện có những AI gateway nào?</span>',
         "Azure AI Gateway (a newer, separate resource type) and Azure API Management with its AI features. Foundry can also connect to a supported non-Azure gateway.",
         "Azure AI Gateway (loại tài nguyên mới và tách biệt) và Azure API Management với các tính năng AI gateway. Foundry cũng có thể kết nối tới một gateway ngoài Azure được hỗ trợ.",
         "#gateway-sits"),
        ('What is a Foundry guardrail?<span class="vi">Foundry guardrail là gì?</span>',
         "A named group of safety checks that Foundry runs on a model or an agent. Each check names a risk, where to look, and what to do. Azure provides the detectors. You choose and assign them.",
         "Là một nhóm đặt tên gồm các bước kiểm tra an toàn do Foundry chạy trên mô hình hoặc agent. Mỗi bước kiểm tra chỉ định một rủi ro, vị trí kiểm tra và hành động xử lý. Azure cung cấp sẵn bộ phát hiện; bạn chỉ chọn và gán chúng.",
         "#where-guardrails"),
        ('Do we have to build guardrails or evaluators?<span class="vi">Chúng ta có phải tự lập trình guardrails hay evaluators không?</span>',
         "No. Azure provides built-in guardrail detectors and a catalogue of built-in evaluators. You pick them and give them data. Custom ones are optional.",
         "Không. Azure cung cấp sẵn các bộ phát hiện guardrail tích hợp và danh mục các evaluator tích hợp sẵn. Bạn chỉ cần chọn và cấp dữ liệu cho chúng. Việc tự xây bản tùy chỉnh là không bắt buộc.",
         "#where-guardrails"),
        ('What does \'the model has no custom guardrail\' mean?<span class="vi">Câu "mô hình không có guardrail tùy chỉnh" nghĩa là gì?</span>',
         "Every model deployment already has a guardrail. If you have not assigned your own, it uses Microsoft's default, Microsoft.DefaultV2.",
         "Mọi bản triển khai mô hình đều đã có sẵn một guardrail. Nếu bạn chưa gán guardrail riêng, nó sẽ dùng mặc định của Microsoft là Microsoft.DefaultV2.",
         "#where-guardrails"),
        ('Is a gateway\'s safety policy the same as a Foundry guardrail?<span class="vi">Chính sách an toàn của gateway có giống Foundry guardrail không?</span>',
         "No. They are different places. The gateway policy runs on the model call. The Foundry guardrail runs inside Foundry on a model or an agent. They can be used together.",
         "Không. Chúng nằm ở hai vị trí khác nhau. Chính sách của gateway chạy trên lượt gọi tới mô hình. Foundry guardrail chạy bên trong Foundry trên mô hình hoặc agent. Có thể dùng kết hợp cả hai.",
         "#where-guardrails"),
        ('Do Foundry guardrails apply to every model?<span class="vi">Foundry guardrails có áp dụng cho mọi mô hình không?</span>',
         "No. They apply to Foundry deployments. They do not apply to models on managed compute, or to models reached through a gateway as a connected model.",
         "Không. Chúng áp dụng cho các bản triển khai trên Foundry. Không áp dụng cho mô hình chạy trên managed compute, hoặc mô hình truy cập qua gateway dưới dạng connected model.",
         "#binding"),
        ('Is there one way to build and run an agent?<span class="vi">Có phải chỉ có một cách duy nhất để xây và chạy agent không?</span>',
         "No. There are three separate choices: where the agent runs, how it reaches the model, and where the model runs. Each has a few options and they combine.",
         "Không. Có ba quyết định tách biệt: nơi agent chạy, cách agent gọi tới mô hình, và nơi mô hình chạy. Mỗi quyết định có nhiều phương án và có thể kết hợp với nhau.",
         "#choices"),
        ('Who runs the machine the model runs on?<span class="vi">Ai là người vận hành máy chủ chạy mô hình?</span>',
         "For serverless deployments and managed compute, Microsoft does. For Foundry Local on Azure Local, or a model you host yourself, you do.",
         "Với triển khai serverless và managed compute thì là Microsoft. Với Foundry Local trên Azure Local, hoặc mô hình bạn tự host, thì chính bạn vận hành.",
         "#choices"),
        ('Does the architecture depend on which model we use, such as Claude or OpenAI?<span class="vi">Kiến trúc có phụ thuộc vào việc ta dùng mô hình nào (như Claude hay OpenAI) không?</span>',
         "Mostly no. Four things change: where and how the model can run, where data is processed, whether Foundry guardrails apply, and billing. Claude on Foundry also needs a paid Azure subscription.",
         "Phần lớn là không. Chỉ bốn điểm thay đổi: nơi và cách mô hình chạy, nơi dữ liệu được xử lý, Foundry guardrails có áp dụng hay không, và cách tính phí. Ngoài ra Claude trên Foundry yêu cầu gói Azure trả phí.",
         "#binding"),
        ('Is our FNOL agent built on Foundry?<span class="vi">FNOL agent của chúng ta có được xây trên Foundry không?</span>',
         "No. It runs your own harness on Container Apps, calls Groq through API Management, and uses your own claims system. The Foundry pieces map one to one, but your stack does not use them.",
         "Không. Nó chạy khung điều phối (harness) riêng trên Container Apps, gọi Groq qua API Management và dùng hệ thống bồi thường riêng. Các thành phần Foundry ánh xạ 1-1 về mặt khái niệm, nhưng stack của bạn không dùng chúng.",
         "#fnol"),
        ('What does AI-103 test?<span class="vi">Kỳ thi AI-103 kiểm tra những gì?</span>',
         "The Foundry side: resources and projects, deployment types, Agent Service, guardrails, evaluation, roles and networking. Your FNOL stack and gateways are background knowledge.",
         "Phần Foundry: tài nguyên và project, các kiểu triển khai (deployment types), Agent Service, guardrails, đánh giá (evaluation), phân quyền (roles) và kết nối mạng. Stack FNOL và gateway chỉ là kiến thức nền.",
         "#binding"),
    ]
    frows = "".join(f'<tr><td><b>{q}</b></td><td>{a_en} <a href="{h}">Details</a><span class="vi">{a_vi} <a href="{h}">Chi tiết</a></span></td></tr>' for q, a_en, a_vi, h in faq)

    gloss = [
        ('Foundry<span class="vi">Microsoft Foundry</span>',
         'Microsoft\'s managed platform for building, running and governing AI apps and agents.<span class="vi">Nền tảng được quản lý của Microsoft để xây dựng, vận hành và quản trị các ứng dụng AI cùng agent.</span>'),
        ('Foundry resource and project<span class="vi">Tài nguyên Foundry và project</span>',
         'The resource is the main Azure object. A project inside it is a workspace for one app or team, with its own endpoint.<span class="vi">Resource là đối tượng Azure chính. Project bên trong nó là không gian làm việc cho một ứng dụng hoặc một nhóm, có endpoint riêng.</span>'),
        ('Agent<span class="vi">Agent (tác nhân AI)</span>',
         'A model, instructions and tools that can reason over a request and take actions.<span class="vi">Sự kết hợp của mô hình, chỉ dẫn và công cụ giúp suy luận trên yêu cầu và thực thi hành động.</span>'),
        ('Agent Service<span class="vi">Foundry Agent Service</span>',
         'The Foundry service that runs agents and keeps their conversations, versions and traces.<span class="vi">Dịch vụ của Foundry chuyên vận hành agent và lưu trữ hội thoại, phiên bản cùng trace của chúng.</span>'),
        ('Prompt agent<span class="vi">Prompt agent</span>',
         'An agent you define by configuration. Foundry runs it. No code to host.<span class="vi">Agent được định nghĩa bằng cấu hình. Foundry vận hành nó; không cần tự host mã nguồn.</span>'),
        ('Hosted agent<span class="vi">Hosted agent</span>',
         'An agent whose code you write and package as a container. Foundry runs the container.<span class="vi">Agent mà bạn tự viết mã và đóng gói thành container. Foundry đảm nhận chạy container đó.</span>'),
        ('Responses API<span class="vi">Responses API</span>',
         'The API your code calls to use a Foundry model or agent directly.<span class="vi">API mà mã nguồn của bạn gọi để sử dụng trực tiếp một mô hình hoặc agent trên Foundry.</span>'),
        ('Model deployment<span class="vi">Bản triển khai mô hình (Model deployment)</span>',
         'A model made available at an endpoint, with a deployment type, quota and guardrail.<span class="vi">Một mô hình được xuất bản tại một endpoint, đi kèm deployment type, quota và guardrail.</span>'),
        ('Deployment type<span class="vi">Kiểu triển khai (Deployment type)</span>',
         'Sets where data is processed and how you pay: Global, Data Zone, Standard, Provisioned or Batch.<span class="vi">Quy định nơi xử lý dữ liệu và cách tính phí: Global, Data Zone, Standard, Provisioned hoặc Batch.</span>'),
        ('Serverless API<span class="vi">Serverless API</span>',
         'Models Microsoft hosts for you. You pay per token, or for reserved capacity.<span class="vi">Các mô hình Microsoft vận hành thay bạn. Bạn trả phí theo token hoặc theo dung lượng đặt trước.</span>'),
        ('Managed compute<span class="vi">Managed compute</span>',
         'Open-source or custom models on GPUs Foundry manages for you. Billed per hour per GPU.<span class="vi">Mô hình mã nguồn mở hoặc tùy chỉnh chạy trên GPU do Foundry quản lý giúp bạn. Tính phí theo giờ trên mỗi GPU.</span>'),
        ('Guardrail<span class="vi">Guardrail (hàng rào bảo vệ)</span>',
         'A named group of safety controls you assign to a model or an agent.<span class="vi">Một nhóm các bộ kiểm soát an toàn được đặt tên mà bạn gán cho mô hình hoặc agent.</span>'),
        ('Control, risk and intervention point<span class="vi">Control, rủi ro và điểm can thiệp</span>',
         'A control names a risk to detect, a place to look (user input, tool call, tool response, output) and an action.<span class="vi">Một control xác định loại rủi ro cần phát hiện, vị trí kiểm tra (đầu vào người dùng, gọi công cụ, phản hồi công cụ, đầu ra) và hành động xử lý.</span>'),
        ('Evaluator<span class="vi">Evaluator (bộ đánh giá)</span>',
         'A test that gives an AI answer a score or a pass or fail. It does not block.<span class="vi">Phép kiểm thử chấm điểm hoặc đánh giá đạt/không đạt cho câu trả lời AI. Nó không chặn lưu lượng.</span>'),
        ('AI gateway<span class="vi">AI gateway</span>',
         'An optional service in front of models and tools. It applies shared limits, routing, safety policy and logging.<span class="vi">Dịch vụ không bắt buộc đặt phía trước mô hình và công cụ. Áp dụng giới hạn, định tuyến, chính sách an toàn và ghi log dùng chung.</span>'),
        ('API Management<span class="vi">Azure API Management (APIM)</span>',
         'Azure\'s API management service, with AI gateway features.<span class="vi">Dịch vụ quản lý API của Azure, có tích hợp các tính năng AI gateway.</span>'),
        ('Connected model<span class="vi">Connected model (mô hình kết nối ngoài)</span>',
         'A model reached through a gateway, used by a Foundry agent.<span class="vi">Mô hình được truy cập qua gateway và được sử dụng bởi một Foundry agent.</span>'),
        ('MCP<span class="vi">MCP (Model Context Protocol)</span>',
         'Model Context Protocol. A standard way for an agent to call tools.<span class="vi">Giao thức chuẩn giúp agent gọi các công cụ bên ngoài một cách thống nhất.</span>'),
        ('Entra ID and managed identity<span class="vi">Entra ID và managed identity</span>',
         'Microsoft\'s sign-in service, and an identity Azure gives an app so it needs no stored password.<span class="vi">Dịch vụ đăng nhập của Microsoft, cùng loại danh tính Azure cấp cho ứng dụng để không cần lưu mật khẩu.</span>'),
        ('Token and key<span class="vi">Token và API key</span>',
         'A token is temporary proof of identity that respects roles. A key is a secret string that gives full access.<span class="vi">Token là bằng chứng danh tính tạm thời tuân thủ phân quyền (RBAC). Key là chuỗi bí mật cấp quyền truy cập toàn phần.</span>'),
        ('Binding<span class="vi">Ánh xạ dịch vụ (Binding)</span>',
         'In your harness, the choice of which service fills each concern, such as model, state or identity.<span class="vi">Trong harness của bạn, là quyết định chọn dịch vụ nào đảm nhiệm từng hạng mục như mô hình, trạng thái hay danh tính.</span>'),
    ]
    grows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in gloss)

    return f"""<section class="plain" id="start">
<h2>Start here: the five-minute version<span class="vi">Bắt đầu từ đây: bản tóm tắt 5 phút</span></h2>
<ol>
<li><b>Foundry is a managed platform.</b> It hosts models and runs agents. It is not mainly a gateway.<span class="vi"><b>Foundry là một nền tảng được quản lý.</b> Nó lưu trữ mô hình và vận hành agent, không chủ yếu đóng vai trò gateway.</span></li>
<li><b>An agent</b> is instructions, a model and tools. Foundry can run it for you, run your code, or you can run it yourself.<span class="vi"><b>Một agent</b> gồm chỉ dẫn, mô hình và công cụ. Foundry có thể chạy nó thay bạn, chạy mã nguồn của bạn, hoặc bạn tự chạy hoàn toàn.</span></li>
<li><b>The user's request goes straight to the agent.</b> An optional AI gateway sits in front of the models and tools the agent calls.<span class="vi"><b>Yêu cầu của người dùng đi thẳng tới agent.</b> AI gateway (không bắt buộc) nằm phía trước các mô hình và công cụ mà agent gọi tới.</span></li>
<li><b>A guardrail checks content</b> on a model or an agent. It is separate from roles, quotas and the gateway. Azure provides the detectors.<span class="vi"><b>Guardrail kiểm tra nội dung</b> trên mô hình hoặc agent. Nó tách biệt với phân quyền (roles), quota và gateway. Azure cung cấp sẵn các bộ phát hiện.</span></li>
<li><b>Three choices are separate:</b> where the agent runs, how it reaches the model, and where the model runs. Learn them one at a time.<span class="vi"><b>Ba quyết định tách biệt:</b> nơi agent chạy, cách agent gọi tới mô hình, và nơi mô hình chạy. Hãy học từng quyết định một.</span></li>
<li><b>Your FNOL agent uses a different combination:</b> your own code on Container Apps, through API Management, to a model on Groq. Foundry's agent service and guardrails do not apply to it.<span class="vi"><b>FNOL agent của bạn dùng một cách kết hợp khác:</b> mã của bạn chạy trên Container Apps, đi qua API Management, tới mô hình trên Groq. Agent Service và guardrails của Foundry không áp dụng cho nó.</span></li>
</ol>
<h3>Where to go next<span class="vi">Đọc tiếp phần nào</span></h3>
<div class="tbl"><table><thead><tr><th>If you want to…<span class="vi">Nếu bạn muốn…</span></th><th>Go to<span class="vi">Đi tới</span></th></tr></thead><tbody>{trows}</tbody></table></div>
</section>

<section class="plain" id="confusions">
<h2>Confusions cleared<span class="vi">Giải tỏa những điểm hay nhầm lẫn</span></h2>
<p>Every question that came up while building this page, with a short answer and a link to the detail.<span class="vi">Mọi câu hỏi nảy sinh khi biên soạn trang này, kèm câu trả lời ngắn gọn và liên kết tới phần giải thích chi tiết.</span></p>
<div class="tbl"><table><thead><tr><th>The question<span class="vi">Câu hỏi</span></th><th>The answer<span class="vi">Câu trả lời</span></th></tr></thead><tbody>{frows}</tbody></table></div>
</section>

<section class="plain" id="glossary">
<h2>Glossary<span class="vi">Bảng thuật ngữ</span></h2>
<div class="tbl"><table><thead><tr><th>Word<span class="vi">Thuật ngữ</span></th><th>In plain words<span class="vi">Giải thích dễ hiểu</span></th></tr></thead><tbody>{grows}</tbody></table></div>
</section>
"""


def _reorder(html):
    import re as _re
    parts = _re.split(r'(?=<section class="plain)', html)
    head, secs = parts[0], parts[1:]
    order = ["Start here", "Confusions cleared", "Glossary", "Pictures, one idea", "Is Foundry a gateway",
             "Do you always go", "The AI gateways in Azure", "What a Foundry guardrail is", "Where each guardrail sits",
             "An important catch", "Three separate choices", "Our FNOL agent", "Our binding spec", "What this means for AI-103"]
    def key(sec):
        m = _re.search(r"<h2[^>]*>(.*?)</h2>", sec, _re.S)
        t = m.group(1) if m else ""
        for i, k in enumerate(order):
            if t.startswith(k):
                return i
        return 98 if "sources" in sec[:60] else 50
    secs = sorted(secs, key=key)
    return head + "".join(secs)


def body():
    return _reorder(_body())


def _body():
    legend = '''<div class="legend">
<div class="box"><h4>What happens, in order<span class="vi">Thứ tự diễn ra từng bước</span></h4><ol>
<li>The user or app sends a request to the <b>project endpoint</b>, signed in with Microsoft Entra ID. It does not pass through an AI gateway first.<span class="vi">Người dùng hoặc ứng dụng gửi yêu cầu tới <b>project endpoint</b>, đăng nhập bằng Microsoft Entra ID. Yêu cầu không đi qua AI gateway trước.</span></li>
<li>The <b>Agent Service</b> loads the agent and its conversation.<span class="vi"><b>Agent Service</b> nạp agent và lịch sử hội thoại của nó.</span></li>
<li>The agent calls the <b>model deployment</b> to decide what to do. If you use a gateway, this call goes through it.<span class="vi">Agent gọi <b>model deployment</b> để quyết định cần làm gì. Nếu có dùng gateway, lượt gọi này sẽ đi qua gateway.</span></li>
<li>If the agent needs data or an action, it calls a <b>tool</b>, again through the gateway if you use one. The tool reads your Azure resources.<span class="vi">Nếu agent cần dữ liệu hoặc cần thực thi hành động, nó sẽ gọi một <b>công cụ (tool)</b>, cũng đi qua gateway nếu bạn có dùng. Công cụ này đọc các tài nguyên Azure của bạn.</span></li>
<li>The final answer goes back to the user.<span class="vi">Câu trả lời cuối cùng được gửi trả về cho người dùng.</span></li>
<li>Every step is recorded as a trace, and evaluations can score a sample of runs.<span class="vi">Mọi bước đều được ghi lại thành trace, và các bộ đánh giá (evaluations) có thể chấm điểm trên một mẫu các lượt chạy.</span></li>
</ol></div>
<div class="box"><h4>Every place a safety check can sit<span class="vi">Mọi vị trí có thể đặt bước kiểm tra an toàn</span></h4><ul>
<li><span class="dot a">G</span><b>G1 to G4: Foundry guardrail on the agent.</b> Checks user input, tool call, tool response and output.<span class="vi"><b>G1 đến G4: Foundry guardrail trên agent.</b> Kiểm tra đầu vào người dùng, gọi công cụ, phản hồi công cụ và đầu ra.</span></li>
<li><span class="dot m">M</span><b>M1, M2: Foundry guardrail on the model deployment.</b> Checks what goes into the model and what comes out.<span class="vi"><b>M1, M2: Foundry guardrail trên model deployment.</b> Kiểm tra nội dung đi vào và đi ra khỏi mô hình.</span></li>
<li><span class="dot w">W</span><b>W: gateway safety policy.</b> Runs on calls to the model, before they reach it.<span class="vi"><b>W: chính sách an toàn tại gateway.</b> Chạy trên các lượt gọi mô hình trước khi yêu cầu chạm tới mô hình.</span></li>
<li><span class="dot e">E</span><b>E: network egress control.</b> Limits where a hosted agent may connect.<span class="vi"><b>E: kiểm soát lưu lượng mạng đi ra (egress control).</b> Giới hạn những nơi mà hosted agent được phép kết nối tới.</span></li>
<li><span class="dot k">C</span><b>C: your own code.</b> In your app, or in a hosted agent.<span class="vi"><b>C: mã nguồn của chính bạn.</b> Nằm trong ứng dụng hoặc bên trong hosted agent.</span></li>
</ul>
<p class="note">G2 and G3 exist only for agents, and only for tools that support moderation. When an agent has its own guardrail, it replaces the model deployment's for that agent's traffic.<span class="vi">G2 và G3 chỉ có ở cấp agent và chỉ hoạt động với các công cụ hỗ trợ kiểm duyệt (moderation). Khi agent có guardrail riêng, guardrail đó sẽ thay thế guardrail của model deployment cho lưu lượng của agent đó.</span></p></div>
</div>'''

    direct = flow(
        node('App<span class="vi">Ứng dụng</span>',
             'Calls the project endpoint with an Entra token.<span class="vi">Gọi tới project endpoint bằng token của Entra ID.</span>'),
        node('Foundry project and Agent Service<span class="vi">Foundry project và Agent Service</span>',
             'Runs the agent. Foundry\'s own guardrail, quotas, roles and tracing apply.<span class="vi">Vận hành agent. Áp dụng sẵn guardrail, quota, phân quyền (roles) và tracing của Foundry.</span>', "check"),
        node('Model deployment and tools<span class="vi">Model deployment và công cụ</span>',
             'Called by the agent inside Foundry.<span class="vi">Được agent gọi ngay bên trong Foundry.</span>'),
    )
    governed = flow(
        node('Apps and agents<span class="vi">Các ứng dụng và agent</span>',
             'Many callers sharing the same models and tools.<span class="vi">Nhiều bên gọi dùng chung các mô hình và công cụ.</span>'),
        node('AI gateway<span class="vi">AI gateway</span>',
             'Sits in front of the models and tools. Shared policies: limits, routing, safety, logging.<span class="vi">Đặt phía trước các mô hình và công cụ. Chính sách dùng chung: giới hạn, định tuyến, an toàn, ghi log.</span>', "check"),
        node('Models and tools<span class="vi">Mô hình và công cụ</span>',
             'Foundry deployments, other providers, MCP servers.<span class="vi">Các bản triển khai Foundry, nhà cung cấp khác, máy chủ MCP.</span>'),
    )

    return f'''<div class="eyebrow"><b>Big picture</b>One agent request, end to end<span class="vi">Bức tranh toàn cảnh · Một yêu cầu tới agent từ đầu đến cuối</span></div>
<h1>The <span>big picture</span><span class="vi">Bức tranh toàn cảnh</span></h1>
<p class="lede">What Foundry is, where a guardrail sits, and where an AI gateway fits. <em>Read the picture first, then the answers below it.</em><span class="vi">Foundry là gì, guardrail nằm ở đâu, và AI gateway đặt vào chỗ nào. <em>Hãy xem sơ đồ trước, rồi đọc các câu trả lời bên dưới.</em></span></p>

{start_here()}

{pictures()}

{choices()}

{fnol()}

{binding()}


<section class="plain" id="where-guardrails">
<h2>Where each guardrail sits, and how you set it up<span class="vi">Vị trí từng lớp guardrail và cách thiết lập</span></h2>
<div class="tbl"><table><thead><tr><th>Marker<span class="vi">Ký hiệu</span></th><th>Where it sits<span class="vi">Vị trí đặt</span></th><th>What it checks<span class="vi">Nội dung kiểm tra</span></th><th>How you set it up<span class="vi">Cách thiết lập</span></th><th>Can it block?<span class="vi">Có chặn được không?</span></th></tr></thead><tbody>
<tr><td><span class="dot a">G1</span></td><td>Agent guardrail, <b>user input</b><span class="vi">Guardrail của agent, <b>đầu vào người dùng</b></span></td><td>The prompt reaching the agent<span class="vi">Prompt gửi tới agent</span></td><td>Foundry portal: Build, then Guardrails, then Create guardrail. Add controls, then assign it to the agent. Or use guided set-up (preview), which asks questions about the agent. Or the REST API, where a guardrail is called an RAI policy.<span class="vi">Trên Foundry portal: Build → Guardrails → Create guardrail. Thêm các control rồi gán cho agent. Hoặc dùng thiết lập có hướng dẫn — guided set-up (preview) — đặt câu hỏi về agent. Hoặc qua REST API, nơi guardrail được gọi là RAI policy.</span></td><td>Yes. Agents support annotate and block.<span class="vi">Có. Agent hỗ trợ gắn nhãn (annotate) và chặn (block).</span></td></tr>
<tr><td><span class="dot a">G2</span></td><td>Same guardrail, <b>tool call</b> (preview)<span class="vi">Cùng guardrail đó, <b>lệnh gọi công cụ</b> (preview)</span></td><td>The action and data the agent is about to send to a tool<span class="vi">Hành động và dữ liệu mà agent sắp gửi sang công cụ</span></td><td>Pick Tool call as the intervention point in the same guardrail. Works only for tools that support moderation.<span class="vi">Chọn Tool call làm điểm can thiệp (intervention point) trong cùng guardrail. Chỉ áp dụng cho công cụ có hỗ trợ kiểm duyệt.</span></td><td>Yes<span class="vi">Có</span></td></tr>
<tr><td><span class="dot a">G3</span></td><td>Same guardrail, <b>tool response</b> (preview)<span class="vi">Cùng guardrail đó, <b>phản hồi công cụ</b> (preview)</span></td><td>What the tool returns, for example a hidden instruction inside a document<span class="vi">Dữ liệu công cụ trả về, ví dụ một chỉ dẫn ẩn giấu trong tài liệu</span></td><td>Pick Tool response as the intervention point. Same tool limits as G2.<span class="vi">Chọn Tool response làm điểm can thiệp. Cùng giới hạn công cụ như G2.</span></td><td>Yes<span class="vi">Có</span></td></tr>
<tr><td><span class="dot a">G4</span></td><td>Same guardrail, <b>output</b><span class="vi">Cùng guardrail đó, <b>đầu ra</b></span></td><td>The final answer<span class="vi">Câu trả lời cuối cùng</span></td><td>Pick Output as the intervention point.<span class="vi">Chọn Output làm điểm can thiệp.</span></td><td>Yes<span class="vi">Có</span></td></tr>
<tr><td><span class="dot m">M1 M2</span></td><td>Guardrail on the <b>model deployment</b>, input and output<span class="vi">Guardrail trên <b>model deployment</b>, đầu vào và đầu ra</span></td><td>Prompts sent to the model and the answers it returns<span class="vi">Prompt gửi tới mô hình và câu trả lời mô hình trả về</span></td><td>Assign a guardrail to the deployment in the portal, or set <span class="k">raiPolicyName</span> on the deployment through the REST API. The default, Microsoft.DefaultV2, is already assigned until you change it.<span class="vi">Gán guardrail cho bản triển khai trên portal, hoặc đặt thuộc tính <span class="k">raiPolicyName</span> qua REST API. Chính sách mặc định Microsoft.DefaultV2 đã được gán sẵn cho đến khi bạn thay đổi.</span></td><td>Yes. Annotate, or annotate and block. Blocked input returns an error. Blocked output can return a filtered answer.<span class="vi">Có. Gắn nhãn (annotate), hoặc gắn nhãn và chặn (block). Đầu vào bị chặn trả về lỗi; đầu ra bị chặn có thể trả về câu trả lời đã lọc.</span></td></tr>
<tr><td><span class="dot w">W</span></td><td><b>AI gateway</b> safety policy, on the model call<span class="vi">Chính sách an toàn tại <b>AI gateway</b>, trên lượt gọi mô hình</span></td><td>Prompts going to the model, and optionally the answers<span class="vi">Prompt đi tới mô hình, và tùy chọn kiểm tra cả câu trả lời</span></td><td>API Management: add the <span class="k">llm-content-safety</span> policy in the policy XML, with category thresholds, blocklists and prompt-attack checks. Azure AI Gateway: add a policy in its own portal.<span class="vi">API Management: thêm chính sách <span class="k">llm-content-safety</span> trong tệp policy XML cùng ngưỡng phân loại, blocklist và kiểm tra tấn công prompt. Azure AI Gateway: thêm chính sách trong portal riêng của dịch vụ.</span></td><td>Yes. API Management returns a 403 error.<span class="vi">Có. API Management trả về mã lỗi 403.</span></td></tr>
<tr><td><span class="dot e">E</span></td><td><b>Network egress controls</b> on hosted agents<span class="vi"><b>Kiểm soát lưu lượng mạng đi ra (Network egress controls)</b> trên hosted agent</span></td><td>The outbound connections the agent makes<span class="vi">Các kết nối hướng ra ngoài mà agent khởi tạo</span></td><td>Configured in the same guardrail (RAI policy). Most egress controls are generally available. Transform rules are still preview.<span class="vi">Cấu hình trong cùng guardrail (RAI policy). Phần lớn tính năng egress control đã phát hành chính thức (GA); các quy tắc biến đổi (transform rules) vẫn ở bản preview.</span></td><td>Limits where the agent can connect<span class="vi">Giới hạn các địa chỉ mà agent được phép kết nối</span></td></tr>
<tr><td><span class="dot k">C</span></td><td><b>Your own code</b><span class="vi"><b>Mã nguồn của chính bạn</b></span></td><td>Anything you write: business rules, or calls to the Azure AI Content Safety API, which can scan a prompt and up to five documents for attacks<span class="vi">Mọi kiểm tra bạn tự viết: quy tắc nghiệp vụ, hoặc gọi Azure AI Content Safety API để quét một prompt cùng tối đa năm tài liệu nhằm phát hiện tấn công</span></td><td>You write it, host it, and keep it updated.<span class="vi">Bạn tự viết, tự vận hành và tự cập nhật.</span></td><td>Only if you code it to<span class="vi">Chỉ chặn nếu bạn lập trình để chặn</span></td></tr>
</tbody></table></div>
<div class="box"><h4>How the layers combine<span class="vi">Cách các lớp kết hợp với nhau</span></h4><ul>
<li>They stack. A request can pass the gateway policy, the agent's guardrail, the model's guardrail and your code.<span class="vi">Chúng xếp chồng lên nhau. Một yêu cầu có thể đi qua chính sách của gateway, guardrail của agent, guardrail của mô hình và mã kiểm tra của bạn.</span></li>
<li>For one agent, the agent's own guardrail <b>fully replaces</b> the model deployment's. If the agent has none, it inherits the model's.<span class="vi">Với một agent cụ thể, guardrail riêng của agent sẽ <b>thay thế hoàn toàn</b> guardrail của model deployment. Nếu agent không gắn guardrail riêng, nó sẽ kế thừa guardrail của mô hình.</span></li>
<li>A guardrail has three settings you choose: which <b>risks</b> to look for, <b>where</b> to look, and the <b>action</b>. For harm categories you also choose how strict to be. The default blocks medium and high severity.<span class="vi">Một guardrail gồm ba thiết lập bạn chọn: loại <b>rủi ro</b> cần phát hiện, <b>vị trí</b> kiểm tra và <b>hành động</b> xử lý. Với các nhóm nội dung độc hại bạn còn chọn mức độ nghiêm ngặt — mặc định sẽ chặn mức trung bình (medium) và cao (high).</span></li>
<li>If the model is reached through a gateway as a connected model, Foundry guardrails are not supported for it, so use W or C.<span class="vi">Nếu mô hình được truy cập qua gateway dưới dạng connected model, Foundry guardrails không được hỗ trợ cho mô hình đó — vì vậy hãy dùng lớp W hoặc C.</span></li>
</ul></div>
</section>

<section class="plain">
<h2>What a Foundry guardrail is<span class="vi">Foundry guardrail là gì</span></h2>
<p>A <b>guardrail</b> is a named collection of <b>controls</b>. A control defines three things: the risk to detect, the <b>intervention points</b> where to look for it, and the action to take. Foundry assigns one to every model deployment by default (<span class="k">Microsoft.DefaultV2</span>), and you can create your own and assign it to a model or an agent.<span class="vi">Một <b>guardrail</b> là tập hợp đặt tên gồm các <b>bộ kiểm soát (controls)</b>. Mỗi control định nghĩa ba yếu tố: rủi ro cần phát hiện, các <b>điểm can thiệp (intervention points)</b> nơi thực hiện kiểm tra, và hành động xử lý. Foundry mặc định gán sẵn một guardrail (<span class="k">Microsoft.DefaultV2</span>) cho mọi model deployment, và bạn có thể tạo bản riêng để gán cho mô hình hoặc agent.</span></p>
<div class="tbl"><table><thead><tr><th>Part<span class="vi">Thành phần</span></th><th>Example<span class="vi">Ví dụ</span></th></tr></thead><tbody>
<tr><td>Risk<span class="vi">Rủi ro</span></td><td>Hate, violence, sexual content, self-harm, protected material, prompt attacks<span class="vi">Thù ghét, bạo lực, nội dung tình dục, tự gây hại, tài liệu có bản quyền, tấn công prompt (prompt attacks)</span></td></tr>
<tr><td>Where to look<span class="vi">Vị trí kiểm tra</span></td><td>User input, tool call, tool response, output<span class="vi">Đầu vào người dùng, gọi công cụ, phản hồi công cụ, đầu ra</span></td></tr>
<tr><td>Action<span class="vi">Hành động</span></td><td>Annotate (label it), or annotate and block<span class="vi">Annotate (gắn nhãn cảnh báo), hoặc annotate và block (chặn)</span></td></tr>
</tbody></table></div>
<p>The detectors are classification models from Azure AI Content Safety. You write no detector code. A guardrail does <b>not</b> replace roles, quotas or network rules. It only checks content.<span class="vi">Các bộ phát hiện là những mô hình phân loại từ Azure AI Content Safety — bạn không cần viết mã phát hiện. Guardrail <b>không</b> thay thế phân quyền (roles), quota hay quy tắc mạng; nó chỉ kiểm tra nội dung.</span></p>
</section>

<section class="plain" id="gateway-sits">
<h2>Is Foundry a gateway or a platform?<span class="vi">Foundry là gateway hay là nền tảng?</span></h2>
<p>Foundry is a <b>managed platform</b>. It hosts the models you deploy, runs the Agent Service, and gives you one place for roles, networking, tracing, evaluations and guardrails. A gateway is a different thing: a control point that sits <b>in front of</b> models and tools and applies shared rules to many callers.<span class="vi">Foundry là một <b>nền tảng được quản lý (managed platform)</b>. Nó lưu trữ các mô hình bạn triển khai, vận hành Agent Service và gom về một nơi các chức năng phân quyền, mạng, tracing, đánh giá và guardrails. Gateway là một thứ khác: một điểm kiểm soát nằm <b>phía trước</b> mô hình và công cụ nhằm áp dụng các quy tắc dùng chung cho nhiều bên gọi.</span></p>
<div class="tbl"><table><thead><tr><th></th><th>Foundry<span class="vi">Foundry</span></th><th>An AI gateway<span class="vi">Một AI gateway</span></th></tr></thead><tbody>
<tr><td><b>Hosts models</b><span class="vi"><b>Lưu trữ mô hình</b></span></td><td>Yes. Model deployments run in Foundry.<span class="vi">Có. Các bản triển khai mô hình chạy ngay trong Foundry.</span></td><td>No. It forwards calls to models hosted elsewhere, including Foundry.<span class="vi">Không. Nó chuyển tiếp lượt gọi tới các mô hình đặt ở nơi khác, bao gồm cả Foundry.</span></td></tr>
<tr><td><b>Runs agents</b><span class="vi"><b>Chạy agent</b></span></td><td>Yes, through Agent Service.<span class="vi">Có, thông qua Agent Service.</span></td><td>No. It does not run your agent.<span class="vi">Không. Nó không vận hành agent của bạn.</span></td></tr>
<tr><td><b>Built-in controls</b><span class="vi"><b>Kiểm soát tích hợp</b></span></td><td>Roles, quotas, guardrails, tracing, evaluations, cost visibility<span class="vi">Phân quyền (roles), quota, guardrails, tracing, đánh giá, theo dõi chi phí</span></td><td>Token limits per team, routing and failover, shared safety policy, logging across many apps<span class="vi">Giới hạn token theo từng nhóm, định tuyến và failover, chính sách an toàn dùng chung, ghi log tập trung qua nhiều ứng dụng</span></td></tr>
<tr><td><b>Scope</b><span class="vi"><b>Phạm vi</b></span></td><td>One Foundry resource and its projects<span class="vi">Một Foundry resource cùng các project bên trong</span></td><td>Many apps, teams, models and providers<span class="vi">Nhiều ứng dụng, nhiều nhóm, nhiều mô hình và nhiều nhà cung cấp</span></td></tr>
<tr><td><b>Required?</b><span class="vi"><b>Có bắt buộc không?</b></span></td><td>It is the platform you build on.<span class="vi">Là nền tảng chính để bạn xây dựng hệ thống.</span></td><td>No. It is optional.<span class="vi">Không. Thành phần này tùy chọn.</span></td></tr>
</tbody></table></div>
</section>

<section class="plain">
<h2>Do you always go through a gateway?<span class="vi">Có phải lúc nào cũng cần đi qua gateway?</span></h2>
{direct}
<p class="note">Path A: no gateway. The app calls Foundry directly.<span class="vi">Hướng A: không dùng gateway. Ứng dụng gọi trực tiếp vào Foundry.</span></p>
{governed}
<p class="note">Path B: apps and agents call models and tools through a gateway. A gateway enforces its policies only for traffic that goes through its endpoint. A call straight to the backend model bypasses it.<span class="vi">Hướng B: ứng dụng và agent gọi mô hình cùng công cụ qua gateway. Gateway chỉ thực thi chính sách cho lưu lượng đi qua endpoint của nó; lượt gọi trực tiếp tới mô hình backend sẽ đi vòng qua gateway.</span></p>
<div class="tbl"><table><thead><tr><th>Add a gateway when…<span class="vi">Nên thêm gateway khi…</span></th><th>You can skip it when…<span class="vi">Có thể bỏ qua gateway khi…</span></th></tr></thead><tbody>
<tr><td>Several apps or teams share models and need separate limits and keys<span class="vi">Nhiều ứng dụng hoặc nhiều nhóm dùng chung mô hình và cần giới hạn, khóa truy cập tách biệt</span></td><td>One team runs one workload<span class="vi">Một nhóm vận hành một workload duy nhất</span></td></tr>
<tr><td>You use models from several providers or subscriptions and want one endpoint<span class="vi">Bạn dùng mô hình từ nhiều nhà cung cấp hoặc nhiều subscription và muốn gom về một endpoint thống nhất</span></td><td>Foundry's guardrails, quotas and tracing meet your needs<span class="vi">Guardrails, quota và tracing sẵn có của Foundry đã đáp ứng đủ nhu cầu</span></td></tr>
<tr><td>Tools and MCP servers must be governed in one place<span class="vi">Các công cụ và máy chủ MCP cần được quản trị tập trung tại một chỗ</span></td><td>You do not want one more service to run and keep available<span class="vi">Bạn không muốn gánh thêm một dịch vụ phải vận hành và đảm bảo độ sẵn sàng</span></td></tr>
<tr><td>You need failover and load balancing across model backends<span class="vi">Bạn cần chuyển đổi dự phòng (failover) và cân bằng tải giữa nhiều backend mô hình</span></td><td>Global Standard deployments already give you capacity<span class="vi">Các bản triển khai Global Standard đã đáp ứng đủ năng lực chịu tải</span></td></tr>
</tbody></table></div>
</section>

<section class="plain">
<h2>The AI gateways in Azure<span class="vi">Các giải pháp AI gateway trên Azure</span></h2>
<div class="tbl"><table><thead><tr><th>Option<span class="vi">Lựa chọn</span></th><th>What it is<span class="vi">Bản chất dịch vụ</span></th><th>Use it for<span class="vi">Dùng cho trường hợp nào</span></th></tr></thead><tbody>
<tr><td><b>Azure AI Gateway</b><span class="vi"><b>Azure AI Gateway</b></span></td><td>A newer resource type with its own portal and CLI (<span class="k">az aigateway</span>). It publishes approved models under stable names (aliases) and routes tools through MCP endpoints. Integration inside the Foundry portal is rolling out gradually.<span class="vi">Loại tài nguyên mới hơn có portal và CLI riêng (<span class="k">az aigateway</span>). Nó xuất bản các mô hình đã duyệt dưới tên ổn định (alias) và định tuyến công cụ qua các MCP endpoint. Khả năng tích hợp trực tiếp trong Foundry portal đang được triển khai dần.</span></td><td>A platform team giving apps and agents governed access to models and tools. Microsoft calls it the main path for its latest AI gateway features.<span class="vi">Đội ngũ nền tảng (platform team) cấp quyền truy cập có kiểm soát tới mô hình và công cụ cho các ứng dụng và agent. Microsoft gọi đây là hướng đi chính cho các tính năng AI gateway mới nhất.</span></td></tr>
<tr><td><b>Azure API Management (AI gateway features)</b><span class="vi"><b>Azure API Management (tính năng AI gateway)</b></span></td><td>The long-standing API management service, with AI policies: token limits and metrics, response caching, load balancing and circuit breakers, a content safety policy, and MCP and agent-to-agent APIs.<span class="vi">Dịch vụ quản lý API lâu năm của Azure, bổ sung các chính sách AI: giới hạn và đo lường token, lưu đệm phản hồi (caching), cân bằng tải và ngắt mạch (circuit breakers), chính sách an toàn nội dung, cùng các API cho MCP và giao tiếp giữa các agent.</span></td><td>Teams that already use API Management, or need full API management with AI endpoints. Existing setups keep working.<span class="vi">Các nhóm đã sẵn dùng API Management, hoặc cần quản lý API toàn diện song song với AI endpoint. Các hệ thống đang chạy vẫn hoạt động bình thường.</span></td></tr>
<tr><td><b>A non-Azure or self-hosted gateway</b><span class="vi"><b>Gateway ngoài Azure hoặc tự vận hành</b></span></td><td>A supported gateway you connect to Foundry as a connected model (bring your own model).<span class="vi">Một gateway được hỗ trợ mà bạn kết nối vào Foundry dưới dạng connected model (tự mang mô hình vào).</span></td><td>Models you keep behind your own infrastructure.<span class="vi">Các mô hình bạn phải giữ phía sau hạ tầng riêng.</span></td></tr>
</tbody></table></div>
<p class="note">Microsoft describes Azure AI Gateway and API Management as complementary. You can use both. They are not the same resource.<span class="vi">Microsoft mô tả Azure AI Gateway và API Management là hai dịch vụ bổ trợ cho nhau. Bạn có thể dùng đồng thời cả hai; chúng không phải là cùng một tài nguyên.</span></p>
<div class="box"><h4>Not a gateway<span class="vi">Những thành phần không phải là gateway</span></h4><ul>
<li><b>Model router</b> picks which model answers each prompt inside Foundry. It does not apply organisation-wide policy to many callers.<span class="vi"><b>Model router</b> chọn mô hình nào sẽ trả lời từng prompt bên trong Foundry. Nó không áp dụng chính sách cấp tổ chức cho nhiều bên gọi.</span></li>
<li><b>A Foundry guardrail</b> checks content. It does not manage who may call or how much.<span class="vi"><b>Foundry guardrail</b> chỉ kiểm tra nội dung. Nó không quản lý ai được gọi hay gọi bao nhiêu.</span></li>
</ul></div>
</section>

<section class="plain">
<h2>An important catch: models behind a gateway<span class="vi">Điểm cần đặc biệt lưu ý: mô hình đặt phía sau gateway</span></h2>
<p>An agent can use a <b>connected model</b>: a model reached through a gateway instead of a deployment inside Foundry. Microsoft's limitations list for connected models says several Foundry features are <b>not supported</b> with them, including <b>Foundry guardrails</b>, Foundry IQ knowledge bases, agent memory and agent optimisation. Some tools, such as Grounding with Bing Search, are also not supported.<span class="vi">Một agent có thể dùng <b>connected model</b>: mô hình truy cập qua gateway thay vì bản triển khai nằm trong Foundry. Danh sách giới hạn của Microsoft cho connected model nêu rõ nhiều tính năng Foundry <b>không được hỗ trợ</b>, bao gồm <b>Foundry guardrails</b>, kho tri thức Foundry IQ, bộ nhớ agent (agent memory) và tối ưu hóa agent. Một số công cụ như Grounding with Bing Search cũng không được hỗ trợ.</span></p>
<div class="box trapbox"><h4>What this means<span class="vi">Điều này có nghĩa là gì</span></h4><ul>
<li>If an agent's model sits behind a gateway, you cannot rely on Foundry guardrails for it. Apply safety at the gateway or in your own code.<span class="vi">Nếu mô hình của agent đặt phía sau gateway, bạn không thể dựa vào Foundry guardrails cho nó. Hãy triển khai kiểm tra an toàn tại gateway hoặc trong mã nguồn của bạn.</span></li>
<li>For a model deployed inside Foundry, the Foundry guardrail applies as described above.<span class="vi">Với mô hình triển khai ngay trong Foundry, Foundry guardrail được áp dụng đúng như mô tả ở trên.</span></li>
</ul></div>
</section>

<section class="plain">
<h2>What this means for AI-103<span class="vi">Ý nghĩa đối với kỳ thi AI-103</span></h2>
<ul>
<li>The exam tests the <b>Foundry side</b>: resources and projects, deployment types, Agent Service, guardrails, evaluation, roles and networking.<span class="vi">Bài thi kiểm tra trọng tâm về <b>phía Foundry</b>: tài nguyên và project, các kiểu triển khai (deployment types), Agent Service, guardrails, đánh giá (evaluation), phân quyền (roles) và mạng (networking).</span></li>
<li>Gateways are background knowledge. Your services map marks API Management as not tested, but you should be able to say what a gateway is for and that it is optional.<span class="vi">Gateway là kiến thức nền. Bản đồ dịch vụ của bạn đánh dấu API Management không nằm trong phạm vi thi, nhưng bạn vẫn cần nêu rõ công dụng của gateway và nhớ rằng nó không bắt buộc.</span></li>
<li>If a question says the agent's model is behind a gateway, remember that Foundry guardrails do not apply to it.<span class="vi">Nếu câu hỏi thi nói mô hình của agent nằm sau một gateway, hãy nhớ rằng Foundry guardrails không áp dụng cho mô hình đó.</span></li>
</ul>
</section>

<section class="plain sources">
<p class="note">Sources, checked 6 Dec 2026: <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank" rel="noopener">What is Microsoft Foundry</a> · <a href="https://learn.microsoft.com/azure/foundry/agents/overview" target="_blank" rel="noopener">Agents in Foundry</a> · <a href="https://learn.microsoft.com/azure/foundry/guardrails/guardrails-overview" target="_blank" rel="noopener">Guardrails overview</a> · <a href="https://learn.microsoft.com/azure/foundry/configuration/enable-ai-api-management-gateway-portal" target="_blank" rel="noopener">Configure Azure AI Gateway in Foundry</a> · <a href="https://learn.microsoft.com/azure/ai-gateway/compare-api-management-service" target="_blank" rel="noopener">AI Gateway and API Management</a> · <a href="https://learn.microsoft.com/azure/api-management/genai-gateway-capabilities" target="_blank" rel="noopener">AI gateway in API Management</a> · <a href="https://learn.microsoft.com/azure/foundry/agents/how-to/ai-gateway" target="_blank" rel="noopener">Bring your own model to Agent Service</a><span class="vi">Các nguồn tham khảo trên Microsoft Learn (đã đối chiếu ngày 6/12/2026) được gắn liên kết ở trên.</span></p>
</section>'''
