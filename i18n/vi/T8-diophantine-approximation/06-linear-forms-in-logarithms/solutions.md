---
title: "Lời giải"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/solutions.md
source_hash: "7e625859"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbak-opening
1. $\Lambda = 3\log2 - 2\log3 = \log\frac89 = -0.11778\ldots$. Thương $\frac89$ nhỏ hơn $1$, nên nó nằm bên trái $1$.
2. Không. Lấy $\beta_1 = 1$ và $\beta_2 = \sqrt2$ với $\alpha_1 = 2$ và $\alpha_2 = 3$. Các lôgarit độc lập tuyến tính trên $\mathbb{Q}$, như trong @ex:dbak-three-logs. Nếu số đó là một số đại số $\beta$, thì $-\beta \cdot 1 + \log2 + \sqrt2\log3 = 0$ sẽ mâu thuẫn với @thm:dbak-homogeneous.
3. Lấy $\alpha = 2$ với các giá trị $\log2$ và $\log2 + 2\pi i$. Một hệ thức $r\log2 + s(\log2 + 2\pi i) = 0$ với $r, s$ hữu tỉ có phần ảo $2\pi s = 0$, nên $s = 0$ và do đó $r = 0$.
:::

::: answer chk:dbak-height
1. Dạng tối giản là $-\frac{12}{18} = -\frac23$, nên $h = \log\max(2, 3) = \log3$ theo @eq:dbak-height-rational.
2. Từ $x^2 = \frac12$, ta được $2x^2 - 1$. Các nghiệm $\pm\frac{\sqrt2}2$ của nó nằm bên trong đường tròn đơn vị, nên $M = 2$ và $h = \frac12\log2$.
3. Bước $\lvert P\rvert_v = 1$. Nếu một số nguyên tố $p$ chia hết mọi hệ số, thì $\lvert P\rvert_v < 1$ với các chỗ $v$ trên $p$. Khi đó các chỗ hữu hạn cho $r\log a$ cộng với một số âm, và công thức trở thành sai.
:::

::: answer chk:dbak-auxiliary
1. Với $n = 3$, ta có $\gamma_r(\lambda) = \lambda_r + \lambda_3\beta_r$. Vectơ $(1, 0, 1)$ cho $\gamma_1 = 1 + \beta_1$ và $\gamma_2 = \beta_2$, còn $(0, 1, 0)$ cho $\gamma_1 = 0$ và $\gamma_2 = 1$. Vậy
$$ \Phi(z_1, z_2) = \exp\bigl((1 + \beta_1)z_1\log\alpha_1 + \beta_2z_2\log\alpha_2\bigr) - \exp(z_2\log\alpha_2) . $$
2. Với $m = (1, 0)$, mỗi số hạng nhận thừa số $\gamma_1(\lambda)$, và thừa số này là $0$ đối với số hạng thứ hai. Vậy $\varphi_m(l) = (1 + \beta_1)\alpha_1^l\alpha_3^l$. Số này nằm trong $K$.
3. Các phương trình có hệ số trong $K$. Bổ đề Siegel trên $K$ (@cor:dgsc-siegel-number-field) biến mỗi phương trình thành $d$ phương trình trên $\mathbb{Q}$. Số mũ $dM/((L + 1)^n - dM)$ của nó không quá $1$ chỉ khi có ít nhất $2dM$ ẩn.
:::

::: answer chk:dbak-extrapolation
1. $S_{16} = N^{1 + 16/16} = N^2$, nên số mũ là $2$, và $T_{16}/N^2 = 2^{-16}$.
2. Chỉ với số nguyên $l \geq 0$ thì $e^{\ell(\lambda)l}$ mới là một tích các lũy thừa của các $\alpha_i$. Khi đó $\varphi_m(l)$ là số đại số, nên phần 3 của @lem:dbak-values áp dụng được.
3. Khi đó $L\rho = N^{2 - 1/(8n) + 1 + (J+2)/(8n)} = N^{3 + (J+1)/(8n)}$, nhưng $ST$ vẫn vào khoảng $N^{3 + J/(8n)}/2^{J+2}$. Cận cho $f$ trên đường tròn có lũy thừa của $N$ lớn hơn cái lợi, nên @eq:dbak-upper không cho một số âm. Bước này không dùng được.
:::

::: answer chk:dbak-proof
1. Ta có $\ell(\mu) = \mu i\pi$ với $\mu \in \mathbb{Z}$. Số này nằm trong $2\pi i\mathbb{Z}$ khi và chỉ khi $\mu$ chẵn. Vậy nhóm là $2\mathbb{Z}$, và $\tau = 2$ (hoặc $-2$).
2. Các hàng ứng với $l = 1, 2$ là $(2, 3)$ và $(4, 9)$. Định thức là $18 - 12 = 6$, và công thức cho $2 \cdot 3 \cdot (3 - 2) = 6$.
3. Ta dùng nhiều điểm khi @lem:dbak-exponential tách các lớp: bổ đề này cần $(L + 1)^n \leq S_{J_1}$. Ta dùng nhiều đạo hàm trong bước cho một lớp: bước này cần các cấp $ke_r$ với $k \leq L$, nên cần $L \leq T_{J_1}$.
:::

::: answer chk:dbak-explicit
1. Chỉ có thừa số $1 + \log B$ thay đổi. Nó trở thành $1 + 2\log B$, nên cận được nhân với $\frac{1 + 2\log B}{1 + \log B}$. Thừa số này nhỏ hơn $2$.
2. Ở đây $d = 1$ và $h(\frac{11}{10}) = \log11 = 2.3979\ldots$, còn $\lvert\log1.1\rvert = 0.0953\ldots$. Vậy $A = \log11$.
3. Các số này phụ thuộc nhân tính: $8 = 2^3$. Với $b_1 = 3$ và $b_2 = 1$, dạng $\log8 - 3\log2$ bằng $0$.
:::

