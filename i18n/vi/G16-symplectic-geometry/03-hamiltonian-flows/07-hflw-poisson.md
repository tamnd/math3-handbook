---
title: "Móc không cần dạng"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/07-hflw-poisson.md
source_hash: "bee1effc"
translator: agent
reviewed_by: ""
---

Phương trình $f' = \{f, H\}$ cần một móc và một hàm. Nó không cần một dạng symplectic. Không gian các mômen động lượng của một vật rắn có số chiều $3$, nên nó không có dạng symplectic. Nhưng nó có một móc, và phương trình Euler có dạng $f' = \{f, H\}$.

::: definition def:hflw-poisson-manifold (Đa tạp Poisson) {lean="none: Mathlib has no Poisson manifolds"}
Một **đa tạp Poisson** là một đa tạp $P$ cùng với một ánh xạ $\{\cdot, \cdot\}$ cho một hàm trơn $\{f, g\}$ với mỗi hai hàm trơn trên $P$. Ánh xạ này là song tuyến tính trên $\mathbb{R}$ và phản đối xứng, và nó thỏa mãn quy tắc Leibniz và đồng nhất thức Jacobi, như trong các quy tắc 2 và 3 của @prop:hflw-bracket-rules.
:::

Theo quy tắc Leibniz, $f \mapsto \{f, H\}$ là một phép lấy đạo hàm của $C^\infty(P)$. Vậy nó là một trường vectơ (@prop:vff-derivation), và ta gọi nó là trường Hamilton $X_H$ của $H$, như trước:
$$ X_Hf = \{f, H\} . $$ {#eq:hflw-poisson-field}
Do đó $\{f, g\}(x)$ chỉ phụ thuộc vào $df_x$ và $dg_x$. Có một dạng song tuyến tính phản đối xứng $\pi_x$ trên $T_x^*P$ với $\{f, g\}(x) = \pi_x(df_x, dg_x)$. Họ $\pi$ được gọi là *song vectơ* của móc. Hạng của $\pi_x$ là *hạng* của $P$ tại $x$. Nó là số chiều của không gian gồm mọi $X_H(x)$, và nó là số chẵn. Một hàm $C$ với $\{C, f\} = 0$ với mọi $f$ được gọi là một *hàm Casimir*. Nó không đổi dọc theo mỗi dòng Hamilton.

- Một đa tạp symplectic là một đa tạp Poisson, và hạng của nó là $\dim M$ tại mỗi điểm.
- Mỗi đa tạp có móc $0$. Hạng là $0$, và mọi hàm đều là hàm Casimir.
- Trên $M \times \mathbb{R}$ với $M$ symplectic, lấy móc của $M$ với mỗi giá trị cố định của tọa độ cuối $s$. Hạng là $\dim M$ và $s$ là một hàm Casimir.

## Đồng nhất thức Jacobi cho các hàm tuyến tính

Với một móc được cho bằng một công thức, phần khó nằm ở đồng nhất thức Jacobi. Nó là một đồng nhất thức cho mọi hàm, nhưng chỉ cần kiểm tra nó trên các tọa độ.

::: lemma lem:hflw-jacobiator (Đồng nhất thức Jacobi trên các tọa độ) {lean="none: Mathlib has no Poisson manifolds"}
Cho $\{\cdot, \cdot\}$ là song tuyến tính và phản đối xứng, và cho nó thỏa mãn quy tắc Leibniz. Cho
$$ J(f, g, k) = \{f, \{g, k\}\} + \{g, \{k, f\}\} + \{k, \{f, g\}\} . $$ {#eq:hflw-jacobiator}
Khi đó $J(f, g, k)(x)$ chỉ phụ thuộc vào $df_x$, $dg_x$ và $dk_x$. Vậy $J = 0$ nếu tại mỗi điểm $x$ nó bằng $0$ với các hàm có vi phân sinh ra $T_x^*P$.
:::

::: proof
Hàm $J$ đổi dấu nếu ta đổi chỗ hai đối số. Vậy chỉ cần chỉ ra rằng $J$ là một phép lấy đạo hàm theo $k$. Ta khai triển $J(f, g, hk)$ bằng quy tắc Leibniz:
$$ \begin{aligned} \{f, \{g, hk\}\} &= h\{f, \{g, k\}\} + \{f, h\}\{g, k\} + k\{f, \{g, h\}\} + \{f, k\}\{g, h\} , \\ \{g, \{hk, f\}\} &= h\{g, \{k, f\}\} + \{g, h\}\{k, f\} + k\{g, \{h, f\}\} + \{g, k\}\{h, f\} , \\ \{hk, \{f, g\}\} &= h\{k, \{f, g\}\} + k\{h, \{f, g\}\} . \end{aligned} $$
Bốn tích của hai móc triệt tiêu nhau theo từng cặp, vì $\{f, h\} = -\{h, f\}$ và $\{k, f\} = -\{f, k\}$. Vậy $J(f, g, hk) = hJ(f, g, k) + kJ(f, g, h)$. Một phép lấy đạo hàm là một trường vectơ, nên giá trị của nó tại $x$ chỉ phụ thuộc vào vi phân tại $x$. Do đó $J(\cdot, \cdot, \cdot)(x)$ là một dạng ba tuyến tính trên $T_x^*P$, và nó bằng $0$ nếu nó bằng $0$ trên một tập sinh.
:::

Cho $\mathfrak{g}$ là một [[lie-algebra|đại số Lie]] có số chiều hữu hạn với không gian đối ngẫu $\mathfrak{g}^*$. Với một hàm $f$ trên $\mathfrak{g}^*$, vi phân $d_\eta f$ tại $\eta$ là một dạng tuyến tính trên $\mathfrak{g}^*$, nên nó là một phần tử của $\mathfrak{g}$. Một phần tử $\xi \in \mathfrak{g}$ cũng là một hàm tuyến tính trên $\mathfrak{g}^*$, đó là $\eta \mapsto \langle \eta, \xi \rangle$.

::: theorem thm:hflw-lie-poisson (Móc trên không gian đối ngẫu của một đại số Lie) {lean="none: Mathlib has no Poisson manifolds; the case of the cross product is an exercise"}
Công thức
$$ \{f, g\}(\eta) = \bigl\langle \eta, [d_\eta f, d_\eta g] \bigr\rangle $$ {#eq:hflw-lie-poisson}
làm cho $\mathfrak{g}^*$ thành một đa tạp Poisson. Nó là móc Poisson duy nhất trên $\mathfrak{g}^*$ mà các hàm tuyến tính có móc $\{\xi, \zeta\} = [\xi, \zeta]$. Nó được gọi là **móc Lie-Poisson**.
:::

::: proof
Móc của $\mathfrak{g}$ song tuyến tính và phản đối xứng, và @eq:hflw-lie-poisson cũng vậy. Quy tắc Leibniz đúng vì $d_\eta(fg) = f(\eta)\,d_\eta g + g(\eta)\,d_\eta f$. Hàm tuyến tính $\xi$ có vi phân $\xi$ tại mỗi điểm. Vậy $\{\xi, \zeta\}(\eta) = \langle \eta, [\xi, \zeta] \rangle$, và đây lại là một hàm tuyến tính. Với ba hàm tuyến tính
$$ J(\xi, \zeta, \chi) = [\xi, [\zeta, \chi]] + [\zeta, [\chi, \xi]] + [\chi, [\xi, \zeta]] = 0 $$
theo đồng nhất thức Jacobi trong $\mathfrak{g}$. Các vi phân của các hàm tuyến tính tại mỗi điểm lấp đầy $\mathfrak{g}$. Vậy $J = 0$ theo @lem:hflw-jacobiator. Một móc được xác định bởi song vectơ của nó, và song vectơ được xác định bởi các móc của các hàm tuyến tính. Điều này cho tính duy nhất.
:::

## Ba chiều

Đại số Lie của nhóm quay $SO(3)$ là $\mathbb{R}^3$ với tích có hướng (@prop:lgp-so3-cross). Ta dùng tích trong để đồng nhất $\mathbb{R}^3$ với không gian đối ngẫu của nó. Khi đó
$$ \{f, g\}(\eta) = \eta \cdot (\nabla f \times \nabla g) , \qquad X_H(\eta) = \nabla H(\eta) \times \eta . $$ {#eq:hflw-so3}
Công thức thứ hai suy ra từ $\eta \cdot (\nabla f \times \nabla H) = \nabla f \cdot (\nabla H \times \eta)$. Trường $X_H$ trực giao với $\eta$, nên nó tiếp xúc với các mặt cầu $|\eta| = r$. Điều này đúng với mọi hàm $H$, và $|\eta|^2$ là một hàm Casimir. Hạng là $2$ tại $\eta \ne 0$ và là $0$ tại gốc tọa độ.

Trên mặt cầu đơn vị, $X_H$ là trường mà ta đã biết từ @ex:hflw-sphere-height, ở đó $H = h$ cho $\mathbf{e}_3 \times u$. Trên mặt cầu $|\eta| = r$, móc này là móc của dạng diện tích chia cho $r$. Như vậy, một móc trên $\mathbb{R}^3$ gom các móc symplectic của mọi mặt cầu vào một công thức.

::: example ex:hflw-rigid-body (Vật rắn tự do)
Cho một vật có các mômen quán tính chính $I_1, I_2, I_3 > 0$. Theo @thm:rigb-euler-equations, mômen động lượng của nó trong vật thỏa mãn $\mathbf{M}' = \mathbf{M} \times \boldsymbol{\Omega}$ với $\Omega_j = M_j/I_j$. Cho
$$ \eta = -\mathbf{M} , \qquad H(\eta) = \frac12\sum_{j=1}^3 \frac{\eta_j^2}{I_j} . $$ {#eq:hflw-rigid}
Khi đó $H$ là động năng và $\nabla H(\eta) = -\boldsymbol{\Omega}$. Vậy $\nabla H \times \eta = \boldsymbol{\Omega} \times \mathbf{M} = -\mathbf{M}' = \eta'$. Phương trình Euler là phương trình của $H$ đối với móc Lie-Poisson. Dấu trong $\eta = -\mathbf{M}$ là do mômen động lượng được đo trong vật. Không dùng dấu này, ta có thể lấy móc với dấu ngược lại.

Bây giờ cho các mômen là $1, 2, 3$ và cố định một mặt cầu $|\eta| = r > 0$. Một điểm cân bằng là một điểm mà $\nabla H$ là một bội của $\eta$. Các hệ số $\frac1{I_j}$ khác nhau, nên có sáu điểm cân bằng, là $\pm r\mathbf{e}_1$, $\pm r\mathbf{e}_2$ và $\pm r\mathbf{e}_3$. Trên mặt cầu, $H$ có các dạng
$$ H = \frac{r^2}{2} - \frac{\eta_2^2}{4} - \frac{\eta_3^2}{3} = \frac{r^2}{4} + \frac{\eta_1^2}{4} - \frac{\eta_3^2}{12} = \frac{r^2}{6} + \frac{\eta_1^2}{3} + \frac{\eta_2^2}{12} . $$ {#eq:hflw-rigid-levels}
Vậy $\pm r\mathbf{e}_1$ là các điểm cực đại, $\pm r\mathbf{e}_3$ là các điểm cực tiểu, và $\pm r\mathbf{e}_2$ là các điểm yên ngựa. Mức $H = \frac{r^2}{4}$ đi qua các điểm yên ngựa gồm hai đường tròn lớn $\eta_3 = \pm\sqrt3\,\eta_1$. Mỗi mức khác không chứa điểm cân bằng nào, hoặc nó là một cặp điểm cực đại hay điểm cực tiểu. Trong trường hợp thứ nhất, nó là một đường cong compact không chứa không điểm nào của $X_H$, nên các thành phần của nó là các quỹ đạo đóng. @fig:hflw-rigid-body cho thấy bức tranh này. Nó phù hợp với @thm:rigb-stability, trong đó các trục $1$ và $3$ ổn định còn trục $2$ thì không.
:::

::: figure fig:hflw-rigid-body {fig=g16-hflw-rigid-body width=0.62}
Các quỹ đạo của phương trình Euler trên một mặt cầu $|\eta| = r$ với các mômen $1, 2, 3$. Các đường cong nét đậm là hai đường tròn lớn đi qua các điểm yên ngựa $\pm r\mathbf{e}_2$. Các đường cong khác là các quỹ đạo đóng quanh $\pm r\mathbf{e}_1$ và $\pm r\mathbf{e}_3$. Các phần nét đứt nằm ở mặt sau của mặt cầu.
:::

Hai tích phân đầu $|\eta|^2$ và $H$ có vai trò khác nhau. Tích phân đầu thứ nhất đến từ móc và không đổi với mỗi hàm. Tích phân đầu thứ hai không đổi vì nó là hàm của chính dòng đó.

## Các lá

Trên $\mathbb{R}^3$, các dòng của mọi hàm cùng nhau dời một điểm đi khắp mặt cầu của nó và không ra khỏi mặt cầu đó. Một điều tương tự đúng trong trường hợp tổng quát, và ta phát biểu nó mà không chứng minh. Cho $P$ là một đa tạp Poisson có hạng $2k$ tại $x$. Định lý tách của Weinstein [@weinstein1983] nói rằng ở gần $x$, đa tạp $P$ là tích của một đa tạp symplectic và một đa tạp Poisson có móc bằng $0$ tại điểm đó. Với các tọa độ Darboux trên nhân tử thứ nhất, điều này cho các tọa độ $q_1, \dots, q_k, p_1, \dots, p_k, y_1, \dots, y_m$ ở gần $x$ với
$$ \{q_i, p_j\} = \delta_{ij} , \quad \{q_i, q_j\} = \{p_i, p_j\} = \{q_i, y_j\} = \{p_i, y_j\} = 0 , \quad \{y_i, y_j\} = \theta_{ij}(y) , $$ {#eq:hflw-splitting}
trong đó $\theta_{ij}$ bằng $0$ tại điểm $x$. Với một đa tạp symplectic không có tọa độ $y$ nào, và đây là định lý Darboux. Một hệ quả, mà ta cũng phát biểu không chứng minh, là $P$ là hợp rời của các đa tạp symplectic liên thông, gọi là các *lá symplectic* của nó. Lá của $x$ là tập các điểm mà ta đi tới được từ $x$ bằng một số hữu hạn dòng Hamilton. Số chiều của một lá là hạng, và nó có thể thay đổi từ lá này sang lá khác. Trong $\mathbb{R}^3$ các lá là các mặt cầu và gốc tọa độ. Mục 5.4 ở Chương 5 tìm các lá của $\mathfrak{g}^*$ với một chứng minh đầy đủ: chúng là các quỹ đạo của một nhóm.

::: check chk:hflw-poisson
1. $\{f, g\} = x\,(\partial_xf\,\partial_yg - \partial_yf\,\partial_xg)$ có phải là một móc Poisson trên $\mathbb{R}^2$ không? Hạng bằng $0$ ở đâu?
2. Hai trong các mômen của một vật bằng nhau, $I_1 = I_2 \ne I_3$. Chứng tỏ rằng $\eta_3$ không đổi dọc theo mỗi nghiệm.
3. Cho $P$ liên thông với hạng $\dim P$ tại mỗi điểm. Những hàm nào là hàm Casimir?
:::
