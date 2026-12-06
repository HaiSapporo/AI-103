"""Plain-language lessons for Domain 5 (information extraction: search, grounding, document extraction).
Rules for this file: full sentences, every term defined before use, no analogies, no arrow chains in prose.
Facts come from dom5.py, which was checked against Microsoft Learn."""

L = "https://learn.microsoft.com/en-us/azure/foundry/"
AS = "https://learn.microsoft.com/en-us/azure/ai-services/"
SR = "https://learn.microsoft.com/en-us/azure/search/"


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
<div class="eyebrow"><b>Start here</b>Domain 5, in plain words<span class="vi">Bắt đầu từ đây · Domain 5 diễn giải dễ hiểu</span></div>
<h2>Read these lessons first<span class="vi">Hãy đọc các bài học này trước</span></h2>
<p class="lede">The cards further down are short notes for revision. They assume you already know the terms. These lessons explain the same material step by step, with pictures. <em>Read them in order, then do the practice bank.</em><span class="vi">Các thẻ ở phía dưới là ghi chú ngắn để ôn tập, mặc định rằng bạn đã nắm rõ thuật ngữ. Những bài học này giải thích cùng lượng kiến thức đó theo từng bước kèm sơ đồ trực quan. <em>Hãy đọc theo đúng thứ tự, sau đó làm ngân hàng câu hỏi luyện tập.</em></span></p>
<div class="frame"><b>Why the old cards were hard to read.</b> They were written as compressed notes: arrows instead of sentences, terms used before they were explained, and comparisons to other products you may not remember. These lessons fix that. Each one starts with the problem, defines the words, shows a picture where it helps, then lists what the exam asks.<span class="vi"><b>Vì sao các thẻ cũ khó đọc.</b> Chúng được viết như ghi chú nén: dùng mũi tên thay cho câu đầy đủ, dùng thuật ngữ trước khi giải thích, và so sánh với những sản phẩm khác mà bạn có thể không nhớ. Các bài học này khắc phục điều đó. Mỗi bài bắt đầu từ bài toán thực tế, định nghĩa thuật ngữ, minh họa bằng sơ đồ khi cần, rồi liệt kê những gì đề thi thường hỏi.</span></div>

<div class="box"><h4>Words used on this page<span class="vi">Thuật ngữ dùng trong trang này</span></h4>
<dl class="gloss">
<dt>Grounding<span class="vi">Căn cứ dữ liệu (Grounding)</span></dt><dd>Making an AI answer from your own documents, so that what it says can be traced back to a source instead of being made up.<span class="vi">Giúp AI trả lời dựa trên tài liệu của chính bạn, để nội dung phản hồi có thể truy ngược về nguồn gốc thay vì bịa đặt.</span></dd>
<dt>Azure AI Search<span class="vi">Dịch vụ Azure AI Search</span></dt><dd>An Azure service that stores your content in a searchable form and answers search queries quickly.<span class="vi">Một dịch vụ Azure lưu trữ nội dung của bạn ở dạng có thể tìm kiếm và phản hồi các truy vấn tìm kiếm nhanh chóng.</span></dd>
<dt>Index<span class="vi">Chỉ mục (Index)</span></dt><dd>The searchable store inside Azure AI Search. It holds documents made of fields, and queries run against it.<span class="vi">Kho lưu trữ có thể tìm kiếm bên trong Azure AI Search. Nó chứa các tài liệu gồm nhiều trường dữ liệu (field), và mọi truy vấn đều chạy trên đây.</span></dd>
<dt>Field<span class="vi">Trường dữ liệu (Field)</span></dt><dd>One named piece of a document in an index, such as a title, a region, or a list of numbers that describes meaning.<span class="vi">Một thành phần có tên của tài liệu trong index, chẳng hạn như tiêu đề, khu vực, hoặc một danh sách số biểu diễn ngữ nghĩa.</span></dd>
<dt>Data source<span class="vi">Nguồn dữ liệu (Data source)</span></dt><dd>The place your original files live, such as Blob storage, a SQL database, Cosmos DB or OneLake.<span class="vi">Nơi lưu trữ tệp gốc của bạn, chẳng hạn như Blob storage, cơ sở dữ liệu SQL, Cosmos DB hoặc OneLake.</span></dd>
<dt>Indexer<span class="vi">Trình lập chỉ mục (Indexer)</span></dt><dd>A part of Azure AI Search that reads content from a data source and loads it into an index. It can run on a schedule and pick up changes.<span class="vi">Một thành phần của Azure AI Search đọc nội dung từ data source và nạp vào index. Nó có thể chạy theo lịch định kỳ và tự động phát hiện thay đổi.</span></dd>
<dt>Skillset<span class="vi">Bộ kỹ năng (Skillset)</span></dt><dd>A list of processing steps, called skills, that the indexer runs on the content before it is stored. Examples are reading text from images or splitting text.<span class="vi">Danh sách các bước xử lý (gọi là skill) mà indexer chạy lên nội dung trước khi lưu trữ. Ví dụ như đọc chữ từ ảnh hoặc chia nhỏ văn bản.</span></dd>
<dt>Skill<span class="vi">Kỹ năng (Skill)</span></dt><dd>One processing step in a skillset.<span class="vi">Một bước xử lý đơn lẻ trong skillset.</span></dd>
<dt>OCR<span class="vi">Nhận dạng ký tự quang học (OCR)</span></dt><dd>Optical character recognition. It reads the text that appears inside an image or a scanned page.<span class="vi">Nhận dạng ký tự quang học — công nghệ đọc văn bản xuất hiện bên trong hình ảnh hoặc trang tài liệu scan.</span></dd>
<dt>Chunk<span class="vi">Đoạn văn bản (Chunk)</span></dt><dd>A short piece cut from a long document, so that a search can return the one part that answers the question instead of the whole file.<span class="vi">Một đoạn ngắn được cắt ra từ tài liệu dài, giúp công cụ tìm kiếm trả về đúng phần chứa câu trả lời thay vì cả tệp lớn.</span></dd>
<dt>Embedding<span class="vi">Vector nhúng (Embedding)</span></dt><dd>A list of numbers that represents the meaning of a piece of text. Texts with similar meaning get similar numbers.<span class="vi">Một danh sách số biểu diễn ý nghĩa của một đoạn văn bản. Những đoạn văn có nghĩa gần nhau sẽ có dãy số tương đồng nhau.</span></dd>
<dt>Vector search<span class="vi">Tìm kiếm vector (Vector search)</span></dt><dd>A search that compares embeddings, so it finds text with a similar meaning even when the words differ.<span class="vi">Cách tìm kiếm so sánh các embedding, nhờ đó tìm được văn bản có nghĩa tương đồng ngay cả khi từ ngữ khác nhau.</span></dd>
<dt>Keyword search<span class="vi">Tìm kiếm từ khóa (Keyword search)</span></dt><dd>A search that matches the words in the query against the words in the documents. It is also called full-text search.<span class="vi">Cách tìm kiếm khớp các từ trong truy vấn với các từ trong tài liệu. Còn gọi là tìm kiếm toàn văn (full-text search).</span></dd>
<dt>Hybrid search<span class="vi">Tìm kiếm kết hợp (Hybrid search)</span></dt><dd>A search that runs keyword search and vector search together and merges the two result lists.<span class="vi">Cách tìm kiếm chạy đồng thời keyword search và vector search rồi hợp nhất hai danh sách kết quả.</span></dd>
<dt>Semantic ranker<span class="vi">Bộ xếp hạng ngữ nghĩa (Semantic ranker)</span></dt><dd>A step that reads the top results of a search and puts them in a better order based on meaning. It can also return captions and answers.<span class="vi">Một bước đọc các kết quả đứng đầu của truy vấn tìm kiếm và sắp xếp lại theo thứ tự hợp lý hơn dựa trên ngữ nghĩa. Nó cũng có thể trả về đoạn trích dẫn (captions) và câu trả lời (answers).</span></dd>
<dt>Vectorizer<span class="vi">Bộ chuyển đổi vector (Vectorizer)</span></dt><dd>A setting on the index that turns query text into an embedding when a query arrives.<span class="vi">Cấu hình trên index giúp chuyển văn bản truy vấn thành embedding ngay khi có truy vấn gửi đến.</span></dd>
<dt>Analyzer<span class="vi">Bộ phân tích (Analyzer)</span></dt><dd>In Content Understanding, a definition that says which fields to pull from a file. It is not the same as a text analyzer that splits words inside Azure AI Search.<span class="vi">Trong Content Understanding, đây là định nghĩa quy định cần trích xuất những trường nào từ tệp. Khái niệm này không giống với bộ phân tích văn bản (text analyzer) dùng để tách từ bên trong Azure AI Search.</span></dd>
<dt>Knowledge source<span class="vi">Nguồn tri thức (Knowledge source)</span></dt><dd>One place of content that a knowledge base can read, such as an index, a Blob container, OneLake or the web.<span class="vi">Một nơi chứa nội dung mà knowledge base có thể đọc, chẳng hạn như một index, một Blob container, OneLake hoặc web.</span></dd>
<dt>Knowledge base<span class="vi">Cơ sở tri thức (Knowledge base)</span></dt><dd>A named object that reads from one or more knowledge sources and returns passages to an agent.<span class="vi">Một đối tượng có tên dùng để đọc từ một hoặc nhiều knowledge source và trả về các đoạn trích cho agent.</span></dd>
<dt>MCP endpoint<span class="vi">Điểm cuối MCP (MCP endpoint)</span></dt><dd>A web address that follows the Model Context Protocol, a standard way for an agent to call a tool. A knowledge base is offered to agents this way.<span class="vi">Một địa chỉ web tuân theo Model Context Protocol — chuẩn chung để agent gọi công cụ. Knowledge base được cung cấp cho agent thông qua cách này.</span></dd>
<dt>Managed identity<span class="vi">Danh tính được quản lý (Managed identity)</span></dt><dd>An identity that Azure creates for a service or project, so that it can sign in to other Azure services without anyone storing a password.<span class="vi">Một danh tính do Azure tạo cho dịch vụ hoặc project, giúp nó đăng nhập vào các dịch vụ Azure khác mà không cần ai phải lưu mật khẩu.</span></dd>
<dt>Container<span class="vi">Bộ chứa (Container)</span></dt><dd>A packaged copy of a service that you run on your own computer or server. It can run with no internet connection if you license it for that.<span class="vi">Một bản sao đóng gói của dịch vụ mà bạn chạy trên máy tính hoặc máy chủ của riêng mình. Nó có thể chạy không cần kết nối internet nếu bạn có giấy phép phù hợp.</span></dd>
</dl></div>
</section>

