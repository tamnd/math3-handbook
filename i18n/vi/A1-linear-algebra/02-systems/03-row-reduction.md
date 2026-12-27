---
title: Rút gọn hàng
source: content/A1-linear-algebra/02-systems/03-row-reduction.md
source_hash: "7bb4fa99"
translator: agent
reviewed_by: ""
---

Phép khử như @sec:elimination mô tả cần một phần tử khác không trên đường chéo ở mỗi cột. Đây là một hệ mà điều kiện đó không thỏa mãn, và không phép đổi chỗ nào cứu được:

$$ \begin{aligned} x_1 + 3x_2 \phantom{{}+ x_3} + 2x_4 &= 1 \\ 2x_1 + 6x_2 + x_3 + 7x_4 &= 4 \\ x_1 + 3x_2 + 2x_3 + 8x_4 &= 5 \end{aligned} $$ {#eq:free-example}

Khử cột 1 bằng $R_2 \to R_2 - 2R_1$ và $R_3 \to R_3 - R_1$:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 2 & 6 & 1 & 7 & 4 \\ 1 & 3 & 2 & 8 & 5 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 4 \end{array}\right]. $$

Hàng thứ hai thu được là $2 - 2 \cdot 1 = 0$, $6 - 2 \cdot 3 = 0$, $1 - 0 = 1$, $7 - 4 = 3$ và $4 - 2 = 2$. Bây giờ cột 2 có số không ở hàng 2 và hàng 3, và không phép đổi chỗ nào đưa được một phần tử khác không lên: ẩn thứ hai $x_2$ đã biến mất khỏi mọi phương trình nằm dưới phương trình thứ nhất. Cách đi tiếp là thôi bám vào đường chéo. Chuyển sang cột 3, dùng phần tử 1 của nó ở hàng 2, và khử bên dưới bằng $R_3 \to R_3 - 2R_2$:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 2 & 6 & 4 \end{array}\right] \longrightarrow \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$

Hàng cuối nói $0 = 0$, điều mà mọi cách chọn giá trị cho các ẩn đều thỏa mãn. Hai hàng đầu nói $x_1 + 3x_2 + 2x_4 = 1$ và $x_3 + 3x_4 = 2$. Mỗi phương trình bắt đầu bằng một ẩn mà phương trình kia không chứa, nên ta có thể giải chúng theo $x_1$ và $x_3$, còn $x_2$ và $x_4$ để nguyên. Kết quả không phải là một tam giác mà là một bậc thang.

## Dạng bậc thang

Phần tử khác không đầu tiên của một hàng khác không, tính từ trái sang, là *phần tử dẫn đầu* của hàng đó.

::: definition def:echelon-form (Dạng bậc thang)
Một ma trận có **dạng bậc thang** nếu thỏa mãn hai điều. Mọi hàng không nằm dưới mọi hàng khác không. Phần tử dẫn đầu của mỗi hàng khác không nằm bên phải phần tử dẫn đầu của hàng ngay trên nó.
:::

::: lean def:echelon-form
:::

::: definition def:pivot (Phần tử trụ)
Một **phần tử trụ** của một ma trận có dạng bậc thang là phần tử dẫn đầu của một trong các hàng khác không của nó. Một cột chứa phần tử trụ là một cột trụ.
:::

::: lean def:pivot
:::

Các phần tử dẫn đầu đi xuống mỗi lần một hàng và sang phải một cột hoặc nhiều hơn, như trong @fig:echelon-staircase. Bên dưới bậc thang, mọi phần tử đều bằng không. Ma trận cuối cùng của phép tính ở trên có dạng bậc thang, với các phần tử trụ 1 và 1 ở cột 1 và cột 3. Ma trận tam giác của @ex:elimination-three cũng có dạng bậc thang, với các phần tử trụ 1, $-1$ và 7 trên đường chéo.

