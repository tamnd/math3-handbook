---
title: "Lời giải"
source: content/G5-algebraic-topology/08-cellular-homology/solutions.md
source_hash: "dcc8d625"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cell-examples
1. Hình lập phương có $8$ đỉnh, $12$ cạnh và $6$ mặt, và $8 - 12 + 6 = 2$.
2. Mỗi chữ cái $a_i$ xuất hiện hai lần với số mũ $+1$, nên $d_2 = 2 a_1 + 2 a_2 + 2 a_3$. Đỉnh duy nhất cho $d_1 = 0$. Vậy $H_1(N_3) = \mathbb{Z}^3 / \langle 2 (a_1 + a_2 + a_3) \rangle$. Trong cơ sở $a_1 + a_2 + a_3$, $a_2$, $a_3$, nhóm này là $\mathbb{Z}/2 \oplus \mathbb{Z}^2$.
3. Với tổng nêm, $d_1 = 0$ vì cả hai ô $1$ chiều đều là vòng, và $d_2 = 0$ vì ô $2$ chiều được dán bởi một ánh xạ hằng. Với mặt xuyến, $d_1 = 0$ và $d_2 = a + b - a - b = 0$. Cả hai phức đều là $\mathbb{Z} \xleftarrow{0} \mathbb{Z}^2 \xleftarrow{0} \mathbb{Z}$. Hai không gian không tương đương đồng luân: tổng nêm có nhóm tự do $F_2$ làm nhóm cơ bản, nhóm này không abel, còn mặt xuyến có $\mathbb{Z}^2$.
:::

::: answer chk:cell-degree
1. Theo @prop:cell-antipodal, các bậc là $(-1)^2 = 1$, $(-1)^3 = -1$ và $(-1)^4 = 1$. Các ánh xạ xuyên tâm đối của $S^1$ và $S^3$ đồng luân với ánh xạ đồng nhất, qua các phép quay $x \mapsto e^{i \pi t} x$. Ánh xạ xuyên tâm đối của $S^2$ thì không, vì bậc của nó là $-1$.
2. Các nghịch ảnh là $(0, 0, 1)$ và $(0, 0, -1)$. Gần điểm thứ nhất, $f$ là ánh xạ đồng nhất, với bậc địa phương $1$. Gần điểm thứ hai, $f$ là phép đối xứng $x_2 \mapsto -x_2$, với bậc địa phương $-1$. Tổng bằng $0$, và đó là $\deg f$, vì $f$ không chạm tới nửa mặt cầu dưới mở (phần 3 của @thm:cell-degree-properties).
3. Nếu $f$ không có điểm bất động thì $\deg f = (-1)^3 = -1$ theo @prop:cell-antipodal. Nếu $f(x) \neq -x$ với mọi $x$ thì $\deg f = 1$. Không bậc nào bằng $0$.
:::

::: answer chk:cell-cellular
1. Các nhóm $C^{\mathrm{CW}}_k$ bằng $0$ với $k$ chẵn và $k \ge 2$, và với $k = 1$. Mỗi $d_k$ với $k$ lẻ kết thúc ở một nhóm như vậy, hoặc ở $C_0$ chỉ khi $k = 1$, lúc đó $C_1 = 0$. Mỗi $d_k$ với $k$ chẵn xuất phát từ một nhóm không. Vậy mọi $d_k$ đều bằng $0$.
2. Một ô $1$ chiều đi từ $v$ đến $w$ có $d_1 = w - v$ theo phần 2 của @thm:cell-boundary-formula. Biên đơn hình là $\partial [v, w] = w - v$. Vậy hai phức trùng nhau.
3. Ở đây $d_1 = 0$, nên $H_1 = \mathbb{Z}^3 / \operatorname{im} d_2$ và $H_2 = \ker d_2$. Cả hai hạng đều không quá $3$, và cả hai bằng $3$ khi $d_2 = 0$, như với tổng nêm của ba đường tròn và ba mặt cầu.
:::

