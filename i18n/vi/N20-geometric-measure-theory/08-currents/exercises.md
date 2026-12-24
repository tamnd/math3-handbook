---
title: "Bài tập"
source: content/N20-geometric-measure-theory/08-currents/exercises.md
source_hash: "e99422f7"
translator: agent
reviewed_by: ""
---

Trong các bài này, $S$ là đường tròn đơn vị và $D$ là hình tròn đơn vị đóng trong $\mathbb{R}^2$, cả hai với định hướng thông thường.

::: exercise exr:curr-triple-segment {level=1}
Cho $|p - q| = 2$ và $T = 3 [\![p, q]\!]$. Tìm $\partial T$, $\mathbf{M}(T)$ và $\mathbf{M}(\partial T)$. Đưa ra một dòng nguyên khác có cùng biên và so sánh các khối lượng.
:::

::: exercise exr:curr-boundary-twice {level=1}
Chứng minh rằng $\partial \partial T = 0$ và $\operatorname{supp} \partial T \subset \operatorname{supp} T$ với mọi dòng $T$.
:::

::: exercise exr:curr-half-discs {level=1}
Cho $D^+$ và $D^-$ là nửa trên và nửa dưới của $D$, và $T^\pm = \partial [\![D^\pm]\!]$. Tính khối lượng của $T^+$, $T^-$, $T^+ + T^-$ và $T^+ - T^-$.
:::

::: exercise exr:curr-comass-one-form {level=1}
Tính đối khối lượng của $\omega = x \, dy - y \, dx$ tại mỗi điểm của $\mathbb{R}^2$. Suy ra rằng một đường cong kín trong $D$ có độ dài $\ell$ thỏa mãn $\big| \int \omega \big| \le \ell$. Với một đường cong được chạy một lần, khi nào đẳng thức xảy ra?
:::

::: exercise exr:curr-comass-four {level=2}
Cho $\varphi = \lambda \, dx^1 \wedge dx^2 + \mu \, dx^3 \wedge dx^4$ với $\lambda \ge \mu > 0$. Chứng minh bằng tọa độ rằng $\varphi$ có đối khối lượng $\lambda$. Tìm mọi mặt phẳng mà trên đó giá trị $\lambda$ đạt được, khi $\lambda > \mu$ và khi $\lambda = \mu$.
:::

::: exercise exr:curr-infinite-mass {level=2}
Cho $T(g \, dx) = g'(0)$ trên $\mathbb{R}$.

1. Chứng minh rằng $T \in \mathcal{D}_1(\mathbb{R})$ có khối lượng vô hạn. Tìm $\partial T$.
2. Tìm các dòng $T_j \to T$ có khối lượng hữu hạn. Theo @eq:curr-lsc, ta nói được gì về $\mathbf{M}(T_j)$?
:::

::: exercise exr:curr-semicontinuity {level=2}
Cho $T_j \to T$ trong $\mathcal{D}_m(U)$, tất cả đều có khối lượng hữu hạn.

1. Chứng minh rằng $\lVert T \rVert(V) \le \liminf_j \lVert T_j \rVert(V)$ với mọi tập mở $V \subset U$. Đưa ra một ví dụ có $T_j \ne 0$ và bất đẳng thức ngặt.
2. Cho $\mathbf{M}(T_j) \to \mathbf{M}(T)$. Chứng minh rằng $\lVert T_j \rVert \to \lVert T \rVert$ theo nghĩa yếu-sao.
:::

::: exercise exr:curr-constant-map {level=2}
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có giá compact, và cho $f \colon \mathbb{R}^n \to \mathbb{R}^p$.

1. Tìm $f_\# T$ với một ánh xạ hằng $f = c$.
2. Chứng minh rằng $f_\# T = 0$ nếu $f$ trơn và $Df$ có hạng nhỏ hơn $m$ tại mọi điểm.
3. Cho $m \ge 1$, cho $T$ chuẩn tắc, và cho $f$ Lipschitz với $\mathcal{H}^m(f(\operatorname{supp} T)) = 0$. Chứng minh rằng $f_\# T = 0$.
:::

::: exercise exr:curr-cone-circle {level=2}
Cho $T = [\![S]\!]$ trong mặt phẳng $x_3 = 0$ của $\mathbb{R}^3$. Tính $C_a(T)$ và khối lượng của nó với $a = 0$, với $a = (0, 0, h)$ và với $a = (\frac12, 0, 0)$. So sánh với @cor:curr-cone.
:::

::: exercise exr:curr-circle-constancy {level=2}
Cho $T \in \mathcal{D}_1(\mathbb{R}^2)$ có khối lượng hữu hạn, có giá trong $S$ và $\partial T = 0$.

1. Đặt $g(x) = |x|^2 - 1$. Chứng minh rằng $T(g \eta) = 0$ với mọi $1$-dạng $\eta$ và $T(\varphi \, dg) = 0$ với mọi hàm $\varphi$.
2. Chứng minh rằng $T = c \, [\![S]\!]$ với một số thực $c$.
3. Chứng minh rằng phần 2 sai nếu không có khối lượng hữu hạn. Hãy xét $\partial R$ với $R(\varphi \, dx \wedge dy) = \int_S \varphi \, d\mathcal{H}^1$.
:::

