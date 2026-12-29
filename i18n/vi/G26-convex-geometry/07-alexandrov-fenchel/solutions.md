---
title: "Lời giải"
source: content/G26-convex-geometry/07-alexandrov-fenchel/solutions.md
source_hash: "d132e3e8"
translator: agent
reviewed_by: ""
---

::: solution exr:alfe-square-disc
Theo @thm:mixv-steiner với $n = 2$, ta có $\operatorname{area}(sK + tB) = s^2 + 4st + \pi t^2$, vì chu vi của $K$ bằng $4$. Vậy $V(K, B) = 2$, và @thm:alfe-main nói rằng $4 \ge 1 \cdot \pi$. Đa thức $1 + 4t + \pi t^2$ có biệt thức $16 - 4\pi > 0$, nên nó có hai nghiệm thực, $t = (-2 \pm \sqrt{4 - \pi})/\pi$, tức là khoảng $-0.3417$ và $-0.9316$.
:::

::: solution exr:alfe-six-forms
Ta dùng điều kiện 5 của @lem:alfe-hyperbolic và @def:alfe-one-positive.

1. Dạng $x_1^2 - x_2^2$: các trị riêng là $1$ và $-1$. Có.
2. Dạng $x_1^2 + x_2^2 - x_3^2$: nó xác định dương trên mặt phẳng của $e_1$ và $e_2$. Không.
3. Dạng $x_1 x_2 + x_2 x_3 + x_3 x_1$: ma trận là $\frac12 (J - I)$, trong đó $J$ có mọi phần tử bằng $1$. Các trị riêng của nó là $1$, ứng với $(1, 1, 1)$, và trị riêng kép $-\frac12$. Có.
4. Dạng $x_1^2$ trên $\mathbb{R}^2$: các trị riêng là $1$ và $0$. Có.
5. Dạng $-x_1^2 - x_2^2$: không có vectơ $w$ nào có $Q(w, w) > 0$. Không.
6. Dạng $x_1 x_2 - x_3^2$: các trị riêng là $\frac12$, $-\frac12$ và $-1$. Có.
:::

::: solution exr:alfe-small-poset
Chỉ có hai phần tử cực tiểu là $0$ và $1$. Sau $0$, phần tử tiếp theo phải là $1$, rồi đến $2, 3$ hoặc $3, 2$. Sau $1$ là $0, 2, 3$ hoặc $0, 3, 2$ hoặc $3, 0, 2$. Vậy các mở rộng là $0123$, $0132$, $1023$, $1032$ và $1302$. Phần tử $1$ ở vị trí $2$ hai lần và ở vị trí $1$ ba lần, nên $N = (3, 2, 0, 0)$. Khi đó $N_2^2 = 4 \ge N_1 N_3 = 0$ và $N_3^2 = 0 \ge N_2 N_4 = 0$, và không có số không ở giữa. Điều này khớp với @exr:alfe-zeros, với $a = 0$ và $b = 2$.
:::

::: solution exr:alfe-diagonal
Đặt $A = \operatorname{diag}(1, 4)$ và $C = \operatorname{diag}(4, 1)$. Khi đó $2D(A, C) = \det(\operatorname{diag}(5, 5)) - 4 - 4 = 17$, nên $D(A, C) = 17/2$. Theo @eq:alfe-per, $2D(A, C)$ là vĩnh thức của ma trận có các hàng $(1, 4)$ và $(4, 1)$, tức là $1 + 16 = 17$. Định lý nói rằng $(17/2)^2 = 72.25 \ge \det A \det C = 16$.
:::

::: solution exr:alfe-pascal
Cho $k < m < N$. Vì $a_m/a_{m-1} = m/(m - k)$ và $a_{m+1}/a_m = (m + 1)/(m + 1 - k)$,
$$ \frac{a_m^2}{a_{m-1} a_{m+1}} = \frac{m (m + 1 - k)}{(m - k)(m + 1)} . $$
Tử số trừ mẫu số bằng $k > 0$, nên $a_m^2 > a_{m-1} a_{m+1}$. Dãy thứ hai không lõm loga, vì $2^2 = 4 < 1 \cdot 6$.
:::

