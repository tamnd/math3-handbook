---
title: "Một điện tích điểm"
source: content/N9-partial-differential-equations/04-green-poisson/01-pgn-opening.md
source_hash: "ba957fb0"
translator: agent
reviewed_by: ""
---

## Nghiệm cơ bản

Một nguồn nhỏ đặt tại gốc tọa độ của $\mathbb{R}^n$ tỏa ra một đơn vị nhiệt trong mỗi đơn vị thời gian. Trạng thái là dừng. Ở khoảng cách $r$, nhiệt độ bằng bao nhiêu? Lượng nhiệt đi qua mặt cầu bán kính $r$ trong một đơn vị thời gian bằng $1$, với mỗi $r$. Do tính đối xứng, thông lượng như nhau tại mọi điểm của mặt cầu, và mặt cầu có diện tích $n\omega_n r^{n-1}$. Vậy nhiệt độ $\varphi(r)$ thỏa mãn
$$ -\varphi'(r) = \frac{1}{n \omega_n r^{n-1}} . $$ {#eq:pgn-flux-density}
Lấy tích phân, ta được $\varphi$ sai khác một hằng số. Với $n \ge 3$, ta chọn hằng số sao cho $\varphi(r) \to 0$ khi $r \to \infty$. Với $n = 2$ thì không thể làm vậy, và ta chọn $\varphi(1) = 0$.

