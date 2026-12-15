---
title: Trị riêng thực và vectơ riêng vuông góc
source: content/A1-linear-algebra/12-symmetric/01-real-eigenvalues.md
source_hash: "ea579d94"
translator: agent
reviewed_by: ""
---

Nhắc lại từ @def:eigenvalue rằng $\lambda$ là một trị riêng của ma trận vuông $A$ khi $A\mathbf{x} = \lambda\mathbf{x}$ với một vectơ $\mathbf{x} \neq \mathbf{0}$ nào đó, và các trị riêng là các nghiệm của đa thức đặc trưng $\det(A - \lambda I)$. Hai ví dụ sau cho thấy điều gì có thể hỏng với một ma trận không đối xứng.

Phép quay $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ quay mọi vectơ một góc $90^\circ$, nên không vectơ thực nào giữ nguyên phương. Đa thức đặc trưng của nó là $\lambda^2 + 1$, với các nghiệm $i$ và $-i$. Ma trận $A = \begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ có các trị riêng thực 2 và 1, với các vectơ riêng $(1, 0)$ và $(-1, 1)$. Hai vectơ này tạo với nhau một góc $135^\circ$, nên hai đường thẳng mà chúng sinh ra cắt nhau dưới góc $45^\circ$.

Bây giờ xét ma trận đối xứng $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Đa thức đặc trưng của nó là $(2 - \lambda)^2 - 1 = (\lambda - 3)(\lambda - 1)$. Trị riêng 3 có vectơ riêng $(1, 1)$, và trị riêng 1 có vectơ riêng $(-1, 1)$. Tích vô hướng của chúng là $-1 + 1 = 0$: hai vectơ riêng vuông góc với nhau. @fig:orthogonal-eigenvectors đặt hai trường hợp cạnh nhau.

::: figure fig:orthogonal-eigenvectors {fig=a1-orthogonal-eigenvectors width=0.95}
Các đường thẳng riêng của hai ma trận. (a) Với ma trận đối xứng $S$, các đường thẳng chứa các vectơ riêng $(1, 1)$ và $(-1, 1)$ cắt nhau dưới một góc vuông. (b) Với $A$, một ma trận không đối xứng, các đường thẳng chứa $(1, 0)$ và $(-1, 1)$ cắt nhau dưới góc $45^\circ$.
:::

Hai điều quan sát được trong ví dụ này đúng với mọi ma trận đối xứng thực. Chứng minh điều thứ nhất dùng số phức, vì thoạt đầu một nghiệm của đa thức đặc trưng có thể là số phức.

## Vectơ phức

Một số phức có dạng $z = a + bi$ với $a$, $b$ thực và $i^2 = -1$. [Liên hợp phức]{.idx} của nó là $\bar z = a - bi$, và $\bar z z = a^2 + b^2 = |z|^2$ là một số thực không âm, với $|z|^2 = 0$ chỉ khi $z = 0$. Liên hợp của một tích bằng tích các liên hợp, và $z$ là số thực khi và chỉ khi $\bar z = z$.

Một vectơ phức $\mathbf{x} = (x_1, \dots, x_n)$ có các thành phần là số phức, và $\bar{\mathbf{x}}$ là vectơ gồm các liên hợp của chúng. Khi đó
$$ \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = \bar x_1 x_1 + \dots + \bar x_n x_n = |x_1|^2 + \dots + |x_n|^2 , $$ {#eq:sym-complex-length}
là một số thực, và số này dương khi $\mathbf{x} \neq \mathbf{0}$. Với một vectơ thực, nó là bình phương độ dài $\|\mathbf{x}\|^2$. Phép khử làm việc với số phức giống như với số thực, nên một nghiệm phức $\lambda$ của $\det(A - \lambda I)$ có một vectơ riêng phức $\mathbf{x} \neq \mathbf{0}$ với $A\mathbf{x} = \lambda \mathbf{x}$.

## Hai tính chất

::: theorem thm:symmetric-real-eigenvalues (Trị riêng và vectơ riêng của ma trận đối xứng)
Cho $A$ là một ma trận đối xứng thực cỡ $n \times n$.

1. Mọi nghiệm của đa thức đặc trưng của $A$ đều là số thực. Với mỗi trị riêng có một vectơ riêng thực.
2. Các vectơ riêng ứng với hai trị riêng khác nhau thì trực giao: nếu $A\mathbf{x} = \lambda\mathbf{x}$ và $A\mathbf{y} = \mu\mathbf{y}$ với $\lambda \neq \mu$ thì $\mathbf{x} \cdot \mathbf{y} = 0$.
:::

::: proof
1. Cho $\lambda$ là một nghiệm, và $\mathbf{x} \neq \mathbf{0}$ là một vectơ phức với $A\mathbf{x} = \lambda\mathbf{x}$. Lấy liên hợp của từng thành phần. Vì $A$ là ma trận thực nên $A\bar{\mathbf{x}} = \bar\lambda\bar{\mathbf{x}}$. Ta tính số $\bar{\mathbf{x}}^{\mathsf T}A\mathbf{x}$ theo hai cách. Cách thứ nhất: $\bar{\mathbf{x}}^{\mathsf T}(A\mathbf{x}) = \lambda\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$. Cách thứ hai, dùng $A^{\mathsf T} = A$:
$$ \bar{\mathbf{x}}^{\mathsf T}A\mathbf{x} = (A^{\mathsf T}\bar{\mathbf{x}})^{\mathsf T}\mathbf{x} = (A\bar{\mathbf{x}})^{\mathsf T}\mathbf{x} = \bar\lambda\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} . $$
Vậy $(\lambda - \bar\lambda)\, \bar{\mathbf{x}}^{\mathsf T}\mathbf{x} = 0$. Theo @eq:sym-complex-length, thừa số thứ hai dương, nên $\bar\lambda = \lambda$, tức là $\lambda$ là số thực. Khi đó $A - \lambda I$ là một ma trận thực suy biến. Phép khử với số thực tìm được một vectơ thực $\mathbf{x} \neq \mathbf{0}$ trong không gian null của nó, và đó là một vectơ riêng thực.