::: solution exr:alfe-hexagon
Với lục giác đều, mọi góc đều bằng $\pi/3$, và mỗi pháp tuyến có hai láng giềng. Theo @eq:alfe-polygon-matrix, $M = \frac{2}{\sqrt 3} (C - I)$, trong đó $C$ là ma trận của chu trình độ dài $6$, có các trị riêng $2\cos(2\pi k/6)$, tức là $2, 1, 1, -1, -1, -2$. Với $h = \mathbf 1$, mỗi cạnh có độ dài $2/\sqrt 3$, nên $A = \frac{\sqrt 3}{2} M = C - I$ có các trị riêng $1, 0, 0, -2, -2, -3$. Với $h = (2, 3, 2, 3, 2, 3)$, các cạnh có độ dài $\frac{2}{\sqrt3}(h_{i-1} + h_{i+1} - h_i)$, tức là $8/\sqrt 3$ và $2/\sqrt 3$. Vậy $p_i = 4/\sqrt 3$ khi $h_i = 2$ và $p_i = 2/(3\sqrt 3)$ khi $h_i = 3$. Khi đó $Ax = \lambda x$ trở thành $\frac12 (x_{i-1} + x_{i+1} - x_i) = \lambda x_i$ tại các vị trí có $h_i = 2$ và $3(x_{i-1} + x_{i+1} - x_i) = \lambda x_i$ tại các vị trí khác. Thử $x_j = u e^{\mathrm{i} j \varphi}$ tại các vị trí loại thứ nhất và $x_j = v e^{\mathrm{i} j \varphi}$ tại các vị trí khác, với $\varphi \in \{0, \pi/3, 2\pi/3\}$. Điều này cho ma trận cỡ $2 \times 2$ có các hàng $(-\frac12, \cos\varphi)$ và $(6\cos\varphi, -3)$, nên $\lambda^2 + 3.5 \lambda + 1.5 - 6\cos^2\varphi = 0$. Với $\varphi = 0$, các nghiệm là $1$ và $-4.5$. Với $\varphi = \pi/3$ và $2\pi/3$, các nghiệm là $0$ và $-3.5$. Vậy các trị riêng là $1, 0, 0, -3.5, -3.5, -4.5$, như chương trình tìm được. Trong cả hai trường hợp, $1$ là trị riêng đơn và không có trị riêng nào nằm trong $(0, 1)$.
:::

::: solution exr:alfe-three-bodies
Theo @thm:alfe-main với $C_3 = M$, ta có $V(K, L, M)^2 \ge V(K, K, M) \, V(L, L, M)$. Theo @thm:mixv-first, $V(K, K, M)^3 \ge \operatorname{vol}(K)^2 \operatorname{vol}(M)$ và $V(L, L, M)^3 \ge \operatorname{vol}(L)^2 \operatorname{vol}(M)$. Mọi số đều $\ge 0$, nên $V(K, L, M)^6 \ge \operatorname{vol}(K)^2 \operatorname{vol}(L)^2 \operatorname{vol}(M)^2$. Lấy căn bậc hai.
:::

::: solution exr:alfe-product
Ta có $(a_j b_j)^2 = a_j^2 b_j^2 \ge a_{j-1} a_{j+1} b_{j-1} b_{j+1}$, vì mọi số đều $\ge 0$. Nói chung tổng không lõm loga: $(4, 2, 1)$ và $(1, 2, 4)$ lõm loga, nhưng $(5, 4, 5)$ thì không, vì $16 < 25$.
:::

::: solution exr:alfe-lean-reversed
Hiệu của hai vế là $(x_1 y_2 - x_2 y_1)^2$. Vậy `nlinarith` với bình phương này chứng minh được bất đẳng thức:

