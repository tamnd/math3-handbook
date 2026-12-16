---
title: "Bài tập"
source: content/D12-algorithms/11-np-reductions/exercises.md
source_hash: "d4aa44f7"
translator: agent
reviewed_by: ""
---

::: exercise exr:npc-encode-graph {level=1}
Viết chu trình 4 đỉnh với các đỉnh 0, 1, 2, 3 dưới dạng một mã ma trận kề và dưới dạng một danh sách cạnh ở dạng nhị phân, với số đỉnh đứng đầu. Mỗi mã có bao nhiêu bit? Đưa ra một xâu không là mã của đồ thị nào theo mỗi cách mã hóa.
:::

::: exercise exr:npc-certificates-hand {level=1}
Đưa ra các chứng chỉ cho các thể hiện có sau, và nói bộ kiểm chứng kiểm tra gì với mỗi thể hiện. Các thể hiện là CLIQUE với đồ thị của @fig:npc-complement và $k = 2$; HAM-CYCLE với đồ thị bù $\overline G$ của hình đó; SUBSET-SUM với $(7, 11, 13, 17, 19;\ 50)$; COMPOSITE với 221.
:::

::: exercise exr:npc-reduce-hand {level=1}
Áp dụng phép quy dẫn của @prop:npc-independent-clique cho đường đi có các đỉnh 1, 2, 3, 4, 5 và $k = 3$. Vẽ $\overline G$, tìm một clique gồm 3 đỉnh trong nó, và kiểm tra rằng đó là một tập độc lập của đường đi.
:::

::: exercise exr:npc-unary-subset-sum {level=2}
Cho UNARY-SUBSET-SUM là SUBSET-SUM với mọi số được viết ở dạng đơn phân, như $1^{a_1} 0 1^{a_2} 0 \cdots 0 1^t$. Chỉ ra rằng nó thuộc P. Vì sao điều này không cho thấy SUBSET-SUM thuộc P?
:::

::: exercise exr:npc-divisor-search {level=2}
Cho DIVISOR là tập các cặp $(x, y)$ các số ở dạng nhị phân sao cho $x$ có một ước $d$ với $2 \le d \le y$. Chỉ ra rằng DIVISOR thuộc NP. Chỉ ra rằng một thủ tục quyết định DIVISOR tìm được phân tích thừa số nguyên tố của $x$ với $O((\log x)^2)$ lần gọi.
:::

::: exercise exr:npc-preorder {level=2}
Chỉ ra rằng $A \le_p A$ với mọi $A$. Chỉ ra rằng nếu $A \in \mathrm{P}$ và $B$ không là $\emptyset$ cũng không là $\{0, 1\}^*$, thì $A \le_p B$. Vì sao $B$ phải khác cả hai tập này?
:::

::: exercise exr:npc-union-intersection {level=2}
Chỉ ra rằng NP đóng dưới phép hợp và phép giao: nếu $A, B \in \mathrm{NP}$, thì $A \cup B$ và $A \cap B$ thuộc NP. Chỉ ra điều tương tự cho P.
:::

::: exercise exr:npc-search-ham {level=2}
Cho $D$ quyết định HAM-CYCLE. Đưa ra một thuật toán tìm một chu trình Hamilton của $G$, khi có một chu trình như vậy, với nhiều nhất $m + 1$ lần gọi $D$ cho một đồ thị có $m$ cạnh. Chứng minh rằng các cạnh còn lại ở cuối tạo thành một chu trình Hamilton.
:::

::: exercise exr:npc-one-tape {level=3}
Chỉ ra rằng một máy Turing có $k$ băng chạy trong thời gian $t(n) \ge n$ có thể được mô phỏng bởi một máy một băng trong thời gian $O(t(n)^2)$. Gợi ý: giữ $k$ băng trên một băng trong $k$ rãnh, với một dấu tại vị trí của mỗi đầu đọc. Cho một bước của phép mô phỏng quét qua phần đã dùng của băng hai lần.
:::

