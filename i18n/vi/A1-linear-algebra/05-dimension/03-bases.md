---
title: Cơ sở
source: content/A1-linear-algebra/05-dimension/03-bases.md
source_hash: "c7d1894c"
translator: agent
reviewed_by: ""
---

Một hệ sinh với tới mọi vectơ của không gian. Một danh sách độc lập không có vectơ thừa. Một danh sách có cả hai tính chất là một cơ sở, và đó là danh sách nhỏ nhất mô tả được cả không gian.

::: definition def:basis (Cơ sở)
Một **cơ sở** của không gian vectơ $V$ là một danh sách $\mathbf{v}_1, \dots, \mathbf{v}_n$ các vectơ của $V$ vừa độc lập tuyến tính vừa sinh ra $V$.
:::

Thứ tự các vectơ không ảnh hưởng tới định nghĩa, nhưng ta vẫn giữ cơ sở ở dạng danh sách, vì tọa độ ở @sec:coordinate-vectors phụ thuộc vào thứ tự. Không gian không $\{\mathbf{0}\}$ có cơ sở là danh sách rỗng: danh sách rỗng độc lập, và bao tuyến tính của nó là $\{\mathbf{0}\}$.

::: definition def:standard-basis (Cơ sở chính tắc)
Danh sách $\mathbf{e}_1, \dots, \mathbf{e}_n$, trong đó $\mathbf{e}_i$ có thành phần bằng 1 ở vị trí $i$ và bằng 0 ở các vị trí khác, là **cơ sở chính tắc** của $\mathbb{R}^n$.
:::

::: lean def:standard-basis
:::

Các vectơ $\mathbf{e}_i$ là các cột của ma trận đơn vị $I_n$. Tổ hợp $x_1\mathbf{e}_1 + \dots + x_n\mathbf{e}_n$ là vectơ $(x_1, \dots, x_n)$, nên nó bằng $\mathbf{0}$ chỉ khi mọi $x_i$ bằng 0, và mỗi vectơ của $\mathbb{R}^n$ là một tổ hợp như vậy. Vậy danh sách này là một cơ sở. Điều tương tự đúng với $\mathbb{F}^n$, trên một trường $\mathbb{F}$ bất kỳ.

::: example ex:bases (Cơ sở của các không gian ở Chương 4)
1. Các đơn thức $1, x, \dots, x^n$ là một cơ sở của $\mathcal{P}_n$. Chúng sinh ra không gian này theo định nghĩa của $\mathcal{P}_n$, và @ex:independent-polynomials chỉ ra rằng chúng độc lập.
2. $mn$ ma trận $E_{ij}$, có phần tử bằng 1 ở vị trí $(i, j)$ và bằng 0 ở các vị trí khác, là một cơ sở của $\mathbb{R}^{m \times n}$. Một tổ hợp $\sum c_{ij}E_{ij}$ là ma trận có các phần tử $c_{ij}$.
3. Mặt phẳng $x + y + z = 0$ trong $\mathbb{R}^3$ là không gian null của $\begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$. Các nghiệm đặc biệt $(-1, 1, 0)$ và $(-1, 0, 1)$ của nó là một cơ sở của mặt phẳng.
4. Các cột $(1, 2)$ và $(3, 4)$ của một ma trận khả nghịch là một cơ sở của $\mathbb{R}^2$. Hai vectơ $(1, 0)$ và $(1, 1)$ cũng vậy. Một không gian có nhiều cơ sở.
:::

Ví dụ 3 là một trường hợp của một sự kiện tổng quát. Các nghiệm đặc biệt của $A\mathbf{x} = \mathbf{0}$ sinh ra $N(A)$, như @sec:homogeneous đã chỉ ra. Chúng cũng độc lập: nghiệm đặc biệt ứng với biến tự do $x_j$ có thành phần bằng 1 ở vị trí $j$ và bằng 0 ở vị trí của các biến tự do khác. Do đó một tổ hợp của các nghiệm đặc biệt có thành phần ở vị trí của $x_j$ đúng bằng hệ số của nghiệm đặc biệt ứng với $x_j$, và tổ hợp bằng $\mathbf{0}$ chỉ khi mọi hệ số bằng 0. Vậy các nghiệm đặc biệt là một cơ sở của $N(A)$.

