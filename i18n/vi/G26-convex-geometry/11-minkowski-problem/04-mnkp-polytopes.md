---
title: "Đa diện lồi có các mặt tối đa cho trước"
source: content/G26-convex-geometry/11-minkowski-problem/04-mnkp-polytopes.md
source_hash: "83a4e909"
translator: agent
reviewed_by: ""
---

## Phát biểu

Minkowski giải bài toán cho các đa diện lồi trước tiên. Một độ đo tập trung trên hữu hạn điểm là một danh sách pháp tuyến và diện tích, và hai điều kiện của Mục 11.2 trở thành các điều kiện đặt cho danh sách này.

::: theorem thm:mnkp-polytopes (Định lý Minkowski cho các đa diện lồi) {lean="none: Mathlib không có các mặt của đa diện lồi và không có độ đo diện tích mặt"}
Cho $n \ge 2$, cho $u_1, \dots, u_m$ là các vectơ đơn vị đôi một khác nhau sinh ra $\mathbb{R}^n$, và cho $a_1, \dots, a_m > 0$ thỏa mãn
$$ \sum_{i=1}^m a_i u_i = 0 . $$ {#eq:mnkp-balance}
Khi đó có một đa diện lồi $P$ có điểm trong mà các mặt tối đa có các pháp tuyến ngoài là $u_1, \dots, u_m$, không hơn không kém, và có các diện tích là $a_1, \dots, a_m$. Nghĩa là $S_P = \sum_i a_i \delta_{u_i}$. Đa diện lồi này là duy nhất, sai khác một phép tịnh tiến.
:::

Theo Mục 11.2, các giả thiết này cũng là cần. Tính duy nhất là @thm:mnkp-uniqueness, nên ta chỉ phải chứng minh sự tồn tại. Chứng minh gồm bốn bước.

1. Với các số $h = (h_1, \dots, h_m)$, lập đa diện lồi $P(h)$ có các pháp tuyến $u_i$ và các số tựa $h_i$.
2. Thể tích $V(h)$ của $P(h)$ thuộc lớp $C^1$, và các đạo hàm riêng của nó là diện tích các mặt tối đa.
3. Tìm giá trị lớn nhất của $V$ trên tập các $h$ thỏa mãn $\sum_i a_i h_i = 1$ và $h \ge 0$.
4. Quy tắc Lagrange làm cho diện tích các mặt tối đa tỉ lệ với các $a_i$, và một phép vị tự hoàn tất chứng minh.

## Đa diện lồi có các pháp tuyến cố định

Giữ $u_1, \dots, u_m$ và $a_1, \dots, a_m$ như trong @thm:mnkp-polytopes. Với $h \in \mathbb{R}^m$, đặt
$$ P(h) = \{ x \in \mathbb{R}^n : \langle x, u_i \rangle \le h_i \text{ với } i = 1, \dots, m \}, \qquad V(h) = \operatorname{vol}(P(h)) , $$
và đặt $f_i(h) = |P(h) \cap H_i|_{n-1}$, trong đó $H_i = \{ x : \langle x, u_i \rangle = h_i \}$. Gọi $\Omega$ là tập các $h$ mà $P(h)$ có điểm trong.

Tập $P(h)$ bị chặn. Thật vậy, cho $x \in P(h)$. Theo @eq:mnkp-balance, với mỗi $j$,
$$ a_j \langle x, u_j \rangle = - \sum_{i \ne j} a_i \langle x, u_i \rangle \ge - \sum_{i \ne j} a_i h_i , $$
nên $|\langle x, u_j \rangle| \le c(h) = \max_j \big( |h_j| + a_j^{-1} \sum_i a_i |h_i| \big)$ với mọi $j$. Vì các $u_j$ sinh ra $\mathbb{R}^n$, hàm $x \mapsto \max_j |\langle x, u_j \rangle|$ là một chuẩn. Trên mặt cầu đơn vị compact, chuẩn này không nhỏ hơn một số $\gamma > 0$, nên nó không nhỏ hơn $\gamma |x|$ với mọi $x$. Vậy $|x| \le c(h)/\gamma$. Giao của hữu hạn nửa không gian đóng, nếu bị chặn, là một đa diện lồi (@thm:pltp-main), nên $P(h)$ là một đa diện lồi hoặc rỗng.

Với $h \in \Omega$, các mặt tối đa của $P(h)$ nằm trong số các tập $P(h) \cap H_i$, theo phần 2 của @thm:pltp-facets, và một mặt tối đa có pháp tuyến $u_i$ bằng $P(h) \cap H_i$. Nếu $u_i$ không phải là pháp tuyến của mặt tối đa nào, thì $P(h) \cap H_i$ rỗng hoặc là một mặt có số chiều nhỏ hơn $n - 1$, và $f_i(h) = 0$. Vậy @eq:mixv-polytope-measure cho
$$ S_{P(h)} = \sum_{i=1}^m f_i(h) \, \delta_{u_i}, \qquad h_{P(h)}(u_i) = h_i \text{ khi } f_i(h) > 0 . $$ {#eq:mnkp-fixed-normals}
Cùng với @eq:mnkp-defining, điều này cho, với $h \in \Omega$ và mọi vật thể lồi $Q$,
$$ n V(P(h)[n-1], Q) = \sum_i f_i(h) \, h_Q(u_i), \qquad n V(h) = \sum_i f_i(h) \, h_i . $$ {#eq:mnkp-sum-formula}

::: lemma lem:mnkp-volume-derivative (Đạo hàm của thể tích) {lean="none: Mathlib không có các mặt của đa diện lồi và không có thể tích hỗn hợp"}
Tập $\Omega$ mở, ánh xạ $h \mapsto P(h)$ liên tục trên $\Omega$ theo mêtric Hausdorff, và $V$ thuộc lớp $C^1$ trên $\Omega$ với
$$ \frac{\partial V}{\partial h_i}(h) = f_i(h) \qquad (i = 1, \dots, m) . $$
:::

::: proof
*Tính liên tục.* Cho $h \in \Omega$ và gọi $z$ là một điểm trong của $P(h)$. Khi đó $\delta = \min_i (h_i - \langle z, u_i \rangle) > 0$. Đặt $g_i = h_i - \langle z, u_i \rangle$, nên $P(h) - z = P(g)$. Cho $|h_i' - h_i| \le t < \delta$ với mọi $i$, và đặt $g_i' = h_i' - \langle z, u_i \rangle$. Vì $t \le (t/\delta) g_i$,
$$ (1 - t/\delta) g_i \le g_i' \le (1 + t/\delta) g_i \quad \text{với mọi } i . $$
Vì $P(cg) = cP(g)$ với $c > 0$, ta được $(1 - t/\delta) P(g) \subseteq P(g') \subseteq (1 + t/\delta) P(g)$. Vậy $P(h')$ có điểm trong, $\Omega$ mở, và khoảng cách giữa $P(h')$ và $P(h)$ không quá $(t/\delta) \max_{x \in P(g)} |x|$, đại lượng này dần tới $0$ cùng với $t$.

*Các diện tích liên tục.* Cho $h^k \to h$ trong $\Omega$. Theo tính liên tục vừa chứng minh và phần 5 của @thm:mixv-area-measure, $S_{P(h^k)} \to S_{P(h)}$ yếu. Chọn $r > 0$ nhỏ hơn mọi khoảng cách $|u_i - u_j|$, $i \ne j$, và đặt $\varphi_j(u) = \max(0, 1 - |u - u_j|/r)$. Khi đó $\varphi_j$ liên tục, $\varphi_j(u_j) = 1$ và $\varphi_j(u_i) = 0$ khi $i \ne j$. Theo @eq:mnkp-fixed-normals, $f_j(h^k) = \int \varphi_j \, dS_{P(h^k)} \to \int \varphi_j \, dS_{P(h)} = f_j(h)$.

*Đạo hàm.* Cho $h, h' \in \Omega$, $P = P(h)$ và $Q = P(h')$. Theo @eq:mnkp-sum-formula và $h_Q(u_i) \le h_i'$,
$$ n V(P[n-1], Q) = \sum_i f_i(h) h_Q(u_i) \le n V(h) + \sum_i (h_i' - h_i) f_i(h) , $$
$$ n V(Q[n-1], P) = \sum_i f_i(h') h_P(u_i) \le n V(h') - \sum_i (h_i' - h_i) f_i(h') . $$
Đặt $p = V(h)^{1/n}$, $q = V(h')^{1/n}$, $D = \frac1n \sum_i (h_i' - h_i) f_i(h)$ và $D' = \frac1n \sum_i (h_i' - h_i) f_i(h')$. Bất đẳng thức thứ nhất của Minkowski (@thm:mixv-first) cho $V(P[n-1], Q) \ge p^{n-1} q$ và $V(Q[n-1], P) \ge q^{n-1} p$. Vậy $p^{n-1} q \le p^n + D$ và $q^{n-1} p \le q^n - D'$, tức là
$$ \frac{D'}{q^{n-1}} \le q - p \le \frac{D}{p^{n-1}} . $$
Bây giờ đặt $h' = h + \varepsilon e_i$ với $\varepsilon \ne 0$ nhỏ. Khi đó $D = \varepsilon f_i(h)/n$ và $D' = \varepsilon f_i(h + \varepsilon e_i)/n$. Theo tính liên tục, $q \to p$ và $f_i(h + \varepsilon e_i) \to f_i(h)$ khi $\varepsilon \to 0$. Chia cho $\varepsilon$ (và đổi chiều các bất đẳng thức khi $\varepsilon < 0$), ta được $(q - p)/\varepsilon \to f_i(h) / (n p^{n-1})$. Vì $V(h') - V(h) = q^n - p^n = (q - p) \sum_{j=0}^{n-1} q^j p^{n-1-j}$, ta có
$$ \frac{\partial V}{\partial h_i}(h) = \frac{f_i(h)}{n p^{n-1}} \cdot n p^{n-1} = f_i(h) . $$
Các đạo hàm riêng tồn tại và liên tục trên tập mở $\Omega$, nên $V$ thuộc lớp $C^1$ trên đó (@thm:c1-implies-differentiable).
:::

## Chứng minh sự tồn tại

::: proof
*Giá trị lớn nhất.* Đặt $A = \{ h \in \mathbb{R}^m : h_i \ge 0 \text{ với mọi } i, \ \sum_i a_i h_i = 1 \}$, một đơn hình compact. Mỗi $P(h)$ với $h \in A$ chứa $0$. Ta chứng minh rằng $V$ nửa liên tục trên trên $A$. Cho $h^k \to h$ trong $A$ và $t > 0$. Với $k$ đủ lớn, ta có $h^k \le h + t \mathbf{1}$, trong đó $\mathbf{1} = (1, \dots, 1)$, nên $V(h^k) \le V(h + t\mathbf{1})$. Khi $t \downarrow 0$, các tập $P(h + t\mathbf{1})$ giảm dần tới $P(h)$, nên thể tích của chúng dần tới $V(h)$ (@thm:salg-continuity). Vậy $\limsup_k V(h^k) \le V(h)$. Một hàm nửa liên tục trên đạt giá trị lớn nhất trên một tập compact, nên $V$ đạt giá trị lớn nhất tại một điểm $h^* \in A$ nào đó. Với $c = 1/\sum_i a_i$, điểm $c\mathbf{1}$ nằm trong $A$, và $P(c\mathbf{1})$ chứa hình cầu $cB$. Vậy $V^* = V(h^*) \ge V(c\mathbf{1}) > 0$.

*Một điểm cực đại ở phần trong.* Gọi $x_0$ là một điểm trong của $P(h^*)$ và đặt $h_i' = h_i^* - \langle x_0, u_i \rangle$. Khi đó $P(h') = P(h^*) - x_0$, nên $V(h') = V^*$ và mọi $h_i' > 0$, vì $0$ là một điểm trong của $P(h')$. Theo @eq:mnkp-balance, $\sum_i a_i h_i' = 1 - \langle x_0, \sum_i a_i u_i \rangle = 1$. Vậy $h' \in A$, và $V$ đạt giá trị lớn nhất trên $A$ tại $h'$.

*Lagrange.* Đặt $U = \Omega \cap \{ h : h_i > 0 \text{ với mọi } i \}$, một tập mở chứa $h'$, và $g(h) = \sum_i a_i h_i$. Các điểm của $U$ thỏa mãn $g(h) = 1$ đều nằm trong $A$, nên $V$ có một cực đại địa phương tại $h'$ trên $\{ h \in U : g(h) = 1 \}$. Các hàm $V$ và $g$ thuộc lớp $C^1$ trên $U$ theo @lem:mnkp-volume-derivative, và $\nabla g = (a_1, \dots, a_m) \ne 0$. Theo @thm:lagrange-one-constraint, có một số $\lambda$ sao cho $f_i(h') = \lambda a_i$ với mọi $i$. Theo @eq:mnkp-sum-formula,
$$ n V^* = \sum_i f_i(h') h_i' = \lambda \sum_i a_i h_i' = \lambda , $$
nên $\lambda = n V^* > 0$.

*Phép vị tự.* Đặt $P = \lambda^{-1/(n-1)} P(h')$. Theo @eq:mnkp-fixed-normals và phần 4 của @prop:mnkp-area-measure, $S_P = \lambda^{-1} \sum_i \lambda a_i \delta_{u_i} = \sum_i a_i \delta_{u_i}$. Mọi $a_i > 0$, nên mỗi $u_i$ là pháp tuyến của một mặt tối đa của $P$.
:::

Bài toán tìm giá trị lớn nhất này có ý nghĩa riêng của nó. Gọi $P_0$ là lời giải. Theo @eq:mnkp-defining, $n V(P_0[n-1], L) = \sum_i a_i h_L(u_i)$ với mọi vật thể lồi $L$, và tổng này là $\sum_i a_i h_i$ khi $L = P(h)$ và mỗi $u_i$ là pháp tuyến của một mặt tối đa. Vậy chứng minh tìm vật thể có thể tích lớn nhất khi $V(P_0[n-1], L)$ có giá trị cố định. Theo @thm:mixv-first và trường hợp dấu bằng xảy ra của nó, vật thể này là một ảnh vị tự của $P_0$. Vậy bài toán tìm giá trị lớn nhất chính là bất đẳng thức thứ nhất của Minkowski đọc theo chiều ngược lại.

::: example ex:mnkp-triangle-max (Các số tốt nhất cho một tam giác)
Cho $T = \operatorname{conv}\{ 0, (2, 0), (0, 1) \}$, với các pháp tuyến $u_1 = (0, -1)$, $u_2 = (-1, 0)$, $u_3 = (1, 2)/\sqrt5$ và các độ dài cạnh $a = (2, 1, \sqrt5)$ (@ex:mixv-triangle-measure). Với $h \in A$,
$$ P(h) = \{ (x, y) : y \ge -h_1, \; x \ge -h_2, \; x + 2y \le \sqrt5 h_3 \} . $$
Đây là một tam giác vuông có đỉnh góc vuông $(-h_2, -h_1)$. Cạnh góc vuông nằm ngang có độ dài $\sqrt5 h_3 + 2h_1 + h_2 = 1$, và cạnh góc vuông thẳng đứng có độ dài $\frac12(\sqrt5 h_3 + h_2) + h_1 = \frac12$. Vậy $V(h) = \frac14$ với mọi $h \in A$, và $V$ đạt giá trị lớn nhất tại mọi điểm của $A$. Các diện tích là $f(h) = (1, \frac12, \frac{\sqrt5}{2}) = \frac12 a$, nên $\lambda = \frac12 = 2V^*$, và $P = 2P(h)$ là một ảnh tịnh tiến của $T$.
:::

Ở đây $V$ là hằng trên $A$ vì ba pháp tuyến trong mặt phẳng không để lại tự do nào ngoài các phép tịnh tiến, và số chiều của $A$ là $2$, bằng số chiều của các phép tịnh tiến. Khi có nhiều pháp tuyến hơn, $A$ lớn hơn tập các phép tịnh tiến, và $V$ không còn là hằng: giá trị lớn nhất chỉ đạt được ở một phần của $A$. @fig:mnkp-level minh họa năm pháp tuyến của @ex:mnkp-pentagon.

::: figure fig:mnkp-level {fig=g26-mnkp-level width=0.95}
(a) Ta dùng các pháp tuyến và các độ dài của ngũ giác trong @ex:mnkp-pentagon. Với các đa giác $P(h)$ chứa góc mà tại đó các đường thẳng của cạnh $1$ và cạnh $5$ gặp nhau, sau một phép tịnh tiến ta có thể lấy $h_1 = h_5 = 0$, và các $h \in A$ này lập thành tam giác $a_2 h_2 + a_3 h_3 + a_4 h_4 = 1$, $h \ge 0$. Các đường cong là các đường mức của $V$ trên tam giác này, và dấu chấm là điểm $h^*$, nơi $V$ đạt giá trị lớn nhất. Hai chấm rỗng cho hai đa giác còn lại của (b). (b) Các đa giác $P(h)$ ứng với ba chấm của (a); đa giác lớn nhất là $P(h^*)$, một ảnh tịnh tiến của $\lambda P$, trong đó $P$ là ngũ giác.
:::

Máy tính tìm giá trị lớn nhất bằng các bước đi dọc theo gradient. Gradient của $V$ là vectơ diện tích các mặt tối đa, và mỗi bước phải ở lại trên siêu phẳng $\sum_i a_i h_i = 1$:
$$ h \leftarrow h + \tau \Big( f(h) - \frac{\langle f(h), a \rangle}{\langle a, a \rangle} a \Big) . $$
Hàm $V^{1/n}$ lõm trên $\Omega$, vì $P((1 - t)h + t k) \supseteq (1 - t) P(h) + t P(k)$ và bất đẳng thức Brunn-Minkowski (@thm:brmk-compact) áp dụng được. Vậy mỗi cực đại địa phương của $V$ trên $A \cap \Omega$ là giá trị lớn nhất, và các bước không dừng lại ở một đỉnh giả. Chương trình Go `examples/G26/minkowski` làm điều này trong $\mathbb{R}^3$, và @exr:mnkp-gradient yêu cầu bạn chạy nó.

::: check chk:mnkp-polytopes

1. Với các pháp tuyến $e_1, e_2, -e_1, -e_2$ và $a = (1, 2, 1, 2)$, hãy tìm giá trị lớn nhất của $V$ trên $A$ và đa diện lồi $P$ của chứng minh.
2. Vì sao chứng minh phải tịnh tiến $P(h^*)$ trước khi dùng quy tắc Lagrange?
3. Hãy chứng minh rằng $V(h + \langle x, u \rangle) = V(h)$, trong đó $(\langle x, u \rangle)_i = \langle x, u_i \rangle$, rồi lấy đạo hàm theo $x$. Bạn thu được sự kiện quen thuộc nào?
:::
