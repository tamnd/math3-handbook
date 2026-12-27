---
title: "Định lý Wiener-Ikehara"
source: content/N23-special-functions-asymptotics-approximation/04-tauberian-theorems/08-taub-ikehara.md
source_hash: "fe02e9f1"
translator: agent
reviewed_by: ""
---

## Từ một biến đổi Laplace đến một hàm

Trong mục trước, các số nguyên tố đi vào qua các giai thừa. Có một con đường trực tiếp hơn từ $\zeta$ đến $\psi$, và con đường này dùng được cho nhiều hàm số học. Ta chỉ biết một hàm $S$ qua biến đổi Laplace của $S$, và biến đổi này có một cực điểm. Ta muốn biết $S$ tăng như thế nào.

::: theorem thm:taub-wiener-ikehara (Định lý Wiener-Ikehara) {lean="none: Mathlib có dạng cho chuỗi Dirichlet, trong đó một cận của các tổng là giả thiết"}
Cho $S \colon [0, \infty) \to [0, \infty)$ là một hàm không giảm, và giả sử $f(s) = \int_0^\infty S(t) e^{-st} \, dt$ hội tụ với $\operatorname{Re} s > 1$. Cho $c \ge 0$. Giả sử với mỗi $\lambda > 0$, các hàm
$$ \tau \mapsto f(1 + \sigma + i\tau) - \frac{c}{\sigma + i\tau} , \qquad \sigma > 0 , $$
hội tụ đều trên $|\tau| \le \lambda$ khi $\sigma \to 0+$. Khi đó $e^{-t} S(t) \to c$ khi $t \to \infty$.
:::

::: proof
Kế hoạch gồm bốn dòng. Đặt $h(t) = e^{-t} S(t)$ với $t \ge 0$ và $h(t) = 0$ với $t < 0$.

- Giả thiết và bổ đề Riemann-Lebesgue cho $(F_\lambda * h)(x) \to c$ với mỗi nhân $F_\lambda$ của @def:taub-fejer-kernel.
- Trung bình $F_1 * h$ bị chặn, và $S$ không giảm. Vậy $h$ bị chặn.
- Cũng vì $S$ không giảm, $h$ giảm chậm.
- Định lý Pitt cho họ gồm mọi $F_\lambda$ cho $h(x) \to c$.