<section class="plain" id="p1">
<div class="eyebrow"><b>Lesson 1</b>Build the search index<span class="vi">Bài 1 · Xây dựng chỉ mục tìm kiếm</span></div>
<h2>How files become a searchable index<span class="vi">Tệp tin trở thành chỉ mục tìm kiếm như thế nào</span></h2>
<p><b>The problem.</b> An AI app that answers from your documents cannot read thousands of files each time someone asks a question. The files must first be read, cut into chunks, turned into searchable form and stored. Azure AI Search does this with a pipeline that you configure, so you do not write the code for each step yourself.<span class="vi"><b>Bài toán.</b> Một ứng dụng AI trả lời dựa trên tài liệu của bạn không thể đọc hàng nghìn tệp mỗi khi có người đặt câu hỏi. Các tệp phải được đọc trước, cắt thành các chunk, chuyển sang dạng có thể tìm kiếm và lưu lại. Azure AI Search thực hiện việc này bằng một đường ống (pipeline) mà bạn chỉ cần cấu hình, thay vì tự viết mã cho từng bước.</span></p>
""" + flow(
        node("Data source<span class=\"vi\">Nguồn dữ liệu</span>", "Where the files live: Blob, SQL, Cosmos DB, OneLake and others.<span class=\"vi\">Nơi lưu tệp: Blob, SQL, Cosmos DB, OneLake và các nguồn khác.</span>"),
        node("Indexer<span class=\"vi\">Trình lập chỉ mục</span>", "Reads the content from the data source. It can run on a schedule and pick up changes.<span class=\"vi\">Đọc nội dung từ data source. Có thể chạy theo lịch và tự động cập nhật thay đổi.</span>", "n2"),
        node("Skillset<span class=\"vi\">Bộ kỹ năng</span>", "Reads and lays out the file, splits the text into chunks, and creates an embedding for each chunk.<span class=\"vi\">Đọc và bóc tách bố cục tệp, chia văn bản thành các chunk và tạo embedding cho từng chunk.</span>", "n3"),
        node("Index projections<span class=\"vi\">Phép chiếu chỉ mục</span>", "Write one index document for each chunk.<span class=\"vi\">Ghi mỗi chunk thành một tài liệu riêng trong index.</span>", "check"),
        node("Index<span class=\"vi\">Chỉ mục</span>", "Holds the chunks. Queries run here.<span class=\"vi\">Chứa các chunk. Truy vấn sẽ chạy tại đây.</span>", "n5"),
    ) + """
