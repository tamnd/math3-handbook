---
title: "Bài tập"
source: content/C7-combinatorial-optimization/04-flows-cuts/exercises.md
source_hash: "ffe4ce9a"
translator: agent
reviewed_by: ""
---

::: exercise exr:fcut-dual-four {level=1}
Một mạng có các cung $sa$ với khả năng thông qua 3, $sb$ với 1, $ab$ với 1, $at$ với 2 và $bt$ với 3. Hãy viết ra bài toán đối ngẫu @eq:fcut-dual. Tìm một luồng và một lát cắt có cùng giá trị. Sau đó tìm một nghiệm tối ưu của bài toán đối ngẫu không phải là một lát cắt.
:::

::: exercise exr:fcut-preflow-not-flow {level=1}
1. Hãy chạy @alg:fcut-push-relabel trên mạng gồm cung $sa$ có khả năng thông qua 2 và cung $at$ có khả năng thông qua 1. Sau bước nào thì đã biết một lát cắt nhỏ nhất? Khi đó tiền luồng có phải là một luồng không?
2. Cho $f$ là một tiền luồng có một hàm độ cao, và giả sử không đỉnh hoạt động nào tới được $t$ trong $D_f$. Chứng minh rằng các đỉnh không tới được $t$ trong $D_f$ tạo thành một lát cắt $s$-$t$ nhỏ nhất.
:::

::: exercise exr:fcut-tree-cut {level=1}
Cho $G$ là một cây với các khả năng thông qua dương và ít nhất hai đỉnh. Tìm $\lambda(G)$ và số lát cắt cực tiểu toàn cục của nó.
:::

::: exercise exr:fcut-two-decompositions {level=1}
Một mạng có các cung $sa$, $sb$, $ac$, $bc$, $cd$, $ce$, $dt$, $et$, và mỗi cung mang luồng 1. Tìm mọi cách phân tích luồng này thành các đường đi. Những cách nào chỉ có số nguyên?
:::

::: exercise exr:fcut-lower-bounds {level=2}
Trong một bài toán có chi phí, mỗi cung còn có một cận dưới: $\ell(a) \le f(a) \le u(a)$ với $0 \le \ell(a) < \infty$. Hãy đưa nó về @def:fcut-min-cost. Khi đó @eq:fcut-slack trở thành gì?
:::

::: exercise exr:fcut-shortest-path {level=2}
Cho $D$ có các chi phí mà không có chu trình âm, cho mọi khả năng thông qua là vô hạn, và cho $t \ne s$ tới được từ $s$. Chứng minh rằng chi phí nhỏ nhất của một luồng có giá trị 1 từ $s$ đến $t$ là khoảng cách $\delta(s, t)$. Điều gì xảy ra nếu $D$ có một chu trình âm?
:::

::: exercise exr:fcut-vertex-capacities {level=2}
Mỗi đỉnh $v \ne s, t$ có một khả năng thông qua $w(v)$, và mỗi đơn vị chạy qua $v$ tốn $q(v)$. Tìm một luồng rẻ nhất có giá trị $k$ từ $s$ đến $t$ bằng @def:fcut-min-cost. Chứng minh rằng có thể chọn luồng này nguyên nếu $k$ và mọi khả năng thông qua là số nguyên.
:::

::: exercise exr:fcut-three-numbers {level=2}
Cho $\lambda(x, y) = \lambda(y, x) \ge 0$ là các số cho các cặp của $n \ge 3$ đỉnh. Chứng minh rằng chúng là khả năng thông qua của các lát cắt nhỏ nhất của một đồ thị nào đó khi và chỉ khi với mỗi ba đỉnh, hai số nhỏ nhất trong ba số bằng nhau. Chứng minh rằng chỉ cần một cây.
:::

::: exercise exr:fcut-star {level=2}
Cho $n \ge 3$. Tìm mọi cây Gomory-Hu của đồ thị đầy đủ $K_n$ với mọi khả năng thông qua bằng 1.
:::

::: exercise exr:fcut-machines {level=2}
Công việc $i$ bắt đầu lúc $a_i$ và kết thúc lúc $b_i > a_i$. Sau công việc $i$, một máy cần thời gian $r_{ij} \ge 0$ trước khi có thể bắt đầu công việc $j$. Hãy tìm số máy ít nhất cho mọi công việc bằng một luồng có chi phí. Dùng @exr:fcut-lower-bounds. Số đó là bao nhiêu với các công việc từ 8 đến 10, 9 đến 11, 10 đến 12 và 11 đến 13, nếu mọi $r_{ij}$ là 1?
:::

::: exercise exr:fcut-planar {level=2}
Cho $G$ là một đồ thị phẳng đã vẽ, liên thông, với các khả năng thông qua $u \ge 0$, và cho $s \ne t$ nằm trên mặt ngoài của nó. Vẽ một cạnh mới $e_0 = st$ trong mặt ngoài. Cho $F_1$ và $F_2$ là hai mặt kề với $e_0$. Cho mỗi cạnh khác $e^*$ của đồ thị đối ngẫu (@def:kur-dual) độ dài $u(e)$, và xóa $e_0^*$. Chứng minh rằng $\lambda(s, t)$ là khoảng cách từ $F_1^*$ đến $F_2^*$.
:::

::: exercise exr:fcut-random-st {level=2}
Một đồ thị có các đỉnh $s$, $t$ và $v_1, \dots, v_{n-2}$ với $n \ge 7$. Mỗi $v_i$ có một cạnh đến $s$ với khả năng thông qua 3 và một cạnh đến $t$ với khả năng thông qua 1. Tìm lát cắt nhỏ nhất giữa $s$ và $t$, và chứng minh rằng @alg:fcut-contraction trả về nó với xác suất nhiều nhất là $(3/4)^{n-2}$. Vì sao điều này không mâu thuẫn với @thm:fcut-karger?
:::

