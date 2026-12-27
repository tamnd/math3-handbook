---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/exercises.md
source_hash: "9d0c1bd8"
translator: agent
reviewed_by: ""
---

::: exercise exr:opol-first-three {level=1}
Tính $p_0$, $p_1$ và $p_2$ của độ đo $dx$ trên $[0, 1]$.
:::

::: exercise exr:opol-two-nodes {level=1}
Tìm quy tắc Gauss với hai nút cho $dx$ trên $[-1, 1]$. Viết sai số của quy tắc này đối với một hàm $f$ có đạo hàm liên tục đến cấp bốn.
:::

::: exercise exr:opol-symmetric {level=1}
Cho $\mu$ là độ đo đối xứng: $\mu(-S) = \mu(S)$ với mọi tập Borel $S$. Chỉ ra rằng $p_n(-x) = (-1)^n p_n(x)$ và mọi $b_n$ đều bằng 0. Ngược lại, giả sử mọi $b_n$ đều bằng 0. Chỉ ra rằng $p_n(-x) = (-1)^n p_n(x)$.
:::

::: exercise exr:opol-semicircle {level=1}
Cho $d\mu = \frac2\pi \sqrt{1 - x^2} \, dx$ trên $[-1, 1]$. Chỉ ra rằng $p_n(\cos\theta) = \frac{\sin((n+1)\theta)}{\sin\theta}$, và tìm $a_n$ và $b_n$.
:::

::: exercise exr:opol-least-norm {level=2}
1. Chỉ ra rằng trong số mọi đa thức bậc $n$ có hệ số đầu bằng 1, đa thức $p_n/\kappa_n$ có chuẩn nhỏ nhất trong $L^2(\mu)$, và chỉ đa thức này có tính chất đó. Chuẩn này bằng bao nhiêu?
2. Giá trị nhỏ nhất của $\int_{-1}^1 (x^3 + bx^2 + cx + d)^2 \, dx$ là bao nhiêu?
:::

::: exercise exr:opol-quasi {level=2}
Cho $n \ge 1$ và cho $c$ là số thực. Chỉ ra rằng $p_{n+1} + c \, p_n$ có $n + 1$ không điểm thực phân biệt, và rằng nhiều nhất một không điểm nằm ngoài khoảng nhỏ nhất chứa giá của $\mu$.
:::

::: exercise exr:opol-determinant {level=2}
Đặt $D_0 = 1$ và gọi $D_n$ là định thức của ma trận $(s_{i+j})_{0 \le i, j \le n-1}$ gồm các mômen. Chỉ ra rằng $D_n > 0$ và
$$ p_n(x) = \frac{1}{\sqrt{D_n D_{n+1}}} \det \begin{pmatrix} s_0 & s_1 & \cdots & s_n \\ s_1 & s_2 & \cdots & s_{n+1} \\ \vdots & \vdots & & \vdots \\ s_{n-1} & s_n & \cdots & s_{2n-1} \\ 1 & x & \cdots & x^n \end{pmatrix} . $$
Tìm $\kappa_n$ và $a_n^2$ từ các số $D_n$.
:::

::: exercise exr:opol-chebyshev-weights {level=2}
Chỉ ra rằng đối với độ đo $(1 - x^2)^{-1/2} \, dx$ trên $(-1, 1)$, quy tắc Gauss với $n$ nút là
$$ \int_{-1}^1 \frac{f(x)}{\sqrt{1 - x^2}} \, dx \approx \frac\pi n \sum_{k=1}^n f \Big( \cos \frac{(2k - 1)\pi}{2n} \Big) . $$
Mọi trọng số đều bằng nhau.
:::

::: exercise exr:opol-laguerre-derivative {level=2}
Chỉ ra rằng $\frac{d}{dx} L_n^{(\alpha)}(x) = -L_{n-1}^{(\alpha+1)}(x)$ với $n \ge 1$ và $\alpha > -1$.
:::

::: exercise exr:opol-hermite-laguerre {level=2}
Chỉ ra rằng $H_{2n}(x) = (-1)^n \, 2^{2n} \, n! \; L_n^{(-1/2)}(x^2)$. Tìm một công thức cùng loại cho $H_{2n+1}$.
:::

::: exercise exr:opol-radau {level=2}
Ta tìm một quy tắc cho $\int_{-1}^1 f \, dx$ có nút $-1$ và $n$ nút khác, chính xác với mọi đa thức bậc không vượt quá $2n$.

1. Chỉ ra rằng có một quy tắc như vậy, rằng $n$ nút khác là các không điểm của $P_n^{(0,1)}$, và rằng mọi trọng số đều dương.
2. Tìm quy tắc khi $n = 1$.
:::

::: exercise exr:opol-lambda-end {level=2}
1. Chỉ ra rằng $\lambda_n(1) = \frac{2}{n^2}$ đối với hàm trọng Legendre.
2. Suy ra rằng $|p(1)|^2 \le \frac{n^2}{2} \int_{-1}^1 |p|^2 \, dx$ với mỗi đa thức $p$ bậc nhỏ hơn $n$. Khi nào đẳng thức xảy ra?
:::

::: exercise exr:opol-quarter {level=2}
Chỉ ra rằng các hàm trọng $e^{-x^{1/4}}$ và $e^{-x^{1/4}} (1 - \sin x^{1/4})$ trên $(0, \infty)$ có cùng các mômen $s_n$ với mọi $n \ge 0$. Các đa thức có trù mật trong $L^2((0, \infty), e^{-x^{1/4}} dx)$ hay không?
:::