::: exercise exr:npc-space {level=3}
Một máy làm việc trong không gian đa thức nếu nó ghé thăm nhiều nhất $p(n)$ ô trên các đầu vào độ dài $n$. Chỉ ra rằng phép tìm kiếm của @thm:npc-np-in-exp làm việc trong không gian đa thức, sao cho mọi bài toán trong NP được quyết định trong không gian đa thức. Vì sao thời gian không cho thấy điều tương tự?
:::

::: exercise exr:npc-p-np-conp {level=3}
Chỉ ra rằng nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{NP} = \mathrm{coNP}$. Chỉ ra thêm rằng nếu một bài toán NP-đầy đủ nào đó thuộc coNP, thì $\mathrm{NP} = \mathrm{coNP}$.
:::

::: exercise exr:npc-halting {level=3}
Cho HALT là tập các cặp $(M, x)$ sao cho máy Turing $M$ dừng trên đầu vào $x$. Chỉ ra rằng HALT là NP-khó. Gợi ý: với $A \in \mathrm{NP}$ có một bộ kiểm chứng $V$, ánh xạ $x$ tới một máy thử mọi chứng chỉ cho $x$ và dừng khi có một chứng chỉ dùng được.
:::

::: exercise exr:npc-edmonds-paper {level=4 source=edmonds1965}
Edmonds [@edmonds1965] giải thích trong một đoạn ngoài lề ý ông muốn nói gì về một thuật toán hiệu quả, hay tốt. Đọc đoạn đó. Phát biểu khái niệm của ông và các lý do của ông cho nó, và so sánh nó với lớp P. Sau đó giải thích vì sao công thức Tutte-Berge cho kích thước của một cặp ghép lớn nhất cho các chứng chỉ ngắn cho cả hai câu trả lời của “$G$ có một cặp ghép gồm $k$ cạnh không?”. Vậy bài toán này thuộc $\mathrm{NP} \cap \mathrm{coNP}$ ngay cả khi không có thuật toán của ông.
:::

::: exercise exr:npc-hartmanis-paper {level=4 source=hartmanis1965}
Hartmanis và Stearns [@hartmanis1965] định nghĩa các lớp bài toán theo thời gian của các máy Turing nhiều băng. Đọc định nghĩa của họ về một lớp độ phức tạp thời gian và định lý phân cấp của họ. Phát biểu định lý, và giải thích vì sao nó cho thấy P là một tập con thực sự của EXP.
:::

::: exercise exr:npc-ladner-paper {level=4 source=ladner1975}
Ladner [@ladner1975] dựng một bài toán trong NP không thuộc P cũng không NP-đầy đủ khi $\mathrm{P} \ne \mathrm{NP}$. Đọc cách dựng. Tập này trùng với một bài toán NP-đầy đủ trên một số khoảng độ dài đầu vào và rỗng trên các khoảng khác, và các khoảng được chọn bởi một phép tính chậm. Giải thích vì sao mọi máy thời gian đa thức thất bại trên một khoảng nào đó, vì sao mọi phép quy dẫn từ bài toán NP-đầy đủ thất bại trên một khoảng nào đó, và vì sao tập này vẫn thuộc NP.
:::

::: exercise exr:npc-fortnow-paper {level=4 source=fortnow2009}
Fortnow [@fortnow2009] mô tả một thế giới trong đó $\mathrm{P} = \mathrm{NP}$, và một vài cách tiếp cận để chứng minh $\mathrm{P} \ne \mathrm{NP}$ cùng các rào cản mà chúng gặp phải. Tóm tắt mô tả của ông về thế giới đó, và liệt kê các cách tiếp cận cùng các lý do khiến mỗi cách chưa thành công. Cách nào trong số chúng gặp rào cản của @sec:npc-conp, của Baker, Gill và Solovay?
:::

::: exercise exr:npc-adder-compute {level=2 compute=true}
Viết một máy Turing cộng hai số nhị phân, và chạy nó bằng `Run` từ `examples/D12/np`. Đặt đầu vào theo cột: mỗi vị trí một ký hiệu, bắt đầu từ vị trí có nghĩa nhỏ nhất, chứa hai bit của vị trí đó. Đếm số bước với mọi cặp số $n$ bit, với $n \le 7$. Sau đó so sánh với một máy một băng nhận đầu vào dưới dạng $x + y$, hai số nối tiếp nhau: số bước của nó tăng thế nào?
:::
