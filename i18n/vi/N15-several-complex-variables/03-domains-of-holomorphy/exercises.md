---
title: "Bài tập"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/exercises.md
source_hash: "3b7e3b11"
translator: agent
reviewed_by: ""
---

::: exercise exr:dhol-two-points {level=1}
Cho $K = \{a, b\}$ là một tập gồm hai điểm trong một tập mở $\Omega \subseteq \mathbb{C}^n$. Tìm một tích của hai hàm affine chỉ ra rằng $\hat K_\Omega = K$. Bao của một tập hữu hạn là gì?
:::

::: exercise exr:dhol-shell {level=1}
Cho $n \ge 2$, cho $\Omega = \{ z \in \mathbb{C}^n : \frac12 < \lvert z \rvert < 1 \}$, và cho $K$ là mặt cầu bán kính $\frac34$. Tìm $\hat K_\Omega$. Vỏ cầu $\Omega$ có là miền chỉnh hình không?
:::

::: exercise exr:dhol-annulus {level=1}
Cho $C$ là đường tròn đơn vị trong $\mathbb{C}$ và $A = \{ 1 \le \lvert z \rvert \le 2 \}$. Tìm các bao của $C$ và $A$ trong $\mathbb{C}$ và trong $\mathbb{C} \setminus \{0\}$.
:::

::: exercise exr:dhol-ball-log {level=1}
Mô tả $\log \lvert B_2 \rvert$ bằng một bất đẳng thức $t < \psi(s)$ với $s < 0$. Dùng $\psi''$, chỉ ra rằng tập này lồi. Tìm điểm của đường cong $t = \psi(s)$ có $s = t$ và hệ số góc tại đó.
:::

::: exercise exr:dhol-hull-twice {level=2}
Với một tập khác rỗng $A \subseteq \Omega$, gọi $\hat A$ là tập mọi $z \in \Omega$ có $\lvert f(z) \rvert \le \sup_A \lvert f \rvert$ với mọi $f \in \mathcal{O}(\Omega)$. Supremum được phép có giá trị $\infty$.

1. Chỉ ra rằng bao của $\hat A$ là $\hat A$.
2. Chỉ ra rằng $\hat K_\Omega \cup \hat L_\Omega$ là tập con của bao của $K \cup L$. Cho $S_1, S_2, S_3$ là các cạnh của một tam giác trong $\mathbb{C}$. Chỉ ra rằng bao của $S_1 \cup S_2 \cup S_3$ trong $\mathbb{C}$ lớn hơn hợp của ba bao.
:::

::: exercise exr:dhol-two-domains {level=2}
Cho $\Omega_1 \subseteq \Omega_2 \subseteq \mathbb{C}^n$ là các tập mở và $K \subset \Omega_1$ là tập compact.

1. Chỉ ra rằng $\hat K_{\Omega_1} \subseteq \hat K_{\Omega_2}$.
2. Giả sử mỗi $f \in \mathcal{O}(\Omega_1)$ là giới hạn đều địa phương trên $\Omega_1$ của các hàm trong $\mathcal{O}(\Omega_2)$. Chỉ ra rằng $\hat K_{\Omega_1} = \hat K_{\Omega_2} \cap \Omega_1$.
3. Nêu một ví dụ mà đẳng thức trong phần 2 sai.
:::

::: exercise exr:dhol-hyperplane {level=2}
Cho $\ell(z) = a_1 z_1 + \cdots + a_n z_n - b$ với $(a_1, \ldots, a_n) \ne 0$, và $\Omega = \{ z \in \mathbb{C}^n : \ell(z) \ne 0 \}$. Chỉ ra trực tiếp từ @def:dhol-hull rằng $\Omega$ lồi chỉnh hình. Chỉ ra rằng $\Omega$ là miền tồn tại của $\frac1\ell$.
:::

::: exercise exr:dhol-real-line {level=2}
Cho $L = \{ (x, 0) : x \in \mathbb{R} \} \subset \mathbb{C}^2$. Chỉ ra rằng mỗi hàm chỉnh hình trên $\mathbb{C}^2 \setminus L$ thác triển được lên $\mathbb{C}^2$. So sánh với đường thẳng phức $w = 0$.
:::

::: exercise exr:dhol-increasing {level=2}
1. Cho $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ là các tập mở lồi trong $\mathbb{C}^n$. Chỉ ra rằng hợp của chúng là một miền chỉnh hình.
2. Tìm hai miền lồi trong $\mathbb{C}^2$ sao cho hợp của chúng liên thông và không là miền chỉnh hình.
:::

