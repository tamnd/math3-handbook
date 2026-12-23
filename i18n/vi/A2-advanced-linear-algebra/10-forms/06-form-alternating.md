---
title: Dạng thay phiên
source: content/A2-advanced-linear-algebra/10-forms/06-form-alternating.md
source_hash: "68909dc1"
translator: agent
reviewed_by: ""
---

## Dạng thay phiên và dạng phản đối xứng

Diện tích có hướng $u_1v_2 - u_2v_1$ của mặt phẳng bằng 0 khi $u = v$. Các dạng có tính chất này không có cơ sở trực giao, nhưng chúng có một dạng chuẩn riêng, và dạng chuẩn đó đơn giản hơn luật Sylvester.

::: definition def:form-alternating (Dạng thay phiên)
Một dạng song tuyến tính $B$ trên $V$ là một **dạng thay phiên** khi $B(v, v) = 0$ với mọi $v$ trong $V$.
:::

::: lean def:form-alternating
:::

Một dạng thay phiên là phản đối xứng. Để thấy điều này, khai triển $0 = B(u + v, u + v) = B(u, u) + B(u, v) + B(v, u) + B(v, v) = B(u, v) + B(v, u)$. Ngược lại, một dạng phản đối xứng có $B(v, v) = -B(v, v)$, nên $2B(v, v) = 0$, và nó thay phiên khi $1 + 1 \neq 0$. Trong đặc số 2, phản đối xứng có nghĩa là đối xứng, và các dạng thay phiên là các dạng đối xứng có đường chéo bằng không. Viết bằng ma trận, $B$ thay phiên đúng khi $A^{\mathsf T} = -A$ và mọi phần tử đường chéo bằng 0.

Sau đây là ba ví dụ.

- Diện tích có hướng trên $F^2$, với ma trận $J_1 = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$. Nó là định thức của ma trận có các cột $u$ và $v$.
- Dạng chuẩn trên $F^{2m}$, $\omega(x, y) = \sum_{k=1}^{m} (x_ky_{m+k} - x_{m+k}y_k)$, với ma trận $J_m = \begin{pmatrix} 0 & I_m \\ -I_m & 0 \end{pmatrix}$. Trong cơ học, $x_k$ là một vị trí và $x_{m+k}$ là động lượng tương ứng, và $\omega$ cộng các diện tích có hướng của $m$ mặt phẳng của các cặp này.
- Với một $a$ cố định trong $\mathbb{R}^3$, dạng $B(u, v) = a \cdot (u \times v)$, là thể tích của hình hộp dựng trên $a$, $u$ và $v$. Vì $B(u, v) = v \cdot (a \times u)$, vectơ $u$ nằm trong căn đúng khi $a \times u = 0$. Vậy với $a \neq 0$, căn là đường thẳng qua $a$.

## Cơ sở symplectic

::: definition def:form-symplectic-basis (Cơ sở symplectic)
Cho $B$ là một dạng thay phiên trên $V$. Một **cơ sở symplectic** cho $B$ là một cơ sở $e_1, \dots, e_m, f_1, \dots, f_m, z_1, \dots, z_r$ của $V$ với $B(e_k, f_k) = 1$ với mỗi $k$, và $B(x, y) = 0$ với mọi cặp vectơ cơ sở khác $x$ và $y$ mà $x$ được liệt kê trước $y$.
:::

::: lean def:form-symplectic-basis
:::

Vì $B$ phản đối xứng, $B(f_k, e_k) = -1$. Trong một cơ sở symplectic, ma trận của $B$ là $J_m$ được thêm $r$ hàng và cột bằng không, và các vectơ $z_j$ sinh ra căn.

::: theorem thm:form-symplectic-basis (Cơ sở symplectic) {lean="none: Mathlib có nhóm symplectic, nhưng không có cơ sở symplectic của một dạng thay phiên"}
Mọi dạng thay phiên $B$ trên một không gian hữu hạn chiều $V$ trên một trường bất kỳ đều có một cơ sở symplectic. Vậy hạng của $B$ là một số chẵn $2m$, và hai dạng thay phiên trên $V$ có các ma trận tương đẳng đúng khi chúng có cùng hạng.
:::

