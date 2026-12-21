---
title: "Hệ bảo toàn"
source: content/N4-ordinary-differential-equations/11-phase-plane/03-phpl-conservative.md
source_hash: "c6a68495"
translator: agent
reviewed_by: ""
---

Một hạt trên một đường thẳng chịu một lực chỉ phụ thuộc vào vị trí của nó. Định luật Newton cho $x'' = F(x)$, và một phương trình như vậy có một tích phân đầu, đó là năng lượng của nó. Các đường mức của năng lượng là các quỹ đạo, nên toàn bộ chân dung pha suy ra từ đồ thị của một hàm một biến.

::: definition def:phpl-conservative (Hệ bảo toàn)
Cho $I$ là một khoảng mở và $V \colon I \to \mathbb{R}$ thuộc lớp $C^2$. Phương trình $x'' = -V'(x)$, hay hệ
$$ x' = y , \qquad y' = -V'(x) $$ {#eq:phpl-conservative}
trên $W = I \times \mathbb{R}$, được gọi là một **hệ bảo toàn**, và $V$ được gọi là **thế năng** của nó. Hàm $E(x, y) = \tfrac12 y^2 + V(x)$ là năng lượng của nó.
:::

::: lean def:phpl-conservative
:::

Mỗi lực liên tục $F$ trên $I$ có một thế năng, $V(x) = -\int_{x_0}^x F(s) \, ds$, nên mỗi phương trình $x'' = F(x)$ với $F$ thuộc lớp $C^1$ là bảo toàn. Con lắc $x'' = -\sin x$ có $V = -\cos x$, và lò xo $x'' = -x - x^3$ có $V = \tfrac12 x^2 + \tfrac14 x^4$.

::: theorem thm:phpl-energy (Năng lượng được bảo toàn)
Với hệ bảo toàn @eq:phpl-conservative:

1. năng lượng $E$ là một tích phân đầu, nên mỗi quỹ đạo nằm trong một tập mức của $E$;
2. nếu $(x(t), y(t))$ là một nghiệm, thì $(x(-t), -y(-t))$ cũng vậy, nên chân dung pha đối xứng qua trục $x$ với chiều thời gian bị đảo ngược;
3. các điểm cân bằng là các điểm $(c, 0)$ có $V'(c) = 0$, và nếu $V''(c) < 0$, thì $(c, 0)$ là một điểm yên ngựa với các trị riêng $\pm\sqrt{-V''(c)}$.
:::

::: proof
1. Dọc theo một nghiệm, $\frac{d}{dt} E = y y' + V'(x) x' = -y V'(x) + V'(x) y = 0$. Vậy $E$ không đổi dọc theo mỗi nghiệm (@def:exu-first-integral).

2. Đặt $u(t) = x(-t)$ và $v(t) = -y(-t)$. Khi đó $u'(t) = -x'(-t) = -y(-t) = v(t)$ và $v'(t) = y'(-t) = -V'(x(-t)) = -V'(u(t))$.

3. Trường triệt tiêu nơi $y = 0$ và $V'(x) = 0$. Ma trận Jacobi tại $(c, 0)$ là $\begin{pmatrix} 0 & 1 \\ -V''(c) & 0 \end{pmatrix}$, với đa thức đặc trưng $\lambda^2 + V''(c)$. Nếu $V''(c) < 0$, các nghiệm của nó là thực và trái dấu.
:::

::: lean thm:phpl-energy
:::

Tại một điểm $c$ có $V''(c) > 0$, hệ tuyến tính là một tâm, và loại tuyến tính không quyết định được gì (bước 2 của công thức trong @sec:phpl-portraits). Năng lượng quyết định. Một tập mức $E = e$ là tập các điểm $y = \pm\sqrt{2(e - V(x))}$ với các $x$ có $V(x) \le e$. Hãy nghĩ tới một hòn bi lăn trên đồ thị của $V$ với năng lượng toàn phần $e$. Nó chuyển động nơi $V(x) \le e$ và quay lại nơi $V(x) = e$. Nếu nó nằm trong một giếng, giữa hai điểm quay lại, nó lăn qua lăn lại mãi mãi.

