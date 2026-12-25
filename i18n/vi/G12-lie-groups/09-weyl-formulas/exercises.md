---
title: "Bài tập"
source: content/G12-lie-groups/09-weyl-formulas/exercises.md
source_hash: "3595a1f8"
translator: agent
reviewed_by: ""
---

::: exercise exr:wint-so3-means {level=1}
Viết @eq:wint-class cho $SO(3)$. Tính trung bình của $\operatorname{tr} g$, $(\operatorname{tr} g)^2$ và $(\operatorname{tr} g)^3$. Chúng đếm cái gì?
:::

::: exercise exr:wint-torus {level=1}
@thm:wint-character-formula, @thm:wint-highest-weight và @cor:wint-dimension nói gì nếu $G$ là một xuyến?
:::

::: exercise exr:wint-su3-dimensions {level=1}
Tìm số chiều của $V(3, 0)$, $V(2, 1)$ và $V(2, 2)$ với $SU(3)$.
:::

::: exercise exr:wint-dominant-lists {level=1}
Liệt kê các trọng trội trong $X^*(T)$ và các số chiều cho $SO(3)$, $SO(4)$ và $U(2)$.
:::

::: exercise exr:wint-fourth-moment {level=2}
Tính trung bình của $|\operatorname{tr} g|^4$ trên $U(n)$ với mỗi $n \ge 1$. Dùng @eq:wint-un-dimension, chứng minh rằng $S^2\mathbb{C}^n$ và $\Lambda^2\mathbb{C}^n$ bất khả quy với $n \ge 2$.
:::

::: exercise exr:wint-angle-densities {level=2}
Tìm mật độ của các góc của một phần tử ngẫu nhiên của $Sp(1)$, $SO(3)$ và $SO(4)$.
:::

::: exercise exr:wint-eight-eight {level=2}
Tách $V(1, 1) \otimes V(1, 1)$ với $SU(3)$ bằng tay theo @alg:wint-tensor.
:::

::: exercise exr:wint-powers {level=2}
Tìm các trọng của $\Lambda^k\mathbb{C}^n$ và $S^k\mathbb{C}^n$ dưới $U(n)$, và chứng minh rằng cả hai bất khả quy. Đếm các mẫu của $S^k\mathbb{C}^n$.
:::

::: exercise exr:wint-sp2 {level=2}
Chứng minh công thức số chiều cho $Sp(2)$ trong @ex:wint-dimensions. Tìm các biểu diễn có số chiều $4$, $5$, $10$, $14$ và $16$.
:::

::: exercise exr:wint-so5-so4 {level=2}
Thu hẹp các biểu diễn có số chiều $5$ và $10$ của $SO(5)$ lên $SO(4)$.
:::

::: exercise exr:wint-zero-weight {level=2}
Tìm bội của trọng $0$ trong $V(a, b)$ với $SU(3)$. Đếm các mẫu.
:::

::: exercise exr:wint-quotient-group {level=3}
Cho $Z$ là một nhóm con hữu hạn của tâm của $G$. Chứng minh rằng các biểu diễn bất khả quy của $G/Z$ là các $V(\lambda)$ có $e^\lambda = 1$ trên $Z$. Những $V(a, b)$ nào là biểu diễn của $SU(3)/Z(SU(3))$?
:::

::: exercise exr:wint-cartan-product {level=3}
1. Chứng minh rằng $V(\lambda) \otimes V(\mu)$ chứa $V(\lambda + \mu)$ đúng một lần, và mọi thành phần khác $V(\nu)$ thỏa mãn $\nu < \lambda + \mu$.
2. Khi nào $V(\lambda) \otimes V(\mu)$ chứa biểu diễn tầm thường, và bao nhiêu lần?
:::

::: exercise exr:wint-multiplicity {level=3}
Chứng minh rằng $V(\nu)$ xuất hiện trong $V(\lambda) \otimes V(\mu)$ đúng
$$ n_\nu = \sum_{w \in W} \det(w) \, \dim V(\lambda)_{w(\nu + \rho) - (\mu + \rho)} $$
lần. Suy ra $n_\nu = \dim V(\lambda)_{\nu - \mu}$ nếu $\mu + \kappa$ trội với mọi trọng $\kappa$ của $V(\lambda)$.
:::

::: exercise exr:wint-permutations {level=4 source=rains1998}
Rains [@rains1998] chứng minh rằng $M_k(n)$ là số các hoán vị của $1, \dots, k$ không có dãy con tăng nào dài hơn $n$. Hãy chứng minh các trường hợp sau.

1. $M_k(n) = k!$ với $k \le n$. Với các tổng hình thức của các phân hoạch, cho $U$ cộng $1$ vào một phần theo mọi cách có thể, và cho $D$ bớt đi $1$. Chứng minh rằng $DU - UD = 1$.
2. $M_{n+1}(n) = (n + 1)! - 1$.
3. $M_k(2)$ là số Catalan $\frac{1}{k + 1}\binom{2k}{k}$.
:::

::: exercise exr:wint-power-traces {level=4 source=diaconisshahshahani1994}
Cho $j \ge 1$ và $p_j(g) = \operatorname{tr} g^j$ trên $U(n)$.

1. Chứng minh rằng $p_jA_\rho = \sum_{i=1}^n A_{\rho + j\theta_i}$, và suy ra trung bình của $|p_j|^2$ là $\min(j, n)$.
2. Chứng minh rằng trung bình của $p_j\overline{p_k}$ là $0$ với $j \ne k$.
3. Cho $Z$ là một biến ngẫu nhiên chuẩn phức có phần thực và phần ảo độc lập, mỗi phần có trung bình $0$ và phương sai $\frac12$. Chứng minh rằng $|\operatorname{tr} g|^{2k}$ có cùng trung bình như $|Z|^{2k}$ nếu $n \ge k$.

Diaconis và Shahshahani [@diaconisshahshahani1994] chứng minh rằng khi $n \to \infty$, các vết $p_1, p_2, \dots$ trở nên độc lập, và phân phối của $p_j$ tiến tới phân phối của $\sqrt j\,Z$.
:::

::: exercise exr:wint-count {level=2 compute=true}
Có bao nhiêu biểu diễn bất khả quy của $SU(3)$ có số chiều nhiều nhất là $1000$?
:::

::: exercise exr:wint-even {level=1 lean=true}
Chứng minh trong Lean rằng $(a + 1)(b + 1)(a + b + 2)$ là chẵn với mọi số tự nhiên $a$ và $b$. Vậy @eq:wint-su3-dimension là một số nguyên.

```lean
import Mathlib.Algebra.Group.Nat.Even

example (a b : ℕ) : Even ((a + 1) * (b + 1) * (a + b + 2)) := by
  sorry
```
:::

::: lean exr:wint-even
:::