::: exercise exr:fcut-random-trees {level=2 compute=true}
Hãy tạo các đồ thị ngẫu nhiên có mười đỉnh, trong đó mỗi cặp có một cạnh với xác suất $p$ và một khả năng thông qua ngẫu nhiên từ 1 đến 9. Tính các cây Gomory-Hu của 1000 đồ thị liên thông, với $p = 0.2, 0.3, 0.5$. Trung bình một cây có bao nhiêu nhãn khác nhau? Có bao nhiêu lần một đỉnh đơn lẻ nào đó là một lát cắt cực tiểu toàn cục?
:::

::: exercise exr:fcut-lean-cut {level=2 lean=true}
Cho $w(v, x) \ge 0$ là một trọng số cho mỗi cặp đỉnh có thứ tự, và cho lát cắt của $U$ là tổng của $w(v, x)$ trên $v \in U$ và $x \notin U$. Hãy chứng minh trong Lean rằng số này thỏa @eq:fcut-submodular.
:::

::: exercise exr:fcut-fifo {level=3}
Trong @alg:fcut-push-relabel, hãy giữ các đỉnh hoạt động trong một hàng đợi. Lấy đỉnh đầu tiên, đẩy và gán nhãn lại tại đó cho đến khi lượng dư của nó bằng 0, và đặt các đỉnh hoạt động mới vào cuối hàng đợi. Lượt thứ nhất xử lý các đỉnh hoạt động lúc bắt đầu, và mỗi lượt sau xử lý các đỉnh đã vào hàng đợi trong lượt trước đó. Chứng minh rằng có nhiều nhất $4n^2$ lượt. Suy ra rằng $O(nm + n^3)$ bước là đủ. Hãy theo dõi độ cao lớn nhất của một đỉnh hoạt động.
:::

::: exercise exr:fcut-tree-separation {level=3}
Cho $G = (V, E)$ là một đồ thị không có khuyên, và cho $x \in \mathbb{Q}^E$ có $x \ge 0$ và $x(E) = n - 1$. Hãy giải bài toán tách (@def:pldy-separation-problem) cho đa diện cây khung (@thm:spst-tree-polytope) bằng $n$ lần tính lát cắt nhỏ nhất. Hãy bắt đầu với $2x(E[U]) = \sum_{v \in U} x(\delta(v)) - x(\delta(U))$.
:::

::: exercise exr:fcut-alpha-cuts {level=3}
Cho $G$ như trong @thm:fcut-karger, và cho $r = 2\alpha$ là một số nguyên có $2 \le r \le n$. Chứng minh rằng $G$ có nhiều nhất $(2^{r-1} - 1) \binom{n}{r} \le n^{2\alpha}$ lát cắt với khả năng thông qua nhiều nhất là $\alpha \lambda(G)$. Hãy dừng phép co khi còn $r$ đỉnh.
:::

::: exercise exr:fcut-hu {level=4 source=hu1963}
Hai loại hàng dùng chung một đồ thị vô hướng $G$ với các khả năng thông qua hữu hạn $u \ge 0$. Loại thứ nhất đi từ $s_1$ đến $t_1 \ne s_1$, loại thứ hai từ $s_2$ đến $t_2 \ne s_2$. Cho mỗi cạnh một chiều. Hai loại hàng có các luồng $f_1, f_2$ với dấu bất kỳ và $\lvert f_1(e) \rvert + \lvert f_2(e) \rvert \le u(e)$. Cho $M$ là $u(\delta(U))$ nhỏ nhất của một tập $U$ tách cả hai cặp. Hãy chứng minh định lý Hu [@hu1963]: tổng lớn nhất của hai giá trị là $M$.

1. Chứng minh rằng tổng nhiều nhất là $M$.
2. Cho $k_1 = \min(\lambda(s_1, t_1), M)$ và $k_2 = M - k_1$. Chứng minh rằng $k_2 \le \lambda(s_2, t_2)$.
3. Chứng minh rằng có một luồng $f$ trong giới hạn của các khả năng thông qua, gửi đi $k_1$ tại $s_1$ và $k_2$ tại $s_2$, và mang $k_1$ đến $t_1$ và $k_2$ đến $t_2$. Ta không hỏi đơn vị nào đi đâu. Chứng minh rằng có một luồng $g$ thuộc loại này sau khi đổi chỗ $s_2$ và $t_2$.
4. Hãy xét $\frac12(f + g)$ và $\frac12(f - g)$. Có thể suy ra điều gì với các khả năng thông qua nguyên? Tìm một đồ thị với các khả năng thông qua nguyên mà ở đó các luồng nguyên không đạt tới $M$.
:::

## Cùng trao đổi

- *Dạy lại.* Hãy vẽ bản đồ với các khả năng thông qua của nó, và để ai đó tìm nhóm thị trấn yếu nhất. Sau đó dùng cây để giải thích vì sao bảy số trả lời được cả 28 câu hỏi.
- Trong thành phố của bạn, lát cắt hẹp nhất cho giao thông giữa hai quận nằm ở đâu? Phép đo nào sẽ kiểm chứng câu trả lời của bạn?
- Một thuật toán với các lựa chọn ngẫu nhiên sai một lần trong một triệu lần chạy. Khi nào như thế là đủ tốt, và khi nào bạn muốn có một chứng chỉ?
- Dự án: Lấy một mạng mà bạn quan sát được, chẳng hạn đường ống, dây cáp hoặc các tuyến xe buýt. Hãy ước lượng các khả năng thông qua, tính cây các lát cắt, và viết một trang về hai chỗ yếu nhất.
