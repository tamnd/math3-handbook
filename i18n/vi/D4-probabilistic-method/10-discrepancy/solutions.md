---
title: "Lời giải"
source: content/D4-probabilistic-method/10-discrepancy/solutions.md
source_hash: "b55d1b91"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsc-opening
1. Tập $S_1$ có 3 điểm, nên $\chi(S_1)$ lẻ và độ lệch ít nhất là 1. Phép tô màu $\chi = (1, -1, 1, -1, -1)$ cho $\chi(S_1) = 1$, $\chi(S_2) = -1$ và $\chi(S_3) = 0$. Vậy $\operatorname{disc}(\mathcal{S}) = 1$.
2. Cận là $\sqrt{200 \ln 200} = 32.55$ chính xác đến hai chữ số thập phân. Một tập gồm 100 điểm có thể có tổng 100, nên định lý giảm tổng lớn nhất có thể xuống dưới một phần ba.
3. Nó dùng $\lvert S \rvert \le n$ để thay $\exp(-2 s^2/(4 \lvert S \rvert))$ bằng $\exp(-s^2/(2n))$, một cận chung cho mọi tập. Nếu mọi tập có không quá $s$ điểm, cùng chứng minh đó cho $\sqrt{2 s \ln(2m)}$ (@exr:dsc-random-small-sets).
:::

::: answer chk:dsc-hadamard
1. Các hàng của $H_4$ là $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ và $(1, -1, -1, 1)$. Vậy $S_1 = \{1, 2, 3, 4\}$, $S_2 = \{1, 3\}$, $S_3 = \{1, 2\}$ và $S_4 = \{1, 4\}$.
2. Ở bước $H^{\mathsf T} \mathbf{1} = n e_1$. Cột đầu tiên là $\mathbf{1}$, nên tổng của nó là $n$, và mọi cột khác trực giao với cột đầu tiên, nên tổng của nó là 0. Điều này cho $(H x) \cdot \mathbf{1} = n x_1$ trong @eq:dsc-hadamard-sum.
3. $(3/4)^{100} \approx 3.2 \cdot 10^{-13}$. Vậy mọi hệ ngẫu nhiên gồm 100 tập trên 100 điểm, trừ một tỉ lệ nhỏ hơn $3.2 \cdot 10^{-13}$, có độ lệch lớn hơn $10/8$, tức là ít nhất 2.
:::

::: answer chk:dsc-partial
1. $y = (0, 1, -1, 0)$. Nó có 2 điểm được tô màu, là các điểm mà $\chi_1$ và $\chi_2$ khác nhau, và $y(\{1, 2, 3\}) = 0$.
2. Với $\Delta = 5/2$, @eq:dsc-box cho $B_1 = \lfloor 4/5 + 1/2 \rfloor = 1$ và $B_2 = \lfloor -3/5 + 1/2 \rfloor = -1$, nên hộp là $(1, -1)$. Tô các điểm 1, 2, 3, 4 và 5 bằng $+1$ và các điểm từ 6 đến 10 bằng $-1$. Khi đó $\chi(S_1) = 5 - 1 = 4$ và $\chi(S_2) = 2 - 5 = -3$.
3. Cận là $4 \sqrt{100 \ln 20} = 69.2$, và @thm:dsc-random cho $\sqrt{200 \ln 2000} = 39.0$. Ở đây cận ngẫu nhiên tốt hơn. Cận của phép tô màu một phần chỉ thắng ở cỡ tăng trưởng, với $n$ lớn và $m/n$ cố định, và nó chỉ tô màu một phần các điểm.
:::

::: answer chk:dsc-spencer
1. Vòng $j$ có cùng $m$ tập, cắt xuống còn phần trong $P_j$, và $n_j \le n \le m$ điểm.
2. Sau 10 vòng còn lại không quá $0.9^{10} \cdot 1000 = 348.7$ điểm, tức là không quá 348. Vì $0.9^{66} \cdot 1000 = 0.955 < 1$, không còn điểm nào trước vòng 66, và chứng minh dừng sau không quá 66 vòng.
3. $120 + 78 \sqrt{\ln 100} = 287.4$. Cận của @thm:dsc-random là $\sqrt{2 \ln(2 \cdot 10^8)} = 6.18$, nhỏ hơn nhiều. Cận của Spencer có cỡ tốt hơn, nhưng các hằng số của nó lớn (@pit:dsc-constants).
:::