::: answer chk:dbak-reduction
1. Các nghiệm bị loại với $n \geq \log(Aq/\varepsilon)/\log B = \log_{10}20000 = 4.30\ldots$. Vậy còn lại $n = 0, 1, 2, 3, 4$.
2. Ta cần $\varepsilon > 0$, và $\lVert\nu q\rVert \leq \frac12$. Vậy $M\lVert\tau q\rVert$ phải nhỏ hơn $\frac12$. Với mẫu số $q$ của một phân số hội tụ, ta có $\lVert\tau q\rVert < \frac1q$ (@thm:cfr-error), nên $q > 6M$ cho $M\lVert\tau q\rVert < \frac16$.
3. Trong dạng tuyến tính: $n \geq 13$ cho $\frac{9\lvert\psi\rvert^n}{c\sqrt5} < 0.01$. Vậy dấu ngoặc trong @eq:dbak-fibonacci âm, $\Gamma \neq 0$, và $\lvert\Gamma\rvert < 1.01 \cdot 10^{-m}$.
:::

::: answer chk:dbak-uses
1. Cả $n$ và $n + 1$ phải có dạng $2^i3^j$. Đến $101$, các số này là $1, 2, 3, 4, 6, 8, 9, 12, 16$, $18, 24, 27, 32, 36$, $48, 54, 64, 72, 81, 96$. Các cặp số liền nhau là $(1, 2)$, $(2, 3)$, $(3, 4)$ và $(8, 9)$. Vậy $n = 1, 2, 3, 8$.
2. Một đa thức chỉ có một nghiệm là $a(x - r)^k$, với $r$ hữu tỉ. Với $f = x^2$ và $n = 2^j$, giá trị $f(n) = 4^j$ có ước nguyên tố lớn nhất là $2$, và ước này không tăng.
3. Ở đây $x = 3$, $p = 2$, $y = 2$ và $q = 3$. Cả hai đều đúng: $p = 2$ chia hết $y = 2$, và $q = 3$ chia hết $x = 3$.
:::

## Bài tập

::: solution exr:dbak-three-fifths
Chỗ $5$ cho $\lvert\frac35\rvert_5 = 5$ và số hạng $\log5$. Chỗ $3$ cho $\lvert\frac35\rvert_3 = \frac13$, và chỗ vô hạn cho $\frac35$. Cả hai số hạng đều là $0$. Vậy $h(\frac35) = \log5$.

Đa thức tối tiểu nguyên bản là $5x - 3$, với $M = 5\max(1, \frac35) = 5$. Theo @thm:dbak-height-mahler, ta lại được $h = \log5$.
:::

::: solution exr:dbak-root-two
Đa thức tối tiểu nguyên bản là $x^2 - 2$, với các nghiệm $\pm\sqrt2$. Vậy $M = 2$ và $h(\sqrt2) = \frac12\log2$.

Theo phần 2 của @prop:dbak-height-rules, $2h(\sqrt2) = h(2) = \log2$. Điều này cho cùng giá trị.
:::

::: solution exr:dbak-height-zero
Nếu $\alpha = 0$, thì $h(\alpha) = 0$. Nếu $\alpha^n = 1$ với $n \geq 1$, thì $n\,h(\alpha) = h(1) = 0$ theo phần 2 của @prop:dbak-height-rules.

Ngược lại, cho $\alpha \neq 0$ có bậc $d$ và $h(\alpha) = 0$. Mọi lũy thừa $\alpha^k$ với $k \geq 1$ nằm trong $\mathbb{Q}(\alpha)$, nên bậc của chúng không quá $d$, và $h(\alpha^k) = k\,h(\alpha) = 0$. Theo @thm:dbak-northcott, chỉ có hữu hạn số như vậy. Vậy $\alpha^j = \alpha^k$ với $j < k$ nào đó, và $\alpha^{k-j} = 1$.
:::

::: solution exr:dbak-mahler-quadratic
Các nghiệm là $2 \pm \sqrt3$, tức là $3.7320\ldots$ và $0.2679\ldots$. Vậy $M = 2 + \sqrt3 = 3.7320\ldots$. Đa thức này bất khả quy, vì các nghiệm của nó vô tỉ. Theo @thm:dbak-height-mahler, cả hai nghiệm có độ cao $\frac12\log(2 + \sqrt3) = 0.65847\ldots$.
:::

::: solution exr:dbak-height-inverse
Cho $\alpha \neq 0$ có bậc $d$ và đa thức tối tiểu nguyên bản $P = a_d(x - \alpha_1)\cdots(x - \alpha_d)$ với $\alpha_1 = \alpha$. Không nghiệm nào là $0$, vì $P$ bất khả quy và $\alpha \neq 0$. Vậy $a_0 = P(0) = a_d\prod(-\alpha_i) \neq 0$. Đa thức đảo ngược là
$$ P^*(x) = x^dP\Bigl(\frac1x\Bigr) = a_d\prod_{i=1}^d(1 - \alpha_ix) = a_0\prod_{i=1}^d\Bigl(x - \frac1{\alpha_i}\Bigr) . $$
Nó có các hệ số của $P$ theo thứ tự ngược lại. Vậy các hệ số này là những số nguyên có ước chung lớn nhất bằng một, và $P^*$ có bậc $d$ và nghiệm $\frac1\alpha$. Vì $\mathbb{Q}(\frac1\alpha) = \mathbb{Q}(\alpha)$, số $\frac1\alpha$ có bậc $d$. Do đó $\pm P^*$ là đa thức tối tiểu nguyên bản của $\frac1\alpha$. Bây giờ
$$ M(P^*) = \lvert a_0\rvert\prod_i\max\Bigl(1, \frac1{\lvert\alpha_i\rvert}\Bigr) = \lvert a_d\rvert\prod_i\lvert\alpha_i\rvert\max\Bigl(1, \frac1{\lvert\alpha_i\rvert}\Bigr) = \lvert a_d\rvert\prod_i\max(\lvert\alpha_i\rvert, 1) = M(P) . $$
Theo @thm:dbak-height-mahler, $h(\frac1\alpha) = \frac1d\log M(P^*) = \frac1d\log M(P) = h(\alpha)$.

Trong Mathlib, độ cao lôgarit tuyệt đối là `NumberField.absLogHeight₁`. Nó dùng trường $\mathbb{Q}(x)$ và độ cao `Height.mulHeight₁` trên trường đó. Nó được định nghĩa cho các phần tử của một trường bất kỳ có đặc số $0$, với giá trị $0$ tại các phần tử siêu việt. Chứng minh dùng $\mathbb{Q}(x^{-1}) = \mathbb{Q}(x)$ và quy tắc `Height.mulHeight₁_inv` trong trường này. Bổ đề đầu tiên chuyển độ cao từ $\mathbb{Q}(x^{-1})$ sang một trường bằng nó.

