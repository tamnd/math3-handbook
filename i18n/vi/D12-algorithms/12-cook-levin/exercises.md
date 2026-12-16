---
title: "Bài tập"
source: content/D12-algorithms/12-cook-levin/exercises.md
source_hash: "a3cc94b2"
translator: agent
reviewed_by: ""
---

::: exercise exr:ckl-satisfy {level=1}
Tìm mọi phép gán thỏa mãn $(x_1 \vee x_2 \vee \neg x_3) \wedge (\neg x_1 \vee x_3) \wedge (\neg x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2)$. Sau đó chạy @alg:ckl-dpll trên công thức này, với các biến theo thứ tự $x_1, x_2, x_3$ và giá trị 1 được thử trước.
:::

::: exercise exr:ckl-graph-hand {level=1}
Vẽ đồ thị $G_\varphi$ của @sec:ckl-independent-set cho $\varphi = (x_1 \vee x_2 \vee x_3) \wedge (\neg x_1 \vee \neg x_2 \vee x_3) \wedge (x_1 \vee \neg x_2 \vee \neg x_3)$. Đếm số cạnh của nó, tìm một tập độc lập gồm ba đỉnh, và đọc ra một phép gán. Cho ba đỉnh, mỗi đỉnh trong một tam giác, không độc lập.
:::

::: exercise exr:ckl-subset-sum-hand {level=1}
Viết các số và đích của phép quy dẫn của @thm:ckl-subset-sum cho ví dụ xuyên suốt (@ex:ckl-running), với các cột theo thứ tự của @fig:ckl-subset-sum. Tìm một tập con có tổng $t$ cho phép gán $x_1 = x_2 = 1$, $x_3 = 0$.
:::

::: exercise exr:ckl-two-occurrences {level=2}
Chỉ ra rằng CNF-SAT thuộc P với các công thức mà mỗi biến xuất hiện trong nhiều nhất hai mệnh đề tuyển. Gợi ý: nếu $x$ xuất hiện trong một mệnh đề tuyển $C$ và $\neg x$ trong một mệnh đề tuyển $D$, thay hai mệnh đề tuyển bằng một.
:::

::: exercise exr:ckl-colour-search {level=2}
Cho $D$ là một thủ tục quyết định 3-COLOURING. Đưa ra một thuật toán tìm một phép tô màu của một đồ thị với ba màu, khi có một phép tô màu như vậy, với nhiều nhất $n(n-1)/2 + 1$ lời gọi $D$.
:::

::: exercise exr:ckl-bin-packing {level=2}
Chỉ ra rằng PARTITION quy dẫn về SUBSET-SUM. BIN-PACKING hỏi $k$ đồ vật có kích thước $s_1, \dots, s_k$ có xếp vừa vào $b$ thùng, mỗi thùng có sức chứa $C$, không. Chỉ ra rằng nó là NP-đầy đủ.
:::

::: exercise exr:ckl-ham-path {level=2}
HAM-PATH hỏi một đồ thị có một đường đi qua mọi đỉnh của nó không. Chỉ ra rằng HAM-CYCLE quy dẫn về HAM-PATH, sao cho HAM-PATH là NP-đầy đủ. Gợi ý: sao một đỉnh, và thêm hai đỉnh mới có bậc 1.
:::

::: exercise exr:ckl-start-clauses {level=2}
Cho $V$ là một bộ kiểm chứng, $x = 1$, $p(1) = 2$ và $T = 5$. Viết các mệnh đề tuyển của nhóm 2 trong chứng minh của @thm:ckl-cook-levin. Có bao nhiêu cách điền hàng 0 thỏa mãn nhóm 1 và 2, và chúng ứng với những chứng chỉ nào?
:::

::: exercise exr:ckl-three-cells {level=3}
Cho hai cấu hình có các hàng trùng nhau ở các ô $j$ và $j + 1$ nhưng có các cấu hình kế tiếp khác nhau ở ô $j$. Kết luận rằng một cửa sổ cũng phải chứa ô $j - 1$. Sau đó cho các bước chuyển của $M$ cũng giữ đầu đọc tại chỗ, với $D = \mathrm{S}$. Thay đổi quy tắc $\nu$ và chứng minh của @lem:ckl-windows cho các bước chuyển này.
:::