```lean
theorem g26_alfe_reversed (x₁ x₂ y₁ y₂ : ℝ) :
    (x₁ ^ 2 - x₂ ^ 2) * (y₁ ^ 2 - y₂ ^ 2) ≤ (x₁ * y₁ - x₂ * y₂) ^ 2 := by
  nlinarith [sq_nonneg (x₁ * y₂ - x₂ * y₁)]
```

Dạng $Q(x, y) = x_1 y_1 - x_2 y_2$ có một hướng dương, và khẳng định là $Q(x, y)^2 \ge Q(x, x) Q(y, y)$. Trong mặt phẳng, với mỗi dạng có ma trận $M$, ta có $Q(x, y)^2 - Q(x, x) Q(y, y) = -\det(M) \det[x \,|\, y]^2$, theo @eq:alfe-gram với $x = e_1$ và $y = e_2$. Ở đây $\det M = -1$, nên hiệu này $\ge 0$ với mọi $x$ và $y$. Trong $\mathbb{R}^3$ ta cần điều kiện $Q(y, y) \ge 0$, như câu hỏi thứ ba trong phần tự kiểm tra của @sec:alfe-opening cho thấy.
:::

::: solution exr:alfe-newton
Cho $K$ là hộp có các cạnh $a_1, \dots, a_n$, và $C = [0, 1]^n$. Trong @prop:mixv-boxes, lấy $j$ hàng bằng $(a_1, \dots, a_n)$ và $n - j$ hàng bằng $(1, \dots, 1)$. Một hoán vị cho tích $\prod_{c \in S} a_c$, trong đó $S$ là tập các cột của $j$ hàng đầu, và mỗi tập $S$ có $j$ phần tử đến từ $j! \, (n - j)!$ hoán vị. Vậy $V(K[j], C[n - j]) = j! \, (n - j)! \, e_j / n! = e_j / \binom{n}{j}$. Theo @cor:alfe-log-concave với $m = n$, các số này lập thành một dãy lõm loga theo $j$.
:::

::: solution exr:alfe-cylinder
Tập $Z + tB$ là hợp của $Z$, hai hình tròn bán kính $r$ có bề dày $t$, một ống có thể tích $\pi((r + t)^2 - r^2) h$, và một vật thể tròn xoay dọc theo hai đường tròn ở các mép. Thiết diện của vật thể đó gồm hai phần tư hình tròn bán kính $t$, có trọng tâm ở khoảng cách $r + 4t/(3\pi)$ tới trục. Theo quy tắc Pappus, thể tích của nó là $2 \cdot \frac{\pi t^2}{4} \cdot 2\pi (r + \frac{4t}{3\pi}) = \pi^2 r t^2 + \frac{4\pi}{3} t^3$. Tổng là đa thức đã cho. Vậy $W_0 = \pi r^2 h$, $W_1 = \frac{2\pi}{3} r (r + h)$ và $W_2 = \frac{\pi}{3} (h + \pi r)$. Khi đó $W_1^2 \ge W_0 W_2$ trở thành $\frac49 (r + h)^2 \ge \frac13 h (h + \pi r)$, tức là $4r^2 + (8 - 3\pi) rh + h^2 \ge 0$. Vì $|8 - 3\pi| < 1.5 < 4$, dạng toàn phương này theo $r$ và $h$ có biệt thức âm, nên nó dương.
:::

::: solution exr:alfe-interlacing
Theo @thm:spectral-real, có một cơ sở trực chuẩn $v_1, \dots, v_n$ của $\mathbb{R}^n$ với $Q(v_j, v_k) = 0$ khi $j \ne k$ và $Q(v_j, v_j) = \lambda_j$, và một cơ sở trực chuẩn $w_1, \dots, w_{n-1}$ của $U$ với $Q(w_j, w_k) = 0$ khi $j \ne k$ và $Q(w_j, w_j) = \mu_j$.

