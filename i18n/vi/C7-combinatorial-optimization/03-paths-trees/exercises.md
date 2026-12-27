---
title: "Bài tập"
source: content/C7-combinatorial-optimization/03-paths-trees/exercises.md
source_hash: "b82122ab"
translator: agent
reviewed_by: ""
---

::: exercise exr:spst-one-negative {level=1}
Một đồ thị có hướng có các cung $s \to a$ với chi phí 2, $s \to b$ với chi phí 6, $a \to b$ với chi phí 3, $b \to a$ với chi phí $-2$, $b \to t$ với chi phí 2 và $a \to t$ với chi phí 7. Tìm một đường đi ngắn nhất từ $s$ đến $t$, và một thế chấp nhận được chứng minh điều đó. Những cung nào chặt?
:::

::: exercise exr:spst-mean-shift {level=1}
Mọi cung của một đồ thị có hướng có chu trình đều đắt thêm 1. Điều gì xảy ra với $\mu^*$ và với các chu trình có trung bình nhỏ nhất? Các đường đi ngắn nhất từ $s$ đến $t$ có giữ nguyên không?
:::

::: exercise exr:spst-two-guesses {level=1}
Trên lưới gồm mọi điểm nguyên, mỗi điểm có các cung với chi phí 1 đến bốn điểm kề của nó. Một phép tìm kiếm đi từ $s = (0, 0)$ đến $t = (10, 10)$. Một ước đoán là khoảng cách theo chiều ngang cộng với khoảng cách theo chiều dọc đến $t$, ước đoán kia là khoảng cách theo đường thẳng. Cả hai có được phép không? Với mỗi ước đoán, hãy quyết định xem điểm $(-1, 0)$ có được hoàn tất không.
:::

::: exercise exr:spst-k4 {level=1}
Đa diện cây khung của đồ thị đầy đủ trên bốn đỉnh có bao nhiêu góc? Với mỗi góc, hãy đếm số bất đẳng thức chặt trong các bất đẳng thức cho những tập có ba đỉnh.
:::

::: exercise exr:spst-max-potential {level=2}
1. Chứng minh rằng giá trị lớn nhất và giá trị nhỏ nhất của hai thế chấp nhận được, lấy tại từng đỉnh, là các thế chấp nhận được.
2. Cho mỗi đỉnh tới được từ $s$ và cho $t$ tới được từ mỗi đỉnh, không có chu trình âm. Trong mọi thế chấp nhận được có $\pi(s) = 0$ và $\pi(t) = \delta(s, t)$, hãy tìm thế lớn nhất và thế nhỏ nhất.
:::

::: exercise exr:spst-ratio {level=2}
Cho $C$ và $T$ là các số nguyên dương. Cho một đồ thị có hướng có $n$ đỉnh và có chu trình. Mỗi cung $a$ có một chi phí nguyên với $\lvert c(a) \rvert \le C$ và một thời gian nguyên $\tau(a)$ với $1 \le \tau(a) \le T$. Thương của một chu trình là chi phí của nó chia cho thời gian của nó. Hãy tìm một chu trình có thương nhỏ nhất bằng $O(1 + \log(nCT))$ phép thử xem có chu trình âm hay không.
:::

::: exercise exr:spst-uniform {level=2}
Cho $n \ge 2$. Chứng minh rằng vectơ có $x_e = 2/n$ với mỗi cạnh nằm trong đa diện cây khung của $K_n$. Trong các bất đẳng thức cho những tập có ít nhất hai đỉnh, bất đẳng thức nào chặt? Viết $x$ thành một tổ hợp lồi của các cây khung.
:::

::: exercise exr:spst-ring-corners {level=2}
Cho $G$ là một chu trình có $n \ge 3$ cạnh. Chứng minh rằng các ràng buộc của bài toán nới lỏng theo lát cắt @eq:spst-cut-relaxation có nghĩa là $x \ge 0$ và $x_e + x_f \ge 1$ với hai cạnh bất kỳ $e \ne f$. Tìm mọi góc của tập đa diện này.
:::

::: exercise exr:spst-dimension {level=2}
Cho $G$ là một đồ thị liên thông không có khuyên, với $n \ge 2$ đỉnh, $m$ cạnh và $b$ khối (@def:kcon-block). Chứng minh rằng đa diện cây khung có số chiều $m - b$. Hãy bắt đầu với một khối. Bạn có thể dùng sự kiện là hai cạnh bất kỳ của một khối nằm trên một chu trình chung, trong đó hai cạnh song song cũng tạo thành một chu trình.
:::

::: exercise exr:spst-free-root {level=2}
Tìm một cây có hướng từ gốc rẻ nhất của một đồ thị có hướng khi gốc được chọn tự do, bằng một lần chạy của @alg:spst-edmonds-arborescence chứ không phải bằng $n$ lần chạy. Làm sao bạn nhận ra rằng không gốc nào dùng được?
:::

::: exercise exr:spst-acyclic {level=2}
Cho $D$ là một đồ thị có hướng không có chu trình, và cho mỗi đỉnh $v \ne r$ có ít nhất một cung đi vào. Chứng minh rằng $D$ có một cây có hướng từ gốc $r$, rằng các cung rẻ nhất đi vào các đỉnh tạo thành một cây rẻ nhất, và đếm mọi cây có hướng từ gốc rẻ nhất.
:::

