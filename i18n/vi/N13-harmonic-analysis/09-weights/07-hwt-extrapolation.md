---
title: "Ngoại suy"
source: content/N13-harmonic-analysis/09-weights/07-hwt-extrapolation.md
source_hash: "aeb93b90"
translator: agent
reviewed_by: ""
---

Nếu không có thêm thông tin, một cận trong $L^2(dx)$ không cho cận nào trong $L^p$. Nhưng một cận trong $L^2(w)$ với mọi $w \in A_2$ chứa các cận với mọi $p$. Thuật toán Rubio de Francia chọn các hàm trọng.

::: theorem thm:hwt-extrapolation (Định lý ngoại suy Rubio de Francia) {lean="none: new; Mathlib has no classes of weights"}
Cho $1 < r < \infty$ và cho $\varphi : [1, \infty) \to [0, \infty)$ là hàm tăng. Cho $\mathcal{F}$ là một họ các cặp $(f, g)$ gồm các hàm đo được $\ge 0$ trên $\mathbb{R}^n$ sao cho với mọi $(f, g) \in \mathcal{F}$ và mọi $W \in A_r$
$$ \lVert g \rVert_{L^r(W)} \le \varphi([W]_{A_r}) \, \lVert f \rVert_{L^r(W)} . $$ {#eq:hwt-start}
Cho $1 < p < \infty$ và $w \in A_p$. Khi đó có một hằng số $C$ chỉ phụ thuộc vào $n$, $p$, $r$, $\varphi$ và một cận trên của $[w]_{A_p}$ sao cho với mọi $(f, g) \in \mathcal{F}$
$$ \lVert g \rVert_{L^p(w)} \le C \, \lVert f \rVert_{L^p(w)} . $$ {#eq:hwt-extrapolated}
:::

Đây là **định lý ngoại suy** cho trọng. Nếu một vế phải vô hạn, thì không có gì được khẳng định. Với một toán tử $T$, tuyến tính hay không, ta dùng các cặp $(|f|, |Tf|)$.

Chứng minh viết chuẩn của $g$ thành cận trên đúng của $\int g h \, w \, dx$, và từ $f$ và $h$ tạo ra một hàm trọng $W \in A_r$. Khi đó bất đẳng thức Hölder cho $W$ đưa ta trở lại các chuẩn trong $L^p(w)$ và $L^{p'}(w)$.

::: proof
*Hai thuật toán.* Theo @thm:hwt-muckenhoupt có $B > 0$ chặn chuẩn của $M$ trên $L^p(w)$ và trên $L^{p'}(v)$, ở đó $v = w^{1 - p'} \in A_{p'}$. Đặt $S' h = \frac1w M(hw)$ với $h \ge 0$ trong $L^{p'}(w)$. Vì $w^{-p'} w = v$ và $w^{p'} v = w$,
$$ \int (S' h)^{p'} \, w \, dx = \int M(hw)^{p'} \, v \, dx \le B^{p'} \int (hw)^{p'} \, v \, dx = B^{p'} \int h^{p'} \, w \, dx . $$
Vậy @lem:hwt-algorithm đúng với $M$ trên $L^p(w)$ và với $S'$ trên $L^{p'}(w)$. Gọi $\mathcal{R}$ và $\mathcal{R}'$ là hai thuật toán đó, cả hai với $B$. Tính chất 3 nói rằng
$$ M(\mathcal{R} k) \le 2B \, \mathcal{R} k , \qquad M(w \, \mathcal{R}' h) \le 2B \, w \, \mathcal{R}' h . $$ {#eq:hwt-two-a1}
Nếu $k$ và $h$ không bằng $0$ hầu khắp nơi, cả hai hàm đều dương, vì $M$ của một hàm như vậy dương ở mọi nơi. Chúng hữu hạn hầu khắp nơi. Vậy theo @eq:hwt-a1-maximal cả hai là các trọng $A_1$ với đặc trưng không quá $a = 2B \omega_n n^{n/2}$.

*Hàm trọng $W$.* Cho $(f, g) \in \mathcal{F}$ với $\lVert f \rVert_{L^p(w)} < \infty$. Cố định một hàm $k_0 > 0$ với $\lVert k_0 \rVert_{L^p(w)} = 1$, chẳng hạn một bội của $\sum_i 2^{-i} \, w(B_i(0))^{-1/p} \, 1_{B_i(0)}$. Cho $\varepsilon > 0$ và $k = f + \varepsilon k_0$. Cho $h \ge 0$ với $\lVert h \rVert_{L^{p'}(w)} = 1$. Đặt $W = (w \, \mathcal{R}' h) \, (\mathcal{R} k)^{1 - r}$. Theo @eq:hwt-jones, $W \in A_r$ với $[W]_{A_r} \le a \cdot a^{r-1} = a^r$. Số này không phụ thuộc vào $f$, $h$ và $\varepsilon$. Theo bất đẳng thức Hölder và tính chất 2
$$ J := \int (\mathcal{R} k)(\mathcal{R}' h) \, w \, dx \le \lVert \mathcal{R} k \rVert_{L^p(w)} \lVert \mathcal{R}' h \rVert_{L^{p'}(w)} \le 4 \, \big( \lVert f \rVert_{L^p(w)} + \varepsilon \big) . $$ {#eq:hwt-j}

*Ghép cặp.* Vì $h \le \mathcal{R}' h$, bất đẳng thức Hölder với các số mũ $r$ và $r'$ cho
$$ \int g h \, w \, dx \le \int g W^{1/r} \cdot W^{-1/r} \, w \, \mathcal{R}' h \, dx \le \Big( \int g^r \, W \, dx \Big)^{1/r} \Big( \int W^{-r'/r} (w \, \mathcal{R}' h)^{r'} \, dx \Big)^{1/r'} . $$
Ở đây $\frac{r'}{r} = r' - 1$ và $(r - 1)(r' - 1) = 1$. Vậy $W^{-r'/r} (w \, \mathcal{R}' h)^{r'} = w \, \mathcal{R}' h \cdot \mathcal{R} k$, và tích phân thứ hai là $J$. Với tích phân thứ nhất ta dùng @eq:hwt-start rồi $f \le k \le \mathcal{R} k$:
$$ \int g^r \, W \, dx \le \varphi(a^r)^r \int f^r \, (\mathcal{R} k)^{1 - r} \, w \, \mathcal{R}' h \, dx \le \varphi(a^r)^r \, J . $$
Gộp lại, $\int g h \, w \, dx \le \varphi(a^r) \, J \le 4 \varphi(a^r) \big( \lVert f \rVert_{L^p(w)} + \varepsilon \big)$.

*Kết thúc.* Cho $\varepsilon \to 0$. Khi đó $\int g h \, w \, dx \le 4 \varphi(a^r) \lVert f \rVert_{L^p(w)}$ với mọi $h \ge 0$ có chuẩn $1$ trong $L^{p'}(w)$. Với $h$ là một bội của $1_E$, điều này cho thấy $g$ khả tích đối với $w \, dx$ trên mỗi tập $E$ có $w(E) < \infty$. Theo @lem:hip-converse cho độ đo $w \, dx$, $\lVert g \rVert_{L^p(w)} \le 4 \varphi(a^r) \lVert f \rVert_{L^p(w)}$.
:::

Chứng minh không giả thiết rằng $\lVert g \rVert_{L^p(w)}$ hữu hạn, và nó bao gồm cả $p < r$ lẫn $p > r$. Nếu ta xét riêng hai trường hợp này, mỗi trường hợp chỉ cần một trong hai thuật toán [@duoandikoetxea2001, Chapter 7].

::: example ex:hwt-extrapolate-hilbert (Một số mũ là đủ)
Giả sử ta chỉ biết @eq:hwt-singular với $p = 2$. Lấy $r = 2$, và các cặp $(|f|, |Tf|)$ với $f$ bị chặn có giá compact. Gọi $\varphi(t)$ là cận trên đúng của các chuẩn của $T$ trên $L^2(W)$ theo mọi $W$ có $[W]_{A_2} \le t$. Nó hữu hạn theo @eq:hwt-singular với $p = 2$, và nó tăng. Định lý cho @eq:hwt-singular với $T$, mọi $p$ và mọi $w \in A_p$. Với $w = 1$ đây là các cận trong $L^p(\mathbb{R}^n)$, $1 < p < \infty$.
:::

## Các dãy hàm

::: corollary cor:hwt-vector (Các cận giá trị vectơ) {lean="none: new; Mathlib has no classes of weights"}
Cho $T_1, T_2, \dots$ ánh xạ các hàm bị chặn có giá compact vào các hàm đo được. Giả sử $\lVert T_j f \rVert_{L^2(W)} \le \varphi([W]_{A_2}) \lVert f \rVert_{L^2(W)}$ với mọi $j$, mọi $f$ như vậy và mọi $W \in A_2$, với cùng một hàm tăng $\varphi$. Cho $1 < p, r < \infty$ và $w \in A_p$. Khi đó có một hằng số $C$ sao cho với mọi dãy $(f_j)$ các hàm bị chặn có giá compact
$$ \Big\lVert \Big( \sum_j |T_j f_j|^r \Big)^{1/r} \Big\rVert_{L^p(w)} \le C \, \Big\lVert \Big( \sum_j |f_j|^r \Big)^{1/r} \Big\rVert_{L^p(w)} . $$ {#eq:hwt-vector}
:::

::: proof
Ta dùng định lý hai lần. Trước hết lấy các cặp $(|f|, |T_j f|)$ với mọi $j$ và $f$, với số mũ $2$ trong giả thiết và số mũ $r$ trong kết luận. Vậy có một hàm tăng $\varphi_1$ với $\int |T_j f|^r \, W \, dx \le \varphi_1([W]_{A_r})^r \int |f|^r \, W \, dx$ với mọi $j$, $f$ và $W \in A_r$. Để có $\varphi_1(t)$ ta lấy hằng số nhỏ nhất cho mọi hàm trọng có $[W]_{A_r} \le t$.

Đặt $f = f_j$ và cộng theo $j$. Với cặp $F = (\sum_j |f_j|^r)^{1/r}$ và $G = (\sum_j |T_j f_j|^r)^{1/r}$ điều này cho $\int G^r \, W \, dx \le \varphi_1([W]_{A_r})^r \int F^r \, W \, dx$. Đây là @eq:hwt-start cho mọi cặp $(F, G)$. Định lý với số mũ $r$ trong giả thiết và $p$ trong kết luận là @eq:hwt-vector.
:::

Các toán tử không nhất thiết tuyến tính. Với $T_j = M$ và $w = 1$ hệ quả là bất đẳng thức Fefferman-Stein trong Mục 5.5 (@exr:hwt-fefferman-stein).

::: check chk:hwt-extrapolation
1. Nếu $p = r = 2$, và $\mathcal{R}' h$ và $\mathcal{R} k$ bằng nhau, thì chứng minh cho hàm trọng $W$ nào?
2. Vì sao chứng minh cộng $\varepsilon k_0$ vào $f$?
3. Giả sử chỉ biết @eq:hwt-start với $W = 1$. Kết luận có đúng với $w = 1$ không?
:::