Không gian sinh bởi $w_1, \dots, w_i$ có số chiều $i$, và không gian sinh bởi $v_i, \dots, v_n$ có số chiều $n + 1 - i$. Tổng hai số chiều là $n + 1$, nên hai không gian này có chung một vectơ đơn vị $x$. Trên không gian thứ nhất, $Q(x, x) \ge \mu_i$, vì $Q(x, x)$ là một trung bình của $\mu_1, \dots, \mu_i$ với các trọng số là bình phương của các tọa độ. Trên không gian thứ hai, tương tự, $Q(x, x) \le \lambda_i$. Vậy $\mu_i \le \lambda_i$. Không gian sinh bởi $w_i, \dots, w_{n-1}$ có số chiều $n - i$, và không gian sinh bởi $v_1, \dots, v_{i+1}$ có số chiều $i + 1$. Một vectơ đơn vị chung $x$ cho $\lambda_{i+1} \le Q(x, x) \le \mu_i$.

Bây giờ cho $Q(w, w) > 0$, và giả thiết $Q(x, x) \le 0$ mỗi khi $Q(x, w) = 0$. Ánh xạ tuyến tính $x \mapsto Q(x, w)$ khác $0$, nên hạt nhân $U$ của nó có số chiều $n - 1$. Vì $Q \le 0$ trên $U$, ta có $\mu_1 \le 0$, và do đó $\lambda_2 \le \mu_1 \le 0$. Vì $Q(w, w) > 0$, ta có $\lambda_1 > 0$. Vậy có đúng một trị riêng dương.
:::

::: solution exr:alfe-zeros
Nếu $\sigma(z) = i$, thì $a$ phần tử ở dưới $z$ đứng trước nó và $b$ phần tử ở trên nó đứng sau nó, nên $a + 1 \le i \le n - b$. Ngược lại, gọi $D$ và $U$ là các tập phần tử ở dưới và ở trên $z$, và gọi $R$ là phần còn lại. Lấy một mở rộng tuyến tính của tập sắp thứ tự con $R$, và gọi $R_1$ là $i - 1 - a$ phần tử đầu tiên của nó. Nếu $w < r$ với $r \in R_1$, thì $w \notin U \cup \{z\}$, vì nếu không thì $r \in U$. Vậy $w \in D$ hoặc $w \in R_1$. Do đó $D \cup R_1$ là một tập dưới. Liệt kê $D \cup R_1$ theo một mở rộng tuyến tính, rồi đến $z$, rồi đến phần còn lại theo một mở rộng tuyến tính. Mỗi khối là một tập dưới trong phần còn lại, nên đây là một mở rộng tuyến tính với $\sigma(z) = i$.
:::

::: solution exr:alfe-several
Ta quy nạp theo $m$. Với $m = 1$ có dấu bằng. Cho $m \ge 2$. Khẳng định cho $m - 1$, với danh sách $(K_m, C)$ thay cho $C$, cho
$$ V(K_1, \dots, K_m, C)^{m-1} \ge \prod_{i < m} V(K_i[m - 1], K_m, C) . $$
Theo @cor:alfe-log-concave cho $K_i$ và $K_m$, với $a_j = V(K_i[m - j], K_m[j], C)$, và theo @eq:alfe-long với $(i, j, k) = (0, 1, m)$, ta được $V(K_i[m - 1], K_m, C)^m \ge V(K_i[m], C)^{m-1} V(K_m[m], C)$. Vậy vế phải ở trên không nhỏ hơn $\prod_{i < m} V(K_i[m], C)^{(m-1)/m} \cdot V(K_m[m], C)^{(m-1)/m}$. Nâng cả hai vế lên lũy thừa $m/(m - 1)$.
:::

