---
title: "Các tổng có pha biến thiên chậm"
source: content/T3-analytic-number-theory/09-exponential-sums/02-anex-slow.md
source_hash: "b804cbd4"
translator: agent
reviewed_by: ""
---

## Pha tuyến tính

Với $f(n) = n\alpha$, tổng là một tổng của cấp số nhân.

::: lemma lem:anex-geometric (Tổng của cấp số nhân)
Cho $\alpha$ là số thực, và cho $I$ là một khoảng chứa nhiều nhất $N$ số nguyên. Khi đó
$$ \Big|\sum_{n \in I} e(n\alpha) \Big| \le \min\Big( N, \frac{1}{2 \lVert \alpha \rVert} \Big) . $$ {#eq:anex-geometric}
Nếu $\alpha$ là một số nguyên, giá trị nhỏ nhất ở vế phải là $N$.
:::

::: proof
Cận $N$ là cận tầm thường. Giả sử $\alpha$ không phải là số nguyên, và cho $a, a + 1, \dots, a + M - 1$ là các số nguyên của $I$. Tổng bằng $e(a\alpha) \frac{e(M\alpha) - 1}{e(\alpha) - 1}$. Ta có $|e(\alpha) - 1| = 2 |\sin \pi\alpha| = 2 \sin(\pi \lVert \alpha \rVert)$ và $|e(M\alpha) - 1| \le 2$. Vậy tổng có giá trị tuyệt đối không vượt quá $\frac{1}{\sin \pi \lVert \alpha \rVert}$. Với $0 \le y \le \frac12$, hàm sin là hàm lõm, nên $\sin \pi y \ge 2y$.
:::

Hầu hết các chứng minh của chương này dẫn tới nhiều tổng tuyến tính với các pha $m\alpha$. Số $m\alpha$ gần một số nguyên thường xuyên đến mức nào? Nếu $\alpha$ gần một phân số $\frac aq$, thì $q$ điểm liên tiếp nằm gần $q$ phân số khác nhau có mẫu số $q$. @fig:anex-minima cho thấy điều này.

::: figure fig:anex-minima {fig=t3-anex-minima width=0.9}
Các điểm $n\alpha$ modulo 1 với $n = 1, \dots, 13$ và $\alpha = \frac{\sqrt 5 - 1}{2}$, với số $n$ ghi phía trên mỗi điểm. Các vạch là các bội của $\frac{1}{13}$. Phân số $\frac{8}{13}$ là một phân số hội tụ của $\alpha$, và mỗi điểm cách vạch của riêng nó không quá $\frac{1}{13}$. Vậy chỉ có một vài điểm có thể gần các số nguyên 0 và 1.
:::

::: lemma lem:anex-sum-minima (Tổng của các giá trị nhỏ nhất)
Cho $\alpha$ là số thực, và cho $a$ và $q \ge 1$ là các số nguyên với $\gcd(a, q) = 1$ và $|\alpha - \frac aq| \le \frac{1}{q^2}$.

(a) Với mỗi số thực $\beta$, mỗi số thực $X > 0$ và mỗi khối gồm nhiều nhất $M \ge 1$ số nguyên liên tiếp $m$
$$ \sum_m \min\Big( X, \frac{1}{2 \lVert m\alpha + \beta \rVert} \Big) \le \Big( \frac Mq + 1 \Big) (3X + q \log 8q) . $$ {#eq:anex-minima-block}

(b) Với mỗi số thực $X \ge 1$ và mỗi số nguyên $M \ge 1$
$$ \sum_{m = 1}^M \min\Big( \frac Xm, \frac{1}{2 \lVert m\alpha \rVert} \Big) \le 6 \Big( \frac Xq + M + q \Big) \log 8qM . $$ {#eq:anex-minima-weighted}
:::

::: proof
*Bước 1: một khối gồm $q$ số nguyên.* Đặt $m = m_0 + r$ với $0 \le r < q$. Viết $\alpha = \frac aq + \delta$ với $|\delta| \le \frac{1}{q^2}$, và $m_0 \alpha + \beta = \frac{b + \eta}{q}$ với một số nguyên $b$ và $|\eta| \le \frac12$. Khi đó $m\alpha + \beta = \frac{ar + b + \eta'}{q}$ với $\eta' = \eta + qr\delta$ và $|\eta'| \le \frac12 + 1 = \frac32$. Vì $\gcd(a, q) = 1$, các số $ar + b$ chạy qua mọi lớp modulo $q$. Gọi $k$ là số thỏa mãn $k \equiv ar + b$ và $-\frac q2 < k \le \frac q2$. Mỗi $k$ xuất hiện một lần, và $\lVert m\alpha + \beta \rVert \ge \frac1q (|k| - \frac32)$. Với $k = -1, 0, 1$, ta dùng cận $X$. Các số hạng khác cho tổng không vượt quá
$$ 2 \sum_{2 \le k \le q/2} \frac{q}{2 (k - \frac32)} \le q \Big( 2 + \int_2^{q/2} \frac{du}{u - \frac32} \Big) \le q (2 + \log q) \le q \log 8q , $$
trong đó tích phân chỉ có mặt khi $q \ge 4$. Vậy một khối, hoặc một phần của nó, cho nhiều nhất $3X + q \log 8q$. Các số nguyên trong (a), nhiều nhất $M$ số, nằm trong nhiều nhất $\frac Mq + 1$ khối. Điều này chứng minh (a).

*Bước 2: $\frac q2$ số nguyên đầu tiên.* Với $1 \le m \le \frac q2$, số $\frac{ma}{q}$ không phải là số nguyên, nên $\lVert \frac{ma}{q} \rVert \ge \frac1q$. Sai số $m |\delta| \le \frac{1}{2q}$ không vượt quá một nửa số này. Vậy $\lVert m\alpha \rVert \ge \frac12 \lVert \frac{ma}{q} \rVert$, và các $m$ này cho nhiều nhất $2 \sum_{1 \le k \le q/2} \frac qk \le 2q (1 + \log q) \le 2q \log 8q$.

*Bước 3: các số nguyên còn lại.* Ta cắt chúng thành các khối $\frac q2 + (h - 1) q < m \le \frac q2 + hq$ với $h = 1, 2, \dots$ Trong khối $h$, ta có $\frac Xm \le \frac{2X}{hq}$. Theo Bước 1, khối này cho nhiều nhất $\frac{6X}{hq} + q \log 8q$. Có nhiều nhất $\frac Mq + 1 \le M + 1$ khối, nên tất cả cho nhiều nhất $\frac{6X}{q} (1 + \log(M + 1)) + (M + q) \log 8q$. Ở đây $1 + \log(M + 1) \le \log 8qM$. Cộng thêm cận của Bước 2.
:::

Bổ đề này hữu ích với các $q$ ở khoảng giữa. Theo @thm:cfr-error, mỗi phân số hội tụ $\frac aq$ của $\alpha$ thỏa mãn giả thiết.

## Pha gần như tuyến tính

Bước đi từ $n$ tới $n + 1$ làm pha thay đổi khoảng $f'(n)$. Nếu $f'(n)$ đơn điệu và luôn cách xa mọi số nguyên, ta có thể so sánh tổng này với một tổng mà các số hạng ở giữa khử nhau.

::: theorem thm:anex-kusmin-landau (Kusmin, Landau)
Cho $0 < \lambda \le \frac12$, cho $a \le b$ là các số nguyên, và cho $f$ khả vi trên $[a, b]$. Giả sử $f'$ đơn điệu và $\lVert f'(x) \rVert \ge \lambda$ với mọi $x$ trong $[a, b]$. Khi đó
$$ \Big|\sum_{n = a}^b e(f(n)) \Big| \le \cot \frac{\pi\lambda}{2} \le \frac{2}{\pi\lambda} . $$ {#eq:anex-kusmin-landau}
:::

::: proof
Nếu $a = b$, tổng có độ lớn 1, và $\cot \frac{\pi\lambda}{2} \ge \cot \frac\pi4 = 1$. Giả sử $a < b$.

*Bước 1: một dạng chuẩn.* Một đạo hàm nhận mọi giá trị nằm giữa hai giá trị của nó. Vậy $f'$ chỉ nhận giá trị trong một khoảng $[k + \lambda, k + 1 - \lambda]$ với một số nguyên $k$. Thay $f(x)$ bằng $f(x) - kx$. Việc này không làm thay đổi số hạng nào, và bây giờ $\lambda \le f' \le 1 - \lambda$. Nếu $f'$ giảm, thay $f(x)$ bằng $x - f(x)$. Tổng mới là liên hợp phức của tổng cũ, và đạo hàm mới $1 - f'$ tăng giữa cùng hai giới hạn đó. Vậy ta có thể giả sử $f'$ tăng.

*Bước 2: một tổng khử liên tiếp.* Viết $e_n = e(f(n))$ và $g_n = f(n + 1) - f(n)$ với $a \le n < b$. Theo định lý giá trị trung bình, $g_n$ là một giá trị của $f'$ trong $(n, n + 1)$. Vậy $\lambda \le g_a \le g_{a + 1} \le \dots \le g_{b - 1} \le 1 - \lambda$. Vì $e_n - e_{n + 1} = e_n (1 - e(g_n))$, ta có $e_n = (e_n - e_{n + 1}) \, C_n$ với $C_n = \frac{1}{1 - e(g_n)} = \frac12 (1 + i \cot \pi g_n)$. Cộng các đẳng thức này với $a \le n < b$, cộng thêm $e_b$, rồi gom các thừa số của mỗi $e_n$:
$$ \sum_{n = a}^b e_n = e_a C_a + \sum_{n = a + 1}^{b - 1} e_n (C_n - C_{n - 1}) + e_b (1 - C_{b - 1}) . $$ {#eq:anex-telescoping}

*Bước 3: các độ lớn.* Hàm cotang giảm trên $(0, \pi)$, nên các số $\cot \pi g_n$ giảm dần. Tổng ở giữa có giá trị tuyệt đối không vượt quá $\frac12 (\cot \pi g_a - \cot \pi g_{b - 1})$. Hơn nữa $|C_a| = \frac{1}{2 \sin \pi g_a}$ và $|1 - C_{b - 1}| = \frac{1}{2 \sin \pi g_{b - 1}}$. Các công thức $\frac{1 + \cos y}{\sin y} = \cot \frac y2$ và $\frac{1 - \cos y}{\sin y} = \tan \frac y2$ cho tổng cộng
$$ \Big|\sum_{n = a}^b e_n \Big| \le \frac12 \cot \frac{\pi g_a}{2} + \frac12 \tan \frac{\pi g_{b - 1}}{2} \le \frac12 \cot \frac{\pi\lambda}{2} + \frac12 \tan\Big( \frac\pi2 - \frac{\pi\lambda}{2} \Big) = \cot \frac{\pi\lambda}{2} . $$
Bất đẳng thức cuối của định lý chính là $\tan y \ge y$ với $0 \le y < \frac\pi2$.
:::

Đây là **bất đẳng thức Kusmin-Landau**. Cận này không chứa số các số hạng.

::: example ex:anex-log-phase (Phần đầu của một tổng zeta)
Cho $f(u) = -\frac{t}{2\pi} \log u$ với $t > 0$. Khi đó $f'(u) = -\frac{t}{2\pi u}$ tăng. Với $u \ge \frac t\pi$, ta có $|f'(u)| \le \frac12$, nên $\lVert f'(u) \rVert = \frac{t}{2\pi u}$. Trên $N \le n \le 2N$ với $N \ge \frac t\pi$, ta có thể lấy $\lambda = \frac{t}{4\pi N}$, và $|\sum_{n = N}^{2N} n^{-it} | \le \frac{8N}{t}$. Với $t = N = 1000$, cận này là 8, còn tổng có độ lớn 3.01.
:::

::: pitfall pit:anex-monotone
Khoảng cách tới các số nguyên phải được bảo đảm trên toàn khoảng. Nếu $f'(x) = k$ với một số nguyên $k$, thì các số hạng gần $x$ chỉ về cùng một hướng, và chúng cộng dồn lại. Vậy với $f(x) = \frac{x^2}{2M}$ và $|x| \le \frac M2$, tổng có độ lớn khoảng $\sqrt M$, dù $f'$ đơn điệu.
:::

::: check chk:anex-slow
1. Cho $\lVert \alpha \rVert = 0.01$ và $N = 1000$. @lem:anex-geometric cho cận nào?
2. @thm:anex-kusmin-landau cho cận nào với $f(n) = n\alpha$ khi $\lVert \alpha \rVert = \lambda$? Hãy so sánh nó với @lem:anex-geometric khi $\lambda$ nhỏ.
:::
