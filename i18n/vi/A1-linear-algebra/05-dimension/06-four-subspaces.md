---
title: Bốn không gian con cơ bản
source: content/A1-linear-algebra/05-dimension/06-four-subspaces.md
source_hash: "eff1bc55"
translator: agent
reviewed_by: ""
---

Chương 4 gắn với mỗi ma trận $A$ cỡ $m \times n$ hai không gian con: không gian cột $C(A)$ trong $\mathbb{R}^m$ và không gian null $N(A)$ trong $\mathbb{R}^n$. Ma trận chuyển vị $A^{\mathsf T}$ là một ma trận cỡ $n \times m$, và nó cũng có hai không gian con như vậy. Gộp lại, ta có bốn không gian con của một ma trận, hai không gian trong $\mathbb{R}^n$ và hai không gian trong $\mathbb{R}^m$. Mục này tìm một cơ sở và số chiều của từng không gian, chỉ bằng một lần khử.

::: definition def:row-space (Không gian hàng)
Với một ma trận $A$ cỡ $m \times n$, bao tuyến tính của các hàng của nó được gọi là **không gian hàng** của ma trận đó, một không gian con của $\mathbb{R}^n$. Đó là không gian cột $C(A^{\mathsf T})$ của ma trận chuyển vị.
:::

::: lean def:row-space
:::

::: definition def:left-null-space (Không gian null trái)
Với một ma trận $A$ cỡ $m \times n$, không gian null $N(A^{\mathsf T})$ của ma trận chuyển vị được gọi là **không gian null trái** của ma trận đó, một không gian con của $\mathbb{R}^m$. Nó gồm các vectơ $\mathbf{y}$ với $A^{\mathsf T}\mathbf{y} = \mathbf{0}$, nghĩa là với $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$.
:::

::: lean def:left-null-space
:::

Chữ “trái” đến từ dạng thứ hai: $\mathbf{y}^{\mathsf T}$ nhân với $A$ từ bên trái. Các thành phần của $\mathbf{y}^{\mathsf T}A$ là $\mathbf{y} \cdot \mathbf{a}_j$ với các cột $\mathbf{a}_j$, nên $\mathbf{y}$ thuộc $N(A^{\mathsf T})$ khi và chỉ khi nó trực giao với mọi cột của $A$. Mặt khác, $\mathbf{y}^{\mathsf T}A$ là tổ hợp của các hàng của $A$ với các hệ số $y_1, \dots, y_m$. Vậy một $\mathbf{y}$ khác không trong không gian null trái là một phụ thuộc giữa các hàng của $A$.

## Cơ sở từ dạng rút gọn

Cho $R = \operatorname{rref}(A)$ có hạng $r$. @sec:bases đã cho hai trong bốn cơ sở: $r$ cột trụ của $A$ là một cơ sở của $C(A)$, và $n - r$ nghiệm đặc biệt là một cơ sở của $N(A)$. Không gian hàng có một cơ sở nằm ngay trong $R$.

Các phép biến đổi hàng không làm thay đổi không gian hàng. Mỗi phép biến đổi hàng thay các hàng bằng các tổ hợp của các hàng cũ, nên không gian hàng mới nằm trong không gian hàng cũ. Mỗi phép biến đổi hàng có thể được hoàn tác bằng một phép biến đổi hàng, nên không gian hàng cũ cũng nằm trong không gian hàng mới. Vậy $A$ và $R$ có cùng không gian hàng. Các hàng khác không của $R$, gồm $r$ hàng, sinh ra không gian đó. Chúng cũng độc lập. Hàng $i$ có phần tử bằng 1 ở cột trụ $p_i$, nơi các hàng khác có phần tử 0, nên một tổ hợp của các hàng có thành phần ở vị trí $p_i$ đúng bằng hệ số $c_i$. Vậy các hàng khác không của $R$ là một cơ sở của $C(A^{\mathsf T})$.