*Bước 1. Với mỗi $\lambda > 0$, $(F_\lambda * h)(x)$ hữu hạn và tiến tới $c$ khi $x \to \infty$.* Với $\sigma > 0$, hàm $h(t) e^{-\sigma t}$ khả tích, vì $h \ge 0$ và $f(1 + \sigma)$ hữu hạn. Đặt
$$ G_\sigma(\xi) = f(1 + \sigma + 2\pi i \xi) - \frac{c}{\sigma + 2\pi i \xi} = \int_0^\infty (h(t) - c) \, e^{-\sigma t} e^{-2\pi i t \xi} \, dt . $$
Theo phép nghịch đảo (@thm:ftr-inversion), nhân này thỏa mãn $F_\lambda(x) = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) e^{2\pi i x \xi} \, d\xi$. Ta thay công thức này vào $F_\lambda(x - t)$ và đổi thứ tự lấy tích phân (@thm:fub-fubini). Ta được phép làm vậy, vì $|h(t) - c| e^{-\sigma t}$ khả tích và $\hat F_\lambda$ bị chặn trên một đoạn hữu hạn. Vậy
$$ \int_0^\infty F_\lambda(x - t) (h(t) - c) \, e^{-\sigma t} \, dt = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) \, e^{2\pi i x \xi} \, G_\sigma(\xi) \, d\xi . $$ {#eq:taub-ikehara-identity}
Bây giờ cho $\sigma \to 0+$ với $x$ cố định. Trên $[-\lambda, \lambda]$, các hàm liên tục $G_\sigma$ hội tụ đều tới một hàm $G$, nên $G$ liên tục, và vế phải tiến tới $J_\lambda(x) = \int_{-\lambda}^{\lambda} \hat F_\lambda(\xi) e^{2\pi i x \xi} G(\xi) \, d\xi$. Vế trái là hiệu của hai tích phân, với $F_\lambda(x - t) h(t) e^{-\sigma t}$ và với $c F_\lambda(x - t) e^{-\sigma t}$. Cả hai hàm dưới dấu tích phân đều $\ge 0$ và tăng khi $\sigma$ giảm. Theo định lý hội tụ đơn điệu (@thm:mct-monotone), hai tích phân lần lượt tiến tới $(F_\lambda * h)(x)$ và $c \int_0^\infty F_\lambda(x - t) \, dt \le c$. Giới hạn thứ hai hữu hạn, và hiệu có giới hạn hữu hạn $J_\lambda(x)$. Vậy giới hạn thứ nhất cũng hữu hạn, và
$$ (F_\lambda * h)(x) = c \int_{-\infty}^{x} F_\lambda(y) \, dy + J_\lambda(x) . $$ {#eq:taub-ikehara-mean}
Khi $x \to \infty$, số hạng thứ nhất tiến tới $c$, vì $F_\lambda$ có tích phân bằng 1. Số hạng thứ hai tiến tới 0 theo @thm:ftr-riemann-lebesgue, áp dụng cho hàm khả tích bằng $\hat F_\lambda G$ trên $[-\lambda, \lambda]$ và bằng 0 ở ngoài đoạn này.

*Bước 2. Hàm $h$ bị chặn.* Vì $S$ không giảm, $h(t) \ge e^{-(t - x)} h(x)$ với $0 \le x \le t$. Vậy $h(t) \ge e^{-1} h(x)$ với $x \le t \le x + 1$. Đặt $b = \int_{-1/2}^{1/2} F_1(y) \, dy > 0$. Vì $F_1 \ge 0$,
$$ (F_1 * h) \big( x + \tfrac12 \big) \ge \int_x^{x+1} F_1 \big( x + \tfrac12 - t \big) h(t) \, dt \ge \frac{b}{e} \, h(x) . $$
Theo @eq:taub-ikehara-mean, vế trái không vượt quá $c + \int_{-1}^{1} |G(\xi)| \, d\xi$. Vậy $h \le M$ với một hằng số $M$ nào đó.

*Bước 3. Hàm $h$ giảm chậm.* Với $0 \le x \le y$ ta có $h(y) - h(x) \ge -(1 - e^{-(y - x)}) h(x) \ge -M (y - x)$.

*Bước 4.* Hàm $h$ đo được, vì $S$ đơn điệu. Ta dùng điều kiện 2 của @thm:taub-pitt với $\mathcal{K} = \{F_\lambda : \lambda > 0\}$. Với mỗi $\xi$, một nhân có $\lambda > |\xi|$ thỏa mãn $\hat F_\lambda(\xi) > 0$. Theo bước 1, $(F_\lambda * h)(x) \to c = c \, \hat F_\lambda(0)$ với mỗi $\lambda$. Vậy $h(x) \to c$.
:::

Đây là **định lý Wiener-Ikehara**. Giá trị của $S$ tại một bước nhảy không quan trọng, vì chứng minh chỉ dùng việc $S$ không giảm.

Ta đã dùng bao nhiêu từ định lý Wiener? Chỉ dạng cho một họ nhân, và chỉ cho các nhân $F_\lambda$. Với họ này, phép chia rất dễ. Cho $g \in L^1(\mathbb{R})$ với $\hat g = 0$ ở ngoài $[-A, A]$, trong đó $A > 0$. Khi đó $\hat V_A = 1$ trên đoạn này, nên
$$ g = V_A * g = F_{2A} * (2g) - F_A * g . $$
Đẳng thức này thay cho toàn bộ @lem:taub-division, và ta không cần chuỗi hình học hay phủ nào. Vậy định lý Wiener-Ikehara dễ hơn định lý Wiener. Trong @sec:taub-prime, ta chỉ có một nhân $K$, và phải cần đến bổ đề tổng quát.

## Chuỗi Dirichlet

::: corollary cor:taub-ikehara-dirichlet (Dạng cho chuỗi Dirichlet) {lean="none: định lý tương ứng của Mathlib giả thiết thêm một cận của các tổng"}
Cho $a_n \ge 0$ với $n \ge 1$, giả sử $F(s) = \sum_{n \ge 1} a_n n^{-s}$ hội tụ với $\operatorname{Re} s > 1$, và cho $c$ là một số sao cho $F(s) - \frac{c}{s - 1}$ mở rộng được thành một hàm liên tục trên $\operatorname{Re} s \ge 1$. Khi đó $c \ge 0$ và
$$ \frac1x \sum_{n \le x} a_n \to c \qquad (x \to \infty) . $$
:::

::: proof
Với $s > 1$ thực ta có $F(s) \ge 0$, và $(s - 1) F(s) \to c$ khi $s \to 1+$, nên $c \ge 0$. Đặt $S(t) = \sum_{n \le e^t} a_n$ với $t \ge 0$. Chuỗi $F(s)$ hội tụ tuyệt đối với $\operatorname{Re} s > 1$, vì $a_n \ge 0$ và $|n^{-s}| = n^{-\operatorname{Re} s}$. Theo @thm:fub-fubini,
$$ f(s) = \int_0^\infty S(t) e^{-st} \, dt = \sum_{n=1}^{\infty} a_n \int_{\ln n}^{\infty} e^{-st} \, dt = \frac{F(s)}{s} \qquad (\operatorname{Re} s > 1) . $$
Gọi $H$ là mở rộng liên tục của $F(s) - \frac{c}{s - 1}$. Khi đó
$$ f(s) - \frac{c}{s - 1} = \frac1s \Big( F(s) - \frac{c}{s - 1} \Big) - \frac cs = \frac{H(s) - c}{s} . $$
Vế phải liên tục với $\operatorname{Re} s \ge 1$. Vậy vế phải liên tục đều trên tập compact $1 \le \operatorname{Re} s \le 2$, $|\operatorname{Im} s| \le \lambda$, và từ đó ta có sự hội tụ đều cần cho @thm:taub-wiener-ikehara. Do đó $e^{-t} S(t) \to c$, và ta đặt $x = e^t$.
:::

::: example ex:taub-ikehara-primes (Lại định lý số nguyên tố)
Đặt $a_n = \Lambda(n)$. Với $\operatorname{Re} s > 1$, ta nhân hai chuỗi hội tụ tuyệt đối $\zeta(s)$ và $\sum \Lambda(n) n^{-s}$. Vì $\sum_{d \mid m} \Lambda(d) = \ln m$, tích này là $\sum (\ln m) \, m^{-s} = -\zeta'(s)$. Vậy $F(s) = -\frac{\zeta'(s)}{\zeta(s)}$. Theo @thm:gz-zeta-continuation, $\zeta(s) = \frac{E(s)}{s - 1}$ với một hàm $E$ chỉnh hình với $\operatorname{Re} s > 0$, và $E(1) = 1$. Theo @thm:gz-euler-product và @thm:gz-no-zeros-line, $E$ không có không điểm nào với $\operatorname{Re} s \ge 1$. Do đó
$$ F(s) - \frac{1}{s - 1} = - \frac{E'(s)}{E(s)} $$
liên tục với $\operatorname{Re} s \ge 1$, và @cor:taub-ikehara-dirichlet cho $\psi(x)/x \to 1$. Các sự kiện về $\zeta$ được dùng ở đây cũng là các sự kiện đã dùng trong @sec:taub-prime.
:::

::: example ex:taub-squarefree (Số không có ước chính phương)
Đặt $a_n = 1$ nếu $n$ không có ước chính phương, tức là nếu không có số chính phương nào lớn hơn 1 là ước của $n$, và $a_n = 0$ trong các trường hợp khác. Mỗi số nguyên $n \ge 1$ viết được theo đúng một cách thành tích $n = m^2 q$ với $q$ không có ước chính phương. Vậy $\zeta(s) = \zeta(2s) F(s)$ và
$$ F(s) = \frac{\zeta(s)}{\zeta(2s)} \qquad (\operatorname{Re} s > 1) . $$
Với $\operatorname{Re} s \ge 1$, hàm $\zeta(2s)$ chỉnh hình và không có không điểm. Vậy $F(s) - \frac{c}{s - 1}$ có mở rộng liên tục khi $c = \frac{1}{\zeta(2)} = \frac{6}{\pi^2} = 0.607927$. Số các số $n \le x$ không có ước chính phương tương đương tiệm cận với $\frac{6}{\pi^2} x$. Đến $10^2$, $10^4$ và $10^6$ có lần lượt $61$, $6083$ và $607926$ số như vậy. Ở đây, ngoài điểm 1, đường thẳng $\operatorname{Re} s = 1$ không chứa cực điểm nào vì một lý do đơn giản, và ta không cần @thm:gz-no-zeros-line.
:::

::: example ex:taub-divisors (Một cực điểm kép)
Gọi $d(n)$ là số các ước của $n$. Khi đó $\sum d(n) n^{-s} = \zeta(s)^2$ với $\operatorname{Re} s > 1$, và hàm này có một cực điểm kép tại 1. Với mỗi $c$, tích của $\zeta(s)^2 - \frac{c}{s - 1}$ với $s - 1$ không bị chặn ở gần 1, nên không có mở rộng liên tục nào. Hệ quả không áp dụng được. Thật ra trung bình $\frac1x \sum_{n \le x} d(n)$ không có giới hạn hữu hạn, và tăng như $\ln x$. Với $x = 10^6$, trung bình này là $13.97003$. Giá trị xấp xỉ $\ln x + 2\gamma - 1$ cho $13.96994$, trong đó $\gamma$ là hằng số Euler. Chương 11 của tập này xét các tổng ứng với cực điểm cấp cao hơn.
:::

::: pitfall pit:taub-whole-line (Chỉ xét điểm 1 là chưa đủ)
Giả thiết nói về toàn bộ đường thẳng $\operatorname{Re} s = 1$. Đặt $a_n = 1 + \cos(\ln n) \ge 0$. Khi đó $F(s) = \zeta(s) + \frac12 \zeta(s - i) + \frac12 \zeta(s + i)$. Ở gần $s = 1$, hàm $F(s) - \frac{1}{s - 1}$ chỉnh hình, nhưng $F$ còn có cực điểm tại $1 + i$ và $1 - i$. Các trung bình không hội tụ: so sánh tổng với một tích phân, ta được
$$ \frac1x \sum_{n \le x} a_n = 1 + \frac{\cos(\ln x) + \sin(\ln x)}{2} + O \Big( \frac{\ln 2x}{x} \Big) , \qquad x \ge 1 . $$
Một không điểm của $\zeta$ tại $1 + i \tau$ sẽ có một ảnh hưởng thuộc loại này đối với các số nguyên tố.
:::

::: check chk:taub-ikehara
1. Đặt $a_n = 1$ nếu $n$ là số chính phương và $a_n = 0$ trong các trường hợp khác. Tìm $F(s)$ và $c$. @cor:taub-ikehara-dirichlet nói gì?
2. Ở chỗ nào trong bước 1 của chứng minh @thm:taub-wiener-ikehara ta dùng $F_\lambda \ge 0$?
3. Đặt $S(t) = \lfloor e^t \rfloor$. Tìm $f(s)$ và kiểm tra giả thiết với $c = 1$.
:::