<p class="note">The picture shows the indexing pipeline. It runs before any user asks anything.<span class="vi">Sơ đồ minh họa quy trình lập chỉ mục (indexing pipeline). Quy trình này chạy trước khi người dùng đặt bất kỳ câu hỏi nào.</span></p>
<div class="box"><h4>Skills you can put in a skillset<span class="vi">Các skill bạn có thể đưa vào skillset</span></h4>
<div class="tbl"><table><thead><tr><th>Skill<span class="vi">Kỹ năng (Skill)</span></th><th>What it does<span class="vi">Chức năng</span></th></tr></thead><tbody>
<tr><td>OCR</td><td>Reads text from images and scanned pages.<span class="vi">Đọc văn bản từ hình ảnh và các trang tài liệu scan.</span></td></tr>
<tr><td>Document Layout</td><td>Reads the structure of a document, such as headings and tables.<span class="vi">Đọc cấu trúc của tài liệu, chẳng hạn như tiêu đề và bảng biểu.</span></td></tr>
<tr><td>Content Understanding skill (generally available)<span class="vi">Content Understanding skill (đã phát hành chính thức - GA)</span></td><td>Uses Content Understanding to read and extract content from files.<span class="vi">Dùng Content Understanding để đọc và trích xuất nội dung từ tệp.</span></td></tr>
<tr><td>Text Split</td><td>Cuts long text into chunks.<span class="vi">Cắt văn bản dài thành các chunk nhỏ.</span></td></tr>
<tr><td>Azure OpenAI Embedding</td><td>Creates an embedding for each chunk.<span class="vi">Tạo vector nhúng (embedding) cho mỗi chunk.</span></td></tr>
<tr><td>GenAI Prompt</td><td>Asks a language model to write something about the content during indexing.<span class="vi">Yêu cầu một mô hình ngôn ngữ viết thêm thông tin về nội dung ngay trong quá trình lập chỉ mục.</span></td></tr>
<tr><td>Web API skill</td><td>Calls a web address that you provide. This is how you add your own code to the pipeline, for example an Azure Function.<span class="vi">Gọi một địa chỉ web do bạn cung cấp. Đây là cách bạn đưa mã nguồn tùy chỉnh của riêng mình vào pipeline, ví dụ như một Azure Function.</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>Why index projections matter<span class="vi">Vì sao index projections quan trọng</span></h4>
<p>One source file, such as a long PDF, becomes many chunks. Index projections are the setting that maps one source file to many chunk documents in the index. Without them, the whole file would be stored as a single document.<span class="vi">Một tệp nguồn, chẳng hạn như một tệp PDF dài, sẽ được tách thành nhiều chunk. Index projections là cấu hình ánh xạ một tệp nguồn thành nhiều tài liệu chunk riêng biệt trong index. Nếu không có nó, toàn bộ tệp sẽ bị lưu thành một tài liệu duy nhất.</span></p></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"The pipeline must call your own Python function to mask account numbers before chunks are stored. What do you add to the skillset?" A Web API custom skill. A GenAI Prompt skill uses a language model, but here you need your own fixed code.<span class="vi">"Pipeline phải gọi hàm Python do bạn tự viết để che số tài khoản trước khi lưu chunk. Bạn thêm gì vào skillset?" Một Web API custom skill. GenAI Prompt skill dùng mô hình ngôn ngữ, nhưng ở đây bạn cần logic mã cố định của riêng mình.</span></li>
<li>"You are setting up integrated vectorization for PDFs in Blob storage. In what order do you configure the parts?" Create the data source, then the index with a vector field and a vectorizer, then the skillset with Text Split and an embedding skill, then the indexer that links the data source, skillset and index, and finally run the indexer and check the document count. The indexer comes last because it refers to the other three.<span class="vi">"Bạn đang thiết lập integrated vectorization cho các tệp PDF trong Blob storage. Bạn cấu hình các thành phần theo thứ tự nào?" Tạo data source trước, rồi đến index có trường vector và vectorizer, tiếp theo là skillset gồm Text Split và embedding skill, sau đó mới tạo indexer liên kết data source, skillset và index, cuối cùng chạy indexer và kiểm tra số lượng tài liệu. Indexer tạo sau cùng vì nó tham chiếu đến cả ba thành phần kia.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>The semantic ranker is not a stage of the indexing pipeline. It runs later, when a query arrives.<span class="vi">Semantic ranker không phải là một bước trong indexing pipeline. Nó chạy sau đó, vào thời điểm có truy vấn đến.</span></li>
<li>Custom code in the pipeline means a Web API custom skill, not a prompt.<span class="vi">Chạy mã tùy chỉnh trong pipeline đồng nghĩa với dùng Web API custom skill, không phải prompt.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-o1">d5-o1</a> · <a href="practice.html#Q-d5-n1">d5-n1</a> · <a href="{SR}cognitive-search-concept-intro" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>

<section class="plain" id="p2">
<div class="eyebrow"><b>Lesson 2</b>Build the search index<span class="vi">Bài 2 · Xây dựng chỉ mục tìm kiếm</span></div>
<h2>Fields, and how vectors get into the index<span class="vi">Các trường dữ liệu (field) và cách đưa vector vào chỉ mục</span></h2>
<p><b>The problem.</b> An index does not guess what you want to do with each field. You decide, field by field, whether it can be searched, used as a filter, counted in a sidebar, sorted, or returned to the user. For meaning-based search you must also add a field that holds embeddings, and a way to create embeddings both when content is indexed and when a query arrives.<span class="vi"><b>Bài toán.</b> Index không tự đoán bạn muốn làm gì với từng trường dữ liệu. Bạn phải quyết định cho từng field xem nó có thể tìm kiếm toàn văn, dùng để lọc, đếm theo nhóm ở thanh bên, sắp xếp, hay trả về cho người dùng hay không. Để tìm kiếm theo ngữ nghĩa, bạn còn phải thêm một trường chứa embedding và cơ chế tạo embedding ở cả hai thời điểm: khi lập chỉ mục nội dung và khi có truy vấn gửi đến.</span></p>
<div class="box"><h4>Field attributes<span class="vi">Các thuộc tính của trường (Field attributes)</span></h4>
<div class="tbl"><table><thead><tr><th>Attribute<span class="vi">Thuộc tính</span></th><th>What it allows<span class="vi">Cho phép làm gì</span></th></tr></thead><tbody>
<tr><td>searchable</td><td>The field can be matched by full-text search.<span class="vi">Trường có thể được khớp bởi tìm kiếm toàn văn (full-text search).</span></td></tr>
<tr><td>filterable</td><td>Results can be restricted by the field's value, for example region equals EU.<span class="vi">Kết quả có thể được lọc giới hạn theo giá trị của trường, ví dụ region bằng EU.</span></td></tr>
<tr><td>facetable</td><td>The service can count results per value, for example a count per product type shown in a sidebar.<span class="vi">Dịch vụ có thể đếm số kết quả theo từng giá trị, ví dụ thống kê số lượng theo từng loại sản phẩm ở thanh bên.</span></td></tr>
<tr><td>sortable</td><td>Results can be ordered by the field.<span class="vi">Kết quả có thể được sắp xếp theo trường này.</span></td></tr>
<tr><td>retrievable</td><td>The field's value can be returned in the results.<span class="vi">Giá trị của trường có thể được trả về trong kết quả tìm kiếm.</span></td></tr>
<tr><td>key</td><td>Marks the one key field of the index.<span class="vi">Đánh dấu trường khóa chính duy nhất của index.</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>Setting up vectors<span class="vi">Thiết lập vector</span></h4>
""" + flow(
        node("Vector field<span class=\"vi\">Trường vector</span>", "A field with a set number of dimensions (the length of each embedding), and a vector profile that says how to search it.<span class=\"vi\">Một trường có số chiều cố định (độ dài của mỗi embedding) và một vector profile quy định cách tìm kiếm trên trường đó.</span>", "n1"),
        node("Embedding skill<span class=\"vi\">Kỹ năng tạo embedding</span>", "Used while indexing. It creates the embedding for each chunk.<span class=\"vi\">Dùng lúc lập chỉ mục để tạo embedding cho từng chunk.</span>", "n2"),
        node("Vectorizer<span class=\"vi\">Bộ chuyển đổi vector</span>", "Used while querying. It turns the query text into an embedding.<span class=\"vi\">Dùng lúc truy vấn để chuyển văn bản truy vấn thành embedding.</span>", "n3"),
    ) + """