::: theorem thm:row-rank-column-rank (Hạng hàng bằng hạng cột)
Với mọi ma trận $A$, không gian hàng và không gian cột có cùng số chiều, bằng hạng của $A$:
$$ \dim C(A^{\mathsf T}) = \dim C(A) = \operatorname{rank} A . $$
:::

::: proof
Các hàng khác không của $R$ là một cơ sở của không gian hàng, và có $r$ hàng như vậy, mỗi hàng ứng với một phần tử trụ. Các cột trụ của $A$ là một cơ sở của không gian cột, và cũng có $r$ cột như vậy. Vậy cả hai số chiều đều bằng $r = \operatorname{rank} A$.
:::

Định lý nói rằng $\operatorname{rank} A^{\mathsf T} = \operatorname{rank} A$, vì hạng của $A^{\mathsf T}$ là số chiều của không gian cột $C(A^{\mathsf T})$ của nó. Điều này không thấy được từ định nghĩa hạng là số phần tử trụ. Một ma trận cỡ $3 \times 5$ có hạng 3 thì có 3 hàng độc lập, mỗi hàng dài 5, và định lý nói rằng có 3 trong 5 cột của nó, là các vectơ của $\mathbb{R}^3$, cũng độc lập.

Không gian null trái nhận được từ cùng lần khử đó nếu ta ghi lại các phép biến đổi hàng. Rút gọn ma trận khối $[\,A \mid I\,]$ về $[\,R \mid E\,]$. Các phép biến đổi hàng tác động lên $I$ như tác động lên $A$, nên $E$ là tích các ma trận sơ cấp của chúng, theo @prop:row-operation-product, và $EA = R$. Vì $m - r$ hàng cuối của $R$ bằng không, nên $m - r$ hàng cuối $\mathbf{y}^{\mathsf T}$ của $E$ thỏa mãn $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$. Chúng độc lập, vì $E$ khả nghịch. Áp dụng @eq:dim-column-null cho ma trận $A^{\mathsf T}$ cỡ $n \times m$, có hạng $r$ theo định lý:
$$ \dim N(A^{\mathsf T}) = m - r . $$
Vậy $m - r$ hàng cuối của $E$ là $m - r$ vectơ độc lập trong một không gian có số chiều $m - r$, và theo @cor:n-vectors-basis chúng là một cơ sở của $N(A^{\mathsf T})$.

## Bốn số chiều

Với một ma trận cỡ $m \times n$ có hạng $r$, bốn không gian con và số chiều của chúng là

| không gian con | nằm trong | số chiều | cơ sở từ phép khử |
|:--|:--|:--|:--|
| không gian hàng $C(A^{\mathsf T})$ | $\mathbb{R}^n$ | $r$ | các hàng khác không của $R$ |
| không gian null $N(A)$ | $\mathbb{R}^n$ | $n - r$ | các nghiệm đặc biệt |
| không gian cột $C(A)$ | $\mathbb{R}^m$ | $r$ | các cột trụ của $A$ |
| không gian null trái $N(A^{\mathsf T})$ | $\mathbb{R}^m$ | $m - r$ | $m - r$ hàng cuối của $E$ |

Hai không gian con trong $\mathbb{R}^n$ có tổng số chiều bằng $n$, và hai không gian con trong $\mathbb{R}^m$ có tổng số chiều bằng $m$. Còn hơn thế nữa. Một vectơ $\mathbf{x}$ của $N(A)$ thỏa mãn $A\mathbf{x} = \mathbf{0}$, nên tích vô hướng của nó với mỗi hàng của $A$ bằng 0, và do đó với mỗi vectơ của không gian hàng. Tương tự, mỗi vectơ của $N(A^{\mathsf T})$ trực giao với mỗi vectơ của $C(A)$. @fig:four-subspaces vẽ bốn không gian con theo cách mà Gilbert Strang đã làm cho phổ biến [@strang1993]. Chương 10 chứng minh rằng mỗi cặp là một cặp phần bù trực giao.

