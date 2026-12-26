---
title: Không gian cột và không gian null
source: content/A1-linear-algebra/04-spaces/05-column-and-null-space.md
source_hash: "da78b210"
translator: agent
reviewed_by: ""
---

Mỗi ma trận mang theo hai không gian con. Một không gian nằm trong không gian của các vế phải $\mathbf{b}$ và cho biết hệ $A\mathbf{x} = \mathbf{b}$ nào có nghiệm. Không gian kia nằm trong không gian của các ẩn $\mathbf{x}$ và cho biết hệ có bao nhiêu nghiệm. Chương 2 đã gặp cả hai mà chưa đặt tên. Mục này đặt tên cho chúng và tính chúng bằng phép khử.

::: definition def:column-space (Không gian cột)
Cho $A$ là ma trận cỡ $m \times n$ với các cột $\mathbf{a}_1, \dots, \mathbf{a}_n$. **Không gian cột** của $A$ là bao tuyến tính của các cột của nó,
$$ C(A) = \operatorname{span}(\mathbf{a}_1, \dots, \mathbf{a}_n), $$
một tập con của $\mathbb{R}^m$.
:::

::: lean def:column-space
:::

::: definition def:null-space (Không gian null)
Cho $A$ là ma trận cỡ $m \times n$. **Không gian null** của $A$ là tập nghiệm của $A\mathbf{x} = \mathbf{0}$,
$$ N(A) = \{\, \mathbf{x} \in \mathbb{R}^n : A\mathbf{x} = \mathbf{0} \,\}, $$
một tập con của $\mathbb{R}^n$.
:::

::: lean def:null-space
:::

