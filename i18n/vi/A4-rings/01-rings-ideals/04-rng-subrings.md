---
title: Vành con
source: content/A4-rings/01-rings-ideals/04-rng-subrings.md
source_hash: "d9ef73e1"
translator: agent
reviewed_by: ""
---

Các số nguyên Gauss nằm trong $\mathbb{C}$, và chúng dùng các phép toán của $\mathbb{C}$. A3 gọi một tập con của một nhóm mà là một nhóm với cùng phép toán là một [[subgroup]]. Vành con là cùng ý tưởng đó cho vành.

## Tiêu chuẩn vành con

::: definition def:rng-subring (Vành con)
Một tập con $S$ của một vành $R$ là một **vành con** của $R$ khi $S$ là một vành với phép cộng và phép nhân của $R$, với cùng phần tử đơn vị $1$ như $R$.
:::

::: lean def:rng-subring
:::

Như với nhóm con, ta không cần kiểm tra mọi tiên đề. Các luật kết hợp và phân phối đúng trong $S$ vì chúng đúng trong $R$.

::: proposition prop:rng-subring-test (Tiêu chuẩn vành con)
Một tập con $S$ của một vành $R$ là một vành con đúng khi:

1. $1 \in S$;
2. $a - b \in S$ với mọi $a, b \in S$;
3. $ab \in S$ với mọi $a, b \in S$.
:::

::: proof
Một vành con có các tính chất này, vì nó đóng với các phép toán và chứa $1$ cùng các phần tử đối của các phần tử của nó. Ngược lại, giả sử $S$ có ba tính chất. Theo các phần 1 và 2, $S$ khác rỗng và đóng với $a - b$, nên nó là một nhóm con của $(R, +)$ theo tiêu chuẩn nhóm con của A3 (@prop:cos-subgroup-test). Nó abel vì $R$ abel. Theo phần 3, phép nhân của $R$ cho một phép nhân trên $S$. Phép nhân này có tính kết hợp và phân phối đối với phép cộng, vì các luật này đúng với mọi phần tử của $R$. Cuối cùng, $1 \in S$ là phần tử đơn vị của $S$.
:::

::: lean prop:rng-subring-test
:::

::: example ex:rng-subrings (Vành con)
1. Mỗi vành trong dãy $\mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R} \subset \mathbb{C}$ là một vành con của vành tiếp theo.
2. $\mathbb{Z}[i]$ là một vành con của $\mathbb{C}$, và $\mathbb{Z}[\sqrt{2}]$ là một vành con của $\mathbb{R}$: chúng chứa $1$, và các công thức của @sec:rng-examples cho thấy chúng đóng với hiệu và tích.
3. Cho $R$ là một vành giao hoán. Các ma trận đường chéo tạo thành một vành con của $M_n(R)$. Các ma trận tam giác trên cũng vậy, vì tích của hai ma trận tam giác trên là tam giác trên. Các ma trận tam giác trên ngặt thì không, vì chúng không chứa $I_n$.
4. Các hàm liên tục tạo thành một vành con $C[0, 1]$ của vành mọi hàm $[0, 1] \to \mathbb{R}$. Các hàm đa thức tạo thành một vành con của $C[0, 1]$.
5. Các đa thức hằng tạo thành một vành con của $R[x]$, và nó là một bản sao của $R$. Ta đồng nhất $R$ với vành con này.
:::

## Các tập con không phải vành con

Điều kiện $1 \in S$ là quan trọng. Các số nguyên chẵn $2\mathbb{Z}$ đóng với hiệu và tích, nhưng chúng không chứa $1$, nên chúng không là một vành con của $\mathbb{Z}$.

::: pitfall pit:rng-other-identity (Một vành bên trong một vành với phần tử đơn vị khác)
Một tập con có thể là một vành với phần tử đơn vị riêng của nó mà vẫn không là vành con. Trong $\mathbb{Z}/6$, tập $S = \{0, 3\}$ đóng với tổng và tích, và $3 \cdot 3 = 9 = 3$. Vậy $S$ là một vành với phần tử đơn vị $3$, một bản sao của $\mathbb{Z}/2$. Nhưng phần tử đơn vị của $\mathbb{Z}/6$ là $1$, không nằm trong $S$, nên $S$ không là vành con. Tương tự, $R \times \{0\}$ trong $R \times R$ là một vành với phần tử đơn vị $(1, 0)$, và nó không là vành con khi $1 \neq 0$ trong $R$.
:::

