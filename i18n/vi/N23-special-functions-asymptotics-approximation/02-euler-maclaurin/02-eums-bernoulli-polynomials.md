---
title: "Các đa thức Bernoulli"
source: content/N23-special-functions-asymptotics-approximation/02-euler-maclaurin/02-eums-bernoulli-polynomials.md
source_hash: "d322c985"
translator: agent
reviewed_by: ""
---

## Định nghĩa và các quy tắc

Các số Bernoulli là các hệ số trong chuỗi lũy thừa của $\frac{t}{e^t - 1}$. Một thừa số $e^{xt}$ biến chúng thành các đa thức.

::: definition def:eums-bernoulli-polynomial (Các đa thức Bernoulli) {lean="none: mối liên hệ với định nghĩa của Mathlib sẽ có cùng với mô-đun Lean"}
Cho $x \in \mathbb{C}$. Các số $B_n(x)$, $n = 0, 1, 2, \dots$, là các hệ số trong
$$ \frac{t \, e^{xt}}{e^t - 1} = \sum_{n=0}^{\infty} \frac{B_n(x)}{n!} \, t^n , \qquad |t| < 2\pi , $$ {#eq:eums-generating}
trong đó vế trái có giá trị 1 tại $t = 0$. Hàm $B_n$ là **đa thức Bernoulli** bậc $n$.
:::

Vế trái chỉnh hình trong đĩa $|t| < 2\pi$, nên chuỗi lũy thừa tồn tại. Với $x = 0$, đẳng thức này là @eq:laur-bernoulli, và do đó $B_n(0) = B_n$. Ta nhân chuỗi đó với $e^{xt} = \sum_n x^n t^n / n!$ và so sánh các hệ số:
$$ B_n(x) = \sum_{k=0}^{n} \binom nk B_k \, x^{n-k} . $$ {#eq:eums-bernoulli-expansion}
Vậy $B_n$ là một đa thức bậc $n$ với hệ số đầu $B_0 = 1$. Các đa thức đầu tiên là
$$ B_0(x) = 1 , \qquad B_1(x) = x - \tfrac12 , \qquad B_2(x) = x^2 - x + \tfrac16 , \qquad B_3(x) = x^3 - \tfrac32 x^2 + \tfrac12 x . $$ {#eq:eums-first-polynomials}

::: proposition prop:eums-bernoulli-rules (Các quy tắc cho đa thức Bernoulli) {lean="none: Mathlib có các phần 1 đến 3; mối liên hệ sẽ có cùng với mô-đun Lean"}
Với mọi $x \in \mathbb{C}$:

1. Ta có $B_n'(x) = n B_{n-1}(x)$ với $n \ge 1$.
2. Ta có $B_n(x + 1) - B_n(x) = n x^{n-1}$ với $n \ge 1$, trong đó $x^0 = 1$.
3. Ta có $B_n(1 - x) = (-1)^n B_n(x)$ với $n \ge 0$.
4. Ta có $\int_0^1 B_n(u) \, du = 0$ với $n \ge 1$.
5. Ta có $B_n(1) = B_n$ với $n \ne 1$, và $B_1(1) = \frac12 = -B_1$.
:::

::: proof
*Phần 1.* Theo @eq:eums-bernoulli-expansion và $(n - k) \binom nk = n \binom{n-1}{k}$, đạo hàm của $B_n$ là $\sum_{k=0}^{n-1} n \binom{n-1}{k} B_k x^{n-1-k} = n B_{n-1}(x)$.

*Phần 2.* Hiệu của @eq:eums-generating tại $x + 1$ và tại $x$ là
$$ \frac{t \, e^{xt} (e^t - 1)}{e^t - 1} = t \, e^{xt} = \sum_{n=1}^{\infty} \frac{n x^{n-1}}{n!} \, t^n . $$
So sánh các hệ số của $t^n$.

*Phần 3.* Nhân tử số và mẫu số với $e^{-t}$:
$$ \frac{t \, e^{(1 - x) t}}{e^t - 1} = \frac{t \, e^{-xt}}{1 - e^{-t}} = \frac{(-t) \, e^{x (-t)}}{e^{-t} - 1} . $$
Vế phải là @eq:eums-generating với $-t$ thay cho $t$, nên các hệ số của nó là $(-1)^n B_n(x) / n!$.

*Phần 4.* Theo phần 1 và phần 2 tại $x = 0$, ta có $\int_0^1 B_n(u) \, du = \frac{B_{n+1}(1) - B_{n+1}(0)}{n + 1} = 0^n = 0$ với $n \ge 1$.

*Phần 5.* Đặt $x = 0$ trong phần 2. Hiệu $B_n(1) - B_n(0)$ bằng 0 với $n \ge 2$ và bằng 1 với $n = 1$. Với $n = 0$, cả hai giá trị đều bằng 1.
:::

N8 định nghĩa một họ đa thức bằng giá trị $B_0(x) = 1$ và hai quy tắc trong phần 1 và phần 4 (@eq:ltwo-bernoulli-polynomials). Các quy tắc này xác định duy nhất họ đó, nên họ đó trùng với họ ở đây.

Phần 2 là lý do khiến Jacob Bernoulli tìm ra các số này. Với các số nguyên $m \ge 1$ và $N \ge 1$, ta lấy $n = m + 1$ và cộng các đẳng thức với $x = 0, 1, \dots, N - 1$:
$$ \sum_{k=0}^{N-1} k^m = \frac{B_{m+1}(N) - B_{m+1}}{m + 1} . $$ {#eq:eums-power-sums}
Ví dụ, $\sum_{k=0}^{N-1} k^2 = \frac13 B_3(N) = \frac13 N^3 - \frac12 N^2 + \frac16 N$.

@fig:eums-bernoulli cho thấy bốn đa thức đầu tiên trên $[0, 1]$. Theo phần 3, đồ thị của $B_n$ đối xứng qua đường thẳng $x = \frac12$ nếu $n$ chẵn, và qua điểm $(\frac12, 0)$ nếu $n$ lẻ.

::: figure fig:eums-bernoulli {fig=n23-eums-bernoulli width=0.72}
Các đa thức Bernoulli $B_1$ (nét liền), $B_2$ (nét đứt), $B_3$ (nét chấm) và $B_4$ (nét chấm gạch) trên $[0, 1]$. Tại 0 và tại 1, các đường cong có các giá trị $\mp\frac12$, $\frac16$, $0$ và $-\frac1{30}$.
:::

## Dấu

Trong hình, $B_2$ có giá trị lớn nhất tại hai đầu mút, và $B_4$ có giá trị nhỏ nhất tại đó. Tình hình này tiếp diễn, lần lượt đổi vai giữa lớn nhất và nhỏ nhất, và đó là nguyên nhân của các cận sai số tốt trong mục tiếp theo.

::: lemma lem:eums-sign (Dấu của một đa thức Bernoulli) {lean="none: Mathlib không có phát biểu nào về dấu của các đa thức Bernoulli"}
Với mỗi số nguyên $m \ge 1$:

1. Ta có $(-1)^m B_{2m-1}(x) > 0$ với $0 < x < \frac12$.
2. Ta có $(-1)^m (B_{2m}(x) - B_{2m}) > 0$ với $0 < x < 1$, và hiệu này bằng 0 với $x = 0$ và $x = 1$.
3. Ta có $(-1)^{m+1} B_{2m} > 0$.
:::

::: proof
Kế hoạch là quy nạp theo $m$ cho phần 1, trong đó phần 2 suy ra từ phần 1 với cùng $m$. Phần 3 suy ra từ phần 2.

*Bước đầu.* Với $m = 1$, phần 1 nói rằng $\frac12 - x > 0$.

*Từ phần 1 với $m$ suy ra phần 2 với $m$.* Đặt $g(x) = (-1)^m (B_{2m}(x) - B_{2m})$. Khi đó $g(0) = 0$, và $g'(x) = 2m (-1)^m B_{2m-1}(x) > 0$ trên $(0, \frac12)$. Vậy $g > 0$ trên $(0, \frac12]$. Theo tính đối xứng $g(1 - x) = g(x)$, ta có $g > 0$ trên $(0, 1)$ và $g(1) = 0$.

*Từ phần 1 với $m$ suy ra phần 1 với $m + 1$.* Đặt $h(x) = (-1)^{m+1} B_{2m+1}(x)$. Đạo hàm cấp hai của $h$ là
$$ h''(x) = (2m + 1)(2m) \, (-1)^{m+1} B_{2m-1}(x) < 0 , \qquad 0 < x < \tfrac12 . $$
Vậy $h$ lõm ngặt trên $[0, \frac12]$. Ta có $h(0) = (-1)^{m+1} B_{2m+1} = 0$ theo @prop:laur-bernoulli, và $h(\frac12) = 0$ theo tính đối xứng $B_{2m+1}(\frac12) = -B_{2m+1}(\frac12)$. Một hàm lõm ngặt bằng 0 tại cả hai đầu mút của một khoảng thì dương ở bên trong khoảng đó.

*Phần 3.* Tích phân của $(-1)^m (B_{2m}(x) - B_{2m})$ trên $[0, 1]$ dương theo phần 2. Theo phần 4 của @prop:eums-bernoulli-rules, tích phân này bằng $-(-1)^m B_{2m}$.
:::

## Mở rộng tuần hoàn

*Hàm Bernoulli tuần hoàn* là
$$ \tilde B_n(x) = B_n(x - \lfloor x \rfloor) , \qquad x \in \mathbb{R} . $$ {#eq:eums-periodic}
Hàm này có chu kỳ 1. Với $n \ge 2$, nó liên tục, vì $B_n(1) = B_n(0)$. Với $n = 1$, nó có bước nhảy tại mỗi số nguyên $k$: giá trị tại đó là $\tilde B_1(k) = -\frac12$, giới hạn từ bên phải là $-\frac12$, và giới hạn từ bên trái là $\frac12$. Theo phần 1 của @prop:eums-bernoulli-rules,
$$ \tilde B_{n+1}'(x) = (n + 1) \tilde B_n(x) , \qquad x \in \mathbb{R} \setminus \mathbb{Z} , \; n \ge 1 . $$ {#eq:eums-periodic-derivative}
Mỗi lần lấy tích phân làm cho hàm trơn hơn, như @fig:eums-periodic cho thấy.

::: figure fig:eums-periodic {fig=n23-eums-periodic width=1}
Các hàm tuần hoàn $\tilde B_1$, $\tilde B_2$ và $\tilde B_3$ trên $[-1, 3]$. Hàm thứ nhất có bước nhảy tại các số nguyên, và các chấm đánh dấu giá trị của nó tại đó. Hàm thứ hai có các điểm góc tại các số nguyên. Hàm thứ ba có đạo hàm liên tục.
:::

::: proposition prop:eums-fourier (Chuỗi Fourier của các hàm Bernoulli tuần hoàn) {lean="none: Mathlib có trường hợp n ít nhất bằng 2; mối liên hệ sẽ có cùng với mô-đun Lean"}
Cho $n \ge 1$. Khi đó
$$ \tilde B_n(x) = - \frac{n!}{(2\pi i)^n} \sum_{k \ne 0} \frac{e^{2\pi i k x}}{k^n} $$ {#eq:eums-fourier}
theo nghĩa sau đây.

1. Với $n \ge 2$, chuỗi hội tụ tuyệt đối và đều trên $\mathbb{R}$, và đẳng thức đúng với mọi $x \in \mathbb{R}$.
2. Với $n = 1$, đẳng thức đúng với mọi $x \in \mathbb{R} \setminus \mathbb{Z}$, nếu tổng được hiểu là giới hạn của các tổng trên $0 < |k| \le K$ khi $K \to \infty$. Các tổng riêng này hội tụ đều trên $[\delta, 1 - \delta]$ với mỗi $\delta \in (0, \frac12)$. Với $x \in \mathbb{Z}$, mỗi tổng riêng đều bằng 0.
:::

::: proof
*Phần 1* là @prop:ltwo-bernoulli với $0 \le x \le 1$, và cả hai vế có chu kỳ 1.

*Phần 2.* Các số hạng ứng với $k$ và $-k$ gộp lại cho tổng riêng
$$ S_K(x) = - \frac1\pi \sum_{k=1}^{K} \frac{\sin 2\pi k x}{k} . $$
Tổng này bằng 0 với $x \in \mathbb{Z}$, và cũng bằng 0 với $x = \frac12$. Cho $0 < x < 1$. Đạo hàm là một tổng các côsin, và công thức tổng của nhân Dirichlet cho
$$ S_K'(x) = - 2 \sum_{k=1}^{K} \cos 2\pi k x = 1 - \frac{\sin (2K + 1) \pi x}{\sin \pi x} . $$
Ta lấy tích phân từ $\frac12$ đến $x$:
$$ S_K(x) = x - \frac12 - \int_{1/2}^{x} \frac{\sin (2K + 1) \pi u}{\sin \pi u} \, du . $$
Với $x \in [\delta, 1 - \delta]$, ta có $\sin \pi u \ge \sin \pi \delta$ trên đường lấy tích phân. Trong tích phân từng phần, $\sin (2K + 1) \pi u$ có nguyên hàm $-\cos((2K + 1) \pi u) / ((2K + 1) \pi)$. Vậy đại lượng
$$ \frac{1}{(2K + 1) \pi} \Big( \frac{2}{\sin \pi \delta} + \frac{\pi}{2 \sin^2 \pi \delta} \Big) $$
là một cận trên cho giá trị tuyệt đối của tích phân, và cận này tiến tới 0. Giới hạn $x - \frac12$ là $\tilde B_1(x)$.
:::

Tại một số nguyên, các tổng riêng với $n = 1$ có giới hạn 0, trung bình của hai giới hạn một phía của $\tilde B_1$, chứ không phải giá trị $-\frac12$. Trong một tích phân, sự khác nhau này không ảnh hưởng gì.

Với $n = 2m$ chẵn, thừa số $-\frac{(2m)!}{(2\pi i)^{2m}}$ là $(-1)^{m+1} \frac{(2m)!}{(2\pi)^{2m}}$. Tại $x = 0$, mọi số hạng $k^{-2m}$ đều dương, nên
$$ B_{2m} = (-1)^{m+1} \, \frac{2 \, (2m)!}{(2\pi)^{2m}} \, \zeta(2m) , \qquad |\tilde B_{2m}(x)| \le |B_{2m}| \quad (x \in \mathbb{R}) . $$ {#eq:eums-bernoulli-size}
Đẳng thức thứ nhất là @eq:gz-zeta-even. Khẳng định thứ hai đúng vì $|e^{2\pi i k x}| = 1$. Vì $1 < \zeta(2m) \le \zeta(2) < 2$ và $\zeta(2m) \to 1$, các số $|B_{2m}|$ lúc đầu giảm rồi sau đó tăng nhanh hơn mọi cấp số nhân: $B_{12} = -0.253$, $B_{20} = -529$ và $B_{30} = 6.0 \cdot 10^8$.

::: check chk:eums-bernoulli-polynomials
1. Tính $B_3(\frac14)$, và so sánh dấu của nó với @lem:eums-sign.
2. Giá trị $\tilde B_1(2.75)$ là bao nhiêu, và $\tilde B_2(-0.5)$ là bao nhiêu?
3. Đặt $x = \frac14$ và $n = 1$ trong @eq:eums-fourier. Bạn được chuỗi quen thuộc nào?
:::
