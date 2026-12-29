---
title: "Lời giải"
source: content/G26-convex-geometry/05-brunn-minkowski/solutions.md
source_hash: "8ed0899e"
translator: agent
reviewed_by: ""
---

::: solution exr:brmk-discs
Cho $a \in B(x, r)$ và $b \in B(y, s)$. Khi đó $|a + b - x - y| \le |a - x| + |b - y| \le r + s$. Ngược lại, cho $|z - x - y| \le r + s$ với $r + s > 0$, và đặt $w = z - x - y$. Khi đó $a = x + \frac{r}{r + s} w$ và $b = y + \frac{s}{r + s} w$ nằm trong hai hình cầu, và $a + b = z$. Khi $r = s = 0$, cả hai vế đều là $\{x + y\}$. Vậy $\operatorname{vol}(B(x, r) + B(y, s))^{1/n} = \kappa_n^{1/n} (r + s)$, và đây là tổng các căn bậc $n$ của hai thể tích.

Cho $Q = [0, a]^2$. Một điểm $z$ nằm trong $Q + rB$ khi và chỉ khi khoảng cách từ nó đến $Q$ không quá $r$. Nếu $z = q + rb$, thì khoảng cách này không quá $|rb| \le r$. Ngược lại, nếu khoảng cách không quá $r$, thì với điểm $q \in Q$ gần nhất, $z - q$ có chuẩn không quá $r$. Gọi $d(\tau)$ là khoảng cách từ $\tau \in \mathbb{R}$ đến $[0, a]$. Khoảng cách từ $z$ đến $Q$ là $(d(z_1)^2 + d(z_2)^2)^{1/2}$. Vậy $Q + rB$ là hợp của $Q$, của bốn hình chữ nhật $a \times r$ (ở đó một trong hai số $d(z_1)$, $d(z_2)$ bằng $0$), và của bốn phần tư hình tròn bán kính $r$ ở các góc. Các mảnh này giao nhau theo các tập có độ đo không, nên
$$ \operatorname{vol}(Q + rB) = a^2 + 4ar + \pi r^2 > a^2 + 2 \sqrt{\pi} \, a r + \pi r^2 = (a + \sqrt{\pi} \, r)^2 $$
với $a, r > 0$, vì $2 \sqrt{\pi} < 3.55 < 4$. Bất đẳng thức là ngặt, và hình vuông và hình tròn không vị tự với nhau.
:::

::: solution exr:brmk-multiplicative
Cho $A, B$ khác rỗng và compact, với $\alpha = \operatorname{vol}(A)^{1/n}$ và $\beta = \operatorname{vol}(B)^{1/n}$. Tổng $A + B$ là tập compact theo @thm:brmk-compact, nên nó đo được.

Nếu $\alpha = 0$, lấy $a \in A$. Khi đó $A + B \supseteq a + B$, nên $\operatorname{vol}(A + B) \ge \operatorname{vol}(B) = (\alpha + \beta)^n$ theo @prop:omeas-dilation. Trường hợp $\beta = 0$ cũng vậy.

Cho $\alpha, \beta > 0$. Đặt $A' = \alpha^{-1} A$ và $B' = \beta^{-1} B$. Theo @prop:omeas-dilation, cả hai có thể tích $1$, và cả hai đều compact. Đặt $t = \beta/(\alpha + \beta)$. Khi đó
$$ (1 - t) A' + t B' = \frac{\alpha}{\alpha + \beta} \cdot \frac{A}{\alpha} + \frac{\beta}{\alpha + \beta} \cdot \frac{B}{\beta} = \frac{1}{\alpha + \beta} (A + B) . $$
Dạng 3 cho $\operatorname{vol}((1 - t) A' + t B') \ge 1^{1 - t} 1^t = 1$. Theo @prop:omeas-dilation, $\operatorname{vol}(A + B) = (\alpha + \beta)^n \operatorname{vol}((1 - t) A' + t B') \ge (\alpha + \beta)^n$. Lấy căn bậc $n$.
:::

::: solution exr:brmk-square-segment
Đặt $u^\perp = (-\sin \theta, \cos \theta)$, và dùng các tọa độ $(\xi, \eta)$ với $x = \xi u^\perp + \eta u$. Đây là một phép quay, nên nó giữ nguyên diện tích (@thm:cvar-linear). Một điểm $q + \lambda u$ với $q \in Q$ và $0 \le \lambda \le \ell$ có cùng tọa độ $\xi$ với $q$. Vậy đường thẳng $\{ \xi = \xi_0 \}$ giao $Q + S$ theo tập $(Q \cap \{ \xi = \xi_0 \}) + [0, \ell] u$. Nếu $Q$ giao đường thẳng này theo một đoạn thẳng có độ dài $L(\xi_0)$, thì $Q + S$ giao nó theo một đoạn thẳng có độ dài $L(\xi_0) + \ell$; nếu không, giao là tập rỗng. Các giá trị $\xi_0$ mà với chúng đường thẳng cắt $Q$ lập thành một khoảng có độ dài $w_Q(u^\perp)$, bề rộng của $Q$ theo hướng $u^\perp$. Theo @thm:fub-fubini,
$$ \operatorname{vol}(Q + S) = \int L(\xi) \, d\xi + \ell \, w_Q(u^\perp) = 1 + \ell \, w_Q(u^\perp) . $$
Hàm tựa của $Q$ là $h_Q(x) = \max(x_1, 0) + \max(x_2, 0)$, nên $w_Q(x) = h_Q(x) + h_Q(-x) = |x_1| + |x_2|$. Ta được $1 + \ell (|\sin \theta| + |\cos \theta|)$.

Bây giờ $(|\sin \theta| + |\cos \theta|)^2 = 1 + |\sin 2\theta|$, nên diện tích nhỏ nhất, bằng $1 + \ell$, khi $S$ song song với một cạnh. Bất đẳng thức chỉ cho $\operatorname{vol}(Q + S)^{1/2} \ge 1 + 0$, vì $\operatorname{vol}(S) = 0$. Nó không thấy độ dài của $S$.
:::

::: solution exr:brmk-difference-examples
Với $Q = [0, 1]^2$, vật thể hiệu là $[0, 1]^2 + [-1, 0]^2 = [-1, 1]^2$, có diện tích $4 = 2^2 \operatorname{vol}(Q)$. Đây là cận dưới, và $Q$ đối xứng qua $(\frac12, \frac12)$.

