---
title: "Phép suy dẫn"
source: content/A9-lie-algebras/01-lie-algebras/06-lalg-derivations.md
source_hash: "32f3b257"
translator: agent
reviewed_by: ""
---

Mục 1.2 đã tìm ra quy tắc tích $(fg)' = f'g + fg'$ cho ánh xạ $z \mapsto [x, z]$. Mục này nghiên cứu mọi ánh xạ tuyến tính có quy tắc ấy.

## Phép suy dẫn và phép suy dẫn trong

::: definition def:lalg-derivation (Phép suy dẫn)
Một **phép suy dẫn của đại số Lie** $L$ là một ánh xạ tuyến tính $D : L \to L$ với $D[x, y] = [Dx, y] + [x, Dy]$ với mọi $x, y \in L$. Ta viết $\operatorname{Der} L$ cho tập các phép suy dẫn của $L$.
:::

::: lean def:lalg-derivation
:::

$\operatorname{Der} L$ là một không gian con của $\mathfrak{gl}(L)$. Nó không đóng với phép hợp thành, như $(fg)'' = f''g + 2f'g' + fg''$ cho thấy, nhưng móc bỏ đi số hạng thừa.

::: proposition prop:lalg-der-subalgebra (Các phép suy dẫn tạo thành một đại số Lie)
Với mọi đại số Lie $L$, $\operatorname{Der} L$ là một đại số Lie con của $\mathfrak{gl}(L)$.
:::

::: proof
Cho $D, D' \in \operatorname{Der} L$. Áp dụng quy tắc hai lần:
$$ DD'[x, y] = D([D'x, y] + [x, D'y]) = [DD'x, y] + [D'x, Dy] + [Dx, D'y] + [x, DD'y] . $$
Đổi chỗ $D$ và $D'$ rồi trừ. Hai số hạng giữa xuất hiện trong cả hai khai triển và triệt tiêu, chỉ còn lại $(DD' - D'D)[x, y] = [(DD' - D'D)x, y] + [x, (DD' - D'D)y]$. Vậy $[D, D'] = DD' - D'D$ là một phép suy dẫn.
:::

::: lean prop:lalg-der-subalgebra
:::

Với $x \in L$ ta viết $\operatorname{ad} x$ cho ánh xạ tuyến tính $L \to L$, $y \mapsto [x, y]$. Dạng @eq:lalg-jacobi-leibniz của đồng nhất thức Jacobi nói rằng $\operatorname{ad} x \, [y, z] = [\operatorname{ad} x \, y, z] + [y, \operatorname{ad} x \, z]$. Vậy $\operatorname{ad} x$ là một phép suy dẫn.

::: definition def:lalg-inner-derivation (Phép suy dẫn trong)
Một phép suy dẫn của $L$ là một **phép suy dẫn trong** nếu nó bằng $\operatorname{ad} x$ với một $x \in L$ nào đó.
:::

::: lean def:lalg-inner-derivation
:::

Các phép suy dẫn trong tạo thành ảnh của $\operatorname{ad} : L \to \operatorname{Der} L$, có hạt nhân là tâm $Z(L)$. Vậy chúng có số chiều $\dim L - \dim Z(L)$. Chúng tạo thành một iđêan của $\operatorname{Der} L$. Với $D \in \operatorname{Der} L$ và $x, y \in L$, $[D, \operatorname{ad} x](y) = D[x, y] - [x, Dy] = [Dx, y] = (\operatorname{ad} Dx)(y)$, nên $[D, \operatorname{ad} x] = \operatorname{ad}(Dx)$ lại là phép suy dẫn trong.

::: example ex:lalg-outer-derivations (Các phép suy dẫn không phải là trong)
Trong đại số Heisenberg, cho $D$ là ánh xạ tuyến tính với $Dx = x$, $Dy = 0$ và $Dz = z$. Trên cặp $(x, y)$, $D[x, y] = Dz = z$ và $[Dx, y] + [x, Dy] = z$. Trên $(x, z)$ và $(y, z)$ cả hai vế đều bằng $0$. Vậy $D$ là một phép suy dẫn. Nó không phải là trong, vì mọi $\operatorname{ad} u$ triệt tiêu phần tử $z$ nằm trong tâm, còn $Dz = z$.

Trong $\mathfrak{gl}_2$ trên một trường có đặc số khác $2$, đặt $D(x) = (\operatorname{tr} x) I$. Khi đó $D[x, y] = 0$, và $[Dx, y] + [x, Dy] = (\operatorname{tr} x)[I, y] + (\operatorname{tr} y)[x, I] = 0$. Vậy $D$ là một phép suy dẫn, và nó không phải là trong, vì mọi $\operatorname{ad} u$ triệt tiêu phần tử $I$ nằm trong tâm, còn $D(I) = 2I$.
:::