::: figure fig:echelon-staircase {fig=a1-staircase width=0.75}
Bậc thang của một dạng bậc thang. (a) Các phần tử trụ, vẽ bằng hình vuông, đi xuống và sang phải; các dấu sao là những số bất kỳ, và các phần tử bên dưới bậc thang bằng không. (b) Trong dạng bậc thang rút gọn, mỗi phần tử trụ bằng 1 và phần còn lại của cột chứa nó bằng không. Các cột không có phần tử trụ ứng với các biến tự do.
:::

Dạng bậc thang đã đủ cho thế ngược. Nếu ta làm tiếp và dọn sạch các cột trụ, ta có thể đọc ra nghiệm mà không cần thế chút nào.

::: definition def:reduced-echelon-form (Dạng bậc thang rút gọn)
Một ma trận có **dạng bậc thang rút gọn** nếu nó có dạng bậc thang, mỗi phần tử trụ bằng 1, và mỗi phần tử trụ là phần tử khác không duy nhất trong cột của nó.
:::

::: lean def:reduced-echelon-form
:::

Trong ba ma trận

$$ \begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 1 & 2 & 3 \\ 0 & 0 & 1 \end{bmatrix}, \qquad \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}, $$

ma trận thứ nhất có dạng bậc thang rút gọn. Ma trận thứ hai có dạng bậc thang nhưng không rút gọn, vì phía trên phần tử trụ 1 ở cột 3 có phần tử 3. Ma trận thứ ba hoàn toàn không có dạng bậc thang: phần tử dẫn đầu của hàng 2 nằm bên trái phần tử dẫn đầu của hàng 1. Đổi chỗ hai hàng sẽ đưa nó về dạng bậc thang rút gọn.

## Thuật toán Gauss-Jordan

**Rút gọn hàng** là việc dùng các phép biến đổi hàng để đưa một ma trận về dạng bậc thang rút gọn. Thuật toán dưới đây làm việc đó theo từng cột. Nó giữ một biến đếm $r$, là hàng sẽ đặt phần tử trụ tiếp theo. Ở mỗi cột, nó tìm một phần tử khác không ở hàng $r$ hoặc bên dưới. Nếu không có, cột đó không có phần tử trụ và thuật toán chuyển sang cột tiếp. Nếu có, nó đổi hàng đó lên vị trí hàng $r$, chia hàng cho phần tử ấy để phần tử trụ thành 1, rồi khử cột ở phía trên và phía dưới phần tử trụ. Trong suốt thuật toán, $a_{ik}$ chỉ phần tử của ma trận hiện thời, sau các bước đã làm.

::: algorithm alg:gauss-jordan (Rút gọn hàng Gauss-Jordan)
1. đặt $r = 1$
2. với $k = 1, 2, \dots, n$
3. | nếu có hàng $i \ge r$ với $a_{ik} \neq 0$
4. | | đổi chỗ hàng $i$ và hàng $r$
5. | | nhân hàng $r$ với $1 / a_{rk}$
6. | | với mỗi hàng $i \neq r$, đặt $R_i \to R_i - a_{ik} R_r$
7. | | ghi nhận $k$ là một cột trụ và đặt $r = r + 1$
8. trả về ma trận và các cột trụ của nó
:::

::: example ex:gauss-jordan (Rút gọn hàng khi có biến tự do)
Chạy @alg:gauss-jordan trên ma trận mở rộng của @eq:free-example, với $n = 5$ cột. Ở cột 1, phần tử ở hàng 1 đã bằng 1, nên bước 4 và 5 không thay đổi gì, còn bước 6 là cặp $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - R_1$ ở đầu mục này. Bây giờ $r = 2$. Cột 2 có số không ở hàng 2 và hàng 3, nên không có phần tử trụ. Ở cột 3, phần tử ở hàng 2 bằng 1; bước 6 là $R_3 \to R_3 - 2R_2$, và phần tử phía trên phần tử trụ đã bằng 0. Bây giờ $r = 3$. Cột 4 và cột 5 có số không ở hàng 3, nên không có phần tử trụ. Kết quả là ma trận cuối cùng ta đã tính, và các cột trụ của nó là 1 và 3:

$$ \left[\begin{array}{rrrr|r} 1 & 3 & 0 & 2 & 1 \\ 0 & 0 & 1 & 3 & 2 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right]. $$ {#eq:free-example-rref}
:::

Khi làm bằng tay, thường dễ hơn nếu đi hai lượt. Lượt đầu, thực hiện phép khử xuống đến một dạng bậc thang. Lượt sau, đi từ phần tử trụ dưới cùng lên, chia để mỗi phần tử trụ thành 1 và khử các phần tử phía trên nó. Với ví dụ xuyên suốt, xuất phát từ dạng bậc thang của @ex:elimination-three. Các bước $R_2 \to -R_2$ và $R_3 \to \frac{1}{7}R_3$ biến các phần tử trụ thành 1; sau đó $R_2 \to R_2 - 3R_3$ và $R_1 \to R_1 - R_3$ khử cột 3, và $R_1 \to R_1 - R_2$ khử cột 2:

$$ \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & -1 & -3 & -11 \\ 0 & 0 & 7 & 21 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 1 & 6 \\ 0 & 1 & 3 & 11 \\ 0 & 0 & 1 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 1 & 0 & 3 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right] \longrightarrow \left[\begin{array}{rrr|r} 1 & 0 & 0 & 1 \\ 0 & 1 & 0 & 2 \\ 0 & 0 & 1 & 3 \end{array}\right]. $$

Cột cuối là nghiệm $(1, 2, 3)$: dạng rút gọn nói thẳng ra $x = 1$, $y = 2$, $z = 3$. Hai lượt này thực hiện cùng các phép biến đổi hàng như thuật toán, chỉ theo thứ tự khác, và @thm:rref-unique dưới đây cho thấy thứ tự không thể làm thay đổi kết quả.

Hàm Go `RREF` trong phần ví dụ là thuật toán này cho các ma trận số `float64`. Phần thứ nhất chọn hàng trụ. Nó khác bước 3 ở hai điểm. Trong các hàng từ hàng $r$ trở xuống, nó lấy hàng có phần tử với giá trị tuyệt đối lớn nhất, và nó coi một phần tử là bằng không khi giá trị tuyệt đối của phần tử đó nhỏ hơn một ngưỡng sai số nhỏ `tol`. @sec:cost giải thích cả hai lựa chọn này.

```go file=examples/A1/rref/rref.go region=pivot
p := row // the row with the largest entry in this column
for i := row + 1; i < m; i++ {
    if math.Abs(r[i][col]) > math.Abs(r[p][col]) {
        p = i
    }
}
if math.Abs(r[p][col]) <= tol {
    for i := row; i < m; i++ {
        r[i][col] = 0 // treat round-off as an exact zero
    }
    continue // no pivot: this column has a free variable
}
r[row], r[p] = r[p], r[row] // swap rows
```

Phần thứ hai là các bước 5 đến 7. Hàng và cột được đánh số từ 0, và biến đếm $r$ là biến `row`.

```go file=examples/A1/rref/rref.go region=eliminate
pv := r[row][col]
for j := col; j < n; j++ {
    r[row][j] /= pv // scale the pivot row: the pivot becomes 1
}
for i := 0; i < m; i++ {
    if i == row || r[i][col] == 0 {
        continue
    }
    f := r[i][col]
    for j := col; j < n; j++ {
        r[i][j] -= f * r[row][j] // row i minus f times the pivot row
    }
    r[i][col] = 0
}
pivots = append(pivots, col)
row++
```

Phần kiểm thử của gói chạy `RREF` trên các ví dụ đã giải trong chương này. Trên @eq:free-example, phiên bản số thực bắt đầu khác đi: phần tử lớn nhất của cột 1 là số 2 ở hàng 2, nên nó đổi chỗ hàng 1 và hàng 2 trước. Dù vậy, nó vẫn kết thúc ở @eq:free-example-rref.

