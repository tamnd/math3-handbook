---
title: Ma trận sơ cấp
source: content/A1-linear-algebra/03-matrices/04-elementary-matrices.md
source_hash: "14dc6e7d"
translator: agent
reviewed_by: ""
---

Chương 2 biến đổi một ma trận bằng các [[row-operation|phép biến đổi hàng]]. Mỗi phép biến đổi hàng cũng là một tích: đó là phép nhân bên trái với một ma trận. Điều này biến phép khử thành đại số trên ma trận, và cho ta tiêu chuẩn chính để nhận biết tính khả nghịch.

::: definition def:elementary-matrix (Ma trận sơ cấp)
Một **ma trận sơ cấp** cỡ $n \times n$ là ma trận nhận được từ ma trận đơn vị $I_n$ bằng một phép biến đổi hàng. Có ba loại:

1. $P_{ij}$, nhận từ $I$ bằng phép đổi chỗ $R_i \leftrightarrow R_j$;
2. $D_i(c)$, nhận từ $I$ bằng $R_i \to cR_i$ với $c \neq 0$;
3. $E_{ij}(c)$, nhận từ $I$ bằng $R_i \to R_i + cR_j$ với $i \neq j$.
:::

::: lean def:elementary-matrix
:::

Với $n = 3$, ba ví dụ là
$$ P_{12} = \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad D_2(5) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 5 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad E_{31}(-2) = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ -2 & 0 & 1 \end{bmatrix}. $$

::: proposition prop:row-operation-product (Phép biến đổi hàng là một tích)
Cho $A$ là ma trận cỡ $n \times p$, và cho $E$ là ma trận sơ cấp mà một phép biến đổi hàng tạo ra từ $I_n$. Khi đó cũng phép biến đổi hàng ấy tạo ra $EA$ từ $A$.
:::

::: proof
Theo cách nhìn tích theo hàng, hàng $i$ của $EA$ là hàng $i$ của $E$ nhân với $A$. Đó là tổ hợp của các hàng của $A$ với hệ số là các phần tử của hàng $i$ của $E$. Với một hàng $i$ mà phép biến đổi không thay đổi, hàng $i$ của $E$ là $\mathbf{e}_i$, và hàng $i$ của $EA$ là hàng $i$ của $A$. Với phép đổi chỗ, hàng $i$ của $P_{ij}$ là $\mathbf{e}_j$, nên hàng $i$ của $P_{ij}A$ là hàng $j$ của $A$, và ngược lại. Với $D_i(c)$, hàng $i$ của $D_i(c)$ là $c\mathbf{e}_i$, cho ta $c$ nhân hàng $i$ của $A$. Với $E_{ij}(c)$, hàng $i$ là $\mathbf{e}_i + c\mathbf{e}_j$, cho ta hàng $i$ của $A$ cộng $c$ nhân hàng $j$ của $A$.
:::

::: lean prop:row-operation-product
:::

Vậy để thực hiện một phép biến đổi hàng, ta nhân bên trái với ma trận sơ cấp của nó. Phép nhân bên phải thì tác động lên các cột: $AE$ là kết quả của cùng phép biến đổi đó trên các cột của $A$. Với $E_{ij}(c)$, vai trò của $i$ và $j$ được đổi cho nhau.

## Ba ánh xạ sơ cấp của mặt phẳng

Trong mặt phẳng, ba loại này là ba ánh xạ đơn giản. Phép đổi chỗ $P_{12}$ là phép đối xứng qua đường thẳng $y = x$. Phép co giãn $D_1(c)$ kéo giãn dọc theo trục $x$ với hệ số $c$, và lật mặt phẳng khi $c < 0$. Ma trận $E_{12}(c)$ là một phép trượt: nó giữ nguyên trục $x$ và trượt mỗi đường nằm ngang một đoạn bằng $c$ nhân độ cao của đường đó. @fig:elementary-matrices cho thấy ba ánh xạ này.

::: figure fig:elementary-matrices {fig=a1-elementary-matrices width=1.0}
Ba loại ma trận sơ cấp tác động lên lưới và một ngôi nhà. (a) Phép đổi chỗ $P_{12}$ lấy đối xứng qua đường thẳng $y = x$. (b) Phép co giãn $D_1(2)$ kéo giãn dọc theo trục $x$. (c) Ma trận $E_{12}(1)$ trượt sang phải. Mỗi ánh xạ có một nghịch đảo cùng loại.
:::

## Nghịch đảo của ma trận sơ cấp