Với nửa hình tròn $H$ và một vectơ đơn vị $u$: nếu $u_2 \ge 0$ thì điểm $u$ nằm trong $H$, nên khi đó $h_H(u) = 1$. Nếu $u_2 < 0$, giá trị lớn nhất của $\langle x, u \rangle$ trên $H$ là $|u_1|$, đạt tại $(\pm 1, 0)$: với $x \in H$ ta có $\langle x, u \rangle \le x_1 u_1 \le |u_1|$. Vì $h_{-H}(u) = h_H(-u)$, trong cả hai trường hợp
$$ h_{H - H}(u) = h_H(u) + h_H(-u) = 1 + |u_1| = h_B(u) + h_{[-e_1, e_1]}(u) $$
theo @prop:cbod-support-rules. Theo @thm:cbod-support, $H - H = B + [-e_1, e_1]$, tổng của hình tròn và một đoạn thẳng độ dài $2$. Theo @exr:brmk-square-segment, với $B$ thay cho $Q$ và bề rộng $2$ của $B$, diện tích của nó là $\pi + 2 \cdot 2 = \pi + 4$. Với $\operatorname{vol}(H) = \pi/2$,
$$ \frac{\operatorname{vol}(H - H)}{\operatorname{vol}(H)} = 2 + \frac{8}{\pi} \approx 4.546 , $$
và số này nằm giữa $4$ và $6$. Lập luận của @exr:brmk-square-segment áp dụng được cho mọi vật thể lồi thay cho $Q$.
:::

::: solution exr:brmk-ellipsoids
Cho $x \in E_{a + b}$, và đặt $y_i = \frac{a_i}{a_i + b_i} x_i$ và $z_i = \frac{b_i}{a_i + b_i} x_i$. Khi đó $x = y + z$, và $\sum_i y_i^2 / a_i^2 = \sum_i x_i^2 / (a_i + b_i)^2 \le 1$, nên $y \in E_a$. Tương tự, $z \in E_b$. Vậy $E_{a + b} \subseteq E_a + E_b$.

Tập $E_a$ là ảnh của $B$ qua ánh xạ chéo với các phần tử $a_i$ trên đường chéo, nên $\operatorname{vol}(E_a) = \kappa_n \prod_i a_i$ theo @thm:cvar-linear. Áp dụng @lem:brmk-boxes cho các cạnh $a_i$ và $b_i$, ta được
$$ \operatorname{vol}(E_a + E_b)^{1/n} \ge \operatorname{vol}(E_{a + b})^{1/n} = \kappa_n^{1/n} \Big( \prod_i (a_i + b_i) \Big)^{1/n} \ge \operatorname{vol}(E_a)^{1/n} + \operatorname{vol}(E_b)^{1/n} . $$

Hàm tựa của $E_a$ là $h(u) = (\sum_i a_i^2 u_i^2)^{1/2}$: ảnh của $B$ qua một ánh xạ đối xứng $M$ có $h(u) = \max_{|y| \le 1} \langle y, M u \rangle = |M u|$. Với $a = (2, 1)$ và $b = (1, 2)$, tổng $S = E_a + E_b$ có $h_S(e_1) = h_S(e_2) = 3$ và $h_S((1, \pm 1)/\sqrt{2}) = 2 \sqrt{5/2} = \sqrt{10}$. Một hình elip có dạng $c + M(B)$ với $M$ khả nghịch, và $h(u) = \langle c, u \rangle + |M^T u|$. Ở đây $S = -S$, nên $c = 0$, và khi đó $h^2$ là một dạng toàn phương $s_{11} u_1^2 + 2 s_{12} u_1 u_2 + s_{22} u_2^2$. Bốn giá trị trên cho $s_{11} = s_{22} = 9$, rồi $9 + s_{12} = 10$ và $9 - s_{12} = 10$. Điều này không thể xảy ra, nên $S$ không phải là một hình elip.
:::

::: solution exr:brmk-cube-diagonal
Với $0 \le \sigma \le 1$, thiết diện là $\{ x \ge 0 : \sum_i x_i = \sigma \}$, tam giác có các đỉnh $\sigma e_i$ và cạnh $\sigma \sqrt{2}$. Diện tích của nó là $\frac{\sqrt{3}}{4} \cdot 2 \sigma^2 = \frac{\sqrt{3}}{2} \sigma^2$. Với $1 \le \sigma \le 2$, ta lấy tam giác này và bỏ đi ba phần có $x_i > 1$. Mỗi phần là một ảnh tịnh tiến của tam giác ứng với $\sigma - 1$, và không có hai phần nào giao nhau, vì $x_i, x_j > 1$ đòi hỏi $\sigma > 2$. Với $2 \le \sigma \le 3$, ánh xạ $x \mapsto (1, 1, 1) - x$ cho $A(\sigma) = A(3 - \sigma)$. Vậy
$$ A(\sigma) = \frac{\sqrt{3}}{2} \begin{cases} \sigma^2 & 0 \le \sigma \le 1 , \\ \sigma^2 - 3(\sigma - 1)^2 & 1 \le \sigma \le 2 , \\ (3 - \sigma)^2 & 2 \le \sigma \le 3 . \end{cases} $$
Thiết diện lớn nhất là lục giác tại $\sigma = \frac32$, có diện tích $\frac{3\sqrt{3}}{4} \approx 1.299$. Mặt phẳng $\sum_i x_i = \sigma$ ở độ cao $s = \sigma/\sqrt{3}$ theo hướng $u = (1, 1, 1)/\sqrt{3}$, nên $\int_0^3 A \, d\sigma = \sqrt{3} \int v \, ds = \sqrt{3} \operatorname{vol}([0, 1]^3) = \sqrt{3}$. Tính tay: $\frac{\sqrt{3}}{2} (\frac13 + \frac43 + \frac13) = \sqrt{3}$.

Căn $\sqrt{A}$ tuyến tính trên $[0, 1]$ và trên $[2, 3]$. Trên $[1, 2]$, nó là căn bậc hai của hàm lõm dương $\frac{\sqrt{3}}{2}(-2\sigma^2 + 6\sigma - 3)$, nên nó lõm. Tại $\sigma = 1$, cả hai mảnh có cùng hệ số góc $(\sqrt{3}/2)^{1/2}$, và tại $\sigma = 2$ cũng vậy do tính đối xứng. Một hàm lõm trên mỗi mảnh và có đạo hàm liên tục là hàm lõm, vì đạo hàm của nó giảm.

Chương trình dùng `SectionArea(C, u, sigma/math.Sqrt(3))` với tám đỉnh `C` của hình lập phương, tại $\sigma = 0, 0.1, \dots, 3$. Trên máy thử của chúng tôi, nó in ra:

