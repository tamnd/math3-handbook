---
title: Bài tập
source: content/P4-stochastic-processes/11-brownian-paths/exercises.md
source_hash: "3b01a880"
translator: agent
reviewed_by: ""
---

::: exercise exr:bpth-time-change {level=1}
Cho $B$ là một chuyển động Brown.

1. Đặt $W_0 = 0$ và $W_t = t B_{1/t}$ với $t > 0$. Tính $\operatorname{Cov}(W_s, W_t)$. Những giá trị nào của $B$ xác định quỹ đạo của $W$ trên $[0, 1]$?
2. Đặt $X_t = (1 - t) \, B_{t/(1 - t)}$ với $0 \le t < 1$. Tính $\operatorname{Cov}(X_s, X_t)$, và chứng minh rằng $X_t \to 0$ hầu chắc chắn khi $t \uparrow 1$.
3. Chứng minh rằng $U_s = e^{-s/2} B_{e^s}$, $s \in \mathbb{R}$, có hiệp phương sai $e^{-\lvert s - t \rvert/2}$.
:::

::: exercise exr:bpth-level-sets {level=1}
1. Cho $a$ là một số thực. Chứng minh rằng tập $\{t \ge 0 : B_t = a\}$ có độ đo Lebesgue $0$ hầu chắc chắn.
2. Cho $\varepsilon > 0$. Chứng minh rằng kỳ vọng của độ đo Lebesgue của $\{t \le 1 : \lvert B_t \rvert \le \varepsilon\}$ không vượt quá $4 \varepsilon / \sqrt{2 \pi}$.
:::

::: exercise exr:bpth-absolute-increments {level=1}
Chia $[0, t]$ thành $n$ khoảng có độ dài $h_1, \ldots, h_n$, và gọi $V$ là tổng các $\lvert B_v - B_u \rvert$ trên các khoảng $[u, v]$ này.

1. Chứng minh rằng $\mathbb{E}[V] = \sqrt{2/\pi} \, \sum_k \sqrt{h_k}$ và $\operatorname{Var}(V) = (1 - \frac2\pi) \, t$.
2. Với $n$ cố định, trung bình lớn nhất khi các độ dài như thế nào?
3. Tính trung bình và độ lệch chuẩn khi $t = 1$ và có $n = 2^{20}$ khoảng bằng nhau.
:::

::: exercise exr:bpth-germ-past {level=2}
Cho $s \ge 0$ và $A \in \mathcal{F}_{s+}$. Chứng minh rằng có một biến cố $A' \in \mathcal{F}_s$ với $\mathbb{P}(A \mathbin{\triangle} A') = 0$. Tìm $A'$ cho biến cố của @ex:bpth-instant. *Gợi ý:* kiểm tra $\mathbf{1}_A - \mathbb{P}(A \mid \mathcal{F}_s)$ với các tích $G H$, trong đó $G$ phụ thuộc vào quỹ đạo tính đến $s$ và $H$ phụ thuộc vào các số gia sau $s$.
:::

::: exercise exr:bpth-sqrt-crossings {level=2}
1. Chứng minh rằng hầu chắc chắn, với mọi số thực $c$ và mọi $\varepsilon > 0$ cùng một lúc, phương trình $B_t = c \sqrt t$ có nghiệm trong $(0, \varepsilon)$.
2. Cho $\alpha > 0$. Trả lời câu hỏi tương tự cho $B_t = c \, t^\alpha$.
:::

::: exercise exr:bpth-add-function {level=2}
1. Cho $f \colon [0, \infty) \to \mathbb{R}$ có biến phân bị chặn trên mỗi $[0, T]$. Chứng minh rằng hầu chắc chắn $B + f$ không đơn điệu trên bất kỳ khoảng nào có độ dài dương.
2. Chứng minh điều tương tự cho mọi hàm $f \colon [0, \infty) \to \mathbb{R}$. *Gợi ý:* lấy $B'$ là một bản sao độc lập của $B$, và xét $B - B'$.
:::

::: exercise exr:bpth-exceptional-set {level=2}
Gọi $E$ là tập ngẫu nhiên các thời điểm $s > 0$ mà tại đó giới hạn trên thứ nhất của @cor:bpth-local-lil không bằng $1$.