::: figure fig:four-subspaces {fig=a1-four-subspaces width=0.95}
Bốn không gian con cơ bản của một ma trận $A$ cỡ $m \times n$ có hạng $r$. Bên trái, trong $\mathbb{R}^n$, không gian hàng (số chiều $r$) và không gian null (số chiều $n - r$) gặp nhau theo góc vuông. Bên phải, trong $\mathbb{R}^m$, là không gian cột (số chiều $r$) và không gian null trái (số chiều $m - r$). Ma trận $A$ đưa $\mathbb{R}^n$ vào $C(A)$ và đưa $N(A)$ về $\mathbf{0}$; ma trận $A^{\mathsf T}$ đưa $\mathbb{R}^m$ vào $C(A^{\mathsf T})$ và đưa $N(A^{\mathsf T})$ về $\mathbf{0}$.
:::

::: example ex:four-subspaces (Ma trận của Chương 2)
Với ma trận $A$ cỡ $3 \times 4$ của @eq:free-example, phép khử trên $[\,A \mid I\,]$ cho
$$ \left[\begin{array}{cccc|ccc} 1 & 3 & 0 & 2 & 1 & 0 & 0 \\ 2 & 6 & 1 & 7 & 0 & 1 & 0 \\ 1 & 3 & 2 & 8 & 0 & 0 & 1 \end{array}\right] \longrightarrow \left[\begin{array}{cccc|ccc} 1 & 3 & 0 & 2 & 0 & 2/3 & -1/3 \\ 0 & 0 & 1 & 3 & 0 & -1/3 & 2/3 \\ 0 & 0 & 0 & 0 & 1 & -2/3 & 1/3 \end{array}\right] . $$
Hạng là $r = 2$, với $m = 3$ và $n = 4$.

1. Không gian hàng: $(1, 3, 0, 2)$ và $(0, 0, 1, 3)$, số chiều 2, trong $\mathbb{R}^4$.
2. Không gian null: các nghiệm đặc biệt $(-3, 1, 0, 0)$ và $(-2, 0, -3, 1)$, số chiều 2, trong $\mathbb{R}^4$.
3. Không gian cột: các cột trụ $(1, 2, 1)$ và $(0, 1, 2)$, số chiều 2, trong $\mathbb{R}^3$.
4. Không gian null trái: hàng cuối $(1, -2/3, 1/3)$ của $E$, hoặc bội $(3, -2, 1)$ của nó, số chiều 1, trong $\mathbb{R}^3$.

Không gian null trái khớp với @sec:column-and-null-space, nơi ta đã thấy $\mathbf{b}$ thuộc $C(A)$ khi và chỉ khi $3b_1 - 2b_2 + b_3 = 0$. Điều kiện đó nói rằng $\mathbf{y} \cdot \mathbf{b} = 0$ với $\mathbf{y} = (3, -2, 1)$. Và $3(\text{hàng } 1) - 2(\text{hàng } 2) + (\text{hàng } 3) = \mathbf{0}$ là phụ thuộc giữa các hàng. Mỗi nghiệm đặc biệt trực giao với cả hai hàng của $R$: chẳng hạn $(-2, 0, -3, 1) \cdot (0, 0, 1, 3) = -3 + 3 = 0$.
:::

@fig:row-column-rank vẽ trường hợp nhỏ nhất mà cả bốn không gian con đều khác không, một ma trận cỡ $2 \times 2$ có hạng 1. Mỗi không gian trong bốn không gian con là một đường thẳng trong $\mathbb{R}^2$.