::: answer chk:dsc-beck-fiala
1. Với $t = 1$, phép đếm cho $2a \le p$, nên $a \le p/2 < p$ vì $p \ge 1$. Định lý nói rằng $\operatorname{disc}(\mathcal{S}) \le 1$. Mỗi điểm nằm trong không quá một tập, nên các tập rời nhau. Tô các điểm của mỗi tập xen kẽ, $+1, -1, +1, \dots$; khi đó mỗi tổng là 0 hoặc 1.
2. Một tập như vậy không hoạt động lúc đầu, và khi đó $x(S) = 0$. Chứng minh cho $\lvert \chi(S) \rvert < 2t$, tức là không quá $2t - 1$. Tập có không quá $t$ điểm, nên $\lvert \chi(S) \rvert \le \lvert S \rvert \le t$, một cận tốt hơn với $t \ge 2$.
3. Tổng của 3 số lẻ là số lẻ, và $\lvert \chi(S) \rvert \le 3$. Vậy giá trị là 1 hoặc 3. Cận $2t - 1 = 7$ của chứng minh không thêm được gì ở đây.
:::

::: answer chk:dsc-hereditary
1. Hạn chế lên $J$ là hệ gồm một tập $J$. Độ lệch của nó là 0 với $\lvert J \rvert$ chẵn và 1 với $\lvert J \rvert$ lẻ. Một tập $J$ gồm một điểm cho 1, nên $\operatorname{herdisc}(\mathcal{S}) = 1$.
2. Ở đây $H = 1$. Các phần tử $1/2$ là các bội lẻ của $2^{-1}$, nên $J = \{1, 2\}$. Hạn chế là hệ gồm một tập $\{1, 2\}$, và $z = (1, -1, 0)$ cho $z(S_1 \cap J) = 0$. Khi đó $w' = w + z/2 = (1, 0, 0)$. Trường hợp $k = 0$ giữ $x_1 = 1$ và tô màu $\{2, 3\}$ với độ lệch không quá 1, chẳng hạn $x = (1, 1, -1)$. Khi đó $x(S_1) - w(S_1) = 1 - 1 = 0$, nên $E(x, w) = 0 \le 3/2$.
3. Bốn tập gồm một điểm; $\{1, 2\}$, $\{2, 3\}$, $\{3, 4\}$, $\{1, 3\}$, $\{2, 4\}$, $\{1, 4\}$; $\{1, 2, 3\}$, $\{2, 3, 4\}$; và $\{1, 2, 3, 4\}$. Tổng cộng là $4 + 6 + 2 + 1 = 13$.
:::

::: answer chk:dsc-algorithms
1. Với $c = 4 \sqrt{\ln 16}$ ta có $c^2/16 = \ln 16$, nên $n \exp(-c^2/16) = n/16$, với dấu bằng. Và $c = 4 \sqrt{2.7726} = 6.66$.
2. Tại điểm đó, tọa độ $x_1$ đã đóng băng và tập là chặt. Các vectơ $(1, 0)$ và $(1, 1)$ sinh ra $\mathbb{R}^2$, nên không còn hướng nào cho một bước. Điểm $(1, -1/2)$ là một đỉnh của đa diện.
3. Bước $\tau u$ trực giao với vectơ $v_i$ gồm các số không và một của mỗi tập chặt. Vậy $x(S_i) = x \cdot v_i$ không đổi.
:::

## Bài tập

::: solution exr:dsc-subsets-four
Cho một phép tô màu của $[n]$ có $p$ điểm mang $+1$ và $n - p$ điểm mang $-1$. Tập các điểm mang $+1$ có tổng $p$, và tập các điểm mang $-1$ có tổng $-(n - p)$. Vậy độ lệch ít nhất là $\max(p, n - p) \ge \lceil n/2 \rceil$. Với $p = \lceil n/2 \rceil$, mỗi tổng nằm giữa $-(n - p)$ và $p$, nên mỗi $\lvert \chi(S) \rvert \le \lceil n/2 \rceil$. Vậy độ lệch là $\lceil n/2 \rceil$, và với $n = 4$ nó bằng 2.
:::

