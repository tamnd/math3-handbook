---
title: "Phương pháp Bernstein"
source: content/N11-elliptic-equations/05-maximum-principles/06-emx-bernstein.md
source_hash: "8ba283b1"
translator: agent
reviewed_by: ""
---

## Một phương trình cho bình phương của gradient

Một nguyên lý cực đại chặn $u$. Nó có chặn được cả $\nabla u$ không? Bernstein tìm ra một bất đẳng thức cho chính $|\nabla u|^2$. Với $u$ thuộc lớp $C^3$,
$$ \Delta |\nabla u|^2 = 2 |D^2 u|^2 + 2 \nabla u \cdot \nabla (\Delta u) , \qquad |D^2 u|^2 = \sum_{i,j} (\partial_{ij} u)^2 . $$ {#eq:emx-bochner}
Đây là quy tắc đạo hàm của tích: $\partial_{ii} (\partial_j u)^2 = 2 (\partial_{ij} u)^2 + 2 \, \partial_j u \, \partial_{iij} u$. Nếu $u$ điều hòa, thì $\Delta P \ge 0$ với $P = |\nabla u|^2$. Vậy $|\nabla u|$ đạt giá trị lớn nhất trên biên. Số hạng tốt $2 |D^2 u|^2$ vẫn chưa được dùng. Nó bù cho một hàm cắt, và khi đó ta không cần thông tin nào ở biên.

::: proposition prop:emx-bernstein (Cận gradient bên trong)
Cho $f$ thuộc lớp $C^1$ trên $\mathbb{R}$, và cho $u$ thuộc lớp $C^3$ trong hình cầu $B = B_R(y)$ với $-\Delta u = f(u)$ và $|u| \le M$ ở đó. Cho $F$ là giá trị lớn nhất của $|f|$ và $G$ là giá trị lớn nhất của $f'_+$ trên $[-M, M]$. Khi đó
$$ |\nabla u(y)|^2 \le \Big( G + \frac{2n + 16}{R^2} \Big) \Big( M^2 + \frac{R^2}{n} \, M F \Big) . $$ {#eq:emx-bernstein}
:::

::: proof
Ta lấy $y = 0$. Chỉ cần chứng minh cận này cho mỗi bán kính nhỏ hơn rồi cho bán kính tiến tới $R$. Vậy ta có thể giả sử $u$ thuộc lớp $C^3$ trên $\bar B$. Đặt $\zeta = 1 - |x|^2 / R^2$, $P = |\nabla u|^2$ và $z = \zeta^2 P + \lambda u^2$ với $\lambda = G + \frac{2n + 16}{R^2}$.

*Phần thứ nhất.* Từ @eq:emx-bochner và $\nabla (\Delta u) = -f'(u) \nabla u$ ta được $\Delta P \ge 2 |D^2 u|^2 - 2 G P$. Hơn nữa $\nabla P = 2 D^2 u \, \nabla u$, nên
$$ 2 \nabla (\zeta^2) \cdot \nabla P \ge -8 \zeta \, |\nabla \zeta| \, |D^2 u| \, |\nabla u| \ge -2 \zeta^2 |D^2 u|^2 - 8 |\nabla \zeta|^2 P . $$
Ta có $|\nabla \zeta|^2 = 4 |x|^2 / R^4 \le 4 / R^2$, và $\Delta (\zeta^2) = 2 \zeta \Delta \zeta + 2 |\nabla \zeta|^2 \ge -4n / R^2$. Kết hợp lại,
$$ \Delta (\zeta^2 P) = \zeta^2 \Delta P + 2 \nabla (\zeta^2) \cdot \nabla P + P \, \Delta (\zeta^2) \ge -\Big( 2G + \frac{4n + 32}{R^2} \Big) P = -2 \lambda P . $$

*Phần thứ hai.* $\Delta (u^2) = 2 |\nabla u|^2 + 2 u \Delta u = 2P - 2 u f(u) \ge 2P - 2MF$. Vậy $\Delta z \ge -2 \lambda M F$, và đại lượng chưa biết $P$ đã triệt tiêu.

*So sánh.* Hàm $z + \frac{\lambda M F}{n} |x|^2$ có Laplacian không âm. Theo @thm:emx-weak, giá trị của nó tại $0$ không vượt quá giá trị lớn nhất của nó trên $\partial B$, nơi $\zeta = 0$. Vậy $|\nabla u(0)|^2 \le z(0) \le \lambda M^2 + \frac{\lambda M F}{n} R^2$.
:::

Với $f = 0$, cận này là $|\nabla u(y)| \le \sqrt{2n + 16} \, \frac MR$. Hằng số trong @prop:plp-gradient nhỏ hơn, nhưng chứng minh ở đó cần tính chất giá trị trung bình. Chứng minh mới thì không, và nó cho phép $f \ne 0$.

Đây là **phương pháp gradient Bernstein**. Chứng minh cần các đạo hàm tới cấp ba của $u$, nhưng chúng không xuất hiện trong cận.

::: example ex:emx-front (Một cận trong toàn không gian)
Cho $u$ là một nghiệm của $-\Delta u = u - u^3$ trên $\mathbb{R}^2$ thuộc lớp $C^3$ với $|u| \le 1$. Ta dùng mệnh đề với $M = 1$. Giá trị lớn nhất của $|s - s^3|$ trên $[-1, 1]$ là $F = \frac{2}{3 \sqrt 3} = 0.3849$, và $G = 1$. Trong mỗi hình cầu
$$ |\nabla u(y)|^2 \le \Big( 1 + \frac{20}{R^2} \Big) \Big( 1 + \frac{F}{2} R^2 \Big) . $$
Vế phải nhỏ nhất khi $R^2 = \sqrt{40 / F} = 10.19$, và ở đó nó là $8.77$. Vậy $|\nabla u| \le 2.97$ trên toàn mặt phẳng, với mọi nghiệm. Nghiệm $u = \tanh (x_1 / \sqrt 2)$ có gradient lớn nhất là $\frac{1}{\sqrt 2} = 0.707$.
:::

::: check chk:emx-bernstein
1. Cho $u$ điều hòa trên $\mathbb{R}^n$ và bị chặn. @eq:emx-bernstein cho điều gì khi $R \to \infty$?
2. Cho $f' \le 0$, và cho $u$ thuộc lớp $C^3$ trên $\bar U$ với $-\Delta u = f(u)$ trong một $U$ bị chặn. Hãy chứng tỏ rằng $|\nabla u|$ đạt giá trị lớn nhất trên $\bar U$ tại một điểm của $\partial U$.
3. Chứng minh sai ở đâu với $-\operatorname{div}(A \nabla u) = 0$ nếu $A$ chỉ bị chặn?
:::