<p class="note">Together, the embedding skill and the vectorizer are called integrated vectorization. The service creates embeddings for you, both at indexing time and at query time.<span class="vi">Kết hợp lại, embedding skill và vectorizer tạo thành integrated vectorization (vector hóa tích hợp). Dịch vụ tự động tạo embedding thay bạn ở cả lúc lập chỉ mục lẫn lúc truy vấn.</span></p></div>
<div class="box"><h4>Two ways to search vectors<span class="vi">Hai cách tìm kiếm vector</span></h4>
<div class="tbl"><table><thead><tr><th>Method<span class="vi">Phương pháp</span></th><th>Result<span class="vi">Kết quả</span></th><th>Speed<span class="vi">Tốc độ</span></th></tr></thead><tbody>
<tr><td>HNSW</td><td>Approximate nearest neighbours. It may miss a very close match.<span class="vi">Láng giềng gần nhất xấp xỉ. Có thể bỏ sót một kết quả rất sát.</span></td><td>Fast<span class="vi">Nhanh</span></td></tr>
<tr><td>Exhaustive KNN</td><td>Exact nearest neighbours, because it compares against every vector.<span class="vi">Láng giềng gần nhất chính xác tuyệt đối, vì nó so sánh với mọi vector.</span></td><td>Slow<span class="vi">Chậm</span></td></tr>
</tbody></table></div>
<p class="note">By default, a filter on a vector query is applied before the vector search runs. This is called a pre-filter.<span class="vi">Mặc định, bộ lọc (filter) trên truy vấn vector được áp dụng trước khi chạy tìm kiếm vector. Cơ chế này gọi là pre-filter (lọc trước).</span></p></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Users must filter results by region and see counts per product type in a sidebar. Which two attributes do you need?" The filterable attribute on region and the facetable attribute on product type. Searchable only allows full-text matching.<span class="vi">"Người dùng phải lọc kết quả theo khu vực (region) và xem số lượng theo từng loại sản phẩm ở thanh bên. Cần hai thuộc tính nào?" Thuộc tính filterable trên trường region và thuộc tính facetable trên trường product type. Thuộc tính searchable chỉ phục vụ khớp toàn văn.</span></li>
<li>"Your app sends query text and wants the search service to embed it at query time. Searches using VectorizableTextQuery fail. What is missing?" A vectorizer defined on the index.<span class="vi">"Ứng dụng gửi văn bản truy vấn và muốn dịch vụ tìm kiếm tự tạo embedding lúc truy vấn. Các lệnh tìm kiếm dùng VectorizableTextQuery bị lỗi. Thiếu thành phần gì?" Thiếu một vectorizer được định nghĩa trên index.</span></li>
<li>"True or false: HNSW returns exact nearest neighbours." False. It is approximate. Exhaustive KNN is exact.<span class="vi">"Đúng hay sai: HNSW trả về láng giềng gần nhất chính xác tuyệt đối." Sai. HNSW chỉ tìm xấp xỉ; Exhaustive KNN mới chính xác tuyệt đối.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>Having an embedding skill but no vectorizer. Indexing works, but text vector queries fail.<span class="vi">Có embedding skill nhưng thiếu vectorizer. Khi đó lập chỉ mục vẫn chạy, nhưng truy vấn vector bằng văn bản sẽ thất bại.</span></li>
<li>Expecting to change a field's attributes later. This usually means rebuilding the index.<span class="vi">Nghĩ rằng có thể đổi thuộc tính của trường dữ liệu sau này. Thông thường bạn sẽ phải xây dựng lại toàn bộ index.</span></li>
<li>Thinking filters and facets come from the searchable attribute. Filters need filterable and facets need facetable.<span class="vi">Lầm tưởng bộ lọc và facet đến từ thuộc tính searchable. Lọc cần filterable, còn đếm nhóm (facets) cần facetable.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q27">d5-q27</a> · <a href="practice.html#Q-d5-y1">d5-y1</a> · <a href="practice.html#Q-d5-m1">d5-m1</a> · <a href="{SR}vector-search-integrated-vectorization" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>

