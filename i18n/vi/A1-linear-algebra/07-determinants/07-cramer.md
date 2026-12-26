---
title: Quy tắc Cramer và ma trận nghịch đảo
source: content/A1-linear-algebra/07-determinants/07-cramer.md
source_hash: "5fe8423f"
translator: agent
reviewed_by: ""
---

Với ma trận $2 \times 2$, Chương 3 đã tìm ra nghịch đảo bằng một công thức, @eq:inverse-two: đổi chỗ hai phần tử trên đường chéo, đổi dấu hai phần tử còn lại, và chia cho $ad - bc$. Các phần tử $d$, $-b$, $-c$, $a$ của ma trận đó là các phần bù đại số. Điều này đúng với mọi cấp.

::: definition def:adjugate (Ma trận phụ hợp)
**Ma trận phụ hợp** của ma trận $A$ cỡ $n \times n$ là ma trận $\operatorname{adj} A$ cỡ $n \times n$ có phần tử $(i, j)$ là phần bù đại số $C_{ji}$. Đó là ma trận chuyển vị của ma trận các phần bù đại số.
:::

::: lean def:adjugate
:::

Hãy chú ý thứ tự các chỉ số: phần bù đại số của phần tử $(j, i)$ của $A$ được đặt vào vị trí $(i, j)$. Với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$, các phần bù đại số là $C_{11} = d$, $C_{12} = -c$, $C_{21} = -b$ và $C_{22} = a$, nên
$$ \operatorname{adj} A = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} . $$

