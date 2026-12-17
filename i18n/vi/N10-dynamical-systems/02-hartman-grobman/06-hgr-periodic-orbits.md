---
title: Quỹ đạo tuần hoàn hyperbolic
source: content/N10-dynamical-systems/02-hartman-grobman/06-hgr-periodic-orbits.md
source_hash: "833c73d5"
translator: agent
reviewed_by: ""
---

@sec:orb-flows-maps đã biến một quỹ đạo tuần hoàn của một dòng thành một điểm bất động của ánh xạ Poincaré của nó. Mục này định nghĩa khi nào một quỹ đạo như vậy là hyperbolic, liên hệ định nghĩa với các nhân tử Floquet của N4, và áp dụng định lý Hartman-Grobman cho ánh xạ Poincaré.

## Điểm tuần hoàn của ánh xạ

Cho $p$ là một điểm tuần hoàn của một ánh xạ $f$ có chu kỳ nguyên tố $k$. @sec:hgr-hyperbolic đã nhận xét rằng các đạo hàm $Df^k(p_j)$ tại các điểm $p_j = f^j(p)$ của chu trình là tích của cùng các thừa số $Df(p_i)$ theo các thứ tự vòng quanh. Các tích $XY$ và $YX$ của hai ma trận vuông có cùng đa thức đặc trưng, nên các đạo hàm này đều có cùng các trị riêng, và tính hyperbolic là một tính chất của cả chu trình. Bản thân các thừa số không nhất thiết hyperbolic theo cùng một cách, như câu hỏi đầu tiên ở cuối mục này chỉ ra.

## Quỹ đạo tuần hoàn của dòng

Cho $\Gamma$ là một quỹ đạo tuần hoàn có chu kỳ $T > 0$ của $\mathbf{x}' = \mathbf{f}(\mathbf{x})$, đi qua $\mathbf{p}$, với $\mathbf{f}$ thuộc lớp $C^1$. Theo @thm:dep-differentiable, $Y(t) = D\varphi_t(\mathbf{p})$ là nghiệm của phương trình biến phân
$$ Y' = D\mathbf{f}(\varphi_t(\mathbf{p})) \, Y , \qquad Y(0) = I , $$
một hệ tuyến tính có các hệ số tuần hoàn chu kỳ $T$. Ma trận đơn đạo (@def:lvar-monodromy) của nó là $D\varphi_T(\mathbf{p})$. Các nhân tử Floquet của $\Gamma$ là các trị riêng của ma trận này.

