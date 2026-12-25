---
title: "Đồ thị đi về đâu?"
source: content/D7-extremal-combinatorics/11-graph-limits/01-glim-opening.md
source_hash: "814cdb12"
translator: agent
reviewed_by: ""
---

## Ba dãy đồ thị

Vẽ ma trận kề của một đồ thị thành một hình vuông gồm các ô đen và trắng, ô đen ứng với một cạnh. @fig:glim-opening làm điều này cho ba loại đồ thị với $n = 10$, $30$ và $90$ đỉnh.

- (a) *Đồ thị ngẫu nhiên.* Mỗi cặp đỉnh là một cạnh với xác suất $\frac{1}{2}$, độc lập với các cặp khác.
- (b) *Đồ thị nửa gấp lại.* Đồ thị $F_n$ có các đỉnh $1, \dots, n$, và hai đỉnh khác nhau $i, j$ kề nhau nếu $i + j > n$. Tên này xuất phát từ [[half-graph|đồ thị nửa]] (half graph) của @sec:szrl-bounds, như @ex:glim-half-graph giải thích.
- (c) *Đồ thị lớn dần.* Các đỉnh $1, 2, \dots, n$ lần lượt xuất hiện. Khi đỉnh $j$ xuất hiện, nó được nối với mỗi đỉnh cũ hơn $i < j$ với xác suất $\frac{i}{j}$, độc lập với mọi lựa chọn khác.

Cả ba loại có cùng số cạnh, sai khác một sai số nhỏ. Với (a), ta đã biết điều này. Trong (c), đỉnh $j$ có trung bình $\frac{1}{j} (1 + 2 + \dots + (j-1)) = \frac{j - 1}{2}$ đỉnh kề cũ hơn, tức là một nửa số đỉnh cũ hơn. Trong (b), với $n$ chẵn, mỗi đỉnh $i \le \frac{n}{2}$ có $i$ đỉnh kề $n - i + 1, \dots, n$, và mỗi đỉnh $i > \frac{n}{2}$ có $i - 1$ đỉnh kề, vì không tính chính đỉnh $i$. Tổng các bậc là $\frac{n(n+1)}{2} - \frac{n}{2} = \frac{n^2}{2}$.

Trong các hình, nhiễu của từng ô biến mất khi $n$ tăng. Mắt ta thấy một màu xám đều trong (a), một tam giác đen trong (b), và trong (c) một màu xám, đậm ở gần đường chéo và nhạt ở hai góc. Ta tự nhiên muốn nói rằng các ma trận tiến đến một hàm trên hình vuông: hằng số $\frac{1}{2}$, hàm bằng 1 với $x + y \ge 1$ và bằng 0 nếu không, và hàm $\frac{\min(x, y)}{\max(x, y)}$. Giới hạn thứ nhất khớp với Chương 4: các đồ thị ngẫu nhiên là tựa ngẫu nhiên, và các đồ thị tựa ngẫu nhiên giống như một hằng số (@thm:szrl-quasirandom).

## Những số nào hội tụ?

Xét từng ô một, ma trận kề với các phần tử 0 và 1 không bao giờ gần hằng số $\frac{1}{2}$. Mỗi ô khác $\frac{1}{2}$ đúng $\frac{1}{2}$. Vì vậy ta phải nói rõ “tiến đến” nghĩa là gì. Có sẵn hai câu trả lời.

*Đếm các đồ thị nhỏ.* Chọn ngẫu nhiên ba đỉnh của $G$, có lặp lại, và hỏi xác suất để ba đỉnh đó tạo thành một tam giác. Với $n$ lớn, trong ba dãy ta tìm được các số
$$ \text{(a) } \frac{1}{8} , \qquad \text{(b) } \frac{1}{4} , \qquad \text{(c) } \frac{1}{6} . $$ {#eq:glim-three-triangles}
Vậy các tam giác phân biệt được ba dãy, còn các cạnh thì không. Trong (a), ba cạnh độc lập với nhau, và @sec:glim-graphons tính hai số còn lại dưới dạng tích phân. Tổng quát, ta có thể cố định một đồ thị nhỏ bất kỳ $H$ và xét tỉ lệ các ánh xạ từ $H$ vào $G$ biến cạnh thành cạnh. Ta có thể gọi một dãy đồ thị là hội tụ nếu mọi tỉ lệ này hội tụ.

*Nhìn vào các khối lớn.* Lấy các tập đỉnh $X$ và $Y$, rồi đếm các cạnh giữa hai tập đó. Trong (a), số cạnh này là $\frac{1}{2} \lvert X \rvert \lvert Y \rvert$ với một sai số nhỏ so với $n^2$, đồng thời cho mọi $X$ và $Y$ (@ex:szrl-random-graph). Ta có thể gọi một dãy là hội tụ nếu các đồ thị của dãy ngày càng khớp nhau trên mọi khối như vậy.

Thoạt nhìn, hai câu trả lời không giống nhau. Câu trả lời thứ nhất hỏi về các mẫu hình có ba hoặc bốn đỉnh, còn câu trả lời thứ hai hỏi về các tập chứa một phần lớn trong số tất cả các đỉnh. Ta sẽ chứng minh rằng hai câu trả lời là một (@thm:glim-equivalence). Đây là định lý chính của nửa đầu chương.

Còn một vấn đề nữa. Ma trận của một đồ thị phụ thuộc vào thứ tự các đỉnh, còn đồ thị thì không. Với một thứ tự ngẫu nhiên, hình (b) chỉ là nhiễu, giống như (a). Vì vậy hai hàm trên hình vuông phải được coi là cùng một giới hạn nếu hàm này trở thành hàm kia sau khi đổi thứ tự các điểm của $[0, 1]$. @sec:glim-cut-distance làm rõ điều này.

::: check chk:glim-opening
1. Vẽ ma trận của $F_4$, và đếm số cạnh của đồ thị này.
2. Trong đồ thị lớn dần (c), xác suất để các đỉnh $1, 2, 3$ tạo thành một tam giác là bao nhiêu?
3. Tại sao các ma trận của các đồ thị ngẫu nhiên không hội tụ đến hằng số $\frac{1}{2}$ trong $L^1$?
:::