::: theorem thm:rref-exists (Sự tồn tại của dạng bậc thang rút gọn)
Mọi ma trận đều tương đương hàng với một ma trận có dạng bậc thang rút gọn.
:::

::: proof
Cho $A$ là ma trận cỡ $m \times n$ và chạy @alg:gauss-jordan trên nó. Thuật toán dừng sau $n$ vòng lặp và chỉ dùng các phép biến đổi hàng, nên kết quả tương đương hàng với $A$. Ta chứng minh kết quả có dạng bậc thang rút gọn bằng cách kiểm tra một khẳng định sau mỗi vòng. Khẳng định sau vòng ứng với cột $k$, với $r$ là giá trị của biến đếm lúc đó, gồm hai phần. $k$ cột đầu của ma trận hiện thời tạo thành một ma trận có dạng bậc thang rút gọn, và các hàng từ $r$ đến $m$ bằng không trên các cột này. Trước vòng đầu tiên, $k = 0$ và $r = 1$, và khẳng định không nói gì.

Giả sử khẳng định đúng sau cột $k$, và xét vòng ứng với cột $k + 1$. Nếu các hàng từ $r$ trở xuống đều bằng không ở cột $k + 1$ thì không có gì thay đổi. Khi đó các hàng từ $r$ đến $m$ bằng không trên các cột từ $1$ đến $k + 1$, và cột $k + 1$ không chứa phần tử dẫn đầu nào, nên $k + 1$ cột đầu vẫn có dạng bậc thang rút gọn. Trong trường hợp ngược lại, vòng lặp đổi chỗ hai hàng ở vị trí $r$ hoặc bên dưới, chia hàng $r$ cho một số, và trừ các bội của hàng $r$ khỏi các hàng khác. Các hàng từ $r$ đến $m$ bằng không trên các cột từ $1$ đến $k$, nên không bước nào trong số này làm thay đổi $k$ cột đầu. Sau đó hàng $r$ có phần tử dẫn đầu 1 ở cột $k + 1$, nằm bên phải mọi phần tử trụ trước đó. Cột $k + 1$ bằng không ngoại trừ số 1 này, và các hàng từ $r + 1$ đến $m$ bằng không trên các cột từ $1$ đến $k + 1$. Vậy khẳng định đúng sau cột $k + 1$, với $r + 1$ thay cho $r$. Sau vòng ứng với cột $n$, khẳng định nói rằng cả ma trận có dạng bậc thang rút gọn.
:::

::: lean thm:rref-exists
:::

## Mỗi ma trận có một dạng rút gọn

Thứ tự các phép biến đổi hàng do ta chọn, và các thứ tự khác nhau đi qua những ma trận trung gian khác nhau. Ngay cả dạng bậc thang cũng phụ thuộc vào thứ tự: các ma trận $\left[\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\right]$ và $\left[\begin{smallmatrix} 1 & 2 \\ 0 & 1 \end{smallmatrix}\right]$ đều có dạng bậc thang, và $R_1 \to R_1 + R_2$ biến ma trận thứ nhất thành ma trận thứ hai. Dạng rút gọn thì khác. Dù đi theo con đường nào, ta cũng đến cùng một ma trận. Chứng minh dưới đây là chứng minh khó nhất của chương; khi đọc lần đầu, bạn có thể tạm công nhận định lý, đọc tiếp, rồi quay lại chứng minh sau @sec:homogeneous.

::: theorem thm:rref-unique (Tính duy nhất của dạng bậc thang rút gọn)
Mỗi ma trận tương đương hàng với đúng một ma trận có dạng bậc thang rút gọn.
:::

::: proof
Theo @thm:rref-exists, có ít nhất một ma trận như vậy. Cho $A$ cỡ $m \times n$, và giả sử $A \sim B$ và $A \sim C$ với $B$ và $C$ có dạng bậc thang rút gọn. Khi đó $B \sim C$, và ta chứng minh $B = C$ bằng quy nạp theo số cột $n$. Chứng minh này theo Yuster (1984) [@yuster1984]. Kế hoạch là: bỏ cột cuối và dùng quy nạp cho phần còn lại, rồi chứng minh các cột cuối trùng nhau bằng cách xét các nghiệm của $B\mathbf{x} = \mathbf{0}$.