::: proposition prop:hgr-cycle-multipliers (Các nhân tử của một quỹ đạo tuần hoàn)
Trong bối cảnh này, cho $P$ là một ánh xạ Poincaré trên một mặt cắt $\Sigma$ đi qua $\mathbf{p}$, như trong @thm:orb-poincare-map. Khi đó $D\varphi_T(\mathbf{p}) \, \mathbf{f}(\mathbf{p}) = \mathbf{f}(\mathbf{p})$, và
$$ \det \big( \mu I - D\varphi_T(\mathbf{p}) \big) = (\mu - 1) \det \big( \mu I - DP(\mathbf{p}) \big) . $$ {#eq:hgr-cycle-char}
Vậy các nhân tử Floquet của $\Gamma$ là $1$ cùng với các trị riêng của $DP(\mathbf{p})$.
:::

::: proof
Lấy đạo hàm $\varphi_T(\varphi_t(\mathbf{p})) = \varphi_t(\mathbf{p})$ theo $t$ tại $t = 0$; quy tắc dây chuyền cho $D\varphi_T(\mathbf{p}) \mathbf{f}(\mathbf{p}) = \mathbf{f}(\mathbf{p})$. Cho $W$ là siêu phẳng $\{ \mathbf{w} : \mathbf{n} \cdot \mathbf{w} = 0 \}$ song song với $\Sigma$, sao cho $\mathbb{R}^n = \mathbb{R} \mathbf{f}(\mathbf{p}) \oplus W$. Với $\mathbf{w} \in W$, lấy đạo hàm $P(\mathbf{x}) = \varphi_{\tau(\mathbf{x})}(\mathbf{x})$ tại $\mathbf{p}$ cho
$$ DP(\mathbf{p}) \mathbf{w} = D\varphi_T(\mathbf{p}) \mathbf{w} + \big( D\tau(\mathbf{p}) \mathbf{w} \big) \, \mathbf{f}(\mathbf{p}) . $$
Vậy $D\varphi_T(\mathbf{p}) \mathbf{w} = DP(\mathbf{p}) \mathbf{w} - (D\tau(\mathbf{p}) \mathbf{w}) \mathbf{f}(\mathbf{p})$, trong đó $DP(\mathbf{p}) \mathbf{w} \in W$. Trong một cơ sở gồm $\mathbf{f}(\mathbf{p})$ và một cơ sở của $W$, ma trận của $D\varphi_T(\mathbf{p})$ là tam giác trên theo khối, với các khối chéo $1$ và $DP(\mathbf{p})$. Đa thức đặc trưng của nó là tích các đa thức đặc trưng của hai khối.
:::

::: definition def:hgr-hyperbolic-cycle (Quỹ đạo tuần hoàn hyperbolic)
Một quỹ đạo tuần hoàn $\Gamma$ của một dòng $C^1$ là một **quỹ đạo tuần hoàn hyperbolic** nếu không nhân tử Floquet nào của nó, ngoài nhân tử tầm thường, nằm trên đường tròn đơn vị. Một cách tương đương, một điểm $\mathbf{p}$ của $\Gamma$ là một điểm bất động hyperbolic của một ánh xạ Poincaré tại $\mathbf{p}$.
:::

Nhân tử tầm thường $1$ thuộc về hướng dọc theo quỹ đạo: một điểm bị dời dọc theo $\Gamma$ vẫn bị dời một lượng như cũ. Nhân tử này không bao giờ loại bỏ được, và đó là lý do định nghĩa bỏ qua nó. Theo @eq:hgr-cycle-char, điều kiện không phụ thuộc vào mặt cắt, vì vế trái không phụ thuộc. Nó cũng không phụ thuộc vào điểm $\mathbf{p}$ của $\Gamma$, vì $D\varphi_T$ tại hai điểm của $\Gamma$ là các ma trận đồng dạng.

Trong mặt phẳng có một nhân tử không tầm thường, và @eq:hgr-cycle-char cùng với @eq:lvar-det-m cho lại @eq:pbt-multiplier: tích của hai nhân tử là $\exp \int_0^T \operatorname{div} \mathbf{f}(\gamma(t)) \, dt$, và một trong hai bằng $1$. Một chu trình phẳng là hyperbolic khi tích phân này khác $0$.

::: example ex:hgr-saddle-cycle (Một chu trình yên ngựa trong không gian)
Trong tọa độ trụ $(r, \theta, z)$, xét
$$ r' = 0.1 \, r (1 - r^2), \qquad \theta' = 1, \qquad z' = 0.1 \, z . $$ {#eq:hgr-saddle-cycle}
Đường tròn $r = 1$, $z = 0$ là một quỹ đạo tuần hoàn có chu kỳ $T = 2\pi$. Trên mặt cắt $\theta = 0$, ánh xạ Poincaré là $P(r, z) = (R(r), \, e^{0.2\pi} z)$, trong đó $R$ là ánh xạ thời gian $2\pi$ của $r' = 0.1 r (1 - r^2)$. Đạo hàm của $0.1 r(1 - r^2)$ tại $r = 1$ là $-0.2$, nên $R'(1) = e^{-0.4\pi} = 0.2846$. Các nhân tử là $1$, $0.2846$ và $e^{0.2\pi} = 1.8745$, và chu trình là hyperbolic kiểu yên ngựa. Các nghiệm trong mặt phẳng $z = 0$ dần tới chu trình, và các nghiệm trên mặt trụ $r = 1$ dần tới nó khi $t \to -\infty$ (@fig:hgr-cycle).
:::

::: figure fig:hgr-cycle {fig=n10-hgr-cycle panels=2 width=1.0}
Chu trình yên ngựa của @eq:hgr-saddle-cycle. (a) Trong không gian: chu trình (màu nhấn), hai nghiệm trong mặt phẳng $z = 0$ xoắn ốc vào nó, và hai nghiệm trên mặt trụ $r = 1$ rời khỏi nó. (b) Ánh xạ Poincaré trên mặt cắt $\theta = 0$, trong tọa độ $(r, z)$, với các quỹ đạo của $P$ gần điểm yên ngựa $(1, 0)$ của nó. Các nhân tử là $0.2846$ và $1.8745$.
:::

Áp dụng cho một ánh xạ Poincaré, @thm:hgr-hartman-grobman mô tả các nghiệm gần một quỹ đạo tuần hoàn hyperbolic. Ánh xạ $P$ liên hợp gần $\mathbf{p}$ với $DP(\mathbf{p})$, nên các giao điểm của các nghiệm gần đó với mặt cắt đi theo kiểu của một ánh xạ tuyến tính. Khi mọi nhân tử không tầm thường nằm bên trong đường tròn đơn vị, mọi nghiệm gần đó dần tới $\Gamma$. Khi một số nằm bên trong và một số nằm bên ngoài, như trong @ex:hgr-saddle-cycle, các nghiệm dần tới $\Gamma$ tạo thành một tập có số chiều thấp hơn.

::: check chk:hgr-periodic-orbits
1. Một ánh xạ của mặt phẳng có một chu trình $2$ điểm $\{p_0, p_1\}$ với $Df(p_0) = \operatorname{diag}(2, \frac14)$ và $Df(p_1) = \operatorname{diag}(\frac13, 3)$. Chu trình có hyperbolic không?
2. Đổi @eq:hgr-saddle-cycle thành $z' = -0.1 z$. Các nhân tử là gì, và đó là loại chu trình nào?
3. Vì sao một quỹ đạo tuần hoàn của một dòng luôn có nhân tử $1$, còn một điểm tuần hoàn của một ánh xạ thì không nhất thiết?
:::