::: solution exr:dsc-set-sums
Các tổng là $\chi(S_1) = 1 - 1 - 1 = -1$, $\chi(S_2) = -1 + 1 - 1 = -1$, $\chi(S_3) = 1 + 1 + 1 = 3$ và $\chi(S_4) = -1 + 1 - 1 = -1$. Vậy $\operatorname{disc}(\mathcal{S}, \chi) = 3$. Phép tô màu $(1, 1, -1, -1, 1, -1)$ cho các tổng $1, -1, 1, -1$, nên nó có độ lệch 1. Mỗi tập có 3 điểm, nên mỗi tổng là số lẻ và không bao giờ bằng 0.
:::

::: solution exr:dsc-sylvester-four
$H_4$ có các hàng $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$ và $(1, -1, -1, 1)$. Mỗi cột có 4 phần tử $\pm 1$, nên bình phương độ dài của nó là 4, và hai cột khác nhau trùng nhau ở đúng 2 vị trí, nên tích vô hướng của chúng bằng 0. Do đó $H_4^{\mathsf T} H_4 = 4 I$.

Các tập là $S_1 = \{1, 2, 3, 4\}$, $S_2 = \{1, 3\}$, $S_3 = \{1, 2\}$ và $S_4 = \{1, 4\}$. Mỗi tập có một số chẵn điểm, nên mỗi tổng là số chẵn. Để có tổng 0 trên $S_2$, $S_3$ và $S_4$ thì cần $x_3 = x_2 = x_4 = -x_1$, và khi đó $\chi(S_1) = -2 x_1 \ne 0$. Vậy độ lệch ít nhất là 2. Phép tô màu $(1, -1, -1, -1)$ cho các tổng $-2, 0, 0, 0$, nên độ lệch là 2. Định lý cho cận $\sqrt{4}/2 = 1$.
:::

::: solution exr:dsc-progression-count
Trong $[5]$ có 5 tập gồm một điểm. Với công sai 1 có $4 + 3 + 2 + 1 = 10$ cấp số cộng gồm từ 2 đến 5 điểm. Với công sai 2 có $\{1, 3\}$, $\{2, 4\}$, $\{3, 5\}$ và $\{1, 3, 5\}$. Với công sai 3 có $\{1, 4\}$ và $\{2, 5\}$, và với công sai 4 có $\{1, 5\}$. Tổng cộng là $5 + 10 + 4 + 2 + 1 = 22$. Một tập $\{a, b\}$ với $a < b$ là cấp số cộng có điểm đầu $a$, công sai $b - a$ và 2 điểm. Vậy mỗi tập trong số $n(n - 1)/2$ tập gồm hai điểm thuộc $\mathcal{P}_n$.
:::

::: solution exr:dsc-binary-numbers
$h(0.1) = 0.1 \log_2 10 + 0.9 \log_2 (10/9) = 0.469$ và $h(0.2) = 0.2 \log_2 5 + 0.8 \log_2 (5/4) = 0.722$, chính xác đến ba chữ số thập phân. Bất đẳng thức $0.6 n - 1 > 0.469 n$ là $0.131 n > 1$, nên $n > 7.63$, và $n$ nhỏ nhất là 8. Hình cầu bán kính 2 trong $\{-1, 1\}^{20}$ có $\binom{20}{0} + \binom{20}{1} + \binom{20}{2} = 1 + 20 + 190 = 211$ điểm. Cận là $2^{20 h(0.1)} = 2^{9.38} \approx 666$, khoảng ba lần số đếm được.
:::

::: solution exr:dsc-random-small-sets
Đi theo chứng minh của @thm:dsc-random với $t = \sqrt{2 s \ln(2m)}$. Với một tập khác rỗng $S$, bất đẳng thức Hoeffding cho $\mathbb{P}(\chi(S) \ge \sigma) \le \exp(-\sigma^2/(2 \lvert S \rvert)) \le \exp(-\sigma^2/(2s))$ với $\sigma > 0$. Bước dùng số nguyên với $\sigma = \lfloor t \rfloor + 1 > t$ cho $\mathbb{P}(\lvert \chi(S) \rvert > t) < 2 e^{-t^2/(2s)} = 1/m$. Cận hợp trên $m$ tập kết thúc chứng minh.