::: exercise exr:ckl-set-cover {level=3}
SET-COVER hỏi, với một tập hữu hạn $U$, các tập con $S_1, \dots, S_r$ của $U$ và một số $k$, có $k$ tập con có hợp bằng $U$ không. DOMINATING-SET hỏi một đồ thị có một tập $D$ gồm $k$ đỉnh sao cho mọi đỉnh nằm trong $D$ hoặc có một láng giềng trong $D$ không. Chỉ ra rằng cả hai đều là NP-đầy đủ, bằng các phép quy dẫn từ VERTEX-COVER.
:::

::: exercise exr:ckl-planar {level=3}
Một khối ghép chỗ cắt là một đồ thị phẳng $H$, được vẽ với bốn đỉnh $N$, $E$, $S$, $W$ theo thứ tự này trên mặt ngoài của nó. Mọi phép tô màu của $H$ với ba màu cho $N$ và $S$ cùng một màu và $E$ và $W$ cùng một màu. Mọi cách chọn màu như vậy cho bốn đỉnh đều mở rộng được thành một phép tô màu của $H$. Một khối ghép như vậy tồn tại [@garey1976]. Dùng nó để chỉ ra rằng 3-COLOURING vẫn là NP-đầy đủ với đồ thị phẳng.
:::

::: exercise exr:ckl-four-occurrences {level=3}
Chỉ ra rằng 3-SAT vẫn là NP-đầy đủ với các công thức mà mỗi biến xuất hiện trong nhiều nhất bốn mệnh đề tuyển. Gợi ý: thay các lần xuất hiện của một biến bằng các biến mới mà một chu trình các phép kéo theo làm cho bằng nhau. Để viết một phép kéo theo thành một mệnh đề tuyển gồm ba literal, thêm một biến mà một công thức nhỏ buộc phải sai.
:::

::: exercise exr:ckl-integer-programs {level=3}
0-1 INTEGER-PROGRAMMING hỏi, với một ma trận nguyên $A$ và một vectơ nguyên $b$, có một vectơ $x$ với các thành phần trong $\{0, 1\}$ thỏa mãn $Ax \ge b$ không. Chỉ ra rằng nó là NP-đầy đủ.
:::

::: exercise exr:ckl-cook-paper {level=4 source=cook1971}
Cook [@cook1971] chứng minh rằng mọi tập được chấp nhận bởi một máy không tất định trong thời gian đa thức đều quy dẫn về các hằng đúng ở dạng chuẩn tuyển. Đọc bài báo. So sánh khái niệm phép quy dẫn của ông với $\le_p$ của Chương 11, và tập các hằng đúng của ông với CNF-SAT. Nêu tên các tập khác mà ông chứng minh là khó như vậy.
:::

::: exercise exr:ckl-karp-paper {level=4 source=karp1972}
Karp [@karp1972] quy dẫn SATISFIABILITY về CLIQUE, và tính thỏa được với nhiều nhất ba literal trong mỗi mệnh đề tuyển về CHROMATIC NUMBER. Đọc hai phép quy dẫn này, và so sánh chúng với @prop:ckl-independent-set và @thm:ckl-colouring. Sau đó so sánh phép quy dẫn của ông về 0-1 INTEGER PROGRAMMING với @exr:ckl-integer-programs.
:::

::: exercise exr:ckl-levin-paper {level=4 source=levin1973}
Levin [@levin1973] định nghĩa các bài toán tìm kiếm phổ dụng. Đọc ghi chú này. Phát biểu một bài toán tìm kiếm theo nghĩa của ông là gì, và điều gì làm một bài toán là phổ dụng. So sánh điều này với các bài toán quyết định NP-đầy đủ và với @thm:npc-search-decision.
:::

::: exercise exr:ckl-tovey-paper {level=4 source=tovey1984}
Tovey [@tovey1984] chứng minh rằng một công thức của 3-SAT mà mỗi biến xuất hiện trong nhiều nhất ba mệnh đề tuyển luôn thỏa được. Đọc chứng minh, và viết nó bằng định lý Hall về đồ thị hai phía. Giải thích chứng minh tìm một phép gán thỏa mãn trong thời gian đa thức như thế nào.
:::

::: exercise exr:ckl-threshold {level=2 compute=true}
Chạy `SatisfiableFraction` với $n = 10$, $20$ và $40$ biến, với 400 công thức ở mỗi tỉ số $r = 2, 2.5, \dots, 7$. Vẽ tỉ lệ các công thức thỏa được theo $r$ cho mỗi $n$, và đo thời gian cho mỗi công thức. Sự sụt giảm nằm ở đâu, và nó thay đổi thế nào theo $n$?
:::
