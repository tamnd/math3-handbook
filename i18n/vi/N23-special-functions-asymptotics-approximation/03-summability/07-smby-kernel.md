---
title: "Trung bình với một hàm cắt"
source: content/N23-special-functions-asymptotics-approximation/03-summability/07-smby-kernel.md
source_hash: "df50f505"
translator: agent
reviewed_by: ""
---

## Định lý

Các trung bình Abel là $\sum a_n e^{-n \varepsilon}$, với $x = e^{-\varepsilon}$. Các trung bình Cesàro là $\sum a_n \max(0, 1 - n \varepsilon)$, với $\varepsilon = \frac{1}{N + 1}$. Trong cả hai trường hợp, ta nhân các số hạng với một hàm của $n \varepsilon$ bắt đầu từ giá trị 1 và đi về 0. Với $\varepsilon$ nhỏ, các số hạng đầu tiên hầu như không đổi, còn các số hạng ở xa bị cắt bỏ. Ta được phép lấy những hàm nào? Các hàm đó không được dao động quá nhiều.

Hàm $\varphi \colon [0, \infty) \to \mathbb{R}$ có [[bounded-variation|biến phân bị chặn]] trên $[0, \infty)$ nếu có một số $V$ với $V_0^b(\varphi) \le V$ với mọi $b > 0$, theo nghĩa của @def:bv-variation. Khi đó $\sum_{n \ge 0} |\varphi(t_n) - \varphi(t_{n+1})| \le V$ với mọi $0 \le t_0 \le t_1 \le \cdots$

