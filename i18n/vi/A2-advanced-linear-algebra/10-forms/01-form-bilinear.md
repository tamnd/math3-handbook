---
title: Dạng song tuyến tính
source: content/A2-advanced-linear-algebra/10-forms/01-form-bilinear.md
source_hash: "75c3f021"
translator: agent
reviewed_by: ""
---

## Các dạng và ma trận của chúng

::: definition def:form-bilinear (Dạng song tuyến tính)
Cho $V$ là một không gian vectơ trên một trường $F$. Một **dạng song tuyến tính** trên $V$ là một ánh xạ $B : V \times V \to F$ tuyến tính theo mỗi vị trí khi vị trí kia được giữ cố định:
$$ B(au + bu', v) = aB(u, v) + bB(u', v), \qquad B(u, av + bv') = aB(u, v) + bB(u, v') . $$
Nó [đối xứng]{.idx} khi $B(u, v) = B(v, u)$ và phản đối xứng khi $B(u, v) = -B(v, u)$, với mọi $u$ và $v$.
:::

::: lean def:form-bilinear
:::

Sau đây là bốn ví dụ.

- Tích vô hướng $B(x, y) = x_1y_1 + \dots + x_ny_n$ trên $F^n$ là đối xứng.
- Dạng $B(x, y) = x_1y_1 + x_2y_2 + x_3y_3 - x_4y_4$ trên $\mathbb{R}^4$ là đối xứng, và $B(x, x)$ có thể âm. Vật lý dùng nó để đo các khoảng trong không gian và thời gian.
- Diện tích có hướng $B(u, v) = u_1v_2 - u_2v_1$ trên $F^2$ là phản đối xứng, và $B(v, v) = 0$ với mọi $v$.
- Trên các ma trận $n \times n$, $B(X, Y) = \operatorname{tr}(XY)$ là đối xứng.

Một tích trong Hermite không phải là song tuyến tính, vì nó tuyến tính liên hợp ở vị trí thứ nhất. @sec:form-hermitian trình bày các dạng như vậy.

::: definition def:form-matrix (Ma trận của một dạng song tuyến tính)
Cho $v_1, \dots, v_n$ là một cơ sở của $V$. **Ma trận của dạng** $B$ trong cơ sở này là ma trận $n \times n$ $A$ với các phần tử $a_{ij} = B(v_i, v_j)$.
:::

::: lean def:form-matrix
:::

