---
title: "Một phép biến đổi bậc hai và trung bình cộng-nhân"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/06-hygf-quadratic.md
source_hash: "6ba59e89"
translator: agent
reviewed_by: ""
---

## Phép biến đổi

Các phép biến đổi Pfaff và Euler đúng với mọi tham số, và biến của chúng là một hàm phân tuyến tính của $z$. Với các tham số đặc biệt, còn có thêm những phép biến đổi khác. Một **phép biến đổi bậc hai** là một đồng nhất thức giữa hai hàm siêu bội, trong đó biến của một hàm là một hàm hữu tỉ bậc 2 của một biến của hàm kia. Có nhiều phép biến đổi như vậy, và mỗi phép đòi hỏi một hệ thức giữa $a$, $b$ và $c$. Ta chứng minh một phép biến đổi, ứng với $c = 2b$.

::: theorem thm:hygf-quadratic (Một phép biến đổi bậc hai) {lean="none: Mathlib không có phép biến đổi nào của hàm siêu bội"}
Cho $a, b \in \mathbb{C}$ với $2b \notin \{0, -1, -2, \dots\}$. Với $|z| < 1$, số $\frac{4z}{(1 + z)^2}$ không thuộc $[1, \infty)$, và
$$ F \Big( a, b; 2b; \frac{4z}{(1 + z)^2} \Big) = (1 + z)^{2a} \, F \big( a, a - b + \tfrac12; b + \tfrac12; z^2 \big) . $$ {#eq:hygf-quadratic}
:::

::: proof
Cả hai vế chỉnh hình với $|z| < 1$, và bằng 1 tại $z = 0$. Ta chỉ ra rằng hai vế thỏa mãn cùng một phương trình vi phân, và phương trình này có đúng một nghiệm thuộc loại đó.

*Biến.* Đặt $x = \frac{4z}{(1 + z)^2}$ và $q = \frac{1 - z}{1 + z}$. Khi đó $1 - x = q^2$. Với $|z| < 1$, phần thực của $q$ dương. Vậy $q^2$ thuộc mặt phẳng có vết cắt, và $x \notin [1, \infty)$.

*Phương trình cho vế phải.* Đặt $g(z) = F(a, a - b + \frac12; b + \frac12; z^2)$ và $\theta = z \frac{d}{dz}$. Đối với biến $z^2$, toán tử tương ứng là $\frac12 \theta$. Ta thay toán tử này vào @eq:hygf-ode-theta và nhân với 4:
$$ \theta (\theta + 2b - 1) \, g = z^2 (\theta + 2a)(\theta + 2a - 2b + 1) \, g . $$ {#eq:hygf-quadratic-ode}
Nếu $g = \sum g_n z^n$ là một nghiệm bất kỳ chỉnh hình tại 0 thì $n (n + 2b - 1) \, g_n = (n - 2 + 2a)(n - 1 + 2a - 2b) \, g_{n-2}$ với $n \ge 1$, trong đó $g_{-1} = 0$. Thừa số $n (n + 2b - 1)$ khác 0. Vậy $g_0$ xác định mọi $g_n$, và có đúng một nghiệm với $g(0) = 1$.

*Phương trình cho vế trái.* Đặt $f(z) = F(a, b; 2b; x)$. Từ $\frac{x'}{x} = \frac1z - \frac{2}{1 + z}$, ta được $\theta x = q x$, nên $x \frac{d}{dx} = \frac1q \theta$. Ta cũng có $\theta \frac1q = \frac{2z}{1 - z^2} \cdot \frac1q$. Ta khai triển @eq:hygf-ode-theta với $c = 2b$, và dùng $1 - x = q^2$ và $\frac xq = \frac{4z}{1 - z^2}$. Sau khi nhân với $1 - z^2$, kết quả là
$$ (1 - z^2) \, \theta^2 f + \big( (2b - 1)(1 + z^2) - 4az \big) \, \theta f - 4abz \, \frac{1 - z}{1 + z} \, f = 0 . $$
Bây giờ đặt $f = (1 + z)^{2a} h$. Với $r = \frac{2az}{1 + z}$, ta có $\theta f = (1 + z)^{2a} (\theta + r) h$ và $\theta r = \frac{2az}{(1 + z)^2}$. Trong phương trình cho $h$, hệ số của $\theta h$ là
$$ 2r (1 - z^2) + (2b - 1)(1 + z^2) - 4az = (2b - 1) - (4a - 2b + 1) z^2 . $$
Hệ số của $h$ là
$$ (1 - z^2)(r^2 + \theta r) + \big( (2b - 1)(1 + z^2) - 4az \big) r - 4abz \, \frac{1 - z}{1 + z} = -2a (2a - 2b + 1) z^2 . $$
Để kiểm tra, ta đặt thừa số $\frac{2az}{1 + z}$ ở vế trái ra ngoài. Phần còn lại là $(1 - z)(1 + 2az) + (2b - 1)(1 + z^2) - 4az - 2b (1 - z) = -(2a - 2b + 1) z (1 + z)$. Vậy $h$ thỏa mãn
$$ (1 - z^2) \, \theta^2 h + \big( (2b - 1) - (4a - 2b + 1) z^2 \big) \, \theta h - 2a (2a - 2b + 1) z^2 h = 0 , $$
và đây là @eq:hygf-quadratic-ode. Vì $h(0) = f(0) = 1$, ta được $h = g$.
:::

## Phép biến đổi Landen

Với $a = b = \frac12$, cả ba tham số ở vế phải lại là $\frac12, \frac12, 1$. Vậy phép biến đổi nối hai giá trị của cùng một hàm $K$.

::: corollary cor:hygf-landen (Phép biến đổi Landen) {lean="none: Mathlib có trung bình cộng-nhân, nhưng không có tích phân eliptic nào"}
Với $0 \le k < 1$,
$$ K \Big( \frac{2 \sqrt k}{1 + k} \Big) = (1 + k) \, K(k) . $$ {#eq:hygf-landen}
Với $k' = \sqrt{1 - k^2}$ và [[arithmetic-geometric-mean|trung bình cộng-nhân]] $M$ của @def:ell-agm,
$$ K(k) = \frac{\pi}{2 M(1, k')} . $$ {#eq:hygf-k-agm}
:::

::: proof
Theo @eq:hygf-members, $K(k) = \frac\pi2 F(\frac12, \frac12; 1; k^2)$. Vậy @eq:hygf-landen là @eq:hygf-quadratic với $a = b = \frac12$ và $z = k$.

Với $\alpha \ge \beta > 0$, đặt $I(\alpha, \beta) = \frac1\alpha K \big( \sqrt{1 - \beta^2/\alpha^2} \big)$. Ta chỉ ra rằng $I$ không đổi trong một bước của trung bình cộng-nhân. Đặt $\alpha_1 = \frac{\alpha + \beta}{2}$, $\beta_1 = \sqrt{\alpha \beta}$ và $k = \frac{\alpha - \beta}{\alpha + \beta}$. Khi đó
$$ 1 + k = \frac{\alpha}{\alpha_1} , \qquad \frac{2 \sqrt k}{1 + k} = \frac{\sqrt{\alpha^2 - \beta^2}}{\alpha} , \qquad k^2 = 1 - \frac{4 \alpha \beta}{(\alpha + \beta)^2} = 1 - \frac{\beta_1^2}{\alpha_1^2} . $$
Vậy @eq:hygf-landen nói rằng $I(\alpha, \beta) = \frac{1 + k}{\alpha} K(k) = \frac{1}{\alpha_1} K(k) = I(\alpha_1, \beta_1)$. Ta lặp lại bước này. Hai dãy có giới hạn chung $M(\alpha, \beta) > 0$, và $K$ liên tục với $K(0) = \frac\pi2$. Do đó $I(\alpha, \beta) = \frac{\pi}{2 M(\alpha, \beta)}$. Hệ quả là trường hợp $\alpha = 1$, $\beta = k'$.
:::

Đây là một chứng minh thứ hai của @thm:ell-agm-period. N5 đã dùng một phép đổi biến trong tích phân, còn ở đây kết quả đến từ phương trình vi phân.

::: example ex:hygf-agm-steps (Trở lại con lắc tại 90 độ)
Cho $k = k' = \frac{1}{\sqrt2}$. Các bước của trung bình cộng-nhân và các môđun $k_n = \sqrt{1 - b_n^2/a_n^2}$ như sau.

| $n$ | $a_n$ | $b_n$ | $k_n$ |
| --- | --- | --- | --- |
| 0 | 1.0000000000 | 0.7071067812 | 0.70710678 |
| 1 | 0.8535533906 | 0.8408964153 | 0.17157288 |
| 2 | 0.8472249029 | 0.8472012667 | 0.00746967 |
| 3 | 0.8472130848 | 0.8472130848 | 0.00001395 |

Vậy $M(1, \frac{1}{\sqrt2}) = 0.8472130848$ và $K(\frac{1}{\sqrt2}) = 1.8540746773$. Chu kỳ trong @ex:hygf-period là $\frac{T}{T_0} = \frac{1}{M(1, k')} = 1.1803405990$. Ba bước cho mười chữ số, còn chuỗi cần khoảng 30 số hạng.
:::

Phép biến đổi thay $k_n$ bằng $k_{n+1} = \frac{1 - k_n'}{1 + k_n'}$. Với $k_n$ nhỏ, số này gần bằng $\frac{k_n^2}{4}$. @fig:hygf-landen cho thấy các bước trên đồ thị của $K$.

::: figure fig:hygf-landen {fig=n23-hygf-landen width=1}
Bên trái: các số $a_n$ (các dấu chấm trên) và $b_n$ (các dấu chấm dưới) với $a_0 = 1$, $b_0 = \frac{1}{\sqrt2}$. Bên phải: các điểm $(k_n, K(k_n))$ trên đồ thị của $K$ với $n = 0, 1, 2$. Mỗi bước dời môđun về phía 0, và $K(k_n) = \frac{\pi a_n}{2 M}$ giảm dần tới $\frac\pi2$.
:::

## Các hàm theta

Với $0 < q < 1$, đặt
$$ \vartheta_2(q) = \sum_{n \in \mathbb{Z}} q^{(n + 1/2)^2} , \qquad \vartheta_3(q) = \sum_{n \in \mathbb{Z}} q^{n^2} , \qquad \vartheta_4(q) = \sum_{n \in \mathbb{Z}} (-1)^n q^{n^2} . $$ {#eq:hygf-theta}
Trong N8, hàm $\vartheta_3(e^{-\pi t})$ có tên là $\vartheta(t)$. Các chuỗi này giải chính xác hệ thức truy hồi của trung bình cộng-nhân.

::: proposition prop:hygf-theta (Các hàm theta và K) {lean="none: Mathlib không có các đồng nhất thức này"}
Cho $0 < q < 1$.

1. Ta có $\vartheta_3(q^2)^2 = \frac12 \big( \vartheta_3(q)^2 + \vartheta_4(q)^2 \big)$, $\; \vartheta_4(q^2)^2 = \vartheta_3(q) \, \vartheta_4(q)$, và $\vartheta_3(q)^4 = \vartheta_2(q)^4 + \vartheta_4(q)^4$.
2. Ta có $M \big( \vartheta_3(q)^2, \vartheta_4(q)^2 \big) = 1$.
3. Với $k = \frac{\vartheta_2(q)^2}{\vartheta_3(q)^2}$, ta có $0 < k < 1$, $k' = \frac{\vartheta_4(q)^2}{\vartheta_3(q)^2}$ và $K(k) = \frac\pi2 \vartheta_3(q)^2$.
:::

::: proof
*Phần 1.* Mọi chuỗi kép ở đây hội tụ tuyệt đối, nên ta có thể đổi thứ tự các số hạng. Bình phương $\vartheta_3(q)^2$ là tổng của $q^{m^2 + n^2}$ trên mọi $(m, n) \in \mathbb{Z}^2$, và $\vartheta_4(q)^2$ có thêm dấu $(-1)^{m + n}$. Trong $\vartheta_3(q)^2 + \vartheta_4(q)^2$ chỉ còn lại các cặp với $m + n$ chẵn, với thừa số 2. Các cặp này là $m = u + v$, $n = u - v$ với $(u, v) \in \mathbb{Z}^2$, và $m^2 + n^2 = 2u^2 + 2v^2$. Vậy tổng là $2 \vartheta_3(q^2)^2$. Trong hiệu, các cặp với $m + n$ lẻ còn lại. Các cặp này là $m = u + v + 1$, $n = u - v$, với $m^2 + n^2 = 2 (u + \frac12)^2 + 2 (v + \frac12)^2$. Vậy
$$ \vartheta_3(q)^2 - \vartheta_4(q)^2 = 2 \, \vartheta_2(q^2)^2 . $$
Tích $\vartheta_3(q) \vartheta_4(q)$ là tổng của $(-1)^n q^{m^2 + n^2}$. Các cặp $(m, n)$ và $(n, m)$ với $m + n$ lẻ triệt tiêu nhau. Các cặp với $m + n$ chẵn cho tổng của $(-1)^{u - v} q^{2u^2 + 2v^2}$, và tổng này là $\vartheta_4(q^2)^2$.

Đối với đồng nhất thức cuối, ta cần $\vartheta_2(q)^2 = 2 \, \vartheta_2(q^2) \, \vartheta_3(q^2)$. Trong tổng của $q^{(m + 1/2)^2 + (n + 1/2)^2}$, đặt $r = m + n + 1$ và $s = m - n$. Khi đó $r$ và $s$ là hai số nguyên bất kỳ khác tính chẵn lẻ, và số mũ là $\frac12 (r^2 + s^2)$. Các cặp với $r = 2i + 1$ và $s = 2j$ cho số mũ $2 (i + \frac12)^2 + 2j^2$ và cho tổng $\vartheta_2(q^2) \vartheta_3(q^2)$. Các cặp với $r$ chẵn và $s$ lẻ cho cùng kết quả. Bây giờ
$$ \vartheta_3(q)^4 - \vartheta_4(q)^4 = \big( 2 \vartheta_3(q^2)^2 \big) \big( 2 \vartheta_2(q^2)^2 \big) = \vartheta_2(q)^4 . $$

*Phần 2.* Khi $q \to 0$, cả $\vartheta_3(q)$ và $\vartheta_4(q)$ đều tiến tới 1. Ta có $\vartheta_3 > 0$, nên đồng nhất thức thứ hai cho $\vartheta_4(q) \ge 0$. Nếu $\vartheta_4(q) = 0$ thì $\vartheta_4(q^2) = 0$, $\vartheta_4(q^4) = 0$, và cứ tiếp tục như vậy. Điều này mâu thuẫn với giới hạn 1. Vậy $\vartheta_4 > 0$ trên $(0, 1)$. Đặt $a_n = \vartheta_3(q^{2^n})^2$ và $b_n = \vartheta_4(q^{2^n})^2$. Khi đó $a_0 \ge b_0 > 0$, và phần 1 nói rằng $a_{n+1} = \frac12 (a_n + b_n)$ và $b_{n+1} = \sqrt{a_n b_n}$. Giới hạn chung là 1, vì $q^{2^n} \to 0$.

*Phần 3.* Đồng nhất thức cuối trong phần 1 cho $k^2 + \vartheta_4(q)^4/\vartheta_3(q)^4 = 1$, nên $0 < k < 1$ và $k' = \vartheta_4(q)^2/\vartheta_3(q)^2$. Trung bình cộng-nhân thỏa mãn $M(\lambda \alpha, \lambda \beta) = \lambda M(\alpha, \beta)$ với $\lambda > 0$. Vậy $M(1, k') = \vartheta_3(q)^{-2}$, và @eq:hygf-k-agm cho $K(k) = \frac\pi2 \vartheta_3(q)^2$.
:::

Số $q$ nào ứng với một $k$ cho trước? Đặt $q = e^{-\pi t}$ và $\tilde q = e^{-\pi/t}$ với $t > 0$. Các quy luật biến đổi của N8 (@thm:psum-theta, và @prop:psum-theta-two với $x = \frac12$) nói rằng $\vartheta_3(\tilde q) = \sqrt t \, \vartheta_3(q)$ và $\vartheta_4(\tilde q) = \sqrt t \, \vartheta_2(q)$. Quy luật thứ hai với $\frac1t$ thay cho $t$ nói rằng $\vartheta_2(\tilde q) = \sqrt t \, \vartheta_4(q)$. Vậy việc chuyển từ $q$ sang $\tilde q$ đổi chỗ $k$ và $k'$, và $K(k') = \frac\pi2 \vartheta_3(\tilde q)^2 = t \, K(k)$. Do đó
$$ q = e^{-\pi K(k')/K(k)} . $$ {#eq:hygf-nome}
Với $t = 1$, ta có $k = k' = \frac{1}{\sqrt2}$. Với $K(\frac{1}{\sqrt2}) = \frac{\Gamma(1/4)^2}{4 \sqrt\pi}$ từ @exr:gmfn-lemniscate và công thức phản xạ, phần 3 cho $\vartheta_3(e^{-\pi}) = \frac{\pi^{1/4}}{\Gamma(3/4)} = 1.0864348$. Đây là công thức @eq:psum-theta-one mà N8 phát biểu không kèm chứng minh.

::: check chk:hygf-quadratic
1. Dùng @eq:hygf-landen để viết $K(0.8)$ thành một bội của giá trị của $K$ tại một môđun nhỏ hơn.
2. So sánh các hệ số của $z$ và của $z^2$ ở hai vế của @eq:hygf-quadratic với $a = 1$, $b = 1$.
3. Tính $\vartheta_3(q)$ với $q = e^{-\pi}$ từ các số hạng với $|n| \le 2$. Phần còn lại lớn bao nhiêu?
:::
