---
title: Lời giải
source: content/N6-measure/04-measurable-functions/solutions.md
source_hash: "702631ef"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mfn-measurable
1. Tập $\{f > \frac12\} = \{1\}$ không thuộc σ-đại số, nên $f$ không đo được. Các tập $\{g > t\}$ là $X$, $\{3, 4\}$ hoặc $\emptyset$, nên $g$ đo được. Tập $\{h > 1.5\} = \{2, 3, 4\}$ không thuộc σ-đại số, nên $h$ không đo được.
2. $\{x^2 > t\}$ là $\mathbb{R}$ với $t < 0$, là $\mathbb{R} \setminus \{0\}$ với $t = 0$, và là $(-\infty, -\sqrt t) \cup (\sqrt t, \infty)$ với $t > 0$. Mỗi tập đều mở, nên là tập Borel.
3. Không, vì $\{\mathbf{1}_E > \frac12\} = E$. Nhưng $\mathbf{1}_E - \mathbf{1}_E = 0$ đo được Borel. Một tổng có thể đo được khi các số hạng của nó không đo được.
:::

::: answer chk:mfn-operations
1. Với $x > 0$, $\sup_n n x = \infty$ và $\inf_n n x = x$. Với $x = 0$ cả hai đều bằng $0$. Với $x < 0$, $\sup_n n x = x$ và $\inf_n n x = -\infty$.
2. Nếu $f(x) \ge 0$ thì $\frac12(|f(x)| + f(x)) = f(x)$, còn nếu $f(x) < 0$ thì nó bằng $0$. Vậy $f^+ = \frac12(|f| + f)$, đo được theo @thm:mfn-operations.
3. Có. Hàm phần nguyên tăng, nên nó đo được Borel theo @prop:mfn-continuous-borel, và @prop:mfn-composition áp dụng được.
:::

::: answer chk:mfn-simple
1. $\varphi = 3 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{[1, 2]} - \mathbf{1}_{(2, 4]} + 0 \cdot \mathbf{1}_{(-\infty, 0) \cup (4, \infty)}$.
2. $\varphi_1$ bằng $0$ trên $[0, \frac12)$, bằng $\frac12$ trên $[\frac12, 1)$ và bằng $1$ trên $[1, 3]$. $\varphi_2$ bằng $\frac{k}{4}$ trên $[\frac{k}{4}, \frac{k + 1}{4})$ với $k = 0, \dots, 7$ và bằng $2$ trên $[2, 3]$.
3. Chương 5 định nghĩa tích phân của $f$ là giới hạn của các tích phân của các $\varphi_n$. Vì $\varphi_n$ tăng và luôn nằm dưới $f$, giới hạn này không thể vượt quá. Hội tụ từng điểm tự nó là không đủ: $n \mathbf{1}_{(0, 1/n)} \to 0$ tại mỗi điểm, nhưng mỗi hàm này đều có diện tích $1$.
:::

::: answer chk:mfn-ae
1. $f \ne g$ đúng trên $(\mathbb{Q} \setminus [0, 1]) \cup \{\sqrt 2\}$, một tập đếm được. Vậy $f = g$ Lebesgue hầu khắp nơi. Nhưng $f(\sqrt 2) = 0 \ne 2 = g(\sqrt 2)$, và $\delta_{\sqrt 2}(\{\sqrt 2\}) = 1$, nên chúng không bằng nhau $\delta_{\sqrt 2}$-hầu khắp nơi.
2. Hằng số $0$. Ta có $x^n \to 0$ với $x < 1$, và ngoại lệ $\{1\}$ là một tập không.
:::

::: answer chk:mfn-egorov
1. Ta cần $0.95^N < 0.01$, tức là $N > \ln 100 / \ln(1/0.95) \approx 89.8$. Vậy $N = 90$: $0.95^{90} \approx 0.0099$, trong khi $0.95^{89} \approx 0.0104$.
2. $f_n(0) = 0$, và với $x > 0$ ta có $f_n(x) = 0$ khi $n \ge 1/x$. Ngoài $E = [0, \delta)$ ta có $f_n = 0$ với mọi $n \ge 1/\delta$, nên sự hội tụ ở đó là đều, và $m(E) = \delta$.
:::