::: solution exr:alfe-plane-equality
*Bước 1.* Cho $M$ là một vật thể lồi và $s \ge 0$. Theo @eq:alfe-plane cho $K + sM$ và $L$,
$$ f(s) = \big( V(K, L) + s V(M, L) \big)^2 - \big( \operatorname{vol}(K) + 2s V(K, M) + s^2 \operatorname{vol}(M) \big) \operatorname{vol}(L) \ge 0 . $$
Ngoài ra $f(0) = 0$, nên $f'(0) \ge 0$. Điều này nói rằng $V(K, L) V(M, L) \ge V(K, M) \operatorname{vol}(L)$, tức là $V(K, M) \le a V(L, M)$. Đổi vai trò của $K$ và $L$, ta được $V(L, M) \le b V(K, M)$ với $b = V(K, L)/\operatorname{vol}(K)$. Vì $K$ và $L$ có điểm trong, theo @prop:mixv-positive, $V(K, L) > 0$, nên $a > 0$ và $b > 0$. Ở đây $ab = 1$, nên $a V(L, M) \le ab V(K, M) = V(K, M)$, và hai vế bằng nhau.

*Bước 2.* Đặt $g = h_K - a h_L$ trên $\mathbb{R}^2$. Hàm này liên tục, và $g(tv) = t g(v)$ với $t \ge 0$. Ta chứng minh rằng
$$ g(v_1) + g(v_2) + g(v_3) = 0 \quad \text{nếu } v_1 + v_2 + v_3 = 0 \text{ và } v_1, v_2 \text{ độc lập.} $$
Vì $v_1$ và $v_2$ độc lập, hai vectơ bất kỳ trong ba vectơ này độc lập. Quay ba vectơ một góc $90^\circ$ ngược chiều kim đồng hồ và đặt chúng nối tiếp nhau, theo thứ tự $v_1, v_2, v_3$ nếu $\det[v_1 \,|\, v_2] > 0$ và theo thứ tự $v_1, v_3, v_2$ nếu ngược lại. Chúng là các cạnh của một tam giác $M$, và vì $\det[v_1 \,|\, v_3] = -\det[v_1 \,|\, v_2]$, ta đi quanh $M$ ngược chiều kim đồng hồ. Khi đó $v_j = l_j u_j$, trong đó $l_j$ là độ dài của một cạnh và $u_j$ là pháp tuyến đơn vị ngoài của cạnh đó. Theo @eq:mixv-area-measure và @eq:mixv-polytope-measure với $n = 2$, ta có $2V(M, K) = \sum_j l_j h_K(u_j) = \sum_j h_K(v_j)$, và điều tương tự đúng với $L$. Vậy tổng bằng $2V(K, M) - 2a V(L, M) = 0$.

*Bước 3.* Phép tịnh tiến $K$ theo $x$ cộng hàm tuyến tính $v \mapsto \langle x, v \rangle$ vào $g$, và Bước 2 vẫn đúng. Vậy ta có thể giả thiết $g(e_1) = g(e_2) = 0$. Với $s, t > 0$, lấy $v_1 = s e_1$ và $v_2 = t e_2$ trong Bước 2. Điều này cho $g(-s, -t) = 0$. Do tính liên tục, $g(-e_1) = g(-e_2) = 0$. Bây giờ cặp $-s e_1, -t e_2$, cặp $s e_1, -t e_2$ và cặp $-s e_1, t e_2$ cho $g = 0$ trong ba góc phần tư mở còn lại. Vậy $g = 0$, tức là $h_K = h_{aL}$, và theo phần 4 của @prop:cbod-support-rules, $K = aL$. Trước phép tịnh tiến, điều này có nghĩa là $K = aL - x$, một ảnh tịnh tiến của $aL$.
:::

::: solution exr:alfe-waerden
Với $k = 2$, các tổng hàng và tổng cột buộc ma trận có các hàng $(a, 1 - a)$ và $(1 - a, a)$ với $0 \le a \le 1$. Vĩnh thức của nó là $a^2 + (1 - a)^2 = \frac12 + 2 (a - \frac12)^2 \ge \frac12 = 2!/2^2$, với dấu bằng chỉ khi $a = \frac12$.