Hai nửa của định nghĩa nói những điều khác nhau về các tổ hợp $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$. Tính sinh nói rằng mỗi vectơ là một tổ hợp như vậy. Tính độc lập nói rằng tổ hợp đó là duy nhất.

::: proposition prop:unique-combination (Mỗi vectơ một tổ hợp)
Danh sách $\mathbf{v}_1, \dots, \mathbf{v}_n$ là một cơ sở của $V$ khi và chỉ khi mỗi vectơ $\mathbf{x}$ của $V$ là một tổ hợp $\mathbf{x} = c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$ với đúng một bộ hệ số $c_1, \dots, c_n$.
:::

::: proof
Giả sử danh sách là một cơ sở. Mỗi $\mathbf{x}$ là một tổ hợp, vì danh sách sinh ra $V$. Nếu $\mathbf{x} = \sum c_i\mathbf{v}_i = \sum d_i\mathbf{v}_i$, thì trừ hai vế ta được $\sum (c_i - d_i)\mathbf{v}_i = \mathbf{0}$, và tính độc lập cho $c_i = d_i$ với mọi $i$. Ngược lại, nếu mỗi $\mathbf{x}$ là một tổ hợp theo đúng một cách, thì danh sách sinh ra $V$. Với $\mathbf{x} = \mathbf{0}$, cách duy nhất đó là tổ hợp tầm thường, nên danh sách độc lập.
:::

::: lean prop:unique-combination
:::

## Không gian có cơ sở hữu hạn

Không phải không gian vectơ nào cũng có một hệ sinh hữu hạn. Không gian $\mathcal{P}$ của mọi đa thức không có hệ sinh hữu hạn nào: phần ba của @ex:exchange-uses đã chỉ ra rằng không có $n$ đa thức nào sinh ra $\mathcal{P}$. Các không gian có một hệ sinh hữu hạn được đặt tên riêng.

::: definition def:finite-dimensional (Không gian hữu hạn chiều)
Không gian vectơ $V$ là **hữu hạn chiều** khi có một danh sách hữu hạn các vectơ sinh ra $V$. Trái lại, $V$ là vô hạn chiều.
:::

::: lean def:finite-dimensional
:::

Các không gian $\mathbb{R}^n$, $\mathcal{P}_n$ và $\mathbb{R}^{m \times n}$ hữu hạn chiều. Các không gian $\mathcal{P}$ và $\mathcal{F}(\mathbb{R})$ vô hạn chiều. Với $\mathcal{F}(\mathbb{R})$, giả sử có $n$ hàm sinh ra nó. Khi đó $n + 1$ đơn thức $1, x, \dots, x^n$ là các hàm độc lập nằm trong bao tuyến tính của chúng, và điều này mâu thuẫn với bổ đề trao đổi. Cuốn sách này hầu như luôn làm việc trong các không gian hữu hạn chiều. Định lý sau cho mỗi không gian như vậy một cơ sở, theo hai cách.

::: theorem thm:basis-exists (Sự tồn tại của cơ sở)
Cho $V$ là một không gian vectơ hữu hạn chiều.

1. Mỗi danh sách hữu hạn sinh ra $V$ đều chứa một cơ sở của $V$.
2. Mỗi danh sách độc lập tuyến tính các vectơ của $V$ đều bổ sung được thành một cơ sở của $V$.
:::

::: proof
Với phần 1, cho $\mathbf{w}_1, \dots, \mathbf{w}_n$ sinh ra $V$. Duyệt danh sách theo thứ tự. Giữ $\mathbf{w}_j$ khi nó không thuộc bao tuyến tính của các vectơ đã giữ trước nó, và bỏ nó khi nó thuộc. Ở mỗi bước, các vectơ đã giữ độc lập, theo @prop:add-vector. Một vectơ bị bỏ là tổ hợp của các vectơ đã giữ, nên theo @eq:span-extra các vectơ đã giữ sinh ra cùng không gian với mọi vectơ đã duyệt tới lúc đó. Cuối cùng, các vectơ đã giữ độc lập và sinh ra $V$.

