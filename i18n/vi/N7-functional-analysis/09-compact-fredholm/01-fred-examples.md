---
title: Phương trình Fredholm
source: content/N7-functional-analysis/09-compact-fredholm/01-fred-examples.md
source_hash: "35628ce2"
translator: agent
reviewed_by: ""
---

Mục này giải phương trình ở phần mở đầu với mỗi $\lambda$, rồi giải mỗi phương trình có nhân là một tổng hữu hạn các tích. Các đáp án đã cho thấy khuôn mẫu của cả chương. Mục 8.3 của N3 chỉ giải phương trình này với $|\lambda|$ nhỏ, và hứa hẹn lý thuyết Fredholm cho các giá trị khác. Mục 9.5 thực hiện lời hứa đó với mỗi nhân liên tục.

## Nhân xy

Cho $A$ là toán tử với nhân $x y$, trên $C[0, 1]$ hoặc trên $L^2[0, 1]$:
$$ (A f)(x) = x \int_0^1 y \, f(y) \, dy . $$
Ảnh của nó là đường thẳng gồm các bội của $x$. Ta giải $f - \lambda A f = g$ với một $g$ cho trước. Đặt $c = \int_0^1 y f(y) \, dy$. Khi đó mỗi nghiệm có dạng $f = g + \lambda c x$. Nhân đẳng thức này với $y$ rồi lấy tích phân. Vì $\int_0^1 y^2 \, dy = \frac13$,
$$ c = \int_0^1 y \, g(y) \, dy + \frac{\lambda c}{3} , \qquad \text{nên} \qquad \Big( 1 - \frac{\lambda}{3} \Big) c = \int_0^1 y \, g(y) \, dy . $$
Ngược lại, mỗi $c$ thỏa phương trình vô hướng này cho nghiệm $f = g + \lambda c x$. Có hai trường hợp.

1. Nếu $\lambda \ne 3$, thì $c$ duy nhất, và phương trình có đúng một nghiệm với mỗi $g$. Với $g = 1$ ta có $\int_0^1 y \, dy = \frac12$, nên $c = \frac{3}{2 (3 - \lambda)}$, đó là nghiệm của @ex:cmap-fredholm.
2. Nếu $\lambda = 3$, phương trình vô hướng trở thành $0 = \int_0^1 y \, g(y) \, dy$. Nếu đẳng thức này sai, thì không có nghiệm. Với $g = 1$ nó sai, vì $\int_0^1 y \, dy = \frac12$. Nếu nó đúng, thì mỗi $c$ đều dùng được, và các nghiệm $g + 3 c x$ tạo thành một đường thẳng. Phương trình thuần nhất $f = 3 A f$ có các nghiệm khác không $c x$.

Trong trường hợp 2, điều kiện đặt lên $g$ là $g$ trực giao trong $L^2[0, 1]$ với $x$, nghiệm của phương trình thuần nhất. Nhân $x y$ là đối xứng. Với một nhân $k(x, y)$ không đối xứng, Mục 9.5 chỉ ra rằng điều kiện dùng nhân chuyển vị $k(y, x)$.

## Nhân có hạng hữu hạn

Cùng phương pháp đó dùng được cho mỗi nhân
$$ k(x, y) = \sum_{i=1}^m a_i(x) \, b_i(y) $$
với các hàm liên tục $a_i$ và $b_i$ trên $[0, 1]$. Một nhân như vậy được gọi là suy biến. Cho $T$ là toán tử tích phân của nó. Với một nghiệm $f$ của $f - \lambda T f = g$, đặt $c_i = \int_0^1 b_i(y) f(y) \, dy$. Khi đó $f = g + \lambda \sum_j c_j a_j$. Nhân với $b_i$ rồi lấy tích phân. Ta được hệ tuyến tính
$$ c_i - \lambda \sum_{j=1}^m \Big( \int_0^1 b_i a_j \Big) c_j = \int_0^1 b_i \, g \qquad (i = 1, \dots, m) . $$
Với ma trận $B_{ij} = \int_0^1 b_i a_j$, hệ này là $(I - \lambda B) c = r$, trong đó $r_i = \int_0^1 b_i g$. Nếu $\det(I - \lambda B) \ne 0$, thì có đúng một nghiệm với mỗi $g$. Các không điểm của $\det(I - \lambda B)$ là nhiều nhất $m$ giá trị của $\lambda$. Với nhân $x y$, $m = 1$ và $\det(I - \lambda B) = 1 - \frac{\lambda}{3}$.

::: algorithm alg:fred-degenerate (Phương trình với nhân suy biến)
1. cho $\lambda$, các hàm $a_1, \dots, a_m$, $b_1, \dots, b_m$ và $g$ trên $[0, 1]$, và một công thức cầu phương với các nút $t_q$ và các trọng số $w_q$
2. với $i, j = 1, \dots, m$, đặt $B_{ij} = \sum_q w_q \, b_i(t_q) \, a_j(t_q)$ và $r_i = \sum_q w_q \, b_i(t_q) \, g(t_q)$
3. giải $(I - \lambda B) c = r$; nếu ma trận suy biến, báo lại điều đó
4. trả về $f = g + \lambda \sum_j c_j a_j$
:::

```go file=examples/N7/fredholm/fredholm.go region=degenerate
m := len(a)
r := Gauss(q)
mat := make([][]float64, m)
rhs := make([]float64, m)
for i := range m {
    mat[i] = make([]float64, m)
    for j := range m {
        s := 0.0
        for t, x := range r.X {
            s += r.W[t] * b[i](x) * a[j](x)
        }
        mat[i][j] = -lambda * s
    }
    mat[i][i] += 1
    for t, x := range r.X {
        rhs[i] += r.W[t] * b[i](x) * g(x)
    }
}
c, err := solve(mat, rhs)
if err != nil {
    return nil, err
}
f := func(x float64) float64 {
    s := g(x)
    for i := range m {
        s += lambda * c[i] * a[i](x)
    }
    return s
}
```

Mã Go dùng công thức Gauss với $q$ nút, công thức này đúng cho các đa thức bậc không quá $2q - 1$. Với $a_1(x) = b_1(x) = x$, $g = 1$ và $\lambda = 2$, nó cho $B_{11} = \frac13$, $r_1 = \frac12$ và $c_1 = \frac32$, nên $f(x) = 1 + 3 x$. Với $\lambda = 3$, nó báo một ma trận suy biến.

## Kế hoạch của chương

Một nhân suy biến có toán tử với ảnh hữu hạn chiều, và đại số tuyến tính giải quyết mọi việc. Các nhân của $K$ và $V$ không suy biến. Mục 9.2 chỉ ra rằng các toán tử của chúng là giới hạn của các toán tử có ảnh hữu hạn chiều. Các giới hạn như vậy là compact, và các Mục 9.3 đến 9.6 chứng minh rằng hai trường hợp ở trên là các trường hợp duy nhất với mỗi toán tử compact. Các Mục 9.7 và 9.8 đi xa hơn các phương trình tuyến tính với toán tử compact.

::: check chk:fred-examples
1. Giải $f - \lambda A f = x$ với $\lambda \ne 3$.
2. Với $\lambda = 3$, phương trình $f - 3 A f = x^2 - \frac12$ có giải được không? Nếu có, tìm mọi nghiệm.
3. Tìm ma trận $B$ cho nhân $k(x, y) = 1 + x y$ với $a_1 = b_1 = 1$ và $a_2(x) = b_2(x) = x$.
:::