Với $m = 10^6$ và $s = 100$, cận là $\sqrt{200 \ln(2 \cdot 10^6)} = 53.9$. Với các tập có kích thước bất kỳ trên $n = 10^6$ điểm, @thm:dsc-random cho $\sqrt{2 \cdot 10^6 \ln(2 \cdot 10^6)} = 5387$, lớn gấp một trăm lần.
:::

::: solution exr:dsc-binomial-lower
Đặt $p_i = \binom{n}{i} \alpha^i (1 - \alpha)^{n - i}$ với $0 \le i \le n$. Các số này dương và tổng của chúng là $(\alpha + 1 - \alpha)^n = 1$. Với $i < n$,
$$ \frac{p_{i+1}}{p_i} = \frac{(n - i) \alpha}{(i + 1)(1 - \alpha)} , $$
và tỉ số này ít nhất bằng 1 đúng khi $i \le n \alpha - (1 - \alpha) = k - 1 + \alpha$. Vậy $p_{i+1} \ge p_i$ với $i \le k - 1$, và $p_{i+1} < p_i$ với $i \ge k$. Do đó $p_k$ là số lớn nhất trong $n + 1$ số, và $p_k \ge 1/(n + 1)$. Vì $\alpha^k (1 - \alpha)^{n - k} = 2^{n (\alpha \log_2 \alpha + (1 - \alpha) \log_2 (1 - \alpha))} = 2^{-h(\alpha) n}$, ta được $\binom{n}{k} \ge 2^{h(\alpha) n}/(n + 1)$.

Vậy với $\alpha \le 1/2$, cận của @prop:dsc-binomial-sum đúng sai khác một thừa số $n + 1$. Không số nào nhỏ hơn $h(\alpha)$ có thể thay cho $h(\alpha)$ trong số mũ.
:::

::: solution exr:dsc-hadamard-weak
Chỉ với $(s + x_1)^2 \ge 0$, @eq:dsc-hadamard-sum cho $\lVert 2 A x \rVert^2 \ge n^2 - n$. Số lớn nhất trong $n$ bình phương $(2 (A x)_i)^2$ ít nhất bằng trung bình $n - 1$, nên có một tập với $\lvert \chi(S_i) \rvert \ge \sqrt{n - 1}/2$. Tiếp theo, $\sqrt{n - 1} \ge \sqrt{n} - 1$: với $n \ge 1$ cả hai vế không âm, và bình phương hai vế cho $n - 1 \ge n - 2 \sqrt{n} + 1$, tức là $\sqrt{n} \ge 1$. Với $H_8$, @thm:dsc-hadamard-lower cho $\operatorname{disc} \ge \sqrt{8}/2 = 1.41$. Độ lệch là một số nguyên, nên nó ít nhất là 2.
:::

::: solution exr:dsc-disc-lindisc
Một phép tô màu của $[n]$ có $\chi([n]) \equiv n \pmod 2$, và có thể đạt $\lvert \chi([n]) \rvert \le 1$. Vậy $\operatorname{disc} = 0$ với $n$ chẵn và $\operatorname{disc} = 1$ với $n$ lẻ. Hạn chế lên $J$ là hệ gồm một tập $J$, có độ lệch 0 hoặc 1, và một tập $J$ gồm một điểm cho 1. Vậy $\operatorname{herdisc} = 1$.

Với $\operatorname{lindisc}$, cho $w \in [-1, 1]^n$. Các tổng $\sum_j x_j$ nhận mọi giá trị $-n, -n + 2, \dots, n$, và $\sum_j w_j$ nằm trong $[-n, n]$. Vậy có một $x$ với $\lvert \sum_j (x_j - w_j) \rvert \le 1$, và $\operatorname{lindisc} \le 1$. Với $n$ chẵn ta được $\operatorname{disc} = 0 < 1 = \operatorname{herdisc}$, và $\operatorname{lindisc} = 1$ theo đoạn tiếp theo.