::: proof
Ta quy nạp theo $\dim V$. Nếu $B = 0$, mọi cơ sở đều là symplectic với $m = 0$. Nếu không, lấy $u$ và $w$ với $B(u, w) \neq 0$, và đặt $e_1 = u$ và $f_1 = w/B(u, w)$. Khi đó $B(e_1, f_1) = 1$, và $e_1$ và $f_1$ độc lập, vì $B(e_1, ce_1) = 0$ với mọi $c$. Cho $W$ là tập các vectơ $v$ với $B(e_1, v) = 0$ và $B(f_1, v) = 0$. Với mỗi $v$ trong $V$, vectơ
$$ v' = v - B(v, f_1)e_1 + B(v, e_1)f_1 $$ {#eq:form-symplectic-step}
nằm trong $W$. Thật vậy $B(e_1, v') = B(e_1, v) + B(v, e_1) = 0$ và $B(f_1, v') = B(f_1, v) + B(v, f_1) = 0$, theo tính phản đối xứng. Vậy $V = \operatorname{span}(e_1, f_1) + W$. Tổng này là tổng trực tiếp, vì $B(e_1, ae_1 + bf_1) = b$ và $B(f_1, ae_1 + bf_1) = -a$. Theo giả thiết quy nạp, $W$ có một cơ sở symplectic đối với $B$ thu hẹp trên $W$, và thêm $e_1$ và $f_1$ cho một cơ sở symplectic của $V$. Hạng là hạng của ma trận $J_m$ với các hàng và cột bằng không, tức là $2m$. Hai dạng có cùng hạng đều có ma trận này trong những cơ sở thích hợp, nên các ma trận của chúng tương đẳng.
:::

Vậy một dạng thay phiên chỉ có một bất biến, là hạng của nó, và trường không đóng vai trò gì. Đặc biệt, một dạng thay phiên không suy biến chỉ tồn tại trên một không gian có số chiều chẵn. Trên một trường với $1 + 1 \neq 0$, điều này cho một sự kiện ngắn gọn về ma trận: một ma trận phản đối xứng cấp lẻ thì suy biến (@exr:form-odd-skew).

Chứng minh trên một lần nữa là một thuật toán. Mỗi bước tìm một cặp với $B(u, w) \neq 0$ trong các vectơ còn lại, và chuyển các vectơ khác vào $W$ theo @eq:form-symplectic-step.

::: algorithm alg:form-symplectic-basis (Cơ sở symplectic)
1. đầu vào: ma trận $A$ của một dạng thay phiên trên $F^n$
2. $R \leftarrow (e_1, \dots, e_n)$, cơ sở chuẩn
3. trong khi có $u$, $w$ trong $R$ với $B(u, w) \neq 0$:
4. | $e \leftarrow u$, $f \leftarrow w/B(u, w)$, và bỏ $u$ và $w$ khỏi $R$
5. | với mỗi $v$ trong $R$: $v \leftarrow v - B(v, f)e + B(v, e)f$
6. | thêm $e$ vào danh sách các $e$ và $f$ vào danh sách các $f$
7. trả về các $e$, các $f$, và $R$, tập sinh ra căn
:::

Như đã viết, phép tìm kiếm ở dòng 3 có thể tính $B$ trên $O(n^2)$ cặp, mỗi cặp tốn $O(n^2)$ phép toán. Nếu ta giữ ma trận của $B$ trên các vectơ của $R$ và cập nhật nó sau mỗi lượt, như phép khử vẫn làm, thì tổng chi phí là $O(n^3)$ phép toán trong $F$. Hàm Go `SymplecticBasis` làm theo thuật toán trên mọi trường của gói `field`.