```lean
import Mathlib.NumberTheory.Height.NumberField

open NumberField IntermediateField

theorem absMulHeight₁_eq_of_adjoin_eq {K : Type*} [Field K] [CharZero K] (x y : K)
    (hx : IsIntegral ℚ x) (F : IntermediateField ℚ K) [NumberField F]
    (hF : ℚ⟮x⟯ = F) (hy : y ∈ F) (hyx : y = x) :
    absMulHeight₁ x =
      (Height.mulHeight₁ (⟨y, hy⟩ : F)) ^ (Module.finrank ℚ F : ℝ)⁻¹ := by
  subst hF
  subst hyx
  unfold absMulHeight₁
  rw [dite_eq_left_of_eq_true (eq_true hx)]
  rfl

theorem absLogHeight₁_inv {K : Type*} [Field K] [CharZero K] (x : K) :
    absLogHeight₁ x⁻¹ = absLogHeight₁ x := by
  unfold absLogHeight₁
  congr 1
  by_cases hx : IsIntegral ℚ x
  · have : FiniteDimensional ℚ ℚ⟮x⟯ := adjoin.finiteDimensional hx
    have : NumberField ℚ⟮x⟯ := {}
    have hmem : x ∈ ℚ⟮x⟯ := mem_adjoin_simple_self ℚ x
    have hF : ℚ⟮x⁻¹⟯ = ℚ⟮x⟯ := by
      apply le_antisymm
      · rw [adjoin_simple_le_iff]
        exact inv_mem hmem
      · rw [adjoin_simple_le_iff]
        have h := inv_mem (mem_adjoin_simple_self ℚ x⁻¹)
        rwa [inv_inv] at h
    rw [absMulHeight₁_eq_of_adjoin_eq x⁻¹ x⁻¹ hx.inv ℚ⟮x⟯ hF (inv_mem hmem) rfl,
      absMulHeight₁_eq_of_adjoin_eq x x hx ℚ⟮x⟯ rfl hmem rfl]
    congr 1
    exact Height.mulHeight₁_inv (⟨x, hmem⟩ : ℚ⟮x⟯)
  · have hx' : ¬ IsIntegral ℚ x⁻¹ := fun h => hx (by simpa using h.inv)
    unfold absMulHeight₁
    rw [dite_eq_right_of_eq_false (eq_false hx), dite_eq_right_of_eq_false (eq_false hx')]
```
:::

::: solution exr:dbak-largest-coefficient
(1) Viết $P = a_d(x - \alpha_1)\cdots(x - \alpha_d)$. Hệ số của $x^{d-k}$ là $\pm a_d$ nhân với tổng của $\binom dk$ tích của $k$ nghiệm. Một tích của $k$ nghiệm có giá trị tuyệt đối không quá $\prod_i\max(1, \lvert\alpha_i\rvert)$. Vậy giá trị tuyệt đối của hệ số không quá $\binom dkM(P) \leq \binom{d}{\lfloor d/2\rfloor}M(P)$. Với $P = (x + 1)^d$, ta có $M(P) = 1$, và hệ số của $x^{\lfloor d/2\rfloor}$ là $\binom{d}{\lfloor d/2\rfloor}$. Vậy dấu bằng xảy ra.

(2) Cho $\lvert a\rvert = 1$. Với $w = z/a$, ta có $\lvert z - a\rvert = \lvert w - 1\rvert$, và $w$ chạy trên đường tròn đơn vị cùng với $z$. Vậy giá trị trung bình là
$$ I = \int_0^1\log\lvert e^{2\pi it} - 1\rvert\,dt = \int_0^1\log(2\sin\pi t)\,dt . $$
Tích phân này tồn tại: với $0 < t \leq \frac12$, ta có $\sin\pi t \geq 2t$, nên hàm dưới dấu tích phân nằm giữa $\log4t$ và $\log2$. Nửa kia cũng như vậy theo phép đối xứng $t \mapsto 1 - t$. Từ $2\sin\pi t = 2\sin\frac{\pi t}2 \cdot 2\cos\frac{\pi t}2$, ta được
$$ I = \int_0^1\log\Bigl(2\sin\frac{\pi t}2\Bigr)dt + \int_0^1\log\Bigl(2\cos\frac{\pi t}2\Bigr)dt . $$
Với $t = 2u$, tích phân thứ nhất là $2\int_0^{1/2}\log(2\sin\pi u)\,du = I$, theo phép đối xứng. Với $t = 1 - s$, tích phân thứ hai trở thành tích phân thứ nhất. Vậy $I = 2I$, và $I = 0$.

Bây giờ giá trị trung bình của $\log\lvert z - a\rvert$ là $\log\max(1, \lvert a\rvert)$ với mọi $a$. Cộng trên các nghiệm của $P$, ta chứng minh được @eq:dbak-jensen. Trên đường tròn đơn vị, $\lvert P(z)\rvert \leq \sum_j\lvert a_j\rvert = L(P)$. Vậy giá trị trung bình của $\log\lvert P\rvert$ không quá $\log L(P)$, tức là $M(P) \leq L(P)$.
:::

::: solution exr:dbak-height-sum
Cho $\sigma = \alpha_1 + \dots + \alpha_k$, và cho $K$ bậc $m$ chứa mọi $\alpha_i$. Với một chỗ hữu hạn $v$, bất đẳng thức siêu mêtric cho $\lvert\sigma\rvert_v \leq \max_i\lvert\alpha_i\rvert_v$, nên $\max(1, \lvert\sigma\rvert_v) \leq \prod_i\max(1, \lvert\alpha_i\rvert_v)$. Với một phép nhúng $\tau$ của $K$,
$$ \lvert\tau(\sigma)\rvert \leq k\max_i\lvert\tau(\alpha_i)\rvert \leq k\prod_i\max(1, \lvert\tau(\alpha_i)\rvert) . $$
Vậy trong @eq:dbak-infinite-part, mỗi phép nhúng trong $m$ phép nhúng cho một giá trị vượt tổng các số hạng của các $\alpha_i$ nhiều nhất $\log k$. Chia cho $m$.

Không thể thay $\log k$ bằng một số nhỏ hơn. Với $\alpha_1 = \dots = \alpha_k = 1$, vế trái là $h(k) = \log k$, và $h(1) = 0$.
:::

