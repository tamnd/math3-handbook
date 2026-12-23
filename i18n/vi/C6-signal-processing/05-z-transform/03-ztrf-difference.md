---
title: "Phương trình sai phân"
source: content/C6-signal-processing/05-z-transform/03-ztrf-difference.md
source_hash: "5e3b6557"
translator: agent
reviewed_by: ""
---

Lấy $y[n] = x[n] + y[n-1] - \frac14 y[n-2]$ và đưa xung đơn vị vào. Tính tay, bạn được $1, 1, \frac34, \frac12, \frac{5}{16}$. Đây là các số $(n+1)\, 2^{-n}$ của @ex:ztrf-inversion. Làm sao thấy được điều này mà không phải đoán?

## Bộ lọc đệ quy với quá khứ bằng không

Cố định các số $b_0, \dots, b_M$ và $a_1, \dots, a_N$ và xét
$$ y[n] = \sum_{k=0}^{M} b_k\, x[n-k] + \sum_{j=1}^{N} a_j\, y[n-j] \qquad (n \in \mathbb{Z}) . $$ {#eq:ztrf-recursion}
Đây là một [[linear-difference-equation|phương trình sai phân tuyến tính]] có đầu vào (@thm:lmm-difference-equation xét trường hợp $x = 0$). Nó có nhiều nghiệm $y$, như @rem:ltis-many-solutions đã chỉ ra, và một quá khứ bằng không chọn ra một nghiệm trong số đó. Cho $x[n] = 0$ với mọi $n < n_0$. Khi đó có đúng một nghiệm với $y[n] = 0$ với mọi $n < n_0$, vì phương trình cho $y[n_0]$, rồi $y[n_0 + 1]$, và cứ thế tiếp tục. Nghiệm này phụ thuộc tuyến tính vào $x$, và một đầu vào bị dời cho nghiệm bị dời. Vậy hệ thức truy hồi xác định một hệ LTI trên các tín hiệu có quá khứ bằng không, và hệ này nhân quả.

Đáp ứng xung $h$ của nó tăng nhiều nhất theo cấp số nhân. Đặt $L = \max(1, \sum_j |a_j|)$ và cho $m_n$ là giá trị lớn nhất của $|h[k]|$ lấy theo $k \le n$. Với $n > M$ đầu vào đã hết, nên $|h[n]| \le \sum_j |a_j|\, |h[n-j]|$ cho $m_n \le L\, m_{n-1}$. Do đó biến đổi của $h$ hội tụ ít nhất khi $|z| > L$.

::: definition def:ztrf-transfer-function (Hàm truyền)
Cho một hệ LTI có đáp ứng xung $h$ với miền hội tụ khác rỗng. **Hàm truyền** của nó là biến đổi z $H(z) = \sum_n h[n]\, z^{-n}$ của $h$, cùng với miền hội tụ.
:::

::: lean def:ztrf-transfer-function
:::

Với hệ thức truy hồi, đặt $x = \delta$ trong @eq:ztrf-recursion rồi lấy biến đổi. Một phép làm trễ $j$ bước là một thừa số $z^{-j}$, nên
$$ H(z) = \frac{B(z)}{A(z)} , \qquad B(z) = \sum_{k=0}^{M} b_k\, z^{-k} , \qquad A(z) = 1 - \sum_{j=1}^{N} a_j\, z^{-j} . $$ {#eq:ztrf-quotient}
Các hệ số của đầu vào đứng ở tử, và các đầu ra cũ đứng ở mẫu với dấu ngược lại. Trên đường tròn đơn vị đó là @eq:ltis-rational. Bộ lọc đệ quy ở đầu mục này có $H(z) = \frac{1}{1 - 1/z + 1/(4z^2)} = \frac{1}{(1 - 0.5/z)^2}$, và điều này giải thích các số trên.

## Cực điểm và lũy thừa

Cả $A$ và $B$ đều là đa thức theo $w = \frac1z$. Ta nói rằng $H = B/A$ ở dạng tối giản nếu $b_M \ne 0$, nếu $a_N \ne 0$ hoặc $N = 0$, và nếu $A$ và $B$ không có không điểm chung. Hệ số tự do của $A$ là $1$, nên
$$ A(z) = \prod_{i=1}^{\ell} \Big( 1 - \frac{p_i}{z} \Big)^{m_i} , \qquad m_1 + \dots + m_\ell = N , $$ {#eq:ztrf-factored}
với các số $p_i \ne 0$ đôi một khác nhau. Ta luôn gọi một cực điểm theo vị trí $p_i$ của nó trong mặt phẳng của $z$, không theo không điểm $\frac{1}{p_i}$ của $A$ theo biến $w$.

::: theorem thm:ztrf-rational (Đáp ứng xung của các bộ lọc đệ quy) {lean="none: the impulse responses of a recursion as sums of polynomials times powers of the poles need partial fractions for rational functions, which Mathlib does not have in this form"}
Cho $H = B/A$ ở dạng tối giản, với $A$ như trong @eq:ztrf-factored, và cho $h$ là đáp ứng xung của bộ lọc đệ quy @eq:ztrf-recursion với quá khứ bằng không.

(a) Có các đa thức $q_1, \dots, q_\ell$, trong đó $q_i$ có bậc đúng bằng $m_i - 1$, sao cho
$$ h[n] = \sum_{i=1}^{\ell} q_i(n)\, p_i^n \qquad \text{với mọi } n \ge 0 \text{ thỏa mãn } n > M - N . $$ {#eq:ztrf-powers}
Với $0 \le n \le M - N$ có các số $s_n$ với $h[n] = s_n + \sum_i q_i(n)\, p_i^n$, và $s_{M-N} \ne 0$.

(b) Miền hội tụ của $h$ là $|z| > \max_i |p_i|$. Nếu $N = 0$ thì đó là $\mathbb{C} \setminus \{0\}$.

(c) Trong $\mathbb{C} \setminus \{0\}$ các cực điểm của $H$ là các $p_i$, với các cấp $m_i$. Tại $0$, hàm $H$ có một cực điểm cấp $M - N$ nếu $M > N$, một không điểm cấp $N - M$ nếu $M < N$, và một giá trị khác $0$ nếu $M = N$.
:::

::: proof
Với $N = 0$ ta có $h[n] = b_n$, và mọi phần đều suy ra từ đó. Cho $N \ge 1$. Các không điểm của $A$ theo $w$ là các điểm $\frac{1}{p_i}$, với các cấp $m_i$. Theo @cor:laur-partial-fractions
$$ \frac BA = \sum_{n=0}^{M-N} s_n w^n + \sum_{i=1}^{\ell} \sum_{l=1}^{m_i} \frac{A_{il}}{(w - 1/p_i)^l} , \qquad A_{i m_i} \ne 0 . $$
Tổng thứ nhất là thương trong phép chia $B$ cho $A$. Nó có bậc $M - N$, và bằng $0$ nếu $M < N$. Với $|w| < \min_i \frac{1}{|p_i|}$ ta khai triển từng phân thức. Vì $w - \frac{1}{p} = -\frac1p (1 - pw)$ nên
$$ \frac{1}{(w - 1/p)^l} = \frac{(-p)^l}{(1 - pw)^l} = (-p)^l \sum_{n \ge 0} \binom{n + l - 1}{l - 1}\, p^n w^n . $$
Hệ số nhị thức là một đa thức theo $n$ có bậc $l - 1$. Vậy các số hạng ứng với cực điểm $p_i$ cộng lại thành $\sum_n q_i(n) p_i^n w^n$. Bậc của $q_i$ là $m_i - 1$, vì chỉ số hạng có $l = m_i$ đạt tới bậc này, và thừa số $A_{i m_i}$ của nó khác $0$. Biến đổi của $h$ là chuỗi lũy thừa $\sum_{n \ge 0} h[n] w^n$, và nó bằng $B/A$ gần $w = 0$. Các hệ số của nó là duy nhất, và điều này cho (a).

(b) Khai triển trên cho thấy chuỗi hội tụ khi $|w| < \min_i \frac{1}{|p_i|}$. Một miền lớn hơn sẽ chứa một điểm $p_i$, và $H$ sẽ chỉnh hình ở đó. Nhưng $B(p_i) \ne 0 = A(p_i)$, nên $H$ không bị chặn gần $p_i$.

(c) Các cấp tại các $p_i$ suy ra từ @eq:ztrf-factored và $B(p_i) \ne 0$. Khi $z \to 0$, tức là $|w| \to \infty$, thương $B/A$ có dáng điệu của $-\frac{b_M}{a_N} w^{M-N}$, với một thừa số khác $0$.
:::

Vậy mỗi cực điểm cho một kiểu chuyển động. Một cực điểm $0 < p < 1$ cho một sự tắt dần, và một cặp cực điểm đơn $re^{\pm i\theta}$ của một bộ lọc đệ quy thực cho $r^n$ nhân với một âm có tần số $\theta$. Một cực điểm tại $0$ chỉ làm thay đổi $M - N + 1$ mẫu đầu tiên.

::: example ex:ztrf-double-pole (Một cực điểm kép và hai mẫu ngoại lệ)
Cho $y[n] = x[n] + x[n-3] + y[n-1] - \frac14 y[n-2]$. Ở đây $M = 3$ và $N = 2$. Với $g[n] = (n+1) 2^{-n}$ khi $n \ge 0$, ta được $h[n] = g[n] + g[n-3]$. Với $n \ge 3$ đó là $\frac{n+1}{2^n} + \frac{8(n-2)}{2^n} = \frac{9n - 15}{2^n}$, một đa thức bậc $1$ nhân với $0.5^n$. Định lý nói rằng công thức này đã đúng ngay khi $n > M - N = 1$. Tại $n = 2$ nó cho $\frac34 = g[2]$. Tại $n = 0$ và $n = 1$ nó cho $-15$ và $-3$, nhưng các mẫu là $1$ và $1$. Vậy $s_0 = 16$ và $s_1 = 4$, và phép chia $1 + w^3$ cho $1 - w + \frac14 w^2$ có thương $16 + 4w$.
:::

::: example ex:ztrf-fibonacci (Các số Fibonacci)
Bộ lọc đệ quy $y[n] = x[n] + y[n-1] + y[n-2]$ trả lời xung đơn vị bằng $1, 1, 2, 3, 5, 8, \dots$, các số Fibonacci. Hàm truyền của nó là $H(z) = \frac{1}{1 - 1/z - 1/z^2}$. Các cực điểm là các nghiệm của $z^2 - z - 1$, đó là $\varphi = \frac{1 + \sqrt5}{2} = 1.618$ và $\psi = \frac{1 - \sqrt5}{2} = -0.618$. Theo định lý, $h[n] = c\, \varphi^n + d\, \psi^n$ với $n \ge 0$, và $h[0] = h[1] = 1$ cho $h[n] = \frac{1}{\sqrt5} (\varphi^{n+1} - \psi^{n+1})$. Miền hội tụ là $|z| > 1.618$, và nó không chứa đường tròn đơn vị. Bộ lọc không ổn định: một cú gõ tại thời điểm $0$ cho đầu ra $h[50] = 20\,365\,011\,074$.
:::

::: check chk:ztrf-difference
1. Tìm hàm truyền của $y[n] = 2x[n] - x[n-1] + 0.9\, y[n-1]$, cực điểm và không điểm của nó.
2. Tìm $h[n]$ cho $H(z) = \frac{1}{(1 - 1/z)(1 - 0.5/z)}$ với miền hội tụ $|z| > 1$. Tính bốn mẫu đầu tiên theo hai cách.
3. Một bộ lọc đệ quy nhân quả có $H(z) = \frac{1}{1 + 0.81/z^2}$. Các cực điểm của nó là gì? Dãy dấu của $h$ lặp lại với chu kỳ nào?
:::
