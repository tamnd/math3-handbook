---
title: Phần bù đại số
source: content/A1-linear-algebra/07-determinants/05-cofactors.md
source_hash: "bfa43602"
translator: agent
reviewed_by: ""
---

Nhóm $n!$ số hạng của @eq:det-formula theo thừa số lấy từ hàng 1 của chúng. Các số hạng có thừa số $a_{11}$ cộng lại thành $a_{11}$ nhân với một định thức cấp $n - 1$, các số hạng có thừa số $a_{12}$ cũng vậy, và cứ thế. Với $n = 3$, @eq:det-three được nhóm lại thành
$$ \det A = a_{11}(a_{22}a_{33} - a_{23}a_{32}) - a_{12}(a_{21}a_{33} - a_{23}a_{31}) + a_{13}(a_{21}a_{32} - a_{22}a_{31}) . $$
Mỗi biểu thức trong ngoặc là định thức $2 \times 2$ còn lại khi xóa hàng 1 và một cột. Cách này đưa một định thức lớn về các định thức nhỏ hơn.

::: definition def:minor (Định thức con)
Cho $A$ là ma trận cỡ $n \times n$ với $n \ge 2$. **Định thức con** $M_{ij}$ của $A$ là định thức của ma trận cỡ $(n - 1) \times (n - 1)$ còn lại khi xóa hàng $i$ và cột $j$ của $A$.
:::

::: lean def:minor
:::

::: definition def:cofactor (Phần bù đại số)
**Phần bù đại số** của phần tử $(i, j)$ của $A$ là $C_{ij} = (-1)^{i + j} M_{ij}$.
:::

::: lean def:cofactor
:::

Dấu $(-1)^{i + j}$ xếp theo kiểu bàn cờ, với dấu $+$ trên đường chéo:
$$ \begin{bmatrix} + & - & + & \cdots \\ - & + & - & \cdots \\ + & - & + & \cdots \\ \vdots & \vdots & \vdots & \ddots \end{bmatrix} . $$

