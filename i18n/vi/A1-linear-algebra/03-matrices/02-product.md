---
title: Tích ma trận
source: content/A1-linear-algebra/03-matrices/02-product.md
source_hash: "f87643a9"
translator: agent
reviewed_by: ""
---

Thực hiện một ánh xạ của mặt phẳng rồi đến một ánh xạ khác. Kết quả lại là một ánh xạ bảo toàn tổng và bội, nên theo @rem:every-linear-map nó có một ma trận. Mục này tìm ma trận đó. Ta gọi nó là tích của hai ma trận, và toàn bộ quy tắc nhân suy ra từ chỉ một ý tưởng này.

## Tích là phép hợp

Cho $B$ là ma trận cỡ $n \times p$ và $A$ là ma trận cỡ $m \times n$. Ánh xạ của $B$ đưa $\mathbb{R}^p$ vào $\mathbb{R}^n$, và ánh xạ của $A$ đưa $\mathbb{R}^n$ vào $\mathbb{R}^m$. Vì vậy ta có thể thực hiện $B$ trước và $A$ sau: $\mathbf{x} \mapsto A(B\mathbf{x})$. Theo @eq:columns-images, cột $j$ của ma trận của ánh xạ này là ảnh của $\mathbf{e}_j$, tức là $A(B\mathbf{e}_j) = A\mathbf{b}_j$.

::: definition def:matrix-product (Tích ma trận)
Cho $A$ là ma trận cỡ $m \times n$ và $B$ là ma trận cỡ $n \times p$ với các cột $\mathbf{b}_1, \dots, \mathbf{b}_p$. **Tích ma trận** $AB$ là ma trận cỡ $m \times p$ có các cột $A\mathbf{b}_1, \dots, A\mathbf{b}_p$:
$$ AB = \begin{bmatrix} A\mathbf{b}_1 & A\mathbf{b}_2 & \cdots & A\mathbf{b}_p \end{bmatrix}. $$
Tích chỉ được xác định khi số cột của $A$ bằng số hàng của $B$.
:::

::: lean def:matrix-product
:::

::: theorem thm:product-composition (Tích là phép hợp)
Cho $A$ là ma trận cỡ $m \times n$ và $B$ là ma trận cỡ $n \times p$. Với mọi $\mathbf{x}$ thuộc $\mathbb{R}^p$,
$$ (AB)\mathbf{x} = A(B\mathbf{x}). $$
Vậy ánh xạ của $AB$ là ánh xạ của $B$ rồi tiếp theo là ánh xạ của $A$.
:::

::: proof
Viết $\mathbf{x} = x_1\mathbf{e}_1 + \dots + x_p\mathbf{e}_p$. Khi đó $B\mathbf{x} = x_1\mathbf{b}_1 + \dots + x_p\mathbf{b}_p$. Theo @prop:mulvec-linear, ánh xạ của $A$ bảo toàn tổng và bội, nên
$$ A(B\mathbf{x}) = x_1 A\mathbf{b}_1 + \dots + x_p A\mathbf{b}_p . $$
Vế phải là tổ hợp của các cột của $AB$ với các hệ số $x_1, \dots, x_p$, tức là $(AB)\mathbf{x}$.
:::

::: lean thm:product-composition
:::

Hãy đọc $AB$ từ phải sang trái: $B$ tác động trước. Thứ tự này giống như trong $f(g(x))$, ở đó $g$ tác động trước.

## Bốn cách tính một tích

Định nghĩa cho ta tích theo từng cột. Ba cách khác đến từ chính các số đó theo một thứ tự khác, và cách nào cũng có ích. Cho $A$ cỡ $m \times n$ và $B$ cỡ $n \times p$.

