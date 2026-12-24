---
title: "Bảng đặc trưng từ các đặc trưng hoán vị"
source: content/A8-representations-of-finite-groups/08-symmetric-group/05-symr-tables.md
source_hash: "4d2c06c0"
translator: agent
reviewed_by: ""
---

Định lý của @sec:symr-characters gọi tên các đặc trưng bất khả quy nhưng chưa tính chúng. Mục này chứng tỏ rằng $\xi^\lambda$ bằng $\chi^\lambda$ cộng với các đặc trưng của những phân hoạch cao hơn theo thứ tự trội. Sau đó quá trình Gram-Schmidt tìm ra bảng.

::: proposition prop:symr-triangular (Các đặc trưng hoán vị có dạng tam giác) {lean="none: chứng minh cần các tích vô hướng của các đặc trưng hoán vị Young và việc dựng các đặc trưng chi^lambda, phần này dài và được để lại cho một lượt sau"}
Cho $\lambda$ là một phân hoạch của $n$. Khi đó
$$ \xi^\lambda = \chi^\lambda + \sum_{\mu \triangleright \lambda} m_{\lambda\mu}\chi^\mu $$
với các số nguyên $m_{\lambda\mu} \ge 0$.
:::

::: proof
Cho $\chi^\mu$ là một thành phần của $\xi^\lambda$. Nó cũng là một thành phần của $\varepsilon\xi^{\mu'}$, nên $\langle \xi^\lambda, \varepsilon\xi^{\mu'} \rangle \ge 1$, và $\mu \trianglerighteq \lambda$ theo @thm:symr-unique-common. Thành phần $\chi^\lambda$ xuất hiện một lần, theo cùng định lý đó.
:::

Với $S_4$ các bội cho $\xi^{(3, 1)} = \chi^{(4)} + \chi^{(3, 1)}$, $\xi^{(2, 2)} = \chi^{(4)} + \chi^{(3, 1)} + \chi^{(2, 2)}$, và $\xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)}$. Chương 9 đếm các $m_{\lambda\mu}$ bằng các cách điền biểu đồ.

## Tích trong của các đặc trưng hoán vị

Các tích trong $\langle \xi^\lambda, \xi^\mu \rangle$ suy ra từ @lem:symr-double-cosets.

::: proposition prop:symr-gram (Tích trong của các đặc trưng hoán vị) {lean="none: chứng minh cần các tích vô hướng của các đặc trưng hoán vị Young và việc dựng các đặc trưng chi^lambda, phần này dài và được để lại cho một lượt sau"}
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$. Khi đó $\langle \xi^\lambda, \xi^\mu \rangle$ là số các ma trận số nguyên không âm có các tổng hàng $\lambda_1, \lambda_2, \dots$ và các tổng cột $\mu_1, \mu_2, \dots$.
:::

::: proof
Theo @cor:mck-intertwining với $H = S_\lambda$, $K = S_\mu$ và $\psi = \varphi = 1$, tích trong bằng $\sum_s \langle 1, 1 \rangle_{K_s}$ lấy trên $K \backslash S_n / H$. Mỗi số hạng bằng $1$, nên nó là số các lớp kép. Theo @lem:symr-double-cosets, đây là số các ma trận.
:::

Chẳng hạn, $\langle \xi^{(3, 2)}, \xi^{(3, 2)} \rangle = 3$, từ các ma trận với các hàng $(3, 0), (0, 2)$, các hàng $(2, 1), (1, 1)$ và các hàng $(1, 2), (2, 0)$. @fig:symr-gram cho mọi tích trong với $n = 5$. Hàng cuối là $\langle \xi^{(1^5)}, \xi^\mu \rangle = \xi^\mu(1)$, vì $\xi^{(1^5)}$ là đặc trưng chính quy.

::: figure fig:symr-gram {fig=a8-symr-gram width=0.95}
Ma trận các tích trong $\langle \xi^\lambda, \xi^\mu \rangle$ với bảy phân hoạch của $5$, theo thứ tự $(5), (4, 1), \dots, (1^5)$. Mỗi phần tử đếm các ma trận số nguyên không âm có các tổng hàng $\lambda$ và các tổng cột $\mu$. Ma trận này đối xứng, và các phần tử của nó tăng từ $1$ ở góc trên bên trái tới $120$ ở góc dưới bên phải.
:::

## Quá trình Gram-Schmidt