<section class="plain" id="p3">
<div class="eyebrow"><b>Lesson 3</b>Query and connect to agents<span class="vi">Bài 3 · Truy vấn và kết nối với agent</span></div>
<h2>The four ways to query an index<span class="vi">Bốn cách truy vấn một chỉ mục</span></h2>
<p><b>The problem.</b> Different questions need different kinds of search. A person who types an exact part number needs the words matched exactly. A person who describes a problem in their own words needs the meaning matched. The quality of what the AI answers depends on what the search returns, so you must choose the right query type.<span class="vi"><b>Bài toán.</b> Mỗi kiểu câu hỏi đòi hỏi một kiểu tìm kiếm khác nhau. Người gõ mã linh kiện chính xác cần khớp đúng từng từ. Người mô tả vấn đề theo cách diễn đạt riêng của họ lại cần khớp theo ngữ nghĩa. Chất lượng câu trả lời của AI phụ thuộc vào những gì tìm kiếm trả về, nên bạn phải chọn đúng kiểu truy vấn.</span></p>
<div class="cgrid">
<div>""" + node("Keyword<span class=\"vi\">Từ khóa (Keyword)</span>", "Matches the exact words, using a scoring method called BM25. Best for exact IDs and codes. It misses paraphrases.<span class=\"vi\">Khớp chính xác từng từ bằng thuật toán chấm điểm BM25. Tốt nhất cho mã số và ID chính xác. Sẽ bỏ sót các cách diễn đạt lại ý.</span>", "n1") + """</div>
<div>""" + node("Vector<span class=\"vi\">Vector</span>", "Matches meaning by comparing embeddings. Best for paraphrased questions. It can miss exact codes.<span class=\"vi\">Khớp ngữ nghĩa bằng cách so sánh embedding. Tốt nhất cho câu hỏi diễn đạt lại ý. Có thể bỏ sót mã chính xác.</span>", "n2") + """</div>
<div>""" + node("Hybrid<span class=\"vi\">Kết hợp (Hybrid)</span>", "Runs keyword and vector together and merges the two lists with Reciprocal Rank Fusion. Best when questions mix both.<span class=\"vi\">Chạy đồng thời keyword và vector rồi gộp hai danh sách bằng Reciprocal Rank Fusion (RRF). Tốt nhất khi câu hỏi pha trộn cả hai.</span>", "n3") + """</div>
<div>""" + node("Semantic ranker<span class=\"vi\">Bộ xếp hạng ngữ nghĩa</span>", "Added on top of a search. It reorders the top 50 results by meaning and can return captions and answers. Set query_type to semantic.<span class=\"vi\">Thêm lên trên một truy vấn tìm kiếm. Xếp hạng lại top 50 kết quả theo ngữ nghĩa và có thể trả về captions cùng answers. Đặt query_type thành semantic.</span>", "n5") + """</div>
</div>
<p class="note">The picture shows the four options side by side. The first three decide which documents are found. The fourth only changes the order of documents already found.<span class="vi">Hình minh họa đặt bốn tùy chọn cạnh nhau. Ba tùy chọn đầu quyết định những tài liệu nào được tìm thấy. Tùy chọn thứ tư chỉ thay đổi thứ tự của các tài liệu đã tìm thấy.</span></p>
<div class="box"><h4>How to choose<span class="vi">Cách lựa chọn</span></h4>
<div class="tbl"><table><thead><tr><th>The questions look like<span class="vi">Đặc điểm câu hỏi</span></th><th>Use<span class="vi">Nên dùng</span></th></tr></thead><tbody>
<tr><td>Exact IDs or codes only<span class="vi">Chỉ chứa ID hoặc mã chính xác</span></td><td>Keyword search<span class="vi">Keyword search (tìm kiếm từ khóa)</span></td></tr>
<tr><td>Paraphrased wording<span class="vi">Diễn đạt theo ý hiểu (paraphrase)</span></td><td>Vector search<span class="vi">Vector search (tìm kiếm vector)</span></td></tr>
<tr><td>A mix of exact codes and paraphrased wording<span class="vi">Kết hợp cả mã chính xác lẫn diễn đạt tự do</span></td><td>Hybrid search<span class="vi">Hybrid search (tìm kiếm kết hợp)</span></td></tr>
<tr><td>A mix, and the order of the top results matters<span class="vi">Kết hợp cả hai, và thứ tự các kết quả đứng đầu rất quan trọng</span></td><td>Hybrid search, and add the semantic ranker<span class="vi">Hybrid search, kết hợp thêm Semantic ranker</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>Two kinds of vector query in code<span class="vi">Hai loại truy vấn vector trong mã nguồn</span></h4>
<div class="tbl"><table><thead><tr><th>Class<span class="vi">Lớp (Class)</span></th><th>You send<span class="vi">Bạn gửi đi</span></th><th>Needs<span class="vi">Yêu cầu</span></th></tr></thead><tbody>
<tr><td>VectorizableTextQuery</td><td>Text. The service creates the embedding.<span class="vi">Văn bản. Dịch vụ tự tạo embedding.</span></td><td>A vectorizer on the index<span class="vi">Một vectorizer cấu hình trên index</span></td></tr>
<tr><td>VectorizedQuery</td><td>An embedding that you already created yourself<span class="vi">Một embedding do bạn đã tự tạo sẵn</span></td><td>Nothing extra<span class="vi">Không cần thêm gì</span></td></tr>
</tbody></table></div>
<p class="note">To restrict results, add an OData filter, for example filter="region eq 'EU'". The field must be filterable. A scoring profile is a separate feature that boosts results by field value or by how recent they are.<span class="vi">Để giới hạn kết quả, hãy thêm bộ lọc OData, ví dụ filter="region eq 'EU'". Trường đó phải có thuộc tính filterable. Scoring profile là một tính năng riêng giúp ưu tiên tăng điểm kết quả theo giá trị trường hoặc độ mới của tài liệu.</span></p></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"Policy questions mix exact clause numbers with paraphrased wording. You want the best grounding results. Which approach fits?" Hybrid search reranked by the semantic ranker.<span class="vi">"Các câu hỏi về chính sách pha trộn số điều khoản chính xác với cách diễn đạt tự do. Bạn muốn kết quả grounding tốt nhất. Cách tiếp cận nào phù hợp?" Hybrid search kết hợp xếp hạng lại bằng Semantic ranker.</span></li>
<li>"Complete the code for a keyword-plus-vector query on text you already embedded yourself, filtered to one region." Use VectorizedQuery for the vector and the filter parameter for the region.<span class="vi">"Hoàn thiện đoạn mã cho truy vấn kết hợp từ khóa và vector trên văn bản bạn đã tự tạo embedding, lọc theo một khu vực." Dùng VectorizedQuery cho vector và tham số filter cho khu vực.</span></li>
<li>"Which merge method does hybrid search use?" Reciprocal Rank Fusion.<span class="vi">"Hybrid search sử dụng phương pháp hợp nhất nào?" Reciprocal Rank Fusion (RRF).</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>Believing the semantic ranker can find documents that keyword search missed. It only reorders what was already returned.<span class="vi">Tin rằng Semantic ranker có thể tìm thấy các tài liệu mà keyword search đã bỏ sót. Nó chỉ sắp xếp lại những kết quả đã được trả về.</span></li>
<li>Using pure vector search for questions that contain exact codes. It can miss them.<span class="vi">Dùng vector search thuần túy cho câu hỏi có chứa mã số chính xác. Cách này có thể bỏ sót mã đó.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q28">d5-q28</a> · <a href="practice.html#Q-d5-c1">d5-c1</a> · <a href="{SR}hybrid-search-overview" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>