```text
max error 6.66e-16
A(1.5) = 1.299038
trapezoid integral 1.732051, sqrt(3) = 1.732051
least second difference of sqrt(A) -6.66e-16
```

Các sai phân cấp hai $2\sqrt{A(\sigma)} - \sqrt{A(\sigma - 0.1)} - \sqrt{A(\sigma + 0.1)}$ không âm nếu bỏ qua sai số làm tròn, đúng như tính lõm đòi hỏi; chúng bằng $0$ ở nơi $\sqrt{A}$ tuyến tính. Ở đây quy tắc hình thang cho kết quả chính xác, vì $A''$ có tích phân $0$ trên $[0, 3]$ và $A$ là đa thức bậc hai trên mỗi mảnh.
:::

::: solution exr:brmk-sum-twice
Theo @exr:cbod-dilates, $2K = K + K$. Theo @prop:cbod-support-rules, $h_K + h_L = h_{K + L} = h_{2K} = 2 h_K$, nên $h_L = h_K$, và $L = K$ theo @thm:cbod-support.

Với $B = \{0, 1\}$, ta được $[0, 1] + B = [0, 1] \cup [1, 2] = [0, 2] = 2[0, 1]$. Vậy kết quả cần $L$ lồi.
:::

::: solution exr:brmk-determinant
Theo định lý phổ, $P = U \Lambda U^T$ với $U$ trực giao và $\Lambda$ là ma trận chéo có các phần tử chéo dương. Đặt $P^{1/2} = U \Lambda^{1/2} U^T$, một ma trận đối xứng xác định dương có bình phương bằng $P$. Ma trận $C = P^{-1/2} R P^{-1/2}$ đối xứng và xác định dương, nên $C = V \operatorname{diag}(d_1, \dots, d_n) V^T$ với $V$ trực giao và mọi $d_i > 0$. Bây giờ $P + R = P^{1/2} (I + C) P^{1/2}$ và $R = P^{1/2} C P^{1/2}$, nên
$$ \det(P + R) = \det(P) \prod_i (1 + d_i) , \qquad \det(R) = \det(P) \prod_i d_i . $$
Theo @lem:brmk-boxes cho các cạnh $1, \dots, 1$ và $d_1, \dots, d_n$,
$$ \Big( \prod_i (1 + d_i) \Big)^{1/n} \ge 1 + \Big( \prod_i d_i \Big)^{1/n} . $$
Nhân với $\det(P)^{1/n}$. Dấu bằng xảy ra khi và chỉ khi $(1, \dots, 1) = \lambda d$, tức là khi mọi $d_i$ bằng cùng một số $\mu > 0$. Khi đó $C = \mu I$ và $R = \mu P$.

Ellipsoid $E_P = \{ \langle P^{-1} x, x \rangle \le 1 \}$ bằng $P^{1/2} B$, có $h_{E_P}(u) = |P^{1/2} u| = \langle P u, u \rangle^{1/2}$ và thể tích $\kappa_n \det(P)^{1/2}$. Vì $(\alpha + \beta)^{1/2} \le \alpha^{1/2} + \beta^{1/2}$, ta được $h_{E_{P + R}} \le h_{E_P} + h_{E_R}$, nên $E_{P + R} \subseteq E_P + E_R$ (@prop:cbod-support-rules). Bất đẳng thức chặn dưới thể tích của tập lớn hơn $E_P + E_R$. Nó không nói gì về tập nhỏ hơn $E_{P + R}$, nên nó không cho cận nào cho $\det(P + R)$.
:::

::: solution exr:brmk-lean-boxes
Trên giấy. Với các đoạn, $[a + c, b + d] \subseteq [a, b] + [c, d]$: với $z$ thuộc vế trái, $x = \min(b, z - c)$ nằm trong $[a, b]$ và $z - x = \max(z - b, c)$ nằm trong $[c, d]$. Vậy thể tích của tổng ít nhất là $(b + d) - (a + c) = (b - a) + (d - c)$. Với các hộp, chứng minh của @lem:brmk-boxes áp dụng bất đẳng thức giữa các trung bình cho các số $a_i/(a_i + b_i)$ và cho các số $b_i/(a_i + b_i)$, với các trọng số $1/n$, rồi cộng hai cận lại.

```lean
import Mathlib
open MeasureTheory Pointwise

theorem g26_brmk_intervals {a b c d : ℝ} (hab : a ≤ b) (hcd : c ≤ d) :
    volume (Set.Icc a b) + volume (Set.Icc c d) ≤ volume (Set.Icc a b + Set.Icc c d) := by
  have hsub : Set.Icc (a + c) (b + d) ⊆ Set.Icc a b + Set.Icc c d := by
    rintro z ⟨hz1, hz2⟩
    refine ⟨min b (z - c), ⟨le_min hab (by linarith), min_le_left _ _⟩,
      z - min b (z - c), ⟨?_, ?_⟩, by ring⟩
    · have := min_le_right b (z - c); linarith
    · rcases min_choice b (z - c) with h | h <;> rw [h] <;> linarith
  calc volume (Set.Icc a b) + volume (Set.Icc c d)
      = volume (Set.Icc (a + c) (b + d)) := by
        rw [Real.volume_Icc, Real.volume_Icc, Real.volume_Icc,
          ← ENNReal.ofReal_add (by linarith) (by linarith)]
        congr 1; ring
    _ ≤ _ := measure_mono hsub

theorem g26_brmk_boxes {n : ℕ} (hn : 0 < n) (a b : Fin n → ℝ)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i) :
    (∏ i, a i) ^ (1 / n : ℝ) + (∏ i, b i) ^ (1 / n : ℝ)
      ≤ (∏ i, (a i + b i)) ^ (1 / n : ℝ) := by
  have hab : ∀ i, 0 < a i + b i := fun i => add_pos (ha i) (hb i)
  have hw : ∑ _i : Fin n, (1 / n : ℝ) = 1 := by
    simp [Finset.sum_const, Finset.card_univ]
    field_simp
  have amgm : ∀ z : Fin n → ℝ, (∀ i, 0 ≤ z i) →
      (∏ i, z i) ^ (1 / n : ℝ) ≤ ∑ i, (1 / n : ℝ) * z i := by
    intro z hz
    rw [← Real.finsetProd_rpow _ _ (fun i _ => hz i)]
    exact Real.geom_mean_le_arith_mean_weighted Finset.univ (fun _ => 1 / n) z
      (fun _ _ => by positivity) hw (fun i _ => hz i)
  have hP : 0 < (∏ i, (a i + b i)) ^ (1 / n : ℝ) :=
    Real.rpow_pos_of_pos (Finset.prod_pos fun i _ => hab i) _
  have key : ∀ c : Fin n → ℝ, (∀ i, 0 < c i) →
      (∏ i, c i) ^ (1 / n : ℝ) / (∏ i, (a i + b i)) ^ (1 / n : ℝ)
        ≤ ∑ i, (1 / n : ℝ) * (c i / (a i + b i)) := by
    intro c hc
    rw [← Real.div_rpow (Finset.prod_nonneg fun i _ => (hc i).le)
      (Finset.prod_nonneg fun i _ => (hab i).le), ← Finset.prod_div_distrib]
    exact amgm _ fun i => div_nonneg (hc i).le (hab i).le
  have hsum : ∑ i, (1 / n : ℝ) * (a i / (a i + b i))
      + ∑ i, (1 / n : ℝ) * (b i / (a i + b i)) = 1 := by
    rw [← Finset.sum_add_distrib]
    calc ∑ i, ((1 / n : ℝ) * (a i / (a i + b i)) + (1 / n : ℝ) * (b i / (a i + b i)))
        = ∑ _i : Fin n, (1 / n : ℝ) := Finset.sum_congr rfl fun i _ => by
          rw [← mul_add, ← add_div, div_self (hab i).ne', mul_one]
      _ = 1 := hw
  have h1 := key a ha
  have h2 := key b hb
  rw [div_le_iff₀ hP] at h1 h2
  nlinarith
```

