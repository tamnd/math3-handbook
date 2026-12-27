---
title: Tính bằng phép khử
source: content/A1-linear-algebra/07-determinants/03-by-elimination.md
source_hash: "44863821"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:det-unique tính định thức bằng các phép biến đổi hàng. Nó không cần đến dạng bậc thang rút gọn. Một dạng bậc thang là đủ, vì định thức của một ma trận tam giác bằng tích các phần tử trên đường chéo của nó.

::: proposition prop:triangular-det (Ma trận tam giác)
Nếu $A$ là ma trận tam giác trên hoặc tam giác dưới thì $\det A = a_{11} a_{22} \cdots a_{nn}$.
:::

::: proof
Cho $A$ là ma trận tam giác trên. Trước hết giả sử không có phần tử nào trên đường chéo bằng 0. Trừ các bội của hàng $n$ khỏi các hàng phía trên để làm triệt tiêu cột $n$ phía trên đường chéo. Sau đó dùng hàng $n - 1$ để làm triệt tiêu cột $n - 1$ phía trên đường chéo, và cứ thế cho đến hàng 2. Các phép biến đổi này không làm thay đổi định thức (@prop:axiom-consequences), và không làm thay đổi đường chéo, vì hàng $k$ chỉ có số 0 ở bên trái $a_{kk}$. Kết quả là ma trận đường chéo với $a_{11}, \dots, a_{nn}$ trên đường chéo. Theo quy tắc 1, đưa thừa số $a_{kk}$ ra khỏi mỗi hàng $k$, phần còn lại là $\det I = 1$.

Bây giờ gọi $k$ là vị trí cuối cùng có $a_{kk} = 0$. Hàng $k$ có các số 0 ở các cột từ $1$ đến $k$. Các hàng bên dưới nó có phần tử đường chéo khác không, và như trên, chúng làm triệt tiêu các phần tử của hàng $k$ ở các cột $k + 1, \dots, n$, mỗi lần một cột từ trái sang, mà không làm thay đổi định thức. Hàng $k$ trở thành hàng không, và $\det A = 0$, chính là tích các phần tử đường chéo. Với ma trận tam giác dưới, lập luận tương tự với các hàng phía trên thay cho các hàng phía dưới.
:::

::: lean prop:triangular-det
:::