::: answer chk:cell-computations
1. Phức là $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z}$, từ $C_0$ đến $C_6$. Vậy $H_*(\mathbb{R}P^6) = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0$.
2. Với $a a b b$, $d_2 = 2 a + 2 b$, và $H_1 = \mathbb{Z}^2 / \langle 2 (a + b) \rangle \cong \mathbb{Z} \oplus \mathbb{Z}/2$, với cơ sở $a + b$, $b$. Với $a b a b^{-1}$, $d_2 = 2 a$ và $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. Các nhóm trùng nhau, như phải thế với cùng một mặt.
3. Tích có một ô có số chiều $0$, hai ô có số chiều $1$, một ô có số chiều $2$, một ô có số chiều $3$, hai ô có số chiều $4$ và một ô có số chiều $5$. Mỗi biên giữa hai số chiều kề nhau bỏ đi một thừa số $e^1$, và phép đối xứng theo tọa độ đó triệt tiêu hai bậc địa phương. Các biên khác đến từ các ánh xạ hằng. Vậy $H_* = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}, \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.
:::

::: answer chk:cell-euler
1. Tích của các cấu trúc $e^0 \cup e^1$, $e^0 \cup e^1$ và $e^0 \cup e^2$ có các số đếm $1, 2, 2, 2, 1$ ở các số chiều $0$ đến $4$, nên $\chi = 1 - 2 + 2 - 2 + 1 = 0$. Mọi biên đều bằng $0$, nên các số Betti chính là các số đếm đó, với cùng tổng.
2. Gọi $P$ và $H$ là số các ngũ giác và lục giác. Khi đó $F = P + H$, $2 E = 5 P + 6 H$ và $3 V = 5 P + 6 H$. Vậy $V - E + F = (5 P + 6 H) (\frac{1}{3} - \frac{1}{2}) + P + H = \frac{P}{6}$. Công thức Euler cho $P = 12$.
3. Không, cho cả hai. Một phép phủ $k$ lá sẽ cho $\chi(N_2) = 0 = k \cdot 1$ trong trường hợp thứ nhất và $\chi(N_3) = -1 = k \cdot 0$ trong trường hợp thứ hai.
:::

::: answer chk:cell-approximation
1. Phép quay một góc $\theta$ là ánh xạ tế bào đúng khi nó giữ cố định đỉnh $1$, tức là khi $\theta$ là một bội của $2 \pi$. Mỗi ánh xạ $z \mapsto z^k$ giữ cố định $1$, và khung $1$ chiều là toàn bộ $S^1$, nên tất cả chúng đều là ánh xạ tế bào.
2. Ánh xạ xích $f_1$ là phép nhân với một số nguyên $m$ trên $C^{\mathrm{CW}}_1 = \mathbb{Z}$. Vì $H_1 = \mathbb{Z} / 2 \mathbb{Z}$ là một thương của $C_1$, $f_*$ trên $H_1$ là phép nhân với $m$ modulo $2$.
3. Cho $S^1$ và $S^2$ các cấu trúc có một đỉnh. Một ánh xạ tế bào $S^1 \to S^2$ gửi $S^1$ vào khung $1$ chiều của $S^2$, tức là đỉnh. Theo @thm:cell-approximation, mỗi ánh xạ đồng luân với một ánh xạ hằng như vậy.
:::

## Bài tập

::: solution exr:cell-power-map
1. Điểm $1$ có $k$ nghịch ảnh $e^{2 \pi i j / k}$. Gần mỗi nghịch ảnh, $f_k$ là một phép đồng phôi lên một cung quanh $1$ và giữ nguyên hướng, nên mỗi bậc địa phương bằng $1$, và $\deg f_k = k$.
2. Trên đường tròn, $z^{-1} = \bar{z}$, nên $z^k = \bar{z}^{-k} = f_{-k}(r(z))$. Do đó $\deg f_k = \deg f_{-k} \cdot \deg r = (-k)(-1) = k$, theo phần 1 và phần 6 của @thm:cell-degree-properties.
3. Ánh xạ $f_0$ là hằng, nên nó không toàn ánh và có bậc $0$. Theo phần 5 của @thm:cell-degree-properties, $\deg S f_k = k$ với mọi $k$.
:::

