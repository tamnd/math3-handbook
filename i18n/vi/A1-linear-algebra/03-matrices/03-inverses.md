---
title: Ma trận nghịch đảo
source: content/A1-linear-algebra/03-matrices/03-inverses.md
source_hash: "e12739e7"
translator: agent
reviewed_by: ""
---

Phép quay góc $90^\circ$ xoay mặt phẳng một phần tư vòng. Phép quay góc $-90^\circ$ xoay nó trở lại, nên tích của hai ma trận là $I$. Một ma trận có thể được hoàn tác theo cách này là ma trận khả nghịch, và ma trận hoàn tác nó là nghịch đảo của nó.

::: definition def:inverse-matrix (Ma trận nghịch đảo)
Cho $A$ là ma trận cỡ $n \times n$. Một ma trận $B$ cỡ $n \times n$ là một **nghịch đảo** của $A$ khi
$$ AB = I \quad \text{và} \quad BA = I . $$
Nếu $A$ có nghịch đảo thì $A$ là [khả nghịch]{.idx}, và ta viết nghịch đảo là $A^{-1}$. Một ma trận vuông không có nghịch đảo là ma trận [suy biến]{.idx}.
:::

::: lean def:inverse-matrix
:::

Một ma trận có nhiều nhất một nghịch đảo. Nếu $B$ và $C$ đều là nghịch đảo của $A$ thì
$$ B = BI = B(AC) = (BA)C = IC = C , $$
theo @prop:product-rules. Vì vậy ký hiệu $A^{-1}$ là hợp lý. @fig:inverse-undo cho thấy một ma trận và nghịch đảo của nó, cái này nối tiếp cái kia.

::: figure fig:inverse-undo {fig=a1-inverse-undo width=1.0}
Một ma trận và nghịch đảo của nó trên lưới. (a) Lưới và một ngôi nhà trước ánh xạ. (b) Sau $A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}$. (c) Sau $A^{-1} = \begin{bmatrix} 1 & -1 \\ -1 & 2 \end{bmatrix}$, ma trận này đưa mỗi điểm về chỗ cũ của nó.
:::

## Ma trận cỡ hai nhân hai

Với ma trận cỡ $2 \times 2$ có một công thức. Cho
$$ A = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \quad \text{và} \quad C = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}. $$
Nhân chúng với nhau: $AC = CA = (ad - bc) I$. Vậy nếu $ad - bc \neq 0$ thì nghịch đảo là $C$ chia cho $ad - bc$:
$$ A^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}. $$ {#eq:inverse-two}
Số $ad - bc$ là [[determinant>|định thức]] của $A$, chủ đề của Chương 7. Nếu $ad - bc = 0$ thì $AC = 0$, và $A$ không có nghịch đảo. Thật vậy, một nghịch đảo $B$ sẽ cho $C = (BA)C = B(AC) = 0$, nên $a = b = c = d = 0$, mà ma trận không thì không có nghịch đảo.

::: example ex:inverse-two (Nghịch đảo của một ma trận hai nhân hai)
Với $A = \begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$, $ad - bc = 6 - 5 = 1$, nên $A^{-1} = \begin{bmatrix} 3 & -1 \\ -5 & 2 \end{bmatrix}$. Kiểm tra một tích: hàng thứ nhất của $AA^{-1}$ là $(2 \cdot 3 + 1 \cdot (-5), \; 2 \cdot (-1) + 1 \cdot 2) = (1, 0)$.
:::

Ma trận $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ có $ad - bc = 4 - 4 = 0$. Cột thứ hai của nó gấp đôi cột thứ nhất, nên nó đưa mọi vectơ tới một bội của $(1, 2)$. Nó ép dẹt mặt phẳng lên một đường thẳng, và không ma trận nào có thể đưa mặt phẳng trở lại từ một đường thẳng. @fig:singular-collapse cho thấy sự sụp đổ này.

::: figure fig:singular-collapse {fig=a1-singular-collapse width=0.95}
Một ma trận suy biến. (a) Lưới và ba điểm được đánh dấu. (b) Ma trận $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ đưa toàn bộ mặt phẳng lên đường thẳng đi qua $(1, 2)$. Ba điểm được đánh dấu nằm trên cùng một đường thẳng $x + 2y = 2$, và cả ba đều đi tới cùng một điểm $(2, 4)$.
:::

## Nghịch đảo và hệ phương trình

Nếu $A$ khả nghịch thì hệ $A\mathbf{x} = \mathbf{b}$ có đúng một nghiệm với mỗi $\mathbf{b}$, cụ thể là $\mathbf{x} = A^{-1}\mathbf{b}$. Đó là một nghiệm, vì $A(A^{-1}\mathbf{b}) = I\mathbf{b} = \mathbf{b}$. Đó là nghiệm duy nhất, vì $A\mathbf{x} = \mathbf{b}$ cho $\mathbf{x} = A^{-1}A\mathbf{x} = A^{-1}\mathbf{b}$. Nói riêng, $A\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{x} = \mathbf{0}$.

Định lý tiếp theo nói rằng với ma trận vuông, chỉ cần một nửa định nghĩa là đủ. Đây không phải là một sự kiện hình thức về phép nhân. Nó dùng phép đếm của @cor:more-unknowns, và nó sai với ma trận không vuông: ma trận $A = \begin{bmatrix} 1 & 0 \end{bmatrix}$ cỡ $1 \times 2$ và ma trận $B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}$ cỡ $2 \times 1$ có $AB = I_1$, nhưng $BA \neq I_2$.