::: exercise exr:curr-two-points {level=2}
Cho $p, q \in \mathbb{R}^n$ với $|p - q| = d > 0$. Chứng minh rằng $\mathbf{F}([\![q]\!] - [\![p]\!]) = \min(2, d)$.
:::

::: exercise exr:curr-segment-slices {level=2}
Cho $T = [\![(-2, 1), (2, 1)]\!]$ trong $\mathbb{R}^2$ và $f(x) = |x|$. Tính $\langle T, f, r \rangle$ với $r \ne 1, \sqrt5$ và $\int \mathbf{M}(\langle T, f, r \rangle) \, dr$. So sánh với cả hai công thức của @sec:curr-slicing.
:::

::: exercise exr:curr-not-rectifiable {level=2}
Cho $X \in C_c^\infty(\mathbb{R}^2; \mathbb{R}^2)$ và $T(\omega) = \int \langle \omega, X \rangle \, dx$. Tính $\mathbf{M}(T)$, $\partial T$ và $\mathbf{M}(\partial T)$. Chứng minh rằng $T$ chỉ là dòng khả trường khi $X = 0$. Tìm một trường $X \ne 0$ với $\partial T = 0$.
:::

::: exercise exr:curr-grid-loops {level=2 compute=true}
Cho $N = 1$ trong @eq:curr-grid-price, và cho $T$ là biên của một hình vuông cạnh $s \in \{1, 2, \dots\}$ gồm các ô vuông của lưới.

1. Chứng minh rằng giá trị nhỏ nhất là $\min(s^2, 4s)$.
2. Từ một hình vuông cạnh $6$, bỏ đi hình vuông cạnh $2$ ở chính giữa. Dùng chương trình để tìm giá trị nhỏ nhất cho biên của hình vành này. Giải thích xích $B$.
:::

::: exercise exr:curr-zigzag {level=2}
Cho $\gamma_k$ là đồ thị của hàm trên $[0, 1]$ có $k$ răng bằng nhau, độ dốc $\pm 1$ và giá trị $0$ ở hai đầu của mỗi răng. Cho $T_k = [\![\gamma_k]\!]$, chạy từ trái sang phải. Tìm giới hạn $T$, một cận cho $\mathbf{F}(T_k - T)$, và giới hạn yếu-sao của $\lVert T_k \rVert$. So sánh nó với $\lVert T \rVert$.
:::

::: exercise exr:curr-product-mass {level=3}
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có khối lượng hữu hạn. Chứng minh rằng $\mathbf{M}([\![0, 1]\!] \times T) = \mathbf{M}(T)$. Trước hết hãy chứng minh rằng $\lVert \partial_t \wedge \xi \rVert = \lVert \xi \rVert$ cho các chuẩn khối lượng của $\xi \in \Lambda_m \mathbb{R}^n$ và của $\partial_t \wedge \xi \in \Lambda_{m+1}(\mathbb{R} \times \mathbb{R}^n)$.
:::

::: exercise exr:curr-lean {level=3 lean=true}
Làm việc trong Lean với Mathlib. Với một phiếm hàm tuyến tính `T` trên các `(k+1)`-dạng trên một không gian định chuẩn thực, định nghĩa `boundary T` bởi `ω ↦ T (extDeriv ω)`. Chứng minh rằng `boundary (boundary T) ω = 0` với mỗi `k`-dạng `ω` thuộc lớp `C^2`, và rằng `boundary T` cộng tính trên các dạng khả vi.
:::

::: exercise exr:curr-flat-duality {level=4 source=federer1969}
Cho $T \in \mathcal{D}_m(\mathbb{R}^n)$ có khối lượng hữu hạn và giá compact. Chứng minh rằng
$$ \mathbf{F}(T) = \sup \{ T(\omega) : \omega \in \mathcal{D}^m(\mathbb{R}^n), \ \sup \lVert \omega \rVert \le 1, \ \sup \lVert d\omega \rVert \le 1 \} . $$
Mở rộng phiếm hàm $(\omega, d\omega) \mapsto T(\omega)$ lên mọi cặp dạng liên tục triệt tiêu ở vô cực. Sau đó làm cho các giá trở thành compact.
:::

## Cùng trao đổi

1. Một bản đồ đường bộ chỉ cho thấy đường nằm ở đâu. Một dòng còn cho thấy cả hướng đi và số làn đường. Biên của một dòng nói gì về giao thông?
2. Trong ba số $\mathbf{M}(T)$, $\mathbf{M}(\partial T)$ và $\mathbf{F}(T)$, những số nào có thể nhảy khi qua giới hạn, và theo hướng nào?
3. Khi nào việc các tấm ngược hướng triệt tiêu nhau là điều tốt, và khi nào nó làm mất điều bạn muốn thấy?

Dự án: vẽ hai đường cong kín trên giấy kẻ ô vuông thành các xích trên lưới. Tính chuẩn phẳng của hiệu của chúng bằng chương trình với vài cỡ lưới khác nhau. Những phần nào được lấp, và những phần nào được để lại?