::: solution exr:cell-platonic
1. Mỗi cạnh nằm trên hai mặt và nối hai đỉnh. Mỗi mặt có $p$ cạnh, và mỗi đỉnh nằm trên $q$ cạnh. Đếm các cặp (cạnh, mặt) và (cạnh, đỉnh) ta được $2 E = p F$ và $2 E = q V$.
2. Thay $V = 2 E / q$ và $F = 2 E / p$ vào $V - E + F = 2$ rồi chia cho $2 E$.
3. Vì $\frac{1}{E} > 0$, ta cần $\frac{1}{p} + \frac{1}{q} > \frac{1}{2}$, tức là $(p - 2)(q - 2) < 4$. Với $p, q \ge 3$, các nghiệm là $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ và $(5, 3)$. Chúng cho $E = 6, 12, 12, 30, 30$, và khi đó $(V, F) = (4, 4)$, $(6, 8)$, $(8, 6)$, $(12, 20)$ và $(20, 12)$. Đó là khối tứ diện, khối tám mặt, hình lập phương, khối hai mươi mặt và khối mười hai mặt của @fig:cell-polyhedra.
:::

::: solution exr:cell-s2-s1
1. Ô $1$ chiều $e^0 \times e^1$ là một vòng tại đỉnh duy nhất, nên $d_1 = 0$. Ô $2$ chiều $e^2 \times e^0$ được dán bởi một ánh xạ hằng, nên $d_2 = 0$.
2. Ô $3$ chiều $e^2 \times e^1$ chỉ có thể gặp $e^2 \times e^0$. Một điểm của ô mở này có hai nghịch ảnh $(x, \pm 1)$ trong $\partial (D^2 \times D^1)$. Phép đối xứng $t \mapsto -t$ đổi chỗ chúng, có bậc $-1$ và không làm thay đổi ánh xạ dán. Theo @eq:cell-symmetric, các bậc địa phương triệt tiêu nhau, và $d_3 = 0$.
3. Mọi biên đều bằng $0$, nên $H_k(S^2 \times S^1) \cong \mathbb{Z}$ với $k = 0, 1, 2, 3$, và $\chi = 1 - 1 + 1 - 1 = 0$.
:::

::: solution exr:cell-moore
1. Phức là $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{k} \mathbb{Z}$, vì ánh xạ dán có bậc $k$ trên đường tròn. Vậy $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/k$ và $H_2 = 0$.
2. Với $k = 1$, ánh xạ dán là một phép đồng phôi, và $X_1 \cong D^2$ co rút được. Với $k = 2$, đó là ánh xạ $z \mapsto z^2$ của @prop:cw-projective, và $X_2 \cong \mathbb{R}P^2$. Với $k \ge 2$, $H_1 \ne 0$, nên $X_k$ không co rút được. Với $k \ne 2$, $H_1 \not\cong \mathbb{Z}/2$, nên $X_k \not\cong \mathbb{R}P^2$.
3. $\chi(X_k) = 1 - 1 + 1 = 1$ với mọi $k$. Nhóm $H_1 = \mathbb{Z}/k$ có $k$ phần tử, nên nó xác định $k$.
:::

::: solution exr:cell-rp3
1. Theo @prop:cell-rpn, phức là $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z}$, và $H_* = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}$. Không gian thấu kính với $m = 2$ và $n = 2$ là $\mathbb{R}P^3$, và @sec:cell-computations cho cùng danh sách đó.
2. Cho $q \colon \mathbb{R}P^3 \to \mathbb{R}P^3 / \mathbb{R}P^2$. Vì $d_3 = 0$ và $H_3(\mathbb{R}P^2) = 0$, ánh xạ $j_3$ là một đẳng cấu, và $q_*$ ánh xạ $H_3(\mathbb{R}P^3)$ đẳng cấu lên $H_3$ của mặt cầu thương. Vậy $\deg p = \pm \deg (q \circ p)$. Ánh xạ $q \circ p$ thỏa mãn $q \circ p \circ a = q \circ p$. Một điểm của ô $3$ chiều mở có hai nghịch ảnh $\pm x$, và bậc địa phương tại $x$ là một $\varepsilon = \pm 1$ nào đó. Trên $S^3$, ánh xạ xuyên tâm đối có bậc $1$, nên theo @eq:cell-symmetric cả hai bậc địa phương đều là $\varepsilon$, và $\deg (q \circ p) = 2 \varepsilon$.
3. Trên $S^2$, ánh xạ xuyên tâm đối có bậc $-1$, nên hai bậc địa phương là $\varepsilon$ và $-\varepsilon$, và tổng bằng $0$. Đây là biên $d_3 = 0$ của @fig:cell-rpn-boundary.
:::

