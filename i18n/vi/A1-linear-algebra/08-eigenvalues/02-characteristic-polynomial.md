---
title: Đa thức đặc trưng
source: content/A1-linear-algebra/08-eigenvalues/02-characteristic-polynomial.md
source_hash: "1126b074"
translator: agent
reviewed_by: ""
---

Trong @ex:eig-test, ta kiểm tra một số $\lambda$ bằng cách hỏi $(A - \lambda I)\mathbf{v} = \mathbf{0}$ có nghiệm khác không hay không. Chương 7 biến phép kiểm tra này thành một phương trình. Một ma trận vuông có không gian null khác không khi và chỉ khi nó không khả nghịch, và theo @thm:det-invertible, khi và chỉ khi định thức của nó bằng 0. Vậy ta tìm các số $\lambda$ làm cho một định thức bằng 0. Với $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$,
$$ \det(\lambda I - A) = \begin{vmatrix} \lambda - 4 & -1 \\ -2 & \lambda - 3 \end{vmatrix} = (\lambda - 4)(\lambda - 3) - 2 = \lambda^2 - 7\lambda + 10 . $$
Đây là một đa thức theo $\lambda$, và nó phân tích thành $(\lambda - 5)(\lambda - 2)$. Các nghiệm 5 và 2 của nó chính là hai trị riêng ta đã tìm bằng cách thử, và giờ ta biết rằng không còn trị riêng nào khác.

## Đa thức

