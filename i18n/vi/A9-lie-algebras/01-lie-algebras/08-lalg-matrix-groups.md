---
title: "Đại số Lie từ các nhóm ma trận"
source: content/A9-lie-algebras/01-lie-algebras/08-lalg-matrix-groups.md
source_hash: "789c8c57"
translator: agent
reviewed_by: ""
---

Mục này làm cho bức tranh của Mục 1.1 trở nên chính xác. Các đường cong $e^{tX}$ qua phần tử đơn vị có các vectơ tiếp xúc $X$, và các vectơ tiếp xúc này tạo thành các đại số Lie cổ điển của Mục 1.3.

## Đường cong trong các nhóm ma trận

Ta dùng các ma trận khả nghịch $GL_n(\mathbb{R})$, các ma trận $SL_n(\mathbb{R})$ có định thức $1$, các ma trận trực giao $O_n$ với $g^{\mathsf T} g = I$ và các phép quay $SO(3)$ trong $O_3$. Ta cũng dùng nhóm symplectic $Sp_{2n}(\mathbb{R})$ của A2, với $g^{\mathsf T} J_n g = J_n$.

Hàm mũ ma trận của @def:matrix-exponential cho các đường cong trong các nhóm này. Các phần tử của $e^{tX}$ là các chuỗi lũy thừa theo $t$ hội tụ với mọi $t$. Đạo hàm của $e^{tX}$ là $X e^{tX}$, và $e^{tX} e^{-tX} = I$ (@thm:linear-ode). Vậy $t \mapsto e^{tX}$ là một đường cong trong $GL_n(\mathbb{R})$ có giá trị $I$ và vectơ tiếp xúc $X$ tại $t = 0$. Ngoài ra $(e^{X})^{\mathsf T} = e^{X^{\mathsf T}}$.

Nếu $X \in \mathfrak{so}_n$, thì $X^{\mathsf T} = -X$, và $(e^{tX})^{\mathsf T} = e^{-tX} = (e^{tX})^{-1}$. Vậy $e^{tX} \in O_n$. Nếu $X \in \mathfrak{sp}_{2n}$, thì $X^{\mathsf T} J_n = J_n(-X)$. Quy nạp cho $(X^{\mathsf T})^k J_n = J_n (-X)^k$, và lấy tổng chuỗi ta được $e^{tX^{\mathsf T}} J_n = J_n e^{-tX}$. Vậy $(e^{tX})^{\mathsf T} J_n e^{tX} = J_n e^{-tX} e^{tX} = J_n$, và $e^{tX} \in Sp_{2n}(\mathbb{R})$.

::: proposition prop:lalg-det-exp (Định thức của một hàm mũ) {lean="none: the proof triangularizes the matrix over ℂ and takes the exponential of a triangular matrix; the proof is long"}
Với mọi ma trận thực hoặc phức $n \times n$ $X$, $\det e^{X} = e^{\operatorname{tr} X}$.
:::

::: proof
Theo @thm:inv-triangularization trên $\mathbb{C}$, $X = PTP^{-1}$ với $T$ là ma trận tam giác trên có các trị riêng $\lambda_1, \dots, \lambda_n$ trên đường chéo. Lập luận của @thm:exp-diagonal, với $T$ ở chỗ của ma trận chéo, cho $e^{X} = Pe^{T}P^{-1}$. Vì $T^k$ là tam giác trên với các phần tử chéo $\lambda_i^k$, $e^{T}$ là tam giác trên với các phần tử chéo $e^{\lambda_i}$. Theo @prop:triangular-det, $\det e^{X} = \det e^{T} = e^{\lambda_1 + \dots + \lambda_n} = e^{\operatorname{tr} X}$, vì các ma trận đồng dạng có cùng định thức và cùng vết.
:::

Vậy $\det e^{tX} = e^{t \operatorname{tr} X}$, và các đường cong $e^{tX}$ với $X \in \mathfrak{sl}_n$ nằm trong $SL_n(\mathbb{R})$.

::: example ex:lalg-exp-sl2 (Đường cong trong $SL_2$)
Với cơ sở của @eq:lalg-efh, $e^2 = 0$ cho $e^{te} = I + te$, phép trượt có các hàng $(1, t)$ và $(0, 1)$. Ma trận chéo $h$ cho $e^{th} = \operatorname{diag}(e^{t}, e^{-t})$. Cả hai có định thức $1$. Với một ma trận có vết khác $0$, lấy $X$ có các hàng $(1, 1)$ và $(0, 2)$. Các trị riêng của nó là $1$ và $2$, và $e^{X}$ có các hàng $(e, e^2 - e)$ và $(0, e^2)$, trong đó $e$ ở các phần tử là số Euler. Định thức của nó là $e^3 = e^{\operatorname{tr} X}$.
:::

## Các vectơ tiếp xúc tại phần tử đơn vị

Ngược lại, cho $g(t)$ là một đường cong khả vi gồm các ma trận với $g(0) = I$, và đặt $X = g'(0)$. Quy tắc tích đúng với các hàm nhận giá trị ma trận, khi giữ nguyên thứ tự các thừa số.

1. Nếu $g(t) \in O_n$ với mọi $t$, đạo hàm của $g(t)^{\mathsf T} g(t) = I$ tại $t = 0$ là $X^{\mathsf T} + X = 0$. Vậy $X \in \mathfrak{so}_n$.
2. Nếu $g(t) \in Sp_{2n}(\mathbb{R})$ với mọi $t$, đạo hàm của $g(t)^{\mathsf T} J_n g(t) = J_n$ tại $t = 0$ là $X^{\mathsf T} J_n + J_n X = 0$. Vậy $X \in \mathfrak{sp}_{2n}$.
3. Nếu $g(t) \in SL_n(\mathbb{R})$ với mọi $t$, viết $\det g(t)$ thành tổng trên các hoán vị $\sigma$ của $\operatorname{sgn}(\sigma) \prod_i g_{i\sigma(i)}(t)$. Với $\sigma \ne \mathrm{id}$ tích ấy có hai thừa số triệt tiêu tại $t = 0$, nên đạo hàm của nó ở đó bằng $0$. Tích các phần tử chéo có đạo hàm $\operatorname{tr} X$ tại $0$. Vậy $0 = (\det g)'(0) = \operatorname{tr} X$, và $X \in \mathfrak{sl}_n$.