::: solution exr:cell-cpn-euler
1. Có một ô trong mỗi số chiều $0, 2, \ldots, 2 n$, nên $\chi = n + 1$. Theo @prop:cell-cpn, các số Betti bằng $1$ ở các số chiều này và bằng $0$ ở các số chiều khác, với cùng tổng.
2. $H_k$ là một thương của $\ker d_k$, vốn là một nhóm con của $\mathbb{Z}^{c_k}$. Vậy $b_k \le \operatorname{rank} \ker d_k \le c_k$. Với $\mathbb{C}P^n$, tổng số ô ít nhất là $\sum_k b_k = n + 1$.
3. Với $n \ge 1$, $H_0 \ne 0$ và $H_1 \ne 0$, nên $c_0 \ge 1$ và $c_1 \ge 1$. Với $\mathbb{R}P^2$, $H_1 = \mathbb{Z}/2$ là thương của một nhóm con của $\mathbb{Z}^{c_1}$ theo một ảnh khác không của $d_2$, nên cũng có $c_2 \ge 1$. Một cấu trúc trên $\mathbb{R}P^2$ cần ít nhất ba ô, và cấu trúc chuẩn có ba ô.
:::

::: solution exr:cell-even-sphere-fields
1. Nếu $f$ không có điểm bất động thì $\deg f = (-1)^{n+1} = -1$, theo phần 2 của @prop:cell-antipodal. Nếu $f(x) \ne -x$ với mọi $x$ thì $\deg f = 1$, theo phần 3. Hai điều này không thể cùng đúng, nên $f$ có một điểm với $f(x) = x$ hoặc $f(x) = -x$.
2. Nếu $v$ là một trường tiếp xúc không có không điểm thì $f(x) = v(x) / |v(x)|$ trực giao với $x$, nên $f(x) \ne \pm x$ với mọi $x$. Điều này mâu thuẫn với phần 1.
3. Ánh xạ xuyên tâm đối không có điểm bất động, và ánh xạ đồng nhất không có điểm nào với $f(x) = -x$.
:::

::: solution exr:cell-covering-euler
1. $\chi(\mathbb{R}P^{2n}) = 1$, vì có một ô trong mỗi số chiều từ $0$ đến $2 n$, và $\chi(S^{2n}) = 2 = 2 \cdot 1$, đúng như @prop:cell-covering-euler dự đoán cho phép phủ kép. Nếu $\mathbb{R}P^{2n}$ phủ một phức hữu hạn $Y$ với $k$ lá thì $1 = k \chi(Y)$, nên $k = 1$.
2. @prop:cell-covering-euler cho $\chi(M_g) = k \chi(N_h)$, tức là $2 - 2 g = k (2 - h)$. Với $k = 2$, điều này là $2 - 2 g = 4 - 2 h$, nên $g = h - 1$. Với $h = 2$, nó trở thành $2 - 2 g = 0$, nên $g = 1$, và nó không đặt điều kiện nào lên $k$.
3. Theo @prop:pres-schreier-index, hạng là $3 (2 - 1) + 1 = 4$. Một đồ thị Schreier có các đỉnh $0, 1, 2$, các cạnh $a$ từ $i$ đến $i + 1$ modulo $3$, và một vòng $b$ tại mỗi đỉnh. Nó có $3$ đỉnh và $6$ cạnh, và $1 - \chi = 1 - (3 - 6) = 4$.
:::

