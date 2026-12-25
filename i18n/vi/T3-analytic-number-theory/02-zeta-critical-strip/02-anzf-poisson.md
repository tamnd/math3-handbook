---
title: "Công thức Poisson cho hàm theta"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/02-anzf-poisson.md
source_hash: "a75288a6"
translator: agent
reviewed_by: ""
---

Tổng $\theta(t) = \sum_{n \in \mathbb{Z}} e^{-\pi n^2 t}$ dễ tính với $t$ lớn. Tại $t = 4$, ba số hạng cho $1.0000070$. Tại $t = \frac14$ ta cần chín số hạng, và ta tìm được $\theta(\frac14) = 1 + 2 (0.4559381 + 0.0432139 + 0.0008514 + 0.0000035) = 2.000014$. Số này gấp hai lần $\theta(4)$. N5 dùng hệ thức $\theta(\frac1t) = \sqrt t \, \theta(t)$ trong chứng minh phương trình hàm (@prop:gz-theta), và để lại chứng minh của hệ thức này cho giải tích Fourier. Ở đây nó được suy ra từ một công thức tổng quát của Poisson, và Chương 4 lại dùng công thức này.

## Một tổng các bản tịnh tiến

Cho $f$ là một hàm trên $\mathbb{R}$ có giá trị nhỏ ở xa $0$. Cộng mọi bản tịnh tiến của nó theo các số nguyên: $F(x) = \sum_{n \in \mathbb{Z}} f(n + x)$. Tổng này có chu kỳ $1$, nên ta có thể thử viết nó qua các sóng $e(nx)$. Những số nào đứng trước các sóng này? @fig:anzf-poisson cho thấy một ví dụ với $f(x) = e^{-4\pi x^2}$. Chỉ số hạng hằng và các sóng với $n = \pm 1$ và $n = \pm 2$ đã cho tổng với sai số dưới $0.001$.

::: figure fig:anzf-poisson {fig=t3-anzf-poisson width=0.95}
Bên trái: các bản tịnh tiến $f(n + x)$ của $f(x) = e^{-4\pi x^2}$ (nét mảnh) và tổng $F(x)$ của chúng (nét đậm). Bên phải: $F(x)$ (nét đậm) cùng với tổng Fourier có $1$ số hạng (chấm chấm), $2$ số hạng (nét đứt) và $3$ số hạng (nét mảnh). Ở đây hai sóng $n$ và $-n$ được tính là một số hạng. Các khoảng chênh lớn nhất là $0.5000$, $0.0441$ và $0.0009$.
:::

Với một hàm khả tích $f$, viết $\hat f(\xi) = \int_{-\infty}^{\infty} f(x) \, e(-\xi x) \, dx$. Với một hàm liên tục $G$ có chu kỳ $1$, các số $c_k = \int_0^1 G(x) \, e(-kx) \, dx$ là các hệ số Fourier của nó. Nếu các hệ số này nhỏ, thì chúng xác định $G$.

::: lemma lem:anzf-fourier-sum (Một hàm có các hệ số khả tổng)
Cho $G$ liên tục trên $\mathbb{R}$ với chu kỳ $1$, và cho các hệ số Fourier của nó thỏa mãn $\sum_k |c_k| < \infty$. Khi đó $G(x) = \sum_{k \in \mathbb{Z}} c_k \, e(kx)$ với mọi $x$ thực.
:::

::: proof
Theo tiêu chuẩn M @prop:nsp-m-test, chuỗi hội tụ đều, và tổng của nó liên tục với chu kỳ $1$. Theo @prop:nsp-integral-limit ta có thể nhân chuỗi với $e(-kx)$ rồi lấy tích phân từng số hạng, nên các hệ số Fourier của tổng là các $c_k$. Cho $H$ là $G$ trừ đi tổng này. Khi đó mọi hệ số Fourier của $H$ bằng $0$, và $\int_0^1 H \overline{P} = 0$ với mỗi tổng hữu hạn $P(x) = \sum a_k e(kx)$.

