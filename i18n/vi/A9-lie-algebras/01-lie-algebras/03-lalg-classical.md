---
title: "Các đại số cổ điển"
source: content/A9-lie-algebras/01-lie-algebras/03-lalg-classical.md
source_hash: "6a4667aa"
translator: agent
reviewed_by: ""
---

## Các ma trận có vết không

::: definition def:lalg-classical (Các đại số Lie cổ điển)
Cho $V$ là một không gian vectơ có số chiều $n$ trên $k$.

1. Khi lấy các ánh xạ tuyến tính làm phần tử, **đại số Lie tuyến tính tổng quát** $\mathfrak{gl}(V)$ là không gian các ánh xạ tuyến tính $V \to V$ với móc $[x, y] = xy - yx$. Dạng ma trận của nó là $\mathfrak{gl}_n$, các ma trận $n \times n$ trên $k$ với cùng móc ấy.
2. Trong đó, **đại số Lie tuyến tính đặc biệt** $\mathfrak{sl}_n$ là không gian các $x \in \mathfrak{gl}_n$ với $\operatorname{tr} x = 0$.
3. Cho $\beta$ là một dạng song tuyến tính không suy biến trên $V$. Nếu $\beta$ đối xứng, **đại số Lie trực giao** $\mathfrak{so}(V, \beta)$ là không gian các $x \in \mathfrak{gl}(V)$ với $\beta(xv, w) + \beta(v, xw) = 0$ với mọi $v, w \in V$. Nếu $\beta$ thay phiên, cùng điều kiện ấy xác định **đại số Lie symplectic** $\mathfrak{sp}(V, \beta)$.
:::

::: lean def:lalg-classical
:::

Theo @prop:lalg-associative, $\mathfrak{gl}(V)$ và $\mathfrak{gl}_n$ là các đại số Lie. Với $\mathfrak{sl}_n$, vết của @def:trace có $\operatorname{tr}(xy) = \operatorname{tr}(yx)$, nên $\operatorname{tr}[x, y] = 0$. Với các dạng, nếu $x$ và $y$ thỏa mãn điều kiện, thì $\beta(xyv, w) = -\beta(yv, xw) = \beta(v, yxw)$, và tương tự $\beta(yxv, w) = \beta(v, xyw)$. Trừ hai vế: $\beta([x, y]v, w) = -\beta(v, [x, y]w)$, đó là điều kiện cho $[x, y]$.

