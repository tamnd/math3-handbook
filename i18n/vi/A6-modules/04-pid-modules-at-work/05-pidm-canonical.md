---
title: Dạng hữu tỉ và dạng Jordan bằng tay
source: content/A6-modules/04-pid-modules-at-work/05-pidm-canonical.md
source_hash: "d186614f"
translator: agent
reviewed_by: ""
---

## Cách làm

Cho $A$ là một ma trận cỡ $n \times n$ trên một trường $F$. Theo @thm:canf-presentation, ma trận $xI - A$ biểu diễn $F[x]$-môđun $V_A$, trong đó $x$ tác động như $A$. Vậy dạng chuẩn Smith của $xI - A$ trên $F[x]$ cho ta mọi thứ:

1. các phần tử monic có bậc ít nhất $1$ trên đường chéo của nó là các nhân tử bất biến $d_1 \mid \dots \mid d_s$, và $A$ đồng dạng với $C(d_1) \oplus \dots \oplus C(d_s)$ (@thm:canf-rational);
2. các lũy thừa nguyên tố $(x - \lambda)^e$ trong phân tích của các $d_i$ là các ước sơ cấp, và khi chúng đều có dạng này, $A$ đồng dạng với tổng của các khối Jordan $J_e(\lambda)$ (@thm:canf-jordan);
3. hai ma trận đồng dạng khi và chỉ khi các ma trận $xI - A$ và $xI - B$ của chúng có cùng dạng chuẩn Smith (@thm:canf-similarity).

Tích $d_1 \cdots d_s$ là đa thức đặc trưng $\chi_A$, và $d_s$ là đa thức tối tiểu. Để kiểm tra dạng Jordan, ta dùng sự kiện số khối $J_e(\lambda)$ với $e \geq k$ bằng $\operatorname{rank}(A - \lambda I)^{k-1} - \operatorname{rank}(A - \lambda I)^k$ (@prop:canf-block-count). @fig:pidm-jordan cho thấy bước chuyển từ đường chéo sang các khối.

::: figure fig:pidm-jordan {fig=a6-pidm-jordan width=0.95}
Từ dạng chuẩn Smith của $xI - C$ đến dạng Jordan của $C$. Bên trái: đường chéo $1, 1, x - 1, (x - 1)^2(x + 1)$. Ở giữa: các ước sơ cấp $x - 1$, $(x - 1)^2$ và $x + 1$, sắp xếp theo trị riêng. Bên phải: dạng Jordan $J_1(1) \oplus J_2(1) \oplus J_1(-1)$, với một khối cho mỗi ước sơ cấp.
:::

## Một ma trận cỡ ba

::: example ex:pidm-canonical-three (Một trị riêng, hai khối)
Cho
$$ B = \begin{pmatrix} 3 & 1 & -1 \\ 0 & 2 & 0 \\ 1 & 1 & 1 \end{pmatrix}, \qquad xI - B = \begin{pmatrix} x - 3 & -1 & 1 \\ 0 & x - 2 & 0 \\ -1 & -1 & x - 1 \end{pmatrix} . $$
Phần tử $-1$ ở vị trí $(1, 2)$ là một phần tử khả nghịch. Đổi chỗ $C_1$ và $C_2$ để đưa nó về góc, rồi làm sạch cột của nó bằng $R_2 + (x - 2)R_1$ và $R_3 - R_1$, và làm sạch hàng của nó bằng $C_2 + (x - 3)C_1$ và $C_3 + C_1$:
$$ \begin{pmatrix} -1 & x - 3 & 1 \\ x - 2 & 0 & 0 \\ -1 & -1 & x - 1 \end{pmatrix} \to \begin{pmatrix} -1 & 0 & 0 \\ 0 & (x - 2)(x - 3) & x - 2 \\ 0 & -(x - 2) & x - 2 \end{pmatrix} . $$
Khối còn lại là $(x - 2)M$ với $M = \begin{pmatrix} x - 3 & 1 \\ -1 & 1 \end{pmatrix}$. Ma trận $M$ có phần tử khả nghịch $1$, và $\det M = (x - 3) + 1 = x - 2$, nên dạng chuẩn Smith của nó là $\operatorname{diag}(1, x - 2)$, và các phép biến đổi trên $M$ cũng là các phép biến đổi trên $(x - 2)M$. Cùng với phép đổi dấu $R_1$, dạng chuẩn Smith của $xI - B$ là
$$ \operatorname{diag}\bigl(1, \ x - 2, \ (x - 2)^2\bigr) . $$
Vậy $B$ có các nhân tử bất biến $x - 2$ và $(x - 2)^2$, với $\chi_B = (x - 2)^3$ và $m_B = (x - 2)^2$. Dạng hữu tỉ của nó là $C(x - 2) \oplus C(x^2 - 4x + 4)$ và dạng Jordan của nó là $J_1(2) \oplus J_2(2)$. Kiểm tra lại: $B - 2I = \begin{pmatrix} 1 & 1 & -1 \\ 0 & 0 & 0 \\ 1 & 1 & -1 \end{pmatrix}$ có hạng $1$, nên có $3 - 1 = 2$ khối, và $(B - 2I)^2 = 0$.
:::

## Hai ma trận cỡ bốn

