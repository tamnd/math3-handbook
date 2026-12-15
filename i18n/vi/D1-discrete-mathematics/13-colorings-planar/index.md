---
title: Tô màu và đồ thị phẳng
source: content/D1-discrete-mathematics/13-colorings-planar/index.md
source_hash: "709d2452"
translator: agent
reviewed_by: ""
---

Cho một bản đồ các nước, hãy tô màu nó sao cho hai nước có chung biên giới có màu khác nhau. Bạn cần bao nhiêu màu? Năm 1852 F. Guthrie tô màu một bản đồ các hạt của nước Anh và thấy rằng bốn màu là đủ. Ông hỏi liệu bốn màu có đủ cho mọi bản đồ hay không. Câu hỏi này cần 124 năm để được trả lời, và lời giải cần tới máy tính. Chương này chứng minh rằng năm màu là đủ, và xây dựng các công cụ cho chứng minh đó.

::: figure fig:map-coloring {fig=d1-map-coloring width=0.95}
Một bản đồ gồm mười một nước và đồ thị của nó. (a) Bản đồ được tô bằng bốn màu; hai nước có chung biên giới có màu khác nhau. (b) Một đỉnh cho mỗi nước và một cạnh cho mỗi đoạn biên giới chung. Nước có màu 4 tiếp giáp năm nước khác, và năm nước này tạo thành một chu trình lẻ bao quanh nó, nên ba màu là không đủ.
:::

@fig:map-coloring cho thấy bước đầu tiên: một bản đồ trở thành một đồ thị. Mỗi nước là một đỉnh, và một cạnh nối hai nước có chung biên giới. Khi đó một cách tô màu bản đồ là một cách tô màu các đỉnh của đồ thị trong đó hai đầu mút của mỗi cạnh có màu khác nhau. Tô màu có nghĩa với mọi đồ thị, và nó mô tả nhiều bài toán lập kế hoạch. Các kỳ thi của một trường học phải được xếp vào các ca thi sao cho không học sinh nào có hai môn thi cùng lúc. Các đài phát thanh trong một vùng cần các tần số sao cho các đài ở gần nhau không gây nhiễu cho nhau. Trong mỗi trường hợp các màu là các ca, và câu hỏi là bạn cần ít nhất bao nhiêu màu.

Nửa đầu của chương nghiên cứu tô màu của mọi đồ thị. Ta định nghĩa sắc số, số màu ít nhất, và chặn nó từ dưới bằng các clique và từ trên bằng một thuật toán tham lam. Các đồ thị tô được bằng hai màu là các đồ thị hai phía, và các chu trình lẻ là vật cản. Định lý Brooks, được phát biểu mà không chứng minh, làm tốt hơn cận tham lam một đơn vị trong hầu hết các trường hợp. Nửa sau nghiên cứu đồ thị của các bản đồ, tức là các đồ thị phẳng. Công thức Euler $v - e + f = 2$ khống chế số cạnh và số mặt của chúng. Nó cho thấy $K_5$ và $K_{3,3}$ không phẳng, và mỗi đồ thị phẳng có một đỉnh bậc nhỏ. Từ đó một phép quy nạp ngắn cho sáu màu, và một phép đổi màu dọc theo các xích Kempe cho năm màu. Chương kết thúc với tô màu cạnh, tức là lịch thi đấu của một giải đấu.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm sắc số của các đồ thị nhỏ, với một cách tô màu cho cận trên và một clique hoặc một chu trình lẻ cho cận dưới;
- chạy thuật toán tô màu tham lam, chứng minh cận $\chi(G) \le \Delta(G) + 1$, và giải thích vì sao thứ tự các đỉnh có ảnh hưởng;
- chứng minh rằng một đồ thị tô được bằng 2 màu khi và chỉ khi nó không có chu trình lẻ, và phát biểu định lý Brooks;
- chứng minh công thức Euler $v - e + f = 2$ cho các đồ thị phẳng đã vẽ liên thông bằng quy nạp theo số cạnh;
- dùng cận $e \le 3v - 6$ để chứng minh rằng $K_5$ và $K_{3,3}$ không phẳng;
- chứng minh định lý năm màu bằng các xích Kempe, và kể lịch sử của định lý bốn màu;
- tô màu các cạnh của một đồ thị đầy đủ có số đỉnh chẵn bằng một lịch thi đấu vòng tròn.

## Kiến thức cần có

Bạn cần Chương 9: [[simple-graph|đồ thị đơn]] (@def:simple-graph), [[vertex-degree|bậc]] (@def:degree), [[subgraph|đồ thị con]] (@def:subgraph), [[bipartite-graph|đồ thị hai phía]] (@def:bipartite-graph) và phép đếm bắt tay @thm:handshake. Bạn cần Chương 10: đường đi, chu trình và đồ thị liên thông (@def:path, @def:cycle, @def:connected), và định lý nói rằng một đồ thị là hai phía khi và chỉ khi nó không có chu trình lẻ (@thm:bipartite-odd-cycle). Mục 5 dùng cây và lá của cây từ Chương 11 (@def:tree, @prop:tree-two-leaves). Mục 8 dùng cặp ghép từ Chương 12 (@def:matching). Từ F1 bạn cần [[function|hàm]] và [[proof-by-induction|chứng minh bằng quy nạp]]. Mục 5 dùng một sự kiện về các đường cong trong mặt phẳng, định lý đường cong Jordan, mà ta phát biểu và không chứng minh.