## Tìm các phép suy dẫn bằng đại số tuyến tính

Cho $L$ có cơ sở $x_1, \dots, x_n$ với các hằng số cấu trúc $c_{ij}^{k}$. Viết $D x_a = \sum_b d_{ab} x_b$. Khai triển $D[x_i, x_j] = [Dx_i, x_j] + [x_i, Dx_j]$ bằng các hằng số cấu trúc, và so sánh các hệ số của $x_l$:
$$ \sum_{k=1}^{n} c_{ij}^{k} d_{kl} - \sum_{a=1}^{n} c_{aj}^{l} d_{ia} - \sum_{a=1}^{n} c_{ia}^{l} d_{ja} = 0 \qquad (1 \le i, j, l \le n) . $$ {#eq:lalg-der-system}
Đây là $n^3$ phương trình tuyến tính với $n^2$ ẩn $d_{ab}$, và $\operatorname{Der} L$ là không gian nghiệm của chúng.

::: algorithm alg:lalg-derivations (Các phép suy dẫn của một đại số Lie)
Đầu vào: các hằng số cấu trúc $c_{ij}^{k}$ của một đại số Lie $L$ với cơ sở $x_1, \dots, x_n$. Đầu ra: một cơ sở của $\operatorname{Der} L$, dưới dạng các ma trận $n \times n$ $(d_{ab})$.

1. với mỗi bộ ba $(i, j, l)$, viết phương trình @eq:lalg-der-system thành một hàng gồm $n^2$ hệ số, mỗi hệ số cho một ẩn $d_{ab}$.
2. đưa ma trận gồm $n^3$ hàng này về dạng bậc thang rút gọn theo hàng trên $\mathbb{Q}$.
3. với mỗi ẩn tự do, cho nó bằng $1$ và các ẩn tự do khác bằng $0$, rồi giải ra các ẩn trụ. Trả về các nghiệm.
:::

Bước 2 tốn nhiều nhất khoảng $n^7$ phép toán, và với $n \le 8$ chương trình chạy chưa đến một giây.

```go file=examples/A9/brackets/brackets.go region=derivations
n := len(t)
var rows [][]*big.Rat // one equation for each i, j and each coordinate l
for i := range n {
    for j := range n {
        for l := range n {
            r := make([]*big.Rat, n*n)
            for k := range r {
                r[k] = new(big.Rat)
            }
            for k := range n { // D[x_i, x_j] = sum_k C[i][j][k] D x_k
                r[k*n+l].Add(r[k*n+l], t[i][j][k])
            }
            for a := range n { // minus [D x_i, x_j] and minus [x_i, D x_j]
                r[i*n+a].Sub(r[i*n+a], t[a][j][l])
                r[j*n+a].Sub(r[j*n+a], t[i][a][l])
            }
            rows = append(rows, r)
        }
    }
}
return kernel(rows, n)
```

Chương trình cho các số chiều sau đây. Nó tính tâm như hạt nhân chung của các ánh xạ $\operatorname{ad} x_i$.

| Đại số Lie $L$ | $\dim L$ | $\dim Z(L)$ | trong | $\dim \operatorname{Der} L$ |
|---|---|---|---|---|
| $[x, y] = y$ | $2$ | $0$ | $2$ | $2$ |
| Heisenberg | $3$ | $1$ | $2$ | $6$ |
| $\mathfrak{b}_2$ | $3$ | $1$ | $2$ | $4$ |
| $\mathfrak{sl}_2$ | $3$ | $0$ | $3$ | $3$ |
| $\mathfrak{gl}_2$ | $4$ | $1$ | $3$ | $4$ |
| $\mathfrak{sl}_3$ | $8$ | $0$ | $8$ | $8$ |

Trong đại số với $[x, y] = y$, trong $\mathfrak{sl}_2$ và trong $\mathfrak{sl}_3$, mọi phép suy dẫn là trong, và @exr:lalg-der-two chứng minh điều này cho đại số đầu tiên. Đại số Heisenberg có thêm bốn chiều, và @exr:lalg-heisenberg-der tìm ra chúng. Trong $\mathfrak{gl}_2$ chiều thêm là $x \mapsto (\operatorname{tr} x) I$. Chương 4 giải thích các hàng của $\mathfrak{sl}_2$ và $\mathfrak{sl}_3$: mọi phép suy dẫn của một đại số Lie nửa đơn trên $\mathbb{C}$ là trong.

::: check chk:lalg-derivations
1. Chứng minh rằng một phép suy dẫn $D$ ánh xạ tâm $Z(L)$ vào chính nó.
2. Chứng minh rằng một phép suy dẫn ánh xạ đại số dẫn xuất $[L, L]$ vào chính nó.
3. Trong một đại số Lie abel có số chiều $n$, $\operatorname{Der} L$ là gì, và những phép suy dẫn nào là trong?
:::