::: exercise exr:opol-turan {level=3}
Chứng minh bất đẳng thức Turán: $P_n(x)^2 \ge P_{n-1}(x) \, P_{n+1}(x)$ với $n \ge 1$ và $-1 \le x \le 1$, trong đó đẳng thức chỉ xảy ra tại $x = \pm 1$.

Gợi ý: dùng @eq:opol-gen-legendre để biểu diễn $P_{n-1}$ và $P_{n+1}$ qua $x$, $P_n$ và $P_n'$. Sau đó chia hiệu của hai vế cho $1 - x^2$ và nghiên cứu đạo hàm của thương.
:::

::: exercise exr:opol-bochner {level=3}
Cho $\mu$ là một độ đo như trong @sec:opol-recurrence, với các đa thức trực chuẩn $p_n$. Cho $A$, $B$ và $C$ là các hàm thực trên $\mathbb{R}$ sao cho $A$ không phải là hàm đồng nhất bằng 0, và đặt $D y = A y'' + B y' + C y$. Giả sử với mỗi $n \ge 0$ có một số $\nu_n$ sao cho $D p_n = \nu_n \, p_n$. Chỉ ra rằng sau một phép đổi biến affine đối với $x$, các $p_n$, sai khác các thừa số hằng, là các đa thức Hermite, các đa thức $L_n^{(\alpha)}$ với một $\alpha > -1$ nào đó, hoặc các đa thức $P_n^{(\alpha,\beta)}$ với một cặp $\alpha, \beta > -1$ nào đó.

Gợi ý: chỉ ra rằng $A$, $B$ và $C$ là các đa thức bậc không vượt quá 2, 1 và 0. Sau đó chỉ ra rằng $A$ và $B$ xác định mọi thương $s_n/s_0$.
:::

::: exercise exr:opol-zeros-decrease {level=3}
Cho $\beta > -1$ cố định, và gọi $x_1(\alpha) < \dots < x_n(\alpha)$ là các không điểm của $P_n^{(\alpha,\beta)}$. Chỉ ra rằng mỗi $x_k(\alpha)$ là một hàm giảm nghiêm ngặt của $\alpha \in (-1, \infty)$.

Gợi ý: đa thức $P_n^{(\alpha,\beta)}(x)/(x - x_k(\alpha))$ có bậc $n - 1$. Viết tính trực giao với $\alpha$ ở gần một số cố định $\alpha_0$, và lấy đạo hàm tại $\alpha_0$. Sau đó dùng quy tắc Gauss.
:::

::: exercise exr:opol-carleman {level=4 source=simon1998}
Cho $b_n \in \mathbb{R}$ và $a_n > 0$ với $\sum_{n=1}^\infty \frac{1}{a_n} = \infty$. Chỉ ra rằng độ đo của @thm:opol-favard là duy nhất. Đây là một định lý của Carleman.

Gợi ý: cho $\mu$ và $\nu$ là hai độ đo như vậy, và đặt $m_\mu(z) = \int \frac{d\mu(x)}{x - z}$ với $z \notin \mathbb{R}$. Nếu $m_\mu(z) \ne m_\nu(z)$, hãy chỉ ra rằng $\sum |p_n(z)|^2 < \infty$. Sau đó dùng @eq:opol-cd cho $z$ và $\overline z$.
:::

::: exercise exr:opol-freud {level=2 compute=true}
Cho $d\mu = e^{-x^4} \, dx$ trên $\mathbb{R}$.

1. Chỉ ra rằng $4 a_n^2 (a_{n-1}^2 + a_n^2 + a_{n+1}^2) = n$ với $n \ge 1$, trong đó $a_0$ được hiểu là 0.
2. Tính $a_1^2$ từ hai hàm gamma, rồi tính $a_2^2, \dots, a_4^2$, và tìm các nút và các trọng số của quy tắc Gauss với 5 nút.
3. Tiếp tục dùng công thức của phần 1 đến $n = 30$ với độ chính xác kép. Điều gì xảy ra?
:::

::: exercise exr:opol-lean {level=2 lean=true}
Cho $p_0 = 1$, $p_1 = x - b_0$, và $p_{n+2} = (x - b_{n+1}) \, p_{n+1} - c_{n+1} \, p_n$ với các số thực $b_n$ và $c_n$. Chứng minh trong Lean rằng $p_n$ có bậc $n$ và hệ số đầu bằng 1. Dùng kiểu `ℝ[X]` và vị từ `Polynomial.Monic`.
:::

## Cùng trao đổi

- Một quy tắc Gauss với $n$ nút biết $2n$ mômen của độ đo, và không biết gì khác. Đối với những câu hỏi nào về một độ đo thì như vậy là đủ, và đối với những câu hỏi nào thì không đủ?
- Bạn nhận được một bảng giá trị của một hàm tại các điểm cách đều. Không ai có thể đo lại hàm này. Bạn vẫn có thể dùng điều gì từ chương này?
- Các không điểm của $p_n$ tránh nhau: chúng không bao giờ là không điểm kép, và đối với hàm trọng Legendre, chúng gần như cách đều nhau theo góc. So sánh các không điểm này với $n$ điểm mà ai đó chọn ngẫu nhiên. Tập nào trong hai tập tốt hơn cho một tích phân, và vì sao?