Cho $\varepsilon > 0$. Theo @cor:sw-trigonometric, với $\theta = 2\pi x$, có một $P$ như vậy với $|H - P| < \varepsilon$ ở mọi nơi. Vậy $\int_0^1 |H|^2 = \int_0^1 H (\overline{H} - \overline{P}) \le \varepsilon \max |H|$ với mỗi $\varepsilon$, và $\int_0^1 |H|^2 = 0$. Vì $H$ liên tục, $H = 0$.
:::

## Công thức

::: theorem thm:anzf-poisson (Công thức Poisson)
Cho $f \colon \mathbb{R} \to \mathbb{C}$ thuộc lớp $C^2$, và cho $C$ là một hằng số sao cho $|f(x)|$, $|f'(x)|$ và $|f''(x)|$ không vượt quá $\frac{C}{1 + x^2}$ với mọi $x$. Khi đó với mọi $x$ thực
$$ \sum_{n \in \mathbb{Z}} f(n + x) = \sum_{n \in \mathbb{Z}} \hat f(n) \, e(nx) , $$ {#eq:anzf-poisson}
và cả hai chuỗi hội tụ tuyệt đối. Nói riêng, $\sum_n f(n) = \sum_n \hat f(n)$.
:::

::: proof
*Bước 1: tổng của các bản tịnh tiến.* Đặt $F(x) = \sum_n f(n + x)$. Cho $A \ge 1$ và $|x| \le A$. Với $|n| \ge 2A$ ta có $|n + x| \ge \frac{|n|}{2}$, nên $f(n + x)$, $f'(n + x)$ và $f''(n + x)$ có giá trị tuyệt đối không vượt quá $\frac{4C}{4 + n^2}$. Theo tiêu chuẩn M, ba chuỗi $\sum f(n + x)$, $\sum f'(n + x)$ và $\sum f''(n + x)$ hội tụ tuyệt đối và đều trên $[-A, A]$. Vậy các tổng riêng của hai chuỗi đầu tạo thành các dãy Cauchy trong $C^1[-A, A]$. Theo @prop:nsp-derivative-limit, dùng hai lần, $F$ thuộc lớp $C^2$, và các đạo hàm của nó là hai tổng còn lại. Ở đây $A$ là tùy ý, và $F$ có chu kỳ $1$.

*Bước 2: các hệ số của nó.* Chuỗi của $F$ hội tụ đều trên $[0, 1]$, nên theo @prop:nsp-integral-limit
$$ \int_0^1 F(x) \, e(-kx) \, dx = \sum_{n \in \mathbb{Z}} \int_0^1 f(n + x) \, e(-kx) \, dx = \sum_{n \in \mathbb{Z}} \int_n^{n + 1} f(u) \, e(-ku) \, du = \hat f(k) . $$
Ở đây $u = n + x$.

*Bước 3: các hệ số nhỏ.* Cho $k \neq 0$. Lấy tích phân từng phần hai lần trên $[0, 1]$. Các số hạng biên triệt tiêu, vì $F$, $F'$ và $e(-kx)$ có chu kỳ $1$. Vậy $(2\pi i k)^2 \hat f(k) = \int_0^1 F''(x) \, e(-kx) \, dx$, và $|\hat f(k)| \le \frac{\max |F''|}{4\pi^2 k^2}$. Tổng của các số này là hữu hạn, và @lem:anzf-fourier-sum cho công thức.
:::

::: example ex:anzf-poisson-coth (Biến một tổng hội tụ chậm thành hội tụ nhanh)
Lấy $f(x) = \frac{1}{1 + x^2}$. Ở đây $|f'(x)| = \frac{2|x|}{(1 + x^2)^2} \le \frac{1}{1 + x^2}$, và $|f''(x)| = \frac{|6x^2 - 2|}{(1 + x^2)^3} \le \frac{6}{1 + x^2}$, nên định lý áp dụng được. N5, Mục 6.5 tìm ra $\int_{-\infty}^\infty \frac{e^{iax}}{1 + x^2} \, dx = \pi e^{-|a|}$. Vậy $\hat f(n) = \pi e^{-2\pi|n|}$, và
$$ \sum_{n \in \mathbb{Z}} \frac{1}{1 + n^2} = \pi \sum_{n \in \mathbb{Z}} e^{-2\pi|n|} = \pi \, \frac{1 + e^{-2\pi}}{1 - e^{-2\pi}} = 3.1533480\ldots $$
Ở vế trái, các số hạng với $|n| > 1000$ vẫn còn đóng góp $0.002$. Ở vế phải, các số hạng với $|n| \le 2$ cho mọi chữ số đã in.
:::

## Hàm theta

::: corollary cor:anzf-theta-shift (Hàm theta với một phép tịnh tiến)
Với mọi $t > 0$ và mọi $a$ thực,
$$ \sum_{n \in \mathbb{Z}} e^{-\pi (n + a)^2 t} = \frac{1}{\sqrt t} \sum_{n \in \mathbb{Z}} e^{-\pi n^2/t} \, e(na) , $$ {#eq:anzf-theta-shift}
$$ \sum_{n \in \mathbb{Z}} (n + a) \, e^{-\pi (n + a)^2 t} = \frac{-i}{t \sqrt t} \sum_{n \in \mathbb{Z}} n \, e^{-\pi n^2/t} \, e(na) . $$ {#eq:anzf-theta-shift-odd}
Với $a = 0$, công thức thứ nhất là $\theta(\frac1t) = \sqrt t \, \theta(t)$.
:::

::: proof
Đặt $f(x) = e^{-\pi t x^2}$. Hàm này và hai đạo hàm đầu của nó đều có dạng một đa thức nhân với $e^{-\pi t x^2}$, nên định lý áp dụng được. Đặt $u = \sqrt{\pi t} \, x$. Khi đó @prop:res-gaussian-fourier tại $\frac{2\pi\xi}{\sqrt{\pi t}}$ cho $\hat f(\xi) = \frac{1}{\sqrt{\pi t}} \cdot \sqrt\pi \, e^{-\pi \xi^2/t} = \frac{1}{\sqrt t} \, e^{-\pi \xi^2/t}$. Đây là công thức thứ nhất, với $x = a$. Theo Bước 1 của chứng minh trên, vế trái của nó có thể lấy đạo hàm theo $a$ từng số hạng. Ở vế phải, đạo hàm của các số hạng là $O_t(|n| \, e^{-\pi n^2/t})$, nên vế này cũng lấy đạo hàm được. Đạo hàm của một số hạng ở vế trái là $-2\pi t (n + a) \, e^{-\pi (n + a)^2 t}$, và ở vế phải nó có thừa số $2\pi i n$. Chia cho $-2\pi t$, ta được công thức thứ hai.
:::

::: example ex:anzf-theta-small (Hàm theta gần 0)
Tại $t = 0.01$, các số hạng của $\theta(t)$ với $|n| \le 26$ vẫn để lại một sai số lớn hơn $10^{-10}$. Theo hệ quả, $\theta(0.01) = 10 \, (1 + 2e^{-100\pi} + \cdots)$. Số hạng thứ hai là $20 e^{-100\pi} < 10^{-135}$. Vậy $\theta(0.01)$ là $10$ với sai số dưới $10^{-134}$.
:::

::: pitfall pit:anzf-poisson-hypotheses (Công thức cần các hàm trơn)
Công thức có thể sai nếu $f$ có bước nhảy. Hãy đổi giá trị của $f(x) = e^{-\pi x^2}$ tại $x = 0$ từ $1$ thành $5$. Các tích phân $\hat f(n)$ giữ nguyên, nhưng vế trái của @eq:anzf-poisson tại $x = 0$ tăng thêm $4$.
:::

::: check chk:anzf-poisson
1. Hãy dùng hệ quả để tìm $\theta(\frac19)$ tới bốn chữ số thập phân.
2. Cho $f$ thỏa mãn các giả thiết của định lý và cho $c > 0$. Công thức nói gì về $\sum_n f(cn)$?
3. Vế trái của @eq:anzf-theta-shift-odd với $a = 0$ là gì, và vì sao vế phải cũng bằng số đó?
:::