Theo @eq:matrix-vector, $A\mathbf{x} = x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n$ là tổ hợp tuyến tính của các cột với hệ số là các thành phần của $\mathbf{x}$. Khi $\mathbf{x}$ chạy khắp $\mathbb{R}^n$, các hệ số chạy khắp mọi danh sách $n$ số, nên
$$ C(A) = \{\, A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n \,\}. $$ {#eq:column-space-image}
Nói cách khác, không gian cột là tập mọi đầu ra của $A$. Hệ $A\mathbf{x} = \mathbf{b}$ có nghiệm đúng khi $\mathbf{b}$ là một trong các đầu ra đó:
$$ A\mathbf{x} = \mathbf{b} \text{ có nghiệm} \iff \mathbf{b} \in C(A). $$ {#eq:solvable-column-space}

::: theorem thm:null-space-subspace (Hai không gian con của một ma trận)
Cho $A$ là ma trận cỡ $m \times n$. Không gian null $N(A)$ là một không gian con của $\mathbb{R}^n$, và không gian cột $C(A) = \{A\mathbf{x} : \mathbf{x} \in \mathbb{R}^n\}$ là một không gian con của $\mathbb{R}^m$.
:::

::: proof
Không gian null chứa $\mathbf{0}$, vì $A\mathbf{0} = \mathbf{0}$, và nó đóng với phép cộng và phép nhân vô hướng theo @prop:homogeneous-closed. Vậy nó là không gian con theo @thm:subspace-test. Không gian cột là một bao tuyến tính, nên nó là không gian con theo @thm:span-smallest. Cũng có thể kiểm tra trực tiếp: $\mathbf{0} = A\mathbf{0}$ thuộc nó, và $A\mathbf{x} + A\mathbf{y} = A(\mathbf{x} + \mathbf{y})$, $c(A\mathbf{x}) = A(c\mathbf{x})$ theo @prop:mulvec-linear.
:::

Hai không gian con trả lời hai câu hỏi về một hệ. Theo @eq:solvable-column-space, $C(A)$ cho biết những vế phải $\mathbf{b}$ nào cho hệ có nghiệm. Theo @thm:solution-structure, nếu $\mathbf{x}_p$ là một nghiệm của $A\mathbf{x} = \mathbf{b}$ thì mọi nghiệm đều có dạng $\mathbf{x}_p + \mathbf{x}_h$ với $\mathbf{x}_h$ thuộc $N(A)$. Vậy $N(A)$ đo mức độ không duy nhất của nghiệm: nghiệm là duy nhất đúng khi $N(A) = \{\mathbf{0}\}$.

## Tính hai không gian con

Phép khử tìm được cả hai không gian con cùng một lúc. Lấy lại ma trận $A$ của @eq:free-example,
$$ A = \begin{bmatrix} 1 & 3 & 0 & 2 \\ 2 & 6 & 1 & 7 \\ 1 & 3 & 2 & 8 \end{bmatrix}. $$

::: example ex:four-columns (Hai không gian con của một ma trận cỡ 3 × 4)
Không gian null là một không gian con của $\mathbb{R}^4$. @sec:row-reduction đã tìm ra các nghiệm đặc biệt $\mathbf{s}_1 = (-3, 1, 0, 0)$ và $\mathbf{s}_2 = (-2, 0, -3, 1)$, và theo @thm:rank-nullity, mỗi nghiệm của $A\mathbf{x} = \mathbf{0}$ là một tổ hợp của chúng. Vậy
$$ N(A) = \operatorname{span}(\mathbf{s}_1, \mathbf{s}_2). $$
Không gian cột là một không gian con của $\mathbb{R}^3$. @sec:homogeneous đã đọc các nghiệm đặc biệt thành $\mathbf{a}_2 = 3\mathbf{a}_1$ và $\mathbf{a}_4 = 2\mathbf{a}_1 + 3\mathbf{a}_3$. Dùng @eq:span-extra hai lần, ta có thể bỏ $\mathbf{a}_2$ và $\mathbf{a}_4$ khỏi danh sách:
$$ C(A) = \operatorname{span}(\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3, \mathbf{a}_4) = \operatorname{span}(\mathbf{a}_1, \mathbf{a}_3), \qquad \mathbf{a}_1 = (1, 2, 1), \ \mathbf{a}_3 = (0, 1, 2). $$
Để tìm phương trình của mặt phẳng này, ta rút gọn hàng $[A \mid \mathbf{b}]$ với $\mathbf{b} = (b_1, b_2, b_3)$ tổng quát. Các bước $R_2 \to R_2 - 2R_1$, $R_3 \to R_3 - R_1$ và $R_3 \to R_3 - 2R_2$ cho
$$ \left[\begin{array}{rrrr|c} 1 & 3 & 0 & 2 & b_1 \\ 0 & 0 & 1 & 3 & b_2 - 2b_1 \\ 0 & 0 & 0 & 0 & 3b_1 - 2b_2 + b_3 \end{array}\right]. $$
Hàng cuối là $0 = 3b_1 - 2b_2 + b_3$. Vậy $\mathbf{b}$ thuộc $C(A)$ đúng khi $3b_1 - 2b_2 + b_3 = 0$. Vectơ $(1, 4, 5)$ thỏa mãn, vì $3 - 8 + 5 = 0$, còn $(1, 4, 6)$ thì không, vì $3 - 8 + 6 = 1$. Đây chính là hai vế phải ở @sec:general-solution.
:::

Ví dụ trên cho hai cách mô tả mỗi không gian con. Không gian null là tập nghiệm của các phương trình, và các nghiệm đặc biệt sinh ra nó. Không gian cột là một bao tuyến tính, và các hàng không của $[A \mid \mathbf{b}]$ sau khi khử cho các phương trình của nó. Chương 5 chỉ ra rằng các nghiệm đặc biệt và các cột trụ là những hệ sinh ngắn nhất có thể. Để biết một $\mathbf{b}$ cho trước có thuộc $C(A)$ hay không, ta không cần mang một $\mathbf{b}$ tổng quát qua phép khử.

::: algorithm alg:column-space-test (Kiểm tra thuộc không gian cột)
1. lập ma trận mở rộng $[A \mid \mathbf{b}]$ có $n + 1$ cột
2. tính $R = \operatorname{rref}([A \mid \mathbf{b}])$ và các cột trụ $p_1, \dots, p_r$ của nó bằng @alg:gauss-jordan
3. nếu cột $n + 1$ là cột trụ
4. | trả về “$\mathbf{b}$ không thuộc $C(A)$”
5. đặt $\mathbf{x} = \mathbf{0}$ trong $\mathbb{R}^n$
6. với $i = 1, \dots, r$, đặt $x_{p_i} = r_{i, n+1}$
7. trả về “$\mathbf{b}$ thuộc $C(A)$” và $\mathbf{x}$
:::

Phần tử trụ ở cột cuối là một hàng $0 = 1$, như trong @cor:consistency. Nếu không, các bước 5 và 6 cho nghiệm có mọi biến tự do bằng 0, và $A\mathbf{x} = \mathbf{b}$ viết $\mathbf{b}$ thành tổ hợp của các cột với hệ số $x_1, \dots, x_n$. Hàm Go `InColumnSpace` làm đúng như vậy với hàm `RREF` của @sec:row-reduction. Một ngưỡng sai số quyết định những phần tử nào được coi là 0, như ở Chương 2. Phần kiểm thử của hàm chạy ma trận của @ex:four-columns với cả hai vế phải.

```go file=examples/A1/rref/colspace.go region=member
aug := make(Matrix, m) // the m by (n+1) matrix [a | b]
for i := range a {
    aug[i] = append(append([]float64(nil), a[i]...), b[i])
}
r, pivots := RREF(aug, tol)
if len(pivots) > 0 && pivots[len(pivots)-1] == n {
    return false, nil // a pivot in the last column: 0 = 1
}
x := make([]float64, n) // free variables 0
for i, p := range pivots {
    x[p] = r[i][n] // row i reads x_p + (free terms) = r[i][n]
}
return true, x
```

@fig:column-space vẽ một không gian cột là một mặt phẳng trong $\mathbb{R}^3$. Ma trận có hai cột $\mathbf{a}_1 = (1, 1, 0)$ và $\mathbf{a}_2 = (0, 1, 1)$, và mặt phẳng do chúng sinh ra là $x - y + z = 0$. Vectơ $\mathbf{b} = (1, 2, 1)$ bằng $\mathbf{a}_1 + \mathbf{a}_2$, nên $A\mathbf{x} = \mathbf{b}$ có nghiệm $\mathbf{x} = (1, 1)$. Vectơ $\mathbf{c} = (1, 0, 0)$ cho $1 - 0 + 0 = 1$, nên nó nằm ngoài mặt phẳng và $A\mathbf{x} = \mathbf{c}$ vô nghiệm. Chương 11 tìm $\mathbf{x}$ cho kết quả gần nhất.

::: figure fig:column-space {fig=a1-column-space width=0.7}
Không gian cột của $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{bmatrix}$ là mặt phẳng $x - y + z = 0$ do các cột của nó sinh ra. Điểm $\mathbf{b} = \mathbf{a}_1 + \mathbf{a}_2$ nằm trên mặt phẳng này. Điểm $\mathbf{c}$, chấm rỗng, nằm phía trên, và đoạn nét đứt nối $\mathbf{c}$ với điểm gần nó nhất của mặt phẳng.
:::

## Không gian null và các hàng

Không gian null có một hình ảnh riêng. Thành phần thứ $i$ của $A\mathbf{x}$ là tích vô hướng của hàng $i$ của $A$ với $\mathbf{x}$. Vậy $A\mathbf{x} = \mathbf{0}$ nói rằng $\mathbf{x}$ trực giao (@def:orthogonal) với mọi hàng của $A$:
$$ N(A) = \{\, \mathbf{x} \in \mathbb{R}^n : \mathbf{x} \text{ trực giao với mọi hàng của } A \,\}. $$
Với ma trận $A = \begin{bmatrix} 1 & 2 & -1 \end{bmatrix}$ cỡ $1 \times 3$, không gian null là mặt phẳng $x + 2y - z = 0$ của @fig:null-plane, và hàng $\mathbf{r} = (1, 2, -1)$ là một vectơ pháp tuyến của mặt phẳng đó. @fig:null-space-plane vẽ mặt phẳng với vectơ hàng dựng đứng trên nó.

::: figure fig:null-space-plane {fig=a1-null-space-plane width=0.6}
Không gian null của $A = \begin{bmatrix} 1 & 2 & -1 \end{bmatrix}$ là mặt phẳng qua gốc tọa độ trực giao với hàng $\mathbf{r} = (1, 2, -1)$. Các nghiệm đặc biệt $\mathbf{s}_1 = (-2, 1, 0)$ và $\mathbf{s}_2 = (1, 0, 1)$ sinh ra nó.
:::

::: example ex:rank-one-spaces (Một ma trận hạng một)
Cho $A = \begin{bmatrix} 1 & 2 & -1 \\ 2 & 4 & -2 \end{bmatrix}$. Hàng thứ hai gấp đôi hàng thứ nhất, nên một vectơ trực giao với hàng thứ nhất thì cũng trực giao với hàng thứ hai, và $N(A)$ chính là mặt phẳng $x + 2y - z = 0$ như trên. Các cột $(1, 2)$, $(2, 4)$ và $(-1, -2)$ đều là bội của $(1, 2)$, nên $C(A)$ là đường thẳng qua $(1, 2)$ trong $\mathbb{R}^2$. Không gian null là một mặt phẳng trong $\mathbb{R}^3$, còn không gian cột là một đường thẳng trong $\mathbb{R}^2$. Hai không gian con nằm trong hai không gian khác nhau, và ở đây chúng có kích thước khác nhau.
:::

::: pitfall pit:row-ops-column-space
Các phép biến đổi hàng không làm thay đổi không gian null, nhưng làm thay đổi không gian cột. Theo @thm:row-operations-preserve, $A$ và $\operatorname{rref}(A)$ có cùng nghiệm của $A\mathbf{x} = \mathbf{0}$, nên $N(A) = N(\operatorname{rref}(A))$. Nói chung các không gian cột thì khác nhau. Với $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$, ma trận của @fig:singular-collapse, bước $R_2 \to R_2 - 2R_1$ cho $R = \begin{bmatrix} 1 & 2 \\ 0 & 0 \end{bmatrix}$. Ở đây $C(A)$ là đường thẳng qua $(1, 2)$, còn $C(R)$ là đường thẳng qua $(1, 0)$. Các cột trụ của $R$ cho biết những cột nào của $A$ sinh ra $C(A)$, nhưng nói chung các cột của $R$ không thuộc $C(A)$.
:::

Thư viện Lean của cuốn sách định nghĩa $C(A)$ là bao tuyến tính theo Mathlib của các cột của `A`, và $N(A)$ là tập các `x` có `A *ᵥ x = 0`. Thư viện chứng minh @eq:column-space-image và @eq:solvable-column-space dưới dạng các định lý không gắn nhãn, cùng định lý gắn kèm dưới đây.

::: lean thm:null-space-subspace
:::

::: check chk:column-null
1. Tìm $N(A)$ và $C(A)$ với $A = \begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$. Vẽ cả hai trong mặt phẳng.
2. Với một ma trận khả nghịch $A$ cỡ $n \times n$, $N(A)$ và $C(A)$ là gì?
3. $(2, 3, 4)$ có thuộc không gian cột của ma trận trong @fig:column-space không? Hãy dùng phương trình của mặt phẳng.
:::