::: theorem thm:one-sided-inverse (Nghịch đảo một phía là nghịch đảo)
Cho $A$ và $B$ là các ma trận cỡ $n \times n$ với $AB = I$. Khi đó $BA = I$, nên $A$ và $B$ khả nghịch và $B = A^{-1}$.
:::

::: proof
Trước hết, $B\mathbf{x} = \mathbf{0}$ chỉ có nghiệm $\mathbf{x} = \mathbf{0}$, vì $B\mathbf{x} = \mathbf{0}$ cho $\mathbf{x} = I\mathbf{x} = AB\mathbf{x} = \mathbf{0}$. Vậy hệ thuần nhất $B\mathbf{x} = \mathbf{0}$ không có biến tự do, và mỗi cột trong $n$ cột của $B$ đều có một phần tử trụ. Một ma trận vuông có $n$ phần tử trụ thì có dạng bậc thang rút gọn là $I$, theo @def:reduced-echelon-form. Do đó với mỗi $\mathbf{b}$, hệ $B\mathbf{x} = \mathbf{b}$ rút gọn về $I\mathbf{x} = \mathbf{c}$ và có nghiệm, theo @cor:consistency. Gọi $\mathbf{c}_j$ là nghiệm của $B\mathbf{x} = \mathbf{e}_j$, và gọi $C$ là ma trận có các cột $\mathbf{c}_1, \dots, \mathbf{c}_n$. Khi đó $BC = I$. Bây giờ
$$ A = AI = A(BC) = (AB)C = IC = C , $$
nên $BA = BC = I$.
:::

::: lean thm:one-sided-inverse
:::

::: proposition prop:inverse-product (Nghịch đảo của một tích)
Nếu $A$ và $B$ là các ma trận khả nghịch cỡ $n \times n$ thì $AB$ khả nghịch và
$$ (AB)^{-1} = B^{-1} A^{-1} . $$
:::

::: proof
Theo @prop:product-rules, $(AB)(B^{-1}A^{-1}) = A(BB^{-1})A^{-1} = AIA^{-1} = AA^{-1} = I$. Theo @thm:one-sided-inverse, chỉ một tích này là đủ.
:::

::: lean prop:inverse-product
:::

Thứ tự bị đảo ngược, giống như đi tất và giày: bạn đi tất trước, đi giày sau, và khi cởi thì cởi giày trước. Để hoàn tác $B$ rồi $A$, hãy hoàn tác $A$ trước và $B$ sau.

## Tìm nghịch đảo bằng phép khử Gauss-Jordan

Chứng minh của @thm:one-sided-inverse cũng là một phương pháp. Để tìm $A^{-1}$, ta giải $n$ hệ $A\mathbf{x} = \mathbf{e}_j$. Mọi hệ này có cùng ma trận $A$, nên ta rút gọn chúng cùng lúc: viết ma trận $[\,A \mid I\,]$ cỡ $n \times 2n$ rồi rút gọn hàng nó. Nếu nửa bên trái trở thành $I$ thì nửa bên phải là $A^{-1}$. Nếu nửa bên trái có ít hơn $n$ phần tử trụ thì $A$ suy biến.

