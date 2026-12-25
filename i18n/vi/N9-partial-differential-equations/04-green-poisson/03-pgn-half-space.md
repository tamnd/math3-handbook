---
title: "Nửa không gian"
source: content/N9-partial-differential-equations/04-green-poisson/03-pgn-half-space.md
source_hash: "f1ae449b"
translator: agent
reviewed_by: ""
---

## Một điện tích và ảnh của nó

Cho $\mathbb{R}^n_+ = \{ x \in \mathbb{R}^n : x_n > 0 \}$. Một điện tích nằm tại $x \in \mathbb{R}^n_+$, và mặt phẳng biên là một vật dẫn có thế điện $0$. Ta tìm một hàm điều hòa trong nửa không gian và bằng $\Phi(y - x)$ trên mặt phẳng. Cho
$$ x^* = (x_1, \dots, x_{n-1}, -x_n) $$
là ảnh gương của $x$. Một điểm $y$ của mặt phẳng cách đều $x$ và $x^*$. Vậy $\Phi(y - x^*)$ có các giá trị đúng trên mặt phẳng. Điểm kỳ dị của nó nằm tại $x^*$, ở ngoài nửa không gian. Đây là **phương pháp ảnh**: thay vật dẫn bằng các điện tích đặt ở ngoài miền (@fig:pgn-images).

::: figure fig:pgn-images {fig=n9-pgn-images width=0.95}
(a) Điện tích $+1$ tại $x$ và ảnh $-1$ của nó tại $x^*$, cùng các đường đẳng thế trong nửa trên. Trên mặt phẳng, hai thế triệt tiêu nhau. (b) Nhân Poisson của nửa mặt phẳng theo $y$, với các điểm ở độ cao $1$, $\frac12$ và $\frac14$. Diện tích dưới mỗi đường cong bằng $1$.
:::