::: answer chk:mfn-lusin
1. Đặt $F = \mathbb{R} \setminus \big((-0.002, 0.002) \cup (0.998, 1.002)\big)$, với $m(\mathbb{R} \setminus F) = 0.008$. Trên $F$, $f$ bằng $1$ trên $[0.002, 0.998]$ và bằng $0$ trên phần còn lại, và hai mảnh đóng này cách xa nhau, nên $f$ liên tục trên $F$. Cho $g$ bằng $0$ ngoài $(-0.002, 1.002)$, bằng $1$ trên $[0.002, 0.998]$, và tuyến tính trên hai khe hở.
2. Không. Một tập đóng $F$ với $m(\mathbb{R} \setminus F) = 0$ có phần bù là một tập mở có độ đo không, và tập mở có độ đo không duy nhất là $\emptyset$. Vậy $F = \mathbb{R}$, và $f$ sẽ liên tục. Nhưng $\mathbf{1}_{[0, \infty)}$ nhảy tại $0$.
:::

::: answer chk:mfn-image
1. $T_*m([0, 1]) = m([0, \frac12]) = \frac12$ và $T_*m([1, 2]) = m([\frac12, 1]) = \frac12$.
2. $T(0) = T(1) = 0$, nên $T_*\mu = 2 \delta_0$.
3. $\lambda_f(t) = 4$ với $0 \le t < 1$, $\lambda_f(t) = 3$ với $1 \le t < 2$, và $\lambda_f(t) = 0$ với $t \ge 2$. Giá trị $f(1) = 3$ chỉ đạt được tại một điểm.
:::

::: answer chk:mfn-link-p1
1. $\mu_X = T_*m$ với $T(x) = 2x$ trên $[0, 1]$, và $\mu_X([0, 1]) = m([0, \frac12]) = \frac12$.
2. $\mu_X = \frac12 \delta_{-1} + \frac12 \delta_1$, và luật của $X^2$ là ảnh của nó qua $x \mapsto x^2$, tức là $\delta_1$.
:::

## Bài tập

