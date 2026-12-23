---
title: "Tiêu điểm và sự suy giảm"
source: content/N9-partial-differential-equations/06-wave-equation/07-pwv-focus.md
source_hash: "4bcc0e58"
translator: agent
reviewed_by: ""
---

## Dữ kiện xuyên tâm

Cho $n = 3$, $c = 1$, và cho $g$ và $h$ chỉ phụ thuộc vào $|x|$. Ta viết $g(x) = \gamma(|x|)$ và $h(x) = \eta(|x|)$ với các hàm chẵn $\gamma$ và $\eta$ trên $\mathbb{R}$. Các hàm này là $\gamma(s) = g(se_1)$ và $\eta(s) = h(se_1)$, nên chúng trơn như $g$ và $h$. Nếu $R$ là một phép quay thì $u(Rx, t)$ là một nghiệm với cùng dữ kiện. Vậy $u$ cũng xuyên tâm, và với $r = |x|$, trung bình của $u(\cdot, t)$ trên $\partial B(0, r)$ bằng $u(x, t)$. Với $r = |x| > 0$, @cor:pwv-string và công thức d'Alembert cho
$$ u(x, t) = \frac{(r + t) \gamma(r + t) + (r - t) \gamma(r - t)}{2r} + \frac{1}{2r} \int_{r - t}^{r + t} s \, \eta(s) \, ds . $$ {#eq:pwv-radial}

Ở xa gốc tọa độ, đây là tổng của hai sóng với thừa số $\frac1r$. Sóng chạy về tâm lớn lên như $\frac1r$.

::: proposition prop:pwv-focus (Mất một đạo hàm tại tiêu điểm) {lean="none: needs Kirchhoff's formula with radial data, which Mathlib does not have"}
Xét $u_{tt} = \Delta u$ trong $\mathbb{R}^3$ với dữ kiện xuyên tâm.

1. Nếu $g(x) = \gamma(|x|)$ thuộc lớp $C^3$ và $h(x) = \eta(|x|)$ thuộc lớp $C^2$ thì $u(0, t) = \gamma(t) + t \gamma'(t) + t \eta(t)$ với $t \ge 0$.
2. Với mỗi $\varepsilon > 0$, có một hàm xuyên tâm $g \in C^\infty(\mathbb{R}^3)$ với $g = 0$ khi $|x| \ge 2$ và $\sup |g| \le \varepsilon$, sao cho nghiệm ứng với nó và $h = 0$ có $u(0, 1) = \frac1\varepsilon$.
3. Cho $g(x) = (1 - |x|^2)^{5/2}$ khi $|x| \le 1$, $g(x) = 0$ khi $|x| > 1$, và $h = 0$. Khi đó $g$ thuộc lớp $C^2$ trên $\mathbb{R}^3$, nhưng không có hàm lớp $C^2$ nào trên $\mathbb{R}^3 \times [0, 1]$ là nghiệm của phương trình với dữ kiện này.
:::

::: proof
*Phần 1.* Các trung bình trên $\partial B(0, t)$ là $M_g(0, t) = \gamma(t)$ và $M_h(0, t) = \eta(t)$. Thay chúng vào @eq:pwv-kirchhoff.

*Phần 2.* Cho $\chi \ge 0$ là một hàm chẵn lớp $C^\infty$ trên $\mathbb{R}$ với $\chi \le 1$, $\chi(1) = 1$ và $\chi(s) = 0$ trừ khi $\frac12 < |s| < \frac32$. Đặt $\gamma(s) = \varepsilon \chi(s) \sin \frac{s - 1}{\varepsilon^2}$ với $s \ge 0$. Khi đó $g(x) = \gamma(|x|)$ trơn, vì hàm này bằng $0$ gần gốc tọa độ. Ta có $\gamma(1) = 0$ và $\gamma'(1) = \varepsilon \cdot \frac{1}{\varepsilon^2} = \frac1\varepsilon$. Theo phần 1, $u(0, 1) = \frac1\varepsilon$.

*Phần 3.* Hàm $\max(0, s)^{5/2}$ thuộc lớp $C^2$ trên $\mathbb{R}$, và $g$ là hợp của nó với $1 - |x|^2$. Vậy $g \in C^2$. Giả sử $u$ là một nghiệm lớp $C^2$ trên $\mathbb{R}^3 \times [0, 1]$. Theo @cor:pwv-string, hàm $v = rM_u(0, r, t)$ thuộc lớp $C^2$ với $v(r, 0) = r\gamma(r)$ và $v_t(r, 0) = 0$. Vậy công thức d'Alembert đúng với $v$, và khi $t < 1$
$$ u(0, t) = v_r(0, t) = \frac{d}{dt} \big( t \gamma(t) \big) = \frac{d}{dt} \Big( t (1 - t^2)^{5/2} \Big) = (1 - t^2)^{3/2} (1 - 6t^2) . $$
Khi $t \to 1$, đạo hàm cấp hai của vế phải có dáng điệu như $-15 (1 - t^2)^{-1/2}$ và không bị chặn. Điều này mâu thuẫn với $u \in C^2(\mathbb{R}^3 \times [0, 1])$.
:::

Theo phần 2, không có chặn nào dạng $\sup_x |u(x, t)| \le C(t) \sup |g|$ đúng được trong $\mathbb{R}^3$. Số hạng $t \sup|\nabla g|$ trong @eq:pwv-kirchhoff-bound là cần thiết. Trên một đường thẳng, $\sup |g|$ là đủ, theo @eq:pwv-stability. Phần 3 chỉ ra rằng không thể thay lớp $C^3$ trong @thm:pwv-kirchhoff bằng $C^2$. Ở xa tâm, @eq:pwv-radial không chứa đạo hàm nào của dữ kiện: sự mất mát xảy ra tại nơi sóng gặp chính nó.

::: example ex:pwv-focus (Một vỏ cầu chạy về tâm)
Cho $h = 0$, và cho $\gamma(s) = \big( 1 - (s - 3)^2 \big)^4$ khi $2 \le s \le 4$ và $\gamma = 0$ tại các $s \ge 0$ khác. Dữ kiện là một vỏ cầu bán kính $3$ với giá trị lớn nhất bằng $1$. Dữ kiện này thuộc lớp $C^3$, vì $\gamma$ và ba đạo hàm đầu của nó bằng $0$ tại $s = 2$ và $s = 4$. Vỏ cầu tách thành hai nửa, một nửa chạy ra ngoài và một nửa chạy vào trong.

Tại $t = 1.5$, vỏ cầu bên trong có bán kính $1.5$. Độ mạnh của nó ở đó bằng $\frac12 \cdot \frac{3}{1.5} = 1$. Tại tâm, nghiệm là $u(0, t) = \gamma(t) + t\gamma'(t)$. Giá trị này bằng $0$ cho đến $t = 2$, sau đó tăng đến $5.62$ tại $t = 2.667$, giảm xuống $-5.96$ tại $t = 3.414$, và bằng $0$ kể từ $t = 4$. Đạo hàm $\gamma'$ làm cho các giá trị trở nên lớn.

Khi $t > 4$, sóng chạy ra ngoài. Khi $r < t$, số hạng thứ hai trong @eq:pwv-radial bằng $-\frac{(t - r)\gamma(t - r)}{2r}$, vì $\gamma$ chẵn. Vậy vỏ cầu bên trong đi ra khỏi tiêu điểm với dấu ngược lại. Tại $t = 5$, nó có giá trị $-\frac{3}{2 \cdot 2} = -0.75$ tại $r = 2$, còn vỏ cầu bên ngoài có giá trị $\frac{3}{2 \cdot 8} = 0.1875$ tại $r = 8$ (@fig:pwv-focus).
:::

::: figure fig:pwv-focus {fig=n9-pwv-focus width=0.95}
Sóng xuyên tâm của @ex:pwv-focus theo khoảng cách $r$ đến tâm, (a) trước tiêu điểm tại $t = 1.5$, (b) gần tiêu điểm tại $t = 2.667$, (c) sau tiêu điểm tại $t = 5$. Đường cong nét đứt trong (a) là trạng thái ban đầu $\gamma$.
:::

## Sự suy giảm

Sau tiêu điểm, sóng trải ra trên những mặt cầu ngày càng lớn. Năng lượng của nó là tích phân của $\frac12 (u_t^2 + |\nabla u|^2)$, và Chương 8 chỉ ra rằng năng lượng này không thay đổi. Năng lượng nằm trong một vỏ cầu có bề dày cố định và diện tích xấp xỉ $4\pi t^2$. Vậy ta chờ đợi rằng $u$ giảm như $\frac1t$. Công thức Kirchhoff chứng minh điều đó, kèm theo một hằng số.

::: proposition prop:pwv-decay (Sự suy giảm trong ba chiều) {lean="none: needs Kirchhoff's formula and surface integrals on spheres, which Mathlib does not have"}
Cho $g \in C^3(\mathbb{R}^3)$ và $h \in C^2(\mathbb{R}^3)$ bằng $0$ bên ngoài hình cầu $B(0, a)$. Cho $|g| \le A$, $|\nabla g| \le A_1$ và $|h| \le B$ trên $\mathbb{R}^3$. Khi đó với mọi $x \in \mathbb{R}^3$ và $t > 0$
$$ |u(x, t)| \le \frac at \big( A + aA_1 + aB \big) . $$ {#eq:pwv-decay}
Lũy thừa của $t$ là tốt nhất: nếu $g = 0$ và $h(x) = \eta(|x|) \ge 0$ không đồng nhất bằng $0$ thì $u(x, t) = \frac{1}{2t} \int_0^a s \, \eta(s) \, ds > 0$ khi $|x| = t \ge \frac a2$.
:::

Ý tưởng là phần nằm trong hình cầu $B(0, a)$ của một mặt cầu bán kính bất kỳ có diện tích không quá $4\pi a^2$. Trong @eq:pwv-kirchhoff-surface, diện tích này được chia cho $4\pi t^2$, và một thừa số $t$ quay lại cùng với $\nabla g$ và $h$. @exr:pwv-decay yêu cầu chứng minh.

Chặn này dành cho giá trị lớn nhất trên mọi $x$. Tại một điểm cố định $x$, nghiệm bằng $0$ sau thời điểm $|x| + a$, theo nguyên lý Huygens.

::: check chk:pwv-focus
1. Cho $g = 0$ và $h(x) = |x|^2$. Hãy tìm $u(x, t)$ từ @eq:pwv-radial.
2. Trong @ex:pwv-focus, vì sao $u(0, t) = 0$ khi $t \ge 4$?
3. Dùng @prop:pwv-decay cho dữ kiện với $a = 1$, $A = 0$ và $B = 1$. Hãy so sánh chặn tại $t = 5$ với giá trị trong @ex:pwv-sound.
:::
