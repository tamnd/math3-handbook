---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/exercises.md
source_hash: "cdffa8fb"
translator: agent
reviewed_by: ""
---

::: exercise exr:lopc-power {level=1}
1. Cho $a > -1$ và $b \in \mathbb{C}$. Tìm biến đổi của $t^a e^{bt}$, và nói rõ công thức đúng với những $s$ nào.
2. Lấy đạo hàm của biến đổi của $t^a$ theo $a$, và tìm biến đổi của $\ln t$ với $s > 0$ thực. Nêu lý do cho phép lấy đạo hàm dưới dấu tích phân.
:::

::: exercise exr:lopc-periodic {level=1}
Cho $f$ khả tích địa phương trên $[0, \infty)$ và thỏa mãn $f(t + P) = f(t)$ với mọi $t \ge 0$, trong đó $P > 0$.

1. Chỉ ra rằng biến đổi hội tụ tuyệt đối với $\operatorname{Re} s > 0$, và rằng
$$ F(s) = \frac{1}{1 - e^{-Ps}} \int_0^P e^{-st} f(t) \, dt . $$
2. Tìm $F$ đối với sóng vuông có $f = 1$ trên $[0, 1)$, $f = -1$ trên $[1, 2)$ và $P = 2$. Các giới hạn của $s F(s)$ tại $0$ và tại $\infty$ là gì?
:::

::: exercise exr:lopc-damped {level=1}
Tìm hàm có biến đổi $\frac{1}{s^2 + 2s + 5}$ theo hai cách: bằng các quy tắc của @sec:lopc-rules, và bằng @prop:lopc-residues.
:::

::: exercise exr:lopc-half-integral {level=1}
1. Tính $I^{1/2} f$ đối với hàm hằng $f = c$ từ định nghĩa.
2. Tính $I^{1/2} \{ t^{-1/2} \}$ với $t > 0$.
3. Hàm $f$ nào thỏa mãn $I^{1/2} f = 1$ trên $(0, T]$? So sánh với phần 1: có khi nào $I^{1/2}$ của một hằng số là một hằng số không?
:::

::: exercise exr:lopc-bessel-more {level=2}
1. Tìm các biến đổi của $J_1(t)$ và của $t J_0(t)$ với $\operatorname{Re} s > 0$.
2. Tính $\int_0^\infty e^{-t} \, t J_0(t) \, dt$ và $\int_0^\infty e^{-t} J_1(t) \, dt$.
3. Tìm $\int_0^t J_0(t - u) \, J_1(u) \, du$.
:::

::: exercise exr:lopc-beta {level=2}
Cho $a, b > -1$. Dùng biến đổi để tìm tích chập của $t^a$ và $t^b$. Từ đó suy ra công thức cho hàm Beta, và nói rõ chứng minh của bạn dùng những kết quả nào trước đó.
:::

::: exercise exr:lopc-delay {level=2}
Một vòi sen phản ứng chậm. Gọi $y(t)$ là sai lệch của nhiệt độ, với
$$ y'(t) = -y(t - 1) \quad (t > 0) , \qquad y(t) = 1 \quad (-1 \le t \le 0) , $$
trong đó $y$ liên tục trên $[-1, \infty)$.

1. Chỉ ra rằng có đúng một nghiệm, và rằng $|y(t)| \le 2^{t + 1}$ với $t \ge 0$.
2. Tìm biến đổi $Y(s)$, và chỉ ra rằng với $s$ thực đủ lớn, $Y(s) = \frac1s - \sum_{n \ge 0} (-1)^n \frac{e^{-ns}}{s^{n+2}}$.
3. Tìm $y(t)$ dưới dạng một tổng hữu hạn với mỗi $t$. Các giá trị $y(2)$ và $y(3)$ bằng bao nhiêu?
:::

::: exercise exr:lopc-monotone-product {level=2}
1. Chỉ ra rằng tổng và tích của hai hàm đơn điệu hoàn toàn là các hàm đơn điệu hoàn toàn.
2. Cho $F_1, F_2, \dots$ là các hàm đơn điệu hoàn toàn, và giả sử $\sum_k F_k(s)$ hội tụ với mỗi $s > 0$. Dùng định lý Bernstein để chỉ ra rằng tổng này đơn điệu hoàn toàn.
3. Chỉ ra rằng $e^{1/s}$ đơn điệu hoàn toàn, và tìm độ đo của hàm này.
:::

::: exercise exr:lopc-stable {level=3}
1. Cho $F$ là một hàm đơn điệu hoàn toàn, và cho $\varphi : (0, \infty) \to (0, \infty)$ có đạo hàm đơn điệu hoàn toàn. Chỉ ra rằng $F \circ \varphi$ đơn điệu hoàn toàn.
2. Chỉ ra rằng $e^{-s^a}$ đơn điệu hoàn toàn với $0 < a \le 1$. Độ đo của hàm này với $a = \frac12$ là gì?
3. Chỉ ra rằng $e^{-s^a}$ không đơn điệu hoàn toàn với $a > 1$.
:::

::: exercise exr:lopc-widder-power {level=2}
1. Chỉ ra rằng $L_n f(t) = \frac{(n + k)!}{n! \, n^k} \, t^k$ với $f(t) = t^k$ và $k = 0, 1, 2, \dots$
2. Tính thừa số này với $k = 3$ và $n = 10$.
3. So sánh thừa số này với @eq:lopc-widder-error. Cần $n$ khoảng bao nhiêu để có sai số tương đối 1 phần trăm nếu $k = 3$?
:::