1. *Theo phần tử.* Phần tử ở hàng $i$ và cột $j$ của $AB$ là hàng $i$ của $A$ nhân với cột $j$ của $B$:
$$ (AB)_{ij} = a_{i1}b_{1j} + a_{i2}b_{2j} + \dots + a_{in}b_{nj} = \sum_{k=1}^{n} a_{ik} b_{kj} . $$ {#eq:product-entry}
Đây là tích vô hướng của hàng $i$ của $A$ với cột $j$ của $B$.
2. *Theo cột.* Cột $j$ của $AB$ là $A\mathbf{b}_j$, một tổ hợp của các cột của $A$ với hệ số là các thành phần của $\mathbf{b}_j$. Đây chính là định nghĩa.
3. *Theo hàng.* Hàng $i$ của $AB$ là hàng $i$ của $A$ nhân với $B$, một tổ hợp của các hàng của $B$ với hệ số là các phần tử của hàng $i$ của $A$.
4. *Tổng các tích cột nhân hàng.* $AB$ là tổng theo $k$ của cột $k$ của $A$ nhân với hàng $k$ của $B$. Mỗi số hạng là một ma trận cỡ $m \times p$ với các phần tử $a_{ik}b_{kj}$, gọi là một [tích ngoài]{.idx}.

Cả bốn cách đều cho cùng một tổng $\sum_k a_{ik}b_{kj}$ ở vị trí $(i, j)$, nên chúng trùng nhau. Với công thức phần tử, cột $A\mathbf{b}_j$ có thành phần thứ $i$ bằng $a_{i1}b_{1j} + \dots + a_{in}b_{nj}$, đó chính là @eq:product-entry.

::: example ex:product-four-ways (Một tích, bốn cách)
Cho
$$ A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}, \qquad B = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix}. $$
Theo phần tử, $(AB)_{11} = 1 \cdot 2 + 2 \cdot 1 = 4$, $(AB)_{12} = 1 \cdot 0 + 2 \cdot 3 = 6$, $(AB)_{21} = 3 \cdot 2 + 4 \cdot 1 = 10$ và $(AB)_{22} = 3 \cdot 0 + 4 \cdot 3 = 12$. Theo cột, cột thứ nhất là $2(1, 3) + 1(2, 4) = (4, 10)$. Theo hàng, hàng thứ nhất là $1 \cdot (2, 0) + 2 \cdot (1, 3) = (4, 6)$. Theo tích ngoài,
$$ AB = \begin{bmatrix} 1 \\ 3 \end{bmatrix} \begin{bmatrix} 2 & 0 \end{bmatrix} + \begin{bmatrix} 2 \\ 4 \end{bmatrix} \begin{bmatrix} 1 & 3 \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 6 & 0 \end{bmatrix} + \begin{bmatrix} 2 & 6 \\ 4 & 12 \end{bmatrix} = \begin{bmatrix} 4 & 6 \\ 10 & 12 \end{bmatrix}. $$
:::

@fig:product-four-ways tô màu các số mà mỗi cách trong bốn cách sử dụng.

::: figure fig:product-four-ways {fig=a1-product-four-ways width=1.0}
Bốn cách nhìn tích trong @ex:product-four-ways. Các ô tô màu của $A$ và $B$ là các số tạo nên các ô tô màu của $AB$. (a) Một phần tử là một hàng nhân với một cột. (b) Một cột là $A$ nhân với một cột của $B$. (c) Một hàng là một hàng của $A$ nhân với $B$. (d) Tích là tổng của hai tích ngoài.
:::

## Thứ tự là quan trọng

Trong cùng ví dụ đó,
$$ BA = \begin{bmatrix} 2 & 0 \\ 1 & 3 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix} = \begin{bmatrix} 2 & 4 \\ 10 & 14 \end{bmatrix} \neq AB . $$
Vậy phép nhân ma trận không giao hoán. Hình vẽ giải thích vì sao. Một phép quay rồi đến một phép trượt đưa ngôi nhà tới một chỗ khác với chỗ mà phép trượt rồi đến phép quay đưa tới.