Cho $k = 3$. Mỗi vị trí $(i, j)$ nằm trên đúng một hoán vị chẵn và trên đúng một hoán vị lẻ. Gọi $S_1, S_2, S_3$ là tổng các phần tử trên ba hoán vị chẵn, và $T_1, T_2, T_3$ là các tổng trên ba hoán vị lẻ. Đặt $x_p = (S_p - 1)/3$ và $y_q = (T_q - 1)/3$. Tổng của mọi phần tử bằng $3$, nên $\sum_p x_p = \sum_q y_q = 0$. Cho vị trí $(i, j)$ nằm trên hoán vị chẵn thứ $p$ và hoán vị lẻ thứ $q$. Hai hoán vị khác nhau của ba phần tử mà trùng nhau tại hai vị trí thì trùng nhau tại cả ba vị trí, nên hai hoán vị này chỉ có chung vị trí $(i, j)$. Vậy hai vị trí còn lại của mỗi hoán vị đó là bốn vị trí nằm ngoài hàng $i$ và cột $j$, và các phần tử ở đó có tổng $3 - 1 - 1 + a_{ij}$. Vậy $S_p + T_q = 2a_{ij} + 1 + a_{ij}$, tức là $a_{ij} = \frac13 + x_p + y_q$.

Hoán vị chẵn thứ $p$ gặp mỗi hoán vị lẻ tại một vị trí. Vậy tích của nó là $\prod_q (c + y_q) = c^3 - \frac12 c \lVert y \rVert^2 + y_1 y_2 y_3$ với $c = \frac13 + x_p$, vì từ $\sum_q y_q = 0$ suy ra $y_1 y_2 + y_2 y_3 + y_3 y_1 = -\frac12 \lVert y \rVert^2$. Dùng đẳng thức $\sum_p x_p^3 = 3 x_1 x_2 x_3$, ta được tổng theo $p$ là $\frac19 + \lVert x \rVert^2 + 3 x_1 x_2 x_3 - \frac12 \lVert y \rVert^2 + 3 y_1 y_2 y_3$. Cộng thêm tổng tương tự cho các hoán vị lẻ:
$$ \operatorname{per}(A) = \tfrac29 + \big( \tfrac12 \lVert x \rVert^2 + 6 x_1 x_2 x_3 \big) + \big( \tfrac12 \lVert y \rVert^2 + 6 y_1 y_2 y_3 \big) . $$
Gọi $-\alpha$ là giá trị nhỏ nhất của các $x_p$, và đánh số sao cho $x_1 = -\alpha$. Khi đó $\alpha \ge 0$ và $x_2 + x_3 = \alpha$. Ta có $x_2 x_3 \le \alpha^2/4$, và ngoặc thứ nhất bằng $\alpha^2 - (1 + 6\alpha) x_2 x_3 \ge \frac34 \alpha^2 (1 - 2\alpha)$. Tương tự, ngoặc thứ hai không nhỏ hơn $\frac34 \beta^2 (1 - 2\beta)$, trong đó $-\beta$ là giá trị nhỏ nhất của các $y_q$. Phần tử $\frac13 - \alpha - \beta$ của $A$ không âm, nên $\alpha, \beta \le \frac13$. Vậy $\operatorname{per}(A) \ge \frac29 = 3!/3^3$. Dấu bằng cho $\alpha = \beta = 0$. Khi đó mọi $x_p$ và $y_q$ đều $\ge 0$ và có tổng $0$, nên chúng bằng $0$, và mọi phần tử đều bằng $\frac13$.
:::