Một phép biến đổi hàng không bao giờ biến một cột không thành một cột khác không, và phép ngược của nó cũng là một phép biến đổi hàng, nên các phép biến đổi hàng giữ nguyên tính chất bằng không hay khác không của một cột. Với $n = 1$, các ma trận bậc thang rút gọn duy nhất là cột không và cột $(1, 0, \dots, 0)$. Một trong hai cột bằng không còn cột kia thì không, nên $B \sim C$ buộc $B = C$.

Cho $n \ge 2$, và gọi $B'$ và $C'$ là $B$ và $C$ sau khi bỏ cột cuối. Một phép biến đổi hàng tác động lên từng cột một cách riêng rẽ, nên chính các phép biến đổi hàng biến $B$ thành $C$ cũng biến $B'$ thành $C'$, và $B' \sim C'$. Bỏ cột cuối của một ma trận có dạng bậc thang rút gọn ta được một ma trận có dạng bậc thang rút gọn. Theo giả thiết quy nạp, $B' = C'$. Vậy $B$ và $C$ chỉ có thể khác nhau ở cột cuối.

Giả sử chúng khác nhau, chẳng hạn ở hàng $i$. Các hệ thuần nhất $B\mathbf{x} = \mathbf{0}$ và $C\mathbf{x} = \mathbf{0}$ có cùng tập nghiệm, theo @thm:row-operations-preserve áp dụng cho $[B \mid \mathbf{0}] \sim [C \mid \mathbf{0}]$. Nếu $\mathbf{x}$ là một nghiệm chung thì hàng $i$ của $B\mathbf{x} - C\mathbf{x} = \mathbf{0}$ là $(b_{in} - c_{in})x_n = 0$, vì $n - 1$ phần tử đầu của hàng $i$ trong $B$ và trong $C$ là như nhau. Vậy mọi nghiệm đều có $x_n = 0$.

Bây giờ giả sử cột $n$ của $B$ không có phần tử trụ. Giả sử các phần tử trụ của $B$ nằm ở các hàng $1, \dots, r$ và các cột $p_1, \dots, p_r$. Đặt $x_n = 1$, $x_{p_i} = -b_{in}$ với $i = 1, \dots, r$, và mọi thành phần khác của $\mathbf{x}$ bằng 0. Khi đó hàng $i \le r$ của $B\mathbf{x}$ là $x_{p_i} + b_{in}x_n = 0$. Đẳng thức này đúng vì phần tử trụ 1 là phần tử khác không duy nhất của cột $p_i$ và các thành phần khác của $\mathbf{x}$ ngoài các cột trụ đều bằng không. Các hàng dưới hàng $r$ bằng không. Vectơ $\mathbf{x}$ này là nghiệm của $B\mathbf{x} = \mathbf{0}$ với $x_n = 1$, điều mà ta đã loại trừ. Vậy cột $n$ của $B$ có phần tử trụ, và tương tự, cột $n$ của $C$ có phần tử trụ.

Gọi $s$ là số hàng khác không của $B' = C'$. Trong $B$, phần tử trụ của cột $n$ là phần tử dẫn đầu của một hàng bằng không trong $B'$, và nó nằm ngay dưới các phần tử trụ của $B'$, nên nó ở hàng $s + 1$. Là phần tử trụ của một dạng bậc thang rút gọn, nó bằng 1 và phần còn lại của cột $n$ bằng không. Điều tương tự đúng với $C$. Vậy cột cuối của $B$ và của $C$ đều là cột có số 1 ở hàng $s + 1$ và các số không ở những chỗ khác, nên $B = C$, trái với giả thiết.
:::

::: lean thm:rref-unique
:::

