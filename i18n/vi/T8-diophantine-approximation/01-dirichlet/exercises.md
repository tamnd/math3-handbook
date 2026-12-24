---
title: "Bài tập"
source: content/T8-diophantine-approximation/01-dirichlet/exercises.md
source_hash: "0b947f78"
translator: agent
reviewed_by: ""
---

::: exercise exr:dgeo-sqrt2-sqrt5 {level=1}
Tìm mọi mẫu số tốt nhất $q \leq 50$ của cặp $(\sqrt2, \sqrt5)$, và hai phân số ứng với mẫu số cuối cùng.
:::

::: exercise exr:dgeo-ellipse {level=1}
Cho $K$ là hình elip $\frac{x^2}9 + 4y^2 \leq 1$. Tìm $\lambda_1$ và $\lambda_2$ đối với $\mathbb{Z}^2$, và kiểm tra cả hai cận của @thm:dgeo-second-theorem.
:::

::: exercise exr:dgeo-square-polar {level=1}
Tìm vật đối cực của hình vuông $|x|_\infty \leq 1$ trong $\mathbb{R}^2$, rồi tìm vật đối cực của kết quả.
:::

::: exercise exr:dgeo-independent {level=1}
Chứng tỏ rằng $1, \sqrt2, \sqrt3$ độc lập tuyến tính trên $\mathbb{Q}$.
:::

::: exercise exr:dgeo-pigeonhole {level=2}
Cho $A$ là một ma trận thực cỡ $n \times m$, và cho $M, k \geq 1$ là các số nguyên với $(M + 1)^m > k^n$. Dùng nguyên lý chuồng bồ câu, chứng minh rằng có $q \in \mathbb{Z}^m$, $q \neq 0$, và $p \in \mathbb{Z}^n$ với $|q|_\infty \leq M$ và $|Aq - p|_\infty < \frac1k$.
:::

::: exercise exr:dgeo-plane-basis {level=2}
Cho $K$ là một hình elip và $\Lambda$ là một dàn trong mặt phẳng. Chứng tỏ rằng các vectơ độc lập $v_1, v_2 \in \Lambda$ với $|v_i|_K = \lambda_i$ là một cơ sở của $\Lambda$. Chứng tỏ rằng điều này sai với hình vuông $|x| + |y| \leq 1$ và $\Lambda = \mathbb{Z}^2 + \mathbb{Z}(\frac12, \frac12)$.
:::

::: exercise exr:dgeo-four {level=2}
Cho $\Lambda = \mathbb{Z}^4 + \mathbb{Z}(\frac12, \frac12, \frac12, \frac12)$, và cho $K$ là hình cầu đơn vị. Tìm các cực tiểu. Tìm bốn vectơ đạt các cực tiểu mà không là cơ sở, và bốn vectơ đạt các cực tiểu mà là một cơ sở.
:::

::: exercise exr:dgeo-double-dual {level=2}
Chứng tỏ rằng $(\Lambda^*)^* = \Lambda$ với mọi dàn $\Lambda$. Cho $\Lambda' \subseteq \Lambda$ là một dàn con có chỉ số $k$. Chứng tỏ rằng $\Lambda^* \subseteq \Lambda'^*$, với cùng chỉ số.
:::

::: exercise exr:dgeo-box {level=2}
Cho $K$ là hộp $|x_i| \leq c_i$ với $c_1 \geq \dots \geq c_n > 0$. Tìm các cực tiểu đối với $\mathbb{Z}^n$ và tích $\lambda_1 \cdots \lambda_n\operatorname{vol} K$.
:::

::: exercise exr:dgeo-digits {level=2}
Chứng tỏ rằng có vô hạn $k$ sao cho $2^k$ bắt đầu bằng $31$ và $3^k$ bắt đầu bằng $27$. Tìm số đầu tiên như vậy.
:::