Các đơn vị ma trận $E_{ij}$ tạo thành một cơ sở của $\mathfrak{gl}_n$, với $E_{ij} E_{kl} = \delta_{jk} E_{il}$ và
$$ [E_{ij}, E_{kl}] = \delta_{jk} E_{il} - \delta_{li} E_{kj} . $$ {#eq:lalg-matrix-units}
Với $n = 2$, các ma trận $e$, $h$, $f$ của @eq:lalg-efh tạo thành một cơ sở của $\mathfrak{sl}_2$, với
$$ [h, e] = 2e, \qquad [h, f] = -2f, \qquad [e, f] = h . $$ {#eq:lalg-sl2-table}
(@fig:lalg-sl2-table). Chương 2 dựng mọi biểu diễn của $\mathfrak{sl}_2$ từ ba quy tắc này.

::: figure fig:lalg-sl2-table {fig=a9-lalg-sl2-table width=0.7}
Bảng móc của $\mathfrak{sl}_2$ dưới dạng một tam giác: $h$ nhân $e$ với $2$ và nhân $f$ với $-2$, và $[e, f] = h$. Bảng bên phải liệt kê $[x, y]$ với $x$ ở hàng.
:::

## Các ma trận bảo toàn một dạng

Giả sử $\beta$ có ma trận $S$ trong một cơ sở của $V$ (@def:form-matrix). Khi đó $\beta(v, w) = v^{\mathsf T} S w$ với các cột tọa độ $v$ và $w$, và điều kiện của @def:lalg-classical trở thành $x^{\mathsf T} S + S x = 0$ cho ma trận $x$. Vì $S^{\mathsf T} = \pm S$, điều này nói rằng $(Sx)^{\mathsf T} = x^{\mathsf T} S^{\mathsf T} = \pm x^{\mathsf T} S = \mp S x$. Vậy $x \mapsto Sx$ là một song ánh tuyến tính từ đại số ấy lên các ma trận phản đối xứng khi $\beta$ đối xứng, và lên các ma trận đối xứng khi $\beta$ thay phiên. Với $S = I_n$ điều kiện là $x^{\mathsf T} = -x$, và ta viết $\mathfrak{so}_n$ cho các ma trận phản đối xứng $n \times n$. Với ma trận
$$ J_n = \begin{bmatrix} 0 & I_n \\ -I_n & 0 \end{bmatrix} $$
của dạng thay phiên chính tắc trong A2 (@thm:form-symplectic-basis), ta viết $\mathfrak{sp}_{2n}$ cho các ma trận $2n \times 2n$ với $x^{\mathsf T} J_n + J_n x = 0$.

::: proposition prop:lalg-classical-dimensions (Số chiều của các đại số cổ điển) {lean="none: thư viện này chỉ có số chiều của đại số tất cả các ma trận, chưa có của các đại số cổ điển khác"}
Trên mọi trường, $\dim \mathfrak{gl}_n = n^2$ và $\dim \mathfrak{sl}_n = n^2 - 1$, và $\mathfrak{sp}(V, \beta)$ có số chiều $m(2m + 1)$ khi $\dim V = 2m$. Nếu đặc số của $k$ khác $2$, thì $\mathfrak{so}(V, \beta)$ có số chiều $n(n - 1)/2$ khi $\dim V = n$.
:::

::: proof
Các đơn vị ma trận cho $\dim \mathfrak{gl}_n = n^2$. Vết ánh xạ $\mathfrak{gl}_n$ lên $k$, nên hạt nhân $\mathfrak{sl}_n$ của nó có số chiều $n^2 - 1$.

Theo nhận xét trước phát biểu, $\mathfrak{sp}(V, \beta)$ có số chiều $2m(2m + 1)/2 = m(2m + 1)$ của các ma trận đối xứng $2m \times 2m$. Ngoài đặc số $2$, một ma trận phản đối xứng có đường chéo bằng không, nên $\mathfrak{so}(V, \beta)$ có số chiều $n(n - 1)/2$.
:::

Với $x$ có các hàng $(a, b)$ và $(c, d)$, $J_1 x$ có các hàng $(c, d)$ và $(-a, -b)$, và nó đối xứng khi và chỉ khi $d = -a$. Vậy $\mathfrak{sp}_2 = \mathfrak{sl}_2$.

::: example ex:lalg-block-shapes (Hình dạng theo khối)
Viết một ma trận $2n \times 2n$ theo khối thành $x = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ với các khối $n \times n$. Khi đó $J_n x = \begin{bmatrix} C & D \\ -A & -B \end{bmatrix}$. Ma trận này đối xứng khi và chỉ khi $B^{\mathsf T} = B$, $C^{\mathsf T} = C$ và $D = -A^{\mathsf T}$. Vậy
$$ \mathfrak{sp}_{2n} = \left\{ \begin{bmatrix} A & B \\ C & -A^{\mathsf T} \end{bmatrix} : B^{\mathsf T} = B, \ C^{\mathsf T} = C \right\} . $$
Đếm ra $n^2 + n(n + 1) = n(2n + 1)$. Với dạng đối xứng có ma trận $S = \begin{bmatrix} 0 & I_n \\ I_n & 0 \end{bmatrix}$, cùng phép tính cho $Sx = \begin{bmatrix} C & D \\ A & B \end{bmatrix}$. Ma trận này phản đối xứng khi và chỉ khi $B$ và $C$ phản đối xứng và $D = -A^{\mathsf T}$, điều này cho $n^2 + n(n - 1) = 2n(2n - 1)/2$ chiều ngoài đặc số $2$ (@fig:lalg-classical-shapes).
:::

::: figure fig:lalg-classical-shapes {fig=a9-lalg-classical-shapes width=0.95}
Hình dạng theo khối với $n = 3$: đại số trực giao của $S$ (trái), với các khối góc phản đối xứng, và $\mathfrak{sp}_6$ (phải), với các khối góc đối xứng. Các phần tử tự do được tô đậm, các phần tử do các phần tử khác quyết định để trắng, và các số không bắt buộc được ghi $0$.
:::

Nếu $S' = P^{\mathsf T} S P$, thì $x \mapsto P^{-1} x P$ đưa đại số của $S$ lên đại số của $S'$ và giữ nguyên móc. Trên $\mathbb{C}$ mọi dạng đối xứng không suy biến có một cơ sở trực giao (@thm:form-orthogonal-basis). Chia mỗi $v$ trong đó cho một căn bậc hai của giá trị của dạng tại $(v, v)$ làm nó trực chuẩn, nên đại số của $S$ ở trên là một bản sao của $\mathfrak{so}_{2n}(\mathbb{C})$.

## Ma trận tam giác và đại số Heisenberg

Các ma trận tam giác trên $n \times n$ tạo thành một đại số Lie $\mathfrak{b}_n$, và các ma trận tam giác trên ngặt tạo thành $\mathfrak{n}_n$. Mọi móc trong $\mathfrak{b}_n$ nằm trong $\mathfrak{n}_n$.

::: definition def:lalg-heisenberg (Đại số Lie Heisenberg) {lean="none: Mathlib has no Heisenberg Lie algebra in v4.36.0"}
Trên $k$, **đại số Lie Heisenberg** là đại số Lie có cơ sở $x, y, z$ và các móc $[x, y] = z, [x, z] = 0, [y, z] = 0$.
:::

Theo @prop:lalg-jacobi-basis, một phép thử là đủ: $[x, [y, z]] + [y, [z, x]] + [z, [x, y]] = [z, z] = 0$. Đại số này là $\mathfrak{n}_3$: theo @eq:lalg-matrix-units, $x = E_{12}$, $y = E_{23}$ và $z = E_{13}$ thỏa mãn $[E_{12}, E_{23}] = E_{13}$, $[E_{12}, E_{13}] = 0$ và $[E_{23}, E_{13}] = 0$ (@fig:lalg-heisenberg).

::: figure fig:lalg-heisenberg {fig=a9-lalg-heisenberg width=0.8}
Đại số Heisenberg dưới dạng $\mathfrak{n}_3$, với $x = E_{12}$, $y = E_{23}$ và $z = E_{13}$ phía trên đường chéo. Các mũi tên chỉ móc khác không duy nhất $[x, y] = z$.
:::

## Phép quay và tích có hướng

Trên $\mathbb{R}$, các ma trận $L_1$, $L_2$, $L_3$ của @eq:lalg-l-matrices tạo thành một cơ sở của $\mathfrak{so}_3$. Với $\mathbf{v} = (v_1, v_2, v_3)$ đặt
$$ \hat{\mathbf{v}} = v_1 L_1 + v_2 L_2 + v_3 L_3 = \begin{bmatrix} 0 & -v_3 & v_2 \\ v_3 & 0 & -v_1 \\ -v_2 & v_1 & 0 \end{bmatrix} . $$ {#eq:lalg-hat}

::: proposition prop:lalg-so3-cross ($\mathfrak{so}_3$ là tích có hướng) {lean="none: thư viện này chỉ có việc ánh xạ giữ dấu ngoặc, chưa có việc nó là song ánh lên các ma trận phản đối xứng"}
Ánh xạ $\mathbf{v} \mapsto \hat{\mathbf{v}}$ là một song ánh tuyến tính $\mathbb{R}^3 \to \mathfrak{so}_3$. Với mọi $\mathbf{v}, \mathbf{w} \in \mathbb{R}^3$,
$$ \hat{\mathbf{v}} \mathbf{w} = \mathbf{v} \times \mathbf{w} \qquad \text{và} \qquad \widehat{\mathbf{v} \times \mathbf{w}} = [\hat{\mathbf{v}}, \hat{\mathbf{w}}] . $$
Vậy $\mathbb{R}^3$ với tích có hướng đẳng cấu với đại số Lie thực $\mathfrak{so}_3$.
:::

::: proof
Ánh xạ này tuyến tính, và nó là một song ánh vì $L_1$, $L_2$, $L_3$ tạo thành một cơ sở. Các phần tử của $\hat{\mathbf{v}} \mathbf{w}$ là $v_2 w_3 - v_3 w_2$, $v_3 w_1 - v_1 w_3$ và $v_1 w_2 - v_2 w_1$, chính là các phần tử của $\mathbf{v} \times \mathbf{w}$ trong @def:cross-product.

Cả hai vế của quy tắc cuối đều song tuyến tính và thay phiên, nên chỉ cần kiểm tra nó trên các cặp $(\mathbf{e}_1, \mathbf{e}_2)$, $(\mathbf{e}_2, \mathbf{e}_3)$, $(\mathbf{e}_3, \mathbf{e}_1)$. Vì $\hat{\mathbf{e}}_i = L_i$, Mục 1.1 và @eq:lalg-cross-basis cho $\widehat{\mathbf{e}_1 \times \mathbf{e}_2} = L_3 = [L_1, L_2]$, và hai cặp còn lại cũng vậy.
:::

@exr:lalg-so3-cross cho một chứng minh thứ hai. Điều này giải thích hình mở đầu: móc của hai phép quay nhỏ là phép quay nhỏ quanh tích có hướng của hai trục.

::: check chk:lalg-classical
1. Viết ra một cơ sở của $\mathfrak{so}_4$ và đối chiếu số chiều của nó với @prop:lalg-classical-dimensions.
2. Tính $[E_{13}, E_{32}]$ và $[E_{13}, E_{31}]$ trong $\mathfrak{gl}_3$ bằng @eq:lalg-matrix-units.
3. Tìm $\hat{\mathbf{v}}$ với $\mathbf{v} = (1, 2, 3)$, và kiểm tra $\hat{\mathbf{v}} \mathbf{v} = \mathbf{0}$.
:::