Ma trận có dạng bậc thang rút gọn tương đương hàng với $A$ gọi là dạng bậc thang rút gọn của $A$, ký hiệu $\operatorname{rref}(A)$. Các phần tử trụ và các cột trụ của $A$ là các phần tử trụ và các cột trụ của $\operatorname{rref}(A)$. Một dạng bậc thang của $A$ có các phần tử trụ ở cùng các vị trí, vì lượt đi lên biến nó thành $\operatorname{rref}(A)$ chỉ chia hàng và khử các phần tử mà không dịch chuyển phần tử dẫn đầu nào.

## Biến trụ và biến tự do

Trở lại @eq:free-example-rref. Hai hàng khác không của nó là các phương trình

$$ x_1 + 3x_2 + 2x_4 = 1, \qquad x_3 + 3x_4 = 2. $$

Mỗi ẩn trụ, $x_1$ hay $x_3$, xuất hiện trong đúng một phương trình, vì cột của nó chỉ có một số 1. Các ẩn còn lại, $x_2$ và $x_4$, không bị ràng buộc bởi điều gì. Chọn cho chúng những số bất kỳ, các phương trình sẽ cho $x_1 = 1 - 3x_2 - 2x_4$ và $x_3 = 2 - 3x_4$. Mọi nghiệm đều thu được theo cách này. Chẳng hạn $x_2 = 0$, $x_4 = 0$ cho $(1, 0, 2, 0)$, còn $x_2 = 1$, $x_4 = 1$ cho $(-4, 1, -1, 1)$; bạn có thể thử cả hai vào @eq:free-example.

::: definition def:free-variable (Biến trụ và biến tự do)
Cho $A\mathbf{x} = \mathbf{b}$ là một hệ phương trình tuyến tính với $n$ ẩn. Ẩn $x_j$ là một **biến trụ** nếu cột $j$ của $A$ là một cột trụ, và là một **biến tự do** nếu ngược lại.
:::

::: lean def:free-variable
:::

Trong @eq:free-example, các biến trụ là $x_1$ và $x_3$, còn các biến tự do là $x_2$ và $x_4$. Các phần tử trụ ở đây là của $A$, không phải của $[A \mid \mathbf{b}]$; @sec:general-solution cho thấy một phần tử trụ ở cột cuối của $[A \mid \mathbf{b}]$ có nghĩa là gì.

Hệ thuần nhất $A\mathbf{x} = \mathbf{0}$ có cùng các biến trụ và biến tự do. Dạng rút gọn của nó là @eq:free-example-rref với cột cuối bằng không, nên các nghiệm của nó là $x_1 = -3x_2 - 2x_4$ và $x_3 = -3x_4$. Có hai nghiệm đáng được đặt tên. Cho một biến tự do bằng 1 và biến kia bằng 0:

$$ x_2 = 1,\ x_4 = 0: \quad \mathbf{s}_1 = \begin{bmatrix} -3 \\ 1 \\ 0 \\ 0 \end{bmatrix}, \qquad x_2 = 0,\ x_4 = 1: \quad \mathbf{s}_2 = \begin{bmatrix} -2 \\ 0 \\ -3 \\ 1 \end{bmatrix}. $$

Với mỗi biến tự do $x_f$, **nghiệm đặc biệt** $\mathbf{s}_f$ là nghiệm của $A\mathbf{x} = \mathbf{0}$ với $x_f = 1$ và mọi biến tự do khác bằng 0. Các thành phần trụ của nó là các phần tử của cột $f$ của $\operatorname{rref}(A)$ đổi dấu, như @fig:special-solutions cho thấy. Ở hàng $i$ của $\operatorname{rref}(A)$, phương trình là $x_{p} + (\text{phần tử ở cột } f) \cdot 1 = 0$, trong đó $p$ là cột trụ của hàng đó. Mọi nghiệm của $A\mathbf{x} = \mathbf{0}$ ở trên đều bằng $x_2\mathbf{s}_1 + x_4\mathbf{s}_2$; hãy kiểm tra các thành phần: $-3x_2 - 2x_4$, rồi $x_2$, rồi $-3x_4$, rồi $x_4$.