Trong định lý thứ nhất, `hsub` là bao hàm giữa các đoạn, và `measure_mono` biến nó thành cận. Bước `calc` tính ba độ dài bằng `Real.volume_Icc`. Trong định lý thứ hai, `amgm` là bất đẳng thức giữa các trung bình với các trọng số $1/n$, `key` áp dụng nó cho các thương $c_i/(a_i + b_i)$, và `hsum` cộng hai tổng có trọng số thành $1$.
:::

::: solution exr:brmk-square-overlap
Phần giao là $Q \cap (Q + x) = \prod_{i = 1}^2 [\max(0, x_i), \min(1, 1 + x_i)]$, và mỗi thừa số có độ dài $1 - |x_i|$ khi $|x_i| \le 1$. Vậy $f(x) = (1 - |x_1|)(1 - |x_2|)$ trên $[-1, 1]^2 = Q - Q$. Theo @thm:fub-fubini, $\int f = \big( \int_{-1}^1 (1 - |\tau|) \, d\tau \big)^2 = 1 = \operatorname{vol}(Q)^2$.

Với các số $\alpha, \beta, \alpha', \beta' \ge 0$, ta có $\sqrt{(\alpha + \alpha')(\beta + \beta')} \ge \sqrt{\alpha \beta} + \sqrt{\alpha' \beta'}$: sau khi bình phương, bất đẳng thức này trở thành $\alpha \beta' + \alpha' \beta \ge 2 \sqrt{\alpha \beta' \alpha' \beta}$, tức là bất đẳng thức giữa các trung bình. Các hàm $1 - |x_1|$ và $1 - |x_2|$ lõm và không âm trên $Q - Q$. Với $x, y \in Q - Q$ và $0 \le t \le 1$, lấy $\alpha = (1 - t)(1 - |x_1|)$, $\beta = (1 - t)(1 - |x_2|)$, $\alpha' = t(1 - |y_1|)$ và $\beta' = t(1 - |y_2|)$. Tính lõm và bất đẳng thức này cho
$$ \sqrt{f((1 - t)x + ty)} \ge \sqrt{(\alpha + \alpha')(\beta + \beta')} \ge (1 - t) \sqrt{f(x)} + t \sqrt{f(y)} . $$
Vậy $\sqrt{f}$ là hàm lõm.

Bước 2 trong chứng minh của @thm:brmk-rogers-shephard cho $f \ge (1 - s)^2$ trên $s(Q - Q) = [-s, s]^2$. Với $s = \max(|x_1|, |x_2|)$, điều này là $(1 - |x_1|)(1 - |x_2|) \ge (1 - s)^2$, và dấu bằng xảy ra chỉ ở nơi $|x_1| = |x_2|$. Tích phân của cận dưới là $\operatorname{vol}(Q - Q)/\binom{4}{2} = \frac46$, nhỏ hơn $\int f = 1$. Vậy $\operatorname{vol}(Q - Q) = 4 < 6$.
:::

::: solution exr:brmk-symmetric-section
Viết $K_s$ cho thiết diện tại độ cao $s$, xem như một tập trong $u^\perp$. Vì $K = -K$, ta có $K_{-s} = -K_s$, nên $v(-s) = v(s)$ và $[a, b] = [-b, b]$. Đặt $r = v^{1/(n-1)}$. Theo @thm:brmk-sections, $r(0) \ge \frac12 (r(s) + r(-s)) = r(s)$. Cho $r(s_0) = r(0)$ với $0 < s_0 \le b$. Trên $[0, s_0]$, hàm lõm $r$ nằm trên dây cung của nó, tức là trên hằng số $r(0)$, và $r \le r(0)$. Vậy $r = r(0)$ trên $[0, s_0]$, và do tính đối xứng, trên cả $[-s_0, s_0]$.