::: solution exr:cell-surface-degree
1. Đỉnh $(1, 1)$ được giữ cố định, và khung $1$ chiều $S^1 \times \{ 1 \} \cup \{ 1 \} \times S^1$ được ánh xạ vào chính nó.
2. Đặt $\Phi(s, t) = (e^{2 \pi i s}, e^{2 \pi i t})$ trên hình vuông $[0, 1]^2$, và cho $q$ co khung $1$ chiều lại. Lấy $k, l \ne 0$. Một điểm $\Phi(s_0, t_0)$ của ô mở có $|k l|$ nghịch ảnh $(s, t)$ trong hình vuông mở với $k s \equiv s_0$ và $l t \equiv t_0$ modulo $1$. Gần mỗi nghịch ảnh, $q \circ f$ là ánh xạ tuyến tính $(s, t) \mapsto (k s, l t)$ trong các tọa độ này. Bậc địa phương của nó là dấu của $k l$, vì một phép co giãn dương đồng luân với ánh xạ đồng nhất và một phép đối xứng có bậc $-1$. Vậy $f_2(e) = |k l| \operatorname{sign}(k l) \, e = k l \, e$. Nếu $k$ hoặc $l$ bằng $0$ thì $f$ ánh xạ $T^2$ vào khung $1$ chiều, và $f_2 = 0$. Vì $j_2 [T^2] = e$ ở cả hai phía và $j_2$ giao hoán với $f$, ta có $f_* [T^2] = k l [T^2]$.
3. Ánh xạ $(z, w) \mapsto (z^d, w)$ có bậc $d$. Một ánh xạ $S^2 \to T^2$ có bậc $0$ nhờ phép nâng lên $\mathbb{R}^2$ trong @sec:cell-degree.
:::

::: solution exr:cell-lean-rank-nullity
Khẳng định thứ nhất là `LinearMap.finrank_range_add_finrank_ker` trong Mathlib. Với khẳng định thứ hai, `Submodule.finrank_quotient_add_finrank` cho $\dim (W / \operatorname{im} f) + \dim \operatorname{im} f = \dim W$. Hai phương trình giữa các số tự nhiên trở thành một phương trình giữa các số nguyên, và `omega` giải nó.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] (f : V →ₗ[ℚ] W) :
    finrank ℚ (LinearMap.range f) + finrank ℚ (LinearMap.ker f) = finrank ℚ V := by
  exact LinearMap.finrank_range_add_finrank_ker f

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] [FiniteDimensional ℚ W] (f : V →ₗ[ℚ] W) :
    (finrank ℚ W : ℤ) - finrank ℚ V =
      (finrank ℚ (W ⧸ LinearMap.range f) : ℤ) - finrank ℚ (LinearMap.ker f) := by
  have h1 := LinearMap.finrank_range_add_finrank_ker f
  have h2 := Submodule.finrank_quotient_add_finrank (LinearMap.range f)
  omega
