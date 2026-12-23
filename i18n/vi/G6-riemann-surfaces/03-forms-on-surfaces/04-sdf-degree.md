---
title: "Bậc của một vi phân"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/04-sdf-degree.md
source_hash: "d64813b8"
translator: agent
reviewed_by: ""
---

Một hàm phân hình khác không trên một mặt compact có số không điểm bằng số cực điểm. Với một vi phân phân hình khác không trên một mặt giống $g$, hiệu hai số này là $2g - 2$. Chứng minh ở đây cần một hàm phân hình khác hằng trên mặt.

## Đếm không điểm và cực điểm

Cho $X$ là một mặt Riemann compact và $\omega \neq 0$ là một vi phân phân hình trên nó. Theo Mục 3.3, $\omega$ có hữu hạn không điểm và cực điểm. *Bậc* của $\omega$ là số không điểm của nó trừ đi số cực điểm, đếm theo cấp:
$$ \deg \omega = \sum_{p \in X} \operatorname{ord}_p \omega . $$ {#eq:sdf-degree-def}

::: theorem thm:sdf-degree (Bậc của một vi phân) {lean="none: chứng minh cần giống và công thức Riemann-Hurwitz, mà Mathlib không có"}
Cho $X$ là một mặt Riemann compact giống $g$ trên đó có một hàm phân hình khác hằng. Khi đó với mỗi vi phân phân hình $\omega$ khác không trên $X$,
$$ \deg \omega = 2g - 2 . $$ {#eq:sdf-degree}
:::

::: proof
*Mọi bậc đều bằng nhau.* Cho $\omega$ và $\eta$ là các vi phân phân hình khác không. Theo @prop:sdf-quotient, $\omega = \varphi \, \eta$ với một hàm phân hình $\varphi$ khác không, và $\deg \omega = \deg \eta + \sum_p \operatorname{ord}_p \varphi$. Tổng cuối bằng $0$. Với $\varphi$ hằng, mỗi số hạng bằng $0$. Trong trường hợp còn lại, theo @thm:brc-degree, $\varphi$ nhận giá trị $0$ và $\infty$ cùng số lần.

*Bậc của $df$.* Cho $f$ là một hàm phân hình khác hằng. Nó là một ánh xạ chỉnh hình $X \to \mathbb{P}^1$ (@prop:rsurf-meromorphic-maps). Gọi $n$ là bậc của nó (@def:brc-degree) và $e_p$ là bội của nó tại $p$ (@def:brc-multiplicity). Tại một cực điểm $p$ của $f$, cấp của cực điểm là $e_p$. Vậy theo @eq:sdf-order-df, $\operatorname{ord}_p (df)$ bằng $e_p - 1$ nếu $f(p) \neq \infty$, và bằng $- e_p - 1 = (e_p - 1) - 2 e_p$ nếu $f(p) = \infty$. Tổng các $e_p$ trên các cực điểm bằng $n$, nên $\deg (df) = \sum_p (e_p - 1) - 2n$. Công thức Riemann-Hurwitz (@thm:brc-riemann-hurwitz) cho $f \colon X \to \mathbb{P}^1$ nói rằng $2g - 2 = n \cdot (-2) + \sum_p (e_p - 1)$. Vậy $\deg (df) = 2g - 2$.
:::

Chương 4 chứng minh rằng mỗi mặt Riemann compact đều có một hàm phân hình khác hằng. Sau đó có thể bỏ giả thiết này. Mọi ví dụ cho đến giờ đều có những hàm như vậy.

Với một mặt $X$ như trong định lý, có ba trường hợp.

- Với $g = 0$, bậc bằng $-2$, nên mỗi vi phân khác không đều có một cực điểm, và $\Omega(X) = 0$.
- Với $g = 1$, bậc bằng $0$, nên một vi phân chỉnh hình khác không không có không điểm. Thương của hai vi phân như vậy là một hàm chỉnh hình, nên nó là hằng số, và $\dim \Omega(X) \leq 1$.
- Với $g \geq 2$, một vi phân chỉnh hình khác không có đúng $2g - 2$ không điểm, đếm theo cấp.

## Ví dụ

| Mặt | Giống | Vi phân | Không điểm | Cực điểm | Bậc |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{P}^1$ | $0$ | $dz$ | không có | $\infty$, kép | $-2$ |
| $\mathbb{C}/\Lambda$ | $1$ | $dz$ | không có | không có | $0$ |
| $y^2 = x^5 - 1$ | $2$ | $dx/y$ | $\infty$, kép | không có | $2$ |
| $y^2 = x^5 - 1$ | $2$ | $x \, dx/y$ | $(0, \pm i)$, đơn | không có | $2$ |
| Đường bậc bốn Klein | $3$ | $dx/f_y$ | $(0 : 1 : 0)$, bội ba, và $(1 : 0 : 0)$, đơn | không có | $4$ |

::: example ex:sdf-klein-zeros (Hàng cuối)
Cho $f = x^3 y + y^3 + x$ và $P = 1$. Trên phần afin, $\omega_1$ không có không điểm, vì ở đó $x$ hoặc $y$ là một bản đồ. Các điểm ở vô cực là $(1 : 0 : 0)$ và $(0 : 1 : 0)$. Theo @eq:sdf-plane-infinity với $Q = t^{d - 3} = t$, cấp của $\omega_1$ tại $(1 : 0 : 0)$ là cấp của $t = Z/X$ tại đó. Trong bản đồ $X = 1$, đường cong là $s + s^3 t + t^3 = 0$, nên $t$ là một bản đồ tại $(0, 0)$, và cấp bằng $1$. Tại $(0 : 1 : 0)$, ta đổi chỗ $x$ và $y$. Trong bản đồ $Y = 1$ với $r = X/Y$ và $t = Z/Y$, đường cong là $r^3 + t + t^3 r = 0$. Vậy $r$ là một bản đồ, $t = - r^3 + \cdots$, và cấp bằng $3$. Tổng là $4 = 2 \cdot 3 - 2$.
:::

Cùng lập luận đó tìm được các không điểm của $\omega_P$ trên mọi đường cong phẳng trơn. Nếu $P^* (X, Y, Z) = Z^{d - 3} P(X/Z, Y/Z)$ là dạng thuần nhất bậc $d - 3$ ứng với $P$ thì $\omega_P$ triệt tiêu đúng tại các điểm của $C$ mà ở đó $P^* = 0$.

::: check chk:sdf-degree
1. Tìm các không điểm và cực điểm của $d\wp$ trên $\mathbb{C}/\Lambda$, và kiểm tra @eq:sdf-degree.
2. Một vi phân chỉnh hình trên một mặt compact $X$ có đúng hai không điểm, cấp $1$ và $5$, và $X$ có một hàm phân hình khác hằng. Tìm giống của $X$.
3. Tìm các không điểm của $x \, dx/f_y$ trên đường bậc bốn Klein, cùng với cấp của chúng.
:::
