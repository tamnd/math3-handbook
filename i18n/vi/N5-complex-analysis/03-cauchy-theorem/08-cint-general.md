---
title: Dạng tổng quát
source: content/N5-complex-analysis/03-cauchy-theorem/08-cint-general.md
source_hash: "743dca75"
translator: agent
reviewed_by: ""
---

Nhiều tích phân chạy trên nhiều đường cong cùng lúc, chẳng hạn hai đường tròn bao một hình vành khăn. Mục này phát biểu định lý Cauchy cho các tổng đường cong như vậy, với một điều kiện về chỉ số có thể kiểm tra bằng cách đếm.

## Chu trình

Một chu trình là một tổng hình thức $\Gamma = \gamma_1 + \dots + \gamma_m$ của các đường cong đóng trơn từng khúc, trong đó một đường cong có thể xuất hiện nhiều lần và $-\gamma$ là đường cong ngược. Vết của nó là $\Gamma^* = \gamma_1^* \cup \dots \cup \gamma_m^*$, và
$$ \oint_\Gamma f(z) \, dz = \sum_{k = 1}^{m} \oint_{\gamma_k} f(z) \, dz , \qquad n(\Gamma, a) = \sum_{k = 1}^{m} n(\gamma_k, a) \quad (a \notin \Gamma^*) . $$ {#eq:cint-cycle}
Một chu trình nằm trong $U$ nếu vết của nó nằm trong $U$. Theo @thm:cint-index-integer, chỉ số $n(\Gamma, a)$ là một số nguyên, là hằng trên mỗi thành phần của $\mathbb{C} \setminus \Gamma^*$, và bằng $0$ trên thành phần không bị chặn.

::: theorem thm:cint-general (Định lý Cauchy, dạng tổng quát) {lean="none: Mathlib has no cycles and no winding numbers in the plane, and no homology form of the theorem of Cauchy"}
Cho $U$ mở và $f$ chỉnh hình trên $U$. Cho $\Gamma$ là một chu trình trong $U$ với $n(\Gamma, a) = 0$ với mọi điểm $a \notin U$. Khi đó
$$ \oint_\Gamma f(z) \, dz = 0 . $$ {#eq:cint-general}
:::

Chương 4 chứng minh định lý này (@thm:cif-general-formula), sau công thức tích phân Cauchy cho một đĩa. Chứng minh ở đó theo Dixon [@dixon1971], và @exr:cint-dixon đi qua chứng minh này. Điều kiện nói rằng $\Gamma$ không quấn quanh điểm nào mà tại đó $f$ có thể không chỉnh hình. Một đường cong đóng đồng luân không trong $U$ thỏa điều kiện này: với $a \notin U$ hàm $1/(z - a)$ chỉnh hình trên $U$, nên $n(\gamma, a) = 0$ theo @thm:cint-homotopy. Vậy @thm:cint-general bao hàm @thm:cint-simply-connected.

## Hình vành khăn

Cho $A = \{ r < |z - c| < R \}$ là một hình vành khăn với $0 \le r < R \le \infty$. Cho $r < \rho_1 < \rho_2 < R$, và cho $\Gamma = C(c, \rho_2) - C(c, \rho_1)$. Với một điểm $a$ có $|a - c| \le r$ cả hai đường tròn đều có chỉ số $1$ đối với $a$, nên $n(\Gamma, a) = 0$. Với $|a - c| \ge R$ cả hai chỉ số đều bằng $0$. Vậy @thm:cint-general áp dụng được cho mỗi $f$ chỉnh hình trên $A$:
$$ \oint_{C(c, \rho_1)} f(z) \, dz = \oint_{C(c, \rho_2)} f(z) \, dz . $$ {#eq:cint-annulus}
Trên hình vành khăn giữa hai đường tròn, $n(\Gamma, a) = 1$. @fig:cint-annulus vẽ hai đường tròn và các chỉ số của chu trình.

::: figure fig:cint-annulus {fig=n5-cint-annulus width=0.45}
Hình vành khăn $0.5 < |z| < 2.5$ và các đường tròn $C(0, 1)$ và $C(0, 2)$. Chu trình $C(0, 2) - C(0, 1)$ có chỉ số $1$ trên hình vành khăn được tô giữa hai đường tròn và bằng $0$ trên đĩa $|z| < 1$ và bên ngoài $|z| > 2$. Vậy chỉ số của nó bằng $0$ tại mỗi điểm nằm ngoài hình vành khăn, và các tích phân của một hàm chỉnh hình dọc hai đường tròn bằng nhau.
:::

Ở đây @eq:cint-annulus cũng suy ra từ @thm:cint-homotopy. Dạng tổng quát cho thấy tác dụng của nó khi miền có nhiều lỗ thủng. Cho $U = \mathbb{C} \setminus \{ -1, 1 \}$ và $\Gamma = C(0, 3) - C(-1, \frac12) - C(1, \frac12)$. Chỉ số của $\Gamma$ bằng $1 - 1 - 0 = 0$ tại $-1$ và $1 - 0 - 1 = 0$ tại $1$. Vậy tích phân của một hàm chỉnh hình trên $U$ dọc đường tròn lớn bằng tổng các tích phân dọc hai đường tròn nhỏ.

## Lỗ khóa

Một chu trình thường có thể được biến thành một đường cong đóng. Cắt hình vành khăn dọc một bán kính. Đi dọc đường tròn ngoài ngược chiều kim đồng hồ, vào trong dọc vết cắt, dọc đường tròn trong theo chiều kim đồng hồ, rồi trở ra dọc vết cắt. Hai lần đi dọc vết cắt triệt tiêu nhau. Tích phân dọc đường cong lỗ khóa này bằng tích phân dọc chu trình $C(c, \rho_2) - C(c, \rho_1)$. @fig:cint-keyhole-general đặt hai hình cạnh nhau.

::: figure fig:cint-keyhole-general {fig=n5-cint-keyhole-general width=0.85 panels=2}
(a) Chu trình $\Gamma = C(0, 2) - C(0, 0.8)$ trong miền $0.4 < |z| < 2.6$, với $n(\Gamma, a) = 1$ trên hình vành khăn được tô và bằng $0$ ở những chỗ khác ngoài $\Gamma^*$. (b) Một đường cong lỗ khóa đi theo hai đường tròn và nối chúng bằng hai đoạn thẳng dọc trục thực dương, vẽ tách nhau bởi một khe hở $0.12$. Khi khe hở co về $0$, các tích phân dọc hai đoạn thẳng triệt tiêu nhau, và tích phân dọc đường cong lỗ khóa dần tới tích phân dọc $\Gamma$.
:::

Một đường cong lỗ khóa với khe hở dương nằm trong một hình vành khăn có vết cắt, là một miền đơn liên (@chk:cint-homotopy), nên tích phân dọc nó bằng $0$ theo @thm:cint-simply-connected. Chương 6 dùng các đường cong lỗ khóa quanh các vết cắt nhánh, nơi các tích phân dọc hai bờ của vết cắt không triệt tiêu nhau.

Điều kiện của @thm:cint-general yếu hơn đồng luân không. Trong $\mathbb{C} \setminus \{ -1, 1 \}$ một đường cong đi quanh $-1$, rồi quanh $1$, rồi quanh $-1$ theo chiều ngược và cuối cùng quanh $1$ theo chiều ngược có chỉ số $0$ đối với mỗi lỗ thủng, nhưng tôpô chứng tỏ rằng nó không đồng luân không.

::: check chk:cint-general
1. Với $\Gamma = C(0, 2) + C(0, 1)$, tìm $n(\Gamma, a)$ với $|a| < 1$, $1 < |a| < 2$ và $|a| > 2$.
2. Cho $f$ chỉnh hình trên $0 < |z| < 1$. Chứng tỏ rằng $\oint_{C(0, \rho)} f(z) \, dz$ như nhau với mọi $\rho \in (0, 1)$.
3. Tính $\oint_{C(0, 3)} \frac{z \, dz}{z^2 - 1}$ bằng hai đường tròn nhỏ $C(\pm 1, \frac12)$.
:::