::: example ex:composition-order (Quay và trượt)
Cho $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ là phép trượt và $R = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ là phép quay góc $90^\circ$. Quay trước và trượt sau là
$$ SR = \begin{bmatrix} 1 & -1 \\ 1 & 0 \end{bmatrix}, \qquad \text{và} \qquad RS = \begin{bmatrix} 0 & -1 \\ 1 & 1 \end{bmatrix} $$
là trượt trước và quay sau. Theo dõi $\mathbf{e}_1$: phép quay xoay nó thành $\mathbf{e}_2$, và phép trượt đưa $\mathbf{e}_2$ tới $(1, 1)$. Theo thứ tự ngược lại, phép trượt giữ nguyên $\mathbf{e}_1$, và phép quay xoay nó thành $(0, 1)$.
:::

@fig:composition vẽ cả hai thứ tự trên hình một ngôi nhà.

::: figure fig:composition {fig=a1-composition width=1.0}
Hai thứ tự của cùng hai ánh xạ trên một ngôi nhà. Hàng trên: (a) ngôi nhà, (b) sau phép quay $R$, (c) sau phép trượt $S$, cho ra $SR$. Hàng dưới: (d) ngôi nhà, (e) sau $S$, (f) sau $R$, cho ra $RS$. Các hình cuối khác nhau, nên $SR \neq RS$.
:::

Có những cặp giao hoán với nhau. Mọi ma trận đều giao hoán với chính nó, với ma trận không và với ma trận đơn vị dưới đây. Hai phép quay của mặt phẳng giao hoán với nhau, vì theo cả hai thứ tự ta đều quay một góc bằng tổng hai góc. @exr:commuting hỏi những ma trận nào giao hoán với một ma trận cho trước.

## Ma trận đơn vị và các quy tắc của phép nhân

::: definition def:identity-matrix (Ma trận đơn vị)
**Ma trận đơn vị** $I$ cỡ $n \times n$, hay $I_n$, có các phần tử bằng 1 trên đường chéo và bằng 0 ở mọi chỗ khác. Các cột của nó là $\mathbf{e}_1, \dots, \mathbf{e}_n$, nên $I\mathbf{x} = \mathbf{x}$ với mọi $\mathbf{x}$ thuộc $\mathbb{R}^n$.
:::

::: lean def:identity-matrix
:::

::: proposition prop:product-rules (Các quy tắc của phép nhân)
Cho $A$, $B$ và $C$ là các ma trận và $c$ là một số. Khi các cỡ làm cho mỗi vế được xác định,

1. $(AB)C = A(BC)$;
2. $A(B + C) = AB + AC$ và $(A + B)C = AC + BC$;
3. $c(AB) = (cA)B = A(cB)$;
4. $I_m A = A = A I_n$ với ma trận $A$ cỡ $m \times n$.
:::

::: proof
Với quy tắc 1, cả hai vế đều là ma trận có ánh xạ là $\mathbf{x} \mapsto A(B(C\mathbf{x}))$, theo @thm:product-composition áp dụng hai lần. Một ma trận được xác định bởi ánh xạ của nó, vì các cột của nó là ảnh của $\mathbf{e}_1, \dots, \mathbf{e}_n$. Vậy hai vế bằng nhau. Các quy tắc 2 và 3 suy ra từ @eq:product-entry, vì $\sum_k a_{ik}(b_{kj} + c_{kj}) = \sum_k a_{ik}b_{kj} + \sum_k a_{ik}c_{kj}$, và tương tự cho các quy tắc còn lại. Với quy tắc 4, cột $j$ của $IA$ là $I\mathbf{a}_j = \mathbf{a}_j$, và cột $j$ của $AI$ là $A\mathbf{e}_j = \mathbf{a}_j$.
:::

::: lean prop:product-rules
:::

Quy tắc 1 cho phép ta viết $ABC$ không cần dấu ngoặc, và cho phép định nghĩa lũy thừa của một ma trận vuông: $A^2 = AA$, $A^3 = AAA$, và $A^0 = I$. Phép quay $R$ góc $90^\circ$ có $R^2 = -I$, nửa vòng quay, và $R^4 = I$, một vòng quay trọn vẹn.

