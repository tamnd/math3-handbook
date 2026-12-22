---
title: "Đa thức chia"
source: content/T4-elliptic-curves/03-torsion/02-tors-division.md
source_hash: "ebbe2c61"
translator: agent
reviewed_by: ""
---

Điểm $2P$ có $x(2P) = \phi_2/\psi_2^2$ theo @eq:tors-double-x, một tỉ số của các đa thức theo tọa độ của $P$, với $\phi_2$ và $\psi_2$ được định nghĩa dưới đây. Điều tương tự đúng cho $nP$, và các mẫu số $\psi_n$ triệt tiêu đúng tại các điểm có cấp chia hết $n$. Mục này dựng chúng bằng một hệ thức truy hồi.

## Hệ thức truy hồi

Trong mục này, $a$ và $b$ là các biến hình thức, và $f = x^3 + ax + b$. Các đa thức theo $x$ và $y$ được lấy modulo $y^2 - f$, nên mỗi đa thức như vậy có thể viết dưới dạng $g_0(x) + y\,g_1(x)$.

::: definition def:tors-division-polynomial (Đa thức chia)
Các **đa thức chia** $\psi_n$ của $y^2 = x^3 + ax + b$ là các đa thức trong $\mathbb{Z}[a, b, x, y]$, lấy modulo $y^2 - f$, cho bởi $\psi_0 = 0$, $\psi_1 = 1$, $\psi_2 = 2y$, $\psi_3$ như trong @eq:tors-psi3,
$$ \psi_4 = 4y\,(x^6 + 5ax^4 + 20bx^3 - 5a^2x^2 - 4abx - 8b^2 - a^3) , $$
và, lần lượt với $m \geq 2$ và $m \geq 3$, bởi
$$ \psi_{2m+1} = \psi_{m+2}\psi_m^3 - \psi_{m-1}\psi_{m+1}^3 , \qquad \psi_{2m} = \frac{\psi_m}{2y} \left( \psi_{m+2}\psi_{m-1}^2 - \psi_{m-2}\psi_{m+1}^2 \right) . $$ {#eq:tors-recursion}
Ngoài ra $\phi_n = x\psi_n^2 - \psi_{n+1}\psi_{n-1}$ với $n \geq 1$.
:::

Phép chia cho $2y$ là chia hết: mỗi $\psi_n$ có hệ số nguyên [@silverman2009, Exercise 3.7]. Trên một trường $K$ có $2 \neq 0$, ta thay các số $a$, $b$ vào, và $\psi_n(P)$ là giá trị tại một điểm $P$ của đường cong.

Với $n = 2$, định nghĩa cho $\phi_2 = 4xy^2 - \psi_3 = 4xf - \psi_3 = x^4 - 2ax^2 - 8bx + a^2$. Đây là tử số của @eq:tors-double-x, nên $x(2P) = \phi_2/\psi_2^2$.

::: proposition prop:tors-division-recursion (Các tính chất của đa thức chia)
Cho $n \geq 1$.

1. Với $n$ lẻ, $\psi_n$ là một đa thức chỉ theo $x$, với hạng tử cao nhất $n x^{(n^2 - 1)/2}$. Với $n$ chẵn, $\psi_n = y\,g_n(x)$, trong đó $g_n$ có hạng tử cao nhất $n x^{(n^2 - 4)/2}$.
2. Cho $K$ là một trường có đặc số 0, và cho $E : y^2 = x^3 + ax + b$ là một đường cong eliptic trên $K$. Với $n \geq 2$, một điểm $P \neq O$ của $E(\overline{K})$ nằm trong $E[n]$ khi và chỉ khi $\psi_n(P) = 0$.
3. Với $K$ và $E$ như trong phần 2, cho $P \in E(K)$ với $P \neq O$ và $nP \neq O$. Khi đó $x(nP) = \phi_n(P)/\psi_n(P)^2$.
:::

::: proof
Phần 1 suy ra từ @eq:tors-recursion bằng quy nạp theo $n$, và @exr:tors-psi-degree thực hiện điều đó. Phần 2 với $n = 2$ và $n = 3$ là @prop:tors-order-two và @prop:tors-order-three-flex, và phần 3 với $n = 2$ là @eq:tors-double-x. Ta không chứng minh trường hợp tổng quát. Chứng minh của nó là một phép quy nạp theo $n$ dùng các công thức cộng, và [@silverman2009, Exercise 3.7] hướng dẫn nó. Phép thử `TestPhiAgainstMultiples` của gói dưới đây kiểm tra phần 3 với $n \leq 8$ trên năm đường cong, với các phân số chính xác.
:::

## Nhóm xoắn cấp n trên số phức

$E[n]$ có bao nhiêu điểm trên $\mathbb{C}$? Lấy một dàn $\Lambda$ và đường cong của nó $y^2 = 4x^3 - g_2x - g_3$. Theo @prop:ell-torus-curve, ánh xạ $\Phi$ là một song ánh từ $\mathbb{C}/\Lambda$ lên đường cong, và theo @eq:ell-group-law nó là một đẳng cấu nhóm.

Vậy $E[n]$ tương ứng với các $z$ có $nz \in \Lambda$ (@fig:tors-division, bên trái), tức là với $\tfrac1n\Lambda/\Lambda$. Với một cơ sở $\omega_1$, $\omega_2$ của $\Lambda$, đây là các điểm $(i\omega_1 + j\omega_2)/n$ với $0 \leq i, j < n$. Do đó
$$ E[n] \cong \mathbb{Z}/n\mathbb{Z} \times \mathbb{Z}/n\mathbb{Z} , \qquad \#E[n] = n^2 . $$
Phép thế $y = 2y'$ biến đường cong của dàn thành dạng rút gọn $y'^2 = x^3 - \tfrac14 g_2x - \tfrac14 g_3$. Chương 8 chỉ ra rằng mọi dạng rút gọn trên $\mathbb{C}$ đều đến từ một dàn theo cách này, nên phép đếm đúng với mọi đường cong eliptic trên $\mathbb{C}$.

::: figure fig:tors-division {fig=t4-tors-division width=0.95}
Bên trái: chín điểm $(k + l\mathrm{i})/3$ với $0 \leq k, l \leq 2$ trên xuyến vuông, ảnh của $E[3]$. Bên phải: với $y^2 = x^3 - x$, đồ thị của $\psi_3 = 3x^4 - 6x^2 - 1$ và của $f = x^3 - x$ (nét đứt). Trong hai nghiệm thực của $\psi_3$, chỉ có $x_0 \approx 1.468$ có $f(x_0) > 0$, và nó cho hai điểm thực cấp 3.
:::

Các bậc khớp với phép đếm này. Với $n$ lẻ, một điểm của $E[n]$ khác $O$ có $y \neq 0$, vì cấp của nó lẻ. Vậy mỗi nghiệm trong $(n^2 - 1)/2$ nghiệm của $\psi_n$ cho hai điểm, và cùng với $O$ ta được $n^2$. Với $n$ chẵn, $(n^2 - 4)/2$ nghiệm của $g_n$ cho $n^2 - 4$ điểm, và ba điểm cấp 2 cùng với $O$ cho $n^2$. Phép đếm cần các nghiệm phân biệt, điều mà phần 2 và $\#E[n] = n^2$ kéo theo.

Lấy $y^2 = x^3 - x$ (@fig:tors-division). Nhóm $E[2]$ của nó gồm $O$ và $(0, 0)$, $(\pm 1, 0)$, tất cả đều hữu tỉ. Đa thức $\psi_3 = 3x^4 - 6x^2 - 1$ của nó có các nghiệm $x^2 = 1 \pm 2/\sqrt{3}$. Chỉ có $x_0 = \sqrt{1 + 2/\sqrt3}$ cho các điểm thực, khoảng $(1.468, \pm 1.302)$. Không nghiệm nào hữu tỉ, nên $E(\mathbb{Q})[3] = \{O\}$. Với $y^2 = x^3 + 1$, mục trước đã tìm $E(\mathbb{Q})[2]$ và $E(\mathbb{Q})[3]$, có cấp 2 và 3.

## Tính các đa thức chia

Viết $\psi_n = q_n$ với $n$ lẻ và $\psi_n = y\,q_n$ với $n$ chẵn, với $q_n \in \mathbb{Z}[x]$ khi $a$ và $b$ là số nguyên. Trong @eq:tors-recursion, mỗi tích có một số chẵn khác không các thừa số chỉ số chẵn (tính cả bội) mang $y^2$ hoặc $y^4$, và chúng trở thành $f$ hoặc $f^2$. Với $m = 2k + 1$ lẻ, thừa số $f^2$ rơi vào tích thứ nhất khi $k$ chẵn và vào tích thứ hai khi $k$ lẻ.

::: algorithm alg:tors-division (Đa thức chia trên các số nguyên)
Đầu vào: các số nguyên $a$, $b$ và $n \geq 4$.
1. $f \gets x^3 + ax + b$; $q_0, \dots, q_4 \gets 0, 1, 2, \psi_3, \psi_4/y$
2. với $m = 5, \dots, n$: $k \gets \lfloor m/2 \rfloor$
3. nếu $m$ lẻ và $k$ chẵn: $q_m \gets f^2 q_{k+2}q_k^3 - q_{k-1}q_{k+1}^3$
4. nếu $m$ lẻ và $k$ lẻ: $q_m \gets q_{k+2}q_k^3 - f^2 q_{k-1}q_{k+1}^3$
5. nếu $m$ chẵn: $q_m \gets q_k(q_{k+2}q_{k-1}^2 - q_{k-2}q_{k+1}^2)/2$
6. trả về $q_0, \dots, q_n$
:::

Với $m$ chẵn, $\psi_k$ nhân với một trong hai tích trong ngoặc đều mang $y^2$, và $2y\psi_m$ cũng vậy, nên thừa số $y^2$ giản ước và chỉ còn lại phép chia cho 2. Gói `torsion` chạy thuật toán với các số nguyên lớn.

```go file=examples/T4/torsion/division.go region=division
// Psi returns q_0, ..., q_n for y^2 = f(x) = x^3 + ax + b, where the
// division polynomial is psi_m = q_m for m odd and psi_m = y q_m for m even.
// It runs the recursion of the text with y^2 replaced by f.
func Psi(a, b int64, n int) []Poly {
    f := P(b, a, 0, 1)
    q := []Poly{P(), P(1), P(2), P(-a*a, 12*b, 6*a, 0, 3),
        mul(P(4), P(-8*b*b-a*a*a, -4*a*b, -5*a*a, 20*b, 5*a, 0, 1))}
    for m := len(q); m <= n; m++ {
        k := m / 2
        if m%2 == 1 { // psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3
            u := mul(q[k+2], q[k], q[k], q[k])
            v := mul(q[k-1], q[k+1], q[k+1], q[k+1])
            if k%2 == 0 { // psi_{k+2} and psi_k carry the factor y
                u = mul(u, f, f)
            } else {
                v = mul(v, f, f)
            }
            q = append(q, sub(u, v))
        } else { // 2y psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2)
            u := mul(q[k+2], q[k-1], q[k-1])
            v := mul(q[k-2], q[k+1], q[k+1])
            q = append(q, half(mul(q[k], sub(u, v))))
        }
    }
    return q[:n+1]
}
```

Trên $y^2 = x^3 + 1$, chương trình cho $q_3 = 3x^4 + 12x$ và $q_4 = 4x^6 + 80x^3 - 32$. Các phép thử kiểm tra rằng $q_n$ có bậc và hệ số cao nhất như trong phần 1 với $n \leq 9$.

::: check chk:tors-division
1. Bậc của $\psi_5$ như một đa thức theo $x$ là bao nhiêu?
2. Vì sao $\psi_2 = 2y$ triệt tiêu đúng tại các điểm cấp 2?
3. $E[5]$ có bao nhiêu điểm trên $\mathbb{C}$, và bao nhiêu trong số đó là $O$ hoặc có $y = 0$?
:::
