---
title: "Bài tập"
source: content/T8-diophantine-approximation/05-gelfond-schneider/exercises.md
source_hash: "58668f47"
translator: agent
reviewed_by: ""
---

::: exercise exr:dgsc-i-to-i {level=1}
Chứng tỏ rằng mọi giá trị của $i^i$ là số thực siêu việt.
:::

::: exercise exr:dgsc-house-sum {level=1}
Tìm nhà của $\sqrt2 + \sqrt3$ và của $(1 + \sqrt2) - \sqrt2$. Sau đó, chứng tỏ rằng $\operatorname{house}(x + y) \geq \operatorname{house}(x) - \operatorname{house}(y)$ với các phần tử của một trường số.
:::

::: exercise exr:dgsc-siegel-sharp {level=1}
Cho $A \geq 2$. Chứng tỏ rằng mỗi nghiệm nguyên khác không của $Ax_1 - (A-1)x_2 = 0$ thỏa mãn $\lvert x\rvert_\infty \geq A$. So sánh điều này với @lem:dgsc-siegel.
:::

::: exercise exr:dgsc-tower {level=1}
Tính $\bigl(\sqrt2^{\sqrt2}\bigr)^{\sqrt2}$. Kết quả có mâu thuẫn với @thm:dgsc-main không?
:::

::: exercise exr:dgsc-log-elementary {level=2}
Không dùng các định lý của chương này, chứng tỏ rằng $\log3/\log2$ vô tỉ. Với những số nguyên $a, b \geq 2$ nào thì $\log a/\log b$ hữu tỉ?
:::

::: exercise exr:dgsc-two-logarithms {level=2}
Cho $e^{\lambda_1}$ và $e^{\lambda_2}$ là số đại số, và cho $\lambda_1$, $\lambda_2$ độc lập tuyến tính trên $\mathbb{Q}$. Từ @thm:dgsc-main, suy ra rằng chúng độc lập tuyến tính trên $\overline{\mathbb{Q}}$. Chứng tỏ rằng ta được lại @thm:dgsc-main từ phát biểu này.
:::

::: exercise exr:dgsc-integer-triangle {level=2}
Một góc $\theta$ của một tam giác có độ dài các cạnh là số nguyên là một bội hữu tỉ của $\pi$. Chứng tỏ rằng góc đó bằng $60$, $90$ hoặc $120$ độ.
:::

::: exercise exr:dgsc-three-terms {level=2}
Tìm mọi không điểm thực của $3^x - 2 \cdot 2^x + 1$. Sau đó, chứng tỏ rằng $x + 1 - 2^x$ có đúng hai không điểm thực.
:::

::: exercise exr:dgsc-siegel-minkowski {level=2}
Cho ma trận $(a_{ij})$ của @lem:dgsc-siegel có hạng $M$, và gọi $D$ là một định thức con cỡ $M \times M$ có giá trị tuyệt đối lớn nhất. Từ @prop:geon-linear-forms, suy ra rằng có một nghiệm $x \neq 0$ với $\lvert x\rvert_\infty \leq (N - M)\lvert D\rvert^{1/(N-M)}$.
:::

::: exercise exr:dgsc-gaussian {level=2}
Cho $M < N$, cho $A \geq 1$ là một số nguyên, và cho $a_{ij} \in \mathbb{Z}[i]$ với $\lvert a_{ij}\rvert \leq A$. Chứng tỏ rằng $M$ phương trình có một nghiệm $x \in \mathbb{Z}[i]^N$, $x \neq 0$, với $\lvert x_j\rvert \leq \sqrt2(2NA)^{M/(N-M)}$.
:::

::: exercise exr:dgsc-ramanujan {level=2}
Một phép tính cho $e^{\pi\sqrt{163}} = 262537412640768743.99999999999925\ldots$. Chứng tỏ rằng số này siêu việt. Vì sao khoảng cách từ nó đến số nguyên gần nhất chứng minh được ít hơn?
:::