Nếu $x$ và $y$ là các vectơ tọa độ của $u$ và $v$, thì tính song tuyến tính cho
$$ B(u, v) = \sum_{i,j} x_iy_jB(v_i, v_j) = x^{\mathsf T}Ay . $$ {#eq:form-matrix}
Vậy mọi ma trận $n \times n$ $A$ trên $F$ cho một dạng song tuyến tính trên $F^n$, và mọi dạng song tuyến tính trên $V$ đến từ đúng một ma trận trong một cơ sở cho trước. Dạng đối xứng đúng khi $A^{\mathsf T} = A$, và phản đối xứng đúng khi $A^{\mathsf T} = -A$. Ma trận của diện tích có hướng trong cơ sở chuẩn là $\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$.

## Đổi cơ sở

Cho $w_1, \dots, w_n$ là một cơ sở thứ hai, với $w_j = \sum_i p_{ij}v_i$. Như vậy các cột của $P$ là các tọa độ cũ của các vectơ cơ sở mới. Khi đó
$$ B(w_i, w_j) = (Pe_i)^{\mathsf T}A(Pe_j) = (P^{\mathsf T}AP)_{ij} . $$
Ma trận mới là $P^{\mathsf T}AP$. Với một toán tử tuyến tính, quy tắc là $P^{-1}AP$, nên một dạng song tuyến tính và một toán tử là các đối tượng khác nhau, dù cả hai đều có ma trận vuông.

::: definition def:form-congruent (Ma trận tương đẳng)
Hai ma trận $n \times n$ $A$ và $A'$ trên $F$ là các **ma trận tương đẳng** khi $A' = P^{\mathsf T}AP$ với một ma trận khả nghịch $P$.
:::

::: lean def:form-congruent
:::

Tương đẳng là một quan hệ tương đương, và hai ma trận tương đẳng đúng khi chúng là các ma trận của cùng một dạng song tuyến tính trong hai cơ sở. Các ma trận tương đẳng có cùng hạng, vì $P$ và $P^{\mathsf T}$ khả nghịch. Định thức có thể thay đổi: $\det(P^{\mathsf T}AP) = (\det P)^2\det A$. Vậy nó thay đổi theo một bình phương khác không của $F$. Trên $\mathbb{R}$ dấu của nó không đổi, và trên $\mathbb{C}$ nó không mang thông tin gì.

Khi $P$ trực giao, $P^{\mathsf T} = P^{-1}$, và tương đẳng cũng là đồng dạng. Đây là trường hợp của A1, nơi các trục chính đến từ một $P$ trực giao. Nói chung các trị riêng của $A$ không phải là bất biến của dạng. Ví dụ, $\operatorname{diag}(1, 1)$ và $\operatorname{diag}(4, 9)$ tương đẳng với $P = \operatorname{diag}(2, 3)$.

@fig:form-congruence vẽ một dạng trong hai cơ sở.

::: figure fig:form-congruence {fig=a2-form-congruence width=0.95}
Dạng $Q(x) = 2x_1^2 + 2x_1x_2 + x_2^2$ và đường mức $Q = 1$ của nó (tô màu). Bên trái: cơ sở chuẩn, với ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Bên phải: cơ sở $w_1 = (1, 0)$, $w_2 = (-\frac12, 1)$, trong đó ma trận là $\operatorname{diag}(2, \frac12)$. Các vectơ $w_1$ và $w_2$ không vuông góc, nhưng $B(w_1, w_2) = 0$. Chúng nằm trên hai đường kính liên hợp của hình elip: tiếp tuyến tại đầu mút của đường kính này song song với đường kính kia.
:::

## Căn và các dạng không suy biến

Một dạng song tuyến tính cho một ánh xạ tuyến tính $\beta : V \to V^*$ vào không gian đối ngẫu của Chương 3, với $\beta(u) = B(u, \cdot)$. Trong các cơ sở đối ngẫu, ma trận của nó là $A^{\mathsf T}$.

::: definition def:form-nondegenerate (Dạng không suy biến)
**Căn** của một dạng đối xứng hay phản đối xứng $B$ là không gian con $\operatorname{rad} B$ gồm các vectơ $u$ với $B(u, v) = 0$ với mọi $v$ trong $V$. Dạng là một **dạng không suy biến** khi $\operatorname{rad} B = 0$.
:::

::: lean def:form-nondegenerate
:::

Căn là hạt nhân của $\beta$, và cũng là không gian không của $A$ trong tọa độ. Vậy với $V$ hữu hạn chiều, các điều sau tương đương: $B$ không suy biến, $\beta : V \to V^*$ là một đẳng cấu, và $\det A \neq 0$. Tích vô hướng không suy biến. Dạng $x_1y_1$ trên $F^2$ suy biến, với căn được sinh bởi $(0, 1)$. Hạng của dạng là hạng của $A$, bằng $n - \dim \operatorname{rad} B$.

Một dạng không suy biến cho mỗi không gian con $W$ một không gian trực giao $W^\perp = \{ v : B(w, v) = 0 \text{ với mọi } w \text{ trong } W \}$, và $\dim W + \dim W^\perp = \dim V$ (@exr:form-perp-dim). Nhưng $W \cap W^\perp$ có thể khác không. Với $x^2 - y^2$, đường thẳng qua $(1, 1)$ trực giao với chính nó. Một vectơ $v \neq 0$ với $B(v, v) = 0$ là một [vectơ đẳng hướng]{.idx}. Các đường màu xám của @fig:form-opening được tạo bởi các vectơ đẳng hướng.

::: check chk:form-bilinear
Tìm ma trận của $B(x, y) = x_1y_2 + x_2y_1 + 3x_2y_2$ trên $\mathbb{R}^2$. $B$ có đối xứng không? Nó có không suy biến không? Tìm ma trận của nó trong cơ sở $(1, 0)$, $(1, 1)$.
:::
