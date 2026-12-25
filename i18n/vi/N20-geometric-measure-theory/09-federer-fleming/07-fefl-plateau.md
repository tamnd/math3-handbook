---
title: "Bài toán Plateau"
source: content/N20-geometric-measure-theory/09-federer-fleming/07-fefl-plateau.md
source_hash: "ee0179bd"
translator: agent
reviewed_by: ""
---

Plateau nghiên cứu các màng xà phòng trong những khung dây [@plateau1873]. Một dạng toán học của câu hỏi của ông là tìm một mặt có diện tích nhỏ nhất với biên cho trước. Với các dòng, câu trả lời bây giờ rất ngắn.

::: definition def:fefl-minimizing (Dòng cực tiểu hóa khối lượng)
Một dòng nguyên $T$ có số chiều $m \ge 1$ với giá compact là một **dòng cực tiểu hóa khối lượng** nếu $\mathbf{M}(T) \le \mathbf{M}(T')$ với mỗi dòng nguyên $T'$ có giá compact và $\partial T' = \partial T$.
:::

::: theorem thm:fefl-plateau (Dòng nguyên có khối lượng nhỏ nhất) {lean="none: Mathlib has no currents"}
Cho $1 \le m \le n$, và cho $S$ là một dòng nguyên có số chiều $m - 1$ trên $\mathbb{R}^n$ với giá compact và $\partial S = 0$. Với $m = 1$, thay vào đó giả sử $S(1) = 0$. Khi đó có một dòng cực tiểu hóa khối lượng $T$ với $\partial T = S$. Giá của nó nằm trong bao lồi của $\operatorname{supp} S$.
:::

::: proof
Với $S = 0$, lấy $T = 0$. Cho $S \ne 0$, gọi $C$ là bao lồi của $\operatorname{supp} S$, vốn compact, và cho $a \in C$. Tập các phần lấp khác rỗng: với $m \ge 2$, nó chứa nón $C_a(S)$ theo @cor:curr-integral-cone. Với $m = 1$ và $S = \sum_i z_i [\![p_i]\!]$, nó chứa $\sum_i z_i [\![a, p_i]\!]$, vì $\sum_i z_i = S(1) = 0$.

Gọi $\mu$ là cận dưới đúng của khối lượng của các phần lấp là dòng nguyên có giá compact, và cho $T_j$ là các phần lấp với $\mathbf{M}(T_j) \to \mu$. Gọi $p \colon \mathbb{R}^n \to C$ là ánh xạ điểm gần nhất. Nó có hằng số Lipschitz $1$ và giữ yên $\operatorname{supp} S$. Theo @prop:curr-rectifiable-image và @prop:curr-lipschitz-image, ảnh $p_\# T_j$ là dòng nguyên, có biên $S$, có giá trong $C$, và có khối lượng không quá khối lượng của $T_j$. Vì vậy ta có thể giả sử $\operatorname{supp} T_j \subset C$.

Bây giờ các $T_j$ nằm trong một hình cầu, và $\mathbf{M}(T_j) + \mathbf{M}(\partial T_j)$ bị chặn, vì $\partial T_j = S$. Theo @thm:fefl-compactness, một dãy con hội tụ tới một dòng nguyên $T$ với $\mathbf{M}(T) \le \mu$. Giá của $T$ nằm trong $C$, và $\partial T = \lim \partial T_j = S$. Vậy $\mathbf{M}(T) = \mu$.
:::

Trong trường hợp $m = n$, phần lấp là duy nhất theo @cor:curr-constancy, và không có gì phải cực tiểu hóa. Thật ra *mỗi* dòng cực tiểu hóa khối lượng có giá nằm trong bao lồi (@exr:fefl-hull). Khoảng cách phẳng cũng cho thấy các giới hạn giữ tính chất này.

::: corollary cor:fefl-limits (Giới hạn của các dòng cực tiểu hóa khối lượng) {lean="none: Mathlib has no currents"}
Cho $T_j \in \mathcal{I}_m(B, K)$ với $m \ge 1$ là các dòng cực tiểu hóa khối lượng, và cho $T_j \to T$ theo nghĩa yếu. Khi đó $T$ cực tiểu hóa khối lượng, và $\mathbf{M}(T_j) \to \mathbf{M}(T)$.
:::

::: proof
Theo @thm:fefl-closure và @cor:fefl-weak-flat, $T$ là dòng nguyên và $T_j - T = A_j + \partial B_j$ với các dòng nguyên và $\mathbf{M}(A_j) \to 0$. Cho $X$ là một dòng nguyên có giá compact và $\partial X = \partial T$. Khi đó $\partial (X + A_j) = \partial T_j$. Do đó $\mathbf{M}(T_j) \le \mathbf{M}(X) + \mathbf{M}(A_j)$, và @eq:curr-lsc cho
$$ \mathbf{M}(T) \le \liminf_j \mathbf{M}(T_j) \le \limsup_j \mathbf{M}(T_j) \le \mathbf{M}(X) . $$
Vậy $T$ cực tiểu hóa khối lượng. Với $X = T$, cả bốn số đều bằng nhau.
:::

## Hai ví dụ

::: example ex:fefl-circles (Hai đường tròn)
Lấy các đường tròn đơn vị trong các mặt phẳng $x_3 = 0$ và $x_3 = h$, với định hướng ngược nhau. Ba phần lấp cạnh tranh nhau, như trong @fig:fefl-annulus. Hình trụ giữa chúng có diện tích $2\pi h$. Hai hình tròn phẳng có diện tích $2\pi \approx 6.2832$. Phần lấp thứ ba là một mặt dây xích, với bán kính $r(z) = c \cosh \frac zc$ tại độ cao $z$ so với mặt phẳng giữa. Nó cần một số $c$ với $c \cosh \frac{h}{2c} = 1$, và diện tích của nó là
$$ 2\pi \int_{-h/2}^{h/2} r \, \sqrt{1 + r'^2} \, dz = 2\pi c \int_{-h/2}^{h/2} \cosh^2 \frac zc \, dz = \pi \Big( c^2 \sinh \frac hc + c h \Big) . $$ {#eq:fefl-catenoid}
Với $h = 1$, nghiệm lớn hơn là $c = 0.8483$, và diện tích là $5.992$. Số này nhỏ hơn diện tích của hai hình tròn. Với $h = 1.2$, nghiệm đó là $c = 0.7451$, và diện tích $7.000$ thì lớn hơn. Vậy phần lấp tốt nhất trong ba phần lấp đổi hình dạng ở giữa hai khoảng cách này. @exr:fefl-catenoid tìm ra vị trí đó.

Bây giờ hãy cho cả hai đường tròn *cùng một* định hướng, sao cho $S(x_1 \, dx^2) = 2\pi$. Khi đó mỗi phần lấp có $T(dx^1 \wedge dx^2) = 2\pi$, nên $\mathbf{M}(T) \ge 2\pi$, và hai hình tròn cực tiểu hóa khối lượng với mọi $h > 0$. Hình trụ không phải là phần lấp. Khi $h \to 0$, hai hình tròn tiến tới một hình tròn với số bội $2$.
:::

::: figure fig:fefl-annulus {fig=n20-fefl-annulus width=0.95}
(a) Hai đường tròn nhìn từ bên cạnh, với mặt dây xích ở giữa và hai hình tròn phẳng. (b) Diện tích của ba phần lấp theo khoảng cách $h$. Đường cong của mặt dây xích kết thúc ở chỗ không còn mặt dây xích nào vừa nữa.
:::

::: example ex:fefl-square (Hai cặp đoạn thẳng)
Cho $S = [\![(1, 0)]\!] + [\![(0, 1)]\!] - [\![(0, 0)]\!] - [\![(1, 1)]\!]$ là bốn đỉnh của hình vuông đơn vị với dấu đan nhau. Hai cạnh nằm ngang lấp $S$, và hai cạnh thẳng đứng cũng vậy (@fig:fefl-square). Cả hai đều có khối lượng $2$. Không phần lấp nào có khối lượng nhỏ hơn. Để thấy điều này, gọi $u(x)$ là khoảng cách từ $x$ tới tập $\{(0, 0), (1, 1)\}$. Nó có hằng số Lipschitz $1$, và $S(u) = 1 + 1 - 0 - 0 = 2$. Với các hàm được làm trơn $u_\varepsilon$ ta có $|du_\varepsilon| \le 1$, nên mỗi phần lấp có $\mathbf{M}(T) \ge T(du_\varepsilon) = S(u_\varepsilon) \to 2$. Vậy nghiệm của @thm:fefl-plateau không phải lúc nào cũng duy nhất.
:::

::: figure fig:fefl-square {fig=n20-fefl-square width=0.95}
Bốn điểm với dấu đan nhau, và hai phần lấp có khối lượng nhỏ nhất. (a) Cặp nằm ngang. (b) Cặp thẳng đứng.
:::

Lập luận cuối chứng minh một cận dưới cho mọi đối thủ bằng một hàm. Mục tiếp theo mở rộng nó cho mọi số chiều.

## Những gì định lý không nói

::: pitfall pit:fefl-plateau (Khối lượng nhỏ nhất không phải là màng xà phòng)
@thm:fefl-plateau cho một dòng nguyên. Nó không nói rằng giá của dòng này là một mặt trơn, và @ex:fefl-cusp cho thấy một giá kỳ dị. Nó không nói gì về kiểu tôpô. Douglas [@douglas1931] và Radó [@rado1930] giải một bài toán khác: họ cực tiểu hóa diện tích trong các ảnh của một hình tròn. Một dòng có thể dùng các quai hoặc nhiều mảnh, nên diện tích của nó có thể nhỏ hơn. Các màng xà phòng cũng không nằm trong phạm vi của định lý. Ba màng có thể gặp nhau dọc theo một cạnh với các góc bằng nhau, và không cách chọn định hướng nào với số bội $1$ làm cho cạnh đó biến mất khỏi biên. Reifenberg [@reifenberg1960] xét các tập thay cho các dòng. Chương 10 có một loại mặt yếu không cần định hướng.
:::

Khối lượng đếm cả số bội. Với số bội thực, định lý tương tự có một chứng minh ngắn hơn: tính compact yếu và @eq:curr-lsc là đủ. Nhưng nghiệm có thể trải ra. Trong @ex:fefl-square, trung bình của hai cặp cũng có khối lượng $2$, với số bội $\frac12$ trên cả bốn cạnh.

::: check chk:fefl-plateau
1. Cho $S = 2 [\![q]\!] - 2 [\![p]\!]$. Những dòng nào có số chiều $1$ cực tiểu hóa khối lượng với biên $S$?
2. Chứng minh của @thm:fefl-plateau dùng việc ánh xạ điểm gần nhất giữ yên $\operatorname{supp} S$ ở đâu?
3. Với hai đường tròn định hướng ngược nhau cách nhau một khoảng $h = 0.5$, mặt dây xích có diện tích $3.108$. So sánh nó với hình trụ và hai hình tròn.
:::