::: solution exr:dbak-degree-one
Các số bậc $1$ là các số hữu tỉ. Theo @eq:dbak-height-rational, điều kiện cho $\frac pq$ ở dạng tối giản là $\lvert p\rvert \leq 10$ và $q \leq 10$. Các số dương là các phân số $\frac pq$ với $1 \leq p, q \leq 10$ và $\gcd(p, q) = 1$. Với $\max(p, q) = k$, có $\Phi(k)$ phân số có $p = k$ và $\Phi(k)$ phân số có $q = k$, trong đó $\Phi$ là hàm phi Euler, và $\frac11$ được đếm hai lần. Vậy có
$$ 2(\Phi(1) + \dots + \Phi(10)) - 1 = 2 \cdot 32 - 1 = 63 $$
số dương. Cùng với $63$ số âm và $0$, có $127$ số.
:::

::: solution exr:dbak-trivial
Số $2^a$ chẵn và $3^b$ lẻ, nên $\lvert2^a - 3^b\rvert \geq 1$. Chia cho $3^b$: với $\Lambda = a\log2 - b\log3$, ta được $\lvert e^\Lambda - 1\rvert \geq 3^{-b}$.

Giả sử $\lvert\Lambda\rvert \leq \frac12 3^{-b}$. Khi đó $\lvert\Lambda\rvert \leq \frac16$, và $\lvert e^x - 1\rvert \leq \lvert x\rvert e^{\lvert x\rvert}$ cho
$$ \lvert e^\Lambda - 1\rvert \leq \frac12 3^{-b}e^{1/6} < 0.6 \cdot 3^{-b} . $$
Điều này mâu thuẫn với bất đẳng thức đầu tiên. Vậy $\lvert\Lambda\rvert > \frac12 3^{-b}$.
:::

::: solution exr:dbak-integral
Phân tích thành phân thức đơn giản cho
$$ \frac1{1 + x^3} = \frac{1}{3(1 + x)} - \frac{2x - 1}{6(x^2 - x + 1)} + \frac{1}{2(x^2 - x + 1)} . $$
Trên $[0, 1]$, số hạng thứ nhất cho $\frac13\log2$. Số hạng thứ hai cho $-\frac16\log(x^2 - x + 1)$, bằng $0$ tại cả hai đầu mút. Với $x^2 - x + 1 = (x - \frac12)^2 + \frac34$, số hạng thứ ba cho
$$ \frac12 \cdot \frac2{\sqrt3}\Bigl[\arctan\frac{2x - 1}{\sqrt3}\Bigr]_0^1 = \frac1{\sqrt3} \cdot \frac\pi3 = \frac{\pi\sqrt3}9 . $$
Vậy tích phân là $\frac13\log2 + \frac{\pi\sqrt3}9 = 0.835649\ldots$. Lấy $\log(-1) = i\pi$. Khi đó $\pi = -i\log(-1)$, và tích phân là
$$ \frac13\log2 - \frac{i\sqrt3}9\log(-1) , $$
một dạng tuyến tính của các lôgarit với các hệ số đại số. Nó dương, nên khác $0$. Theo @cor:dbak-products, nó siêu việt.
:::

::: solution exr:dbak-pi-log-two
Với $\log(-1) = i\pi$, ta có $\pi + \log2 = -i\log(-1) + 1 \cdot \log2$. Các hệ số $-i$ và $1$ là số đại số, và số này dương. Theo @cor:dbak-products, nó siêu việt.
:::

::: solution exr:dbak-reduction-fails
Với số nguyên $k$ và số thực $x$, ta có $\lVert kx\rVert \leq \lvert k\rvert\lVert x\rVert$: nếu $x = p + e$ với số nguyên $p$ và $\lvert e\rvert = \lVert x\rVert$, thì $kx = kp + ke$. Cộng thêm số nguyên $aq$ không làm thay đổi khoảng cách. Vậy
$$ \lVert\nu q\rVert = \lVert aq + b\tau q\rVert = \lVert b\tau q\rVert \leq \lvert b\rvert\lVert\tau q\rVert \leq M\lVert\tau q\rVert , $$
và $\varepsilon \leq 0$.

Nếu $-M \leq b \leq 0$, thì $n = -b$ và $m = a$ cho $n\tau - m + \nu = -b\tau - a + a + b\tau = 0$. Đây là một nghiệm thật với $0 \leq n \leq M$, với mọi $A$ và $B$. Không bổ đề nào có thể loại nó.
:::

::: solution exr:dbak-powers-diverge
Ta dùng @thm:dbak-quantitative (phát biểu mà không chứng minh) với $\alpha_1 = 2$, $\alpha_2 = 3$ và các lôgarit thực. Định lý cho một số $C > 0$ tính được sao cho $\lvert\Lambda\rvert > B^{-C}$ với $\Lambda = a\log2 - b\log3 \neq 0$ và $\max(a, b) \leq B$. Nếu $a = 0$ hoặc $b = 0$, thì $\lvert2^a - 3^b\rvert$ là $3^b - 1$ hoặc $2^a - 1$, và khẳng định đúng. Vậy cho $a, b \geq 1$ và $B = \max(a, b) \geq 2$. Khi đó $\Lambda \neq 0$.

Cho $X = \max(2^a, 3^b)$. Lũy thừa nhỏ hơn là $Xe^{-\lvert\Lambda\rvert}$, nên $\lvert2^a - 3^b\rvert = X(1 - e^{-\lvert\Lambda\rvert})$. Với $0 < x \leq 1$, ta có $1 - e^{-x} \geq x - \frac{x^2}2 \geq \frac x2$, và với $x > 1$, ta có $1 - e^{-x} > \frac12$. Ngoài ra $X \geq 2^B$. Do đó
$$ \lvert2^a - 3^b\rvert \geq \frac12 X\min(1, \lvert\Lambda\rvert) > \frac12 2^BB^{-C} . $$
Vế phải tiến tới $\infty$ cùng với $B$. Kết quả này hữu hiệu: với $K$ cho trước, ta có thể tính $B_0$ sao cho $\lvert2^a - 3^b\rvert > K$ với $\max(a, b) \geq B_0$.
:::

