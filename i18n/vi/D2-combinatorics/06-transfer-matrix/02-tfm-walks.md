---
title: Hành trình và định thức của I - xA
source: content/D2-combinatorics/06-transfer-matrix/02-tfm-walks.md
source_hash: "387e4169"
translator: agent
reviewed_by: ""
---

Theo @thm:walks, phần tử $(i, j)$ của $A^n$ đếm các hành trình độ dài $n$ từ $i$ đến $j$ trong một đồ thị có ma trận kề $A$. Mục này gộp tất cả các lũy thừa vào một hàm sinh. Nó là một ma trận có các phần tử hữu tỉ, với mẫu số chung $\det(I - xA)$, và các hành trình đóng có một hàm sinh riêng.

## Chuỗi các lũy thừa

Cho $A$ là một ma trận $m \times m$. Ta không đòi hỏi các phần tử của nó là 0 hoặc 1, vì mục tiếp theo cho chúng ý nghĩa của các trọng số. Một ma trận có các phần tử là chuỗi lũy thừa hình thức cũng chính là một chuỗi lũy thừa có các hệ số là ma trận, và ta viết
$$ \sum_{n \ge 0} A^n x^n $$
cho ma trận có phần tử $(i, j)$ là chuỗi $\sum_n (A^n)_{ij} x^n$. Tổng và tích của các ma trận như vậy tuân theo các quy tắc thông thường của ma trận, với tích của D1 cho các phần tử.

