---
title: Cơ sở trực giao
source: content/A2-advanced-linear-algebra/10-forms/02-form-orthogonal-bases.md
source_hash: "cbd41909"
translator: agent
reviewed_by: ""
---

## Định lý

Một cơ sở $v_1, \dots, v_n$ là trực giao đối với $B$ khi $B(v_i, v_j) = 0$ với $i \neq j$. Khi đó ma trận của $B$ là ma trận chéo, và với $x$ và $y$ là các tọa độ,
$$ B(u, v) = d_1x_1y_1 + \dots + d_nx_ny_n, \qquad d_k = B(v_k, v_k) . $$
Chỉ một dạng đối xứng mới có thể có một cơ sở như vậy, vì một ma trận chéo là đối xứng.

::: theorem thm:form-orthogonal-basis (Cơ sở trực giao)
Cho $F$ là một trường với $1 + 1 \neq 0$, và cho $B$ là một dạng song tuyến tính đối xứng trên một không gian hữu hạn chiều $V$ trên $F$. Khi đó $V$ có một cơ sở trực giao đối với $B$. Viết bằng ma trận: mọi ma trận đối xứng trên $F$ đều tương đẳng với một ma trận chéo.
:::

::: proof
Ta quy nạp theo $n = \dim V$. Với $n = 1$ không có gì phải chứng minh. Nếu $B = 0$, mọi cơ sở đều trực giao. Nếu không, có một vectơ $v$ với $B(v, v) \neq 0$. Để thấy điều này, lấy $u$ và $w$ với $B(u, w) \neq 0$. Nếu cả $B(u, u)$ và $B(w, w)$ đều bằng 0, thì
$$ B(u + w, u + w) = B(u, u) + 2B(u, w) + B(w, w) = 2B(u, w) \neq 0 , $$
vì $2 \neq 0$ trong $F$. Đặt $v_1 = v$ và $d_1 = B(v_1, v_1)$. Mỗi $u$ trong $V$ tách thành
$$ u = \frac{B(v_1, u)}{d_1}v_1 + \left(u - \frac{B(v_1, u)}{d_1}v_1\right) , $$
và phần thứ hai nằm trong $W = \{ w : B(v_1, w) = 0 \}$. Vậy $V = \operatorname{span}(v_1) \oplus W$, và $\dim W = n - 1$. Theo giả thiết quy nạp, $W$ có một cơ sở trực giao $v_2, \dots, v_n$ đối với $B$ thu hẹp trên $W$. Mỗi vectơ trong đó trực giao với $v_1$, nên $v_1, \dots, v_n$ là một cơ sở trực giao của $V$.
:::

::: lean thm:form-orthogonal-basis
:::

Điều kiện $1 + 1 \neq 0$ nói rằng đặc số của $F$ khác 2 (@def:fld-characteristic). Điều kiện này là cần thiết. Trên $\mathbb{F}_2$, dạng $B(x, y) = x_1y_2 + x_2y_1$ có $B(x, x) = 2x_1x_2 = 0$ với mọi $x$. Một cơ sở trực giao sẽ cho một ma trận chéo với đường chéo bằng không, nên $B = 0$, điều này sai.

Trên $\mathbb{C}$ ta có thể đi thêm một bước. Thay mỗi $v_k$ với $d_k \neq 0$ bằng $v_k/\sqrt{d_k}$. Khi đó ma trận trở thành $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, với $r$ số một cho hạng $r$. Vậy hai ma trận đối xứng phức tương đẳng đúng khi chúng có cùng hạng. Trên $\mathbb{R}$ chỉ các số dương mới có căn bậc hai, và điều tốt nhất ta đạt được là các phần tử $1$, $-1$ và $0$. @sec:form-inertia chỉ ra rằng số lượng của chúng không phụ thuộc vào cơ sở.

## Phép khử đối xứng

Chứng minh trên là một thuật toán, và viết bằng ma trận thì nó là phép khử Gauss thực hiện trên cả hai phía. Giả sử $a_{11} \neq 0$. Trừ hàng 1 nhân $a_{i1}/a_{11}$ khỏi hàng $i$ là tích $E^{\mathsf T}A$ với một ma trận sơ cấp $E$. Cùng phép biến đổi đó trên các cột cho $E^{\mathsf T}AE$, tương đẳng với $A$ và đối xứng. Sau khi làm điều này với mỗi $i > 1$, hàng và cột thứ nhất đều bằng không trừ $a_{11}$. Sau đó ta lặp lại với khối dưới bên phải. Một phần tử trụ bằng không cần một trong hai cách sửa. Nếu một phần tử đường chéo phía sau khác không, ta đổi chỗ hai vectơ cơ sở. Nếu tất cả chúng đều bằng không nhưng có $a_{kj} \neq 0$, ta thay $v_k$ bằng $v_k + v_j$, như trong chứng minh, và phần tử trụ mới là $2a_{kj}$.