Với phần 2, cho $\mathbf{u}_1, \dots, \mathbf{u}_m$ độc lập, và cho $\mathbf{w}_1, \dots, \mathbf{w}_n$ sinh ra $V$. Danh sách $\mathbf{u}_1, \dots, \mathbf{u}_m, \mathbf{w}_1, \dots, \mathbf{w}_n$ sinh ra $V$. Áp dụng cách làm của phần 1 cho danh sách này. Theo @prop:independence-criterion, không $\mathbf{u}_j$ nào thuộc bao tuyến tính của $\mathbf{u}_1, \dots, \mathbf{u}_{j-1}$, nên mọi $\mathbf{u}_j$ đều được giữ. Kết quả là một cơ sở bắt đầu bằng $\mathbf{u}_1, \dots, \mathbf{u}_m$.
:::

::: lean thm:basis-exists
:::

Bổ đề trao đổi chặn độ dài các danh sách độc lập: khi $n$ vectơ sinh ra $V$, mỗi danh sách độc lập trong $V$ có không quá $n$ vectơ. Suy ra mỗi không gian con của một không gian hữu hạn chiều cũng hữu hạn chiều. Để thấy điều này, ta bổ sung một danh sách độc lập trong không gian con $W$ bằng một vectơ của $W$ nằm ngoài bao tuyến tính của nó, chừng nào còn có vectơ như vậy. Theo @prop:add-vector, danh sách vẫn độc lập, và theo bổ đề trao đổi, quá trình dừng sau không quá $n$ bước, với một danh sách sinh ra $W$.

## Tìm cơ sở bằng phép khử

Trong $\mathbb{R}^m$, chứng minh của @thm:basis-exists trở thành một phép tính. Đặt $\mathbf{w}_1, \dots, \mathbf{w}_n$ làm các cột của một ma trận $A$. Khi đó bao tuyến tính của các $\mathbf{w}_j$ là không gian cột $C(A)$, và câu hỏi “$\mathbf{w}_j$ có thuộc bao tuyến tính của các cột đứng trước nó không?” có câu trả lời nằm trong dạng bậc thang của $A$.

::: algorithm alg:pivot-columns-basis (Cơ sở của không gian cột)
1. rút gọn $A$ về dạng bậc thang rút gọn $R$
2. gọi $j_1 < \dots < j_r$ là các cột trụ của $R$
3. trả về các cột $j_1, \dots, j_r$ của $A$
:::

Thuật toán trả về các cột của $A$, không phải của $R$. Các phép biến đổi hàng làm thay đổi không gian cột, nhưng không làm thay đổi không gian null, theo @thm:row-operations-preserve. Một vectơ $\mathbf{c}$ thuộc $N(A) = N(R)$ là một phụ thuộc giữa các cột của $A$ và cũng là một phụ thuộc giữa các cột của $R$, với cùng các hệ số. Vậy các phụ thuộc giữa các cột của $A$ chính là các phụ thuộc giữa các cột của $R$. Trong $R$, các cột trụ là các vectơ chính tắc khác nhau, nên chúng độc lập, và mỗi cột còn lại là tổ hợp của các cột trụ nằm bên trái nó. Điều tương tự đúng với các cột của $A$, nên các cột trụ của $A$ là một cơ sở của $C(A)$. Đây chính là cách làm ở phần 1 của chứng minh, với mọi bước được thực hiện bằng một lần khử.

Với ma trận của @ex:four-columns-independence, các cột trụ là cột 1 và cột 3. Vậy $(1, 2, 1)$ và $(0, 1, 2)$ là một cơ sở của không gian cột, một mặt phẳng trong $\mathbb{R}^3$. Hàm Go `PivotColumns` dùng hàm `RREF` của @sec:row-reduction để tìm các phần tử trụ rồi chép các cột tương ứng của $A$.

