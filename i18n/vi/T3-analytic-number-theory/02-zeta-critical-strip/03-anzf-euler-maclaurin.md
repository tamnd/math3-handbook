---
title: "Phép lấy tổng của Euler và Maclaurin"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/03-anzf-euler-maclaurin.md
source_hash: "f3a9c2e8"
translator: agent
reviewed_by: ""
---

Ta hãy tìm $\zeta(2)$ bằng bút chì. Số hạng đầu là $1$. Tổng của các số hạng còn lại gần với tích phân $\int_2^\infty x^{-2} \, dx = 0.5$. Bây giờ cộng thêm một nửa số hạng tại $n = 2$, tức là $0.125$, rồi cộng $\frac{2}{12} \cdot 2^{-3} = 0.0208333$:
$$ 1 + 0.5 + 0.125 + 0.0208333 = 1.6458333 . $$ {#eq:anzf-by-hand}
Giá trị đúng là $\frac{\pi^2}{6} = 1.6449341$. Sai số là $0.0009$, và để đạt được điều này chuỗi cần hơn một nghìn số hạng. Hai số hạng hiệu chỉnh từ đâu ra, và làm sao biết sai số mà không có giá trị đúng? Câu trả lời cũng dùng được cho $s$ phức.

## Các hàm Bernoulli tuần hoàn

Các số hạng hiệu chỉnh đến từ tích phân từng phần. Để làm điều này ta cần các hàm có giá trị trung bình $0$, mỗi hàm là một bội của đạo hàm của hàm tiếp theo. Với $k \ge 0$ đặt $B_k(x) = \sum_{j = 0}^{k} \binom kj B_j \, x^{k - j}$. Các hàm đầu tiên là $B_1(x) = x - \frac12$, $B_2(x) = x^2 - x + \frac16$ và $B_3(x) = x^3 - \frac32 x^2 + \frac12 x$. Ta dùng ba sự kiện.

1. $B_k'(x) = k B_{k - 1}(x)$, vì $(k - j) \binom kj = k \binom{k - 1}{j}$.
2. $B_k(0) = B_k(1) = B_k$ với $k \ge 2$. Giá trị tại $1$ là $\sum_{j \le k} \binom kj B_j$, và tổng theo $j \le k - 1$ bằng $0$ theo @prop:laur-bernoulli.
3. $\int_0^1 B_k(x) \, dx = 0$ với $k \ge 1$, theo hai sự kiện đầu áp dụng cho $k + 1$.

::: definition def:anzf-periodic-bernoulli (Hàm Bernoulli tuần hoàn)
Với $k \ge 1$, **hàm Bernoulli tuần hoàn** có chỉ số $k$ là $\tilde B_k(x) = B_k(\{x\})$ với $x$ thực.
:::

Vậy $\tilde B_1(x) = \{x\} - \frac12$, hàm này có bước nhảy tại các số nguyên. Với $k \ge 2$, sự kiện thứ hai làm cho $\tilde B_k$ liên tục, như trong @fig:anzf-bernoulli.

::: figure fig:anzf-bernoulli {fig=t3-anzf-bernoulli width=0.95}
Bốn hàm Bernoulli tuần hoàn đầu tiên trên $[-1, 2]$. Hàm thứ nhất có bước nhảy tại các số nguyên. Các hàm còn lại liên tục. Mỗi hình có tỉ lệ dọc riêng.
:::

::: lemma lem:anzf-bernoulli-fourier (Các sóng trong một hàm Bernoulli)
Với $k \ge 2$ và mọi $x$ thực ta có $\tilde B_k(x) = - \frac{k!}{(2\pi i)^k} \sum_{n \neq 0} \frac{e(nx)}{n^k}$. Vậy với $m \ge 1$
$$ \tilde B_{2m}(x) = (-1)^{m + 1} \, \frac{2 \, (2m)!}{(2\pi)^{2m}} \sum_{n = 1}^\infty \frac{\cos 2\pi n x}{n^{2m}} . $$ {#eq:anzf-bernoulli-cos}
Nói riêng, $B_{2m}$ có dấu $(-1)^{m + 1}$, và $|\tilde B_{2m}(x)| \le |B_{2m}|$ với mọi $x$.
:::

::: proof
Hệ số $c_0$ của $\tilde B_k$ bằng $0$ theo sự kiện thứ ba. Cho $n \neq 0$ và $k \ge 2$. Lấy tích phân từng phần. Các số hạng biên triệt tiêu theo sự kiện thứ hai, nên $\int_0^1 B_k(x) e(-nx) \, dx = \frac{k}{2\pi i n} \int_0^1 B_{k - 1}(x) e(-nx) \, dx$. Với $k = 1$, các số hạng biên cho $\int_0^1 (x - \frac12) e(-nx) \, dx = -\frac{1}{2\pi i n}$. Bằng quy nạp, hệ số của $\tilde B_k$ là $-\frac{k!}{(2\pi i n)^k}$. Với $k \ge 2$, tổng của các số này hội tụ tuyệt đối, và @lem:anzf-fourier-sum cho công thức thứ nhất. Với $k = 2m$, tổng của các số hạng ứng với $n$ và $-n$ là một cosin, và $(2\pi i)^{2m} = (-1)^m (2\pi)^{2m}$. Tổng trong @eq:anzf-bernoulli-cos có giá trị tuyệt đối lớn nhất tại $x = 0$, nơi mọi cosin đều bằng $1$.
:::

## Công thức

::: theorem thm:anzf-euler-maclaurin (Công thức Euler-Maclaurin)
Cho $M < N$ là các số nguyên, cho $m \ge 1$, và cho $f$ thuộc lớp $C^m$ trên $[M, N]$. Khi đó
$$ \sum_{n = M + 1}^{N} f(n) = \int_M^N f(x) \, dx + \sum_{k = 1}^{m} \frac{(-1)^k B_k}{k!} \big( f^{(k - 1)}(N) - f^{(k - 1)}(M) \big) + \frac{(-1)^{m + 1}}{m!} \int_M^N \tilde B_m(x) \, f^{(m)}(x) \, dx . $$ {#eq:anzf-euler-maclaurin}
:::

::: proof
Trước hết cho $m = 1$. Trên $[n - 1, n]$, lấy tích phân từng phần với $\tilde B_1(x) = x - n + \frac12$. Tích phân của $\tilde B_1 f'$ là $\frac12 (f(n) + f(n - 1)) - \int_{n - 1}^n f(x) \, dx$. Cộng điều này theo $n = M + 1, \dots, N$. Tổng của các số hạng đầu là $\sum_{n = M + 1}^N f(n) - \frac12 (f(N) - f(M))$, và $-B_1 = \frac12$. Đây là công thức cho $m = 1$.

Giả sử công thức đúng cho $m$ và $f$ thuộc lớp $C^{m + 1}$. Trên mỗi khoảng giữa hai số nguyên liên tiếp, $\frac{1}{m + 1} \tilde B_{m + 1}$ có đạo hàm là $\tilde B_m$. Hàm này liên tục, với giá trị $\frac{B_{m + 1}}{m + 1}$ tại mỗi số nguyên. Vậy tích phân từng phần cho
$$ \int_M^N \tilde B_m \, f^{(m)} = \frac{B_{m + 1}}{m + 1} \big( f^{(m)}(N) - f^{(m)}(M) \big) - \frac{1}{m + 1} \int_M^N \tilde B_{m + 1} \, f^{(m + 1)} . $$
Nhân với $\frac{(-1)^{m + 1}}{m!}$ rồi đưa vào công thức cho $m$. Kết quả là công thức cho $m + 1$.
:::

Trường hợp $m = 1$ là phép lấy tổng từng phần (@thm:ands-partial-summation) với các hệ số $1$. Với hầu hết các hàm, tổng theo $k$ không hội tụ khi $m \to \infty$, vì $|B_{2k}|$ tăng như $(2k)!/(2\pi)^{2k}$. Với mỗi $m$ cố định, có thể chặn tích phân cuối cùng.

## Hàm zeta dưới dạng một tổng hữu hạn

Với $f(x) = x^{-s}$, ta biết mọi đạo hàm: $f^{(j)}(x) = (-1)^j s (s + 1) \cdots (s + j - 1) \, x^{-s - j}$. Với $k \ge 1$ đặt
$$ T_k = T_k(s, N) = \frac{B_{2k}}{(2k)!} \, s (s + 1) \cdots (s + 2k - 2) \, N^{1 - s - 2k} . $$ {#eq:anzf-em-term}

::: theorem thm:anzf-zeta-em (Hàm zeta theo công thức Euler-Maclaurin)
Cho $K \ge 0$ và $N \ge 1$ là các số nguyên, và cho $\sigma > -2K - 1$, $s \neq 1$. Khi đó
$$ \zeta(s) = \sum_{n = 1}^{N - 1} \frac{1}{n^s} + \frac{N^{1 - s}}{s - 1} + \frac{N^{-s}}{2} + \sum_{k = 1}^{K} T_k(s, N) + R_K , $$ {#eq:anzf-zeta-em}
$$ R_K = \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \big( B_{2K + 2} - \tilde B_{2K + 2}(x) \big) \, x^{-s - 2K - 2} \, dx , $$ {#eq:anzf-em-remainder}
$$ |R_K| \le \frac{|s + 2K + 1|}{\sigma + 2K + 1} \, |T_{K + 1}(s, N)| . $$ {#eq:anzf-em-bound}
Vế phải của @eq:anzf-zeta-em là phân hình với $\sigma > -2K - 1$ và chỉ có cực điểm tại $1$. Vậy công thức thác triển $\zeta$ lên toàn mặt phẳng mà không cần phương trình hàm.
:::

Với $s > -2K - 1$ thực, phân số trong @eq:anzf-em-bound bằng $1$: sai số không vượt quá số hạng đầu tiên bị bỏ đi. Trong @eq:anzf-by-hand, số hạng này là $T_2 = -\frac{1}{720} \cdot 2 \cdot 3 \cdot 4 \cdot 2^{-5} = -0.00104$, so với sai số thật $-0.0009$.

::: proof
Ta chứng minh công thức với $\sigma > 1$, mở rộng nó bằng định lý đồng nhất, rồi chặn tích phân.

*Bước 1: $\sigma > 1$.* Dùng @eq:anzf-euler-maclaurin cho $f(x) = x^{-s}$ trên $[N, M]$ với $m = 2K + 2$, và cho $M \to \infty$. Mọi giá trị tại $M$ tiến tới $0$, và tích phân cuối cùng hội tụ. Cộng $N^{-s}$ vào cả hai vế. Tích phân của $f$ là $\frac{N^{1 - s}}{s - 1}$, và số hạng với $k = 1$ cùng với $N^{-s}$ mới thêm vào có tổng là $\frac12 N^{-s}$. Các $k$ lẻ khác cho $0$, vì $B_k = 0$. Với $k = 2j$, số hạng là $-\frac{B_{2j}}{(2j)!} f^{(2j - 1)}(N) = T_j$. Vậy @eq:anzf-zeta-em đúng với
$$ R_K = T_{K + 1} - \frac{s (s + 1) \cdots (s + 2K + 1)}{(2K + 2)!} \int_N^\infty \tilde B_{2K + 2}(x) \, x^{-s - 2K - 2} \, dx . $$
Vì $\int_N^\infty x^{-s - 2K - 2} \, dx = \frac{N^{-s - 2K - 1}}{s + 2K + 1}$, có thể đưa số hạng $T_{K + 1}$ vào dưới dấu tích phân, và ta được @eq:anzf-em-remainder.

*Bước 2: thác triển.* Tích phân trong @eq:anzf-em-remainder lấy trên $[N, M]$ chỉnh hình theo $s$ do @prop:cif-integral-holomorphic. Với $\sigma \ge -2K - 1 + \delta$, hàm dưới dấu tích phân không vượt quá $2|B_{2K + 2}| \, x^{-1 - \delta}$, nên các tích phân hội tụ đều khi $M \to \infty$. Theo @thm:cif-weierstrass, $R_K$ chỉnh hình với $\sigma > -2K - 1$. Theo @thm:cif-identity, công thức đúng trong nửa mặt phẳng này, và $K$ là tùy ý.

*Bước 3: xét dấu.* Đặt $g(x) = x^{-\sigma - 2K - 2}$. Ta khẳng định rằng $\int_N^\infty \tilde B_{2K + 2}(x) \, g(x) \, dx$ bằng $0$ hoặc có dấu của $B_{2K + 2}$. Chuỗi @eq:anzf-bernoulli-cos hội tụ đều và $g$ khả tích, nên ta có thể lấy tích phân từng số hạng. Chỉ cần chứng tỏ rằng $\int_N^\infty \cos(2\pi n x) \, g(x) \, dx \ge 0$ với $n \ge 1$. Lấy tích phân từng phần, tích phân này là $\frac{1}{2\pi n} \int_N^\infty \sin(2\pi nx) \, (-g'(x)) \, dx$. Ở đây $-g'$ dương và giảm. Trong mỗi chu kỳ, nửa chu kỳ mà hàm sin dương đến trước, và ở đó $-g'$ lớn hơn. Vậy mỗi chu kỳ cho một số $\ge 0$.

*Bước 4: cận.* Theo @lem:anzf-bernoulli-fourier, hiệu $B_{2K + 2} - \tilde B_{2K + 2}(x)$ luôn có dấu của $B_{2K + 2}$ hoặc bằng $0$. Vậy cùng với Bước 3
$$ \int_N^\infty \big| B_{2K + 2} - \tilde B_{2K + 2}(x) \big| \, g(x) \, dx \le |B_{2K + 2}| \int_N^\infty g(x) \, dx = |B_{2K + 2}| \, \frac{N^{-\sigma - 2K - 1}}{\sigma + 2K + 1} . $$
Nhân với $\frac{|s (s + 1) \cdots (s + 2K + 1)|}{(2K + 2)!}$ rồi so sánh với $|T_{K + 1}|$, biểu thức này thiếu một thừa số $|s + 2K + 1|$.
:::

::: example ex:anzf-zero-value (Các giá trị không có sai số)
Cho $K = 0$ và $N = 1$. Khi đó $T_1 = \frac{s}{12}$ và
$$ \zeta(s) = \frac{1}{s - 1} + \frac12 + \frac{s (s + 1)}{2} \int_1^\infty \big( \{x\} - \{x\}^2 \big) \, x^{-s - 2} \, dx \qquad (\sigma > -1) , $$ {#eq:anzf-zeta-first}
vì $B_2 - B_2(x) = x - x^2$. Tại $s = 0$, số hạng cuối bằng $0$, và $\zeta(0) = -1 + \frac12 = -\frac12$. Tương tự, $R_1 = 0$ tại $s = -1$, và $\zeta(-1) = -\frac12 + \frac12 - \frac{1}{12}$.
:::

::: example ex:anzf-zeta-hundred (Hàm zeta ở độ cao 100)
Bảng cho sai số thật của tổng hữu hạn tại $s = \frac12 + 100i$ và cận @eq:anzf-em-bound.

| $N$ | $K = 5$: sai số | cận | $K = 10$: sai số | cận |
|---|---|---|---|---|
| $20$ | $0.0135$ | $0.0516$ | $0.00133$ | $0.00325$ |
| $40$ | $2.4 \cdot 10^{-6}$ | $1.8 \cdot 10^{-5}$ | $2.7 \cdot 10^{-10}$ | $1.1 \cdot 10^{-9}$ |

Với $N = 40$ và $K = 10$ ta được $\zeta(\frac12 + 100i) = 2.6926199 - 0.0203860i$, và $|\zeta(\frac12 + 100i)| = 2.692697$ tới sáu chữ số sau dấu chấm. Cận này chứng minh các chữ số đó.
:::

Với $N$ nhỏ, một $K$ lớn hơn làm kết quả kém đi (@fig:anzf-em-error). Tỉ số của $T_{k + 1}$ và $T_k$ vào khoảng $\big( \frac{|s| + 2k}{2\pi N} \big)^2$, nên các số hạng chỉ giảm khi $2\pi N$ lớn hơn $|s| + 2K$. Mục 2.9 dùng điều này để chọn $N$ và $K$.

::: figure fig:anzf-em-error {fig=t3-anzf-em-error width=0.85}
Sai số của tổng hữu hạn cho $\zeta(\frac12 + 100i)$ theo $N$, với $K = 1$ (nét liền), $K = 5$ (nét đứt) và $K = 10$ (chấm chấm). Ở bên phải đường thẳng đứng mảnh $N = 100/2\pi = 15.9$, $K$ lớn hơn cho sai số nhỏ hơn.
:::

Cùng công thức đó cho ta một cận đầu tiên về độ tăng của $\zeta$.

::: corollary cor:anzf-polynomial-growth (Tăng theo đa thức)
Với mọi $a$ thực có các hằng số $A$ và $C$ chỉ phụ thuộc vào $a$ sao cho $|\zeta(s)| \le C |t|^A$ khi $\sigma \ge a$ và $|t| \ge 1$.
:::

::: proof
Với $\sigma \ge 2$ ta có $|\zeta(s)| \le \zeta(2)$. Cho $a \le \sigma \le 2$. Chọn $K \ge 0$ với $a > -2K - 1$, và đặt $N = 1$ trong @eq:anzf-zeta-em. Các số hạng là $\frac{1}{s - 1}$, các đa thức của $s$, và $R_K$. Theo @eq:anzf-em-bound, tất cả đều là $O(|t|^{2K + 2})$.
:::

## Một tổng có độ dài |t|

Bổ đề tiếp theo bỏ hết các số hạng hiệu chỉnh và cần một tổng có khoảng $|t|$ số hạng. Sau đây là các con số tại $s = \frac12 + 100i$, trong đó $A(x)$ là tổng của $n^{-s}$ với $n \le x$ cộng với $\frac{x^{1 - s}}{s - 1}$.

| $x$ | $50$ | $100$ | $400$ | $1600$ |
|---|---|---|---|---|
| $\lvert \zeta(s) - A(x) \rvert$ | $0.0749$ | $0.0507$ | $0.0250$ | $0.0125$ |
| số này nhân với $\sqrt x$ | $0.530$ | $0.507$ | $0.500$ | $0.500$ |

::: lemma lem:anzf-approximation (Hàm zeta qua một tổng có độ dài |t|)
Cho $\sigma_1 > 0$. Với $0 < \sigma \le \sigma_1$, $s \neq 1$, $x \ge 1$ và $|t| \le 2x$,
$$ \zeta(s) = \sum_{n \le x} \frac{1}{n^s} + \frac{x^{1 - s}}{s - 1} + O(x^{-\sigma}) , $$ {#eq:anzf-approximation}
với một hằng số chỉ phụ thuộc vào $\sigma_1$.
:::

::: proof
*Trường hợp đầu.* Cho $x = N$ là một số nguyên, và chỉ giả sử rằng $|t| \le 4N$. Theo @eq:anzf-zeta-em với $K = 0$, sai số là $-\frac12 N^{-s} + R_0$, và theo Bước 1 của chứng minh trước
$$ R_0 = \frac{s}{12} \, N^{-s - 1} - \frac{s (s + 1)}{2} \int_N^\infty \tilde B_2(u) \, u^{-s - 2} \, du . $$
Vì $|s| \le \sigma_1 + 4N$, số hạng thứ nhất là $O(N^{-\sigma})$. Với số hạng thứ hai, @eq:anzf-bernoulli-cos cho $\tilde B_2(u) = \sum_{n \ge 1} \frac{\cos 2\pi nu}{\pi^2 n^2}$. Chuỗi hội tụ đều, nên ta cần một cận cho $I = \int_N^\infty u^{-\sigma - 2} \, e^{i\phi(u)} \, du$ với $\phi(u) = \pm 2\pi n u - t \log u$. Đạo hàm $\phi'(u) = \pm 2\pi n - \frac tu$ không triệt tiêu, vì $2\pi n > 4 \ge \frac{|t|}{u}$. Đặt $h(u) = \frac{u^{-\sigma - 2}}{\phi'(u)} = \frac{u^{-\sigma - 1}}{\pm 2\pi nu - t}$. Hàm này giữ nguyên dấu, và $|h|$ giảm về $0$. Lấy tích phân từng phần $h \cdot \phi' e^{i\phi}$:
$$ |I| = \Big| \int_N^\infty h(u) \, \phi'(u) \, e^{i\phi(u)} \, du \Big| \le |h(N)| + \int_N^\infty |h'(u)| \, du = 2 |h(N)| \le \frac{2 N^{-\sigma - 1}}{2\pi nN - 4N} \le \frac{N^{-\sigma - 2}}{n} , $$
vì $2\pi n - 4 \ge 2n$. Tổng theo $n$ và theo cả hai dấu, với các trọng số $\frac{1}{2\pi^2 n^2}$, là $O(N^{-\sigma - 2})$. Thừa số $\frac{|s (s + 1)|}{2}$ là $O(N^2)$. Vậy $R_0 = O(N^{-\sigma})$.

*Trường hợp tổng quát.* Đặt $N = \lfloor x \rfloor \ge \frac x2$. Khi đó $|t| \le 4N$, và trường hợp đầu áp dụng được tại $N$. Các tổng theo $n \le x$ và $n \le N$ là như nhau. Hiệu của các số hạng $\frac{N^{1 - s}}{s - 1}$ và $\frac{x^{1 - s}}{s - 1}$ là $\int_N^x u^{-s} \, du$, và độ lớn của nó không vượt quá $N^{-\sigma} \le 2^{\sigma_1} x^{-\sigma}$.
:::

::: check chk:anzf-euler-maclaurin
1. Hãy tìm $\zeta(3)$ từ @eq:anzf-zeta-em với $N = 2$ và $K = 1$, và cận cho sai số.
2. Cho $s \to 1$ trong @eq:anzf-zeta-first. Bạn được công thức nào cho hằng số Euler, nếu $\zeta(s) - \frac{1}{s - 1} \to \gamma$?
3. Cho $f$ là một đa thức bậc $3$. Với $m$ nào thì tích phân cuối cùng trong @eq:anzf-euler-maclaurin bằng $0$?
:::