Ta định nghĩa
$$ G(x, y) = \Phi(y - x) - \Phi(y - x^*) , \qquad x \in \mathbb{R}^n_+ , \ y \in \overline{\mathbb{R}^n_+} , \ y \ne x . $$ {#eq:pgn-half-space-green}
Nửa không gian không bị chặn, nên @def:pgn-green không bao hàm nó. Nhưng $G$ có cùng các tính chất. Hàm này triệt tiêu khi $y_n = 0$. Nó dương ở bên trong, vì $y$ gần $x$ hơn gần $x^*$ và $\Phi$ giảm theo khoảng cách. Nó đối xứng, vì $|y - x^*| = |y^* - x|$. Với mọi $n \ge 2$, nó dần tới $0$ khi $|y| \to \infty$.

Pháp tuyến hướng ra ngoài là $-e_n$, nên $-\partial_\nu G$ là đạo hàm của $G$ theo $y_n$. Theo @eq:pgn-gradient, khi $y_n = 0$,
$$ -\partial_\nu G(x, y) = \frac{x_n}{n\omega_n |x - y|^n} + \frac{x_n}{n\omega_n |x^* - y|^n} = \frac{2 x_n}{n \omega_n |x - y|^n} . $$ {#eq:pgn-half-space-kernel}
Ta gọi hàm này là $P(x, y)$, với $x \in \mathbb{R}^n_+$ và $y \in \mathbb{R}^{n-1}$ được xem như một điểm của mặt phẳng. Ở đây $-P(x, y)$ là mật độ của điện tích mà $x$ hút lên mặt phẳng.

## Công thức Poisson

Công thức @eq:pgn-green-solution gợi ý nghiệm $\int P(x, y) g(y) \, dy$. Công thức đó chưa được chứng minh cho một tập không bị chặn, nên ta kiểm tra kết quả một cách trực tiếp.

Tổng khối lượng của nhân bằng $1$. Để thấy điều này, đặt $y = x' + x_n w$ với $x' = (x_1, \dots, x_{n-1})$. Các thừa số $x_n$ triệt tiêu nhau, và tọa độ cực trong $\mathbb{R}^{n-1}$ với $|w| = \tan\theta$ cho
$$ \int_{\mathbb{R}^{n-1}} P(x, y) \, dy = \frac{2}{n\omega_n} \int_{\mathbb{R}^{n-1}} \frac{dw}{(1 + |w|^2)^{n/2}} = \frac{2 (n - 1) \omega_{n-1}}{n \omega_n} \int_0^{\pi/2} \sin^{n-2}\theta \, d\theta . $$ {#eq:pgn-half-space-mass}
Đặt $W_m = \int_0^{\pi/2} \sin^m \theta \, d\theta$. Cắt hình cầu đơn vị thành các lát cho $\omega_n = 2\omega_{n-1} W_n$, và tích phân từng phần cho $n W_n = (n - 1) W_{n-2}$. Vậy $n \omega_n = 2 (n - 1) \omega_{n-1} W_{n-2}$, và khối lượng bằng $1$.

::: proposition prop:pgn-half-space (Công thức Poisson cho nửa không gian) {lean="none: Mathlib has no Poisson kernel of the half-space and no boundary limits of its integral"}
Cho $g$ bị chặn và liên tục trên $\mathbb{R}^{n-1}$, và đặt
$$ u(x) = \int_{\mathbb{R}^{n-1}} P(x, y) \, g(y) \, dy = \frac{2 x_n}{n\omega_n} \int_{\mathbb{R}^{n-1}} \frac{g(y)}{|x - y|^n} \, dy , \qquad x_n > 0 . $$ {#eq:pgn-half-space-formula}
Khi đó $u$ điều hòa trên $\mathbb{R}^n_+$, $|u| \le \sup |g|$, và $u(x) \to g(y_0)$ khi $x \to (y_0, 0)$, với mỗi $y_0 \in \mathbb{R}^{n-1}$. Trong các hàm bị chặn, đây là hàm điều hòa duy nhất trên $\mathbb{R}^n_+$ có các giá trị biên này.
:::

@exr:pgn-half-space yêu cầu chứng minh mệnh đề này. Phần tồn tại có cùng các bước như chứng minh của @thm:pgn-poisson-ball cho hình cầu, mà mục sau trình bày đầy đủ. Phần duy nhất dùng @prop:pgn-reflection, và chứng minh của mệnh đề đó dựa vào công thức cho hình cầu chứ không dựa vào mục này.

Nếu bỏ chữ “bị chặn” thì khẳng định sai: hàm $x_n$ điều hòa, và nó bằng $0$ trên mặt phẳng.

::: example ex:pgn-half-plane (Nửa mặt phẳng)
Với $n = 2$ ta có $n\omega_n = 2\pi$. Hàm Green của nửa mặt phẳng trên và nhân Poisson của nó là
$$ G(x, y) = \frac{1}{2\pi} \log \frac{|y - x^*|}{|y - x|} , \qquad P(x, y) = \frac{1}{\pi} \, \frac{x_2}{(x_1 - y)^2 + x_2^2} . $$ {#eq:pgn-half-plane}
Cho tia $y > 0$ của biên có nhiệt độ $1$, và tia $y < 0$ có nhiệt độ $0$. Tích phân bằng $u = \frac12 + \frac1\pi \arctan \frac{x_1}{x_2}$. Đây là $1 - \frac{\theta}{\pi}$, với $\theta$ là góc cực của $x$. Hàm $g$ có bước nhảy tại $0$, và ở đó $u$ không có giới hạn: dọc theo mỗi tia xuất phát từ $0$, nó có một giá trị hằng khác nhau. Tại mọi điểm biên khác, $u$ nhận các giá trị của $g$.
:::

## Nhiều hơn một tấm gương

Hai vật dẫn vuông góc với nhau cần ba ảnh.

::: example ex:pgn-quarter-plane (Góc phần tư)
Cho $Q = \{ x_1 > 0, \ x_2 > 0 \}$ và $x = (a, b) \in Q$. Đặt điện tích $-1$ tại $(a, -b)$ để thế bằng $0$ trên trục $x_2 = 0$. Điều này làm hỏng trục kia. Đặt $-1$ tại $(-a, b)$ và $+1$ tại $(-a, -b)$. Bây giờ hai trục là các đường đối xứng, trên đó bốn thế triệt tiêu nhau từng cặp. Vậy
$$ G(x, y) = \frac{1}{2\pi} \log \frac{|y - (a, -b)| \, |y - (-a, b)|}{|y - (a, b)| \, |y - (-a, -b)|} . $$ {#eq:pgn-quarter-plane}
Với $x = (1, 1)$ và $y = (2, 1)$, giá trị này bằng $\frac{1}{2\pi} \log \frac{\sqrt5 \cdot 3}{1 \cdot \sqrt{13}} = 0.0988$. Trong nửa mặt phẳng $x_2 > 0$, giá trị tương ứng là $\frac{1}{2\pi} \log \sqrt5 = 0.1281$. Bức tường lạnh thứ hai làm nó giảm đi.
:::

Một góc $60°$ cần năm ảnh, và một góc $\frac{\pi}{k}$ cần $2k - 1$ ảnh. Với hầu hết các góc, các ảnh không bao giờ khép kín, hoặc một trong số chúng rơi vào chính miền đó. Với một lớp nằm giữa hai mặt phẳng song song, ta có một dãy vô hạn các ảnh.

::: check chk:pgn-half-space
1. Một điện tích đơn vị nằm ở độ cao $a$ phía trên một mặt phẳng dẫn điện trong $\mathbb{R}^3$. Mật độ điện tích trên mặt phẳng có độ lớn lớn nhất ở đâu, và ở đó nó bằng bao nhiêu?
2. Tính $\int_{|y| < x_n} P(x, y) \, dy$ với $x = (0, x_n)$ và $n = 2$.
3. Cho $g \to 0$ khi $|y| \to \infty$. Chứng tỏ rằng $u(0, x_n) \to 0$ khi $x_n \to \infty$.
:::