```go file=examples/A1/rref/basis.go region=pivotcols
_, pivots := RREF(a, tol) // only the places of the pivots are needed
basis := make([][]float64, len(pivots))
for k, j := range pivots {
    col := make([]float64, len(a))
    for i := range a {
        col[i] = a[i][j] // column j of a itself, not of rref(a)
    }
    basis[k] = col
}
return pivots, basis
```

Phần 2 của định lý cũng trở thành một phép tính theo cách tương tự. Đặt các vectơ độc lập lên trước, cơ sở chính tắc ở sau, rồi giữ lại các cột trụ.

::: algorithm alg:extend-basis (Bổ sung thành cơ sở)
1. gọi $A$ là ma trận cỡ $m \times (k + m)$ có các cột $\mathbf{u}_1, \dots, \mathbf{u}_k, \mathbf{e}_1, \dots, \mathbf{e}_m$
2. trả về các cột trụ của $A$, tìm bằng @alg:pivot-columns-basis
:::

Các cột của $A$ sinh ra $\mathbb{R}^m$, vì riêng các $\mathbf{e}_i$ đã sinh ra không gian này, nên các cột trụ là một cơ sở của $\mathbb{R}^m$. Các $\mathbf{u}_j$ độc lập, nên không vectơ nào trong chúng là tổ hợp của các cột bên trái nó, và vectơ nào trong chúng cũng là một cột trụ.

```go file=examples/A1/rref/basis.go region=extend
k := len(vs)
a := make(Matrix, m) // the columns v_1, ..., v_k, e_1, ..., e_m
for i := 0; i < m; i++ {
    a[i] = make([]float64, k+m)
    for j, v := range vs {
        a[i][j] = v[i]
    }
    a[i][k+i] = 1
}
_, basis := PivotColumns(a, tol)
return basis
```

::: example ex:extend-run (Bổ sung hai vectơ của $\mathbb{R}^3$)
Bổ sung $\mathbf{u}_1 = (1, 1, 0)$ và $\mathbf{u}_2 = (0, 1, 1)$ thành một cơ sở của $\mathbb{R}^3$. Phép khử trên ma trận có các cột $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_1, \mathbf{e}_2, \mathbf{e}_3$ cho
$$ \begin{bmatrix} 1 & 0 & 1 & 0 & 0 \\ 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 & 1 \end{bmatrix} \longrightarrow \begin{bmatrix} 1 & 0 & 0 & 1 & -1 \\ 0 & 1 & 0 & 0 & 1 \\ 0 & 0 & 1 & -1 & 1 \end{bmatrix} . $$
Các cột trụ là cột 1, 2 và 3, nên cơ sở là $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_1$. Phép trao đổi ở @ex:exchange-run lại cho $\mathbf{u}_1, \mathbf{u}_2, \mathbf{e}_3$. Cả hai đều là cơ sở của $\mathbb{R}^3$ bổ sung từ $\mathbf{u}_1, \mathbf{u}_2$.
:::

Thư viện Lean của cuốn sách định nghĩa cơ sở đúng như trong bài, là một danh sách độc lập `v : Fin n → V` sinh ra không gian, và chỉ ra rằng mỗi danh sách như vậy cho một `Basis` của Mathlib. Thư viện chứng minh @prop:unique-combination cho các danh sách này. Nó chứng minh @thm:basis-exists cho các tập vectơ trong một không gian vectơ bất kỳ, qua Mathlib: mỗi tập sinh chứa một tập sinh độc lập, và mỗi tập độc lập nằm trong một tập sinh độc lập.

::: lean def:basis
:::

::: check chk:bases
1. $(1, 2)$, $(2, 4)$ có là một cơ sở của $\mathbb{R}^2$ không? Còn $(1, 2)$, $(2, 1)$, $(1, 1)$ thì sao?
2. Tìm một cơ sở của mặt phẳng $x - 2y + z = 0$ trong $\mathbb{R}^3$.
3. Không gian của mọi dãy số thực $(a_1, a_2, \dots)$ có hữu hạn chiều không?
:::