::: algorithm alg:inverse (Nghịch đảo bằng phép khử Gauss-Jordan)
1. lập ma trận $[\,A \mid I\,]$ cỡ $n \times 2n$
2. rút gọn hàng nó bằng @alg:gauss-jordan
3. nếu nửa bên trái là $I$
4. | trả về nửa bên phải, đó là $A^{-1}$
5. ngược lại thì báo rằng $A$ suy biến
:::

::: example ex:gauss-jordan-inverse (Nghịch đảo của một ma trận ba nhân ba)
Cho $A = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 2 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Trừ hàng 1 khỏi hàng 2, rồi trừ hàng 2 khỏi hàng 3:
$$ \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 1 & 2 & 1 & 0 & 1 & 0 \\ 0 & 1 & 2 & 0 & 0 & 1 \end{array}\right] \to \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & -1 & 1 & 0 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]. $$
Bây giờ khử phía trên các phần tử trụ: trừ hàng 3 khỏi hàng 2, rồi trừ hàng 2 khỏi hàng 1:
$$ \to \left[\begin{array}{rrr|rrr} 1 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right] \to \left[\begin{array}{rrr|rrr} 1 & 0 & 0 & 3 & -2 & 1 \\ 0 & 1 & 0 & -2 & 2 & -1 \\ 0 & 0 & 1 & 1 & -1 & 1 \end{array}\right]. $$
Vậy $A^{-1} = \begin{bmatrix} 3 & -2 & 1 \\ -2 & 2 & -1 \\ 1 & -1 & 1 \end{bmatrix}$. Kiểm tra: hàng 1 của $A$ nhân cột 1 của $A^{-1}$ bằng $3 - 2 + 0 = 1$, và hàng 2 của $A$ nhân cột 1 bằng $3 - 4 + 1 = 0$.
:::

Đoạn mã Go dùng hàm `RREF` của @sec:row-reduction cho ma trận $[\,A \mid I\,]$.

```go file=examples/A1/rref/inverse.go region=gaussjordan
n := len(a)
aug := make(Matrix, n) // the n by 2n matrix [a | I]
for i := range a {
    aug[i] = make([]float64, 2*n)
    copy(aug[i], a[i])
    aug[i][n+i] = 1
}
r, pivots := RREF(aug, tol)
if len(pivots) < n || pivots[n-1] != n-1 {
    return nil, ErrSingular // a pivot is missing on the left
}
inv := make(Matrix, n)
for i := range r {
    inv[i] = r[i][n:] // the left half is I, the right half is the inverse
}
return inv, nil
```

Chi phí là chi phí rút gọn hàng trên $n$ hàng và $2n$ cột, khoảng $2n^3$ phép tính, gấp ba lần chi phí của một lần khử. Để giải một hệ $A\mathbf{x} = \mathbf{b}$, đừng tính $A^{-1}$ rồi mới tính $A^{-1}\mathbf{b}$: phép khử trên $[\,A \mid \mathbf{b}\,]$ rẻ hơn và mất ít chữ số hơn. @sec:lu chỉ ra cách giải nhiều hệ chỉ với một lần khử.

::: pitfall pit:inverse-sum
Nghịch đảo của một tổng không phải là tổng các nghịch đảo. Chẳng hạn $I$ và $-I$ khả nghịch, nhưng $I + (-I) = 0$ thì không. Ngay cả khi $A + B$ khả nghịch, nói chung $(A + B)^{-1}$ không bằng $A^{-1} + B^{-1}$: với $A = B = I$, vế trái là $\tfrac12 I$ còn vế phải là $2I$.
:::

::: pitfall pit:inverse-order
$(AB)^{-1}$ là $B^{-1}A^{-1}$, không phải $A^{-1}B^{-1}$. Hai ma trận này chỉ bằng nhau khi $A^{-1}$ và $B^{-1}$ giao hoán.
:::

::: check chk:inverses
1. Tìm nghịch đảo của $\begin{bmatrix} 4 & 7 \\ 1 & 2 \end{bmatrix}$ bằng @eq:inverse-two, rồi kiểm tra lại.
2. Với những số $t$ nào thì $\begin{bmatrix} 1 & t \\ t & 4 \end{bmatrix}$ suy biến?
3. Nếu $A^2 = I$ thì $A^{-1}$ bằng gì? Hãy cho một ma trận khác $\pm I$ có $A^2 = I$.
:::