::: example ex:pidm-canonical-four (Cùng đa thức đặc trưng, không đồng dạng)
Cho
$$ C = \begin{pmatrix} 0 & 1 & 0 & 0 \\ -1 & 2 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 3 & -1 & 2 & -1 \end{pmatrix}, \qquad D = \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & -1 & 2 & 0 \\ 3 & -1 & 2 & -1 \end{pmatrix} . $$
Cả hai đều có $\chi = (x - 1)^3(x + 1)$. Cột cuối của mỗi ma trận là $-e_4$, nên $\chi$ bằng $x + 1$ nhân với đa thức đặc trưng của khối $3 \times 3$ ở góc trên bên trái, và cả hai khối này đều có đa thức đặc trưng $(x - 1)^3$.

Với $C$, đổi chỗ $C_1$ và $C_2$ của $xI - C$ để đưa phần tử $-1$ về góc, rồi làm sạch bằng $R_2 + (x - 2)R_1$, $R_4 + R_1$ và $C_2 + xC_1$. Hàng $2$ trở thành $(0, (x - 1)^2, 0, 0)$, vì $1 + x(x - 2) = (x - 1)^2$. Khối $3 \times 3$ còn lại là
$$ \begin{pmatrix} (x - 1)^2 & 0 & 0 \\ 0 & x - 1 & 0 \\ x - 3 & -2 & x + 1 \end{pmatrix} . $$
Phần tử $-2$ của nó là một phần tử khả nghịch của $\mathbb{Q}[x]$. Làm sạch cột và hàng của phần tử này với các hệ số nhân $\tfrac{x - 1}{2}$, $\tfrac{x - 3}{2}$ và $\tfrac{x + 1}{2}$, ta còn lại phần tử khả nghịch $-2$ và khối $2 \times 2$
$$ (x - 1) \begin{pmatrix} x - 1 & 0 \\ \tfrac{x - 3}{2} & \tfrac{x + 1}{2} \end{pmatrix} . $$
Trong ma trận bên trong, trừ cột $2$ khỏi cột $1$ làm cho phần tử $(2, 1)$ bằng $-2$, một phần tử khả nghịch, và định thức của ma trận này là $\tfrac{1}{2}(x - 1)(x + 1)$. Vậy dạng chuẩn Smith của nó là $\operatorname{diag}(1, (x - 1)(x + 1))$, và dạng chuẩn Smith của $xI - C$ là
$$ \operatorname{diag}\bigl(1, \ 1, \ x - 1, \ (x - 1)^2(x + 1)\bigr) . $$
Các ước sơ cấp là $x - 1$, $(x - 1)^2$ và $x + 1$, nên $C$ đồng dạng với $J_1(1) \oplus J_2(1) \oplus J_1(-1)$, như trong @fig:pidm-jordan. Kiểm tra lại: $C - I$ có hạng $2$, nên trị riêng $1$ có $4 - 2 = 2$ khối.

Với $D$, ta dùng các định thức con. Định thức con cỡ $3 \times 3$ của $xI - D$ trên các hàng $1, 2, 3$ và các cột $1, 2, 3$ là $(x - 1)^3$, và định thức con trên các hàng $1, 2, 4$ và các cột $2, 3, 4$ là $x + 1$:
$$ \det \begin{pmatrix} x & -1 & 0 \\ 0 & x - 1 & -1 \\ -1 & 1 & x - 2 \end{pmatrix} = (x - 1)^3, \qquad \det \begin{pmatrix} -1 & 0 & 0 \\ x - 1 & -1 & 0 \\ 1 & -2 & x + 1 \end{pmatrix} = x + 1 . $$
Hai đa thức này nguyên tố cùng nhau, nên $\Delta_3 = 1$, và dạng chuẩn Smith là $\operatorname{diag}(1, 1, 1, (x - 1)^3(x + 1))$. Vậy $D$ có một nhân tử bất biến, $V_D$ là cyclic, và $D$ đồng dạng với $J_3(1) \oplus J_1(-1)$. Kiểm tra lại: $D - I$ có hạng $3$, nên trị riêng $1$ có một khối.

Theo @thm:canf-similarity, $C$ và $D$ không đồng dạng, mặc dù chúng có cùng đa thức đặc trưng. Chúng thậm chí không có cùng đa thức tối tiểu: $m_C = (x - 1)^2(x + 1)$ và $m_D = (x - 1)^3(x + 1)$.
:::

Hai ví dụ cho thấy hai cách làm. Các phép biến đổi cho ta $P$ và $Q$, mà ở đây ta không ghi lại, nhưng chúng đòi hỏi phải cẩn thận với các phần tử khả nghịch. Các định thức con cho ta đường chéo rất nhanh khi có một định thức con là phần tử khả nghịch hoặc có hai định thức con nguyên tố cùng nhau, nhưng có tới $\binom{n}{k}^2$ định thức con cỡ $k$. Các bài kiểm thử của `examples/A6/pidwork` tính các nhân tử bất biến của $B$, $C$ và $D$ bằng `examples/A4/canonical`, so sánh chúng với các kết quả này, và kiểm tra rằng $C$ và $D$ không đồng dạng.

::: check chk:pidm-canonical
1. Tìm dạng chuẩn Smith của $xI - J_2(5)$ và của $xI - 5I_2$, rồi kết luận rằng hai ma trận này không đồng dạng.
2. Một ma trận $3 \times 3$ có các nhân tử bất biến $x$ và $x^2$. Cho biết dạng hữu tỉ và dạng Jordan của nó.
3. Một ma trận $3 \times 3$ có thể có các nhân tử bất biến $x - 1$ và $(x - 2)^2$ hay không?
:::