::: solution exr:dbak-constant-shape
Phần 3 của @prop:dbak-height-rules cho $\log\lvert\alpha\rvert \geq -d\,h(\alpha)$. Áp dụng nó cả cho $\frac1\alpha$, với $h(\frac1\alpha) = h(\alpha)$: khi đó $\log\lvert\alpha\rvert \leq d\,h(\alpha)$. Vậy $\lvert\log\alpha_n\rvert \leq d\,h(\alpha_n)$, và ta có thể lấy
$$ A_n = \max(d\,h(\alpha_n), 0.16) \leq d\max(1, h(\alpha_n)) . $$
Các $A_i$ khác cố định. Vậy @eq:dbak-matveev cho khẳng định với
$$ C = 1.4 \cdot 30^{n+3} \cdot n^{4.5} \cdot d^3(1 + \log d)A_1\cdots A_{n-1} , $$
và số này không phụ thuộc vào $\alpha_n$ và các $b_i$.

Với $\alpha_n = \alpha^k$ và $b_n = 1$, độ cao là $h(\alpha^k) = k\,h(\alpha)$, và cận có thừa số $k$. Với $\alpha_n = \alpha$ và $b_n = k$, thừa số là $\max(1, h(\alpha))$, và $k$ chỉ xuất hiện qua $1 + \log B$ với $B \geq k$. Với $k$ lớn, cách đọc thứ hai tốt hơn nhiều: $\log k$ thay cho $k$.
:::

::: solution exr:dbak-nonreciprocal
Gọi $a_d$ là hệ số cao nhất và $a_0 = P(0)$. Khi đó $M(P) \geq \lvert a_d\rvert$. Như trong lời giải của @exr:dbak-height-inverse, ta có $M(P^*) = M(P)$, và $P^*$ có hệ số cao nhất $a_0$, nên $M(P) \geq \lvert a_0\rvert$. Nếu $\lvert a_d\rvert \geq 2$ hoặc $\lvert a_0\rvert \geq 2$, thì $M(P) \geq 2 > \frac{\sqrt5}2$. Vậy cho $\lvert a_d\rvert = \lvert a_0\rvert = 1$. Thay $P$ bằng $-P$ không làm thay đổi gì, nên cho $a_d = 1$. Khi đó $P = \prod(x - \alpha_i)$, $P^*(z) = \prod(1 - \alpha_iz)$ và $\prod\lvert\alpha_i\rvert = 1$.

*Chuỗi lũy thừa.* Đa thức $P^*$ có các hệ số nguyên và $P^*(0) = 1$. Vậy $1/P^*$ là một chuỗi lũy thừa với các hệ số nguyên, và $f = a_0P/P^*$ cũng vậy. Số hạng tự do của nó là $a_0^2 = 1$. Nếu $f = 1$, thì $P^* = a_0P = \pm P$, và điều này đã bị loại. Vậy $f = 1 + a_kz^k + \dots$ với $k \geq 1$ và một số nguyên $a_k \neq 0$.

*Thương.* Các nghiệm đi thành từng cặp liên hợp, vì $P$ có hệ số thực. Vì thế, xét một tích các thừa số $1 - \alpha_iz$ trên một tập nghiệm đóng với phép liên hợp. Tích này không đổi nếu $\alpha_i$ được thay bằng $\overline{\alpha_i}$. Với $\lvert\alpha\rvert = 1$, ta có $1 - \alpha z = -\alpha(z - \overline\alpha)$, nên các nghiệm trên đường tròn cho một hằng số $\kappa = \prod(-\alpha_i)$ với $\lvert\kappa\rvert = 1$ trong $P^*/P$. Đặt
$$ g(z) = \frac{a_0}\kappa\prod_{\lvert\alpha_i\rvert < 1}\frac{z - \alpha_i}{1 - \overline{\alpha_i}z}, \qquad h(z) = \prod_{\lvert\alpha_i\rvert > 1}\frac{1 - \overline{\alpha_i}z}{z - \alpha_i} . $$
Khi đó $f = g/h$ ở gần $0$. Cả hai hàm chỉnh hình trong một hình tròn có bán kính lớn hơn $1$. Trên đường tròn đơn vị, $\lvert1 - \overline\alpha z\rvert = \lvert\overline z - \overline\alpha\rvert = \lvert z - \alpha\rvert$, nên $\lvert g\rvert = \lvert h\rvert = 1$ ở đó. Tại $0$,
$$ \lvert g(0)\rvert = \prod_{\lvert\alpha_i\rvert < 1}\lvert\alpha_i\rvert = \prod_{\lvert\alpha_i\rvert > 1}\frac1{\lvert\alpha_i\rvert} = \lvert h(0)\rvert = \frac1{M(P)} , $$
vì $\prod\lvert\alpha_i\rvert = 1$.

*Các hệ số.* Viết $g = \sum g_jz^j$ và $h = \sum h_jz^j$. Từ $g = fh$, ta được $g_j = h_j$ với $j < k$ và $g_k = h_k + a_kh_0$. Vì $\lvert a_k\rvert \geq 1$, ta có $\lvert g_k - h_k\rvert \geq \lvert h_0\rvert = \frac1M$, nên một trong hai số $\lvert g_k\rvert, \lvert h_k\rvert$ ít nhất bằng $\frac1{2M}$. Với hàm tương ứng $u$, đẳng thức Parseval cho
$$ \lvert u_0\rvert^2 + \lvert u_k\rvert^2 \leq \sum_j\lvert u_j\rvert^2 = \int_0^1\lvert u(e^{2\pi it})\rvert^2\,dt = 1 . $$
Vậy $\frac1{M^2} + \frac1{4M^2} \leq 1$, và $M(P) \geq \frac{\sqrt5}2$.
:::