::: definition def:pgn-phi (Nghiệm cơ bản của toán tử Laplace)
Với $x \in \mathbb{R}^n$, $x \ne 0$, đặt
$$ \Phi(x) = -\frac{1}{2\pi} \log |x| \ \ (n = 2) , \qquad \Phi(x) = \frac{1}{n(n - 2)\omega_n} \, |x|^{2 - n} \ \ (n \ge 3) . $$ {#eq:pgn-phi}
:::

::: lean def:pgn-phi
:::

Trong $\mathbb{R}^3$ ta có $\omega_3 = \frac{4\pi}{3}$ và $\Phi(x) = \frac{1}{4\pi|x|}$. Trong mặt phẳng, $\Phi$ âm khi $|x| > 1$. Hàm này điều hòa khi $x \ne 0$, theo @prop:plp-radial. Các đạo hàm cấp một của nó là
$$ \nabla \Phi(x) = -\frac{x}{n \omega_n |x|^n} , \qquad |\nabla \Phi(x)| = \frac{1}{n \omega_n |x|^{n-1}} , $$ {#eq:pgn-gradient}
với mọi $n \ge 2$. Cũng hàm này là thế điện của một điện tích điểm bằng $1$ trong một hệ đơn vị thích hợp, và $-\nabla\Phi$ là trường của điện tích đó (@fig:pgn-opening). Từ đây ta dùng ngôn ngữ của điện học: một điện tích $q$ tại điểm $a$ có thế $q \, \Phi(x - a)$.

::: figure fig:pgn-opening {fig=n9-pgn-opening width=0.95}
(a) Trường $-\nabla \Phi$ của một điện tích điểm và các tập mức của $\Phi$ trong một mặt phẳng đi qua điện tích, với $n = 3$. Các giá trị của $\Phi$ trên các đường tròn cách đều nhau, nên các đường tròn dày lên gần điện tích. (b) Hàm $\Phi(r)$ với $n = 2$ và $n = 3$. Với $n = 2$, thế không bị chặn dưới khi $r \to \infty$.
:::

::: example ex:pgn-flux (Thông lượng qua mỗi mặt cầu)
Trên mặt cầu $\partial B(0, r)$, pháp tuyến hướng ra ngoài là $\nu = \frac{x}{r}$, nên $\partial_\nu \Phi = \nabla\Phi \cdot \nu = -\frac{1}{n\omega_n r^{n-1}}$. Đại lượng này là hằng trên mặt cầu, và
$$ \int_{\partial B(0, r)} \partial_\nu \Phi \, dS = -1 \qquad \text{với mỗi } r > 0 . $$ {#eq:pgn-flux}
Nếu $\Phi$ có một mở rộng lớp $C^2$ lên toàn hình cầu thì định lý divergence sẽ cho $0$ ở đây. Toàn bộ thông lượng đến từ điểm $0$.
:::

Theo @prop:cvar-power-integrable, hàm $|x|^{-a}$ khả tích gần $0$ khi và chỉ khi $a < n$. Vậy $\Phi$ và $\nabla\Phi$ là [[locally-integrable-function|khả tích địa phương]] trên $\mathbb{R}^n$. Các đạo hàm cấp hai có độ lớn cỡ $|x|^{-n}$, nên chúng không khả tích địa phương. Do đó ta không thể đặt cả hai đạo hàm của $\Delta$ lên $\Phi$.

## Phương trình Poisson

Một điện tích phân bố với mật độ $f$ là tổng của các điện tích nhỏ $f(y) \, dy$ tại các điểm $y$. Thế của nó phải là tích phân của các thế.

::: definition def:pgn-newtonian (Thế vị Newton)
Cho $f$ liên tục trên $\mathbb{R}^n$, với $f = 0$ ở ngoài một hình cầu. **Thế vị Newton** của $f$ là
$$ u(x) = \int_{\mathbb{R}^n} \Phi(x - y) f(y) \, dy = \int_{\mathbb{R}^n} \Phi(z) f(x - z) \, dz . $$ {#eq:pgn-newtonian}
:::

::: lean def:pgn-newtonian
:::

Các tích phân này hội tụ, vì $\Phi$ khả tích địa phương còn $f$ bị chặn và triệt tiêu ở xa. Phương trình $-\Delta u = f$ là **phương trình Poisson**.

::: theorem thm:pgn-newtonian (Thế vị Newton giải phương trình Poisson) {lean="none: Mathlib has no Newtonian potential and no derivative of a convolution with a singular kernel"}
Cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}^n$, với $f = 0$ ở ngoài một hình cầu $B(0, R)$. Khi đó thế vị Newton $u$ của nó thuộc lớp $C^2$ trên $\mathbb{R}^n$, và $-\Delta u = f$. Với mọi $i$ và $j$,
$$ \partial_i u(x) = \int \partial_i \Phi(z) \, f(x - z) \, dz , \qquad \partial_j \partial_i u(x) = \int \partial_i \Phi(z) \, \partial_j f(x - z) \, dz . $$ {#eq:pgn-derivatives}
:::

::: proof
Kế hoạch như sau: đặt đạo hàm cấp một lên $f$, rồi chuyển nó sang $\Phi$ bằng định lý divergence ở ngoài một hình cầu nhỏ. Sau đó đặt đạo hàm thứ hai lên $f$. Như vậy không có đạo hàm cấp hai nào của $\Phi$ bị lấy tích phân gần $0$.

*Bước 1.* Cố định $\rho > 0$ và cho $|x| < \rho$. Nếu $f(x - z) \ne 0$ hoặc $\nabla f(x - z) \ne 0$ thì $|x - z| \le R$, nên $|z| < R' = R + \rho + 1$. Gọi $M$ là một cận của $|f|$ và $|\nabla f|$. Xem như một hàm của $x_i$, hàm dưới dấu tích phân $\Phi(z) f(x - z)$ có đạo hàm $\Phi(z) \, \partial_i f(x - z)$. Giá trị tuyệt đối của đạo hàm này không vượt quá $M |\Phi(z)|$ khi $|z| < R'$ và bằng $0$ với các $z$ khác. Cận này khả tích và không phụ thuộc vào $x$. Theo @thm:mct-parameter-derivative,
$$ \partial_i u(x) = \int \Phi(z) \, \partial_i f(x - z) \, dz . $$ {#eq:pgn-first-derivative}

*Bước 2.* Cho $0 < \varepsilon < 1$ và cho $A_\varepsilon$ là vỏ cầu $\varepsilon < |z| < R'$. Theo biến $z$, ta có $\partial_i f(x - z) = -\frac{\partial}{\partial z_i} f(x - z)$. Vậy trên $A_\varepsilon$
$$ \Phi(z) \, \partial_i f(x - z) = \partial_i \Phi(z) \, f(x - z) - \frac{\partial}{\partial z_i} \big( \Phi(z) f(x - z) \big) . $$
Áp dụng định lý divergence @eq:plp-divergence trên $A_\varepsilon$ cho trường $\Phi(z) f(x - z) e_i$. Trường này bằng $0$ gần mặt cầu ngoài. Trên mặt cầu trong, pháp tuyến hướng ra ngoài của $A_\varepsilon$ là $-\frac{z}{\varepsilon}$. Do đó
$$ \int_{A_\varepsilon} \Phi(z) \, \partial_i f(x - z) \, dz = \int_{A_\varepsilon} \partial_i \Phi(z) \, f(x - z) \, dz + \int_{|z| = \varepsilon} \Phi(z) f(x - z) \, \frac{z_i}{\varepsilon} \, dS(z) . $$
Tích phân cuối có giá trị tuyệt đối không vượt quá $M \cdot |\Phi(\varepsilon e_1)| \cdot n\omega_n \varepsilon^{n-1}$. Số này bằng $M \varepsilon |\log \varepsilon|$ khi $n = 2$ và bằng $\frac{M \varepsilon}{n - 2}$ khi $n \ge 3$, và nó dần tới $0$ cùng với $\varepsilon$. Hai tích phân còn lại dần tới các tích phân trên $\mathbb{R}^n$, theo định lý hội tụ bị trội, vì $\Phi$ và $\partial_i \Phi$ khả tích trên $|z| < R'$. Đây là công thức thứ nhất của @eq:pgn-derivatives.

*Bước 3.* Trong công thức này, $x$ chỉ xuất hiện trong $f$. Như ở bước 1, đạo hàm của hàm dưới dấu tích phân theo $x_j$ có giá trị tuyệt đối không vượt quá $M |\nabla \Phi(z)|$ khi $|z| < R'$ và bằng $0$ với các $z$ khác. Cận này khả tích, và ta được công thức thứ hai. Hàm $\partial_j f$ liên tục, và cùng cận đó cho phép dùng định lý hội tụ bị trội khi $x_k \to x$. Vậy các đạo hàm cấp hai của $u$ liên tục. Các đạo hàm cấp một và chính $u$ cũng vậy.

*Bước 4.* Lấy $j = i$ trong @eq:pgn-derivatives rồi cộng lại:
$$ \Delta u(x) = \int \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz = \lim_{\varepsilon \to 0} \int_{A_\varepsilon} \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz . $$
Trên $A_\varepsilon$, hàm $\Phi$ điều hòa. Vậy divergence của trường $f(x - z) \nabla \Phi(z)$ theo biến $z$ bằng $-(\nabla f)(x - z) \cdot \nabla\Phi(z)$. Trên mặt cầu trong, $\nabla\Phi(z) \cdot \big( {-\frac{z}{\varepsilon}} \big) = \frac{1}{n\omega_n \varepsilon^{n-1}}$, theo @eq:pgn-gradient. Định lý divergence cho
$$ \int_{A_\varepsilon} \nabla\Phi(z) \cdot (\nabla f)(x - z) \, dz = -\frac{1}{n \omega_n \varepsilon^{n-1}} \int_{|z| = \varepsilon} f(x - z) \, dS(z) = -M_f(x, \varepsilon) . $$ {#eq:pgn-small-sphere}
Vì $f$ liên tục, trung bình $M_f(x, \varepsilon)$ dần tới $f(x)$. Vậy $\Delta u(x) = -f(x)$.
:::

Nếu $f$ chỉ liên tục thì $u$ thuộc lớp $C^1$, nhưng các đạo hàm cấp hai không nhất thiết tồn tại. [@gilbargtrudinger2001, Chapter 4] có một ví dụ, và cũng chứng tỏ rằng một điều kiện Hölder cho $f$ là đủ.

Hai nghiệm sai khác nhau một hàm điều hòa, nên có nhiều nghiệm. Với $n \ge 3$, thế thỏa mãn $u(x) \to 0$ khi $|x| \to \infty$, vì $\Phi(x - y) \to 0$ đều theo $|y| \le R$. Một hàm điều hòa trên $\mathbb{R}^n$ dần tới $0$ ở vô cực thì bị chặn, và @cor:plp-liouville chứng tỏ rằng nó bằng $0$. Vậy với $n \ge 3$, thế vị Newton là nghiệm duy nhất dần tới $0$. Với $n = 2$, khi $|x|$ lớn nó xử sự như $-\frac{1}{2\pi} \big( \int f \, dy \big) \log |x|$.

## Ý nghĩa của $-\Delta \Phi = \delta$

Cho $\varphi \in C_c^\infty(\mathbb{R}^n)$, một hàm trơn triệt tiêu ở ngoài một hình cầu. Đặt $f(z) = \varphi(-z)$. Cả hai đạo hàm của $\Delta$ đều có thể đặt lên $f$ theo cách của bước 1, nên $\Delta u(0) = \int \Phi(z) \, \Delta\varphi(z) \, dz$. Theo @thm:pgn-newtonian, số này bằng $-f(0)$. Do đó
$$ \int_{\mathbb{R}^n} \Phi(z) \, \big( {-\Delta \varphi}(z) \big) \, dz = \varphi(0) \qquad \text{với mọi } \varphi \in C_c^\infty(\mathbb{R}^n) . $$ {#eq:pgn-delta}
Đây là ý nghĩa chính xác của công thức gọn $-\Delta \Phi = \delta$. N7 định nghĩa đạo hàm của các phân bố, và ở đó $E = -\Phi$ là một [[pde-fundamental-solution|nghiệm cơ bản của toán tử vi phân]] $\Delta$.

## Một hình cầu đồng chất

::: example ex:pgn-uniform-ball (Thế của một hình cầu đồng chất)
Cho $n = 3$, và cho $f = 1$ trên $B(0, R)$ và $f = 0$ ở những nơi khác. Ta cộng các thế của các vỏ cầu mỏng. Theo định lý Newton @eq:plp-newton, vỏ cầu bán kính $s$ và độ dày $ds$ có khối lượng $4\pi s^2 \, ds$ và thế $\frac{4\pi s^2 \, ds}{4\pi \max(s, |x|)}$. Với $r = |x| \le R$ và với $r \ge R$, điều này cho
$$ u = \int_0^r \frac{s^2}{r} \, ds + \int_r^R s \, ds = \frac{R^2}{2} - \frac{r^2}{6} , \qquad u = \int_0^R \frac{s^2}{r} \, ds = \frac{R^3}{3r} . $$ {#eq:pgn-uniform-ball}
Ở bên ngoài, hình cầu tác dụng như một điện tích điểm đặt ở tâm, với tổng khối lượng $\frac{4\pi}{3} R^3$ của nó. Tại tâm, thế bằng $\frac{R^2}{2}$, tức là gấp $\frac32$ lần giá trị $\frac{R^2}{3}$ của nó trên mặt cầu.

Mật độ có bước nhảy trên mặt cầu $r = R$, nên @thm:pgn-newtonian không áp dụng được ở đó. Hai công thức trùng nhau tại $r = R$, và các đạo hàm $-\frac{R}{3}$ của chúng cũng vậy. Các đạo hàm cấp hai bằng $-\frac13$ ở bên trong và $\frac23$ ở bên ngoài. Vậy $u$ thuộc lớp $C^1$ nhưng không thuộc lớp $C^2$, và $-\Delta u = f$ đúng ở ngoài mặt cầu.
:::

::: check chk:pgn-opening
1. Tìm $\Phi(x)$ với $n = 4$, biết $\omega_4 = \frac{\pi^2}{2}$.
2. Ở bước 2 của chứng minh, số hạng biên dần tới $0$, nhưng ở bước 4 nó dần tới $-f(x)$. Độ lớn nào của hàm dưới dấu tích phân trên mặt cầu nhỏ tạo ra sự khác biệt đó?
3. Một điện tích $2$ tại $a$ và một điện tích $-1$ tại $b$ nằm trong $B(0, 1)$. Thông lượng của $-\nabla u$ ra khỏi $B(0, 1)$ bằng bao nhiêu, với $u$ là thế của chúng?
:::