```go file=examples/A2/forms/forms.go region=symplectic
for {
    i, j := -1, -1 // find a pair with B(v_i, v_j) != 0
    for x := 0; x < len(rest) && i < 0; x++ {
        for y := x + 1; y < len(rest); y++ {
            if !f.IsZero(form(f, a, rest[x], rest[y])) {
                i, j = x, y
                break
            }
        }
    }
    if i < 0 {
        break // B is zero on the span of the rest: the radical
    }
    e := rest[i]
    c := f.Inv(form(f, a, e, rest[j]))
    g := make([]E, n) // g = v_j / B(e, v_j), so B(e, g) = 1
    for k := range g {
        g[k] = f.Mul(c, rest[j][k])
    }
    es, fs = append(es, e), append(fs, g)
    var next [][]E
    for k, v := range rest {
        if k == i || k == j {
            continue
        }
        s, t := f.Neg(form(f, a, v, g)), form(f, a, v, e)
        w := make([]E, n) // w = v - B(v, g) e + B(v, e) g
        for l := range w {
            w[l] = f.Add(v[l], f.Add(f.Mul(s, e[l]), f.Mul(t, g[l])))
        }
        next = append(next, w)
    }
    rest = next
}
```

::: example ex:form-symplectic (Một cơ sở symplectic của $\mathbb{Q}^4$)
Cho $B$ có ma trận
$$ A = \begin{pmatrix} 0 & 1 & 1 & 2 \\ -1 & 0 & 2 & 1 \\ -1 & -2 & 0 & 1 \\ -2 & -1 & -1 & 0 \end{pmatrix} . $$
Vì $B(v_1, v_2) = 1$, cặp đầu tiên là $e_1 = v_1$ và $f_1 = v_2$. Bước 5 thay $v_3$ bằng $v_3 + 2e_1 - f_1 = (2, -1, 1, 0)$ và $v_4$ bằng $v_4 + e_1 - 2f_1 = (1, -2, 0, 1)$. Hai vectơ này cho $B = 4$, nên $e_2 = (2, -1, 1, 0)$ và $f_2 = \frac14(1, -2, 0, 1)$. Dạng có hạng 4 và không suy biến.
:::

Số 4 trong ví dụ không phải ngẫu nhiên. Với một ma trận thay phiên $4 \times 4$, số $\operatorname{Pf}(A) = a_{12}a_{34} - a_{13}a_{24} + a_{14}a_{23}$ là [Pfaffian]{.idx}, ở đây bằng $1 - 1 + 4 = 4$, và $\det A = \operatorname{Pf}(A)^2 = 16$. Mọi ma trận thay phiên cấp chẵn $2m$ đều có một Pfaffian, là một đa thức bậc $m$ theo các phần tử của nó với $\det A = \operatorname{Pf}(A)^2$ và $\operatorname{Pf}(P^{\mathsf T}AP) = \det P \cdot \operatorname{Pf}(A)$. Vậy định thức của một ma trận thay phiên luôn là một bình phương. Ở đây ta không chứng minh các sự kiện này.

@fig:form-symplectic vẽ trường hợp $n = 2$.

::: figure fig:form-symplectic {fig=a2-form-symplectic width=0.95}
Diện tích có hướng trên $\mathbb{R}^2$. Bên trái: $B(u, v)$ là diện tích của hình bình hành dựng trên $u$ và $v$ (tô màu), dương vì phép quay từ $u$ sang $v$ là ngược chiều kim đồng hồ. Cặp $v$, $u$ cho cùng diện tích với dấu $-$. Bên phải: ba cơ sở symplectic $e$, $f$ (tô màu, màu xám và màu đen). Các hình bình hành của chúng có hình dạng khác nhau nhưng cùng diện tích 1, và mọi ma trận $P$ đưa cơ sở này thành cơ sở khác đều có $\det P = 1$.
:::

Trong số chiều 2, một phép đổi cơ sở $P$ giữ nguyên diện tích có hướng đúng khi $\det P = 1$. Trong số chiều $2m$, các ma trận với $P^{\mathsf T}J_mP = J_m$ tạo thành [nhóm symplectic]{.idx}. Với $m \ge 2$ chúng ít hơn các ma trận có định thức 1: chúng giữ nguyên tổng $\omega$ của $m$ diện tích, và dòng của một hệ cơ học không có ma sát cũng giữ nguyên tổng này.

::: check chk:form-alternating
Tìm một cơ sở symplectic và hạng của dạng $B(x, y) = x_1y_3 - x_3y_1 + 2x_2y_3 - 2x_3y_2$ trên $\mathbb{Q}^3$.
:::