::: exercise exr:lopc-never-absolute {level=3}
Cho $f(t) = 2t \, e^{t^2/2} \cos\big( e^{t^2} \big)$ với $t \ge 0$.

1. Chỉ ra rằng biến đổi của $f$ hội tụ với mọi $s \in \mathbb{C}$. Vậy $F$ là hàm nguyên.
2. Chỉ ra rằng $\int_0^\infty |f(t)| \, e^{-ct} \, dt = \infty$ với mọi $c$ thực.
:::

::: exercise exr:lopc-no-converse {level=2}
1. Nêu một hàm bị chặn $f$ sao cho $s F(s)$ có giới hạn khi $s \to 0+$, trong khi $f(t)$ không có giới hạn khi $t \to \infty$.
2. Nêu một hàm không bị chặn có tính chất này.
3. Giả sử $s F(s) \to L$ khi $s \to 0+$, và $f$ là hàm thực không giảm. Chỉ ra trực tiếp rằng $f(t) \to L$.
:::

::: exercise exr:lopc-abel-square {level=2}
Giải $\displaystyle \int_0^t \frac{f(u)}{\sqrt{t - u}} \, du = t^2$ với $t \ge 0$, một lần bằng biến đổi và một lần bằng @thm:lopc-abel-equation. Kiểm tra kết quả bằng cách lấy tích phân.
:::

::: exercise exr:lopc-mittag-leffler {level=3}
Cho $0 < \alpha < 1$. Ta tìm một hàm $f$ khả tích địa phương trên $[0, \infty)$ với $f + I^\alpha f = 1$ hầu khắp nơi.

1. Chỉ ra rằng $f(t) = \sum_{n \ge 0} (-1)^n \frac{t^{\alpha n}}{\Gamma(\alpha n + 1)}$ là một nghiệm, và rằng nghiệm này là duy nhất, nếu không kể các giá trị trên một tập có độ đo 0.
2. Chỉ ra rằng $F(s) = \frac{s^{\alpha - 1}}{1 + s^\alpha}$ với $\operatorname{Re} s > 0$, và rằng hàm này chỉnh hình với $|\operatorname{Arg} s| < \pi$.
3. Chỉ ra rằng $f(t) \sim \frac{t^{-\alpha}}{\Gamma(1 - \alpha)}$ khi $t \to \infty$, và nêu toàn bộ khai triển.
4. Hàm $f$ là gì với $\alpha = \frac12$?
:::

::: exercise exr:lopc-square-zero {level=2}
Cho $f$ khả tích địa phương trên $[0, \infty)$ với $\int_0^\infty |f(t)| \, e^{-ct} \, dt < \infty$ đối với một số thực $c$ nào đó.

1. Không dùng định lý Titchmarsh, chỉ ra rằng: nếu $f * f = 0$ hầu khắp nơi, thì $f = 0$ hầu khắp nơi.
2. Chỉ ra rằng không có hàm $f$ nào như vậy thỏa mãn $f * g = g$ với mọi hàm $g$ liên tục có giá compact trong $[0, \infty)$.
:::

::: exercise exr:lopc-hausdorff {level=4 source=hausdorff1921}
Cho $c_0, c_1, c_2, \dots$ là các số thực. Với $k \ge 0$, đặt $d_{n,k} = \sum_{j=0}^k (-1)^j \binom kj c_{n+j}$. Chứng minh định lý Hausdorff: có một độ đo Borel dương $\mu$ trên $[0, 1]$ với
$$ c_n = \int_{[0, 1]} x^n \, d\mu(x) \qquad (n = 0, 1, 2, \dots) $$ {#eq:lopc-hausdorff}
khi và chỉ khi $d_{n,k} \ge 0$ với mọi $n, k \ge 0$. Chỉ ra rằng $\mu$ là duy nhất.

*Gợi ý.* Với $0 \le k \le N$, xét các khối lượng $\binom Nk d_{k,N-k}$ tại các điểm $\frac kN$.
:::

::: exercise exr:lopc-compute {level=2 compute=true}
Cho $f$ là hàm liên tục có biến đổi $F(s) = \frac{e^{-\sqrt s}}{1 + \sqrt s}$. Tính $f(1)$ và $f(100)$ đến 10 chữ số bằng hai phương pháp không có gì chung. So sánh $f(100)$ với hai số hạng khác 0 đầu tiên của @thm:lopc-large-time.
:::

::: exercise exr:lopc-lean {level=2 lean=true}
Với $f : \mathbb{R} \to \mathbb{R}$ liên tục và $t$ thực, chứng minh trong Lean trường hợp $\alpha = \beta = 1$ của @prop:lopc-fractional:
$$ \int_0^t \int_0^v f(u) \, du \, dv = \int_0^t (t - u) \, f(u) \, du . $$
:::

## Cùng trao đổi

- Heaviside dùng những quy tắc mà ông chưa chứng minh, và thử chúng trên các bài toán đã biết đáp số. Khi nào thì làm việc như vậy là đúng? Chương này đã thêm gì vào các quy tắc của ông?
- Đối với cùng một biến đổi, ta có đường thẳng, các thặng dư, công thức Post-Widder, vòng cho thời gian lớn và đường Talbot. Bạn sẽ dùng mỗi cách cho câu hỏi nào?
- Một máy tính cho bạn một giá trị của một biến đổi ngược với 15 chữ số. Bạn hỏi những câu hỏi nào về $F$ trước khi tin giá trị ấy?