::: proposition prop:adjugate (Ma trận phụ hợp và ma trận nghịch đảo)
Với mọi ma trận $A$ cỡ $n \times n$,
$$ A \operatorname{adj} A = (\operatorname{adj} A) A = (\det A)\, I . $$
Do đó nếu $\det A \neq 0$ thì
$$ A^{-1} = \frac{1}{\det A} \operatorname{adj} A . $$ {#eq:inverse-adjugate}
:::

::: proof
Phần tử $(i, k)$ của $A \operatorname{adj} A$ là $a_{i1}C_{k1} + a_{i2}C_{k2} + \dots + a_{in}C_{kn}$. Với $k = i$, đây là khai triển của $\det A$ theo hàng $i$, theo @prop:cofactor-expansion. Với $k \neq i$, gọi $A'$ là ma trận $A$ với hàng $k$ được thay bằng hàng $i$. Các phần bù đại số $C_{k1}, \dots, C_{kn}$ không dùng đến hàng $k$, nên chúng như nhau đối với $A$ và $A'$, và tổng trên là khai triển của $\det A'$ theo hàng $k$. Nhưng $A'$ có hai hàng bằng nhau, nên tổng bằng 0. Điều này chứng minh $A \operatorname{adj} A = (\det A) I$. Lập luận tương tự với các cột và @eq:cofactor-column cho $(\operatorname{adj} A) A = (\det A) I$. Nếu $\det A \neq 0$, chia cho $\det A$.
:::

::: lean prop:adjugate
:::

Trên đường đi, chứng minh còn cho thấy một sự kiện hữu ích: một hàng của $A$ nhân với các phần bù đại số của một hàng khác cho 0, đó là [khai triển theo phần bù đại số lạ]{.idx}.

::: example ex:inverse-adjugate (Tìm nghịch đảo bằng phần bù đại số)
Cho $A = \begin{bmatrix} 1 & 2 & 0 \\ 0 & 1 & 3 \\ 1 & 0 & 1 \end{bmatrix}$. Chín phần bù đại số của nó là
$$ C_{11} = 1, \; C_{12} = 3, \; C_{13} = -1, \; C_{21} = -2, \; C_{22} = 1, \; C_{23} = 2, \; C_{31} = 6, \; C_{32} = -3, \; C_{33} = 1 . $$
Khai triển theo hàng 1 cho $\det A = 1 \cdot 1 + 2 \cdot 3 + 0 = 7$. Đặt $C_{ji}$ vào vị trí $(i, j)$:
$$ A^{-1} = \frac17 \begin{bmatrix} 1 & -2 & 6 \\ 3 & 1 & -3 \\ -1 & 2 & 1 \end{bmatrix} . $$
Kiểm tra một phần tử của $AA^{-1}$: hàng 2 của $A$ nhân với cột 2 cho $\tfrac17(0 \cdot (-2) + 1 \cdot 1 + 3 \cdot 2) = 1$.
:::

## Quy tắc Cramer

Công thức của ma trận nghịch đảo cho ta một công thức nghiệm của hệ vuông.

::: corollary cor:cramer (Quy tắc Cramer)
Cho $A$ là ma trận cỡ $n \times n$ với $\det A \neq 0$, và $\mathbf{b}$ thuộc $\mathbb{R}^n$. Hệ $A\mathbf{x} = \mathbf{b}$ có đúng một nghiệm, và
$$ x_i = \frac{\det B_i}{\det A} \quad \text{với } i = 1, \dots, n , $$ {#eq:cramer}
trong đó $B_i$ là ma trận $A$ với cột $i$ được thay bằng $\mathbf{b}$.
:::

::: proof
Theo @thm:det-invertible, $A$ khả nghịch, nên nghiệm duy nhất là $\mathbf{x} = A^{-1}\mathbf{b} = \frac{1}{\det A} (\operatorname{adj} A) \mathbf{b}$. Thành phần thứ $i$ của $(\operatorname{adj} A)\mathbf{b}$ là $C_{1i}b_1 + C_{2i}b_2 + \dots + C_{ni}b_n$. Đây là khai triển của $\det B_i$ theo cột $i$ của nó. Thật vậy, $B_i$ có các phần tử $b_1, \dots, b_n$ ở cột đó và trùng với $A$ ở các cột khác, nên các phần bù đại số của nó dọc theo cột $i$ chính là các phần bù đại số của $A$.
:::

::: lean cor:cramer
:::

::: example ex:cramer-two (Quy tắc Cramer cho hai ẩn)
Giải hệ $2x + y = 3$ và $5x + 3y = 7$. Ở đây $\det A = 2 \cdot 3 - 1 \cdot 5 = 1$, và
$$ x = \begin{vmatrix} 3 & 1 \\ 7 & 3 \end{vmatrix} = 2, \qquad y = \begin{vmatrix} 2 & 3 \\ 5 & 7 \end{vmatrix} = -1 . $$
Kiểm tra: $2 \cdot 2 - 1 = 3$ và $5 \cdot 2 - 3 = 7$.
:::

Quy tắc Cramer cho thấy nghiệm phụ thuộc vào dữ liệu thế nào: mỗi $x_i$ là một phân thức có tử và mẫu là các đa thức theo các phần tử của $A$ và $\mathbf{b}$. Nếu mọi phần tử đều là số nguyên và $\det A = \pm 1$ thì nghiệm có các thành phần nguyên, và theo @eq:inverse-adjugate, $A^{-1}$ cũng có các phần tử nguyên.

## Vì sao các chương trình không dùng nó

Xét như một phương pháp tính, quy tắc Cramer gồm $n + 1$ định thức. Mỗi định thức tốn khoảng $\tfrac23 n^3$ phép tính bằng phép khử, nên quy tắc tốn khoảng $\tfrac23 n^4$, trong khi một lần khử giải được hệ với khoảng $\tfrac23 n^3$ phép tính. Nếu tính định thức bằng phần bù đại số thì còn tệ hơn nhiều. Hàm Go thì ngắn.

::: algorithm alg:cramer (Quy tắc Cramer)
1. tính $d = \det A$ bằng @alg:det-elimination; nếu $d = 0$, dừng lại: quy tắc không áp dụng được
2. với $i = 1, 2, \dots, n$
3. | gọi $B_i$ là $A$ với cột $i$ được thay bằng $\mathbf{b}$
4. | đặt $x_i = \det B_i / d$
5. trả về $\mathbf{x}$
:::

```go file=examples/A1/det/cramer.go region=cramer
n := len(a)
d := Det(a)
if d == 0 {
    return nil, ErrSingular
}
x := make([]float64, n)
for i := 0; i < n; i++ {
    bi := clone(a)
    for r := 0; r < n; r++ {
        bi[r][i] = b[r] // column i of a becomes b
    }
    x[i] = Det(bi) / d
}
return x, nil
```

@fig:cramer-cost cho thời gian chạy của ba phương pháp trên các ma trận ngẫu nhiên. Khai triển theo phần bù đại số cần 20 giây với $n = 11$, và với $n = 15$ nó sẽ cần khoảng một tuần. Quy tắc Cramer với định thức tính bằng phép khử tăng nhanh hơn phép khử một lũy thừa của $n$, và với $n = 256$ nó chậm hơn khoảng 260 lần. Còn một lý do thứ hai để không dùng quy tắc này. Khi có sai số làm tròn, nghiệm do nó tính ra có thể để lại phần dư $A\mathbf{x} - \mathbf{b}$ lớn hơn nhiều so với nghiệm của phép khử có chọn trụ một phần, ngay cả với $n = 2$ [@higham2002, Chapter 1].

::: figure fig:cramer-cost {fig=a1-cramer-cost width=0.9}
Thời gian giải $A\mathbf{x} = \mathbf{b}$ với ma trận ngẫu nhiên cỡ $n \times n$, viết bằng Go chạy trên một lõi, theo thang lôgarit. Khai triển theo phần bù đại số chỉ tính $\det A$, tăng như $n!$, và cần 20 giây với $n = 11$. Quy tắc Cramer với định thức tính bằng phép khử tăng như $n^4$, còn phép khử kèm thế ngược tăng như $n^3$; các đường nét đứt có các hệ số góc này.
:::

Giá trị của quy tắc Cramer và của ma trận phụ hợp nằm ở các chứng minh và các trường hợp nhỏ. Chúng cho thấy $A^{-1}$ và nghiệm phụ thuộc liên tục vào các phần tử tại những chỗ $\det A \neq 0$, và chúng cho đáp số chính xác cho các hệ $2 \times 2$ và $3 \times 3$ có chứa chữ.

::: pitfall pit:cramer-singular
Quy tắc Cramer đòi hỏi $\det A \neq 0$. Nếu $\det A = 0$ thì hệ vô nghiệm hoặc có vô số nghiệm, và @eq:cramer chia cho không. Ngay cả khi mọi $\det B_i$ cũng bằng 0, quy tắc không cho biết trường hợp nào xảy ra; phép khử thì cho biết.
:::

::: check chk:cramer
1. Tìm $\operatorname{adj} A$ và $A^{-1}$ với $A = \begin{bmatrix} 4 & 3 \\ 1 & 1 \end{bmatrix}$.
2. Giải hệ $x + 2y = 4$, $3x - y = 5$ bằng quy tắc Cramer.
3. Một ma trận $3 \times 3$ có $\det A = 2$. Tìm $\det(\operatorname{adj} A)$, dùng $A \operatorname{adj} A = (\det A) I$ và quy tắc tích.
:::