2. Theo @eq:transpose-dot và $A^{\mathsf T} = A$,
$$ \lambda\, (\mathbf{x} \cdot \mathbf{y}) = (A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y}) = \mathbf{x} \cdot (A\mathbf{y}) = \mu\, (\mathbf{x} \cdot \mathbf{y}) . $$
Vậy $(\lambda - \mu)(\mathbf{x} \cdot \mathbf{y}) = 0$, và $\lambda \neq \mu$ cho $\mathbf{x} \cdot \mathbf{y} = 0$.
:::

::: lean thm:symmetric-real-eigenvalues
:::

Chứng minh phần 2 chỉ dùng quy tắc $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A\mathbf{y})$. Nói bằng lời: một ma trận đối xứng có thể chuyển từ bên này sang bên kia của tích vô hướng. Chỉ một quy tắc này là lý do của mọi điều trong chương.

::: example ex:sym-three-eigen (Trị riêng của một ma trận đối xứng cỡ 3 × 3)
Cho $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$. Tổng mỗi hàng bằng 4, nên $A(1, 1, 1) = 4(1, 1, 1)$, và 4 là một trị riêng. Ma trận $A - I$ có mọi phần tử bằng 1, nên nó có hạng 1, và không gian null của nó là mặt phẳng $x_1 + x_2 + x_3 = 0$. Vậy 1 là một trị riêng, và mọi vectơ khác không của mặt phẳng đó là một vectơ riêng ứng với nó. Đa thức đặc trưng là $(4 - \lambda)(1 - \lambda)^2$, với các nghiệm thực, đúng như phần 1 khẳng định. Mọi vectơ của mặt phẳng đều trực giao với $(1, 1, 1)$, đúng như phần 2 khẳng định.
:::

Trị riêng 1 của ví dụ này lặp lại, và định lý không nói gì về hai vectơ riêng ứng với cùng một trị riêng. Các vectơ $(1, -1, 0)$ và $(1, 0, -1)$ đều nằm trong mặt phẳng đó, và tích vô hướng của chúng bằng 1, nên chúng không trực giao. Mục sau chỉ ra rằng ta luôn chọn được các vectơ riêng trực giao.

::: pitfall pit:sym-real-not-symmetric
Trị riêng thực không làm cho một ma trận trở thành đối xứng. Ma trận $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$ có các trị riêng thực 2 và 1, và các vectơ riêng của nó không trực giao. Tính đối xứng là đủ để có trị riêng thực, nhưng không cần thiết. @exr:sym-real-condition tìm mọi ma trận $\begin{bmatrix} 1 & a \\ b & 1 \end{bmatrix}$ có trị riêng thực.
:::

::: check chk:sym-real
1. Tìm các trị riêng và vectơ riêng của $\begin{bmatrix} 1 & 3 \\ 3 & 1 \end{bmatrix}$, và kiểm tra rằng các vectơ riêng trực giao.
2. Tính $\bar{\mathbf{x}}^{\mathsf T}\mathbf{x}$ với $\mathbf{x} = (1 + i, 2i)$.
3. Một ma trận đối xứng cỡ $3 \times 3$ có vectơ riêng $(1, 2, 2)$ ứng với $\lambda = 5$ và vectơ riêng $(2, a, -1)$ ứng với $\lambda = 2$. Tìm $a$.
:::