::: exercise exr:dgeo-line {level=2}
Cho $\alpha = (\sqrt2, 1 - \sqrt2)$. Tìm mọi $a \in \mathbb{Z}^2$ với $a \cdot \alpha \in \mathbb{Z}$, và mọi điểm $\beta$ mà các bội của $\alpha$ đến gần theo môđun $1$.
:::

::: exercise exr:dgeo-equality {level=2}
Tìm một vật lồi $K$ trong $\mathbb{R}^n$ với $\lambda_1 \cdots \lambda_n\operatorname{vol} K = \frac{2^n}{n!}$ đối với dàn $\mathbb{Z}^n$.
:::

::: exercise exr:dgeo-lambda-one {level=3}
Cho $\beta$ là một số Liouville (A5, @def:aclo-liouville), và cho $\alpha = (\sqrt2, \beta)$. Chứng tỏ rằng $1, \sqrt2, \beta$ độc lập trên $\mathbb{Q}$, và rằng $\omega(\alpha) = \infty$ và $\lambda(\alpha) = 1$.
:::

::: exercise exr:dgeo-plane-second {level=3}
Chứng minh $\lambda_1\lambda_2\operatorname{vol} K \leq 4\operatorname{covol}(\Lambda)$ với mọi vật lồi $K$ trong mặt phẳng. Đưa về trường hợp $\lambda_1 = 1$. Dời mỗi đoạn thẳng của $K$ song song với $v_1$ đến độ cao gấp $\lambda_2$ lần độ cao của nó, sao cho nó nằm trong $\lambda_2K$ với cùng độ dài. Sau đó dùng bổ đề Blichfeldt (T2, @lem:geon-blichfeldt).
:::

::: exercise exr:dgeo-quantitative {level=3}
Cho $\alpha \in \mathbb{R}^n$ là một vectơ xấp xỉ kém. Tìm một số $C$ sao cho với mọi $\beta \in \mathbb{R}^n$ và $0 < \varepsilon < 1$, có một số nguyên $q$ với $1 \leq q \leq C\varepsilon^{-n}$ và $\lVert q\alpha_i - \beta_i \rVert \leq \varepsilon$ với mọi $i$.
:::

::: exercise exr:dgeo-khinchin-ends {level=4 source=jarnik1936}
Cho $n = 2$, nên $\frac{\omega}{\omega + 2} \leq \lambda \leq \frac{\omega - 1}2$.

1. Tìm một điểm với $\omega = 2$ và $\lambda = \frac12$. Tìm các điểm với $\omega = \infty$ cho cả hai đầu của các bất đẳng thức.
2. Cho $2 < w < \infty$. Chứng tỏ rằng có một điểm với $\omega = w$ và $\lambda = \frac{w}{w + 2}$. Lấy $\alpha_1$ có các thương riêng $a_{k+1}$ cỡ $q_k^{w-1}$, và chứng tỏ rằng hầu mọi $\alpha_2$ đều dùng được.
:::

::: exercise exr:dgeo-cube-roots {level=2 compute=true}
Tìm mười mẫu số tốt nhất đầu tiên của cặp $(\sqrt[3]2, \sqrt[3]4)$. Với mẫu số nào thì tích của $\sqrt q$ và sai số lớn hơn là nhỏ nhất?
:::

::: exercise exr:dgeo-lean {level=2 lean=true}
Chứng minh định lý Dirichlet cho hai số thực bằng Lean. Xếp các điểm $k(x, y)$ theo môđun $1$ với $0 \leq k \leq N^2$ vào $N^2$ hình vuông.

```lean
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic

theorem dirichlet_two (x y : ℝ) (N : ℕ) (hN : 0 < N) :
    ∃ q : ℕ, ∃ a b : ℤ, 0 < q ∧ q ≤ N ^ 2 ∧
      |q * x - a| < 1 / N ∧ |q * y - b| < 1 / N := by
  sorry
```
:::