Chương 2 đã chỉ ra rằng mỗi phép biến đổi hàng có thể được hoàn tác bằng một phép biến đổi hàng cùng loại. Trong ngôn ngữ ma trận, điều đó có nghĩa là:
$$ P_{ij}^{-1} = P_{ij}, \qquad D_i(c)^{-1} = D_i(1/c), \qquad E_{ij}(c)^{-1} = E_{ij}(-c). $$ {#eq:elementary-inverses}
Chẳng hạn, $E_{ij}(-c)E_{ij}(c)$ là kết quả của $R_i \to R_i - cR_j$ trên $E_{ij}(c)$, theo @prop:row-operation-product. Phép biến đổi này hoàn tác $R_i \to R_i + cR_j$ và cho ra $I$. Vậy mỗi ma trận sơ cấp đều khả nghịch, và nghịch đảo của nó là ma trận sơ cấp.

## Phép khử là một tích

Rút gọn hàng ma trận $A$ là một dãy các phép biến đổi hàng. Nếu các phép biến đổi đó có ma trận sơ cấp lần lượt là $E_1, E_2, \dots, E_k$ thì theo @prop:row-operation-product
$$ E_k \cdots E_2 E_1 A = R , $$ {#eq:elimination-product}
trong đó $R$ là dạng bậc thang rút gọn của $A$. Tích $E = E_k \cdots E_1$ khả nghịch theo @prop:inverse-product, và $EA = R$.

::: example ex:elimination-product (Phép khử là một tích)
Cho $A = \begin{bmatrix} 2 & 1 \\ 6 & 4 \end{bmatrix}$. Phép biến đổi $R_2 \to R_2 - 3R_1$ cho $\begin{bmatrix} 2 & 1 \\ 0 & 1 \end{bmatrix}$. Tiếp theo $R_1 \to R_1 - R_2$ cho $\begin{bmatrix} 2 & 0 \\ 0 & 1 \end{bmatrix}$, và $R_1 \to \tfrac12 R_1$ cho $I$. Vậy
$$ D_1(\tfrac12)\, E_{12}(-1)\, E_{21}(-3)\, A = I . $$
Theo @thm:one-sided-inverse, $A^{-1} = D_1(\tfrac12) E_{12}(-1) E_{21}(-3) = \begin{bmatrix} 2 & -\tfrac12 \\ -3 & 1 \end{bmatrix}$, khớp với @eq:inverse-two. Hoàn tác từng nhân tử theo thứ tự ngược lại:
$$ A = E_{21}(3)\, E_{12}(1)\, D_1(2) . $$
Vậy $A$ là tích của ba ma trận sơ cấp: một phép kéo giãn, một phép trượt, và một phép trượt thứ hai.
:::

Ví dụ này đúng với mọi ma trận khả nghịch. Từ đó ta có định lý chính của mục.

::: theorem thm:invertible-elementary (Ma trận khả nghịch)
Với ma trận $A$ cỡ $n \times n$, các khẳng định sau là tương đương:

1. $A$ khả nghịch;
2. hệ $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{x} = \mathbf{0}$;
3. dạng bậc thang rút gọn của $A$ là $I$;
4. $A$ là tích của các ma trận sơ cấp.
:::

::: proof
Từ 1 suy ra 2: $A\mathbf{x} = \mathbf{0}$ cho $\mathbf{x} = A^{-1}A\mathbf{x} = \mathbf{0}$. Từ 2 suy ra 3: khi không có biến tự do, mỗi cột trong $n$ cột đều có một phần tử trụ, nên dạng bậc thang rút gọn của ma trận vuông $A$ là $I$. Từ 3 suy ra 4: theo @eq:elimination-product, $E_k \cdots E_1 A = I$. Nhân bên trái với $E_1^{-1} \cdots E_k^{-1}$, ta được $A = E_1^{-1} \cdots E_k^{-1}$, là một tích các ma trận sơ cấp theo @eq:elementary-inverses. Từ 4 suy ra 1: các ma trận sơ cấp khả nghịch, và tích của các ma trận khả nghịch cũng khả nghịch, theo @prop:inverse-product.
:::

::: lean thm:invertible-elementary
:::

Đọc cùng với @fig:elementary-matrices, khẳng định 4 là một hình ảnh: mỗi ánh xạ khả nghịch của mặt phẳng là một dãy các phép đối xứng, phép kéo giãn và phép trượt. Chương 6 bổ sung thêm các khẳng định vào danh sách này, và Chương 7 bổ sung một khẳng định về định thức.

::: pitfall pit:left-or-right
Thứ tự các nhân tử là quan trọng. Trong @eq:elimination-product, phép biến đổi hàng đầu tiên là $E_1$, và nó đứng cạnh $A$, ở tận cùng bên phải của tích các ma trận $E$. Phép nhân bên phải với $E$ thực hiện một phép biến đổi cột, không phải phép biến đổi hàng.
:::

::: check chk:elementary-matrices
1. Viết ma trận sơ cấp cỡ $3 \times 3$ ứng với $R_3 \to R_3 + 4R_1$, và nghịch đảo của nó.
2. Tính $P_{12} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} P_{12}$. Tích nào đổi chỗ các hàng?
3. Viết $\begin{bmatrix} 1 & 0 \\ 3 & 2 \end{bmatrix}$ thành tích các ma trận sơ cấp.
:::