::: algorithm alg:form-inertia (Phép khử đối xứng)
1. đầu vào: một ma trận đối xứng $n \times n$ $A$ trên một trường với $1 + 1 \neq 0$
2. $P \leftarrow I$
3. với $k = 1, \dots, n$:
4. | nếu $a_{kk} = 0$ và $a_{jj} \neq 0$ với một $j > k$ nào đó: đổi chỗ $v_k$ và $v_j$
5. | ngược lại, nếu $a_{kk} = 0$ và $a_{kj} \neq 0$ với một $j > k$ nào đó: $v_k \leftarrow v_k + v_j$
6. | nếu $a_{kk} \neq 0$:
7. | | với $i = k + 1, \dots, n$: $v_i \leftarrow v_i - (a_{ik}/a_{kk})v_k$
8. trả về $d = (a_{11}, \dots, a_{nn})$ và $P$
:::

Mỗi bước trên một vectơ cơ sở tác động lên $A$ bằng cùng một phép biến đổi hàng và cột, và lên $P$ bằng phép biến đổi cột. Cuối cùng $P^{\mathsf T}AP = \operatorname{diag}(d)$. Chi phí là $O(n^3)$ phép toán trong $F$. Khi không cần sửa, đây là phân tích $A = LDL^{\mathsf T}$ với $L = P^{-1}$ tam giác dưới. Với một $A$ xác định dương, các phần tử trụ đều dương, và $LD^{1/2}$ là nhân tử Cholesky của A1 (@alg:cholesky).

Gói Go `forms` làm việc trên mọi trường của gói `field` ở Chương 1, nên cùng một đoạn mã chạy trên $\mathbb{Q}$ với các phân số chính xác và trên $\mathbb{F}_p$.

```go file=examples/A2/forms/forms.go region=inertia
for k := 0; k < n; k++ {
    if f.IsZero(b[k][k]) {
        j := k + 1 // look for a later nonzero diagonal entry
        for j < n && f.IsZero(b[j][j]) {
            j++
        }
        if j < n {
            swap(b, p, k, j)
        } else {
            j = k + 1 // look for a nonzero entry in row k
            for j < n && f.IsZero(b[k][j]) {
                j++
            }
            if j == n {
                continue // v_k is orthogonal to v_k, ..., v_n
            }
            addMultiple(f, b, p, k, j, f.One()) // b_kk becomes 2 b_kj
            if f.IsZero(b[k][k]) {
                return nil, nil, ErrCharTwo
            }
        }
    }
    inv := f.Inv(b[k][k])
    for i := k + 1; i < n; i++ {
        if !f.IsZero(b[i][k]) {
            addMultiple(f, b, p, i, k, f.Neg(f.Mul(b[i][k], inv)))
        }
    }
}
```

Trong đặc số 2, bước "$v_k \leftarrow v_k + v_j$" cho phần tử trụ $2a_{kj} = 0$, và hàm trả về `ErrCharTwo`. Các bài kiểm thử kiểm tra $P^{\mathsf T}AP = \operatorname{diag}(d)$ với các ma trận ngẫu nhiên trên $\mathbb{Q}$, $\mathbb{F}_5$ và $\mathbb{F}_7$, có nhiều phần tử đường chéo bằng không.

::: example ex:form-elimination (Phép khử đối xứng bằng tay)
Cho $A = \begin{pmatrix} 1 & 2 & 3 \\ 2 & 4 & 5 \\ 3 & 5 & 6 \end{pmatrix}$ trên $\mathbb{Q}$. Phần tử trụ thứ nhất là 1. Khử các phần tử còn lại của hàng và cột 1, ta còn lại khối $\begin{pmatrix} 0 & -1 \\ -1 & -3 \end{pmatrix}$. Phần tử đường chéo thứ nhất của nó là 0 và phần tử thứ hai là $-3$, nên ta đổi chỗ $v_2$ và $v_3$. Ta được $\begin{pmatrix} -3 & -1 \\ -1 & 0 \end{pmatrix}$, và thêm một bước nữa còn lại $0 - (-1)^2/(-3) = \frac13$. Vậy $d = (1, -3, \frac13)$. Kiểm tra: tích $1 \cdot (-3) \cdot \frac13 = -1$ là $\det A$, đúng như phải thế, vì ở đây $\det P = \pm1$. @fig:form-elimination vẽ các bước.
:::

::: figure fig:form-elimination {fig=a2-form-elimination width=0.95}
Phép khử đối xứng trên ma trận của @ex:form-elimination. Mỗi bước thực hiện một phép biến đổi hàng và cùng phép biến đổi đó trên cột, nên mọi ma trận trong hàng đều đối xứng và tương đẳng với $A$. Tô màu: phần tử trụ của bước. Màu xám: các phần tử mà bước đó làm bằng không. Đường chéo của ma trận cuối là $(1, -3, \frac13)$.
:::

::: check chk:form-orthogonal-bases
Tìm một cơ sở trực giao của $\mathbb{R}^2$ cho dạng $Q(x) = x_1^2 + 6x_1x_2 + 5x_2^2$, và ma trận chéo trong cơ sở đó.
:::