::: exercise exr:dgsc-beta-rational {level=2}
Cho $\alpha = 2$ và $\beta = \frac12$, nên $\gamma = \sqrt2$ là số đại số. Tìm bước sai đầu tiên trong chứng minh của @prop:dgsc-real-case và trong chứng minh của @thm:dgsc-main.
:::

::: exercise exr:dgsc-rational-power {level=2}
Cho ví dụ về các số thực vô tỉ $u > 0$ và $v$ với $u^v = 3$. Chứng minh tính vô tỉ mà không dùng @thm:dgsc-main. Hai số $u$ và $v$ có thể cùng là số đại số không?
:::

::: exercise exr:dgsc-integer-power {level=2}
Tìm mọi số thực $t$ sao cho $2^t$ là số nguyên. Trong các số đó, số nào hữu tỉ, số nào là số đại số vô tỉ, và số nào siêu việt?
:::

::: exercise exr:dgsc-derivatives {level=3}
Cho $L = nK$, cho $f_1, \dots, f_L$ là các hàm nguyên, và cho $\xi_1, \dots, \xi_n \in \mathbb{C}$. Xét định thức $\Delta$ của các số $f_\nu^{(k)}(\xi_\mu)$ với các hàng $\nu \leq L$ và các cột $(\mu, k)$, trong đó $\mu \leq n$ và $0 \leq k < K$.

1. Chứng tỏ rằng $\Psi(z) = \det\bigl(z^kf_\nu^{(k)}(z\xi_\mu)\bigr)$ có không điểm cấp ít nhất $L(L-1)/2$ tại $0$, hoặc bằng không khắp nơi.
2. Chứng tỏ rằng $\Delta \neq 0$ với các hàm @eq:dgsc-functions và các điểm thực phân biệt $\xi_\mu$.
3. Với những $T_0$ nào, ta có thể đưa các lũy thừa của $\log\alpha$ ra ngoài các cột, sao cho phần còn lại là số đại số tại các điểm của @sec:dgsc-real?
:::

::: exercise exr:dgsc-six-proof {level=3}
Chứng minh @thm:dgsc-six. Giả sử cả sáu số đều thuộc một trường số $K$. Dùng $F(z) = \sum_{0 \leq a, b < q}p_{ab}e^{(ax_1 + bx_2)z}$ và các điểm $k_1y_1 + k_2y_2 + k_3y_3$.
:::

::: exercise exr:dgsc-lower-bound {level=4 source=laurent1994}
Cho $\beta$ là một số đại số thực vô tỉ bậc $d$. Giả sử đa thức tối tiểu nguyên bản của nó trên $\mathbb{Z}$ có các hệ số với giá trị tuyệt đối không quá $H$, trong đó $H \geq 3$. Chứng tỏ rằng
$$ \Bigl\lvert\beta - \frac{\log2}{\log3}\Bigr\rvert \geq \exp\bigl(-C(\log H)^4\bigr) $$
với một hằng số $C$ chỉ phụ thuộc vào $d$. (Người ta đã biết cận $H^{-C}$, và cận này mạnh hơn [@baker1975b, Chapter 3].)
:::

::: exercise exr:dgsc-lean {level=2 lean=true}
Chứng minh trong Lean bổ đề Siegel cho một phương trình với $n \geq 2$ ẩn. Bạn có thể dùng bổ đề của Mathlib cho các ma trận. Chuẩn ở đây là giá trị tuyệt đối lớn nhất của một tọa độ.

```lean
import Mathlib.NumberTheory.SiegelsLemma

open Matrix

example {n : ℕ} (hn : 2 ≤ n) (a : Fin n → ℤ) :
    ∃ x : Fin n → ℤ, x ≠ 0 ∧ ∑ j, a j * x j = 0 ∧
      ‖x‖ ≤ (n * max 1 ‖a‖) ^ ((1 : ℝ) / (n - 1)) := by
  sorry
```
:::