```

Dạng thứ hai là đối hạt nhân trừ đi hạt nhân. Lấy tổng qua các bậc với dấu đan xen, nó chính là bước đi từ các ô sang các số Betti. Mathlib định nghĩa `HomologicalComplex.eulerChar`, tổng đan dấu các số chiều của các xích, và `HomologicalComplex.homologyEulerChar`, tổng đan dấu các số chiều của đồng điều. Đẳng thức giữa chúng là bước mới.
:::

::: solution exr:cell-compute-projective
1. Phép kiểm thử `Example` trong `cellular_test.go` in ra đồng điều của $\mathbb{R}P^1$ đến $\mathbb{R}P^{10}$ và của $\mathbb{C}P^1$ đến $\mathbb{C}P^3$. Chẳng hạn, $\mathbb{R}P^{10}$ cho $\mathbb{Z}$, năm lần $\mathbb{Z}/2$ ở các bậc lẻ, và $0$ ở các bậc chẵn từ $2$ đến $10$. Các ma trận biên lần lượt là $(0)$ và $(2)$ với $\mathbb{R}P^n$, và rỗng với $\mathbb{C}P^n$.
2. Các ô cho $\sum_{k=0}^{n} (-1)^k$, bằng $1$ với $n$ chẵn và bằng $0$ với $n$ lẻ. Các số Betti là $b_0 = 1$, và $b_n = 1$ với $n$ lẻ, với cùng các tổng.
3. Chương trình cho $\mathbb{Z}$, $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $0$. Mọi nhóm ở trên bậc $0$ đều hữu hạn, nên $b_0 = 1$ và các số Betti khác bằng $0$, như với một điểm. Các ô của một tích nhân với nhau, nên $\chi(X \times Y) = \chi(X) \chi(Y)$, ở đây là $1 \cdot 1$.
:::

::: solution exr:cell-compute-polytopes
1. Một vòng lặp ngắn qua các số mặt cho $2$ với các khối Platon, và $1 + (-1)^{d-1}$ với đơn hình $d$ chiều, hình lập phương $d$ chiều và đa diện chéo, với $f_k = 2^{k+1} \binom{d}{k+1}$ cho đa diện chéo. Phép kiểm thử `TestPolyhedra` kiểm tra các khối đa diện và hình lập phương $4$ chiều.
2. $24 - 96 + 96 - 24 = 0$, $120 - 720 + 1200 - 600 = 0$ và $600 - 1200 + 720 - 120 = 0$, khớp với $\chi(S^3) = 0$.
3. Với hình lập phương, $\sum_{k=0}^{d} (-1)^k 2^{d-k} \binom{d}{k} = (2 - 1)^d = 1$, và số hạng $k = d$ là $(-1)^d$. Vậy tổng đến $d - 1$ là $1 - (-1)^d = 1 + (-1)^{d-1}$. Với đơn hình, đặt $j = k + 1$. Khi đó $\sum_{j=1}^{d} (-1)^{j-1} \binom{d+1}{j} = 1 + (-1)^{d+1}$, vì tổng đan dấu đầy đủ qua $0 \le j \le d + 1$ là $(1 - 1)^{d+1} = 0$.
:::

::: solution exr:cell-cellular-proof
1. Chứng minh dùng $H_n(X^{n-1}) = 0$, $H_{n-1}(X^{n-2}) = 0$ và $H_n(X^{n+1}) \cong H_n(X)$. Hai điều đầu là phần 2 của @lem:cell-skeleta, phần này chỉ dùng các khung hữu hạn. Điều thứ ba là phần 3, mà chứng minh của nó bao quát trường hợp vô hạn nhờ tính compact: mỗi xích nằm trong một khung hữu hạn. Một ánh xạ tế bào $f$ ánh xạ mỗi cặp $(X^k, X^{k-1})$ vào $(Y^k, Y^{k-1})$ và mỗi $X^k$ vào $Y^k$. Các ánh xạ $j_n$ và $\partial_{n+1}$ và các phép nhúng $X^{n+1} \to X$ là tự nhiên đối với các ánh xạ như vậy, theo @thm:exc-long-exact. Vậy $f_*$ giao hoán với từng đẳng cấu trong bốn đẳng cấu của chứng minh, và đẳng cấu hợp $H^{\mathrm{CW}}_n(X) \cong H_n(X)$ giao hoán với $f$.
2. Cho $e_\alpha$ là ô của một đơn hình $n$ chiều $\sigma \colon \Delta^n \to X$, và chọn $\iota_n$ là lớp của đơn hình đồng nhất của $\Delta^n$ trong $H_n(\Delta^n, \partial \Delta^n)$. Khi đó $\partial \iota_n = \sum_i (-1)^i \delta_i$, và theo chứng minh của @thm:cell-boundary-formula, $d_n(e_\alpha)$ ứng với lớp của $\sum_i (-1)^i \sigma \circ \delta_i$. Mỗi $\sigma \circ \delta_i$ là ánh xạ đặc trưng của một mặt. Vậy $d_n(e_\alpha) = \sum_i (-1)^i e_{\sigma \delta_i}$, chính là biên đơn hình.
:::

::: solution exr:cell-antipodal-proof
1. Thu hẹp của $\Phi_\pm$ lên $S^{k-1} = \partial D^k$ là $y \mapsto (y, 0)$, tức ánh xạ đồng nhất của $S^{k-1}$. Vậy $d(e^k_+) = d(e^k_-)$, và $z_k$ là một chu trình. Với $k \ge 2$, chu trình $z_{k-1} = d(e^k_+)$ khác $0$. Với $k = 1$, $d(e^1_\pm) = (1, 0) - (-1, 0) \ne 0$. Vậy $\ker d_k = \mathbb{Z} z_k$.
2. $a$ ánh xạ $S^k$ vào chính nó với mọi $k$, nên nó là ánh xạ tế bào. Và $a(\Phi_+(y)) = (-y, -\sqrt{1 - |y|^2}) = \Phi_-(-y)$.
3. Ánh xạ $-\mathrm{id}$ của $(D^k, S^{k-1})$ tác động lên $H_k(D^k, S^{k-1}) \cong \tilde{H}_{k-1}(S^{k-1})$ như ánh xạ xuyên tâm đối của $S^{k-1}$. Theo giả thiết quy nạp, đó là phép nhân với $(-1)^k$. Với $k = 1$, nó đổi chỗ hai điểm của $S^0$ và tác động bằng $-1$ trên $\tilde{H}_0(S^0)$. Vậy $a_k(e^k_+) = (-1)^k e^k_-$, và tương tự $a_k(e^k_-) = (-1)^k e^k_+$.
4. $a_n(z_n) = (-1)^n (e^n_- - e^n_+) = (-1)^{n+1} z_n$. Vì $H_n(S^n) \cong \ker d_n = \mathbb{Z} z_n$ và đẳng cấu giao hoán với ánh xạ tế bào $a$, ta có $\deg a = (-1)^{n+1}$.
:::

::: solution exr:cell-lens
1. Cho $f$ là ánh xạ dán của ô $(2k - 1)$ chiều, hợp với phép co về ô $(2k - 2)$ chiều. Theo phần 3 của @prop:cw-lens, $f(x, u) = q \Phi_k(x)$ với $u \le 0$ và $f(x, u) = q \Phi_k(\rho(x))$ với $u \ge 0$. Đặt $g(x, u) = (\rho(x), -u)$. Khi đó $f = f \circ g$ gần mỗi điểm của nửa mặt cầu trên. Một điểm của ô mở có một nghịch ảnh $p$ với $u < 0$ và một nghịch ảnh $g^{-1}(p)$ với $u > 0$. Lập luận của @eq:cell-symmetric chỉ dùng $f = f \circ g$ gần điểm đó, nên hai bậc địa phương sai khác nhau thừa số $\deg g$. Ở đây $\rho$ tuyến tính phức nên đồng luân với ánh xạ đồng nhất, và $u \mapsto -u$ là một phép đối xứng. Vậy $\deg g = -1$, và $d_{2k-1} = 0$.
2. $H_*(L(m, r)) = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$. Với số chiều $5$ và $m = 3$, $H_* = \mathbb{Z}, \mathbb{Z}/3, 0, \mathbb{Z}/3, 0, \mathbb{Z}$.
3. $H_1(L(m, r)) = \mathbb{Z}/m$ và $H_1(\mathbb{R}P^3) = \mathbb{Z}/2$, nên chúng trùng nhau chỉ khi $m = 2$. Vì $m \ge 2$, $H_1 \neq 0 = H_1(S^3)$.
:::

::: solution exr:cell-free-action
1. Mỗi $g$ là một phép đồng phôi, nên $\deg g = \pm 1$, và $\deg (g h) = \deg g \deg h$ theo phần 1 của @thm:cell-degree-properties.
2. Với $g \ne 1$, ánh xạ $g$ không có điểm bất động, nên $\deg g = (-1)^{2n+1} = -1$. Vậy hạt nhân là tầm thường, và $G$ nhúng vào $\{ \pm 1 \}$.
3. Ánh xạ quỹ đạo là một phép phủ $|G|$ lá. Vậy $2 = \chi(S^{2n}) = |G| \, \chi(S^{2n}/G)$, và $|G|$ chia hết $2$.
4. $\mathbb{Z}/m$ tác động lên $S^{2n-1} \subseteq \mathbb{C}^n$ bởi $z \mapsto e^{2 \pi i j / m} z$. Với $j \not\equiv 0$, tác động này không có điểm bất động, vì $e^{2 \pi i j / m} z = z$ buộc $z = 0$.
:::

::: solution exr:cell-hopf1927
1. Phép chiếu ngược $\sigma^{-1}$ là bảo giác với hệ số $2 / (1 + |x|^2)$. Vậy $|v| = 2 / (1 + |x|^2)$, đại lượng này dần tới $0$ khi điểm dần tới $N$, tức là khi $|x| \to \infty$. Ngoài $N$, $d \sigma^{-1}$ là đơn ánh, nên $v \ne 0$.
2. Bản đồ $w = x / |x|^2$ là phép chiếu nổi từ cực nam, và nó gửi $N$ tới $w = 0$. Đạo hàm của nó tại $x$ gửi $e$ tới $(|x|^2 e - 2 (x \cdot e) x) / |x|^4 = |x|^{-2} (e - 2 (u \cdot e) u)$, với $u = x / |x| = w / |w|$.
3. Đẳng thức $g(-u) = g(u)$ là hiển nhiên. Nếu $g(u) = -e$ thì $(u \cdot e) u = e$, nên $u = \pm e$, và $g(\pm e) = -e$. Gần $e$, viết $u = e + h$ với $h \perp e$. Khi đó $g(u) = -e - 2 h + O(|h|^2)$, nên $g$ là một phép đồng phôi địa phương ở đó, với bậc địa phương $\varepsilon = \pm 1$. Ánh xạ xuyên tâm đối của $S^{n-1}$ có bậc $(-1)^n$, nên @eq:cell-symmetric cho $\deg g = \varepsilon (1 + (-1)^n)$.
4. Chỉ số là bậc của hướng của $v$ trên một mặt cầu nhỏ quanh không điểm, tức là $\pm \deg g = \pm (1 + (-1)^n) = \pm \chi(S^n)$. Với $n = 2$, trong ký hiệu phức, $e - 2 (u \cdot e) u = 1 - (u + \bar{u}) u = -u^2$, tức trường $-w^2$ của @fig:cell-hairy-ball, và chỉ số bằng $2$.
:::

::: solution exr:cell-whitehead1949
1. Bao đóng của một ô là tập compact $\Phi_\alpha(D^n)$, tập này chỉ gặp hữu hạn ô theo @thm:cw-compact-finite. Nếu $F$ cắt mỗi ô đóng theo một tập đóng thì mỗi $\Phi_\alpha^{-1}(F)$ là đóng, nên $F$ đóng theo phần 3 của @lem:cw-topology.
2. Mỗi đoạn đóng gặp ba ô: chính nó, điểm đầu mút của nó và $0$. Tập $B$ cắt mỗi đoạn đóng tại một điểm và cắt mỗi đỉnh tại nhiều nhất một điểm, nên các giao này là đóng. Nhưng các điểm của $B$ dần tới $0 \notin B$, nên $B$ không đóng trong $Y$.
3. Các ô đóng là các điểm của $S^1$ và toàn bộ đĩa $D^2$. Một tập cắt $D^2$ theo một tập đóng thì là tập đóng, nên tôpô yếu được thỏa mãn. Bao đóng của đĩa mở gặp tất cả không đếm được ô $0$ chiều, nên tính hữu hạn bao đóng không thỏa mãn. Hợp các ô $0$ chiều là đường tròn, vốn liên thông đường, nên $H_0$ của nó là $\mathbb{Z}$ chứ không tự do trên các ô $0$ chiều. Phần 1 của @lem:cell-skeleta không đúng với $k = 0$.
:::