<section class="plain" id="p4">
<div class="eyebrow"><b>Lesson 4</b>Query and connect to agents<span class="vi">Bài 4 · Truy vấn và kết nối với agent</span></div>
<h2>Giving an agent a knowledge base, and who may use the search service<span class="vi">Cung cấp knowledge base cho agent và phân quyền dùng dịch vụ tìm kiếm</span></h2>
<p><b>The problem.</b> An agent often needs facts from more than one place, such as an index and a Blob container. You do not want to write the retrieval code for each place. A knowledge base gathers the sources behind one object and returns passages to the agent. Because it reads real data, the identities involved must have the right access, and no more than they need.<span class="vi"><b>Bài toán.</b> Một agent thường cần dữ liệu từ nhiều nơi khác nhau, như một search index và một Blob container. Bạn không muốn tự viết mã truy xuất cho từng nơi. Một knowledge base gom các nguồn này đứng sau một đối tượng duy nhất và trả các đoạn trích về cho agent. Vì nó đọc dữ liệu thật, các danh tính (identity) liên quan phải có đúng quyền cần thiết và không thừa quyền.</span></p>
""" + flow(
        node("Knowledge sources<span class=\"vi\">Nguồn tri thức</span>", "Index, Blob, OneLake, web and others.<span class=\"vi\">Index, Blob, OneLake, web và các nguồn khác.</span>", "n1"),
        node("Knowledge base<span class=\"vi\">Cơ sở tri thức</span>", "Retrieves across the sources. It was called a knowledge agent until November 2025.<span class=\"vi\">Truy xuất xuyên suốt các nguồn. Trước tháng 11/2025 được gọi là knowledge agent.</span>", "n2"),
        node("MCP endpoint<span class=\"vi\">Điểm cuối MCP</span>", "The agent connects here, using the project's managed identity. The tool is knowledge_base_retrieve.<span class=\"vi\">Agent kết nối vào đây bằng managed identity của project. Tên công cụ là knowledge_base_retrieve.</span>", "n3"),
        node("Agent<span class=\"vi\">Tác tử (Agent)</span>", "Receives passages and uses them to answer.<span class=\"vi\">Nhận các đoạn trích và dùng chúng để trả lời.</span>", "n5"),
    ) + """
<div class="box"><h4>What is generally available<span class="vi">Tính năng nào đã phát hành chính thức (GA)</span></h4>
<div class="tbl"><table><thead><tr><th>Feature<span class="vi">Tính năng</span></th><th>Status<span class="vi">Trạng thái</span></th></tr></thead><tbody>
<tr><td>Extractive retrieval, which returns passages taken from the sources<span class="vi">Extractive retrieval — trả về các đoạn trích nguyên gốc từ nguồn</span></td><td>Generally available<span class="vi">Đã phát hành chính thức (GA)</span></td></tr>
<tr><td>Query planning, answer synthesis and reasoning effort<span class="vi">Query planning (lập kế hoạch truy vấn), answer synthesis (tổng hợp câu trả lời) và reasoning effort</span></td><td>Preview<span class="vi">Bản xem trước (Preview)</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>Who gets which Azure AI Search role<span class="vi">Đối tượng nào nhận vai trò Azure AI Search nào</span></h4>
<div class="tbl"><table><thead><tr><th>The identity needs to<span class="vi">Danh tính cần thực hiện</span></th><th>Role<span class="vi">Vai trò (Role)</span></th></tr></thead><tbody>
<tr><td>Run queries only<span class="vi">Chỉ chạy truy vấn</span></td><td>Search Index Data Reader</td></tr>
<tr><td>Load documents into an index<span class="vi">Nạp tài liệu vào index</span></td><td>Search Index Data Contributor</td></tr>
<tr><td>Create indexes and indexers<span class="vi">Tạo các index và indexer</span></td><td>Search Service Contributor</td></tr>
</tbody></table></div>
<ul>
<li>Turn on role-based access on the search service. After that you can disable API keys.<span class="vi">Bật kiểm soát truy cập theo vai trò (RBAC) trên dịch vụ search. Sau đó bạn có thể tắt API keys.</span></li>
<li>Indexers reach data sources with the search service's managed identity.<span class="vi">Indexer truy cập các data source bằng managed identity của chính dịch vụ Azure AI Search.</span></li>
<li>For private data, use private endpoints and shared private links.<span class="vi">Với dữ liệu riêng tư, sử dụng private endpoints và shared private links.</span></li>
</ul></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"An agent must use an existing knowledge base over a search index and a Blob container. You are using only generally available features. What do you configure?" The knowledge base's MCP endpoint with extractive retrieval.<span class="vi">"Một agent phải dùng knowledge base có sẵn trên một search index và một Blob container. Bạn chỉ được dùng các tính năng GA. Bạn cấu hình gì?" MCP endpoint của knowledge base với chế độ extractive retrieval.</span></li>
<li>"An app's managed identity must run queries against an index and do nothing else. Which role?" Search Index Data Reader.<span class="vi">"Managed identity của một ứng dụng chỉ cần chạy truy vấn trên index và không làm gì khác. Gán vai trò nào?" Search Index Data Reader.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>Choosing answer synthesis when the question says generally available features only. It is in preview.<span class="vi">Chọn answer synthesis khi đề bài yêu cầu chỉ dùng tính năng GA. Tính năng này đang ở trạng thái preview.</span></li>
<li>Choosing file search for organisational knowledge. The knowledge base is the right tool.<span class="vi">Chọn file search cho kho tri thức tổ chức. Knowledge base mới là công cụ đúng.</span></li>
<li>Giving Search Service Contributor to something that must read data. That role manages objects, but it cannot query data.<span class="vi">Cấp Search Service Contributor cho đối tượng cần đọc dữ liệu. Vai trò đó chỉ quản lý đối tượng dịch vụ, không thể truy vấn dữ liệu.</span></li>
<li>Forgetting that an agent's Search tool is called by the project's identity, so that identity needs the right Search roles.<span class="vi">Quên rằng công cụ Search của agent được gọi bằng danh tính (managed identity) của project, nên danh tính đó cần được cấp đúng vai trò trên Search.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q30">d5-q30</a> · <a href="practice.html#Q-d5-s1">d5-s1</a> · <a href="practice.html#Q-d5-n2">d5-n2</a> · <a href="{L}agents/concepts/what-is-foundry-iq" target="_blank" rel="noopener">Microsoft Learn: knowledge bases</a> · <a href="{SR}search-security-rbac" target="_blank" rel="noopener">Microsoft Learn: search roles</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>

<section class="plain" id="p5">
<div class="eyebrow"><b>Lesson 5</b>Extract from documents<span class="vi">Bài 5 · Trích xuất dữ liệu từ tài liệu</span></div>
<h2>Content Understanding or Document Intelligence?<span class="vi">Chọn Content Understanding hay Document Intelligence?</span></h2>
<p><b>The problem.</b> Azure has two services for pulling data out of documents. Document Intelligence is the established service, with ready-made models for standard forms and custom models that you train on labelled examples. Content Understanding is the newer service, where you describe the fields you want and a language model finds them. Neither is the right answer for every job. The conditions in the question decide.<span class="vi"><b>Bài toán.</b> Azure có hai dịch vụ để trích xuất dữ liệu từ tài liệu. Document Intelligence là dịch vụ đã có từ lâu, cung cấp các mô hình dựng sẵn (prebuilt) cho biểu mẫu chuẩn và mô hình tùy chỉnh (custom) huấn luyện trên mẫu đã gán nhãn. Content Understanding là dịch vụ mới hơn, nơi bạn chỉ cần mô tả các trường cần lấy và mô hình ngôn ngữ sẽ tìm ra chúng. Không có dịch vụ nào đúng cho mọi bài toán; điều kiện trong đề bài sẽ quyết định lựa chọn.</span></p>
<div class="box"><h4>Decision picture<span class="vi">Sơ đồ quyết định</span></h4>
""" + flow(
        node("Must it run offline or on your own premises?<span class=\"vi\">Có bắt buộc chạy ngoại tuyến hoặc tại chỗ (on-premises) không?</span>", "Yes: use a Document Intelligence container.<span class=\"vi\">Có: dùng Document Intelligence container.</span>", "check"),
        node("Is it a standard form, such as an invoice, receipt or ID?<span class=\"vi\">Có phải biểu mẫu chuẩn như hóa đơn, biên lai hoặc giấy tờ tùy thân không?</span>", "Yes: use a Document Intelligence prebuilt model.<span class=\"vi\">Có: dùng Document Intelligence prebuilt model.</span>", "n2"),
        node("Are the layouts varied, with no time to label samples, or is the output for search (RAG)?<span class=\"vi\">Bố cục có đa dạng, không có thời gian gán nhãn mẫu, hoặc đầu ra dùng cho tìm kiếm (RAG) không?</span>", "Yes: use Content Understanding.<span class=\"vi\">Có: dùng Content Understanding.</span>", "n3"),
    ) + """
