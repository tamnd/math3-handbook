---
title: "Trung bình cầu"
source: content/N9-partial-differential-equations/06-wave-equation/04-pwv-spherical-means.md
source_hash: "ad9fae18"
translator: agent
reviewed_by: ""
---

## Từ không gian về một đường thẳng

Khi $n \ge 2$, toán tử $\partial_t^2 - \Delta$ không phải là tích của hai toán tử vận chuyển như trong @eq:pwv-factors. Ý tưởng của Poisson là nhìn nghiệm từ một điểm $x$ và quên đi các hướng. Ta lấy [[spherical-mean|trung bình cầu]] của $u(\cdot, t)$ trên mặt cầu bán kính $r$ quanh $x$,
$$ M_u(x, r, t) = \frac{1}{n\omega_n} \int_{S^{n-1}} u(x + rz, t) \, d\sigma(z) . $$ {#eq:pwv-mean}
Khi $r > 0$, đây là @def:plp-spherical-mean cho hàm $u(\cdot, t)$. Tích phân có nghĩa với mọi $r$ thực. Nó chẵn theo $r$, vì $\sigma$ không thay đổi qua phép $z \mapsto -z$. Khi $r = 0$ nó bằng $u(x, t)$. Vậy nếu ta biết trung bình với $r$ nhỏ thì ta biết nghiệm tại $x$ (@fig:pwv-spherical-means).

::: figure fig:pwv-spherical-means {fig=n9-pwv-spherical-means width=0.85}
(a) Các mặt cầu $\partial B(x, r)$ quanh một điểm cố định $x$, ở đây với $r = \frac12, 1, \frac32$. (b) Trung bình của $w(y) = \cos y_1$ trong $\mathbb{R}^3$ trên mặt cầu bán kính $r$ quanh $x = 0$. Trung bình đó bằng $\frac{\sin r}{r}$, một hàm chẵn của $r$ với giá trị $w(0) = 1$ tại $r = 0$.
:::

::: proposition prop:pwv-epd (Phương trình Euler, Poisson và Darboux) {lean="none: Mathlib has no spherical means in R^n with their derivative in the radius"}
Cho $n \ge 2$ và $x \in \mathbb{R}^n$.

1. Cho $w \in C^k(\mathbb{R}^n)$ với $k \ge 2$. Khi đó $M(x, r) = \frac{1}{n\omega_n} \int_{S^{n-1}} w(x + rz) \, d\sigma(z)$ thuộc lớp $C^k$ trên $\mathbb{R}^n \times \mathbb{R}$. Ta có $M(x, 0) = w(x)$, $M_r(x, 0) = 0$ và $M_{rr}(x, 0) = \frac1n \Delta w(x)$. Khi $r \ne 0$
$$ \Delta_x M = M_{rr} + \frac{n - 1}{r} M_r . $$ {#eq:pwv-darboux}
Khi $r \to 0$, vế phải dần tới $\Delta w(x)$.
2. Cho $u$ lớp $C^2$ trên $\mathbb{R}^n \times [0, T]$ với $u_{tt} = \Delta u$, $u(\cdot, 0) = g$ và $u_t(\cdot, 0) = h$. Khi đó $M(r, t) = M_u(x, r, t)$ thuộc lớp $C^2$ trên $\mathbb{R} \times [0, T]$ với $M(0, t) = u(x, t)$ và $M_r(0, t) = 0$. Khi $r \ne 0$
$$ M_{tt} = M_{rr} + \frac{n - 1}{r} M_r , \qquad M(r, 0) = M_g(x, r) , \quad M_t(r, 0) = M_h(x, r) . $$ {#eq:pwv-epd}
Tại $r = 0$, phương trình đúng khi thay $\frac{n-1}{r} M_r$ bằng giới hạn $(n - 1) M_{rr}(0, t)$ của nó.
:::

::: proof
*Tính chính quy.* Các đạo hàm của $w(x + rz)$ theo $x$ và $r$ đến cấp $k$ liên tục theo $(x, r, z)$. Với $(x, r)$ trong một tập bị chặn, chúng bị chặn, vì $z$ chạy trên mặt cầu compact. Độ đo $\sigma$ hữu hạn. Vậy theo @thm:mct-parameter-derivative và @thm:mct-parameter-continuity, ta có thể lấy đạo hàm $k$ lần dưới dấu tích phân, và các đạo hàm của $M$ liên tục. Điều này bao gồm cả $r = 0$. Trong phần 2, cùng lập luận đó áp dụng cho $u(x + rz, t)$ như một hàm của $(r, t)$.

*Điểm $r = 0$.* Tại đây $M(x, 0) = w(x)$. Đạo hàm $M_r(x, 0)$ là trung bình của $\nabla w(x) \cdot z$, và trung bình này bằng $0$ vì phép $z \mapsto -z$ đổi dấu của nó. Đạo hàm $M_{rr}(x, 0)$ là trung bình của $\sum_{i,j} w_{x_i x_j}(x) z_i z_j$. Khi $i \ne j$, trung bình của $z_i z_j$ bằng $0$, nhờ phép phản xạ $z_i \mapsto -z_i$. Do tính đối xứng, các trung bình của $z_1^2, \dots, z_n^2$ bằng nhau, và tổng của chúng bằng $1$. Vậy mỗi trung bình bằng $\frac1n$, và $M_{rr}(x, 0) = \frac1n \Delta w(x)$. Vì $M_r(x, 0) = 0$, thương $\frac1r M_r$ dần tới $M_{rr}(x, 0)$ khi $r \to 0$. Do đó vế phải của @eq:pwv-darboux dần tới $\frac1n \Delta w + \frac{n-1}{n} \Delta w = \Delta w(x)$.

*Phương trình.* Cả hai vế của @eq:pwv-darboux đều chẵn theo $r$, nên ta cho $r > 0$. Theo @lem:plp-mean-derivative và tọa độ cực (@thm:cvar-polar)
$$ r^{n-1} M_r(x, r) = \frac{1}{n\omega_n} \int_{B(x, r)} \Delta w \, dy = \int_0^r s^{n-1} M_{\Delta w}(x, s) \, ds . $$ {#eq:pwv-flux}
Hàm dưới dấu tích phân liên tục theo $s$. Ta lấy đạo hàm theo $r$ và được $(r^{n-1} M_r)_r = r^{n-1} M_{\Delta w}$, tức là $M_{rr} + \frac{n-1}{r} M_r = M_{\Delta w}$. Lấy đạo hàm theo $x$ dưới dấu tích phân cho $\Delta_x M = M_{\Delta w}$. Điều này chứng minh phần 1. Với phần 2, dùng @eq:pwv-flux với $w = u(\cdot, t)$ tại một thời điểm cố định. Khi đó $M_{\Delta u} = M_{u_{tt}} = M_{tt}$, trong đó bước cuối là lấy đạo hàm theo $t$ dưới dấu tích phân.
:::

## Ba chiều

Khi $n = 3$, phương trình @eq:pwv-epd trở thành phương trình của một dây.

::: corollary cor:pwv-string (Hàm $rM$ trong ba chiều) {lean="none: needs the Euler-Poisson-Darboux equation for spherical means, which Mathlib does not have"}
Cho $n = 3$, và cho $u$ và $M$ như trong phần 2 của @prop:pwv-epd. Khi đó $v(r, t) = rM(r, t)$ thuộc lớp $C^2$ trên $\mathbb{R} \times [0, T]$ và lẻ theo $r$. Hàm này thỏa mãn
$$ v_{tt} = v_{rr} , \qquad v(r, 0) = rM_g(x, r) , \quad v_t(r, 0) = rM_h(x, r) , \qquad v_r(0, t) = u(x, t) . $$ {#eq:pwv-radial-string}
:::

::: proof
Ta có $v_r = M + rM_r$ và $v_{rr} = 2M_r + rM_{rr} = r\big( M_{rr} + \frac2r M_r \big) = rM_{tt} = v_{tt}$ khi $r \ne 0$. Tại $r = 0$, cả $v_{rr} = 2M_r$ lẫn $v_{tt}$ đều bằng $0$. Giá trị $v_r(0, t)$ bằng $M(0, t) = u(x, t)$.
:::

::: example ex:pwv-plane-mean (Một sóng dừng trong không gian)
Hàm $u(y, t) = \cos y_1 \cos t$ là nghiệm của $u_{tt} = \Delta u$ trong $\mathbb{R}^3$. Trung bình của nó trên $\partial B(0, r)$ bằng $\frac{\sin r}{r} \cos t$, vì trung bình của một hàm của $z_1$ trên mặt cầu đơn vị trong $\mathbb{R}^3$ bằng $\frac12 \int_{-1}^1 \dots \, dz_1$. Vậy $v = \sin r \cos t$. Đây là sóng dừng của @ex:pwv-standing, và $v_r(0, t) = \cos t = u(0, t)$.
:::

Mẹo này có tác dụng vì $\frac{n-1}{r}$ bằng $\frac2r$ khi $n = 3$. Khi $n = 2$, không lũy thừa nào của $r$ biến @eq:pwv-epd thành phương trình của một dây. Khi $n = 5$, một tổ hợp của $rM$ và $r^2 M_r$ làm được việc đó (@exr:pwv-five).

::: check chk:pwv-spherical-means
1. Cho $w(y) = |y|^2$ trong $\mathbb{R}^n$. Hãy tìm $M(x, r)$ và kiểm tra @eq:pwv-darboux.
2. Vì sao $M_r(x, 0) = 0$, mặc dù $\nabla w(x)$ không nhất thiết bằng $0$?
3. Hàm $M = \frac{F(r - t)}{r}$ là nghiệm của phương trình trong @eq:pwv-epd với $n = 3$ và $r > 0$. Giả sử đó là trung bình của một nghiệm $u$ lớp $C^2$ trên $\mathbb{R}^3 \times [0, T]$. Hãy chứng minh rằng $F = 0$ trên $[-T, 0]$.
:::
