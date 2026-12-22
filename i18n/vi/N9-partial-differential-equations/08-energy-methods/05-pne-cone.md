---
title: "Tốc độ hữu hạn"
source: content/N9-partial-differential-equations/08-energy-methods/05-pne-cone.md
source_hash: "27e4a3b8"
translator: agent
reviewed_by: ""
---

Một ngọn đèn lóe sáng ở khoảng cách $300$ mét. Trong một micrô giây, không ai ở đây có thể biết điều đó. Công thức Kirchhoff cho thấy điều này trong $\mathbb{R}^3$, còn năng lượng cho thấy nó trong mọi số chiều. Ý tưởng là đo năng lượng trong một hình cầu co lại với tốc độ $1$. Không sóng nào đủ nhanh để đi vào hình cầu đó từ bên ngoài.

## Năng lượng trong một nón

Cho $x_0 \in \mathbb{R}^n$ và $t_0 > 0$. *Nón ngược thời gian* với đỉnh $(x_0, t_0)$ là tập mọi điểm $(x, t)$ với $0 \le t \le t_0$ và $|x - x_0| \le t_0 - t$. Ta viết $B_r$ cho hình cầu mở tâm $x_0$ bán kính $r$. Năng lượng của $u$ trên lát cắt tại thời điểm $t$ là
$$ e(t) = \frac12 \int_{B_{t_0 - t}} \big( u_t^2 + |\nabla u|^2 \big) \, dx , \qquad 0 \le t \le t_0 . $$ {#eq:pne-cone-energy}

::: theorem thm:pne-cone (Tốc độ hữu hạn qua năng lượng) {lean="none: needs the divergence theorem on a truncated cone for the energy identity, which Mathlib does not have"}
Cho $n \ge 1$, cho $\Omega \subseteq \mathbb{R}^n$ mở với $\bar B_{t_0} \subset \Omega$, và cho $u$ thuộc lớp $C^2$ trên $\Omega \times [0, t_0]$. Giả sử $u_{tt} = \Delta u$ trong nón ngược thời gian.

1. Hàm $e$ không tăng. Với $0 < t < t_0$
$$ e'(t) = -\frac12 \int_{\partial B_{t_0 - t}} \big( u_t^2 + |\nabla u|^2 - 2 u_t \, \partial_\nu u \big) \, dS \le 0 . $$ {#eq:pne-cone-rate}
2. Nếu $u = u_t = 0$ trên $\bar B_{t_0}$ tại $t = 0$ thì $u = 0$ trong cả nón.
:::

::: proof
Kế hoạch: hình cầu co lại, điều này lấy đi phần năng lượng ở mép của nó. Năng lượng có chảy vào qua mép, nhưng không bao giờ nhiều hơn phần đó.

*Phần 1.* Đặt $q = \frac12 (u_t^2 + |\nabla u|^2)$, và với $0 < t < t_0$ và $0 < r \le t_0$ đặt $\Phi(r, t) = \int_{B_r} q(x, t) \, dx$. Theo tọa độ cực (@thm:cvar-polar), $\Phi(r, t)$ là tích phân trên $0 < s < r$ của $\int_{\partial B_s} q \, dS$, một hàm liên tục theo $s$. Vậy $\partial_r \Phi = \int_{\partial B_r} q \, dS$. Theo @thm:mct-parameter-derivative, $\partial_t \Phi = \int_{B_r} q_t \, dx$. Cả hai đều liên tục theo $(r, t)$. Trong nón
$$ q_t = u_t \, u_{tt} + \nabla u \cdot \nabla u_t = u_t \, \Delta u + \nabla u \cdot \nabla u_t = \operatorname{div} ( u_t \nabla u ) . $$ {#eq:pne-local-balance}
Vì $e(t) = \Phi(t_0 - t, t)$, quy tắc dây chuyền và định lý divergence trong hình cầu cho
$$ e'(t) = -\int_{\partial B_{t_0 - t}} q \, dS + \int_{\partial B_{t_0 - t}} u_t \, \partial_\nu u \, dS , $$
và đây là @eq:pne-cone-rate. Hàm dưới dấu tích phân ở đó không âm, vì
$$ 2 |u_t \, \partial_\nu u| \le 2 |u_t| \, |\nabla u| \le u_t^2 + |\nabla u|^2 . $$ {#eq:pne-flux}
Vậy $e' \le 0$ trên $(0, t_0)$. Các đạo hàm của $u$ liên tục đến tận $t = 0$ và $t = t_0$, nên $e$ liên tục trên $[0, t_0]$, và nó không tăng trên đoạn đó.

*Phần 2.* Ở đây $\nabla u = 0$ và $u_t = 0$ trên $B_{t_0}$ tại $t = 0$, nên $e(0) = 0$. Vì $0 \le e(t) \le e(0)$, ta được $u_t = 0$ trong nón. Nếu $(x, t)$ thuộc nón thì $(x, s)$ cũng thuộc nón với $0 \le s \le t$. Do đó $u(x, t) = u(x, 0) + \int_0^t u_t(x, s) \, ds = 0$.
:::

@fig:pne-cone cho thấy sự cân bằng này. Vectơ $-u_t \nabla u$ là dòng năng lượng. Độ lớn của nó không vượt quá mật độ $q$, nên năng lượng di chuyển với tốc độ không quá $1$. Phần rời khỏi hình cầu không mất đi: nó nằm ở bên ngoài. Trong ví dụ của hình, $e$ giảm theo hai bước, vì $g'^2$ có hai bướu, mỗi bướu ở một phía của $x = 0$. Chúng lần lượt vượt qua mép, và tại $t = \frac12$ một nửa năng lượng đã rời đi.

::: figure fig:pne-cone {fig=n9-pne-cone width=0.95}
(a) Nón ngược thời gian với $n = 1$ và đỉnh $(0, 1)$. Các lát cắt co lại với tốc độ $1$, và năng lượng có thể rời đi qua mép nhưng không thể đi vào. (b) Năng lượng $e(t)$ trên các lát cắt với $u = \frac12 (g(x + t) + g(x - t))$ và $g(x) = e^{-10x^2}$, chia cho $e(0)$. Để so sánh, hình cũng vẽ năng lượng trên khoảng cố định $(-1, 1)$, theo cùng thang đo.
:::

::: definition def:pne-finite-speed (Tốc độ lan truyền hữu hạn) {lean="none: an informal name for the property that waves move with at most a speed, not a definition to state"}
Một phương trình tiến hóa có **tốc độ lan truyền hữu hạn** nếu có một số $c$ với tính chất sau. Với mọi $x_0$ và $t_0 > 0$, hai nghiệm có cùng dữ kiện trên hình cầu $|x - x_0| \le c \, t_0$ có cùng giá trị tại $(x_0, t_0)$.
:::

Hiệu của hai nghiệm $C^2$ của $u_{tt} = \Delta u$ thỏa mãn phần 2 của định lý, nên phương trình sóng có tốc độ hữu hạn, với $c = 1$ trong đơn vị của ta (@fig:pne-influence). Với phương trình truyền nhiệt không có $c$ nào như vậy, kể cả khi chỉ xét các nghiệm bị chặn (@def:pht-infinite-speed). Với dữ kiện khác nhau trên hình cầu, phần 1 so sánh hai nghiệm: năng lượng của hiệu trên $B_{t_0 - t}$ không vượt quá năng lượng của nó trên $B_{t_0}$ lúc ban đầu.

::: figure fig:pne-influence {fig=n9-pne-influence width=0.95}
Hai nghiệm của $u_{tt} = u_{xx}$ bắt đầu từ trạng thái nghỉ, tại các thời điểm $t = 0$, $0.4$ và $0.8$. Nghiệm thứ nhất bắt đầu với $g(x) = e^{-8x^2}$, nghiệm thứ hai với $g(x) + 0.7 \, \beta(x)$. Ở đây $\beta(x) = \big( 1 - 4 (x - \frac32)^2 \big)^3$ khi $1 < x < 2$ và $\beta = 0$ ở những nơi khác. Dữ kiện trùng nhau khi $|x| \le 1$, và các nghiệm trùng nhau khi $|x| \le 1 - t$, tức là trên phần được tô đậm.
:::

::: corollary cor:pne-support (Sóng có giá compact) {lean="none: needs the energy inequality on cones for the wave equation, which Mathlib does not have"}
Cho $u$ là một nghiệm $C^2$ của $u_{tt} = \Delta u$ trên $\mathbb{R}^n \times [0, T]$, và giả sử $u = u_t = 0$ khi $|x| > R$ tại $t = 0$. Khi đó $u(x, t) = 0$ khi $|x| > R + t$, và năng lượng $E(t)$ trên $\mathbb{R}^n$ hữu hạn và không đổi.
:::

::: proof
Nếu $|x| > R + t$ thì hình cầu đóng tâm $x$ bán kính $t$ không chứa điểm nào với $|y| \le R$. Vậy phần 2 của định lý cho $u(x, t) = 0$. Cho $U$ là hình cầu $|x| < R + T + 1$. Gần $\partial U$ ta có $u = 0$ với mọi $t$, nên @eq:pne-wave-energy cho $E' = 0$.
:::

## Bài toán Cauchy trong không gian ba chiều

::: corollary cor:pne-wave-r3 (Bài toán Cauchy cho phương trình sóng trong $\mathbb{R}^3$) {lean="none: needs Kirchhoff's formula and the energy inequality on cones, which Mathlib does not have"}
Cho $T > 0$. Gọi $X$ là tập mọi cặp $(g, h)$ với $g \in C^3(\mathbb{R}^3)$, $h \in C^2(\mathbb{R}^3)$ và $g$, $\nabla g$, $h$ bị chặn, với khoảng cách
$$ \sup |g - \tilde g| + \sup |\nabla g - \nabla\tilde g| + \sup |h - \tilde h| . $$ {#eq:pne-distance}
Gọi $Y$ là tập các hàm bị chặn lớp $C^2$ trên $\mathbb{R}^3 \times [0, T]$, với khoảng cách $\sup |u - \tilde u|$. Khi đó bài toán $u_{tt} = \Delta u$, $u(\cdot, 0) = g$, $u_t(\cdot, 0) = h$ đặt chỉnh theo nghĩa của @def:pcl-well-posed. Nghiệm của nó được cho bởi công thức Kirchhoff, và khoảng cách giữa hai nghiệm trong $Y$ không vượt quá $\max(1, T)$ lần khoảng cách giữa các dữ kiện của chúng.
:::

::: proof
*Sự tồn tại.* Theo @thm:pwv-kirchhoff, công thức @eq:pwv-kirchhoff cho một nghiệm lớp $C^2$. Nghiệm này bị chặn theo @eq:pwv-kirchhoff-bound: $|u(x, t)| \le \sup |g| + t \sup |\nabla g| + t \sup |h|$.

*Tính duy nhất.* Hiệu của hai nghiệm có dữ kiện $0$. Với $0 < t_0 \le T$, phần 2 của @thm:pne-cone cho thấy hiệu đó bằng $0$ tại $(x_0, t_0)$, với mỗi $x_0$.

*Sự phụ thuộc vào dữ kiện.* Phương trình là tuyến tính. Vậy $u - \tilde u$ là nghiệm ứng với $(g - \tilde g, h - \tilde h)$, và chặn trên áp dụng được cho nó với $t \le T$.
:::

Đây là phần thứ ba của cột mốc của cuốn sách này, sau hình cầu và bài toán Cauchy cho nhiệt. Tính duy nhất ở đây không cần chặn nào cho $u$ ở vô cùng. Với nhiệt, một chặn như vậy là cần thiết (@thm:pht-tychonoff). Nón tạo nên sự khác biệt: những gì xảy ra ở xa không có đủ thời gian để tới.

::: check chk:pne-cone
1. Cho $u_{tt} = 4 \Delta u$ trong $\mathbb{R}^2$. Hai bộ dữ kiện phải trùng nhau trên tập nào để các nghiệm trùng nhau tại $((0, 0), 3)$?
2. Cho $n = 1$. Hãy chứng tỏ rằng $e' = 0$ với mọi $t$ trong @eq:pne-cone-rate chỉ khi $u$ là hằng số trong nón.
3. Một sóng $C^2$ trong $\mathbb{R}^n$ có $h = 0$ và $g = 5$ khi $|x| \le 2$. Hãy tìm $u(0, t)$ khi $t \le 2$.
:::