::: pitfall pit:cancel
Từ $AB = AC$ bạn không thể kết luận $B = C$, và từ $AB = 0$ bạn không thể kết luận $A = 0$ hoặc $B = 0$. Chẳng hạn $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ có $A^2 = 0$, nhưng $A \neq 0$. Ánh xạ của $A$ đưa $\mathbf{e}_2$ tới $\mathbf{e}_1$ và $\mathbf{e}_1$ tới $\mathbf{0}$, nên sau hai bước mọi thứ đều về $\mathbf{0}$. Chỉ được giản ước khi $A$ có nghịch đảo, chủ đề của @sec:inverses.
:::

::: pitfall pit:entrywise
Tích ma trận không phải là tích theo từng phần tử. Ma trận có các phần tử $a_{ij}b_{ij}$ có tên riêng, tích Hadamard, và nó không phải là ma trận của một phép hợp.
:::

## Tính tích ma trận

Công thức phần tử @eq:product-entry là vòng lặp quen thuộc trong sách giáo khoa với ba chỉ số $i$, $j$, $k$. Mỗi phần tử trong $mp$ phần tử cần $n$ phép nhân và $n - 1$ phép cộng, nên tích tốn khoảng $2mnp$ phép tính, và $2n^3$ với hai ma trận cỡ $n \times n$.

::: algorithm alg:matrix-product (Tích ma trận)
1. đặt $C$ là ma trận không cỡ $m \times p$
2. với $i = 1, 2, \dots, m$
3. | với $k = 1, 2, \dots, n$
4. | | cộng $a_{ik}$ nhân hàng $k$ của $B$ vào hàng $i$ của $C$
5. trả về $C$
:::

Thuật toán đặt vòng lặp theo $k$ ở giữa. Khi đó vòng lặp trong cùng chạy dọc một hàng của $B$ và một hàng của $C$, là những số nằm liền nhau trong bộ nhớ. Đây là cách nhìn tích theo hàng, và trên máy tính nó nhanh hơn thứ tự $i$, $j$, $k$ của công thức phần tử. Đoạn mã dưới đây là mã Go của sách.

```go file=examples/A1/mat/mul.go region=ijk
// Mul returns the product ab of an m by n matrix a and an n by p
// matrix b. The loop order i, k, j reads b and c row by row.
func Mul(a, b Matrix) (Matrix, error) {
    m, n, p := len(a), len(b), cols(b)
    if cols(a) != n {
        return nil, ErrShape
    }
    c := Zero(m, p)
    for i := 0; i < m; i++ {
        ci := c[i]
        for k := 0; k < n; k++ {
            aik := a[i][k]
            bk := b[k]
            for j := 0; j < p; j++ {
                ci[j] += aik * bk[j]
            }
        }
    }
    return c, nil
}
```

Với ma trận lớn, chi phí không chỉ nằm ở các phép tính. Bộ xử lý giữ một lượng nhỏ bộ nhớ ở gần nó, gọi là bộ nhớ đệm. Khi $B$ không vừa trong bộ nhớ đệm, mỗi lượt duyệt qua $B$ lại phải lấy nó từ bộ nhớ chính. @sec:blocks cắt các ma trận thành những ô vừa với bộ nhớ đệm và đo mức lợi thu được.

::: check chk:product
1. Tính $AB$ và $BA$ với $A = \begin{bmatrix} 1 & 1 \\ 0 & 2 \end{bmatrix}$ và $B = \begin{bmatrix} 3 & 0 \\ 1 & 1 \end{bmatrix}$.
2. Nếu $A$ cỡ $2 \times 3$ và $B$ cỡ $3 \times 4$, thì tích nào trong $AB$ và $BA$ được xác định, và nó có cỡ bao nhiêu?
3. Chứng minh rằng $R_\alpha R_\beta = R_{\alpha + \beta}$ với các ma trận quay trong @sec:matrices-as-maps.
:::
