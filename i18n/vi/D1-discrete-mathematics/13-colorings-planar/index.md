---
title: Tô màu và đồ thị phẳng
source: content/D1-discrete-mathematics/13-colorings-planar/index.md
source_hash: "e7734489"
translator: agent
reviewed_by: ""
---

Cho một bản đồ các nước, hãy tô màu nó sao cho hai nước có chung biên giới có màu khác nhau. Bạn cần bao nhiêu màu? Năm 1852 F. Guthrie hỏi liệu bốn màu có đủ cho mọi bản đồ hay không. Câu trả lời cần 124 năm và cần tới máy tính. Chương này chứng minh rằng năm màu là đủ.

::: figure fig:map-coloring {fig=d1-map-coloring width=0.95}
Một bản đồ gồm mười một nước và đồ thị của nó. (a) Bản đồ được tô bằng bốn màu; hai nước có chung biên giới có màu khác nhau. (b) Một đỉnh cho mỗi nước và một cạnh cho mỗi đoạn biên giới chung. Nước có màu 4 tiếp giáp năm nước khác, và năm nước này tạo thành một chu trình lẻ bao quanh nó, nên ba màu là không đủ.
:::

@fig:map-coloring cho thấy bước đầu tiên: một bản đồ trở thành một đồ thị, với một đỉnh cho mỗi nước và một cạnh cho mỗi đoạn biên giới chung. Khi đó một cách tô màu bản đồ là một cách tô màu các đỉnh trong đó hai đầu mút của mỗi cạnh có màu khác nhau. Tô màu có nghĩa với mọi đồ thị, và nó mô tả nhiều bài toán lập kế hoạch.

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

Bạn cần Chương 9: [[simple-graph|đồ thị đơn]] (@def:simple-graph), [[vertex-degree|bậc]] (@def:degree), [[subgraph|đồ thị con]] (@def:subgraph), [[bipartite-graph|đồ thị hai phía]] (@def:bipartite-graph) và phép đếm bắt tay @thm:handshake. Bạn cần Chương 10: đường đi, chu trình và đồ thị liên thông (@def:path, @def:cycle, @def:connected), và tiêu chuẩn chu trình lẻ cho đồ thị hai phía (@thm:bipartite-odd-cycle). Mục 5 dùng cây và lá của cây từ Chương 11 (@def:tree, @prop:tree-two-leaves). Mục 8 dùng cặp ghép từ Chương 12 (@def:matching). Từ F1 bạn cần [[function|hàm]] và [[proof-by-induction|chứng minh bằng quy nạp]]. Mục 5 phát biểu định lý đường cong Jordan mà không chứng minh.