::: proposition prop:cofactor-expansion (Khai triển theo phần bù đại số)
Cho $A$ là ma trận cỡ $n \times n$ với $n \ge 2$. Với mọi hàng $i$,
$$ \det A = a_{i1}C_{i1} + a_{i2}C_{i2} + \dots + a_{in}C_{in} , $$ {#eq:cofactor-row}
và với mọi cột $j$,
$$ \det A = a_{1j}C_{1j} + a_{2j}C_{2j} + \dots + a_{nj}C_{nj} . $$ {#eq:cofactor-column}
:::

::: proof
Bắt đầu với hàng 1. Hàng 1 là $a_{11}\mathbf{e}_1 + \dots + a_{1n}\mathbf{e}_n$, nên theo quy tắc 1, $\det A = \sum_j a_{1j} \det B_j$, trong đó $B_j$ là ma trận $A$ với hàng 1 được thay bằng $\mathbf{e}_j$. Trong $B_j$, trừ các bội của hàng 1 khỏi các hàng khác để làm triệt tiêu cột $j$ bên dưới số 1. Việc này không làm thay đổi $\det B_j$ (@prop:axiom-consequences). Sau đó chuyển cột $j$ lên đầu bằng $j - 1$ phép đổi chỗ hai cột kề nhau; theo @prop:det-transpose, mỗi phép đổi chỗ làm đổi dấu. Kết quả là ma trận khối
$$ \begin{bmatrix} 1 & \mathbf{0} \\ \mathbf{0} & M \end{bmatrix} , $$
trong đó $M$ là $A$ bỏ đi hàng 1 và cột $j$. Xem như một hàm của $M$, định thức của ma trận khối này thỏa mãn ba quy tắc cho cấp $n - 1$, nên theo @thm:det-unique, nó bằng $\det M = M_{1j}$. Vậy $\det B_j = (-1)^{j-1} M_{1j} = (-1)^{1+j} M_{1j} = C_{1j}$, và ta đã chứng minh @eq:cofactor-row với $i = 1$.

Với hàng $i$, chuyển hàng $i$ lên trên cùng bằng $i - 1$ phép đổi chỗ hai hàng kề nhau. Các hàng khác giữ nguyên thứ tự, nên các định thức con dọc theo hàng đầu mới chính là các định thức con $M_{i1}, \dots, M_{in}$ của $A$, và dấu thay đổi một thừa số $(-1)^{i - 1}$. Từ đó ta được @eq:cofactor-row. Khai triển theo cột $j$ là khai triển của $A^{\mathsf T}$ theo hàng $j$, theo @prop:det-transpose.
:::

::: lean prop:cofactor-expansion
:::

@fig:cofactor-expansion vẽ khai triển một định thức $3 \times 3$ theo hàng đầu. Mỗi phần tử của hàng được nhân với định thức của các phần tử không nằm trên hàng và cột của nó.

::: figure fig:cofactor-expansion {fig=a1-cofactor-expansion width=1.0}
Khai triển theo hàng 1 của $A = \begin{bmatrix} 2 & 1 & 3 \\ 0 & 4 & 1 \\ 5 & 2 & 0 \end{bmatrix}$. Trong mỗi hình, hàng và cột bị xóa được tô màu, và bốn phần tử còn lại tạo thành định thức con. Các dấu là $+$, $-$, $+$, và $\det A = 2 \cdot (-2) - 1 \cdot (-5) + 3 \cdot (-20) = -59$.
:::

## Chọn hàng có nhiều số 0

Khai triển dùng được dọc theo mọi hàng hay mọi cột, nên hãy chọn hàng hay cột có nhiều số 0: mỗi phần tử bằng 0 loại bỏ cả một định thức con. Với ma trận tam giác, khai triển theo cột đầu cho $a_{11}$ nhân với một định thức tam giác nhỏ hơn, và ta lại được @prop:triangular-det.

::: example ex:cofactor-four (Một định thức $4 \times 4$)
Cho $A = \begin{bmatrix} 1 & 0 & 2 & 0 \\ 3 & 1 & 0 & 1 \\ 0 & 2 & 1 & 0 \\ 1 & 0 & 0 & 2 \end{bmatrix}$. Hàng 1 có hai số 0, nên
$$ \det A = 1 \cdot C_{11} + 2 \cdot C_{13} = \begin{vmatrix} 1 & 0 & 1 \\ 2 & 1 & 0 \\ 0 & 0 & 2 \end{vmatrix} + 2 \begin{vmatrix} 3 & 1 & 1 \\ 0 & 2 & 0 \\ 1 & 0 & 2 \end{vmatrix} . $$
Định thức con thứ nhất có hàng $(0, 0, 2)$, và khai triển theo hàng đó cho $2 \cdot (1 \cdot 1 - 0 \cdot 2) = 2$. Định thức con thứ hai có hàng $(0, 2, 0)$, và khai triển theo hàng đó cho $2 \cdot (3 \cdot 2 - 1 \cdot 1) = 10$. Cả hai dấu $(-1)^{3+3}$ và $(-1)^{2+2}$ đều là $+$. Vậy $\det A = 2 + 2 \cdot 10 = 22$.
:::

Phép khử và khai triển kết hợp tốt với nhau. Làm triệt tiêu một cột bằng các phép biến đổi hàng, vốn không làm thay đổi định thức, rồi khai triển theo cột đó, nơi chỉ còn lại một phần tử.

## Một phương pháp đệ quy

Khai triển theo hàng đầu, áp dụng lặp lại cho mỗi định thức con, là một phương pháp hoàn chỉnh. Viết ra thì ngắn. Điểm dừng của nó là ma trận cấp 0, có định thức là tích rỗng bằng 1, để ma trận $[a]$ cỡ $1 \times 1$ nhận giá trị $a \cdot 1 = a$.

::: algorithm alg:det-cofactor (Tính định thức bằng phần bù đại số)
1. nếu $n = 0$, trả về $1$
2. đặt $d = 0$
3. với $j = 1, 2, \dots, n$
4. | gọi $M$ là $A$ bỏ đi hàng 1 và cột $j$
5. | đặt $d = d + (-1)^{1 + j} a_{1j} \cdot \det M$, với $\det M$ tính bằng chính phương pháp này
6. trả về $d$
:::

::: lean alg:det-cofactor
:::

Hàm Go bỏ qua các phần tử bằng 0 của hàng, đó là cái lợi rẻ tiền duy nhất mà phương pháp này cho phép.

```go file=examples/A1/det/cofactor.go region=recursive
n := len(a)
if n == 0 {
    return 1 // the empty product
}
d, sign := 0.0, 1.0
for j := 0; j < n; j++ {
    if a[0][j] != 0 {
        d += sign * a[0][j] * Cofactor(minor(a, j)) // a_1j times C_1j
    }
    sign = -sign // the signs alternate along the row
}
return d
```

Vấn đề nằm ở chi phí. Gọi $T(n)$ là số phép nhân cho một ma trận đầy đủ cấp $n$. Phương pháp gọi $n$ lần cho cấp $n - 1$ và thêm $n$ phép nhân, nên $T(n) = nT(n - 1) + n$. Với $T(0) = 0$, chia cho $n!$: $T(n)/n! = T(n-1)/(n-1)! + 1/(n-1)!$, nên $T(n)/n! = 1 + \tfrac1{1!} + \dots + \tfrac1{(n-1)!}$, và số này tiến tới $e \approx 2.72$. Chi phí tăng như $n!$. Với $n = 20$, nó vào khoảng $6.6 \cdot 10^{18}$ phép nhân, hàng thế kỷ làm việc của một máy tính xách tay, so với khoảng 5000 phép tính của phép khử. Các bài kiểm thử trong `examples/A1/det` đo thời gian chạy của phương pháp và kiểm tra rằng mỗi bước từ $n$ lên $n + 1$ nhân thời gian lên khoảng $n + 1$ lần. @sec:cramer trình bày các thời gian đo được.

::: pitfall pit:cofactor-sign
Định thức con $M_{ij}$ không mang dấu, còn phần bù đại số $C_{ij}$ thì có. Quên dấu bàn cờ là lỗi thường gặp nhất khi khai triển theo phần bù đại số. Dọc theo hàng 2, các dấu bắt đầu bằng $-$.
:::

::: check chk:cofactors
1. Tìm định thức con $M_{23}$ và phần bù đại số $C_{23}$ của $A = \begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{bmatrix}$.
2. Tính $\det \begin{bmatrix} 5 & 0 & 0 \\ 1 & 2 & 3 \\ 4 & 0 & 1 \end{bmatrix}$ bằng cách khai triển theo một hàng hay một cột thích hợp.
3. Chứng minh rằng khai triển một ma trận $2 \times 2$ theo hàng đầu cho $ad - bc$.
:::