Vậy $\det \begin{bmatrix} 2 & 7 & -1 \\ 0 & 3 & 5 \\ 0 & 0 & 4 \end{bmatrix} = 2 \cdot 3 \cdot 4 = 24$, và các phần tử phía trên đường chéo không đóng vai trò gì. Nói riêng, $\det$ của một ma trận đường chéo là tích các phần tử trên đường chéo, và các ma trận sơ cấp của Chương 3 có
$$ \det P_{ij} = -1, \qquad \det D_i(c) = c, \qquad \det E_{ij}(c) = 1 . $$ {#eq:det-elementary}
Đẳng thức thứ nhất là phần 2 của @prop:axiom-consequences áp dụng cho $I$; hai ma trận còn lại là ma trận tam giác.

## Tích các phần tử trụ

Phép khử đưa một ma trận vuông về một ma trận tam giác trên $U$ bằng các phép đổi chỗ hàng và các phép cộng bội của hàng. Mỗi phép đổi chỗ làm đổi dấu, còn các phép cộng không thay đổi gì. Vậy định thức của $A$ bằng định thức của $U$ kèm theo một dấu.

::: theorem thm:det-elimination (Tính định thức bằng phép khử)
Giả sử các phép biến đổi hàng đưa ma trận $A$ cỡ $n \times n$ về một ma trận tam giác trên $U$. Giả sử các phép biến đổi đó gồm $s$ phép đổi chỗ hàng, các phép nhân hàng với các số khác không $c_1, \dots, c_k$, còn các phép biến đổi khác đều là cộng bội của hàng. Khi đó
$$ \det A = \frac{(-1)^s}{c_1 c_2 \cdots c_k}\, u_{11} u_{22} \cdots u_{nn} . $$
Nói riêng, nếu phép khử chỉ dùng các phép đổi chỗ và các phép cộng thì $\det A$ bằng $(-1)^s$ nhân với tích các phần tử đường chéo của $U$.
:::

::: proof
Theo @prop:axiom-consequences và quy tắc 1, mỗi phép đổi chỗ nhân định thức với $-1$, mỗi phép $R_i \to c_jR_i$ nhân nó với $c_j$, và mỗi phép cộng nhân nó với 1. Vậy $\det U = (-1)^s c_1 \cdots c_k \det A$. Chia cho $(-1)^s c_1 \cdots c_k \neq 0$, rồi dùng @prop:triangular-det cho $\det U$.
:::

::: lean thm:det-elimination
:::

Nếu $A$ khả nghịch thì các phần tử đường chéo của $U$ là $n$ [[pivot|phần tử trụ]], và định lý nói rằng định thức bằng tích các phần tử trụ, kèm theo dấu $(-1)^s$. Nếu $A$ không khả nghịch thì có một phần tử đường chéo của $U$ bằng 0, và $\det A = 0$.

::: example ex:det-elimination (Phép khử không đổi chỗ hàng)
Cho $A = \begin{bmatrix} 2 & 1 & 1 \\ 4 & -6 & 0 \\ -2 & 7 & 2 \end{bmatrix}$. Các bước $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 + R_1$ cho các hàng $(0, -8, -2)$ và $(0, 8, 3)$. Sau đó $R_3 \to R_3 + R_2$ cho $(0, 0, 1)$. Các phần tử trụ là $2$, $-8$ và $1$, và
$$ \det A = 2 \cdot (-8) \cdot 1 = -16 . $$
:::

::: example ex:det-exchange (Phép khử có đổi chỗ hàng)
Cho $A = \begin{bmatrix} 0 & 2 & 1 \\ 1 & 1 & 1 \\ 2 & 0 & 3 \end{bmatrix}$. Phần tử $(1, 1)$ bằng 0, nên ta đổi chỗ hàng 1 và hàng 2. Sau đó $R_3 \to R_3 - 2R_1$ cho $(0, -2, 1)$, và $R_3 \to R_3 + R_2$ cho $(0, 0, 2)$. Đường chéo là $1, 2, 2$, và một phép đổi chỗ cho dấu $-1$: $\det A = -4$.
:::

Ma trận sai phân cấp hai $K_n$ của @sec:lu có các phần tử trụ $2, \tfrac32, \tfrac43, \dots, \tfrac{n+1}{n}$ và không cần đổi chỗ hàng. Tích này rút gọn dần:
$$ \det K_n = \frac{2}{1} \cdot \frac{3}{2} \cdot \frac{4}{3} \cdots \frac{n+1}{n} = n + 1 . $$ {#eq:det-second-difference}
Đây là số mà @exr:second-difference-lu của Chương 3 đã tìm ra.

## Phép khử như một sự thay đổi hình dạng

Mỗi phép cộng một bội của một hàng là một phép trượt của hình hộp dựng trên các hàng. Nó giữ nguyên thể tích và dời một cạnh dọc theo một đường thẳng song song với một cạnh khác. Một lần khử trọn vẹn, trước hết đi xuống rồi đi lên, biến hình hộp thành một hộp chữ nhật có các cạnh nằm dọc theo các trục và có độ dài là các phần tử trụ. @fig:elimination-volume vẽ hai bước này cho một ma trận $2 \times 2$.

::: figure fig:elimination-volume {fig=a1-elimination-volume width=1.0}
Phép khử như hai phép trượt, với các hàng $(2, 1)$ và $(1, 3)$ của một ma trận có định thức 5. (a) Hình bình hành dựng trên các hàng. (b) Sau $R_2 \to R_2 - \tfrac12 R_1$, cạnh thứ hai là $(0, \tfrac52)$, và ngọn của nó đã dời dọc theo một đường thẳng song song với cạnh thứ nhất. (c) Sau $R_1 \to R_1 - \tfrac25 R_2$, cạnh thứ nhất là $(2, 0)$. Hình chữ nhật có các cạnh $2$ và $\tfrac52$, chính là các phần tử trụ, và diện tích ở mỗi bước đều là $5$.
:::

## Phương pháp và chi phí

::: algorithm alg:det-elimination (Tính định thức bằng phép khử)
1. đặt $U = A$ và $d = 1$
2. với $k = 1, 2, \dots, n$
3. | chọn hàng $p \ge k$ có $|u_{pk}|$ lớn nhất
4. | nếu $u_{pk} = 0$, trả về $0$
5. | nếu $p \neq k$, đổi chỗ hàng $p$ và hàng $k$ của $U$ và đặt $d = -d$
6. | đặt $d = d \cdot u_{kk}$
7. | với $i = k + 1, \dots, n$, thực hiện $R_i \to R_i - (u_{ik}/u_{kk}) R_k$ trong $U$
8. trả về $d$
:::

Bước 3 là phép chọn trụ một phần của @sec:lu: nó chọn phần tử lớn nhất làm phần tử trụ để giữ cho sai số làm tròn nhỏ. Trong Go, với cùng các bước:

```go file=examples/A1/det/det.go region=pivots
n := len(a)
u := clone(a)
d := 1.0
for k := 0; k < n; k++ {
    p := k // the row with the largest entry in column k
    for i := k + 1; i < n; i++ {
        if math.Abs(u[i][k]) > math.Abs(u[p][k]) {
            p = i
        }
    }
    if u[p][k] == 0 {
        return 0 // no pivot in column k: the matrix is singular
    }
    if p != k {
        u[k], u[p] = u[p], u[k] // a row exchange changes the sign
        d = -d
    }
    d *= u[k][k] // the pivot is a factor of det A
    for i := k + 1; i < n; i++ {
        f := u[i][k] / u[k][k]
        for j := k + 1; j < n; j++ {
            u[i][j] -= f * u[k][j] // adding a multiple of a row changes nothing
        }
    }
}
return d
```

Khối lượng tính toán là khối lượng của phép khử xuôi trong @prop:elimination-count, không kể vế phải: khoảng $\tfrac23 n^3$ phép tính. Với $n = 1000$, con số này nhỏ hơn $10^9$ phép tính, chỉ mất một phần nhỏ của một giây trên máy tính xách tay. Mọi chương trình tính định thức của ma trận lớn đều làm theo cách này, hoặc dùng một phân tích $LU$ đã tính sẵn. Nếu $PA = LU$ thì $\det A$ bằng $\det P = \pm 1$ nhân với tích các phần tử trên đường chéo của $U$.

::: pitfall pit:scaled-rows
Nếu trong khi khử bạn chia một hàng cho phần tử trụ của nó để phần tử trụ bằng 1, thì bạn đã nhân định thức với một số. Hãy giữ lại thừa số đó, như trong @thm:det-elimination, hoặc đừng nhân hay chia hàng nào với một số.
:::

::: pitfall pit:small-det
Định thức nhỏ không có nghĩa là ma trận gần với một ma trận suy biến. Ma trận $0.1\, I$ cỡ 100 có $\det = 10^{-100}$, nhưng nó chỉ là một bội vô hại của $I$, và nghịch đảo của nó là $10\, I$. Định thức thay đổi theo tỉ lệ của ma trận, như @pit:det-scalar cho thấy. Chương 13 đo độ gần với ma trận suy biến bằng số điều kiện.
:::

::: check chk:det-elimination
1. Tính $\det \begin{bmatrix} 1 & 2 & 3 \\ 2 & 5 & 7 \\ 1 & 4 & 9 \end{bmatrix}$ bằng phép khử.
2. Phép khử trên $A$ cần hai phép đổi chỗ hàng và cho các phần tử trụ $3$, $-1$, $2$. Tìm $\det A$.
3. Vì sao định thức của một ma trận tam giác trên có một số 0 trên đường chéo lại bằng 0?
:::