::: figure fig:special-solutions {fig=a1-special-solutions width=0.65}
Đọc các nghiệm đặc biệt từ $R = \operatorname{rref}(A)$ với ma trận của @eq:free-example. Mỗi cột tự do cho một nghiệm đặc biệt. Nghiệm đó có số 1 ở vị trí của chính nó, số 0 ở vị trí của biến tự do kia, và ở các vị trí trụ là các phần tử của cột tự do đổi dấu.
:::

::: algorithm alg:special-solutions (Các nghiệm đặc biệt)
1. tính $R = \operatorname{rref}(A)$ và các cột trụ $p_1, \dots, p_r$ của nó
2. với mỗi cột $f$ không phải là cột trụ
3. | đặt $\mathbf{s} = \mathbf{0}$ trong $\mathbb{R}^n$ và $s_f = 1$
4. | với $i = 1, \dots, r$, đặt $s_{p_i} = -r_{if}$
5. | xuất ra $\mathbf{s}$
:::

Hàm Go `SpecialSolutions` nhận $R$ và các cột trụ của nó từ `RREF` và làm đúng như vậy. Phần kiểm thử của nó nhân $A$ với từng nghiệm đặc biệt của các ví dụ và kiểm tra rằng tích bằng $\mathbf{0}$.

```go file=examples/A1/rref/nullspace.go region=special
isPivot := make([]bool, n)
for _, p := range pivots {
    isPivot[p] = true
}
var out [][]float64
for f := 0; f < n; f++ {
    if isPivot[f] {
        continue
    }
    s := make([]float64, n)
    s[f] = 1
    for i, p := range pivots {
        s[p] = -r[i][f] // row i reads x_p + r[i][f] x_f = 0
    }
    out = append(out, s)
}
return out
```

## Hạng

Theo @thm:rref-unique, số phần tử trụ chỉ phụ thuộc vào $A$, không phụ thuộc vào con đường đi đến $\operatorname{rref}(A)$. Số đó là con số được dùng nhiều nhất của môn học.

::: definition def:rank (Hạng)
**Hạng** của một ma trận $A$ là số phần tử trụ của dạng bậc thang rút gọn của nó.
:::

::: lean def:rank
:::

Ta ký hiệu nó là $\operatorname{rank} A$. Ma trận của @eq:free-example có hạng 2, ma trận của ví dụ xuyên suốt có hạng 3, và ma trận không có hạng 0. Một ma trận cỡ $m \times n$ có nhiều nhất một phần tử trụ trên mỗi hàng và nhiều nhất một phần tử trụ trên mỗi cột, nên hạng của nó không vượt quá $m$ và không vượt quá $n$. Hạng đếm số biến trụ, và $n$ trừ đi hạng là số biến tự do. Định lý tiếp theo nói rằng các biến tự do, thông qua các nghiệm đặc biệt của chúng, mô tả mọi nghiệm của hệ thuần nhất.

::: theorem thm:rank-nullity (Hạng và các nghiệm đặc biệt)
Cho $A$ là ma trận cỡ $m \times n$ có hạng $r$. Khi đó $A\mathbf{x} = \mathbf{0}$ có $n - r$ nghiệm đặc biệt, và mỗi nghiệm của $A\mathbf{x} = \mathbf{0}$ biểu diễn được thành tổ hợp của các nghiệm đặc biệt theo đúng một cách.
:::

::: proof
Đặt $R = \operatorname{rref}(A)$. Ma trận này có $r$ cột trụ, nên có $n - r$ cột tự do, và mỗi cột tự do $f$ cho một nghiệm đặc biệt $\mathbf{s}_f$. Theo @thm:row-operations-preserve, $A\mathbf{x} = \mathbf{0}$ và $R\mathbf{x} = \mathbf{0}$ có cùng tập nghiệm, nên ta làm việc với $R$.