::: theorem thm:tfm-walk-gf (Chuỗi các lũy thừa của một ma trận)
Cho $A$ là một ma trận $m \times m$. Khi đó $I - xA$ có nghịch đảo trong các ma trận chuỗi lũy thừa, và
$$ \sum_{n \ge 0} A^n x^n = (I - xA)^{-1} . $$ {#eq:tfm-walk-gf}
:::

::: proof
Đặt $S = \sum_n A^n x^n$. Hệ số của $x^n$ trong $(I - xA) S$ là $A^n - A \cdot A^{n-1} = 0$ với $n \ge 1$, và $I$ với $n = 0$. Vậy $(I - xA) S = I$, và tương tự $S (I - xA) = I$.
:::

::: lean thm:tfm-walk-gf
:::

Chứng minh này là tổng của chuỗi hình học của D1 (@thm:geometric-series-formal), với một ma trận thay cho một số. Để tìm các phần tử của nghịch đảo, ta dùng ma trận phụ hợp. Chứng minh của nó trong A1 chỉ dùng tổng và tích của các phần tử, nên @prop:adjugate cũng đúng cho các ma trận chuỗi lũy thừa, miễn là định thức có nghịch đảo. Gọi $M_{(j,i)}$ là ma trận $M$ bỏ đi hàng $j$ và cột $i$.

::: proposition prop:tfm-cramer-entries (Các phần tử là thương của các định thức) {lean="none: thư viện này chỉ có đẳng thức của ma trận phụ hợp, chưa có công thức cho chuỗi của các phần tử"}
Cho $A$ là một ma trận $m \times m$ và $Q(x) = \det(I - xA)$. Khi đó
$$ \sum_{n \ge 0} (A^n)_{ij} x^n = \frac{(-1)^{i+j} \det (I - xA)_{(j,i)}}{Q(x)} . $$ {#eq:tfm-cramer-entries}
Mẫu số có hạng tử tự do 1 và bậc nhiều nhất $m$, và tử số có bậc nhiều nhất $m - 1$. Đa thức $Q$ là $x^m p_A(1/x)$, trong đó $p_A$ là đa thức đặc trưng của $A$, và
$$ Q(x) = 1 - (\operatorname{tr} A) x + \dots + (-1)^m (\det A) x^m . $$
:::

::: proof
Mỗi phần tử của $I - xA$ là một đa thức theo $x$, nên $Q$ là một đa thức, và tại $x = 0$ nó bằng $\det I = 1$. Vậy $Q$ có nghịch đảo trong các chuỗi lũy thừa. Phần tử $(i, j)$ của ma trận phụ hợp của $I - xA$ là phần bù đại số của phần tử $(j, i)$, chính là tử số của @eq:tfm-cramer-entries, và @prop:adjugate cho công thức. Mỗi phần tử của $I - xA$ có bậc nhiều nhất 1, nên một định thức cỡ $m$ hay $m - 1$ có bậc nhiều nhất $m$ hay $m - 1$. Cuối cùng $I - xA = x (x^{-1} I - A)$ với $x \ne 0$, nên $Q(x) = x^m \det(x^{-1} I - A) = x^m p_A(1/x)$. Các hệ số của $Q$ là các hệ số của $p_A$ theo thứ tự ngược lại, và @prop:eig-charpoly-coefficients cho chúng.
:::

Vậy mỗi dãy $(A^n)_{ij}$ có một hàm sinh hữu tỉ với mẫu số $Q$, và theo @thm:gf-rational nó thỏa mãn hệ thức truy hồi $a_n = c_1 a_{n-1} + \dots + c_m a_{n-m}$ với $n \ge m$, trong đó $Q(x) = 1 - c_1 x - \dots - c_m x^m$. Một thương của các định thức có thể có thừa số chung, và khi đó phần tử có một hệ thức truy hồi ngắn hơn.

Với ma trận $A = \begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$ ta được $Q(x) = (1 - x) \cdot 1 - x^2 = 1 - x - x^2$ và
$$ (I - xA)^{-1} = \frac{1}{1 - x - x^2} \begin{bmatrix} 1 & x \\ x & 1 - x \end{bmatrix} . $$
Theo @eq:gf-fibonacci phần tử $(1, 2)$ là $\sum F_n x^n$, nên $A^n$ có phần tử $F_n$ tại $(1, 2)$ và $F_{n+1}$ tại $(1, 1)$.

## Hành trình đóng và vết

Một hành trình đóng độ dài $n$ bắt đầu và kết thúc tại cùng một đỉnh. Số hành trình đóng bắt đầu tại $i$ là $(A^n)_{ii}$, và số tất cả các hành trình đóng có đánh dấu điểm xuất phát là vết $\operatorname{tr}(A^n)$. Hàm sinh của nó chỉ phụ thuộc vào $Q$.

::: theorem thm:tfm-cycle-trace (Hành trình đóng và đạo hàm lôgarit) {lean="none: needs the log derivative of `det(I - xA)` over power series, long"}
Cho $A$ là một ma trận $m \times m$ và $Q(x) = \det(I - xA)$. Khi đó
$$ \sum_{n \ge 1} \operatorname{tr}(A^n) \, x^n = \frac{-x Q'(x)}{Q(x)} . $$ {#eq:tfm-cycle-trace}
:::

::: proof
Hàng $k$ của $I - xA$ là $\mathbf{e}_k - x \mathbf{a}_k$, trong đó $\mathbf{a}_k$ là hàng $k$ của $A$. Viết $\det(I - xA)$ theo @thm:det-formula thành tổng các tích của $m$ phần tử, mỗi hàng một phần tử, và lấy đạo hàm mỗi tích theo quy tắc tích (@prop:gf-derivative). Đạo hàm của hàng $k$ là $-\mathbf{a}_k$, nên
$$ Q'(x) = \sum_{k=1}^{m} \det B_k , $$
trong đó $B_k$ là $I - xA$ với hàng $k$ được thay bằng $-\mathbf{a}_k$. Khai triển $\det B_k$ theo hàng $k$ (@prop:cofactor-expansion): $\det B_k = -\sum_j a_{kj} C_{kj}$, trong đó $C_{kj}$ là phần bù đại số của $(k, j)$ trong $I - xA$. Phần bù đại số $C_{kj}$ là phần tử $(j, k)$ của ma trận phụ hợp, tức là $Q(x)$ nhân với phần tử $(j, k)$ của $(I - xA)^{-1}$. Vậy
$$ Q'(x) = -Q(x) \sum_{k, j} a_{kj} \bigl( (I - xA)^{-1} \bigr)_{jk} = -Q(x) \operatorname{tr} \Bigl( A \sum_{n \ge 0} A^n x^n \Bigr) = -Q(x) \sum_{n \ge 0} \operatorname{tr}(A^{n+1}) x^n . $$
Nhân với $-x/Q(x)$.
:::

Nếu các trị riêng của $A$, tính cả bội, là $\lambda_1, \dots, \lambda_m$, thì $Q(x) = (1 - \lambda_1 x) \cdots (1 - \lambda_m x)$, và @eq:tfm-cycle-trace trở thành $\sum_i \lambda_i x/(1 - \lambda_i x)$. Vậy $\operatorname{tr}(A^n) = \lambda_1^n + \dots + \lambda_m^n$. Với ma trận của các số Fibonacci, $-xQ'/Q = (x + 2x^2)/(1 - x - x^2)$, và các vết $1, 3, 4, 7, 11, \dots$ là các số Lucas $\phi^n + \psi^n$.

## Tính det(I - xA)

So sánh các hệ số của $x^k$ trong $-x Q'(x) = Q(x) \sum_{n \ge 1} \operatorname{tr}(A^n) x^n$. Với $Q(x) = \sum_k q_k x^k$, ta được
$$ q_0 = 1 , \qquad q_k = -\frac{1}{k} \sum_{j=0}^{k-1} q_j \operatorname{tr}(A^{k-j}) \quad (1 \le k \le m) , $$ {#eq:tfm-newton}
đó là các đẳng thức Newton giữa các hệ số và các vết của các lũy thừa. Đặt $M_k = \sum_{j < k} q_j A^{k-1-j}$, để $M_1 = I$ và $M_{k+1} = A M_k + q_k I$. Khi đó tổng trong @eq:tfm-newton là $\operatorname{tr}(A M_k)$. Đây là hệ thức truy hồi của Faddeev và Le Verrier, và nó cần khoảng $m$ phép nhân ma trận.

::: algorithm alg:tfm-faddeev (Đa thức det(I - xA))
1. đầu vào: một ma trận $m \times m$ $A$
2. $q_0 \leftarrow 1$, $M \leftarrow I$
3. với $k = 1, 2, \dots, m$:
4. | $M \leftarrow A M$
5. | $q_k \leftarrow -\operatorname{tr}(M)/k$
6. | $M \leftarrow M + q_k I$
7. trả về $q_0 + q_1 x + \dots + q_m x^m$
:::

Phép chia cho $k$ là chia hết, nhưng các bước ở giữa nói chung cần phân số, nên `DetIMinusXA` của `examples/D2/transfer` làm việc với kiểu `big.Rat`:

```go file=examples/D2/transfer/transfer.go region=faddeev
for k := 1; k <= m; k++ {
    AM := make([][]*big.Rat, m)
    tr := new(big.Rat)
    for i := range m {
        AM[i] = make([]*big.Rat, m)
        for j := range m {
            s := new(big.Rat)
            for l := range m {
                a := new(big.Rat).SetInt64(A[i][l])
                s.Add(s, a.Mul(a, M[l][j]))
            }
            AM[i][j] = s
        }
        tr.Add(tr, AM[i][i])
    }
    c[k] = tr.Neg(tr.Quo(tr, big.NewRat(int64(k), 1)))
    for i := range m {
        AM[i][i].Add(AM[i][i], c[k])
    }
    M = AM
}
```

Hàm này trả về đa thức của `examples/D2/poly`. Hàm `WalkGF` nhân nó với $m$ số hạng đầu của $\sum_n (A^n)_{ij} x^n$ và cắt tích tại bậc $m - 1$, cho ra tử số của @eq:tfm-cramer-entries mà không cần một định thức thứ hai. Các phép kiểm thử so chuỗi $P/Q$ với các lũy thừa của $A$ cho các ma trận ngẫu nhiên cỡ nhiều nhất 5.

::: check chk:tfm-walks
1. Tìm $\det(I - xA)$ với $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$, và hệ thức truy hồi của các phần tử của $A^n$.
2. Tìm $\sum_n (A^n)_{11} x^n$ cho cùng ma trận đó, và bốn hệ số đầu của nó.
3. Dùng @eq:tfm-newton để tìm $q_1$ và $q_2$ cho một ma trận $2 \times 2$ từ $\operatorname{tr} A$ và $\operatorname{tr}(A^2)$.
:::