::: solution exr:mfn-three-values
1. $\{f > t\}$ là $\mathbb{R}$ với $t < -1$, là $\mathbb{R} \setminus [1, 2)$ với $-1 \le t < 0$, là $[0, 1)$ với $0 \le t < 2$, và là $\emptyset$ với $t \ge 2$.
2. Đặt $A = [0, 1)$, $B = [1, 2)$ và $C = \mathbb{R} \setminus [0, 2)$. Mỗi $f^{-1}(B')$ là hợp của những tập trong số $A$, $B$, $C$ có giá trị nằm trong $B'$. Vậy có $8$ tập: $\emptyset$, $A$, $B$, $C$, $A \cup B$, $A \cup C$, $B \cup C$ và $\mathbb{R}$.
:::

::: solution exr:mfn-cantor-indicator
$C$ đóng, nên nó là một tập Borel, và $\{\mathbf{1}_C > t\}$ là $\mathbb{R}$, $C$ hoặc $\emptyset$. Vì $m(C) = 0$, $\mathbf{1}_C = 0$ hầu khắp nơi. Hàm bằng $0$ gần mỗi điểm của tập mở $\mathbb{R} \setminus C$, nên nó liên tục ở đó. Một tập có độ đo $0$ không chứa khoảng nào, nên mỗi lân cận của một điểm của $C$ đều giao $\mathbb{R} \setminus C$, và $\mathbf{1}_C$ không liên tục tại các điểm của $C$. Tập các điểm liên tục là $\mathbb{R} \setminus C$.
:::

::: solution exr:mfn-standard-form
Hàm bằng $1$ trên $[0, 1)$, bằng $0$ trên $[1, 2)$, bằng $2$ tại $2$, bằng $3$ trên $(2, 3]$, bằng $2$ trên $(3, 4]$, và bằng $0$ ở những chỗ khác. Vậy
$$ \varphi = 0 \cdot \mathbf{1}_{(-\infty, 0) \cup [1, 2) \cup (4, \infty)} + 1 \cdot \mathbf{1}_{[0, 1)} + 2 \cdot \mathbf{1}_{\{2\} \cup (3, 4]} + 3 \cdot \mathbf{1}_{(2, 3]} . $$
:::

::: solution exr:mfn-rational-test
1. $f(x) > t$ đúng khi $f(x) > q$ với một số hữu tỉ $q > t$ nào đó. Vậy $\{f > t\} = \bigcup_{q > t} \{f > q\}$, một hợp đếm được, và @prop:mfn-test-sets áp dụng được.
2. $\{f > t\} = \bigcup_{n \ge 1} \{f \ge t + \frac1n\}$.
:::

::: solution exr:mfn-abs-not-enough
$|f| = f^2 = 1$ là hằng số, nên nó đo được Borel. Nhưng $\{f > 0\} = A$ không đo được Lebesgue, nên $f$ cũng không.
:::

::: solution exr:mfn-convergence-set
1. Đặt $g = \limsup_n f_n$ và $h = \liminf_n f_n$, đo được theo @thm:mfn-limits. Giới hạn tồn tại trong $\mathbb{R}$ đúng khi $g = h$ và giá trị chung hữu hạn. Vậy tập đó là $\{h > -\infty\} \cap \{g < \infty\} \cap \{g \le h\}$. Ở đây $\{g \le h\}$ là phần bù của $\{h < g\} = \bigcup_{q \in \mathbb{Q}} (\{h < q\} \cap \{q < g\})$, nên cả ba tập đều đo được.
2. Một dãy số thực hội tụ đúng khi nó là một dãy Cauchy: với mỗi $k$ có một $N$ với $|f_m(x) - f_n(x)| \le \frac1k$ với mọi $m, n \ge N$. Đó chính là công thức. Mỗi tập $\{|f_m - f_n| \le \frac1k\}$ đo được theo @thm:mfn-operations, và công thức chỉ dùng đếm được phép hợp và phép giao.
:::

::: solution exr:mfn-exp-image
$T^{-1}([1, t]) = [0, \ln t]$, nên $T_*m([1, t]) = \ln t$. Khi đó $T_*m([a, b]) = \ln b - \ln a = \int_a^b \frac{dy}{y}$, và $h(y) = 1/y$ trên $[1, e]$.
:::

::: solution exr:mfn-distribution-jumps
Với $n > 1/t$, các tập $\{|f| > t - \frac1n\}$ giảm về $\{|f| \ge t\}$. Độ đo hữu hạn, nên tính liên tục từ trên (@thm:salg-continuity) cho $\lambda_f(t - \frac1n) \to \mu\{|f| \ge t\}$. Vì $\lambda_f$ giảm, giới hạn này là $\lambda_f(t-)$. Vậy $\lambda_f(t-) - \lambda_f(t) = \mu\{|f| \ge t\} - \mu\{|f| > t\} = \mu\{|f| = t\}$. Các tập $\{|f| = t\}$ rời nhau, nên với mỗi $k$ có nhiều nhất $k \mu(X)$ tập trong số chúng có độ đo lớn hơn $\frac1k$. Các bước nhảy tạo thành một hợp đếm được của các tập hữu hạn.
:::

::: solution exr:mfn-egorov-sharp
1. Cho $Z$ là một tập không. Với mỗi $\delta > 0$, khoảng $(1 - \delta, 1)$ có độ đo dương, nên nó có một điểm nằm ngoài $Z$. Vậy có các điểm $x_j \notin Z$ với $x_j < 1$ và $x_j \to 1$. Tại các điểm này giới hạn bằng $0$ và $\sup_j x_j^n = 1$ với mỗi $n$. Vậy $\sup_{[0, 1] \setminus Z} |x^n - \mathbf{1}_{\{1\}}(x)| = 1$ với mỗi $n$, và sự hội tụ không đều.
2. Với mỗi $x$, $f_n(x) = 0$ khi $n > x$. Nếu $f_n \to 0$ đều trên $E$ thì $f_n = 0$ trên $E$ với một $n$ nào đó, nên $E \cap [n, \infty) = \emptyset$ và $m(\mathbb{R} \setminus E) \ge m([n, \infty)) = \infty$.
:::

::: solution exr:mfn-staircase-compute
1. `CheckStaircase` trong `examples/N6/simple` chạy cả hai phép kiểm tra tại các điểm lưới và không báo lỗi nào với $n \le 12$.
2. Ở những chỗ $f < n$ ta có $f - \varphi_n < 2^{-n}$, theo cách chọn $\varphi_n$. Ở những chỗ $f \ge n$ ta có $\varphi_n = n$, và $f - n > 2^{-n}$ đúng khi $1/x > n + 2^{-n}$. Vậy tập đó là $(0, 1/(n + 2^{-n}))$, có độ đo $1/(n + 2^{-n})$. Giá trị này là $0.44444$ với $n = 2$, $0.24615$ với $n = 4$ và $0.12494$ với $n = 8$. Phép thử `TestStaircaseUniform` tìm được các giá trị này trên $10^5$ trung điểm với sai số không quá $10^{-3}$.
:::

::: solution exr:mfn-lean
Bình phương của ánh xạ đồng nhất đo được, hàm sin liên tục nên đo được, và tổng của các hàm đo được là đo được. Tactic `fun_prop` tìm ra cùng chứng minh đó.

```lean
import Mathlib

open MeasureTheory

theorem measurable_sq_add_sin : Measurable (fun x : ℝ => x ^ 2 + Real.sin x) :=
  (measurable_id.pow_const 2).add Real.measurable_sin

theorem measurable_sq_add_sin' : Measurable (fun x : ℝ => x ^ 2 + Real.sin x) := by
  fun_prop
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:mfn-composition-lebesgue
$A \subseteq C$ có độ đo ngoài $0$, nên $A$ đo được Lebesgue và $\mathbf{1}_A$ cũng vậy. Ánh xạ $\varphi$ liên tục và tăng ngặt từ $[0, 1]$ lên $[0, 2]$, nên nghịch đảo $\psi$ của nó liên tục. Bây giờ $\mathbf{1}_A(\psi(y)) = 1$ đúng khi $\psi(y) \in A$, tức là $y \in \varphi(A) = W$. Vậy $\mathbf{1}_A \circ \psi = \mathbf{1}_W$, và $\{\mathbf{1}_W > \frac12\} = W$ không đo được.
:::

::: solution exr:mfn-incomplete-limit
Cho $A$ là tập của @exr:omeas-non-borel: một tập con của tập Cantor $C$ không phải tập Borel. Đặt $f_n = 0$ và $f = \mathbf{1}_A$. Khi đó $f_n \to f$ ngoài tập không Borel $C$, nên hầu khắp nơi, và $f$ không đo được Borel vì $\{f > \frac12\} = A$.
:::

::: solution exr:mfn-lusin-converse
Với mỗi $k$ lấy một tập đóng $F_k$ với $m(\mathbb{R} \setminus F_k) < \frac1k$ mà trên đó $f$ liên tục. Cố định $t$. Tập $\{f > t\} \cap F_k$ mở trong $F_k$, nên nó là $U_k \cap F_k$ với một tập mở $U_k$, là một tập Borel. Đặt $Z = \bigcap_k (\mathbb{R} \setminus F_k)$, một tập không. Khi đó
$$ \{f > t\} = \bigcup_k (U_k \cap F_k) \cup (\{f > t\} \cap Z) . $$
Tập cuối nằm trong tập không $Z$, nên nó đo được Lebesgue, vì độ đo Lebesgue đầy đủ.
:::

::: solution exr:mfn-egoroff-1911
Độ đo Lebesgue trên $[a, b]$ hữu hạn, nên @thm:mfn-egorov cho một tập đo được $E \subseteq [a, b]$ với $m([a, b] \setminus E) < \frac{\varepsilon}{2}$ mà trên đó $f_n \to f$ đều. Theo khẳng định 4 của @thm:omeas-regularity có một tập đóng $F \subseteq E$ với $m(E \setminus F) < \frac{\varepsilon}{2}$. Sự hội tụ đều trên $E$ thì đều trên $F$, và $m([a, b] \setminus F) < \varepsilon$.
:::

::: solution exr:mfn-lusin-1912
1. Đặt $g_n(x) = d(x, \mathbb{R} \setminus U_n) / \big(d(x, \mathbb{R} \setminus U_n) + d(x, F_n)\big)$. Hàm này liên tục, bằng $1$ trên $F_n$ và bằng $0$ ngoài $U_n$, nên $g_n \ne \mathbf{1}_A$ chỉ trên $E_n = U_n \setminus F_n$. Một điểm nằm trong vô hạn tập $E_n$ thì nằm trong $\bigcup_{n \ge K} E_n$ với mỗi $K$, một tập có độ đo nhỏ hơn $2^{1 - K}$. Vậy hầu hết mọi điểm chỉ nằm trong hữu hạn tập $E_n$, và ở đó $g_n = \mathbf{1}_A$ với mọi $n$ đủ lớn.
2. Theo phần 1 và tính tuyến tính, mỗi hàm đơn giản $\psi$ là một giới hạn hầu khắp nơi của các hàm liên tục. Theo @thm:mfn-egorov, khi đó có một hàm liên tục $h$ với $m\{|h - \psi| \ge \eta\} < \eta$ với mọi $\eta > 0$. Lấy các hàm đơn giản $\psi_k \to f$ tại mỗi điểm (@thm:mfn-simple-approx cho $f^+$ và $f^-$), và các hàm liên tục $h_k$ với $m\{|h_k - \psi_k| \ge 2^{-k}\} < 2^{-k}$. Như trong phần 1, hầu hết mọi điểm chỉ nằm trong hữu hạn tập trong số các tập này, nên $h_k - \psi_k \to 0$ và $h_k \to f$ hầu khắp nơi.
3. Theo @exr:mfn-egoroff-1911 có một tập đóng $F \subseteq [0, 1]$ với $m([0, 1] \setminus F) < \varepsilon$ mà trên đó $h_k \to f$ đều. Giới hạn đều của các hàm liên tục là liên tục, nên $f$ liên tục trên $F$.
:::
