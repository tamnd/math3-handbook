---
title: "Hình cầu"
source: content/N9-partial-differential-equations/04-green-poisson/04-pgn-ball.md
source_hash: "5251eb7a"
translator: agent
reviewed_by: ""
---

## Điểm ảnh

Cho $x$ là một điểm của hình cầu $B(0, r)$, $x \ne 0$. Không có điểm nào ở bên ngoài có cùng khoảng cách như $x$ tới mọi điểm của mặt cầu. Nhưng có một điểm mà các khoảng cách của nó tỉ lệ với các khoảng cách của $x$ theo một tỉ số không đổi, và như vậy là đủ. Đặt
$$ \tilde x = \frac{r^2}{|x|^2} \, x . $$ {#eq:pgn-image-point}
Đây là điểm trên tia từ $0$ qua $x$ với $|x| \, |\tilde x| = r^2$. Với $|y| = r$, ta tính
$$ |x|^2 |y - \tilde x|^2 = |x|^2 r^2 - 2 r^2 \, x \cdot y + r^4 = r^2 \big( |x|^2 - 2 x \cdot y + r^2 \big) = r^2 |y - x|^2 . $$
Do đó
$$ |y - x| = \frac{|x|}{r} \, |y - \tilde x| \qquad \text{khi } |y| = r . $$ {#eq:pgn-ratio}
@fig:pgn-ball-image cho thấy lý do. Hai tam giác $0xy$ và $0y\tilde x$ có cùng góc tại $0$, và $\frac{|x|}{r} = \frac{r}{|\tilde x|}$. Vậy chúng đồng dạng.

::: figure fig:pgn-ball-image {fig=n9-pgn-ball-image width=0.7}
Điểm ảnh $\tilde x$ của $x$ qua một đường tròn bán kính $r$, với $|x| \, |\tilde x| = r^2$. Hai tam giác $0xy$ và $0y\tilde x$ đồng dạng với tỉ số $\frac{|x|}{r}$, với mỗi điểm $y$ của đường tròn.
:::

Vậy với $|y| = r$, giá trị $\Phi(y - x)$ bằng $\Phi\big( \frac{|x|}{r} (y - \tilde x) \big)$, và xem như một hàm của $y$, hàm này điều hòa trừ tại $\tilde x$, ở ngoài hình cầu. Thừa số $\frac{|x|}{r}$ không ảnh hưởng đến điều này, theo @prop:plp-rotation. Với $x = 0$, giá trị trên mặt cầu là hằng số $\Phi(r e_1)$. Vậy hình cầu có hàm Green
$$ G(x, y) = \Phi(y - x) - \Phi\Big( \frac{|x|}{r} (y - \tilde x) \Big) \quad (x \ne 0) , \qquad G(0, y) = \Phi(y) - \Phi(r e_1) . $$ {#eq:pgn-ball-green}
Với $n = 3$, số hạng thứ hai là thế của điện tích $-\frac{r}{|x|}$ tại $\tilde x$. Điện tích ảnh có độ lớn lớn hơn $1$. Phép tính ở trên, giờ làm với mọi $y$, cho
$$ \frac{|x|^2}{r^2} |y - \tilde x|^2 = \frac{|x|^2 |y|^2}{r^2} - 2 x \cdot y + r^2 . $$ {#eq:pgn-symmetric-form}
Biểu thức này đối xứng theo $x$ và $y$, như @prop:pgn-symmetry đòi hỏi, và nó bao hàm cả trường hợp $x = 0$.

## Nhân Poisson

Tiếp theo ta tính $-\partial_\nu G$ trên mặt cầu. Cho $|y| = r$ và $x \ne 0$. Theo @eq:pgn-gradient và quy tắc dây chuyền, với $\lambda = \frac{|x|}{r}$,
$$ \nabla_y G(x, y) = -\frac{y - x}{n\omega_n |y - x|^n} + \frac{\lambda^2 (y - \tilde x)}{n\omega_n \lambda^n |y - \tilde x|^n} = -\frac{(y - x) - (\lambda^2 y - x)}{n\omega_n |y - x|^n} , $$
vì $\lambda |y - \tilde x| = |y - x|$ và $\lambda^2 \tilde x = x$. Tử số bằng $(1 - \lambda^2) y$. Pháp tuyến là $\nu = \frac{y}{r}$, và $y \cdot \frac{y}{r} = r$. Vậy $-\partial_\nu G = \frac{(1 - \lambda^2) r}{n\omega_n |x - y|^n}$, và đó là hàm trong định nghĩa sau. Với $x = 0$, cùng công thức đó suy ra từ $G(0, y)$.

::: definition def:pgn-poisson-ball (Nhân Poisson của hình cầu)
**Nhân Poisson của hình cầu** $B(0, r)$ là
$$ K(x, y) = \frac{r^2 - |x|^2}{n\omega_n r \, |x - y|^n} , \qquad |x| < r , \ |y| = r . $$ {#eq:pgn-kernel}
:::

::: lean def:pgn-poisson-ball
:::

Với $n = 2$ và $r = 1$, nhân này bằng $\frac{1}{2\pi} \, \frac{1 - |x|^2}{|x - y|^2}$, tức là [[poisson-kernel|nhân Poisson]] của hình tròn. Với $x = 0$, nhân bằng $\frac{1}{n\omega_n r^{n-1}}$, và khi đó tích phân là trung bình trên mặt cầu. Khi $x$ tiến gần mặt cầu, nhân dồn khối lượng của nó về gần điểm $\frac{r}{|x|} x$ (@fig:pgn-kernel).

::: figure fig:pgn-kernel {fig=n9-pgn-kernel width=0.8}
Nhân Poisson của hình cầu đơn vị trong $\mathbb{R}^3$, nhân với diện tích $4\pi$, theo góc giữa $x$ và $y$, với $|x| = 0.2$, $0.5$ và $0.8$. Trung bình trên mặt cầu bằng $1$ với mỗi $x$. Thang dọc là thang lôgarit.
:::

## Sự tồn tại với dữ kiện liên tục

::: theorem thm:pgn-poisson-ball (Công thức Poisson cho hình cầu) {lean="none: Mathlib has no Poisson formula for a ball in R^n and no surface integrals on a sphere with the normal derivative"}
Cho $g$ liên tục trên mặt cầu $\partial B(0, r)$ trong $\mathbb{R}^n$, $n \ge 2$. Đặt
$$ u(x) = \int_{\partial B(0, r)} K(x, y) \, g(y) \, dS(y) \ \ (|x| < r) , \qquad u(x) = g(x) \ \ (|x| = r) . $$ {#eq:pgn-poisson-ball}
Khi đó $u$ điều hòa trên $B(0, r)$ và liên tục trên $\bar B(0, r)$.
:::

::: proof
*Bước 1: $K$ điều hòa theo $x$.* Cố định $y$ với $|y| = r$ và đặt $z = x - y$. Từ $x = y + z$ ta được $r^2 - |x|^2 = -2 y \cdot z - |z|^2$, và
$$ n \omega_n r \, K(x, y) = -2 \sum_{i=1}^n y_i \, \frac{z_i}{|z|^n} - |z|^{2 - n} . $$ {#eq:pgn-kernel-split}
Hàm $|z|^{2-n}$ điều hòa khi $z \ne 0$, và nó là hằng nếu $n = 2$. Theo @eq:pgn-gradient, $\frac{z_i}{|z|^n}$ bằng một hằng số nhân với $\partial_i \Phi(z)$, và đạo hàm của các hàm điều hòa là điều hòa. Vậy $K$ điều hòa theo $x$ trên $B(0, r)$. Hơn nữa $K > 0$.

*Bước 2: khối lượng bằng $1$.* Đặt $m(x) = \int_{\partial B(0, r)} K(x, y) \, dS(y)$. Với $|x| \le \rho < r$ và $|y| = r$ ta có $|x - y| \ge r - \rho$. Vậy ở đó $K$ và mọi đạo hàm của nó theo $x$ đều bị chặn, và độ đo $dS$ hữu hạn. Theo @thm:mct-parameter-derivative, ta có thể lấy đạo hàm hai lần dưới dấu tích phân, và các đạo hàm thu được liên tục. Theo bước 1, $m$ điều hòa. Nếu $R$ là một ma trận trực giao thì $K(Rx, Ry) = K(x, y)$, và $dS$ bất biến qua $R$ (@thm:cvar-polar). Vậy $m(Rx) = m(x)$, và $m$ là hằng trên mỗi mặt cầu tâm $0$. Theo tính chất giá trị trung bình, hằng số này bằng $m(0)$. Vì $K(0, y) = \frac{1}{n\omega_n r^{n-1}}$, ta có $m(0) = 1$.

*Bước 3: $u$ điều hòa.* Đặt $M = \max |g|$. Các đạo hàm của $K(x, y) g(y)$ theo $x$ bị chặn bởi các cận ở bước 2 nhân với $M$. Vậy ta lại có thể lấy đạo hàm dưới dấu tích phân, và $\Delta u(x) = \int \Delta_x K(x, y) g(y) \, dS(y) = 0$.

*Bước 4: các giá trị biên.* Cho $|x_0| = r$ và $\varepsilon > 0$. Chọn $\delta > 0$ sao cho $|g(y) - g(x_0)| \le \varepsilon$ khi $|y| = r$, $|y - x_0| < \delta$. Cho $|x| < r$ và $|x - x_0| < \frac{\delta}{2}$. Theo bước 2,
$$ |u(x) - g(x_0)| = \Big| \int K(x, y) \big( g(y) - g(x_0) \big) \, dS(y) \Big| \le \varepsilon + 2M \int_{|y - x_0| \ge \delta} K(x, y) \, dS(y) . $$ {#eq:pgn-near-boundary}
Trong tích phân cuối, $|x - y| \ge \frac{\delta}{2}$. Vậy tích phân này không vượt quá $\frac{r^2 - |x|^2}{n\omega_n r} \big( \frac{2}{\delta} \big)^n \cdot n\omega_n r^{n-1}$. Khi $x \to x_0$ thì $|x| \to r$, và số này dần tới $0$. Vậy $|u(x) - g(x_0)| \le 2\varepsilon$ với $x$ gần $x_0$. Dọc theo mặt cầu, $u = g$ liên tục. Vậy $u$ liên tục trên $\bar B(0, r)$.
:::

Chứng minh không dùng hàm điều hòa dưới nào. Điều này quan trọng, vì nâng điều hòa của @prop:plp-lift cần một nghiệm của bài toán Dirichlet trong một hình cầu. Vậy phép nâng tồn tại với mỗi hình cầu $\bar B \subset U$.

::: theorem thm:pgn-dirichlet-ball (Bài toán Dirichlet trong một hình cầu) {lean="none: Mathlib has no Poisson integral for a ball in R^n and no boundary limits of it"}
Cho $B = B(a, r)$ là một hình cầu trong $\mathbb{R}^n$, $n \ge 2$, và cho $g$ liên tục trên $\partial B$.

1. Có đúng một hàm $u$ liên tục trên $\bar B$, điều hòa trên $B$, và bằng $g$ trên $\partial B$. Hàm đó là
$$ u(x) = \frac{r^2 - |x - a|^2}{n\omega_n r} \int_{\partial B} \frac{g(y)}{|x - y|^n} \, dS(y) , \qquad x \in B . $$ {#eq:pgn-poisson-general}
2. Nếu $u_1$ và $u_2$ ứng với các dữ kiện $g_1$ và $g_2$ thì $\max_{\bar B} |u_1 - u_2| = \max_{\partial B} |g_1 - g_2|$.
:::

::: proof
Với $a = 0$, hàm của @thm:pgn-poisson-ball là một nghiệm. Với $a$ tổng quát, ta tịnh tiến: $u(x + a)$ điều hòa trên $B(0, r)$ khi và chỉ khi $u$ điều hòa trên $B$. Có nhiều nhất một nghiệm, và phần 2 đúng, theo @cor:plp-uniqueness.
:::

Đây là phần thứ nhất của cột mốc của cuốn sách này. Bài toán Dirichlet trong một hình cầu là đặt chỉnh: nghiệm tồn tại, duy nhất, và phụ thuộc liên tục vào dữ kiện (@def:pcl-well-posed). Hơn nữa, mỗi hàm liên tục trên $\bar B$ và điều hòa trên $B$ là tích phân Poisson của các giá trị biên của nó. Vậy @eq:pgn-poisson-general cho mọi giá trị bên trong từ các giá trị trên mặt cầu, như công thức Cauchy làm với các hàm chỉnh hình.

::: remark rem:pgn-bounded-data (Dữ kiện có bước nhảy)
Các bước 1 đến 3 chỉ cần $g$ bị chặn và đo được. Bước 4 cần $g$ liên tục tại đúng một điểm $x_0$. Vậy với một hàm Borel bị chặn $g$, tích phân Poisson là điều hòa, nằm giữa $\inf g$ và $\sup g$, và có giới hạn $g(x_0)$ tại mỗi điểm mà $g$ liên tục.
:::

::: example ex:pgn-hemisphere (Hình cầu có nửa trên nóng)
Cho $n = 3$, $r = 1$, và cho $g = 1$ trên nửa trên của mặt cầu và $0$ trên nửa dưới. Tại điểm $x = (0, 0, h)$ với $0 < |h| < 1$ và với một điểm $y$ của mặt cầu ở độ cao $t$, ta có $|x - y|^2 = 1 + h^2 - 2ht$. Dải của mặt cầu nằm giữa $t$ và $t + dt$ có diện tích $2\pi \, dt$. Vậy
$$ u(0, 0, h) = \frac{1 - h^2}{2} \int_0^1 \frac{dt}{(1 + h^2 - 2ht)^{3/2}} = \frac12 \Big( 1 + \frac1h \Big( 1 - \frac{1 - h^2}{\sqrt{1 + h^2}} \Big) \Big) . $$ {#eq:pgn-hemisphere}
Với $h = \frac12$, giá trị này bằng $\frac12 \big( 1 + 2 \big( 1 - \frac{0.75}{1.118034} \big) \big) = 0.8291796$. Tại $h = -\frac12$, nhiệt độ bằng $1 - 0.8291796 = 0.1708204$. Với $h$ nhỏ, nó xấp xỉ $\frac12 + \frac34 h$. Khi $h \to 1$, nó dần tới $1$, như @rem:pgn-bounded-data khẳng định. Trên xích đạo, $g$ có bước nhảy, và ở đó $u$ không có giới hạn.
:::

::: check chk:pgn-ball
1. Tìm $\tilde x$ với $x = (0, 0, \frac12)$ trong hình cầu đơn vị. Kiểm tra @eq:pgn-ratio với cực bắc $y = (0, 0, 1)$ và với $y = (1, 0, 0)$.
2. Trong chứng minh, thừa số $r^2 - |x|^2$ phát huy tác dụng ở đâu?
3. Tính $\int_{\partial B(0, 1)} K(x, y) \, y_1 \, dS(y)$ với $|x| < 1$.
:::