::: proposition prop:phpl-period (Chuyển động trong một giếng)
Cho $a < b$ là các điểm của $I$ với $V(a) = V(b) = e$, $V(x) < e$ với $a < x < b$, và $V'(a) < 0 < V'(b)$. Khi đó tập
$$ C = \{ (x, y) : a \le x \le b , \ y^2 = 2(e - V(x)) \} $$
là một đường cong đóng không chứa điểm cân bằng, nó là một quỹ đạo, và các nghiệm trên nó tuần hoàn với chu kỳ
$$ T = 2 \int_a^b \frac{dx}{\sqrt{2(e - V(x))}} . $$ {#eq:phpl-period}
:::

::: proof
Tập $C$ là hợp của các đồ thị của $\pm\sqrt{2(e - V(x))}$ trên $[a, b]$, chúng gặp nhau tại $(a, 0)$ và $(b, 0)$. Trên $C$ ta có $y = 0$ chỉ tại hai điểm này, và ở đó $V' \ne 0$. Vậy $C$ không chứa điểm cân bằng nào. Tích phân hội tụ: gần $a$ ta có $e - V(x) \ge \frac12 |V'(a)| (x - a)$, vì $V'(a) < 0$, và do đó hàm dưới dấu tích phân không vượt quá một hằng số nhân $(x - a)^{-1/2}$. Điều tương tự đúng gần $b$. Đặt $\tau = \int_a^b dx / \sqrt{2(e - V(x))}$.

Vì $V'(a) < 0 < V'(b)$, ta có $V > e$ ngay bên trái $a$ và ngay bên phải $b$. Vậy có một $\eta > 0$ sao cho tập mức $E = e$ gặp dải $(a - \eta, b + \eta) \times \mathbb{R}$ đúng tại $C$. Một nghiệm xuất phát trên $C$ ở lại trong tập mức, và theo tính liên tục nó không thể nhảy từ $C$ sang một phần khác của tập mức. Vậy $C$ bất biến, và vì $C$ compact, @thm:exu-blowup cho thấy nghiệm với $(x(0), y(0)) = (a, 0)$ tồn tại với mọi thời gian. Tại $t = 0$ ta có $y' = -V'(a) > 0$, nên $y > 0$ trên một khoảng $(0, t^*)$, mà ta lấy cực đại. Trên khoảng đó $x$ tăng, và $x' = \sqrt{2(e - V(x))}$. Tách biến cho $t = \int_a^{x(t)} ds / \sqrt{2(e - V(s))} \le \tau$ với $0 < t < t^*$. Vậy $t^*$ hữu hạn, $y(t^*) = 0$, và $x(t^*) = b$ vì $x$ đã tăng từ $a$. Khi đó $t^* = \tau$. Tại $(b, 0)$ lực $-V'(b)$ âm, và cùng lập luận trên nửa dưới của $C$ đưa nghiệm trở lại $(a, 0)$ tại thời điểm $2\tau$. Vậy nghiệm trở lại điểm xuất phát, nó tuần hoàn với chu kỳ $2\tau$ theo @exr:exu-periodic, và quỹ đạo của nó đi qua mọi điểm của cả hai nửa của $C$.
:::

Điều này chứng minh khẳng định của Chương 3 cho các đường mức đóng của một hệ bảo toàn, và @sec:phpl-index chứng minh nó cho mọi tích phân đầu. Một cực tiểu chặt của $V$ cho cả một họ các đường cong như vậy.

::: corollary cor:phpl-minimum (Một cực tiểu của thế năng là một tâm)
Cho $V'(c) = 0$ và $V''(c) > 0$. Khi đó $(c, 0)$ có một lân cận trong đó mọi quỹ đạo khác $(c, 0)$ là một quỹ đạo đóng bao quanh $(c, 0)$.
:::

::: proof
Chọn $\delta > 0$ sao cho $V'' > 0$ trên $[c - \delta, c + \delta]$. Khi đó $V'$ tăng, nên $V' < 0$ trên $[c - \delta, c)$ và $V' > 0$ trên $(c, c + \delta]$. Đặt $m = \min \{ V(c - \delta), V(c + \delta) \} > V(c)$. Với $V(c) < e < m$, định lý giá trị trung gian cho một điểm $a \in (c - \delta, c)$ và một điểm $b \in (c, c + \delta)$ với $V(a) = V(b) = e$, và @prop:phpl-period áp dụng được. Tập $\{ E < m \} \cap ((c - \delta, c + \delta) \times \mathbb{R})$ là một lân cận của $(c, 0)$, và mỗi điểm của nó khác $(c, 0)$ nằm trên một trong các đường cong này.
:::

## Con lắc và một giếng kép

Với con lắc, $V = -\cos x$ và $V''(0) = 1$. Quỹ đạo với biên độ $a \in (0, \pi)$ có $e = -\cos a$ và quay lại tại $\pm a$. Phép thế $\sin(x/2) = k \sin\varphi$ với $k = \sin(a/2)$ biến @eq:phpl-period thành
$$ T(a) = 4 \int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2 \sin^2\varphi}} , $$ {#eq:phpl-pendulum-period}
một tích phân eliptic đầy đủ loại một. Với $a$ nhỏ, hàm dưới dấu tích phân gần bằng $1 + \frac12 k^2 \sin^2\varphi$, và $T(a) \approx 2\pi(1 + a^2/16)$. Khi $a \to \pi$, $k \to 1$ và $T(a) \to \infty$, vì quỹ đạo đi tới gần điểm yên ngựa $(\pi, 0)$ và chuyển động chậm ở đó. @fig:phpl-period cho thấy đồ thị.

::: figure fig:phpl-period {fig=n4-phpl-period width=0.9}
Chu kỳ $T(a)$ của con lắc với biên độ $a$, tính từ @eq:phpl-pendulum-period (màu nhấn), và xấp xỉ $2\pi(1 + a^2/16)$ (nét đứt). Đường thẳng $T = 2\pi$ là chu kỳ của phương trình tuyến tính $x'' = -x$. Tại $a = \pi/2$ chu kỳ là $7.416$, và tại $a = 3$ nó là $16.16$.
:::

::: pitfall pit:phpl-isochronous (Con lắc không phải là một chiếc đồng hồ hoàn hảo)
Phương trình tuyến tính $x'' = -x$ có chu kỳ $2\pi$ với mọi biên độ, và ta dễ muốn nói điều tương tự về con lắc. Với biên độ $\pi/3$, tức là $60$ độ, chu kỳ là $6.743$, lớn hơn $2\pi$ là $7$ phần trăm. Một đồng hồ quả lắc chỉ chạy đúng giờ nếu biên độ của nó giữ cố định.
:::

::: example ex:phpl-double-well (Một thế năng có hai giếng)
Cho $V(x) = \frac14 x^4 - \frac13 x^3 - x^2$, sao cho $V'(x) = x(x - 2)(x + 1)$ và $V''(x) = 3x^2 - 2x - 2$. Các giếng nằm tại $-1$, với $V = -\frac{5}{12}$ và $V'' = 3$, và tại $2$, với $V = -\frac83$ và $V'' = 6$. Giữa chúng là cái gò tại $0$ với $V = 0$ và $V'' = -2$. Vậy $(-1, 0)$ và $(2, 0)$ là các tâm theo @cor:phpl-minimum và $(0, 0)$ là một điểm yên ngựa với các trị riêng $\pm\sqrt2$.

Mức $E = 0$ của điểm yên ngựa gặp trục tại các nghiệm $-1.4415$ và $2.7749$ của $3x^2 - 4x - 12$. Nó là một hình số tám: hai vòng, mỗi vòng rời khỏi điểm yên ngựa rồi trở lại điểm đó. Đây là các đường phân lưu của điểm yên ngựa. Các quỹ đạo với $V(-1) < E < 0$ đi vòng quanh giếng bên trái, các quỹ đạo với $-\frac83 < E < 0$ bên trong vòng bên phải đi vòng quanh giếng bên phải, và các quỹ đạo với $E > 0$ đi vòng quanh cả hai giếng. @fig:phpl-potential vẽ thế năng phía trên chân dung pha. Các chu kỳ, tính từ @eq:phpl-period, kể cùng một câu chuyện. Trong giếng bên trái chúng tăng từ giá trị tuyến tính $2\pi/\sqrt3 = 3.628$ qua $3.707$, $4.118$ và $5.226$ với các quỹ đạo đi qua $(-0.8, 0)$, $(-0.5, 0)$ và $(-0.2, 0)$. Trong giếng bên phải chúng tăng từ $2\pi/\sqrt6 = 2.565$ qua $2.586$, $3.057$ và $3.887$ với $(1.8, 0)$, $(1, 0)$ và $(0.5, 0)$. Bên ngoài hình số tám chúng lại giảm: $5.454$ qua $(2.9, 0)$ và $3.750$ qua $(3.2, 0)$.
:::

::: figure fig:phpl-potential {fig=n4-phpl-potential panels=2 width=1.0}
(a) Thế năng $V(x) = \frac14 x^4 - \frac13 x^3 - x^2$ với các mức năng lượng của các quỹ đạo ở hình dưới. (b) Chân dung pha của $x'' = -V'(x)$: các đường mức của $E = \frac12 y^2 + V(x)$ quanh các tâm $(-1, 0)$ và $(2, 0)$ (chấm) và quanh cả hai. Hình số tám $E = 0$ (màu nhấn) nối điểm yên ngựa $(0, 0)$ với chính nó và gặp trục tại $-1.4415$ và $2.7749$.
:::

Gần một đường phân lưu, chu kỳ tăng không bị chặn. Gần điểm yên ngựa $V(x) \approx -x^2$, và phần của @eq:phpl-period gần $x = 0$ có dáng điệu như $\int dx / \sqrt{2(e + x^2)}$, đại lượng này tăng như $\log(1/|e|)$ khi $e \to 0$. Quỹ đạo dành ngày càng nhiều thời gian gần điểm yên ngựa.

::: check chk:phpl-conservative
1. Tìm thế năng, các điểm cân bằng và loại của chúng cho $x'' = -x + x^3$.
2. Vì sao một điểm cân bằng của một hệ bảo toàn không bao giờ có thể là một điểm tiêu ổn định?
3. Chu kỳ của các dao động nhỏ của $x'' = -4x - x^3$ quanh $0$ là bao nhiêu?
:::