::: solution exr:alfe-h-vector
Ở đây $h_0 = 1$, $h_i = h_{d-i}$, $g_1 = h_1 - 1 \ge 0$, và với $d \ge 4$, $g_2 = h_2 - h_1$ với $0 \le g_2 \le g_1 (g_1 + 1)/2$. Với $d \le 3$, vectơ là $(1, h_1, 1)$ hoặc $(1, h_1, h_1, 1)$ với $h_1 \ge 1$, và khẳng định là $h_1^2 \ge 1$ hoặc $h_1^2 \ge h_1$. Với $d = 4$ và $d = 5$, các phần tử ở giữa là $h_1, h_2$ và các ảnh đối xứng của chúng. Trước hết $h_2 \le h_1 + (h_1 - 1) h_1 / 2 = h_1 (h_1 + 1)/2 \le h_1^2$, tức là $h_1^2 \ge h_0 h_2$. Tiếp theo $h_2 \ge h_1$, nên $h_2^2 \ge h_1 h_3$, trong đó $h_3 = h_1$ khi $d = 4$ và $h_3 = h_2$ khi $d = 5$. Với $(1, 3, 3, 1)$: $9 \ge 3$. Với $(1, 4, 10, 4, 1)$: $16 \ge 10$ và $100 \ge 16$. Ở đây $g = (1, 3, 6)$ và $6 \le 3 \cdot 4/2$. Đây là h-vectơ của đa diện cyclic có số chiều $4$ với $8$ đỉnh.
:::

::: solution exr:alfe-ball-equality
Đây là một trường hợp của [@shenfeldvanhandel2023, Theorem 14.6], với $m = 1$ và $M = B$, trong đó mọi vật thể khác đều là các bản sao của $B$. Vì $K$ và $L$ có điểm trong, theo @prop:mixv-positive, $V(K, L, B[n - 2]) > 0$. Định lý nói rằng dấu bằng xảy ra khi và chỉ khi $K$ và $aL + v$ có cùng các siêu phẳng tựa theo mọi hướng pháp tuyến $(n - 2)$-cực biên của $B$, với một $a > 0$ và một $v$ nào đó [@shenfeldvanhandel2023, Definition 14.4]. Mỗi điểm biên của $B$ chỉ có một pháp tuyến đơn vị, nên không có điểm nào có $n \ge 3$ pháp tuyến độc lập tuyến tính, và mọi hướng đều là $(n - 2)$-cực biên. Vậy $h_K = h_{aL + v}$ ở mọi nơi, và theo phần 4 của @prop:cbod-support-rules, $K = aL + v$.
:::

::: answer chk:alfe-opening

1. Ta có $V(K, L) = (1 \cdot 1 + 1 \cdot 3)/2 = 2$, và $\operatorname{vol}(K + tL) = (1 + 3t)(1 + t)$ có các nghiệm $-\frac13$ và $-1$.
2. Với $a = b = 1$, đẳng thức $(c + d)^2/4 = cd$ có nghĩa là $(c - d)^2 = 0$. Vậy $L$ phải là một hình vuông.
3. Lấy $x = e_2$ và $y = e_3$: $q(x, y)^2 = 0 < 1 = q(x, x) q(y, y)$.
:::

::: answer chk:alfe-forms

1. Không. Dạng này xác định dương trên mặt phẳng của $e_1$ và $e_4$.
2. Ta có $q(x, y)^2 - q(x, x) q(y, y) = 0 + 1 = 1$. Ngoài ra $q(u, v) = 2$ và $q(u, u) = q(v, v) = 0$, nên vế trái của @eq:alfe-gram bằng $4$. Ở đây $ad - bc = -1 - 1 = -2$, và $(-2)^2 \cdot 1 = 4$.
3. Các phần tử ngoài đường chéo âm. Vectơ dương $(1, 1)$ là một vectơ riêng ứng với $-1$, và trị riêng lớn nhất là $1$, với vectơ riêng $(1, -1)$.
:::

::: answer chk:alfe-fan

1. Nón $H$ là tập các $h$ có $h_1 + h_3 > 0$ và $h_2 + h_4 > 0$. Ví dụ, $(1, 0, 0, 0) = (2, 1, 0, 0) - (1, 1, 0, 0)$.
2. Các láng giềng là các mặt tối đa có pháp tuyến $e_2, -e_2, e_3, -e_3$. Mọi góc đều bằng $\pi/2$, nên $(L_1 h)_j = h_j$, và $L_1 h = (2, 0, 2, 0)$. Đây là các số tựa của hình vuông $[0, 2]^2$ trong $e_1^\perp$.
3. Mỗi đỉnh nằm trên đúng hai cạnh, nên tam giác là đa diện đơn, và nó có điểm trong. Hai cạnh bất kỳ gặp nhau tại một đỉnh, một mặt có số chiều $0 = n - 2$. Vậy mỗi cạnh có hai cạnh còn lại là láng giềng.
:::