Đặt $c = v(0) > 0$, và cho $-s_0 \le s < s' \le s_0$ và $s'' = \frac12 (s + s')$. Các tập $K_s$ và $K_{s'}$ compact và lồi trong $u^\perp$, và chúng có điểm trong ở đó, vì thể tích $c$ của chúng dương. Vì $K$ lồi, $\frac12 (K_s + K_{s'}) \subseteq K_{s''}$. Dạng 2 của @cor:brmk-measurable trong $u^\perp$ cho
$$ c^{1/(n-1)} = \operatorname{vol}_{n-1}(K_{s''})^{1/(n-1)} \ge \operatorname{vol}_{n-1}\big( \tfrac12 (K_s + K_{s'}) \big)^{1/(n-1)} \ge c^{1/(n-1)} . $$
Vậy dấu bằng xảy ra, và @thm:brmk-equality trong $u^\perp$ cho $K_{s'} = \lambda K_s + x$ với $\lambda > 0$. Hai thể tích bằng nhau cho $\lambda = 1$.

Cho $K = \{ x \in \mathbb{R}^3 : |x_1| \le 1, \ |x_2| \le 1, \ |x_1| + |x_3| \le 2, \ |x_2| + |x_3| \le 2 \}$, một hình lập phương có thêm một hình chóp trên mặt trên và một hình chóp dưới mặt dưới. Đây là một giao bị chặn của các nửa không gian đóng, nên nó là một vật thể lồi, và $K = -K$. Với $u = e_3$ và $|s| \le 2$, thiết diện tại độ cao $s$ là hình vuông $|x_1|, |x_2| \le \min(1, 2 - |s|)$. Vậy $v = 4$ trên $[-1, 1]$, và $v(s) = 4(2 - |s|)^2 < 4$ khi $1 < |s| \le 2$, nên $K$ không phải là một khối trụ.
:::

::: solution exr:brmk-difference-lower
Theo @exr:cbod-dilates và @prop:omeas-dilation, $\operatorname{vol}(\frac12 (K - K)) = 2^{-n} \operatorname{vol}(K - K)$, và $\operatorname{vol}(-K) = \operatorname{vol}(K)$. Dạng 2 của @cor:brmk-measurable với $t = \frac12$ cho
$$ \operatorname{vol}\big( \tfrac12 K + \tfrac12 (-K) \big)^{1/n} \ge \tfrac12 \operatorname{vol}(K)^{1/n} + \tfrac12 \operatorname{vol}(-K)^{1/n} = \operatorname{vol}(K)^{1/n} , $$
tức là $\operatorname{vol}(K - K) \ge 2^n \operatorname{vol}(K)$. Dấu bằng xảy ra khi và chỉ khi dấu bằng xảy ra ở đây. Các vật thể $K$ và $-K$ có điểm trong, nên theo @thm:brmk-equality, điều này xảy ra khi và chỉ khi $-K = \lambda K + x$ với $\lambda > 0$. Khi đó hai thể tích bằng nhau cho $\lambda = 1$, nên $-K = K + x$, và $K = 2c - K$ với $c = -x/2$. Ngược lại, nếu $K = 2c - K$, thì $K - K = K + K - 2c = 2K - 2c$ theo @exr:cbod-dilates, có thể tích $2^n \operatorname{vol}(K)$.
:::

::: solution exr:brmk-difference-set
Nếu $A$ compact và khác rỗng, thì $-A$ cũng vậy, và $A - A = A + (-A)$ là tập compact theo @thm:brmk-compact, nên nó đo được. Cũng định lý đó với $n = 1$ và @prop:omeas-dilation cho $\operatorname{vol}(A - A) \ge \operatorname{vol}(A) + \operatorname{vol}(-A) = 2m$. Khi $A$ rỗng, cả hai vế đều bằng $0$.

Cho $A$ mở. Khi đó $A - A = \bigcup_{a \in A} (A - a)$ là một hợp của các tập mở, nên nó mở và đo được. Cho $\varepsilon > 0$. Theo tính chính quy trong (@thm:omeas-regularity), có một tập compact $C \subseteq A$ với $\operatorname{vol}(C) > m - \varepsilon$. Khi đó $C - C \subseteq A - A$, và trường hợp compact cho $\operatorname{vol}(A - A) \ge 2(m - \varepsilon)$. Cho $\varepsilon \to 0$.

Với $A = [0, \frac12] \cup [2, \frac52]$, ta được $A - A = [-\frac52, -\frac32] \cup [-\frac12, \frac12] \cup [\frac32, \frac52]$, có độ đo $3$.
:::

::: solution exr:brmk-grunbaum-cones
Với $n \ge 2$, ta dùng các ký hiệu của chứng minh @thm:brmk-grunbaum, với $c = 0$.

*Chỉ nửa không gian có biên qua $c$.* Cho $H = \{ \langle x, u \rangle \ge \beta \}$ với $\beta < 0$. Nếu $\beta \le a$, thì $K \cap H = K$. Nếu không, $\operatorname{vol}(K \cap H) = V_+ + \int_\beta^0 v > V_+$, vì $v > 0$ trên $(a, b)$. Trong cả hai trường hợp, phần này lớn hơn $V_+ \ge (n/(n + 1))^n V$, nên dấu bằng đòi hỏi $\beta = 0$.

*Dấu bằng buộc $K$ là một hình nón.* Cho $\beta = 0$ và $V_+ = (n/(n + 1))^n V$. Phần cuối của chứng minh cho $V_+ = \int_0^\gamma w \ge \int_m^\gamma w$, trong đó $w > 0$ trên $(a', \gamma)$ và $m \ge 0$. Dấu bằng đòi hỏi $m = 0$. Khi đó $0 = \int_a^b s \, v \le m V = 0$, nên cả hai bất đẳng thức với các thừa số $s - s^*$ và $s - a'$ đều là đẳng thức. Các hàm dưới dấu tích phân của chúng không dương, nên chúng bằng $0$ hầu khắp nơi. Vậy $R^{n-1} = G^{n-1}$ hầu khắp nơi trên $[0, \infty)$ và $R^{n-1} = G_-^{n-1}$ hầu khắp nơi trên $(-\infty, 0]$. Nếu $b < \gamma$, thì $R = 0 < G$ trên $(b, \gamma)$, điều này không thể xảy ra. Vậy $b = \gamma$, và tương tự $a = a'$. Cả $r$ và $g$ đều liên tục trên $[a, b]$, nên $r = g$ trên đoạn đó. Vậy $r$ tuyến tính với $r(b) = 0$, tức là $v(s) = v(a) \big( (b - s)/(b - a) \big)^{n-1}$, với $v(a) > 0$.

Đặt $F = K_a$, thiết diện tại độ cao $a$, và lấy $p \in K$ với $\langle p, u \rangle = b$. Hình nón $C = \operatorname{conv}(F \cup \{p\})$ nằm trong $K$. Thiết diện của nó tại độ cao $s$ là $\frac{b - s}{b - a} F + \frac{s - a}{b - a} p$, có thể tích $v(a) ((b - s)/(b - a))^{n-1} = v(s)$. Vậy $\operatorname{vol}(C) = \operatorname{vol}(K)$ theo @eq:brmk-cavalieri. Nếu $y \in K \setminus C$, thì có một hình cầu $B(y, \delta)$ không giao tập compact $C$. Bao lồi của $y$ và một hình cầu nằm trong phần trong của $K$ thì nằm trong $K$, và nó giao $B(y, \delta)$ theo một tập có thể tích dương, nên $\operatorname{vol}(K \setminus C) > 0$. Điều này không thể xảy ra, nên $K = C$.

*Các hình nón cho dấu bằng.* Cho $K = \operatorname{conv}(F \cup \{p\})$ như trong bài tập, với $a = -h_K(-u)$ và $b = h_K(u)$. Như trên, $v(s) = v(a) ((b - s)/(b - a))^{n-1}$, và $v(a) > 0$ vì $K$ có điểm trong. Với $\tau = b - s$, phép tính ở cuối chứng minh cho thấy trọng tâm ở độ cao $b - \frac{n}{n + 1} (b - a)$. Phần ở trên nó chiếm $(n/(n + 1))^n$ thể tích.
:::

::: solution exr:brmk-triangle-centroid
Một song ánh affine $x \mapsto Mx + z$ biến trọng tâm thành trọng tâm. Theo @thm:cvar-linear, nó nhân mọi diện tích với $|\det M|$, nên nó giữ nguyên tỉ số giữa các diện tích. Mỗi tam giác là ảnh affine của $T = \operatorname{conv}\{0, e_1, e_2\}$, và ta có thể đưa một đỉnh bất kỳ đến một đỉnh bất kỳ. Trọng tâm của $T$ là $g = (\frac13, \frac13)$.

Một đường thẳng qua điểm trong $g$ cắt biên của $T$ tại hai điểm. Hai điểm này nằm trên hai cạnh có chung một đỉnh. Sau một ánh xạ affine, đỉnh này là $0$, và hai điểm là $(p, 0)$ và $(0, q)$ với $0 < p, q \le 1$. Đường thẳng $x_1/p + x_2/q = 1$ đi qua $g$ khi và chỉ khi $1/p + 1/q = 3$. Khi đó $1/p = 3 - 1/q \le 2$, nên $p \in [\frac12, 1]$ và $q = p/(3p - 1)$. Mảnh ở góc $\operatorname{conv}\{0, (p, 0), (0, q)\}$ chiếm phần $pq$ của diện tích $\frac12$, và
$$ \phi(p) = pq = \frac{p^2}{3p - 1} , \qquad \phi'(p) = \frac{p (3p - 2)}{(3p - 1)^2} . $$
Vậy $\phi$ giảm trên $[\frac12, \frac23]$ và tăng trên $[\frac23, 1]$, với $\phi(\frac12) = \phi(1) = \frac12$ và $\phi(\frac23) = \frac49$. Mảnh ở góc chiếm một phần trong $[\frac49, \frac12]$, và mảnh kia chiếm một phần trong $[\frac12, \frac59]$. Vậy phần nhỏ hơn chiếm từ $\frac49$ đến $\frac12$ diện tích.

Giá trị $\frac49$ đòi hỏi $p = q = \frac23$, tức là đường thẳng song song với cạnh thứ ba. Giá trị $\frac12$ đòi hỏi $p = 1$ hoặc $q = 1$, tức là một đường thẳng qua một đỉnh: một đường trung tuyến.
:::

::: solution exr:brmk-concavity-exponent
Đặt $\phi(t) = \operatorname{vol}((1 - t) K + t L)^{1/n}$. Với $t, t' \in [0, 1]$ và $0 \le \theta \le 1$, đặt $t'' = (1 - \theta) t + \theta t'$. Vì $K$ và $L$ lồi, @exr:cbod-dilates cho
$$ (1 - \theta) \big( (1 - t) K + t L \big) + \theta \big( (1 - t') K + t' L \big) = (1 - t'') K + t'' L . $$
Dạng 2 của @cor:brmk-measurable cho $\phi(t'') \ge (1 - \theta) \phi(t) + \theta \phi(t')$, nên $\phi$ là hàm lõm và không âm. Với $0 < p \le 1/n$, hàm $y \mapsto y^{pn}$ lõm và tăng trên $[0, \infty)$. Vậy
$$ \phi(t'')^{pn} \ge \big( (1 - \theta) \phi(t) + \theta \phi(t') \big)^{pn} \ge (1 - \theta) \phi(t)^{pn} + \theta \phi(t')^{pn} , $$
và $\phi^{pn} = \operatorname{vol}(\cdots)^p$ là hàm lõm.

Cho $p > 1/n$, $0 \le \varepsilon < 1$, $Q = [0, 1]^n$, $K = \varepsilon Q$ và $L = Q$. Theo @exr:cbod-dilates, $(1 - t) \varepsilon Q + t Q = (\varepsilon + t (1 - \varepsilon)) Q$, nên $\operatorname{vol}(\cdots)^p = (\varepsilon + t(1 - \varepsilon))^{np}$. Vì $np > 1$, đây là một hàm lồi chặt theo $t$, nên nó không lõm. Tại $t = \frac12$, giá trị của nó nhỏ hơn trung bình của các giá trị tại $0$ và $1$. Khi $\varepsilon = 0$, vật thể $K$ là điểm $\{0\}$. Khi $\varepsilon > 0$, cả hai vật thể đều có điểm trong.
:::

::: solution exr:brmk-mean-sections
Cho $[a, b]$ là khoảng các độ cao của $K$, nên $b - a = h_K(u) + h_K(-u) = w$. Theo @eq:brmk-cavalieri, $\operatorname{vol}(K) = \int_a^b v \le M w$. Thiết diện tại độ cao $s$, sau khi tịnh tiến theo $-su$, nằm trong $K | u^\perp$, nên $M \le \operatorname{vol}_{n-1}(K | u^\perp)$.

Theo @thm:brmk-sections, hàm $v$ liên tục trên $[a, b]$, nên $v(s_0) = M$ với một $s_0 \in [a, b]$ nào đó. Hàm lõm $r = v^{1/(n-1)}$ thỏa $r \ge 0$. Trên $[a, s_0]$, nó nằm trên dây cung từ $(a, r(a))$ đến $(s_0, r(s_0))$, nên ở đó $r(s) \ge \frac{s - a}{s_0 - a} M^{1/(n-1)}$. Tương tự, $r(s) \ge \frac{b - s}{b - s_0} M^{1/(n-1)}$ trên $[s_0, b]$. Vậy
$$ \begin{aligned} \operatorname{vol}(K) &\ge M \int_a^{s_0} \Big( \frac{s - a}{s_0 - a} \Big)^{n-1} ds + M \int_{s_0}^b \Big( \frac{b - s}{b - s_0} \Big)^{n-1} ds \\ &= \frac{M (s_0 - a)}{n} + \frac{M (b - s_0)}{n} = \frac{M w}{n} , \end{aligned} $$
trong đó tích phân trên một khoảng có độ dài $0$ thì bằng $0$.

Một khối trụ $F \times [0, w]$ trên một vật thể lồi $(n - 1)$ chiều $F$ có $v = \operatorname{vol}_{n-1}(F) = M$ trên $[0, w]$, nên $\operatorname{vol}(K) = M w$. Hình nón của @exr:brmk-grunbaum-cones có $v(s) = M ((b - s)/w)^{n-1}$, nên $\operatorname{vol}(K) = M w / n$.
:::

::: solution exr:brmk-simplex-difference
Đặt $V = \operatorname{vol}(K)$ và $f(x) = \operatorname{vol}(K \cap (K + x))$, như trong chứng minh của @thm:brmk-rogers-shephard. Phần 2 được chứng minh đầy đủ dưới đây. Ở đây ta không chứng minh rằng dấu bằng chỉ xảy ra với các đơn hình. Phát biểu này có trong [@kuperberg2008, proof of Corollary 1.8], nơi nó được ghi công cho Rogers và Shephard [@rogersshephard1957], và trong [@abardiasaoringomez2017, (3)].

*Phần 1.* Một điểm $y$ thuộc $T \cap (T + x)$ khi và chỉ khi $y \ge 0$, $y - x \ge 0$, $\sum_i y_i \le 1$ và $\sum_i (y_i - x_i) \le 1$, trong đó bất đẳng thức giữa các vectơ được hiểu theo từng tọa độ. Hai điều kiện đầu nói rằng $y \ge x^+$, với $x^+_i = \max(x_i, 0)$. Đặt $z = y - x^+ \ge 0$. Với $x^-_i = \max(-x_i, 0)$, ta có $\sum_i x_i = \sum_i x^+_i - \sum_i x^-_i$, nên hai điều kiện còn lại nói rằng
$$ \sum_i z_i \le \min\Big( 1 - \sum_i x^+_i , \ 1 - \sum_i x^-_i \Big) = 1 - p(x) . $$
Vậy $T \cap (T + x) = x^+ + (1 - p(x)) T$ nếu $p(x) \le 1$, và tập này rỗng nếu $p(x) > 1$. Do đó $T - T = \{ p \le 1 \}$. Vì $p(sx) = s \, p(x)$ với $s \ge 0$, ta được $s(T - T) = \{ p \le s \}$ và $f(x) = (1 - p(x))^n V$ trên $T - T$.

Cho $0 \le \tau < V$ và $s(\tau) = 1 - (\tau/V)^{1/n}$. Khi đó $\{ f > \tau \} = \{ p < s(\tau) \}$, hợp tăng dần của các tập $s(T - T)$ với $s < s(\tau)$. Theo @prop:omeas-dilation và @thm:salg-continuity, thể tích của nó là $s(\tau)^n \operatorname{vol}(T - T)$. Vậy ở bước 4 của chứng minh @thm:brmk-rogers-shephard, bất đẳng thức là một đẳng thức, và $V^2 = V \operatorname{vol}(T - T) \binom{2n}{n}^{-1}$. Mỗi đơn hình có dạng $MT + z$ với $M$ khả nghịch, và $(MT + z) - (MT + z) = M(T - T)$. Theo @thm:cvar-linear, cả hai thể tích đều được nhân với $|\det M|$, nên mọi đơn hình đều cho dấu bằng.

*Phần 2.* Với $x \in \mathbb{R}^n$, đặt $q(x) = \min\{ s \ge 0 : x \in sD \}$. Vật thể $D = -D$ có điểm trong, nên nó chứa một hình cầu tâm $0$, và $q$ hữu hạn. Giá trị nhỏ nhất tồn tại vì $D$ đóng. Nếu $x \in sD$ và $y \in s'D$, thì $(1 - t)x + ty \in ((1 - t)s + ts')D$ theo @exr:cbod-dilates. Vậy $q$ là hàm lồi, và theo @thm:cbod-lipschitz nó liên tục. Đặt $g = V (1 - q)^n$ trên $D = \{ q \le 1 \}$ và $g = 0$ ngoài $D$.

Bước 2 của chứng minh cho $f \ge g$. Tập $\{ g > \tau \}$ là $\{ q < s(\tau) \}$, hợp tăng dần của các tập $sD$ với $s < s(\tau)$. Vậy phép tính của phần 1 cho $\int g = V \operatorname{vol}(D) \binom{2n}{n}^{-1}$. Khi có dấu bằng, theo bước 3, giá trị này là $V^2 = \int f$. Vậy $f - g \ge 0$ có tích phân bằng $0$, và $f = g$ hầu khắp nơi. Trên phần trong của $D$, theo bước 1, hàm $f^{1/n}$ lõm, nên theo @thm:cbod-lipschitz $f$ liên tục ở đó, và $g$ cũng vậy. Hai hàm liên tục bằng nhau hầu khắp nơi trên một tập mở thì bằng nhau tại mọi điểm của tập đó, vì một điểm mà tại đó chúng khác nhau có một lân cận mà trên đó chúng khác nhau. Vậy $f = g$ trên phần trong của $D$.

Cho $x$ là một điểm trong của $D$ và $s = q(x)$. Khi đó $(1 + \delta)x \in D$ với một $\delta > 0$ nào đó, nên $s < 1$, và $K' = K \cap (K + x)$ có thể tích $V(1 - s)^n > 0$. Vậy vật thể lồi $K'$ có điểm trong. Với $0 < \theta < 1$, bước 1 với hai điểm $0$ và $x$ cho $(1 - \theta) K + \theta K' \subseteq K \cap (K + \theta x)$, và $q(\theta x) = \theta s$. Dạng 2 của @cor:brmk-measurable cho
$$ \begin{aligned} (1 - \theta s) V^{1/n} &= (1 - \theta) V^{1/n} + \theta (1 - s) V^{1/n} \\ &\le \operatorname{vol}\big( (1 - \theta) K + \theta K' \big)^{1/n} \le f(\theta x)^{1/n} = (1 - \theta s) V^{1/n} . \end{aligned} $$
Vậy dạng 2 xảy ra dấu bằng, và @thm:brmk-equality cho $K' = \lambda K + z$ với $\lambda > 0$. Hai thể tích cho $\lambda = 1 - s$.

Ở đây ta không đi tiếp từ phần 2 đến kết luận "$K$ là một đơn hình".
:::

::: answer chk:brmk-opening

1. $A + B = [0, 3] \times [0, 3]$, có diện tích $9$. Căn của nó là $3$, lớn hơn $\sqrt{2} + \sqrt{2} \approx 2.83$.
2. $\{0, 1, 2\} + [0, 1] = [0, 3]$, có độ dài $3$, trong khi các phần có độ dài $0$ và $1$.
3. Nếu $A = \emptyset$, thì $A + B = \emptyset$, và bất đẳng thức sẽ nói rằng $0 \ge \operatorname{vol}(B)^{1/n}$, điều này sai với mọi $B$ có thể tích dương.
:::

::: answer chk:brmk-inequality

1. Các thể tích là $8$ và $8$, và tổng có các cạnh $3, 3, 10$ và thể tích $90$. Khi đó $90^{1/3} \approx 4.48 \ge 2 + 2 = 4$.
2. $A + B = [0, 2] \times [0, 1]$, có thể tích $2$. Dạng 1: $\sqrt{2} \ge 1 + 0$. Dạng 3: $\frac12 A + \frac12 B = [0, 1] \times [0, \frac12]$ có thể tích $\frac12 \ge 1^{1/2} \cdot 0^{1/2} = 0$.
3. Khi đó $0 < \theta < 1$, và mỗi tập $A^+$ và $A^-$ có nhiều nhất $p - 1$ hộp. Nếu không có điều này, một phía có thể giữ mọi hộp của $A$, và phép quy nạp không tiến lên được.
:::

::: answer chk:brmk-sections

1. Thiết diện tại độ cao $s \in [-1, 1]$ là một hình tròn bán kính $\sqrt{1 - s^2}$, nên $v(s) = \pi (1 - s^2)$. Căn của nó, $\sqrt{\pi} \sqrt{1 - s^2}$, là một nửa đường tròn, và hàm này lõm.
2. Trọng tâm là $(\frac12, \frac12)$, và hình vuông đối xứng qua điểm này. Phép đối xứng qua trọng tâm đổi chỗ hai phần, nên mỗi đường thẳng qua trọng tâm cắt ra đúng $\frac12$.
3. Hình nón có bán kính đáy $r(0)$ tại độ cao $0$, và $\gamma = n V_+ / r(0)^{n-1}$ cần $r(0) > 0$. Trọng tâm là một điểm trong, nên $a < 0 < b$ và $r(0) > 0$.
:::

::: answer chk:brmk-equality

1. $\frac12 K + \frac12 L = [0, \frac32]^2$, nên vế trái bằng $\frac32$. Vế phải bằng $\frac12 \cdot 1 + \frac12 \cdot 2 = \frac32$. Dấu bằng xảy ra, và $L = 2K$.
2. $v = 1$ trên $[0, 1]$, nên $F(\beta) = \beta$, $k(\tau) = \tau$ và $k' = 1 = 1/v(k)$. Khi đó $\int_0^1 k = \frac12$, tọa độ cuối của trọng tâm.
3. Phép co giãn về thể tích $1$ cần thể tích dương. @lem:brmk-match cần $v > 0$ trên $(a, b)$, và @thm:brmk-sections cho điều này với các vật thể có điểm trong; nhờ đó $k$ có đạo hàm $1/v(k)$.
:::

::: answer chk:brmk-content

1. $K + sL = [0, 1 + s] \times [0, 1]$, có diện tích $1 + s$. Vậy $D(K, L) = 1$, trong khi @eq:brmk-first chỉ cho $D(K, L) \ge 2 \cdot 1 \cdot 0 = 0$.
2. $A + sB = sB$, nên thương là $\kappa_n s^{n-1}$. Với $n \ge 2$, nó dần đến $0$, nên $\mathcal{M}(A) = 0$. Với $n = 1$, nó bằng $\kappa_1 = 2$, độ dài của $[-1, 1]$.
3. Một đoạn thẳng có thể tích $0$ trong mặt phẳng, nên cận chỉ nói rằng $\mathcal{M} \ge 0$. Thực ra $\operatorname{vol}(S + sB) = 2 \ell s + \pi s^2$ với một đoạn có độ dài $\ell$, và $\mathcal{M}(S) = 2\ell$.
:::

::: answer chk:brmk-difference

1. $K \cap (K + x) = [\max(0, x), \min(1, 1 + x)]$, nên $f(x) = 1 - |x|$ khi $|x| \le 1$ và $f(x) = 0$ trong trường hợp còn lại. Khi đó $\int f = 1 = \operatorname{vol}(K)^2$.
2. Với $K = [\alpha, \beta]$, tập $K - K = [-(\beta - \alpha), \beta - \alpha]$ có độ dài $2(\beta - \alpha) = \binom{2}{1} \operatorname{vol}(K)$. Vậy dấu bằng xảy ra khi $n = 1$.
3. Công thức truy hồi cho $J(1, 1) = \frac12 J(2, 0) = \frac12 \cdot \frac13 = \frac16$, và $\int_0^1 \sigma (1 - \sigma) \, d\sigma = \frac12 - \frac13 = \frac16$. Cả hai đều khớp với $\frac{1! \, 1!}{3!}$.
:::

::: answer chk:brmk-stability

1. Ở đây $\lambda = 1$, và $x_0 = 0$ cho một hiệu đối xứng rỗng, nên $A = 0$. Cũng vậy, $\sigma = 1$, và $E + F = (0, 2)^2$ cho $\beta = 2/(1 + 1) - 1 = 0$.
2. Cả hai diện tích đều bằng $m$, nên $\lambda = \sigma = 1$. Tổng là $(0, 1 + m)^2$, nên $\beta = (1 + m)/(2\sqrt{m}) - 1$. Một ảnh tịnh tiến của $F$ giao $E$ theo nhiều nhất một hình vuông đơn vị, và dấu bằng xảy ra tại $x_0 = 0$, nên $A = (2m - 2)/m$. Khi $m \to \infty$, ta được $\beta \to \infty$ và $A \to 2$. Với $m = 4$, các giá trị này là $\frac14$ và $\frac32$, như trong @ex:brmk-stability-rectangles.
3. Cho $f$, $g$, $h$ là các hàm chỉ thị của $A$, $B$ và $(1 - t)A + tB$. Nếu $x \in A$ và $y \in B$, thì $(1 - t)x + ty \in (1 - t)A + tB$, nên tại đó $h = 1 = f(x)^{1 - t} g(y)^t$. Nếu không, $f(x) = 0$ hoặc $g(y) = 0$, và vì $0 < t < 1$, vế phải bằng $0 \le h$. Kết luận là $\operatorname{vol}((1 - t)A + tB) \ge \operatorname{vol}(A)^{1 - t} \operatorname{vol}(B)^t$.
:::