Cùng với các đường cong $e^{tX}$, các vectơ tiếp xúc tại $I$ của $O_n$, $SL_n(\mathbb{R})$ và $Sp_{2n}(\mathbb{R})$ đúng là $\mathfrak{so}_n$, $\mathfrak{sl}_n(\mathbb{R})$ và $\mathfrak{sp}_{2n}(\mathbb{R})$, còn các vectơ tiếp xúc của $GL_n(\mathbb{R})$ là toàn bộ $\mathfrak{gl}_n(\mathbb{R})$. Với $X \in \mathfrak{so}_3$, $\det e^{tX} = e^{t \operatorname{tr} X} = 1$, nên $SO(3)$ có cùng các vectơ tiếp xúc với $O_3$ (@fig:lalg-tangent).

::: figure fig:lalg-tangent {fig=a9-lalg-tangent width=0.8}
Các ma trận đối xứng của $SL_2(\mathbb{R})$ có các hàng $(1 + a, b)$ và $(b, 1 + d)$ tạo thành mặt $(1 + a)(1 + d) - b^2 = 1$. Mặt phẳng tiếp xúc của nó tại $I$, gốc tọa độ, là $a + d = 0$. Đường cong $e^{th}$ nằm trên mặt ấy và tiếp xúc với đường thẳng của $h$.
:::

## Hoán tử nhóm

::: proposition prop:lalg-group-commutator (Hoán tử nhóm) {lean="none: an expansion of exponentials to second order; the analysis of the error terms is long"}
Cho $X$ và $Y$ là các ma trận thực $n \times n$, và đặt $C(t) = e^{tX} e^{tY} e^{-tX} e^{-tY}$. Khi đó
$$ C(t) = I + t^2 [X, Y] + t^3 R(t) , $$ {#eq:lalg-group-commutator}
trong đó mỗi phần tử của $R(t)$ là một chuỗi lũy thừa theo $t$ hội tụ với mọi $t$. Nói riêng $R(t)$ bị chặn khi $|t| \le 1$.
:::

::: proof
Mỗi phần tử của bốn thừa số là một chuỗi lũy thừa theo $t$ hội tụ với mọi $t$, và theo @prop:ps-product mỗi phần tử của tích cũng vậy. Vậy $C(t) = \sum_{k \ge 0} t^k C_k$ với các ma trận $C_k$ nào đó. Viết bốn thừa số thành $I + tA_m + \frac12 t^2 A_m^2 + \dots$ với $m = 1, 2, 3, 4$, trong đó $A_1 = X$, $A_2 = Y$, $A_3 = -X$ và $A_4 = -Y$. Khi đó $C_0 = I$ và $C_1 = A_1 + A_2 + A_3 + A_4 = 0$. Số hạng bậc $2$ lấy phần $t^2$ của một thừa số, hoặc các phần $t$ của hai thừa số $m < m'$ theo đúng thứ tự:
$$ C_2 = \tfrac12 \sum_m A_m^2 + \sum_{m < m'} A_m A_{m'} = (X^2 + Y^2) + (XY - X^2 - XY - YX - Y^2 + XY) = XY - YX . $$
Đặt $R(t) = \sum_{k \ge 3} t^{k - 3} C_k$. Các phần tử của nó hội tụ với mọi $t$, như các phần tử của $C(t)$, nên chúng liên tục và bị chặn trên $[-1, 1]$.
:::

Vậy bốn bước theo $X$, $Y$, $-X$ và $-Y$ không khép lại. Khoảng hở là $t^2 [X, Y]$ sai khác các số hạng cấp $t^3$ (@fig:lalg-group-commutator). Nếu $X$ và $Y$ là các vectơ tiếp xúc của một nhóm $G$ ở trên, thì $C(t) \in G$, và đường cong $s \mapsto C(\sqrt{s})$, $s \ge 0$, có đạo hàm một phía $[X, Y]$ tại $s = 0$. Các phép tính ở trên chỉ cần một đạo hàm một phía. Vậy móc của hai vectơ tiếp xúc lại là một vectơ tiếp xúc.

::: figure fig:lalg-group-commutator {fig=a9-lalg-group-commutator width=0.85}
Điểm $\mathbf{e}_1$ được dời lần lượt bởi $e^{-tY}$, $e^{-tX}$, $e^{tY}$ và $e^{tX}$, với $X = L_1$, $Y = L_2$ và $t = 0.5$, nhìn từ phía dương của trục $x$. Nó kết thúc ở $C(t)\mathbf{e}_1 = (0.972, 0.226, 0.065)$, một khoảng hở $0.237$, gần với dự đoán $t^2 L_3 \mathbf{e}_1 = 0.25\,\mathbf{e}_2$.
:::

::: check chk:lalg-matrix-groups
1. Tính $e^{tL_3}$ và kiểm tra rằng nó nằm trong $SO(3)$.
2. Dùng @prop:lalg-det-exp để chứng minh rằng $e^{X}$ khả nghịch với mọi ma trận vuông $X$.
3. Với $X = e$ và $Y = f$ trong $\mathfrak{sl}_2$, số hạng $t^2$ của $C(t)$ là gì?
:::