Cho $\mathbf{x}$ là một nghiệm, và đặt $\mathbf{y} = \mathbf{x} - \sum_f x_f \mathbf{s}_f$, tổng lấy trên các cột tự do $f$. Theo @prop:mulvec-linear, $R\mathbf{y} = R\mathbf{x} - \sum_f x_f R\mathbf{s}_f = \mathbf{0}$. Với một cột tự do $g$, thành phần thứ $g$ của $\mathbf{s}_f$ bằng 1 khi $f = g$ và bằng 0 trong trường hợp còn lại, nên thành phần thứ $g$ của $\mathbf{y}$ là $x_g - x_g = 0$. Vậy $\mathbf{y}$ bằng không ở mọi vị trí tự do. Hàng $i$ của $R\mathbf{y} = \mathbf{0}$, với $i \le r$, là $y_{p_i} + \sum_f r_{if}\,y_f = 0$, trong đó $p_i$ là cột trụ của hàng $i$; các thành phần tự do bằng không, nên $y_{p_i} = 0$. Vậy $\mathbf{y} = \mathbf{0}$, tức là $\mathbf{x} = \sum_f x_f \mathbf{s}_f$.

Về tính duy nhất, giả sử $\mathbf{x} = \sum_f c_f \mathbf{s}_f$ với các số $c_f$ nào đó. Với một cột tự do $g$, thành phần thứ $g$ của vế phải là $c_g$. Vậy $c_g = x_g$, và các hệ số được xác định duy nhất.
:::

Chứng minh cho ta nhiều hơn một phép đếm: các hệ số của tổ hợp chính là các thành phần tự do của $\mathbf{x}$. Trong ví dụ, nghiệm của $A\mathbf{x} = \mathbf{0}$ với $x_2 = 5$ và $x_4 = -1$ là $5\mathbf{s}_1 - \mathbf{s}_2 = (-15 + 2, 5, 3, -1) = (-13, 5, 3, -1)$, không cần khử thêm lần nào. Theo ngôn ngữ của Chương 5, các nghiệm đặc biệt tạo thành một cơ sở của tập nghiệm của $A\mathbf{x} = \mathbf{0}$, và định lý nói rằng không gian này có số chiều $n - r$. Dạng phát biểu đó, $\operatorname{rank} A + \dim \{\mathbf{x} : A\mathbf{x} = \mathbf{0}\} = n$, là định lý hạng và số khuyết của Chương 6.

::: lean thm:rank-nullity
:::

::: pitfall pit:echelon-not-unique
Dạng bậc thang của một ma trận không duy nhất, nên hai người cùng đưa một ma trận về dạng bậc thang có thể đều đúng mà vẫn ra hai ma trận khác nhau. Hãy so sánh các dạng bậc thang rút gọn, hoặc so sánh các cột trụ, vốn trùng nhau.
:::

::: pitfall pit:rank-of-what
Hạng của ma trận hệ số $A$ của một hệ và hạng của ma trận mở rộng $[A \mid \mathbf{b}]$ của nó có thể khác nhau. Số biến tự do bằng $n$ trừ hạng của $A$. Nếu đếm các phần tử trụ của $[A \mid \mathbf{b}]$ thay vào đó, bạn sẽ đếm sai mỗi khi cột cuối có phần tử trụ.
:::

::: check chk:row-reduction
1. Ma trận $\begin{bmatrix} 1 & 2 & 0 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ có dạng bậc thang rút gọn không? Các cột trụ của nó là những cột nào?
2. Đưa $\begin{bmatrix} 1 & 2 & 3 \\ 2 & 4 & 7 \end{bmatrix}$ về dạng bậc thang rút gọn và cho biết hạng của nó.
3. Viết các nghiệm đặc biệt của $x_1 + 2x_2 - x_3 = 0$, một hệ gồm một phương trình ba ẩn.
4. Một ma trận cỡ $3 \times 5$ có hạng 3. Hệ $A\mathbf{x} = \mathbf{0}$ có bao nhiêu nghiệm đặc biệt?
:::