::: theorem thm:smby-cutoff-regular (Trung bình với một hàm cắt) {lean="none: Mathlib không có phương pháp khả tổng nào cho chuỗi phân kỳ"}
Cho $\varphi \colon [0, \infty) \to \mathbb{R}$ có biến phân bị chặn. Cho $\varphi$ liên tục tại 0 với $\varphi(0) = 1$, và cho $\varphi(t) \to 0$ khi $t \to \infty$. Nếu $\sum a_n$ hội tụ với tổng $s$ thì $\sum_{n \ge 0} a_n \varphi(n \varepsilon)$ hội tụ với mỗi $\varepsilon > 0$, và
$$ \lim_{\varepsilon \to 0+} \sum_{n=0}^{\infty} a_n \, \varphi(n \varepsilon) = s . $$ {#eq:smby-cutoff-limit}
:::

::: proof
Cho $\varepsilon > 0$. Với $a_n = s_n - s_{n-1}$ và $s_{-1} = 0$, phép lấy tổng từng phần cho
$$ \sum_{n=0}^{N} a_n \varphi(n \varepsilon) = s_N \, \varphi(N \varepsilon) + \sum_{n=0}^{N-1} s_n \, w_n(\varepsilon) , \qquad w_n(\varepsilon) = \varphi(n \varepsilon) - \varphi((n + 1) \varepsilon) . $$
Khi $N \to \infty$, phần đầu tiến tới 0, vì $(s_N)$ bị chặn. Tổng ở vế phải hội tụ tuyệt đối, vì $\sum_n |w_n(\varepsilon)| \le V$. Vậy chuỗi ở vế trái hội tụ, và
$$ \sum_{n=0}^{\infty} a_n \, \varphi(n \varepsilon) = \sum_{n=0}^{\infty} s_n \, w_n(\varepsilon) . $$
Bây giờ cho $\varepsilon_m \to 0$ là một dãy số dương. Ta kiểm tra các điều kiện của @thm:smby-silverman-toeplitz cho ma trận $(w_n(\varepsilon_m))_{m, n}$. Trong mỗi hàng, tổng các giá trị tuyệt đối không vượt quá $V$. Các tổng hàng rút gọn liên tiếp thành $\varphi(0) - \lim_{t \to \infty} \varphi(t) = 1$. Với $n$ cố định, cả $\varphi(n \varepsilon_m)$ lẫn $\varphi((n + 1) \varepsilon_m)$ tiến tới $\varphi(0)$, vì $\varphi$ liên tục tại 0, nên $w_n(\varepsilon_m) \to 0$. Do đó ma trận là chính quy, và giới hạn là $s$ với mỗi dãy $(\varepsilon_m)$.
:::

Sự hội tụ của $\sum a_n \varphi(n \varepsilon)$ với $\varepsilon > 0$ không nhất thiết là tuyệt đối. Với $\varphi(t) = \frac{1}{\ln(e + t)}$ và $a_n = \frac{(-1)^n}{n + 1}$, các giá trị tuyệt đối có tổng phân kỳ, giống như $\sum \frac{1}{n \ln n}$.

## Bốn hàm cổ điển

@fig:smby-cutoffs cho thấy bốn hàm thỏa mãn các điều kiện này.

1. *Abel.* Hàm $\varphi(t) = e^{-t}$ giảm từ 1 về 0, nên biến phân của nó là 1.
2. *Riesz.* Hàm $\varphi(t) = \max(0, 1 - t)^k$ với $k > 0$. Hàm này cũng giảm từ 1 về 0, nên biến phân của nó là 1. Với $0 < k < 1$, đạo hàm của nó không bị chặn gần $t = 1$, nhưng điều này không quan trọng. Các trung bình $\sum_{n < 1/\varepsilon} (1 - n \varepsilon)^k a_n$ là các trung bình Riesz cấp $k$. Theo một định lý của Marcel Riesz, chúng lấy được tổng của đúng những chuỗi mà phương pháp $(C, k)$ lấy được tổng. Ta không chứng minh kết quả này, xem [@hardy1949].
3. *Lambert.* Hàm $\varphi(t) = \frac{t}{e^t - 1}$ với $\varphi(0) = 1$. Đạo hàm có tử số $e^t - 1 - t e^t$. Tử số này bằng 0 tại $t = 0$, và đạo hàm của tử số là $-t e^t < 0$, nên $\varphi$ giảm từ 1 về 0, và biến phân là 1.
4. *Riemann.* Hàm $\varphi(t) = \big( \frac{\sin t}{t} \big)^2$ với $\varphi(0) = 1$. Hàm này không đơn điệu. Trên $[0, 1]$, nó có đạo hàm liên tục, nên biến phân của nó trên đoạn này là hữu hạn. Với $t \ge 1$ ta có
$$ |\varphi'(t)| = \Big| \frac{2 \sin t \cos t}{t^2} - \frac{2 \sin^2 t}{t^3} \Big| \le \frac{4}{t^2} , $$
và biến phân trên $[1, \infty)$ không vượt quá $\int_1^\infty 4 t^{-2} \, dt = 4$. Theo @prop:bv-additive, toàn bộ biến phân là hữu hạn.

::: figure fig:smby-cutoffs {fig=n23-smby-cutoffs width=0.85}
Bốn hàm $\varphi$ trên $[0, 7]$: hàm $e^{-t}$ của Abel, hàm $\max(0, 1 - t)^k$ của Riesz với $k = \frac12$, hàm $\frac{t}{e^t - 1}$ của Lambert và hàm $\big( \frac{\sin t}{t} \big)^2$ của Riemann. Cả bốn hàm có giá trị 1 tại $t = 0$ và tiến tới 0.
:::

Phương pháp thứ ba có tên riêng. Nếu $\sum_{n \ge 1} a_n \frac{n \varepsilon}{e^{n \varepsilon} - 1}$ hội tụ với mỗi $\varepsilon > 0$ và tiến tới $s$ khi $\varepsilon \to 0+$ thì ta nói rằng $\sum_{n \ge 1} a_n$ khả tổng Lambert với tổng $s$, và gọi tính chất này là **tính khả tổng Lambert**. Với $x = e^{-\varepsilon}$, thừa số là $\varepsilon \frac{n x^n}{1 - x^n}$, nên xuất hiện một chuỗi Lambert:
$$ \sum_{n=1}^{\infty} n a_n \frac{x^n}{1 - x^n} = \sum_{m=1}^{\infty} \Big( \sum_{d | m} d \, a_d \Big) x^m . $$ {#eq:smby-lambert-series}
Nếu vế trái hội tụ với mỗi $x \in (0, 1)$ thì $n a_n x^n \to 0$ với mỗi $x$ như vậy, nên chuỗi kép hội tụ tuyệt đối. Tổng bên trong lấy theo các ước của $m$, và đó là lý do phương pháp này thuộc về lý thuyết số. Trong @exr:smby-lambert, phương pháp này lấy được tổng của $\sum \frac{\mu(n)}{n}$, và Chương 4 dùng nó để chứng minh định lý số nguyên tố. Hàm của Riemann đến từ tỉ sai phân cấp hai của một chuỗi lượng giác được lấy tích phân hai lần.

::: pitfall pit:smby-sinc (Lũy thừa bậc nhất của sin t/t là chưa đủ)
Hàm $\varphi(t) = \frac{\sin t}{t}$ không có biến phân bị chặn. Trên $[m \pi, (m + 1) \pi]$ với $m \ge 1$, hàm này bắt đầu và kết thúc bằng 0, và tại điểm giữa $|\varphi| = \frac{1}{(m + 1/2) \pi}$. Vậy biến phân ít nhất là $\sum_m \frac{2}{(m + 1/2) \pi} = \infty$.

Định lý sai đối với hàm $\varphi$ này. Lấy $\varepsilon = \frac\pi2$. Khi đó $\varphi(n \varepsilon)$ bằng $\frac{2}{\pi n}$ với $n = 4j + 1$, bằng $-\frac{2}{\pi n}$ với $n = 4j + 3$, và bằng 0 với $n \ge 2$ chẵn. Đặt $a_{4j+1} = \frac{1}{\ln j}$ và $a_{4j+3} = -\frac{1}{\ln j}$ với $j \ge 2$, và cho các số hạng khác bằng 0. Khi đó $\sum a_n$ hội tụ với tổng 0. Nhưng $\sum a_n \varphi(n \varepsilon) = \frac2\pi \sum_{j \ge 2} \frac{1}{\ln j} \big( \frac{1}{4j + 1} + \frac{1}{4j + 3} \big) = \infty$.
:::

## Một ví dụ có bước nhảy

::: example ex:smby-jump (Trung bình Riesz của một chuỗi Fourier tại một bước nhảy)
Cho $f$ có chu kỳ $2\pi$, với $f = 1$ trên $(0, 1)$ và $f = 0$ trên $(1, 2\pi)$. Tại bước nhảy $\theta = 0$, chuỗi Fourier của $f$ là
$$ \frac{1}{2\pi} + \frac1\pi \sum_{n=1}^{\infty} \frac{\sin n}{n} = \frac{1}{2\pi} + \frac1\pi \cdot \frac{\pi - 1}{2} = \frac12 , $$
trung bình của các giới hạn một phía $0$ và $1$. Bảng sau ghi tổng riêng đến $n = N$ và các trung bình Riesz với $\varepsilon = \frac1N$.

| $N$ | tổng riêng | $k = \frac12$ | $k = 1$ | $k = 2$ |
| --- | --- | --- | --- | --- |
| 20 | $0.50057$ | $0.48906$ | $0.48469$ | $0.47091$ |
| 100 | $0.49670$ | $0.49852$ | $0.49710$ | $0.49417$ |
| 1000 | $0.49997$ | $0.49984$ | $0.49971$ | $0.49942$ |

Mọi cột đều tiến tới $\frac12$, đúng như @thm:smby-cutoff-regular khẳng định. Với $k = 1$ và $k = 2$, sai số của các trung bình gần với $0.29 \, \frac kN$. Vậy đối với một chuỗi hội tụ, một trung bình thường kém chính xác hơn tổng riêng. Giá trị của trung bình là ở chỗ nó hội tụ cả ở những nơi mà các tổng riêng không hội tụ. Với mỗi hàm $f$ khả tích, bị chặn, có chu kỳ $2\pi$ và có các giới hạn một phía tại $\theta$, định lý Fejér cho giới hạn của các trung bình với $k = 1$ (@thm:fejr-fejer). Các tổng riêng có thể phân kỳ tại điểm đó, ngay cả với $f$ liên tục.
:::

::: check chk:smby-kernel
1. Điều kiện nào của @thm:smby-cutoff-regular không đúng với $\varphi(t) = \cos t$? Còn với $\varphi(t) = 1$ tại $t = 0$, $\varphi(t) = 0$ khi $t > 0$ thì sao?
2. Có được phép dùng $\varphi(t) = e^{-t^2}$ không? Phương pháp này cho giá trị nào đối với $\sum_{n \ge 0} (-1)^n$ tại $\varepsilon = 1$, đến ba chữ số thập phân?
3. Viết $\sum_{n=0}^{N} \big( 1 - \frac{n}{N + 1} \big) a_n$ thành một trung bình của các tổng riêng.
:::