<p class="note">Read the questions from left to right and stop at the first yes.<span class="vi">Đọc các câu hỏi từ trái sang phải và dừng lại ở câu trả lời "Có" đầu tiên.</span></p></div>
<div class="tbl"><table><thead><tr><th></th><th>Document Intelligence</th><th>Content Understanding</th></tr></thead><tbody>
<tr><td><b>Best for<span class="vi">Phù hợp nhất cho</span></b></td><td>Standard forms, custom models trained on labelled samples, and offline containers<span class="vi">Biểu mẫu chuẩn, mô hình tùy chỉnh huấn luyện trên mẫu đã gán nhãn, và container chạy ngoại tuyến</span></td><td>Multimodal content, search and RAG, and fields that you define yourself<span class="vi">Nội dung đa phương thức (multimodal), tìm kiếm và RAG, cùng các trường dữ liệu do bạn tự định nghĩa</span></td></tr>
<tr><td><b>Offline<span class="vi">Chạy ngoại tuyến</span></b></td><td>Yes, in containers<span class="vi">Có, thông qua container</span></td><td>No. It is cloud-only.<span class="vi">Không. Chỉ chạy trên đám mây (cloud-only).</span></td></tr>
<tr><td><b>Needs labelled samples<span class="vi">Cần mẫu gán nhãn</span></b></td><td>Custom models do<span class="vi">Mô hình custom có cần</span></td><td>No<span class="vi">Không</span></td></tr>
<tr><td><b>Language model<span class="vi">Mô hình ngôn ngữ</span></b></td><td></td><td>Uses your language model deployments. The read and layout analyzers do not need them.<span class="vi">Dùng các bản triển khai mô hình ngôn ngữ (LLM deployment) của bạn. Riêng analyzer đọc (read) và bố cục (layout) không cần LLM.</span></td></tr>
<tr><td><b>Status<span class="vi">Trạng thái</span></b></td><td>Version 4.0 is generally available and is not deprecated<span class="vi">Phiên bản 4.0 đã GA và không hề bị khai tử (deprecated)</span></td><td>Newer service<span class="vi">Dịch vụ mới hơn</span></td></tr>
</tbody></table></div>
<div class="box"><h4>Two kinds of custom Document Intelligence model<span class="vi">Hai loại mô hình custom của Document Intelligence</span></h4>
<div class="tbl"><table><thead><tr><th>Model<span class="vi">Mô hình</span></th><th>Use it when<span class="vi">Dùng khi nào</span></th></tr></thead><tbody>
<tr><td>Custom template</td><td>The layout is fixed and always the same.<span class="vi">Bố cục cố định và luôn giống hệt nhau.</span></td></tr>
<tr><td>Custom neural</td><td>The documents are structured but the layout varies. As few as 5 labelled samples can be enough.<span class="vi">Tài liệu có cấu trúc nhưng bố cục thay đổi. Chỉ cần ít nhất 5 mẫu đã gán nhãn là có thể đủ.</span></td></tr>
</tbody></table></div></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"A remote site has no internet connection and must extract fields from standard invoices. Which service do you deploy?" Document Intelligence in a container.<span class="vi">"Một chi nhánh ở vùng xa không có kết nối internet và cần trích xuất các trường từ hóa đơn chuẩn. Bạn triển khai dịch vụ nào?" Document Intelligence chạy trong container.</span></li>
<li>"Does a Content Understanding custom analyzer meet the goal of on-site extraction with no cloud calls?" No. Content Understanding is cloud-only.<span class="vi">"Một Content Understanding custom analyzer có đáp ứng mục tiêu trích xuất tại chỗ không gọi lên cloud không?" Không. Content Understanding chỉ chạy trên cloud.</span></li>
<li>"Does an Azure AI Search indexer with the OCR skill meet that same goal?" No. Search is a cloud service that builds an index. It does not return invoice fields on-site.<span class="vi">"Một Azure AI Search indexer dùng OCR skill có đáp ứng mục tiêu đó không?" Không. Search là dịch vụ cloud dùng để xây index, không trả về các trường hóa đơn tại chỗ.</span></li>
<li>"True or false: Document Intelligence is deprecated." False. Version 4.0 is generally available.<span class="vi">"Đúng hay sai: Document Intelligence đã bị khai tử (deprecated)." Sai. Phiên bản 4.0 đang phát hành chính thức (GA).</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>Choosing the newest service every time. It fails when the question says offline.<span class="vi">Luôn chọn dịch vụ mới nhất trong mọi trường hợp. Cách này sẽ sai khi đề bài yêu cầu chạy ngoại tuyến (offline).</span></li>
<li>Thinking a custom neural model needs no labels. It still needs labelled samples.<span class="vi">Nghĩ rằng mô hình custom neural không cần nhãn. Nó vẫn cần các mẫu đã được gán nhãn.</span></li>
<li>Thinking the prebuilt layout analyzer in Content Understanding needs a language model deployment. It does not.<span class="vi">Nghĩ rằng prebuilt layout analyzer trong Content Understanding cần triển khai mô hình ngôn ngữ (LLM). Thực tế là không cần.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-q29">d5-q29</a> · <a href="practice.html#Q-d5-y2">d5-y2</a> · <a href="practice.html#Q-d5-s1">d5-s1</a> · <a href="practice.html#Q-d5-s2">d5-s2</a> · <a href="practice.html#Q-d5-s3">d5-s3</a> · <a href="{AS}content-understanding/choosing-right-ai-tool" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>