Cho $S$ là một tập khác rỗng của một hệ, với một điểm $j_0 \in S$. Đặt $w_{j_0} = 0$ và $w_j = 1$ với $j \ne j_0$. Với mọi $x$,
$$ \sum_{j \in S} (x_j - w_j) = x_{j_0} + \sum_{j \in S, \, j \ne j_0} (x_j - 1) . $$
Mỗi số hạng $x_j - 1$ là 0 hoặc $-2$, nên tổng là số lẻ và giá trị tuyệt đối của nó ít nhất là 1. Vậy $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: solution exr:dsc-lindisc-start
Đặt $x_j = w_j$ ở chỗ $w_j = \pm 1$. Gọi $J_1$ là tập các $j$ với $w_j = \pm 1/2$. Nếu $J_1$ khác rỗng, lấy một phép tô màu $z$ của $\mathcal{S}|_{J_1}$ có độ lệch không quá $H$, và đặt $w'_j = w_j + z_j/2$ với $j \in J_1$ và $w'_j = w_j$ trong các trường hợp khác. Khi đó $w'_j \in \{-1, 0, 1\}$, và
$$ \Bigl\lvert \sum_{j \in S_i} (w'_j - w_j) \Bigr\rvert = \frac{\lvert z(S_i \cap J_1) \rvert}{2} \le \frac{H}{2} . $$
Đặt $x_j = w'_j$ ở chỗ $w'_j = \pm 1$. Gọi $J_0$ là tập các $j$ với $w'_j = 0$. Nếu $J_0$ khác rỗng, tô màu nó bằng một phép tô màu của $\mathcal{S}|_{J_0}$ có độ lệch không quá $H$. Khi đó $\lvert \sum_{j \in S_i} (x_j - w'_j) \rvert = \lvert x(S_i \cap J_0) \rvert \le H$. Gộp lại, $\lvert \sum_{j \in S_i} (x_j - w_j) \rvert \le H + H/2 = 3H/2$. Đây là trường hợp $k = 1$ của khẳng định trong chứng minh của @thm:dsc-lindisc.
:::