::: definition def:characteristic-polynomial (Đa thức đặc trưng)
Cho $A$ là ma trận cỡ $n \times n$. **Đa thức đặc trưng** của $A$ là
$$ p_A(\lambda) = \det(\lambda I - A) . $$ {#eq:eig-charpoly}
Phương trình $p_A(\lambda) = 0$ là [phương trình đặc trưng]{.idx} của $A$.
:::

::: lean def:characteristic-polynomial
:::

Nhiều sách dùng $\det(A - \lambda I)$ thay vào đó. Hai đa thức sai khác nhau hệ số $(-1)^n$, vì $A - \lambda I = -(\lambda I - A)$ và $\det(-M) = (-1)^n \det M$ với mọi ma trận $M$ cỡ $n \times n$. Vậy chúng có cùng các nghiệm. Ta dùng $\det(\lambda I - A)$ vì hệ số đầu tiên của nó bằng 1, như mệnh đề sau chỉ ra, và vì Lean và Mathlib cũng dùng nó.

::: theorem thm:eigenvalue-root (Trị riêng là nghiệm)
Cho $A$ là ma trận cỡ $n \times n$ và $\lambda$ là một số. Khi đó $\lambda$ là một trị riêng của $A$ khi và chỉ khi $p_A(\lambda) = 0$.
:::

::: proof
Theo @def:eigenvalue, $\lambda$ là một trị riêng khi và chỉ khi có $\mathbf{v} \neq \mathbf{0}$ với $A\mathbf{v} = \lambda\mathbf{v}$, tức là với $(\lambda I - A)\mathbf{v} = \mathbf{0}$. Theo @thm:invertible-elementary, một $\mathbf{v}$ như vậy tồn tại khi và chỉ khi $\lambda I - A$ không khả nghịch. Theo @thm:det-invertible, điều này đúng khi và chỉ khi $\det(\lambda I - A) = 0$.
:::

::: lean thm:eigenvalue-root
:::

Vậy việc tìm trị riêng là việc tìm nghiệm của một đa thức. Hệ số đơn giản nhất của nó là một số bạn đã gặp ở @exr:trace-ab và ở Chương 6.

::: definition def:trace (Vết)
**Vết** của một ma trận $A$ cỡ $n \times n$ là tổng các phần tử trên đường chéo của nó,
$$ \operatorname{tr} A = a_{11} + a_{22} + \dots + a_{nn} . $$
:::

::: lean def:trace
:::

Vết của $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ bằng 7, và định thức của nó bằng 10. Đó là các số có mặt trong $\lambda^2 - 7\lambda + 10$. Mệnh đề sau nói rằng đây không phải là ngẫu nhiên, và cho biết các hệ số còn lại với mọi $n$. Một [định thức con chính]{.idx} cấp $k$ của $A$ là định thức của ma trận $A_T$ cỡ $k \times k$ giữ lại các hàng và các cột có số thứ tự thuộc một tập $T$ gồm $k$ chỉ số. Với một ma trận $3 \times 3$, các định thức con chính cấp 2 là các định thức con $M_{11}$, $M_{22}$ và $M_{33}$ của Chương 7, còn các định thức con chính cấp 1 là các phần tử trên đường chéo.

::: proposition prop:eig-charpoly-coefficients (Các hệ số)
Cho $A$ là ma trận cỡ $n \times n$. Khi đó
$$ p_A(\lambda) = \lambda^n - s_1 \lambda^{n-1} + s_2 \lambda^{n-2} - \dots + (-1)^n s_n , $$
trong đó $s_k$ là tổng tất cả các định thức con chính cấp $k$ của $A$. Nói riêng, $p_A$ có bậc $n$ và hệ số cao nhất bằng 1, hệ số của $\lambda^{n-1}$ là $-\operatorname{tr} A$, và hệ số tự do là $p_A(0) = (-1)^n \det A$.
:::

::: proof
Chứng minh này cần một chút công sức. Khi đọc lần đầu, bạn có thể tự kiểm tra các trường hợp $n = 2$ và $n = 3$ bằng tay, rồi quay lại sau.

Cột $j$ của $\lambda I - A$ là $\lambda\mathbf{e}_j - \mathbf{a}_j$, trong đó $\mathbf{a}_j$ là cột $j$ của $A$. Định thức tuyến tính theo từng cột, theo các quy tắc của Chương 7 và @prop:det-transpose. Tách mỗi cột trong $n$ cột thành hai phần của nó. Ta viết được $\det(\lambda I - A)$ thành tổng của $2^n$ định thức, mỗi định thức ứng với một tập $S$ các cột mà tại đó ta lấy phần $\lambda\mathbf{e}_j$:
$$ \det(\lambda I - A) = \sum_{S} \lambda^{|S|} \det M_S , $$
trong đó $M_S$ có cột $\mathbf{e}_j$ với $j$ thuộc $S$ và cột $-\mathbf{a}_j$ với $j$ không thuộc $S$. Khai triển $\det M_S$ theo phần bù đại số (@prop:cofactor-expansion) dọc theo một cột $\mathbf{e}_j$ với $j$ thuộc $S$. Cột đó có đúng một phần tử khác không, số 1 ở hàng $j$, với dấu $(-1)^{j+j} = 1$. Vậy $\det M_S$ bằng định thức của $M_S$ sau khi bỏ hàng $j$ và cột $j$. Trong ma trận nhỏ hơn này, các cột $\mathbf{e}_i$ khác với $i$ thuộc $S$ vẫn có số 1 của chúng trên đường chéo. Lặp lại với mỗi phần tử của $S$. Phần còn lại là ma trận $-A$ chỉ với các hàng và các cột thuộc tập $T$ các chỉ số không thuộc $S$, nên $\det M_S = \det(-A_T) = (-1)^{|T|} \det A_T$. Khi $T$ rỗng, $S$ gồm cả $n$ cột, $M_S = I$, và $\det M_S = 1$. Nhóm các số hạng theo $k = |T|$, khi đó $|S| = n - k$:
$$ \det(\lambda I - A) = \sum_{k=0}^{n} (-1)^k \Big( \sum_{|T| = k} \det A_T \Big) \lambda^{n-k} , $$
và đó chính là công thức cần chứng minh. Với $k = 1$, các định thức con chính cấp 1 là các phần tử trên đường chéo, và tổng của chúng là $\operatorname{tr} A$. Với $k = n$, tập duy nhất là $T = \{1, \dots, n\}$, với $\det A_T = \det A$.
:::

::: lean prop:eig-charpoly-coefficients
:::

Một đa thức bậc $n$ có nhiều nhất $n$ nghiệm. Cùng với @thm:eigenvalue-root, điều này cho ta phép đếm đầu tiên.

::: corollary cor:eig-at-most-n (Nhiều nhất $n$ trị riêng)
Một ma trận cỡ $n \times n$ có nhiều nhất $n$ trị riêng phân biệt.
:::

::: lean cor:eig-at-most-n
:::

Với các ma trận nhỏ, mệnh đề trên cho ta đa thức từ vài định thức con, không cần khai triển $\det(\lambda I - A)$:
$$ \begin{aligned} n = 2: &\quad p_A(\lambda) = \lambda^2 - (\operatorname{tr} A)\lambda + \det A , \\ n = 3: &\quad p_A(\lambda) = \lambda^3 - (\operatorname{tr} A)\lambda^2 + (M_{11} + M_{22} + M_{33})\lambda - \det A . \end{aligned} $$ {#eq:eig-charpoly-small}

::: algorithm alg:charpoly-small (Đa thức đặc trưng của một ma trận nhỏ)
1. tính $t = \operatorname{tr} A$ và $d = \det A$
2. nếu $n = 2$, trả về các hệ số $1, -t, d$
3. nếu $n = 3$, tính $m = M_{11} + M_{22} + M_{33}$ và trả về $1, -t, m, -d$
:::

Trong Go, với một ma trận $3 \times 3$:

```go file=examples/A1/eigen/charpoly.go region=three
t := a[0][0] + a[1][1] + a[2][2]         // the trace
m := a[1][1]*a[2][2] - a[1][2]*a[2][1] + // M11
    a[0][0]*a[2][2] - a[0][2]*a[2][0] + // M22
    a[0][0]*a[1][1] - a[0][1]*a[1][0] // M33
d := a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
    a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
    a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]) // det A along row 1
return [4]float64{1, -t, m, -d}
```

::: example ex:eig-three-by-three (Một ma trận $3 \times 3$)
Cho $B = \begin{bmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{bmatrix}$. Vết của nó bằng 7. Các định thức con là $M_{11} = 3 \cdot 2 - 1 \cdot 1 = 5$, $M_{22} = 2 \cdot 2 - 0 \cdot 0 = 4$ và $M_{33} = 2 \cdot 3 - 1 \cdot 1 = 5$, có tổng bằng 14. Khai triển theo hàng thứ nhất, $\det B = 2 \cdot 5 - 1 \cdot 2 + 0 = 8$. Vậy
$$ p_B(\lambda) = \lambda^3 - 7\lambda^2 + 14\lambda - 8 . $$
Một nghiệm nguyên phải là ước của hệ số tự do 8. Thử $\lambda = 1$: $1 - 7 + 14 - 8 = 0$. Chia cho $\lambda - 1$, ta được $\lambda^2 - 6\lambda + 8 = (\lambda - 2)(\lambda - 4)$. Các trị riêng là 1, 2 và 4. @fig:charpoly-graph vẽ đồ thị của $p_B$ và ba điểm nó cắt trục hoành. Để kiểm tra, $1 + 2 + 4 = 7 = \operatorname{tr} B$ và $1 \cdot 2 \cdot 4 = 8 = \det B$.
:::

::: figure fig:charpoly-graph {fig=a1-charpoly-graph width=0.7}
Đồ thị của $p_B(\lambda) = \lambda^3 - 7\lambda^2 + 14\lambda - 8$ với ma trận $B$ của @ex:eig-three-by-three. Nó cắt trục hoành tại các trị riêng 1, 2 và 4, và cắt trục tung tại $p_B(0) = -\det B = -8$.
:::

Các phép kiểm tra ở cuối ví dụ là một sự kiện tổng quát, được @thm:trace-det-eigenvalues chứng minh với mọi $n$: tổng các trị riêng bằng vết và tích của chúng bằng định thức. Với $n = 2$, bạn có thể thấy ngay điều đó. Nếu $p_A(\lambda) = (\lambda - \lambda_1)(\lambda - \lambda_2) = \lambda^2 - (\lambda_1 + \lambda_2)\lambda + \lambda_1\lambda_2$ thì so sánh với @eq:eig-charpoly-small ta được $\lambda_1 + \lambda_2 = \operatorname{tr} A$ và $\lambda_1\lambda_2 = \det A$.

## Ma trận tam giác

::: proposition prop:eig-triangular (Trị riêng của ma trận tam giác)
Các trị riêng của một ma trận tam giác trên hay tam giác dưới là các phần tử trên đường chéo của nó.
:::

::: proof
Nếu $A$ là ma trận tam giác thì $\lambda I - A$ cũng vậy, với các phần tử trên đường chéo là $\lambda - a_{ii}$. Theo @prop:triangular-det, $p_A(\lambda) = (\lambda - a_{11})(\lambda - a_{22}) \cdots (\lambda - a_{nn})$, và các nghiệm của nó là $a_{11}, \dots, a_{nn}$. Áp dụng @thm:eigenvalue-root.
:::

::: lean prop:eig-triangular
:::

Đây là lý do @pit:eig-row-operations quan trọng. Phép khử đưa $A$ về dạng tam giác, và đường chéo của kết quả dễ đọc, nhưng đó là đường chéo của một ma trận khác, với các trị riêng khác.

## Vết và định thức của một ma trận $2 \times 2$

Với $n = 2$, công thức nghiệm của phương trình bậc hai cho các trị riêng từ $t = \operatorname{tr} A$ và $d = \det A$, không cần phần tử nào khác:
$$ \lambda = \frac{t \pm \sqrt{t^2 - 4d}}{2} . $$ {#eq:eig-quadratic}
Dấu của $t^2 - 4d$ chia các ma trận $2 \times 2$ thành ba loại. Nếu $t^2 > 4d$, có hai trị riêng thực phân biệt. Nếu $t^2 = 4d$, có một trị riêng thực $t/2$, là nghiệm kép. Nếu $t^2 < 4d$, không có trị riêng thực nào, và @sec:complex-eigenvalues tìm hai trị riêng phức. @fig:trace-det-plane biểu diễn mỗi ma trận bằng điểm $(t, d)$ của một mặt phẳng, trong đó parabol $d = t^2/4$ ngăn cách các loại.

::: figure fig:trace-det-plane {fig=a1-trace-det-plane width=0.75}
Mặt phẳng vết-định thức. Một ma trận $2 \times 2$ là điểm $(\operatorname{tr} A, \det A)$. Phía dưới parabol $d = t^2/4$, các trị riêng là số thực phân biệt; trên parabol, chúng bằng nhau; phía trên parabol, chúng là số phức. Các điểm được đánh dấu là ma trận $A$ của chương này tại $(7, 10)$, phép chiếu $P$ tại $(1, 0)$, phép đối xứng $R$ tại $(0, -1)$, phép trượt $S$ tại $(2, 1)$ trên parabol, và phép quay $Q$ tại $(0, 1)$.
:::

## Các ma trận có cùng đa thức

Chương 6 gọi $A$ và $P^{-1}AP$, với $P$ khả nghịch, là [[similar-matrices|đồng dạng]] (@def:similar), và chỉ ra rằng chúng là ma trận của cùng một ánh xạ tuyến tính trong hai cơ sở. Khi đó chúng phải có cùng các trị riêng, vì vectơ riêng là một tính chất của ánh xạ chứ không phải của cơ sở. Đa thức đặc trưng xác nhận điều này, và mở rộng @prop:similar-trace.

::: proposition prop:similar-charpoly (Một đa thức cho $A$ và $P^{-1}AP$)
Cho $A$ là ma trận cỡ $n \times n$ và $P$ là ma trận khả nghịch cỡ $n \times n$. Khi đó $P^{-1}AP$ và $A$ có cùng đa thức đặc trưng. Do đó chúng có cùng các trị riêng, cùng vết và cùng định thức.
:::

::: proof
Vì $P^{-1}(\lambda I)P = \lambda I$, ta có $\lambda I - P^{-1}AP = P^{-1}(\lambda I - A)P$. Theo quy tắc tích @thm:det-product,
$$ \det(\lambda I - P^{-1}AP) = \det P^{-1} \det(\lambda I - A) \det P = \det(\lambda I - A) , $$
vì $\det P^{-1} \det P = \det I = 1$. Các trị riêng là các nghiệm (@thm:eigenvalue-root), còn vết và định thức là các hệ số (@prop:eig-charpoly-coefficients).
:::

::: lean prop:similar-charpoly
:::

Điều ngược lại không đúng, như trong @pit:similar-invariants. Ma trận đơn vị $I$ và phép trượt $S$ đều có đa thức $(\lambda - 1)^2$, nhưng $P^{-1}IP = I$ với mọi $P$, nên không có phép đổi cơ sở nào biến $I$ thành $S$.

::: remark rem:eig-no-formula (Các chương trình tìm trị riêng như thế nào)
Với $n \le 4$ có công thức cho nghiệm của đa thức, còn với $n \ge 5$ thì nói chung không có. Khó khăn đến còn sớm hơn. Một thay đổi nhỏ của một hệ số có thể làm các nghiệm của đa thức dịch đi rất xa, nên một chương trình tính $p_A$ rồi tính nghiệm của nó sẽ mất độ chính xác. Các chương trình tìm trị riêng bằng những phép lặp làm việc trực tiếp trên ma trận, như phương pháp lũy thừa của @sec:power-method và thuật toán QR mà Chương 10 chuẩn bị [@trefethenbau1997, Lecture 25]. Đa thức đặc trưng là một công cụ cho chứng minh và cho các ma trận nhỏ tính bằng tay.
:::

::: pitfall pit:eig-lambda-diagonal
Trong $\lambda I - A$, số $\lambda$ chỉ nằm trên đường chéo. Viết $\det A - \lambda$ hay trừ $\lambda$ khỏi mọi phần tử sẽ cho một đa thức sai. Với $\begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$, ma trận đúng là $\begin{bmatrix} \lambda - 4 & -1 \\ -2 & \lambda - 3 \end{bmatrix}$.
:::

::: pitfall pit:eig-sum-product
Các trị riêng của $A + B$ không phải là tổng các trị riêng của $A$ và $B$, và các trị riêng của $AB$ không phải là tích của chúng. Cả $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ và $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ đều chỉ có trị riêng 0, nhưng tổng của chúng có các trị riêng 1 và $-1$. Tích $\begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix}$ của chúng có các trị riêng 1 và 0, trong khi mọi tích của một trị riêng của ma trận thứ nhất với một trị riêng của ma trận thứ hai đều bằng 0.
:::

::: check chk:eig-charpoly
1. Tìm đa thức đặc trưng và các trị riêng của $\begin{bmatrix} 1 & 2 \\ 3 & 2 \end{bmatrix}$.
2. Một ma trận $3 \times 3$ có các trị riêng 1, 1 và 3. Tìm vết và định thức của nó.
3. Không tính toán, hãy tìm các trị riêng của $\begin{bmatrix} 2 & 7 & 1 \\ 0 & -1 & 4 \\ 0 & 0 & 5 \end{bmatrix}$.
:::
