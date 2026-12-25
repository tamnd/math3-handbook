---
title: Bài tập
source: content/G6-riemann-surfaces/02-branched-coverings/exercises.md
source_hash: "5e6f0159"
translator: agent
reviewed_by: ""
---

::: exercise exr:brc-rational-degree {level=1}
Cho $f(z) = (z^3 - 1)/(z^2 + 1)$ trên $\mathbb{P}^1$.

1. Tìm $\deg f$ bằng @prop:brc-rational-degree.
2. Tìm thớ $f^{-1}(\infty)$ và các bội trên đó, và kiểm tra rằng tổng của chúng bằng $\deg f$.
:::

::: exercise exr:brc-joukowski {level=1}
Cho $f(z) = z + 1/z$ trên $\mathbb{P}^1$.

1. Tìm $\deg f$, các điểm phân nhánh và các điểm rẽ nhánh của nó.
2. Kiểm tra @eq:brc-riemann-hurwitz cho $f$.
:::

::: exercise exr:brc-sextic {level=1}
Cho $X$ là mặt của $y^2 = x^6 - 1$. Tìm các điểm rẽ nhánh của $x \colon X \to \mathbb{P}^1$, các điểm của $X$ phía trên $\infty$, và giống của $X$.
:::

::: exercise exr:brc-degree-one {level=1}
1. Chứng tỏ rằng một ánh xạ chỉnh hình bậc $1$ giữa các mặt Riemann compact là song chỉnh hình.
2. Chứng tỏ rằng không có ánh xạ chỉnh hình khác hằng nào từ $\mathbb{P}^1$ vào một hình xuyến $\mathbb{C} / \Lambda$.
:::

::: exercise exr:brc-fibre-count {level=2}
Cho $f \colon X \to Y$ là một phủ rẽ nhánh bậc $n$.

1. Chứng tỏ rằng thớ phía trên $q$ có $n - \sum_{p \in f^{-1}(q)} (e_p - 1)$ điểm.
2. Chứng tỏ rằng mỗi $q \in Y$ có một lân cận $V$ sao cho mỗi thớ phía trên $V$ có ít nhất bằng số điểm của thớ phía trên $q$.
:::

::: exercise exr:brc-trigonal {level=2}
Cho $X$ là mặt của $y^3 = x^4 - 1$. Tìm các bội của $x \colon X \to \mathbb{P}^1$ phía trên bốn nghiệm của $x^4 = 1$ và phía trên $\infty$, và chứng tỏ rằng $X$ có giống $3$.
:::

::: exercise exr:brc-fermat-quotient {level=2}
Cho $C_d$ là đường cong Fermat $x^d + y^d = z^d$, và cho $G$ là nhóm các ánh xạ $(x : y : z) \mapsto (a x : b y : z)$ với $a^d = b^d = 1$.

1. Chứng tỏ rằng $G$ có cấp $d^2$ và tác động trên $C_d$, và rằng $(x : y : z) \mapsto (x^d : z^d)$ là hằng trên các quỹ đạo của nó.
2. Tìm các điểm của $C_d$ có nhóm con ổn định không tầm thường, và ký hiệu của tác động.
3. Tìm giống của $C_d$ bằng @eq:brc-quotient-rh.
:::

::: exercise exr:brc-cubic-monodromy {level=2}
Cho $f(z) = z^3 - 3z$ trên $\mathbb{P}^1$.

1. Tìm các điểm phân nhánh của $f$, cùng các bội của chúng, và các điểm rẽ nhánh của nó.
2. Với điểm gốc $0$, chứng tỏ rằng các đơn đạo địa phương tại hai điểm rẽ nhánh hữu hạn là các chuyển vị, và tích của chúng là một chu trình độ dài $3$. Hoán vị $\sigma_\infty$ là gì?
:::

::: exercise exr:brc-wp-prime {level=2}
Cho $E = \mathbb{C}/\Lambda$, và xem $\wp'$ như một ánh xạ $E \to \mathbb{P}^1$.

1. Chứng tỏ rằng $\deg \wp' = 3$, và tìm $e_0$.
2. Dùng @eq:brc-riemann-hurwitz chứng tỏ rằng các điểm phân nhánh khác đóng góp thêm $4$ vào tổng, và chúng là các không điểm của $\wp''$, với $e_p - 1$ là cấp của không điểm.
:::

::: exercise exr:brc-equal-genus {level=2}
Cho $f \colon X \to Y$ là một phủ rẽ nhánh giữa các mặt Riemann compact cùng giống $g$.

1. Chứng tỏ rằng nếu $g \ge 2$ thì $f$ là song chỉnh hình.
2. Chứng tỏ rằng nếu $g = 1$ thì $f$ không có điểm phân nhánh nào.
3. Cho một ánh xạ với $g = 0$ và $\deg f = 2$.
:::

::: exercise exr:brc-cells {level=3}
Bài tập này chứng minh @thm:brc-riemann-hurwitz theo cách thứ hai, dùng G5 thay cho một phép tam giác phân được nâng lên. Cho $D_b$ là các đĩa đóng nhỏ rời nhau quanh các điểm rẽ nhánh $b \in B$, như trong @eq:brc-over-disc.