::: solution exr:dsc-lean-choose
```lean
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

open Nat Finset

/-- A binomial coefficient is at most `n ^ k / k!`, over the reals. -/
example (n k : ℕ) : (n.choose k : ℝ) ≤ (n : ℝ) ^ k / (k ! : ℝ) := by
  exact_mod_cast Nat.choose_le_pow_div k n

/-- In the natural numbers, a binomial coefficient is at most `n ^ k`. -/
example (n k : ℕ) : n.choose k ≤ n ^ k :=
  Nat.choose_le_pow n k

/-- The sum of the binomial coefficients up to `k` is at most the sum of `n ^ i / i!`. -/
example (n k : ℕ) :
    (∑ i ∈ range (k + 1), (n.choose i : ℝ)) ≤ ∑ i ∈ range (k + 1), (n : ℝ) ^ i / (i ! : ℝ) := by
  apply sum_le_sum
  intro i _
  exact_mod_cast Nat.choose_le_pow_div i n

/-- The number of points of the Hamming ball of radius 2 in a cube of dimension 20. -/
example : ∑ i ∈ range 3, (20 : ℕ).choose i = 211 := by
  decide
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib. Cận $\binom{n}{k} \le n^k/k!$ yếu hơn @prop:dsc-binomial-sum với $k$ gần $n/10$. Với $n = 20$ và $k = 2$, nó cho $1 + 20 + 200 = 221$, gần với số đếm 211.
:::

::: solution exr:dsc-compute-walk
Ta lấy hệ bằng `RandomSystem(200, 200, 0.5, rng)` và bộ sinh PCG với hạt giống $(2026, 1)$. Các hạt giống khác cho các số khác.

1. Hai mươi phép tô màu ngẫu nhiên, với các hạt giống $(s, 1)$ với $s = 1, \dots, 20$, có các độ lệch với trung bình $25.50$, nhỏ nhất 18 và lớn nhất 42. Cận của @thm:dsc-random là $\sqrt{400 \ln 400} = 48.95$.
2. Phép tô màu tham lam có độ lệch 18.
3. Bậc lớn nhất là $t = 123$, và phép tô màu thả nổi có độ lệch 123, dưới cận $2t - 1 = 245$ của nó. Cận của @thm:dsc-beck-fiala yếu với các hệ dày, và phép tô màu cũng vậy.
4. Bước đi với $\gamma = 0.05$ và các hạt giống từ 1 đến 5 cho các độ lệch 16, 19, 14, 16, 19 với $\delta = \sqrt{200}/2$ (trung bình $16.80$). Chúng cho 17, 19, 21, 21, 13 với $\delta = \sqrt{200}$ (trung bình $18.20$), và 24, 30, 18, 20, 27 với $\delta = 2 \sqrt{200}$ (trung bình $23.80$).

Bước đi với $\delta$ nhỏ nhất là tốt nhất tính trung bình, và phép tô màu tham lam ở sát đó. Cả hai vào khoảng một phần ba cận của @thm:dsc-random. Một $\delta$ lớn để các tổng tăng lên trước khi có tập nào chặt, và trung bình với $\delta = 2 \sqrt{200}$ gần với trung bình của các phép tô màu ngẫu nhiên.
:::

::: solution exr:dsc-box-count-r
Đi theo chứng minh của @prop:dsc-box-count với cùng tập $T$, nên $\lvert T \rvert \le 2^{cn}$. Bây giờ $\mathbb{E}[L] \le cn/r$, và bất đẳng thức Markov cho $\mathbb{P}(B \notin T) \le \mathbb{P}(L \ge cn) \le 1/r$. Vậy ít nhất $(1 - 1/r) 2^n$ phép tô màu có hộp thuộc $T$. Với $r > 1$ số này dương, nên $T$ khác rỗng. Theo nguyên lý chuồng bồ câu, có một hộp trong $T$ chứa ít nhất $(1 - 1/r) 2^n / 2^{cn} = (1 - 1/r) \, 2^{(1 - c) n}$ phép tô màu. Với $r = 2$, số này là $2^{(1 - c) n - 1}$.
:::

::: solution exr:dsc-partial-fifth
Dùng các hộp với $\Delta = \lambda \sqrt{n}$ và các trọng số trong chứng minh của @lem:dsc-partial-general. Cận cho $\mathbb{E}[\log_2 (1/w(B_i))]$ ở đó không dùng @eq:dsc-partial-condition, nên tổng trên $m$ tập không quá $n/10 = cn/2$ với $c = 1/5$. Theo @prop:dsc-box-count, có một hộp chứa ít nhất $2^{0.8 n - 1}$ phép tô màu.

Với $n \ge 13$ ta có $0.078 n \ge 1.014 > 1$, nên $0.8 n - 1 > 0.722 n > h(0.2) n$. Cho $\chi_1$ là một phép tô màu trong hộp. Theo @prop:dsc-binomial-sum với $\alpha = 1/5$, có không quá $2^{h(0.2) n}$ phép tô màu có khoảng cách Hamming không quá $n/5$ đến $\chi_1$. Hộp chứa nhiều hơn thế, nên có một $\chi_2$ trong hộp với $d_H(\chi_1, \chi_2) > n/5$. Khi đó $y = (\chi_1 - \chi_2)/2$ tô màu nhiều hơn $n/5$ điểm và có $\lvert y(S_i) \rvert < \lambda \sqrt{n}$ với mỗi $i$.
:::

::: solution exr:dsc-beck-fiala-lindisc
Chạy chứng minh của @thm:dsc-beck-fiala từ $x = w$. Các điểm với $w_j = \pm 1$ cố định ngay từ đầu. Quy tắc là: mọi tập hoạt động có $x(S) = w(S)$, và nó đúng lúc đầu. Phép đếm $a(t + 1) \le tp$ không phụ thuộc vào $x$, nên hệ thuần nhất có một nghiệm $z \ne 0$, và mỗi bước di chuyển giữ $z(S) = 0$ với các tập hoạt động. Vậy quy tắc đúng sau mỗi bước di chuyển, và sau không quá $n$ bước, $x$ là một phép tô màu.

Lấy một tập $S$ và thời điểm đầu tiên mà nó không hoạt động. Tại thời điểm đó $x(S) = w(S)$. Từ đó trở đi chỉ có các điểm nổi, không quá $t$ điểm, của $S$ thay đổi, mỗi điểm ít hơn 2. Vậy $\lvert \sum_{j \in S} (x_j - w_j) \rvert < 2t$. Điều này đúng với mọi $w$, và cực đại trong @eq:dsc-lindisc đạt được, nên $\operatorname{lindisc}(\mathcal{S}) < 2t$.

Mỗi thu hẹp $\mathcal{S}|_J$ có mọi điểm nằm trong không quá $t$ tập. Vậy @thm:dsc-beck-fiala cho $\operatorname{herdisc}(\mathcal{S}) \le 2t - 1$, và @thm:dsc-lindisc cho $\operatorname{lindisc}(\mathcal{S}) \le 4t - 2$. Cận trực tiếp tốt hơn: $2t < 4t - 2$ với $t \ge 2$, và với $t = 1$ cận trực tiếp là bất đẳng thức thực sự.
:::

::: solution exr:dsc-intervals
Đặt $P_0 = 0$, và giả sử $P_{k-1} \in [-1, 1]$. Khi đó $P_{k-1} - w_k \in [-2, 2]$. Nếu $P_{k-1} - w_k \le 0$, đặt $x_k = 1$, để $P_k = P_{k-1} - w_k + 1 \in [-1, 1]$. Nếu không, đặt $x_k = -1$, để $P_k \in (-1, 1]$. Vậy mọi $P_k$ nằm trong $[-1, 1]$. Khoảng $\{a, \dots, b\}$ có
$$ \sum_{j=a}^{b} (x_j - w_j) = P_b - P_{a-1} \in [-2, 2] . $$
Vậy cực tiểu trong @eq:dsc-lindisc không quá 2 với mỗi $w$, và $\operatorname{lindisc}(\mathcal{S}) \le 2$. Với $w = 0$, khoảng $\{1\}$ có $\lvert x_1 - w_1 \rvert = 1$ với mọi $x$, nên $\operatorname{lindisc}(\mathcal{S}) \ge 1$.
:::

::: hint exr:dsc-six
Đặt $f(\lambda) = e^{-\lambda^2/2} (\lambda^2/\ln 2 + 6)$. Đạo hàm của nó là $\lambda e^{-\lambda^2/2} (2/\ln 2 - \lambda^2/\ln 2 - 6) < 0$, nên $f$ giảm, và $f(2) = 1.59$. Với $m = n$ và $t = n_j/n \le 1$, điều kiện của @exr:dsc-partial-fifth trong vòng $j$ là $f(\lambda) \le t/10$. Gọi $\lambda(t)$ là nghiệm của $f(\lambda) = t/10$; khi đó $\lambda(t) > 2$ và $\lambda(1) = 3.277$. Vòng $j$ góp ít hơn $\lambda(t_j) \sqrt{n_j} = F(t_j) \sqrt{n}$ vào mỗi tổng, với $F(t) = \lambda(t) \sqrt{t}$.

Chạy các vòng chừng nào $n_j \ge 13$. Khi đó $n_{j+1} \le 0.8 n_j$ và $t_j \le 0.8^j$. Với $u = \lambda^2$, hệ thức $\ln f = \ln t - \ln 10$ cho $t \, du/dt = -1/(1/2 - 1/(u + 6 \ln 2))$, và số này ít nhất là $-2.7$ với $u \ge 4$. Vậy $d(u t)/dt = u + t \, du/dt > 0$, và $F$ tăng. Tính tổng bằng máy cho $\sum_{j \ge 0} F(0.8^j) = 36.33$. Khi còn lại không quá 12 điểm, tô màu chúng tùy ý; việc này thay đổi mỗi tổng không quá 12. Tổng cộng nhỏ hơn $36.33 \sqrt{n} + 12$, và số này nhỏ hơn $40 \sqrt{n}$ với $n \ge 11$.
:::

::: hint exr:dsc-beck-fiala-matrix
Chạy phép tô màu thả nổi từ $x = w$. Gọi một hàng $i$ là hoạt động nếu $\sum_{j \in F} \lvert a_{ij} \rvert > 1$, trong đó $F$ là tập các điểm nổi, và giữ $(A (x - w))_i = 0$ với các hàng hoạt động. Tổng của $\lvert a_{ij} \rvert$ trên các hàng hoạt động và $j \in F$ lớn hơn $a$ và không quá $p$, nên $a < p$, và có một bước di chuyển như trong chứng minh của @thm:dsc-beck-fiala. Sau khi một hàng thôi hoạt động, các điểm nổi của nó mang tổng trọng số không quá 1, và mỗi điểm thay đổi ít hơn 2. Vậy hàng đó thay đổi ít hơn 2. Để được định lý, áp dụng điều này cho ma trận liên thuộc chia cho $t$, với $w = 0$. Khi đó $\lvert \chi(S) \rvert < 2t$ [@beckfiala1981].
:::