<section class="plain" id="p6">
<div class="eyebrow"><b>Lesson 6</b>Extract from documents<span class="vi">Bài 6 · Trích xuất dữ liệu từ tài liệu</span></div>
<h2>Content Understanding analyzers and their field methods<span class="vi">Bộ phân tích (Analyzer) trong Content Understanding và các phương thức trường</span></h2>
<p><b>The problem.</b> When you ask a language model to read a document, you want the same fields every time, in a form that code can use, and you want to know how sure the service is and where in the document each value came from. An analyzer is the definition that gives you this. You list the fields you want, and the analyzer returns each value with a confidence score and its source location.<span class="vi"><b>Bài toán.</b> Khi nhờ mô hình ngôn ngữ đọc tài liệu, bạn muốn lần nào cũng nhận được cùng bộ trường dữ liệu ở định dạng mà mã nguồn xử lý được, đồng thời biết dịch vụ tự tin đến mức nào và mỗi giá trị lấy từ vị trí nào trong tài liệu. Analyzer chính là định nghĩa mang lại điều đó: bạn liệt kê các trường cần lấy, và analyzer trả về từng giá trị kèm điểm tin cậy (confidence score) và vị trí nguồn.</span></p>
""" + flow(
        node("Choose a base<span class=\"vi\">Chọn nền tảng gốc</span>", "Start from a prebuilt analyzer such as prebuilt-document, or start blank.<span class=\"vi\">Bắt đầu từ một prebuilt analyzer như prebuilt-document, hoặc tạo mới từ đầu.</span>", "n1"),
        node("Add fields<span class=\"vi\">Thêm các trường</span>", "For each field give a name, a type and a method.<span class=\"vi\">Với mỗi trường, khai báo tên, kiểu dữ liệu và phương thức (method).</span>", "n2"),
        node("Analyze<span class=\"vi\">Phân tích</span>", "The call is long-running, so you poll until it finishes.<span class=\"vi\">Lệnh gọi chạy bất đồng bộ kéo dài (long-running), nên bạn phải kiểm tra định kỳ (poll) cho đến khi xong.</span>", "n3"),
        node("Read results<span class=\"vi\">Đọc kết quả</span>", "Each value comes with a confidence score and its source location.<span class=\"vi\">Mỗi giá trị đi kèm điểm tin cậy và vị trí nguồn trong tài liệu.</span>", "n5"),
    ) + """
<div class="box"><h4>The three methods<span class="vi">Ba phương thức (method) của trường</span></h4>
<div class="tbl"><table><thead><tr><th>Method<span class="vi">Phương thức</span></th><th>What the field gets<span class="vi">Giá trị trường nhận được</span></th><th>Use it when<span class="vi">Dùng khi nào</span></th></tr></thead><tbody>
<tr><td>extract</td><td>A value copied exactly as it appears in the document<span class="vi">Giá trị được sao chép nguyên văn như xuất hiện trong tài liệu</span></td><td>The value must appear word for word, such as a total or a date<span class="vi">Giá trị phải khớp nguyên từng từ/số, chẳng hạn tổng tiền hoặc ngày tháng</span></td></tr>
<tr><td>generate</td><td>A value written by the model, such as a summary<span class="vi">Giá trị do mô hình tự viết ra, ví dụ một đoạn tóm tắt</span></td><td>You want new text, not a copy<span class="vi">Bạn muốn sinh nội dung mới thay vì sao chép nguyên văn</span></td></tr>
<tr><td>classify</td><td>One label from a fixed set of categories that you list<span class="vi">Một nhãn duy nhất từ tập danh mục cố định do bạn liệt kê</span></td><td>Code must receive an exact label, such as invoice, receipt or contract<span class="vi">Mã nguồn cần nhận đúng một nhãn cố định, như invoice, receipt hoặc contract</span></td></tr>
</tbody></table></div>
<p class="note">A field definition looks like this: a field named total with type number and method extract, and a field named doc_kind with type string, method classify, and the list of categories.<span class="vi">Một định nghĩa trường sẽ có dạng như sau: trường tên total với kiểu number và method là extract; trường tên doc_kind với kiểu string, method là classify kèm danh sách các danh mục cố định.</span></p></div>
<div class="box"><h4>Using confidence<span class="vi">Sử dụng điểm tin cậy (confidence)</span></h4>
<p>Each result includes a confidence score. You can send results with low confidence to a person to check, and let high-confidence results go straight through.<span class="vi">Mỗi kết quả đều có điểm tin cậy. Bạn có thể chuyển các kết quả có độ tin cậy thấp cho con người kiểm tra, còn các kết quả có độ tin cậy cao thì cho đi thẳng qua quy trình tự động.</span></p></div>
<div class="box"><h4>What the exam asks<span class="vi">Đề thi thường hỏi gì</span></h4><ul>
<li>"An analyzer must label each document as invoice, receipt or contract and route it. What do you define?" A field that uses the classify method with the three categories.<span class="vi">"Một analyzer phải gắn nhãn mỗi tài liệu là invoice, receipt hoặc contract để điều hướng xử lý. Bạn định nghĩa gì?" Một trường dùng phương thức classify với đúng ba danh mục đó.</span></li>
<li>"Complete the field so the total is copied exactly from the document." Set the method to extract. For the document type field with a fixed list, set the method to classify.<span class="vi">"Hoàn thiện cấu hình trường để tổng tiền được chép nguyên văn từ tài liệu." Đặt method là extract. Với trường loại tài liệu theo danh sách cố định, đặt method là classify.</span></li>
<li>"How do you read the result of an analyze call?" The call is long-running, so you poll until it completes.<span class="vi">"Làm thế nào để đọc kết quả của một lệnh gọi analyze?" Vì lệnh gọi chạy kéo dài (long-running), bạn cần poll (hỏi trạng thái lặp lại) cho đến khi hoàn tất.</span></li>
</ul></div>
<div class="box trapbox"><h4>Mistakes to avoid<span class="vi">Những sai lầm cần tránh</span></h4><ul>
<li>Using generate when the value must appear exactly as in the document. A generated field is written by the model and is not copied. Use extract.<span class="vi">Dùng generate khi giá trị phải giống nguyên văn trong tài liệu. Trường generate do mô hình tự viết ra chứ không sao chép nguyên gốc. Hãy dùng extract.</span></li>
<li>Using generate for a label. The text may not match your categories, so code that routes on it can fail. Use classify.<span class="vi">Dùng generate cho nhãn phân loại. Văn bản sinh ra có thể không khớp danh mục của bạn, khiến logic điều hướng bị lỗi. Hãy dùng classify.</span></li>
</ul></div>
<p class="note">Practice: <a href="practice.html#Q-d5-n3">d5-n3</a> · <a href="practice.html#Q-d5-c2">d5-c2</a> · <a href="{AS}content-understanding/overview" target="_blank" rel="noopener">Microsoft Learn</a><span class="vi">Luyện tập với các câu hỏi trên và xem tài liệu Microsoft Learn.</span></p>
</section>
""".replace("{L}", L).replace("{AS}", AS).replace("{SR}", SR)
    return glossary