::: exercise exr:dhol-preimage {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền chỉnh hình và $f \in \mathcal{O}(\Omega)$.

1. Chỉ ra rằng $\{ z \in \Omega : \operatorname{Re} f(z) > 0 \}$ và $\{ (z, w) \in \Omega \times \mathbb{C} : \lvert w \rvert \lvert f(z) \rvert < 1 \}$ là các miền chỉnh hình.
2. Bằng một ví dụ, chỉ ra rằng phần 4 của @prop:dhol-operations sai nếu bỏ giả thiết về $\Omega$.
:::

::: exercise exr:dhol-zero-set {level=2}
Cho $\Omega$ là một miền chỉnh hình, $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$ và $Z = \{ z \in \Omega : f_1(z) = \cdots = f_m(z) = 0 \}$. Với một tập compact $K \subset Z$, gọi $\hat K_Z$ là tập mọi $z \in Z$ có $\lvert g(z) \rvert \le \max_K \lvert g \rvert$ với mọi $g$ là hạn chế trên $Z$ của một hàm trong $\mathcal{O}(\Omega)$. Chỉ ra rằng $\hat K_Z = \hat K_\Omega$, và tập này compact. Tìm tập này với $\Omega = \mathbb{C}^2$, $Z = \{ zw = 1 \}$ và $K = \{ (z, w) \in Z : \lvert z \rvert = 1 \}$.
:::

::: exercise exr:dhol-times-c {level=2}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở. Chỉ ra rằng $\Omega \times \mathbb{C}$ là một miền chỉnh hình khi và chỉ khi $\Omega$ là một miền chỉnh hình.
:::

::: exercise exr:dhol-compute {level=2 compute=true}
Cho $E = \{ (z, w) : \lvert z \rvert^2 + \lvert w \rvert^4 < 1 \}$ và $M_{jk} = \sup_E \lvert z^j w^k \rvert$ với $j, k \ge 0$.

1. Chỉ ra rằng với $(j, k) \ne (0, 0)$, ta có $M_{jk} = \bigl( \frac{2j}{2j + k} \bigr)^{j/2} \bigl( \frac{k}{2j + k} \bigr)^{k/4}$, trong đó một thừa số có số mũ 0 bằng 1.
2. Chỉ ra rằng $E$ là miền hội tụ của $\sum_{j,k} \frac{z^j w^k}{M_{jk}}$.
3. Với $d = 10, 20, 40, 80$, tính số hạng lớn nhất $\frac{\lvert z^j w^k \rvert}{M_{jk}}$ có $j + k = d$ tại $\lvert z \rvert = 0.6$, với $\lvert w \rvert = 0.88$ và với $\lvert w \rvert = 0.91$. Biên của $E$ ở đâu khi $\lvert z \rvert = 0.6$?
:::

::: exercise exr:dhol-triangle-smooth {level=3}
Cho $T$ là tam giác Hartogs @eq:dhol-triangle, và cho $f \in \mathcal{O}(T)$. Giả sử mọi đạo hàm riêng $\partial^\nu f$ đều bị chặn trên $T$. Chỉ ra rằng $f$ thác triển được lên $\Delta^2$. Vậy không có hàm nào với tính chất này nhận $T$ làm miền tồn tại. Gợi ý: dùng các hệ số Laurent trong @exr:hart-triangle và xét $\partial_z^j f(0, w)$.
:::

::: exercise exr:dhol-powers {level=3}
Cho $p, q \ge 1$ là các số nguyên không có ước chung nào lớn hơn 1.

1. Chỉ ra rằng $\{ (\zeta, \bar\zeta^2) : \lvert \zeta \rvert = 1 \}$ lồi đa thức.
2. Chỉ ra rằng $\{ (\zeta^p, \bar\zeta^q) : \lvert \zeta \rvert = 1 \}$ lồi đa thức.
3. Tìm bao đa thức của $\{ (\zeta^p, \zeta^q) : \lvert \zeta \rvert = 1 \}$.
:::

::: exercise exr:dhol-tube {level=3}
Với một tập mở $\omega \subseteq \mathbb{R}^2$, đặt $T_\omega = \{ z \in \mathbb{C}^2 : \operatorname{Re} z \in \omega \}$ và gọi tập này là *miền ống* trên $\omega$. Giả sử $\omega$ chứa các đoạn thẳng từ 0 đến $e_1 = (1, 0)$ và từ 0 đến $e_2 = (0, 1)$, và gọi $L$ là hợp của hai đoạn thẳng này. Giả sử $T_\omega$ là một miền chỉnh hình. Ta chỉ ra rằng $\omega$ chứa tam giác đóng $\Theta$ có các đỉnh $0, e_1, e_2$. Cho $0 < \varepsilon \le 1$, và với $0 \le \lambda \le 1$, gọi $M_\lambda$ là tập mọi $z$ có $\operatorname{Re} z \in \Theta$ và
$$ z_1 + z_2 - \frac\varepsilon2 (z_1^2 + z_2^2) = \lambda \Bigl( 1 - \frac\varepsilon2 \Bigr) . $$ {#eq:dhol-tube}

1. Cho $z \in M_\lambda$. Chỉ ra rằng $\lvert \operatorname{Im} z \rvert^2 \le \frac2\varepsilon$. Chỉ ra rằng $\operatorname{Re} z$ thuộc $L$ hoặc thuộc phần trong của $\Theta$. Chỉ ra rằng $M_0 = \{0\}$.
2. Cho $K = \{ z : \operatorname{Re} z \in L, \lvert \operatorname{Im} z \rvert^2 \le \frac2\varepsilon \}$ và $M_\lambda \subset T_\omega$. Dùng nguyên lý cực đại, chỉ ra rằng $M_\lambda$ là tập con của bao của $K$ trong $T_\omega$.
3. Dùng @cor:dhol-radius, chỉ ra rằng $M_\lambda \subset T_\omega$ với mọi $\lambda \in [0, 1]$. Gợi ý: tập các $\lambda$ này vừa mở vừa đóng trong $[0, 1]$.
4. Chỉ ra rằng $\Theta \subseteq \omega$. Gợi ý: ta được tự do chọn $\varepsilon$, và $\delta_r(K)$ không phụ thuộc vào $\varepsilon$.
:::

::: exercise exr:dhol-sheets {level=4}
Viết $z = \rho e^{i\theta}$ với $1 < \rho < 2$, và định nghĩa ba tập mở trong $\mathbb{C}^2$:

- Tập $A_0$, với $-\pi < \theta < 0$ và $\lvert w \rvert < 3$;
- Tập $A_1$, với $-\frac{7\pi}4 < \theta < 0$ và $\lvert w \rvert < 1$;
- Tập $A_2$, với $-\pi < \theta < \frac{3\pi}4$ và $2 < \lvert w \rvert < 3$.

Đặt $\Omega = A_0 \cup A_1 \cup A_2$.

1. Chỉ ra rằng $\Omega$ liên thông, và $f(z, w) = \rho^{1/2} e^{i\theta/2}$, với $\theta$ lấy từ định nghĩa của ba tập, là một hàm chỉnh hình trên $\Omega$.
2. Cho $V$ là tập gồm các điểm có $-\pi < \theta < \frac{3\pi}4$ và $\lvert w \rvert < 3$. Chỉ ra rằng với mỗi $h \in \mathcal{O}(\Omega)$ có $\tilde h \in \mathcal{O}(V)$ với $\tilde h = h$ trên $A_0 \cup A_2$.
3. Tìm một tập mở trong $V \cap A_1$ mà trên đó $\tilde f = -f$.
4. Chỉ ra rằng không có miền chỉnh hình $\Omega' \subseteq \mathbb{C}^2$ nào với $\Omega \subseteq \Omega'$ có tính chất là mỗi hàm trong $\mathcal{O}(\Omega)$ thác triển được lên $\Omega'$. Đối tượng nào có thể thay cho $\Omega'$?
:::

::: exercise exr:dhol-lean {level=2 lean=true}
Chứng minh bằng Lean phần 2 của @prop:dhol-hull với $\Omega = \mathbb{C}^n$. Giả thiết: với mỗi hàm nguyên $f$ có một điểm $w \in K$ sao cho $\lvert f(z) \rvert \le \lvert f(w) \rvert$. Khẳng định: $z$ thuộc bao lồi đóng của $K$. Không gian $E$ là một không gian định chuẩn phức bất kỳ, và $K$ là một tập bất kỳ. Định lý `RCLike.geometric_hahn_banach_closed_point` của Mathlib cho ta một hàm tuyến tính phức có phần thực tách điểm khỏi tập.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

theorem mem_closure_convexHull_of_norm_le {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℂ E] {K : Set E} {z : E}
    (hz : ∀ f : E → ℂ, Differentiable ℂ f → ∃ w ∈ K, ‖f z‖ ≤ ‖f w‖) :
    z ∈ closure (convexHull ℝ K) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói: “Miền chỉnh hình là miền mà trên đó có một hàm có điểm kỳ dị tại mỗi điểm biên, nên không cần đến $V$ và $W$.” Đĩa bị rạch nói gì về điều này?
- Bao nhỏ đi nếu có nhiều hàm hơn. So sánh các hàm affine thực, các đa thức và $\mathcal{O}(\Omega)$. Theo mỗi nghĩa, những tập nào là lồi?
- Trong @thm:dhol-cartan-thullen, phát biểu (3) nói về các tập compact bên trong $\Omega$, còn phát biểu (5) nói về một hàm ở biên. Bạn sẽ dùng phát biểu nào để chứng minh rằng một tập là miền chỉnh hình, và phát biểu nào để chứng minh rằng một tập không là miền chỉnh hình?