1. Cho $Y'$ là $Y$ bỏ đi phần trong của các $D_b$, và $X' = f^{-1}(Y')$. Chứng tỏ rằng $f \colon X' \to Y'$ là một phép phủ có $n$ lá.
2. Chứng tỏ rằng $\chi(Y') = 2 - 2h - |B|$ và $\chi(X') = 2 - 2g - |f^{-1}(B)|$.
3. Dùng @prop:cell-covering-euler để chứng minh @eq:brc-riemann-hurwitz.
:::

::: exercise exr:brc-plane-curve {level=3}
Điền các chi tiết của chứng minh @prop:brc-plane-curve-genus.

1. Chứng tỏ rằng có thể chọn $O$ và các tọa độ sao cho $O \notin C$ và $(1 : 0)$ không phải là điểm rẽ nhánh của $\pi$.
2. Chứng tỏ rằng $G = F_y / z^{d-1}$ là một hàm phân hình trên $C$ có một cực điểm cấp $d - 1$ tại mỗi điểm phía trên $(1 : 0)$.
3. Chứng tỏ rằng tại một điểm $p$ của $C$ với $z \ne 0$, cấp của $G$ bằng $e_p - 1$.
4. Giải thích vì sao $G$ có số không điểm bằng số cực điểm, tính theo cấp.
:::

::: exercise exr:brc-genus-two {level=3}
Cho $X$ có giống $2$.

1. Chứng tỏ rằng một tự đẳng cấu của $X$ có cấp nguyên tố $p$ có nhiều nhất $2 + 4/(p - 1)$ điểm bất động, nên có nhiều nhất $6$ điểm bất động.
2. Cho $X$ là mặt của $y^2 = x(x^4 - 1)$, và $\varphi(x, y) = (i x, e^{\pi i / 4} y)$. Chứng tỏ rằng $\varphi$ là một tự đẳng cấu của $X$ cấp $8$, với $\varphi^4 = \iota$.
3. Tìm ký hiệu của tác động của $\langle \varphi \rangle$, và kiểm tra @eq:brc-quotient-rh.
:::

::: exercise exr:brc-hurwitz-next {level=3}
Cho $G$ tác động trên một mặt giống $g \ge 2$ với $|G| < 84 (g - 1)$. Chứng tỏ rằng $|G| \le 48 (g - 1)$, và tìm các ký hiệu với $|G| = 48 (g - 1)$ và $|G| = 40 (g - 1)$.
:::

::: exercise exr:brc-hurwitz1891 {level=4 source=hurwitz1891a}
Hurwitz đã đếm các phủ rẽ nhánh của $\mathbb{P}^1$ với các điểm rẽ nhánh cho trước bằng cách đếm các danh sách hoán vị.

1. Cho $B$ hữu hạn và khác rỗng. Chứng tỏ rằng một phủ rẽ nhánh bậc $2$ có tập rẽ nhánh đúng bằng $B$ tồn tại khi và chỉ khi $|B|$ chẵn, và nó là duy nhất.
2. Cho $B$ có bốn điểm. Đếm các danh sách gồm bốn chuyển vị trong $S_3$ có tích bằng $1$ và sinh ra một nhóm bắc cầu. Chứng tỏ rằng, sai khác đẳng cấu, có $4$ phép phủ bậc $3$ với một điểm phân nhánh đơn phía trên mỗi điểm của $B$.
3. Tìm giống của các phép phủ này.
:::

::: exercise exr:brc-macbeath1965 {level=4 source=macbeath1965}
Một nhóm Hurwitz là một nhóm hữu hạn $G \ne 1$ sinh bởi $a$ và $b$ với $a^2 = b^3 = (ab)^7 = 1$.

1. Chứng tỏ rằng một nhóm Hurwitz bằng nhóm con hoán tử của nó.
2. Dùng @thm:brc-existence để chứng tỏ rằng một nhóm Hurwitz $G$ tác động trên một mặt Riemann compact giống $1 + |G|/84$.
3. Nhóm $\operatorname{PSL}(2, \mathbb{F}_8)$ là một nhóm Hurwitz cấp $504$. Tìm giống của mặt của nó.
:::

::: exercise exr:brc-compute {level=2 compute=true}
Dùng gói Go `monodromy`, theo dõi các nghiệm của $y^2 = x^5 - 1$ và của $x^4 + y^4 = 1$ dọc các đường đóng chuẩn quanh các điểm rẽ nhánh của chúng. Báo cáo các đơn đạo địa phương, kiểm tra rằng tích của chúng bằng $1$, và tính các giống bằng @alg:brc-genus.
:::

::: exercise exr:brc-lean-klein {level=2 lean=true}
Đường bậc bốn Klein có $168$ tự đẳng cấu, và phía trên ba điểm rẽ nhánh của thương có $84$, $56$ và $24$ điểm với $e = 2$, $3$ và $7$. Kiểm tra phép đếm Riemann-Hurwitz $2 \cdot 3 - 2 = 168 \cdot (-2) + 84 \cdot 1 + 56 \cdot 2 + 24 \cdot 6$ trong Lean bằng `norm_num`.

```lean
import Mathlib.Tactic.NormNum

example : (2 * 3 - 2 : ℤ) = 168 * (-2) + 84 * 1 + 56 * 2 + 24 * 6 := by
  sorry
```
:::