1. Chứng minh rằng hầu chắc chắn $E$ có độ đo Lebesgue $0$ và trù mật trong $(0, \infty)$.
2. Cho $s > 0$ cố định. Tìm giới hạn trên của $(B_s - B_{s-h}) / \sqrt{2 h \log \log (1/h)}$ khi $h \downarrow 0$.
:::

::: exercise exr:bpth-p-variation {level=2}
Cho $p > 0$, và gọi $V^p_n(t)$ là tổng các $\lvert B_{k 2^{-n}} - B_{(k-1) 2^{-n}} \rvert^p$ trên $1 \le k \le 2^n t$. Chứng minh rằng hầu chắc chắn $2^{n(p/2 - 1)} V^p_n(t) \to t \, \mathbb{E} \lvert Z \rvert^p$ với mọi $t \ge 0$, trong đó $Z \sim N(0, 1)$. Điều gì xảy ra với $V^p_n(1)$ khi $p < 2$, $p = 2$ và $p > 2$?
:::

::: exercise exr:bpth-tail {level=3}
Đặt $\mathcal{T} = \bigcap_{t > 0} \sigma(B_u : u \ge t)$.

1. Chứng minh rằng mỗi biến cố trong $\mathcal{T}$ có xác suất $0$ hoặc $1$.
2. Không dùng @thm:bpth-lil, hãy suy ra rằng hầu chắc chắn $\limsup_{t \to \infty} B_t / \sqrt t = \infty$ và $B$ có những không điểm lớn tùy ý.
3. Biến cố $\{B_n > 0 \text{ với vô hạn số nguyên } n\}$ có thuộc $\mathcal{T}$ không? Tìm xác suất của nó.
:::

::: exercise exr:bpth-modulus-intervals {level=3}
Với $0 \le a < b$, gọi $\omega_{a,b}(h)$ là giá trị lớn nhất của $\lvert B_t - B_s \rvert$ trên các $s, t \in [a, b]$ với $\lvert t - s \rvert \le h$.

1. Chứng minh rằng $\omega_{a,b}(h) / g(h) \to 1$ hầu chắc chắn với $a < b$ cố định.
2. Chứng minh rằng hầu chắc chắn điều này đúng với mọi số thực $0 \le a < b$ cùng một lúc.
3. Đại lượng $\sup_{t \ge 0} \lvert B_{t+h} - B_t \rvert / g(h)$ có dần về $1$ không?
:::

::: exercise exr:bpth-lil-plane {level=3}
Cho $B = (B^1, \ldots, B^d)$ có các tọa độ là những chuyển động Brown độc lập, và cho $\psi$ như trong @eq:bpth-psi.

1. Chứng minh rằng hầu chắc chắn $\limsup_{t \to \infty} \lvert B_t \rvert / \psi(t) = 1$, với chuẩn Euclid.
2. Chứng minh rằng hầu chắc chắn $\limsup_{t \to \infty} \langle v, B_t \rangle / \psi(t) = 1$ với mọi vectơ đơn vị $v$ cùng một lúc.
:::

::: exercise exr:bpth-distinct-maxima {level=3}
Chứng minh rằng hầu chắc chắn:

1. hai cực đại địa phương khác nhau của quỹ đạo có giá trị khác nhau;
2. không có cực đại địa phương hay cực tiểu địa phương nào có giá trị $0$;
3. tại mỗi không điểm $t > 0$, quỹ đạo nhận giá trị với cả hai dấu trong mọi lân cận của $t$.
:::

::: exercise exr:bpth-dvoretzky1961 {level=4 source=dvoretzky1961}
Cho $S$ là bước ngẫu nhiên đơn giản, và gọi $k$ là một điểm tăng của $S_0, \ldots, S_N$ nếu $S_i \le S_k \le S_j$ với mọi $i \le k \le j$. Đặt $u_n = \mathbb{P}(S_1 \ge 0, \ldots, S_n \ge 0)$.

