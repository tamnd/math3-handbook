---
title: "Bài tập"
source: content/T8-diophantine-approximation/11-metric-approximation/exercises.md
source_hash: "20c11f4a"
translator: agent
reviewed_by: ""
---

::: exercise exr:dmet-twelve {level=1}
Liệt kê các phân số tối giản có mẫu số $12$ trong $[0, 1)$. Tìm $\operatorname{leb}(A_{12})$ với $\psi(12) = \frac14$ và với $\psi(12) = \frac12$.
:::

::: exercise exr:dmet-square {level=1}
Cho $\psi(q) = \frac1{q^2}$. Chứng tỏ rằng $\operatorname{leb}(W(\psi)) = 0$, rằng hợp của các $A_q$ với $q \geq 10$ có độ đo nhỏ hơn $\frac29$, và rằng $W(\psi)$ không chứa số hữu tỉ nào.
:::

::: exercise exr:dmet-coprime {level=1}
Cho $\gcd(q, r) = 1$. Chứng tỏ rằng theo môđun $qr$, mỗi $k$ nguyên tố cùng nhau với $qr$ có dạng $ar - bq$ với đúng một cặp gồm $a$ nguyên tố cùng nhau với $q$, lấy theo môđun $q$, và $b$ nguyên tố cùng nhau với $r$, lấy theo môđun $r$. So sánh $\operatorname{leb}(A_4 \cap A_5)$ với tích của các độ đo khi $\psi(4) = \psi(5) = \frac12$.
:::

::: exercise exr:dmet-vwa {level=1}
Chứng tỏ rằng tập các số xấp xỉ rất tốt trong $[0, 1)$ có độ đo $0$.
:::

::: exercise exr:dmet-primes {level=2}
Cho $\psi(q) = 0$ nếu $q$ không phải là số nguyên tố. Chứng tỏ rằng $\sum_p\psi(p)\frac{\varphi(p)}p$ và $\sum_p\psi(p)$ cùng hội tụ hoặc cùng phân kỳ. Tìm $\operatorname{leb}(W(\psi))$ với $\psi(p) = \frac1p$ và với $\psi(p) = p^{-1.1}$.
:::

::: exercise exr:dmet-block {level=2}
Lấy $N = 30$ và $\varepsilon = \frac1{10}$ trong @ex:dmet-counterexample. Liệt kê các giá trị của $\psi$, tính hai tổng, và tìm độ đo của tập các $\xi \in [0, 1)$ có $\lVert q\xi\rVert < \psi(q)$ với một ước $q > 1$ nào đó của $30$.
:::

::: exercise exr:dmet-digit {level=2}
Gọi $E$ là tập các $\xi \in [0, 1)$ mà khai triển thập phân của chúng chứa chữ số $7$ vô hạn lần. Dùng các điểm mật độ, chứng minh rằng $\operatorname{leb}(E)$ là $0$ hoặc $1$. Sau đó tìm nó.
:::

::: exercise exr:dmet-constant {level=2}
Cho $K \geq 1$. Trong @lem:dmet-quasi-independence, giả sử $\operatorname{leb}(A_q \cap A_r) \leq K\operatorname{leb}(A_q)\operatorname{leb}(A_r)$ với mọi $q \neq r$. Chứng tỏ rằng $\operatorname{leb}(E) \geq \frac1K$. Hãy đưa ra một ví dụ có dấu bằng.
:::

::: exercise exr:dmet-parts {level=2}
Đặt $F(q) = \sum_{n\leq q}\frac{\varphi(n)}n$. Chứng tỏ rằng $F(q) \geq cq$ với một $c > 0$ nào đó và mọi $q \geq 1$. Từ @thm:dmet-duffin-schaeffer, suy ra nửa phân kỳ của @cor:dmet-khinchin bằng phép lấy tổng từng phần.
:::

::: exercise exr:dmet-upper {level=2}
Cho $0 < s \leq 1$ và $\sum_qq\bigl(\frac{\psi(q)}q\bigr)^s < \infty$. Chứng tỏ rằng $\dim_HW(\psi) \leq s$, và suy ra nửa trên của @thm:dmet-jarnik-besicovitch.
:::

::: exercise exr:dmet-exponent-three {level=2}
Gọi $X$ là tập các $\xi \in W(3)$ không nằm trong $W(\tau)$ nào với $\tau > 3$. Chứng tỏ rằng $\dim_HX = \frac23$. Gợi ý: dùng độ đo $\mu$ của @prop:dmet-mass.
:::

::: exercise exr:dmet-liouville {level=2}
Từ @thm:dmet-jarnik-besicovitch, suy ra rằng tập các số Liouville có số chiều Hausdorff $0$ (so sánh với @thm:dliu-dimension-zero).
:::

::: exercise exr:dmet-bad-null {level=2}
Dùng @lem:dmet-cassels, chứng tỏ rằng $\mathrm{Bad}$ có độ đo $0$. Không dùng liên phân số.
:::

::: exercise exr:dmet-dense {level=2}
Từ định nghĩa, chứng tỏ rằng một tập thắng trù mật trong $\mathbb{R}$. Chứng tỏ rằng $\mathbb{R}$ bỏ đi một điểm là $\alpha$-thắng với $\alpha \leq \frac12$, và suy ra điều tương tự cho $\mathbb{R}$ bỏ đi một tập đếm được.
:::

::: exercise exr:dmet-sum-of-two {level=3}
Chứng tỏ rằng mọi số thực là tổng của hai số xấp xỉ kém. Chứng tỏ nhiều hơn: với các số thực $x_1, x_2, \dots$, có một $\xi \in \mathrm{Bad}$ sao cho $x_i - \xi \in \mathrm{Bad}$ với mọi $i$.
:::

::: exercise exr:dmet-littlewood-half {level=3}
Chứng minh @eq:dmet-littlewood với $\alpha = \sqrt2$ và mỗi $\beta \notin \mathrm{Bad}$, và với hầu mọi cặp $(\alpha, \beta)$. Chứng tỏ rằng với hầu mọi $\beta$, ta còn có $\liminf_{q\to\infty}q(\log q)\lVert q\sqrt2\rVert\lVert q\beta\rVert = 0$.
:::

::: exercise exr:dmet-exact-order {level=4 source=bugeaud2003}
Gọi $X$ là tập các $\xi \in [0, 1)$ có $\lvert\xi - \frac aq\rvert < q^{-3}$ với vô hạn phân số tối giản, nhưng chỉ có $\lvert\xi - \frac aq\rvert < q^{-3}(\log q)^{-4}$ với hữu hạn phân số tối giản. Chứng tỏ rằng $\dim_HX = \frac23$.
:::

::: exercise exr:dmet-lean {level=2 lean=true}
Chứng minh @prop:dmet-convergence trong Lean, với $\psi$ có tổng hội tụ và mọi phân số $\frac aq$ có $0 \leq a \leq q$.

```lean
import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter

example (ψ : ℕ → ℝ) (h0 : ∀ q, 0 ≤ ψ q) (h : Summable ψ) :
    volume {x : ℝ | ∃ᶠ q : ℕ in atTop, ∃ a ≤ q, |x - a / q| < ψ q / q} = 0 := by
  sorry
```
:::