Liệt kê các phân hoạch của $n$ theo thứ tự từ điển giảm dần. Theo @sec:symr-dominance, nếu $\mu \triangleright \lambda$ thì $\mu$ đứng trước $\lambda$. Theo @prop:symr-triangular, $\xi^\lambda - \chi^\lambda$ là một tổ hợp của các $\chi^\mu$ đứng trước $\lambda$, và $\chi^\lambda$ trực giao với tất cả chúng. Vậy
$$ \chi^\lambda = \xi^\lambda - \sum_{\mu \text{ before } \lambda}\langle \xi^\lambda, \chi^\mu \rangle\chi^\mu . $$ {#eq:symr-gram-schmidt}
Đây là quá trình Gram-Schmidt áp dụng cho các $\xi^\lambda$ theo thứ tự này, chỉ khác là không bước nào chia cho chuẩn. Mỗi vectơ mới có chuẩn $1$, theo @thm:symr-irreducibles.

::: algorithm alg:symr-gram-schmidt (Đặc trưng của $S_n$ bằng quá trình Gram-Schmidt)
Đầu vào: một số nguyên $n \ge 1$. Đầu ra: các đặc trưng $\chi^\lambda$ trên các lớp của $S_n$.

1. Liệt kê các lớp và các phân hoạch của $n$ bằng @alg:symr-classes.
2. Với mỗi phân hoạch $\lambda$ theo thứ tự từ điển giảm dần, tính $\xi^\lambda$ trên các lớp bằng @alg:symr-young-character.
3. Trừ khỏi nó $\langle \xi^\lambda, \chi^\mu \rangle\chi^\mu$ với mỗi $\chi^\mu$ đã tìm được, với tích trong của @sec:symr-opening. Kết quả là $\chi^\lambda$.
:::

```go file=examples/A8/symmetric/symmetric.go region=gram-schmidt
var chi [][]*big.Rat
for _, lam := range parts {
    v := YoungChar(cl, lam)
    for _, w := range chi {
        a := Inner(cl, v, w)
        for c := range v {
            v[c].Sub(v[c], new(big.Rat).Mul(a, w[c]))
        }
    }
    chi = append(chi, v)
}
```

Gói Go làm việc với các phân số chính xác. Các phép kiểm thử Go của nó kiểm tra với $n \le 7$ rằng kết quả là trực chuẩn, có giá trị nguyên, thỏa mãn $\chi^{\lambda'} = \varepsilon\chi^\lambda$, và có các bậc với tổng bình phương bằng $n!$.

## Bảng của S_5

Lấy các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3)(4\ 5)$, $(1\ 2\ 3\ 4)$ và $(1\ 2\ 3\ 4\ 5)$, có cỡ $1, 10, 15, 20, 20, 30, 24$. Đếm số cách xếp các chu trình vào các hàng cho
$$ \xi^{(4, 1)} = 5, 3, 1, 2, 0, 1, 0, \qquad \xi^{(3, 2)} = 10, 4, 2, 1, 1, 0, 0, \qquad \xi^{(3, 1, 1)} = 20, 6, 0, 2, 0, 0, 0 . $$
Trước hết $\chi^{(5)} = \xi^{(5)} = 1$. Tiếp theo $\langle \xi^{(4, 1)}, 1 \rangle = 1$, nên $\chi^{(4, 1)} = 4, 2, 0, 1, -1, 0, -1$. Sau đó $\xi^{(3, 2)}$ có các tích trong $1$ và $1$ với $\chi^{(5)}$ và $\chi^{(4, 1)}$, nên
$$ \chi^{(3, 2)} = \xi^{(3, 2)} - \xi^{(4, 1)} = 5, 1, 1, -1, 1, -1, 0 . $$
Đặc trưng $\xi^{(3, 1, 1)}$ có các tích trong $1$, $2$ và $1$ với ba đặc trưng đã có, nên
$$ \chi^{(3, 1, 1)} = 6, 0, -2, 0, 0, 0, 1 . $$
Ba hàng còn lại là $\varepsilon\chi^{(3, 2)}$, $\varepsilon\chi^{(4, 1)}$ và $\varepsilon$, theo @prop:symr-conjugate. @fig:symr-s5-table cho toàn bộ bảng. Các bậc là $1, 4, 5, 6, 5, 4, 1$, và $1 + 16 + 25 + 36 + 25 + 16 + 1 = 120$.

::: figure fig:symr-s5-table {fig=a8-symr-s5-table width=0.95}
Bảng đặc trưng của $S_5$, với một hàng cho mỗi phân hoạch và một cột cho mỗi lớp, lớp của $1$ đứng đầu. Các phần tử dương được tô một màu và các phần tử âm được tô một màu khác, với màu đậm hơn cho giá trị lớn hơn. Các hàng của $\lambda$ và $\lambda'$ khác nhau ở dấu trong ba cột của các lớp lẻ, và hàng của $(3, 1, 1)$ bằng $0$ ở đó.
:::

Hàng $\chi^{(3, 1, 1)}$ thu hẹp về $A_5$ thành tổng của hai đặc trưng bậc $3$ (@cor:mck-index-two), và $\chi^{(3, 1, 1)}$ là bình phương ngoài của $\chi^{(4, 1)}$, theo công thức của @prop:chor-sym-alt.

::: corollary cor:symr-rational (Các đặc trưng của $S_n$ là số nguyên) {lean="none: chứng minh cần tác động của một nhóm Galois lên các giá trị của đặc trưng, phần này dài và được để lại cho một lượt sau"}
Mọi đặc trưng của $S_n$ đều nhận giá trị nguyên.
:::

::: proof
Theo @prop:symr-triangular, ma trận các bội $\langle \xi^\lambda, \chi^\mu \rangle$, với các phân hoạch theo thứ tự từ điển giảm dần, là tam giác dưới với các phần tử nguyên và các số $1$ trên đường chéo. Nghịch đảo của nó cũng có dạng này. Vậy mỗi $\chi^\lambda$ là một tổ hợp của các $\xi^\mu$ với hệ số nguyên. Các $\xi^\mu$ đếm các tabloid bất động, nên chúng nhận giá trị nguyên, và các $\chi^\lambda$ cũng vậy. Mọi đặc trưng là một tổng của các đặc trưng bất khả quy.
:::

::: check chk:symr-tables
1. Tìm mọi ma trận số nguyên không âm có các tổng hàng $(2, 2)$ và các tổng cột $(2, 1, 1)$, và so sánh với $\langle \xi^{(2, 2)}, \xi^{(2, 1, 1)} \rangle$.
2. Tính $\langle \xi^{(3, 1, 1)}, \chi^{(4, 1)} \rangle$ từ các giá trị ở trên.
3. Tìm $\chi^{(2, 2, 1)}$ tại $(1\ 2)$ mà không dùng quá trình Gram-Schmidt.
:::