## Giao và vành con sinh bởi một tập

Giao của một họ bất kỳ các vành con của $R$ là một vành con, vì mỗi tính chất trong ba tính chất của @prop:rng-subring-test đúng trong mỗi thành viên của họ. Với một tập con $X$ của $R$, giao của mọi vành con chứa $X$ là vành con nhỏ nhất chứa $X$. Ta gọi nó là vành con sinh bởi $X$.

Ví dụ, vành con của $\mathbb{C}$ sinh bởi $i$ là $\mathbb{Z}[i]$. Thật vậy, một vành con chứa $i$ thì chứa $1$, và do đó chứa mọi tổng $a + bi$ với các số nguyên $a$ và $b$. Ngược lại, $\mathbb{Z}[i]$ là một vành con chứa $i$. Tương tự, vành con sinh bởi $\sqrt{2}$ trong $\mathbb{R}$ là $\mathbb{Z}[\sqrt{2}]$. Vành con của $\mathbb{R}$ sinh bởi $\sqrt[3]{2}$ cần cả bình phương $\sqrt[3]{4}$, và nó là tập các số $a + b\sqrt[3]{2} + c\sqrt[3]{4}$ với các số nguyên $a, b, c$.

## Tâm

::: definition def:rng-center (Tâm của một vành)
Tâm của một vành $R$ là tập $Z(R) = \{a \in R : ab = ba \text{ với mọi } b \in R\}$.
:::

::: lean def:rng-center
:::

Tâm là một vành con. Nó chứa $1$. Nếu $a$ và $a'$ giao hoán với mọi $b$, thì $(a - a')b = ab - a'b = ba - ba' = b(a - a')$ và $(aa')b = a(ba') = (ab)a' = b(aa')$. Vậy $Z(R)$ thỏa mãn tiêu chuẩn vành con. Vành $R$ giao hoán đúng khi $Z(R) = R$. Tâm của nhóm $R^{\times}$ theo nghĩa của A3 là một tập khác: [[center-of-group|tâm]] của nhóm các phần tử khả nghịch.

::: proposition prop:rng-matrix-center (Tâm của một vành ma trận)
Cho $F$ là một trường và cho $n \geq 1$. Tâm của $M_n(F)$ là tập các ma trận vô hướng $cI_n$ với $c \in F$.
:::

::: proof
Một ma trận vô hướng giao hoán với mọi ma trận, vì $(cI_n)B = cB = B(cI_n)$. Ngược lại, cho $A$ giao hoán với mọi ma trận, và dùng các ma trận $E_{ij}$ của @eq:rng-matrix-units. Tích $AE_{ij}$ có cột $j$ bằng cột $i$ của $A$ và bằng $0$ ở các chỗ khác. Tích $E_{ij}A$ có hàng $i$ bằng hàng $j$ của $A$ và bằng $0$ ở các chỗ khác. So sánh hai tích tại vị trí $(i, j)$ và tại các vị trí khác của hàng $i$ và cột $j$. Với $i \neq j$ điều này cho $A_{ii} = A_{jj}$ và $A_{ki} = 0$ với $k \neq i$. Vậy $A$ là ma trận đường chéo với các phần tử đường chéo bằng nhau.
:::

::: lean prop:rng-matrix-center
:::

Tâm của các quaternion là $\mathbb{R}$, tức là các quaternion $a + 0i + 0j + 0k$. Một số thực giao hoán với mọi quaternion. Ngược lại, nếu $q = a + bi + cj + dk$ giao hoán với $i$, thì $c = d = 0$, và nếu nó cũng giao hoán với $j$, thì $b = 0$.

::: check chk:rng-subrings
1. $\{a + 2bi : a, b \in \mathbb{Z}\}$ có là một vành con của $\mathbb{Z}[i]$ không? Còn $\{2a + bi : a, b \in \mathbb{Z}\}$?
2. Tập các ma trận thực $2 \times 2$ có định thức $1$ có là một vành con của $M_2(\mathbb{R})$ không?
3. Tập các ma trận $\begin{bmatrix} a & b \\ 0 & a \end{bmatrix}$ với $a, b \in \mathbb{R}$ có là một vành con của $M_2(\mathbb{R})$ không? Nó có giao hoán không?
4. Chứng tỏ rằng $q = a + bi + cj + dk$ giao hoán với $i$ đúng khi $c = d = 0$.
:::