::: figure fig:row-column-rank {fig=a1-row-column-rank width=0.95}
Bốn không gian con của $A = \begin{bmatrix} 1 & 2 \\ 3 & 6 \end{bmatrix}$, có hạng 1. (a) Trong mặt phẳng đầu vào, không gian hàng là đường thẳng qua $(1, 2)$ và không gian null là đường thẳng qua $(-2, 1)$. (b) Trong mặt phẳng đầu ra, không gian cột là đường thẳng qua $(1, 3)$ và không gian null trái là đường thẳng qua $(-3, 1)$. Mỗi không gian con có số chiều 1, đúng như định lý hạng hàng bằng hạng cột khẳng định.
:::

Hàm Go `FourSubspaces` rút gọn $[\,A \mid I\,]$ một lần bằng hàm `RREF` của @sec:row-reduction và đọc bốn cơ sở từ kết quả. Hàm dùng `PivotColumns` cho không gian cột và hàm `SpecialSolutions` của Chương 2 cho không gian null.

::: algorithm alg:four-subspaces (Bốn không gian con)
1. rút gọn $[\,A \mid I\,]$ về $[\,R \mid E\,]$, và gọi $r$ là số phần tử trụ trong $n$ cột đầu
2. không gian cột: các cột trụ của $A$
3. không gian hàng: $r$ hàng đầu của $R$
4. không gian null: các nghiệm đặc biệt của $R\mathbf{x} = \mathbf{0}$
5. không gian null trái: $m - r$ hàng cuối của $E$
:::

```go file=examples/A1/rref/subspaces.go region=four
aug := make(Matrix, m) // the m by (n+m) matrix [a | I]
for i := range a {
    aug[i] = make([]float64, n+m)
    copy(aug[i], a[i])
    aug[i][n+i] = 1
}
r, all := RREF(aug, tol)
var s Subspaces
var pivots []int // the pivot columns of a itself
for _, p := range all {
    if p < n {
        pivots = append(pivots, p)
    }
}
rk := len(pivots)
_, s.Column = PivotColumns(a, tol) // pivot columns of a
for i := 0; i < rk; i++ {
    s.Row = append(s.Row, append([]float64(nil), r[i][:n]...)) // nonzero rows of R
}
rA := make(Matrix, m) // the left block R = rref(a)
for i := range a {
    rA[i] = r[i][:n]
}
s.Null = SpecialSolutions(rA, pivots)
for i := rk; i < m; i++ {
    s.LeftNull = append(s.LeftNull, append([]float64(nil), r[i][n:]...)) // last m-r rows of E
}
return s
```

Phép rút gọn $[\,A \mid I\,]$ tiếp tục sang cả phần sau $n$ cột đầu, nên nó có thể khử thêm một số phần tử trong khối $E$. Các phép biến đổi hàng thêm này tác động lên cả hàng, nên chúng giữ nguyên $EA = R$, và khối bên trái vẫn là $\operatorname{rref}(A)$ theo @thm:rref-unique. Phép thử của gói chạy trên ma trận của @ex:four-subspaces. Nó kiểm tra bốn số chiều, các cơ sở của không gian hàng và không gian null, và đẳng thức $\mathbf{y}^{\mathsf T}A = \mathbf{0}^{\mathsf T}$ cho không gian null trái.

Thư viện Lean của cuốn sách định nghĩa không gian hàng là bao tuyến tính của các hàng và không gian null trái là $N(A^{\mathsf T})$. Thư viện chứng minh @thm:row-rank-column-rank bằng `Matrix.rank_transpose` của Mathlib, và chứng minh bốn số chiều $r$, $n - r$, $r$, $m - r$ trong bảng bằng một phát biểu duy nhất.

::: lean thm:row-rank-column-rank
:::

::: check chk:four-subspaces
1. Một ma trận cỡ $5 \times 7$ có hạng 3. Bốn không gian con của nó có số chiều bằng bao nhiêu?
2. Tìm một cơ sở cho từng không gian trong bốn không gian con của $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$.
3. Một ma trận cỡ $3 \times 3$ có thể có không gian hàng và không gian null cùng là đường thẳng không?
:::
