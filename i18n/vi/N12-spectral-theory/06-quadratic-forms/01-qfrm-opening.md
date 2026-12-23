---
title: "Một cái trống có góc lõm"
source: content/N12-spectral-theory/06-quadratic-forms/01-qfrm-opening.md
source_hash: "f46aeee4"
translator: agent
reviewed_by: ""
---

Cho $U = (-1, 1)^2 \setminus ([0, 1] \times [-1, 0])$ là miền hình chữ L ghép từ ba hình vuông đơn vị. Gần gốc tọa độ, nó là hình quạt $0 < \theta < 3\pi/2$. Hàm $w(r, \theta) = r^{2/3} \sin(2\theta/3)$ là phần ảo của $z^{2/3}$, nên nó điều hòa trong hình quạt và triệt tiêu trên hai cạnh của hình quạt. Cho $\chi$ là một hàm trơn, bằng $1$ khi $|x| \le 1/4$ và bằng $0$ khi $|x| \ge 1/2$, và đặt $v = \chi w$. Khi đó $v = 0$ trên biên của $U$, và $\Delta v = w \Delta \chi + 2 \nabla \chi \cdot \nabla w$ bị chặn, vì nó triệt tiêu gần gốc tọa độ.

Nhưng $v$ không nằm trong $H^2(U)$. Với $f(z) = z^{2/3}$, $|\nabla w| = |f'(z)| = \frac{2}{3} r^{-1/3}$. Các đạo hàm cấp hai của $w = \operatorname{Im} f$ là $\pm \operatorname{Re} f''$ và $\pm \operatorname{Im} f''$, nên tổng các bình phương của chúng là $2 |f''|^2 = \frac{8}{81} r^{-8/3}$. Theo phần tử diện tích $r \, dr \, d\theta$,
$$ r |\nabla w|^2 = \tfrac{4}{9} r^{1/3} , \qquad r \sum_{j, k} |\partial_j \partial_k w|^2 = \tfrac{8}{81} r^{-5/3} . $$
Hàm thứ nhất khả tích gần $r = 0$ còn hàm thứ hai thì không (@fig:qfrm-corner).

::: figure fig:qfrm-corner {fig=n12-qfrm-corner width=0.95}
(a) Các đường mức của $w = r^{2/3} \sin(2\theta/3)$ trong hình quạt $0 < \theta < 3\pi/2$. (b) Các mật độ $r |\nabla w|^2 = \frac49 r^{1/3}$ và $r |D^2 w|^2 = \frac{8}{81} r^{-5/3}$ theo $r$, trên các trục lôgarit.
:::

Vậy miền xác định Dirichlet trên $U$ không chứa trong $H^2(U)$. Tuy nhiên, năng lượng thì đã biết từ trước, và trị riêng đầu tiên phải là năng lượng nhỏ nhất của một vectơ đơn vị:
$$ \lambda_1 = \min \Big\{ \int_U |\nabla u|^2 : \int_U |u|^2 = 1 \Big\} . $$
Với hình chữ L, trị riêng này vào khoảng $9.6397238440$ [@foxhenricimoler1967], đạt tại hàm của @fig:qfrm-opening. Một năng lượng xác định một toán tử tự liên hợp như thế nào?