::: exercise exr:spst-menger {level=2}
Cho $r \ne t$ là hai đỉnh của một đồ thị có hướng. Hãy suy ra từ @thm:spst-disjoint-arborescences rằng có $k$ đường đi từ $r$ đến $t$ không có cung chung khi và chỉ khi có ít nhất $k$ cung đi vào mỗi tập $U$ có $t \in U$ và $r \notin U$. Hãy thêm các cung xuất phát từ $t$.
:::

::: exercise exr:spst-path-polyhedron {level=2}
Cho $t \ne s$ tới được từ $s$, và cho $H$ là bao lồi của các vectơ liên thuộc của những đường đi từ $s$ đến $t$ không lặp lại đỉnh. Chứng minh rằng các ràng buộc trong @eq:spst-cut-program mô tả tập tất cả các vectơ $p + q$ với $p \in H$ và $q \ge 0$. Các góc của tập này là gì?
:::

::: exercise exr:spst-few-cuts {level=3}
Chứng minh rằng chứng minh của @thm:spst-arborescence cần nhiều nhất $2n - 3$ tập có $y_U \ne 0$, với $n \ge 2$. Với mỗi $n \ge 2$, hãy tìm một đồ thị có hướng mà trên đó thuật toán dùng đúng $2n - 3$ tập.
:::

::: exercise exr:spst-forest-system {level=3}
Cho $G = (V, E)$ là một đồ thị, liên thông hay không. Chứng minh rằng hệ $x \ge 0$, $x(E[U]) \le \lvert U \rvert - 1$ với mọi $U \subseteq V$ khác rỗng là nguyên đối ngẫu hoàn toàn, và nó mô tả bao lồi của các vectơ liên thuộc của các rừng của $G$. Hãy bắt đầu với thuật toán Kruskal cho chi phí lớn nhất.
:::

::: exercise exr:spst-tree-facets {level=3}
Cho $G = (V, E)$ là một đồ thị liên thông có $n \ge 3$ đỉnh, không có khuyên, không có cạnh song song và không có đỉnh cắt. Cho $2 \le \lvert U \rvert < n$. Chứng minh rằng bất đẳng thức $x(E[U]) \le \lvert U \rvert - 1$ xác định một mặt tối đa của đa diện cây khung khi và chỉ khi đồ thị $(U, E[U])$ liên thông, không có đỉnh cắt, và $G - U$ liên thông. Hãy dùng @exr:spst-dimension.
:::

::: exercise exr:spst-frank {level=4 source=frank1979}
Một *rừng có hướng từ gốc* (branching) của một đồ thị có hướng là một tập cung không chứa chu trình và có nhiều nhất một cung đi vào mỗi đỉnh. Cho $k \ge 1$. Chứng minh rằng các cung của $D = (V, A)$ phủ được bằng $k$ rừng có hướng từ gốc khi và chỉ khi

- có nhiều nhất $k$ cung đi vào mỗi đỉnh, và
- có nhiều nhất $k(\lvert U \rvert - 1)$ cung có cả hai đầu trong $U$, với mỗi $U \subseteq V$ khác rỗng.

Hãy thêm một gốc $r$ vào $D$, với số cung thích hợp từ $r$ đến mỗi đỉnh.
:::

::: exercise exr:spst-random-potentials {level=2 compute=true}
Hãy tạo các ước đoán ngẫu nhiên cho phép tìm kiếm từ A đến G trên bản đồ. Với mỗi thị trấn, chọn một số nguyên ngẫu nhiên $q(u)$ từ 0 đến 39, rồi đặt $\pi(v) = \min_u (q(u) + \delta(u, v))$. Vì sao $\pi$ là một thế chấp nhận được, và ước đoán nào ứng với nó? Hãy chạy phép tìm kiếm với nhiều ước đoán như vậy và đếm số thị trấn được hoàn tất. Vì sao không bao giờ có ít hơn bốn?
:::

::: exercise exr:spst-lean-potential {level=2 lean=true}
Hãy chứng minh trong Lean cho một hành trình $p$ từ $s$ đến $t$ trong một đồ thị đơn: nếu $\pi(w) - \pi(v) \le c(v, w)$ với mọi đỉnh kề nhau $v$ và $w$, thì $\pi(t) - \pi(s)$ nhiều nhất bằng chi phí của $p$. Hãy định nghĩa chi phí của một hành trình bằng đệ quy.
:::

## Cùng trao đổi

- *Dạy lại.* Hãy dựng tấm lưới của bản đồ bằng dây, hoặc vẽ cả hai hình của @fig:spst-opening. Giải thích vì sao các dây chùng không nằm trên đường đi ngắn nhất nào.
- Một chương trình chỉ đường biết khoảng cách theo đường thẳng đến đích. Những con đường nào làm cho ước đoán này kém, và một chương trình có thể lưu thêm điều gì để ước đoán tốt hơn?
- Khi nào bạn thích một chứng chỉ mà bạn kiểm tra được bằng tay hơn một chương trình đã được thử một triệu lần?
- Dự án: Tìm các con đường và thời gian đi lại giữa mười nơi mà bạn biết. Tính các khoảng cách từ nhà bạn và một mạng đường rẻ nhất, rồi viết một trang với một chứng minh cho mỗi con số trong hai con số ấy.