::: solution exr:dbak-alternating
*Phương trình.* Cho $N$ có $m \geq 2$ chữ số $abab\dots$ với $a \neq b$ và $a \geq 1$, và cho $w = 10a + b$. Nếu $m$ chẵn, thì $N = w\frac{10^m - 1}{99}$. Nếu $m$ lẻ, thì $N = 10w\frac{10^{m-1} - 1}{99} + a$. Trong cả hai trường hợp,
$$ 99N = w \cdot 10^m - w', \qquad w' = w \ (m \text{ chẵn}), \quad w' = 10b + a \ (m \text{ lẻ}) . $$
Cho $F_n = N$. Với $\sqrt5F_n = \varphi^n - \psi^n$, ta được
$$ \Gamma = \varphi^n10^{-m}\frac{99}{w\sqrt5} - 1 = 10^{-m}\Bigl(\frac{99\psi^n}{w\sqrt5} - \frac{w'}w\Bigr) . $$
Với $n \geq 8$, ta có $\frac{99}{\sqrt5}\varphi^{-8} = 0.942\ldots < 1 \leq w'$, nên $\Gamma \neq 0$. Thương $\frac{w'}w$ không quá $\frac{91}{19}$, nên $\lvert\Gamma\rvert < 5 \cdot 10^{-m}$. Từ $10^m > F_n > (\varphi^n - 1)/\sqrt5$, ta được $\lvert\Gamma\rvert < 12\varphi^{-n}$ với $n \geq 20$.

*Cận ban đầu.* Lấy $K = \mathbb{Q}(\sqrt5)$, $d = 2$, các số $\varphi$, $10$ và $\frac{99}{w\sqrt5}$, và các số mũ $n$, $-m$ và $1$, với $B = n$. Như trong @ex:dbak-fibonacci, $A_1 = \log\varphi$ và $A_2 = 2\log10$. Bình phương của số thứ ba là $\frac{9801}{5w^2}$. Ở đây $9801 = 3^4 \cdot 11^2$, và mẫu số lớn nhất là $5 \cdot 98^2 = 48020$, nguyên tố cùng nhau với $9801$. Vậy $2h \leq \log48020$, và được phép lấy $A_3 = \log48020$ theo bất đẳng thức $\lvert\log\alpha\rvert \leq d\,h(\alpha)$ của @exr:dbak-constant-shape. Ở đây @thm:dbak-matveev với $n = 3$ cho hằng số $C = 2.3164\ldots \cdot 10^{13}$ và
$$ n\log\varphi - \log12 < C(1 + \log n) . $$
Với $n = 2 \cdot 10^{15}$, vế trái là $9.62 \cdot 10^{14}$ và vế phải là $8.39 \cdot 10^{14}$. Vậy $n < 2 \cdot 10^{15}$.

*Phép rút gọn.* Vì $\lvert\Gamma\rvert < 0.005$, số $\Lambda = \log(1 + \Gamma)$ thỏa mãn $\lvert\Lambda\rvert < 12.1\varphi^{-n}$. Sau khi chia cho $\log10$, ta được
$$ \lvert n\tau - m + \nu\rvert < 6\varphi^{-n}, \qquad \tau = \frac{\log\varphi}{\log10}, \quad \nu = \frac{\log(99/(w\sqrt5))}{\log10} . $$
Với mỗi số $w$ trong $81$ số, hàm `TwoDigits` của gói dùng @lem:dbak-reduction với $M = 2 \cdot 10^{15}$, $A = 6$ và $B = \varphi$. Hàm lấy phân số hội tụ đầu tiên có $q > 6M$, và lấy phân số tiếp theo nếu $\varepsilon \leq 0$. Cận lớn nhất là $n \leq 99$.

*Bảng.* Hàm `Alternating` kiểm tra $F_n$ với $n \leq 99$. Các số Fibonacci có ít nhất hai chữ số và có dạng $abab\dots$, $a \neq b$, là $13$, $21$, $34$ và $89$.
:::

::: solution exr:dbak-two-logs
*Đưa về một dạng.* Nếu $b_2 = 0$, thì $\lvert\Lambda\rvert = \lvert b_1\rvert\lvert\log\alpha_1\rvert \geq \lvert\log\alpha_1\rvert > 0$, vì $\alpha_1 \neq 1$. Trường hợp $b_1 = 0$ cũng như vậy. Vậy cho $b_1, b_2 \neq 0$, và đặt $\beta = \frac{b_1}{b_2}$ và $\Lambda_0 = \beta\log\alpha_1 - \log\alpha_2$. Khi đó $\lvert\Lambda\rvert = \lvert b_2\rvert\lvert\Lambda_0\rvert \geq \lvert\Lambda_0\rvert$, và chỉ cần chặn dưới $\lvert\Lambda_0\rvert$. Nếu $\lvert\Lambda_0\rvert > 1$, không có gì phải chứng minh. Vậy cho $\lvert\Lambda_0\rvert \leq 1$. Khi đó $\lvert\beta\rvert \leq (1 + \lvert\log\alpha_2\rvert)/\lvert\log\alpha_1\rvert$.

Cho $K = \mathbb{Q}(\alpha_1, \alpha_2)$ có bậc $d$, và cho $D \geq 1$ là một số nguyên sao cho $D\alpha_1$ và $D\alpha_2$ là các số nguyên đại số. Trong lời giải này, $c \geq 1$ là ký hiệu cho một số chỉ phụ thuộc vào $\alpha_1$ và $\alpha_2$. Nó không phụ thuộc vào $b_1$, $b_2$, $B$ hay $N$. Cận cho $\beta$ là $\lvert\beta\rvert \leq c$. Mẫu số của $\beta$ không quá $B$.

*Các tham số.* Cho $N$ là một số nguyên lớn với $\log B \leq N$. Cho $L = \lfloor N^{15/8}\rfloor$, $J_1 = 80$, $S_J = N^{1 + J/16}$ và $T_J = N^2/2^J$, như trong @sec:dbak-extrapolation với $n = 2$. Ta chứng tỏ: nếu $\lvert\Lambda_0\rvert \leq \exp(-N^{17/2})$, thì có mâu thuẫn.

*Các hàm.* Với $\lambda = (\lambda_1, \lambda_2)$ và $0 \leq \lambda_i \leq L$, đặt $\gamma(\lambda) = \lambda_1 + \lambda_2\beta$. Lấy các số nguyên $p(\lambda)$, và với các số nguyên $m \geq 0$, đặt
$$ \varphi_m(z) = \sum_\lambda p(\lambda)\gamma(\lambda)^me^{\gamma(\lambda)z\log\alpha_1}, \qquad \psi_m(l) = \sum_\lambda p(\lambda)\gamma(\lambda)^m\alpha_1^{\lambda_1l}\alpha_2^{\lambda_2l} . $$
Hàm $\varphi_m$ là hàm nguyên với $\varphi_m' = \log\alpha_1 \cdot \varphi_{m+1}$. Số $\psi_m(l)$ nằm trong $K$ với các số nguyên $l \geq 0$. Vì $\beta\log\alpha_1 = \log\alpha_2 + \Lambda_0$, ta có
$$ \varphi_m(l) - \psi_m(l) = \sum_\lambda p(\lambda)\gamma(\lambda)^m\alpha_1^{\lambda_1l}\alpha_2^{\lambda_2l}\bigl(e^{\lambda_2l\Lambda_0} - 1\bigr) . $$

*Các ước lượng.* Cho $\lvert p(\lambda)\rvert \leq e^{cN^3}$, $m \leq N^2$ và $l \leq N^6$. Ta có $\lvert\gamma(\lambda)\rvert \leq cL$, nên $\lvert\gamma(\lambda)^m\rvert \leq e^{cN^3}$, và như trong @lem:dbak-values:

1. $\lvert\varphi_m(z)\rvert \leq \exp(c(N^3 + L\lvert z\rvert))$ với mọi $z$.
2. $b_2^mD^{2Ll}\psi_m(l)$ là một số nguyên đại số, và các liên hợp của nó không quá $\exp(c(N^3 + Ll))$. Thừa số $b_2^m$ không quá $B^{N^2} \leq e^{N^3}$. Theo @lem:dgsc-liouville, hoặc $\psi_m(l) = 0$, hoặc $\lvert\psi_m(l)\rvert \geq \exp(-c(N^3 + Ll))$.
3. $\lvert\lambda_2l\Lambda_0\rvert \leq LN^6\lvert\Lambda_0\rvert \leq 1$, và $\lvert e^x - 1\rvert \leq 2\lvert x\rvert$ với $\lvert x\rvert \leq 1$. Vậy $\lvert\varphi_m(l) - \psi_m(l)\rvert \leq \delta$ với $\delta = \exp(cN^{63/8})\lvert\Lambda_0\rvert$, vì $Ll \leq N^{63/8}$.

*Hàm phụ trợ.* Các phương trình $\psi_m(l) = 0$ với $0 \leq m \leq N^2$ và $1 \leq l \leq N$ là nhiều nhất $2N^3$ phương trình tuyến tính trên $K$ với $(L + 1)^2 > N^{15/4}$ ẩn $p(\lambda)$. Sau khi nhân với $b_2^mD^{2LN}$, các hệ số của chúng là các số nguyên đại số có nhà không quá $\exp(cN^3)$. Với $N$ lớn, ta có $N^{15/4} \geq 4dN^3$. Khi đó @cor:dgsc-siegel-number-field cho các số nguyên $p(\lambda)$, không cùng bằng không, với $\lvert p(\lambda)\rvert \leq e^{cN^3}$.

*Phép ngoại suy.* Bằng quy nạp theo $J \leq J_1$, ta chứng tỏ rằng $\psi_m(l) = 0$ với $m \leq T_J$ và $1 \leq l \leq S_J$. Với $J = 0$, đây là cách chọn các $p(\lambda)$. Cho $J < J_1$, cho $m \leq T_{J+1}$ và $S_J < l \leq S_{J+1}$, và đặt $f = \varphi_m$, $S = \lfloor S_J\rfloor$, $T = \lfloor T_{J+1}\rfloor + 1$ và $E(z) = \prod_{k=1}^S(z - k)^T$. Với $j < T$, ta có $m + j \leq T_J$, nên theo giả thiết quy nạp và ước lượng 3,
$$ \lvert f^{(j)}(k)\rvert = \lvert\log\alpha_1\rvert^j\lvert\varphi_{m+j}(k)\rvert \leq c^j\delta \qquad (1 \leq k \leq S) . $$
Bây giờ nguyên lý môđun cực đại được thay bằng định lý thặng dư. Cho $\rho = N^{1 + (J+2)/16} \geq 2S_{J+1}$. Hàm $f(z)/((z - l)E(z))$ có các cực điểm tại $l$ và tại $1, \dots, S$ bên trong đường tròn $\lvert z\rvert = \rho$. Vậy
$$ \frac{f(l)}{E(l)} = \frac1{2\pi i}\oint_{\lvert z\rvert = \rho}\frac{f(z)\,dz}{(z - l)E(z)} - \sum_{k=1}^S\frac1{2\pi i}\oint_{\lvert z - k\rvert = 1/2}\frac{f(z)\,dz}{(z - l)E(z)} . $$
Ở gần $k$, viết $f = P_k + R_k$, trong đó $P_k$ là đa thức Taylor bậc nhỏ hơn $T$ tại $k$. Khi đó $R_k/((z - l)E)$ chỉnh hình trong hình tròn $\lvert z - k\rvert \leq \frac12$, nên chỉ $P_k$ đóng góp vào tích phân nhỏ. Trên đường tròn này, $\lvert P_k\rvert \leq Tc^T\delta$, $\lvert z - l\rvert \geq \frac12$ và $\lvert E(z)\rvert \geq 2^{-ST}$. Vậy tích phân nhỏ không quá $Tc^T2^{ST}\delta$. Trên đường tròn lớn, $\lvert E(l)/E(z)\rvert \leq (2N^{-1/16})^{ST}$ như trong @eq:dbak-ratio, và $\lvert z - l\rvert \geq \frac\rho2$. Với $\lvert E(l)\rvert \leq S_{J+1}^{ST}$, ta được
$$ \lvert f(l)\rvert \leq 2\bigl(2N^{-1/16}\bigr)^{ST}\max_{\lvert z\rvert = \rho}\lvert f(z)\rvert + S_{J+1}^{ST}STc^T2^{ST}\delta . $$
Cho $X = N^{3 + J/16}$. Như trong @sec:dbak-extrapolation, $ST \geq X/2^{J+2}$, $L\rho \leq X$, và ước lượng 1 cho $\max\lvert f\rvert \leq e^{cX}$. Trong số hạng thứ nhất, $(2N^{-1/16})^{ST} \leq \exp(-c'X\log N)$ với một hằng số $c' > 0$. Vì $ST \leq N^8$ và $S_{J+1} \leq N^6$, số hạng thứ hai không quá $\exp(cN^8\log N)\delta$. Vậy
$$ \lvert\psi_m(l)\rvert \leq \lvert f(l)\rvert + \delta \leq 2\exp(cX - c'X\log N) + \exp(cN^8\log N)\delta . $$
Mặt khác, $N^3 + Ll \leq N^3 + LS_{J+1} \leq 2X$. Vậy theo ước lượng 2, một số $\psi_m(l)$ khác không thỏa mãn $\lvert\psi_m(l)\rvert \geq \exp(-2cX)$. Với $N$ lớn, số hạng thứ nhất nhỏ hơn một nửa của số này, vì $\log N$ tăng. Ngoài ra $\exp(cN^8\log N)\delta \leq \exp(cN^8\log N + cN^{63/8} - N^{17/2})$, và với $N$ lớn, số này nhỏ hơn $e^{-N^8}$. Vì $X \leq N^{127/16}$, nó nhỏ hơn một nửa của $\exp(-2cX)$ với $N$ lớn. Vậy $\psi_m(l) = 0$.

*Kết thúc.* Sau $J_1 = 80$ bước, $\psi_0(l) = 0$ với $1 \leq l \leq S_{80} = N^6$. Các số $a_\lambda = \alpha_1^{\lambda_1}\alpha_2^{\lambda_2}$ phân biệt, vì $\alpha_1$ và $\alpha_2$ độc lập nhân tính, và chúng khác $0$. Vì $\psi_0(l) = \sum_\lambda p(\lambda)a_\lambda^l$ và $(L + 1)^2 \leq N^6$, @lem:dbak-exponential với các đa thức hằng cho $p(\lambda) = 0$ với mọi $\lambda$. Điều này mâu thuẫn với cách chọn các $p(\lambda)$.

*Hằng số.* Cho $N_0$ là một số tính được sao cho mọi điều kiện “với $N$ lớn” ở trên đều đúng với $N \geq N_0$. Lấy $N = \max(N_0, \lceil\log B\rceil)$. Khi đó $\lvert\Lambda_0\rvert > \exp(-N^{17/2})$. Vì $\log B \geq \log3 > 1$, ta có $N \leq (N_0 + 2)\log B$, nên
$$ \lvert\Lambda\rvert \geq \lvert\Lambda_0\rvert > \exp\bigl(-(N_0 + 2)^{17/2}(\log B)^{17/2}\bigr) \geq e^{-C(\log B)^9} $$
với mỗi $C \geq (N_0 + 2)^{17/2}$. Nếu $b_1 = 0$ hoặc $b_2 = 0$, thì $\lvert\Lambda\rvert$ ít nhất bằng số nhỏ hơn trong hai số $\lvert\log\alpha_i\rvert$. Vậy lấy $C$ là số lớn nhất trong $(N_0 + 2)^{17/2}$ và hai số $\bigl\lvert\log\lvert\log\alpha_i\rvert\bigr\rvert$. Chứng minh cho số mũ $\frac{17}2$, và ít bước hơn sẽ cho một số mũ nhỏ hơn.
:::

::: solution exr:dbak-near-powers
Cho $0 < \lvert2^a - 3^b\rvert < 100$. Nếu $a = 0$, thì $3^b - 1 < 100$ và $b \leq 4$. Nếu $b = 0$, thì $2^a - 1 < 100$ và $a \leq 6$. Vậy cho $a, b \geq 1$, và trước hết cho $b \geq 6$.

*Dạng tuyến tính.* Cho $\Lambda = b\log3 - a\log2$ và $X = \max(2^a, 3^b)$. Như trong lời giải của @exr:dbak-powers-diverge, $X(1 - e^{-\lvert\Lambda\rvert}) < 100$, nên $1 - e^{-\lvert\Lambda\rvert} < 100 \cdot 3^{-b} \leq 0.138$. Khi đó $\lvert\Lambda\rvert < 0.149$, và $1 - e^{-x} \geq x(1 - \frac x2) \geq 0.92x$ với $0 \leq x \leq 0.149$ cho
$$ \lvert\Lambda\rvert < 120 \cdot 3^{-b} . $$

*Cận ban đầu.* Trong @thm:dbak-two-logs, lấy $\alpha_1 = 2$, $\alpha_2 = 3$, $b_1 = a$, $b_2 = b$ và $d = 1$. Khi đó $a_1 = 1$ và $a_2 = \log3$, và
$$ \log\lvert\Lambda\rvert \geq -24.34\log3\,\bigl(\max(\log b' + 0.14, 21)\bigr)^2, \qquad b' = \frac a{\log3} + b . $$
Từ $\lvert\Lambda\rvert < 0.149$ và $b \geq 6$, ta được $a < 1.63b$, nên $b' < 2.5b$. Nếu $\log b' + 0.14 \leq 21$, thì $b\log3 < \log120 + 24.34\log3 \cdot 441$, nên $b < 10739$. Nếu không, $b > e^{20.8}/2.5 > 4 \cdot 10^8$, và khi đó $b\log3$ lớn hơn nhiều so với $26.8(\log(2.5b) + 0.14)^2$. Điều này không thể xảy ra. Vậy $b < 11000$.

*Phép rút gọn.* Các phân số hội tụ của $\frac{\log3}{\log2}$ có các mẫu số $1, 1, 2, 5, 12, 41, 53, 306, 665, 15601, \dots$. Với $1 \leq q < 15601$, ta có $\lvert q\frac{\log3}{\log2} - p\rvert \geq \lvert665\frac{\log3}{\log2} - 1054\rvert$ với mọi số nguyên $p$, theo @thm:cfr-best-approximation. Vậy với $b < 15601$,
$$ \lvert\Lambda\rvert \geq \lvert665\log3 - 1054\log2\rvert = 4.365\ldots \cdot 10^{-5} . $$
Cùng với $\lvert\Lambda\rvert < 120 \cdot 3^{-b}$, điều này cho $3^b < 2.75 \cdot 10^6$, nên $b \leq 13$.

*Bảng.* Với $b \leq 13$ và $2^a < 3^{13} + 100$, chương trình `NearPowers` liệt kê mọi cặp. Có $36$ cặp $(a, b)$:

| $b$ | $a$ với $0 < \lvert2^a - 3^b\rvert < 100$ |
| --- | --- |
| $0$ | $1, 2, 3, 4, 5, 6$ |
| $1$ | $0, 1, 2, 3, 4, 5, 6$ |
| $2$ | $0, 1, 2, 3, 4, 5, 6$ |
| $3$ | $0, 1, 2, 3, 4, 5, 6$ |
| $4$ | $0, 1, 2, 3, 4, 5, 6, 7$ |
| $5$ | $8$ |

Không có $b$ nào từ $6$ đến $13$ xuất hiện. Cặp có các lũy thừa lớn nhất là $2^8 - 3^5 = 13$.
:::