::: answer chk:alfe-proof

1. Trường hợp $n = 2$ dùng @eq:alfe-plane, một phát biểu về đa giác. Ta cần $y$ và $y + \varepsilon x$ là các vectơ $h(K)$ của các phần tử của lớp. Với các hình chữ nhật, $y = (-1, -1, 0, 0)$ có $Q(y, y) = 1 > 0$, nhưng $y \notin H$.
2. Theo thứ tự $e_1, -e_1, e_2, -e_2, e_3, -e_3$ của các pháp tuyến, $(Me_1)_1 = M_{11} = 0$ và $(Me_3)_1 = M_{13} = 1$, vì pháp tuyến thứ ba $e_2$ là một láng giềng của $e_1$.
3. Bước 3. Nếu đồ thị không liên thông, $M$ tách thành các khối, và mỗi khối có vectơ riêng dương của riêng nó. Khi đó $1$ không nhất thiết là trị riêng đơn, và có thể có hai trị riêng dương.
:::

::: answer chk:alfe-general

1. Không: $2^2 = 4 \ge 1 \cdot 3$, nhưng $3^2 = 9 < 2 \cdot 5$.
2. Ta có $W_0 = 1$, $W_1 = 2$ và $W_2 = \pi$, nên $W_1^2 \ge W_0 W_2$ trở thành $4 \ge \pi$.
3. Giới hạn của các bất đẳng thức ngặt có thể là một đẳng thức, và chứng minh không kiểm soát được hiệu của hai vế.
:::

::: answer chk:alfe-discriminants

1. Mỗi số hạng trong $6$ số hạng bằng $\det[e_1 | e_2 | e_3] = 1$, nên $3! \, D(I, I, I) = 6$ và $D(I, I, I) = 1 = \det I$.
2. Ta có $D(E_1, E_2, I) = \frac13 D(\operatorname{diag}(1, 0), I_2) = \frac13 \cdot \frac12 = \frac16$, vì $D(X, I_2) = \operatorname{tr}(X)/2$.
3. Ma trận chéo của $b_1$ đóng vai trò của $X$, và $X$ có thể là ma trận đối xứng bất kỳ. Ma trận của $b_2$ đóng vai trò của $Y$, và $Y$ phải nửa xác định dương.
:::

::: answer chk:alfe-orders

1. Ta có $K_s = [0, s] \times [s, 1]$ trong các tọa độ $t_0, t_2$, với diện tích $s(1 - s)$. Chỉ có một mở rộng là $0, 1, 2$, nên $N = (0, 1, 0)$, và công thức cho $N_2 \, s(1 - s)/(1! \, 1!) = s(1 - s)$.
2. Đặt $z$ vào vị trí $i$ và các phần tử khác theo thứ tự bất kỳ: $N_i = (n - 1)!$ với mọi $i$.
3. Các ánh xạ chia cho $s$ và cho $1 - s$. Với $s = 0$ và $s = 1$, khẳng định là $K_0 = K_0$ và $K_1 = K_1$.
:::

::: answer chk:alfe-equality

1. Thể tích bằng $(1 + 1)^3 - \frac16 = \frac{47}{6}$.
2. Vectơ $(1, 0, 0)$ là một pháp tuyến $1$-cực biên, vì một tọa độ của nó bằng $0$. Vectơ $(1, 1, 1)/\sqrt 3$ thì không. Nó là tổng của các pháp tuyến độc lập $e_k/\sqrt 3$ tại đỉnh $(1, 1, 1)$.
3. Có. Mọi $N_i$ đều bằng $(n - 1)!$, nên $N_i^2 = N_{i-1} N_{i+1}$ với mọi $i$, như phần (b) của [@shenfeldvanhandel2023, Theorem 15.3] dự đoán.
:::