1. Chứng minh rằng $1 / \sqrt{2(n+1)} \le u_n \le 1 / \sqrt{n + 1}$.
2. Cho $f$ và $g$ là các hàm tăng của $n$ dấu cân đối độc lập. Chứng minh rằng $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$, và suy ra $\mathbb{P}(0 \le S_j \le S_l \text{ với } 0 \le j \le l) \ge u_l^2$.
3. Gọi $p_n$ là xác suất để $S_0, \ldots, S_{2n}$ có một điểm tăng $k \le n$. Chứng minh rằng $p_n \le 8 / \log n$ với $n \ge 2$. *Gợi ý:* xét điểm tăng đầu tiên.
4. Đặt $T_0 = 0$, và gọi $T_{m+1}$ là $t > T_m$ đầu tiên với $\lvert B_t - B_{T_m} \rvert = r$. Hãy thừa nhận hệ quả sau của tính Markov mạnh (Chương 12): các giá trị $B_{T_m}/r$ tạo thành một bước ngẫu nhiên đơn giản, và các hiệu $T_{m+1} - T_m$ độc lập và có cùng phân phối. Chứng minh @prop:bpth-no-increase.
:::

::: exercise exr:bpth-levy1948 {level=4 source=levy1948}
Cho $0 < \lambda < 1$, cho $J \subseteq [0, 1]$ là một khoảng nhị phân, và gọi $N_n$ là số các bước $[k 2^{-n}, (k+1) 2^{-n}] \subseteq J$ với $\lvert B_{(k+1) 2^{-n}} - B_{k 2^{-n}} \rvert \ge \lambda \, g(2^{-n})$.

1. Chứng minh rằng hầu chắc chắn $\frac1n \log_2 N_n \to 1 - \lambda^2$.
2. Chứng minh rằng hầu chắc chắn có một tập trù mật các thời điểm $t \in [0, 1]$ với $\limsup_{h \downarrow 0} \lvert B_{t+h} - B_t \rvert / g(h) = 1$. *Gợi ý:* tìm một dãy khoảng lồng nhau.
3. Luật lôgarit lặp địa phương nói gì tại những thời điểm này?
:::

::: exercise exr:bpth-compute {level=2 compute=true}
Mô phỏng năm quỹ đạo Brown với $2^{20}$ bước trên $[0, 1]$.

1. Tính $M(h) / g(h)$ trên các thời điểm lưới với $h = 2^{-k}$, $k = 4, \ldots, 20$.
2. Với $k = 20$, tìm xác suất chính xác để thương lớn hơn $1$. So sánh nó với các quỹ đạo của bạn.
:::

::: exercise exr:bpth-lean {level=2 lean=true}
Trong Mathlib, `IsBrownianReal B P` nói rằng quá trình `B` với thời gian trong `ℝ≥0` là một chuyển động Brown có quỹ đạo liên tục hầu chắc chắn. Chứng minh rằng $c^{-1/2} B_{ct}$ là một chuyển động Brown với $c > 0$, và $3 B_{t/9}$ cũng là một chuyển động Brown.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) (c : ℝ≥0) (hc : c ≠ 0) :
    IsBrownianReal (fun t ω ↦ (√c)⁻¹ * B (c * t) ω) P := by
  sorry

example (B : ℝ≥0 → Ω → ℝ) (hB : IsBrownianReal B P) :
    IsBrownianReal (fun t ω ↦ 3 * B (t / 9) ω) P := by
  sorry
```
:::

::: exercise exr:bpth-median {level=2}
Gọi $m_n$ là trung vị của giá trị lớn nhất trong $n$ biến độc lập $\lvert Z_k \rvert$, $Z_k \sim N(0, 1)$.

1. Chứng minh rằng $n \, \mathbb{P}(\lvert Z_1 \rvert > m_n) \to \log 2$.
2. Chứng minh rằng $m_n^2 = 2 \log n - \log \log n + O(1)$, và suy ra $m_n / \sqrt{2 \log n} = 1 - \frac{\log \log n}{4 \log n} + O(\frac{1}{\log n})$.
3. So sánh điều này khi $n = 2^{20}$ với các số trong @ex:bpth-disjoint.
:::

::: exercise exr:bpth-sparse-lil {level=3}
Đặt $t_n = 2^{2^n}$.

1. Chứng minh rằng hầu chắc chắn $\limsup_{n \to \infty} B_{t_n} / \sqrt{2 t_n \log n} = 1$.
2. Suy ra rằng $B_{t_n} / \psi(t_n) \to 0$ hầu chắc chắn. Vì sao điều này không mâu thuẫn với @thm:bpth-lil?
:::
