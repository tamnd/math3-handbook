---
title: "Sóng trên một tập bị chặn"
source: content/N9-partial-differential-equations/08-energy-methods/04-pne-waves.md
source_hash: "a6297d79"
translator: agent
reviewed_by: ""
---

Một cái trống có vành cố định nhận một cú đẩy. Cùng một cú đẩy có thể dẫn tới hai chuyển động khác nhau không? Động năng của một màng là $\frac12 \int u_t^2 \, dx$, khi khối lượng trên một đơn vị diện tích bằng $1$. Năng lượng đàn hồi là công thực hiện để chống lại lực căng, $\frac12 c^2 \int |\nabla u|^2 \, dx$.

::: definition def:pne-wave-energy (Năng lượng của sóng)
Cho $u$ là một nghiệm của $u_{tt} = c^2 \Delta u$ trên $U$. Tại thời điểm $t$, **năng lượng của sóng** $u$ là
$$ E(t) = \frac12 \int_U \big( u_t^2 + c^2 |\nabla u|^2 \big) \, dx . $$ {#eq:pne-energy}
Phần thứ nhất là *động năng* và phần thứ hai là *thế năng*.
:::

::: lean def:pne-wave-energy
:::

Ta đặt $c = 1$, vì $v(x, s) = u(x, \frac sc)$ có tốc độ $1$ (@eq:pwv-scale). Cho $T > 0$. Bài toán là
$$ u_{tt} - \Delta u = f \ \text{ trong } U \times (0, T] , \qquad u = b \ \text{ trên } \partial U \times [0, T] , \qquad u = g , \ u_t = h \ \text{ tại } t = 0 . $$ {#eq:pne-wave-problem}

::: theorem thm:pne-wave-uniqueness (Sóng trên một tập bị chặn) {lean="none: needs the divergence theorem on a bounded domain for the energy identity, which Mathlib does not have"}
Cho $U$ bị chặn với biên trơn, và cho $u$ thuộc lớp $C^2$ trên $\bar U \times [0, T]$.

1. Cho $u_{tt} = \Delta u$. Nếu $u_t = 0$ trên $\partial U \times [0, T]$, hoặc $\partial_\nu u = 0$ ở đó, thì $E$ là hằng số.
2. Có nhiều nhất một hàm $u$ thuộc lớp này giải @eq:pne-wave-problem. Điều tương tự đúng với điều kiện $\partial_\nu u = b$ thay cho $u = b$.
3. Cho $u$ giải @eq:pne-wave-problem với $b = 0$. Khi đó với $0 \le t \le T$
$$ \sqrt{2 E(t)} \le \sqrt{2 E(0)} + \int_0^t \lVert f(\cdot, s) \rVert \, ds \qquad \text{và} \qquad \lVert u(\cdot, t) \rVert \le \lVert g \rVert + \int_0^t \sqrt{2 E(s)} \, ds . $$ {#eq:pne-wave-bound}
:::

::: proof
Kế hoạch: tính $E'$ một lần, có kể đến nguồn, rồi đọc ra ba phần.

Theo @eq:pne-by-ut, với $\Delta u = u_{tt} - f$,
$$ E'(t) = \int_U u_t \, u_{tt} \, dx - \int_U u_t \, \Delta u \, dx + \int_{\partial U} u_t \, \partial_\nu u \, dS = \int_U u_t f \, dx + \int_{\partial U} u_t \, \partial_\nu u \, dS . $$ {#eq:pne-energy-rate}

*Phần 1.* Ở đây $f = 0$, và một thừa số của tích phân biên bằng $0$. Vậy $E' = 0$.

*Phần 2.* Hiệu $w$ của hai nghiệm có $w_{tt} = \Delta w$ và $w = w_t = 0$ tại $t = 0$. Trong trường hợp thứ nhất, $w = 0$ trên $\partial U$ với mọi $t$, nên $w_t = 0$ ở đó. Trong trường hợp thứ hai, $\partial_\nu w = 0$. Theo phần 1, năng lượng của $w$ là hằng số, và nó bằng $0$ tại $t = 0$. Vậy $w_t = 0$ trong $U \times [0, T]$, và $w(x, t) = w(x, 0) = 0$.

*Phần 3.* Với $b = 0$ ta có $u_t = 0$ trên $\partial U$, nên $E' = \int_U u_t f \, dx \le \sqrt{2E} \, \lVert f \rVert$. Cho $\varepsilon > 0$. Hàm $\sqrt{2E + \varepsilon}$ khả vi, kể cả tại những chỗ $E = 0$, và đạo hàm của nó là $E' (2E + \varepsilon)^{-1/2} \le \lVert f \rVert$. Lấy tích phân rồi cho $\varepsilon \to 0$. Với cận thứ hai, ta xử lý $\sqrt{\lVert u \rVert^2 + \varepsilon}$ theo cùng cách, với $\frac{d}{dt} \lVert u \rVert^2 = 2 \int_U u \, u_t \, dx \le 2 \lVert u \rVert \sqrt{2E}$.
:::

Phần 3 là sự phụ thuộc vào dữ kiện. Những thay đổi nhỏ theo trung bình bình phương của $g$, $\nabla g$, $h$ và $f$ cho những thay đổi nhỏ theo trung bình bình phương của $u$, $\nabla u$ và $u_t$. Sự tồn tại là một chuyện khác. Một nghiệm thuộc lớp này cần những điều kiện tại nơi mép của $U$ gặp $t = 0$, chẳng hạn $g = b$ và $h = b_t$ trên $\partial U$ (so sánh với @prop:pwv-reflection). Với $b = f = 0$, Chương 7 xây dựng nghiệm từ các hàm riêng.

Công thức @eq:pne-energy-rate là một phương trình cân bằng. Nguồn sinh công $\int u_t f$, còn mép sinh công $\int u_t \, \partial_\nu u$. Người lắc một đầu sợi dây thừng vừa làm đầu đó chuyển động ($u_t \ne 0$) vừa kéo nó ($\partial_\nu u \ne 0$), và nhờ vậy năng lượng đi vào. Một đầu cố định thì kéo nhưng không chuyển động, nên nó không sinh công. Trên toàn $\mathbb{R}^n$, @prop:fpde-wave-energy dùng biến đổi Fourier để chứng minh rằng năng lượng là hằng số, cho những nghiệm tổng quát hơn.

Nếu $u(x, t)$ là một nghiệm thì $u(x, T - t)$ cũng vậy. Vậy trạng thái $(u, u_t)$ tại một thời điểm xác định quá khứ cũng như tương lai. Với nhiệt, đây là một câu hỏi khó hơn nhiều (@sec:pne-backward).

::: check chk:pne-waves
1. Một dây trên $(0, \pi)$ với hai đầu cố định có $g = 2 \sin x$, $h = \sin 3x$ và $c = 1$. Hãy tính năng lượng của nó.
2. Tại một đầu gắn lò xo, $\partial_\nu u = -\kappa u$ với $\kappa > 0$. Bây giờ đại lượng nào là hằng số?
3. Một sóng trên $U$ với $u = 0$ trên $\partial U$ và $f = 0$ có thể dừng hẳn sau một thời gian hữu hạn không?
:::
