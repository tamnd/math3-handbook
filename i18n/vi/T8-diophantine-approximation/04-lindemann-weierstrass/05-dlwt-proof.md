---
title: "Kết thúc chứng minh"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/05-dlwt-proof.md
source_hash: "adf4dbc1"
translator: agent
reviewed_by: ""
---

Mỗi $J_i$ đều nhỏ, và mỗi $J_i$ có một thừa số $(p-1)!$ trong một vành các số nguyên đại số. Chưa có mâu thuẫn nào: một số nguyên đại số khác không có thể nhỏ. Chẳng hạn, $(\sqrt2 - 1)^{10}$ xấp xỉ $0.00015$. Ta lấy số nguyên nào thay cho $J_i$? Ta lấy tích của tất cả chúng.

::: proposition prop:dlwt-product (Tích của các số $J_i$) {lean="none: a step of the proof on paper"}
Cho $C$ và các số $J_1, \dots, J_n$ như trong @def:dlwt-integrals, và giả sử $\operatorname{ev}(C) = 0$. Đặt $D = D_1 \cdots D_n$ với $D_i$ trong @lem:dlwt-divisible, đặt $b = \beta_1 \cdots \beta_n$, và đặt $N = J_1 \cdots J_n$.

1. Các số $D$ và $b$ là số nguyên khác không.
2. Số $N$ là một số nguyên, $((p-1)!)^n$ là ước của $N$, và
$$ \frac{N}{((p-1)!)^n} \equiv (-1)^n\,l^{np}\,b\,D^p \pmod p . $$ {#eq:dlwt-congruence}

Vậy nếu số nguyên tố $p$ không là ước của số nào trong $l$, $b$ và $D$, thì $N \neq 0$ và $\lvert N\rvert \geq ((p-1)!)^n$.
:::

Các số nguyên tố cần tránh tạo thành một tập hữu hạn, gồm các ước nguyên tố của $l\,b\,D$. Tập này không phụ thuộc vào $p$, vì $l$, $b$ và $D$ không phụ thuộc vào $p$.

::: proof
*Hoán vị.* Gọi $G$ là nhóm Galois của $K$, và cho $\sigma \in G$. Số $\sigma(\alpha_i)$ là một liên hợp của $\alpha_i$. Vì $C$ là đầy đủ, nó là một trong các số mũ, chẳng hạn $\sigma(\alpha_i) = \alpha_{\tau(i)}$, và $\beta_{\tau(i)} = \beta_i$. Ánh xạ $\sigma$ là đơn ánh, nên $\tau$ là một hoán vị của $1, \dots, n$. Nó phụ thuộc vào $\sigma$.

Cho $\sigma$ tác động lên các hệ số của $f_i$. Tích $(x - \alpha_1) \cdots (x - \alpha_n)$ không đổi, vì các thừa số của nó bị hoán vị. Số chia $x - \alpha_i$ trở thành $x - \alpha_{\tau(i)}$. Vậy $f_i$ trở thành $f_{\tau(i)}$, và $F_i$ trở thành $F_{\tau(i)}$. Do đó $\sigma(F_i(\alpha_k)) = F_{\tau(i)}(\alpha_{\tau(k)})$. Theo @lem:dlwt-values và $\beta_k = \beta_{\tau(k)}$, ta có
$$ \sigma(J_i) = -\sum_k\beta_{\tau(k)}F_{\tau(i)}(\alpha_{\tau(k)}) = J_{\tau(i)} . $$ {#eq:dlwt-permutation}
Tương tự, $\sigma(D_i) = \prod_{k \neq i}(l\alpha_{\tau(i)} - l\alpha_{\tau(k)}) = D_{\tau(i)}$.

*Phần 1.* Theo công thức cuối cùng, $\sigma$ hoán vị các thừa số của $D$, nên $\sigma(D) = D$ với mọi $\sigma \in G$. Vậy $D$ là số hữu tỉ (@thm:ftgt-galois-equiv). Nó là một số nguyên đại số, nên $D \in \mathbb{Z}$ (@prop:nfld-fractions). Không $D_i$ nào bằng không. Số $b$ là một tích các số nguyên khác không.

*Phần 2.* Theo @lem:dlwt-divisible, tồn tại các số nguyên đại số $\theta_i \in K$ với
$$ J_i = (p-1)!\,\bigl(-\beta_i\,l^pD_i^p + p\,\theta_i\bigr) . $$
Nhân các đẳng thức này với nhau. Ta được $N = ((p-1)!)^nM$ với
$$ M = (-1)^n\,b\,l^{np}D^p + p\,\theta , $$
trong đó $\theta$ là một đa thức theo các số nguyên đại số $\theta_i$, $D_i$ với hệ số nguyên. Vậy $M$ và $\theta$ là số nguyên đại số. Theo @eq:dlwt-permutation, tích $N$ được $G$ cố định, nên $N$ và $M$ là số hữu tỉ. Do đó $M \in \mathbb{Z}$. Khi đó $\theta = \frac1p\bigl(M - (-1)^nb\,l^{np}D^p\bigr)$ cũng là số hữu tỉ, và cũng là một số nguyên. Đây chính là @eq:dlwt-congruence.

Nếu $p$ không là ước của số nào trong $l$, $b$ và $D$, thì $p$ không là ước của $M$. Nói riêng, $M \neq 0$, nên $\lvert M\rvert \geq 1$.
:::

Bây giờ mọi phần đã sẵn sàng.

::: proof
*Chứng minh của @thm:dlwt-linear.* Giả sử $\beta_1e^{\alpha_1} + \dots + \beta_ne^{\alpha_n} = 0$ với các số đại số phân biệt $\alpha_i$ và các hệ số đại số không cùng bằng không. Theo @prop:dlwt-reduction, tồn tại một tổng hình thức đầy đủ $C$ với $\operatorname{ev}(C) = 0$ và ít nhất hai số hạng. Từ đây trở đi, $n$, $\alpha_i$ và $\beta_i$ là của $C$, như trong @eq:dlwt-complete-sum. Cho $p$ là một số nguyên tố không là ước của $l\,b\,D$. Theo @prop:dlwt-product và @lem:dlwt-small, ta có
$$ ((p-1)!)^n \leq \lvert J_1 \cdots J_n\rvert \leq c^{np}, \quad\text{nên}\quad (p-1)! \leq c^p . $$
Số $c$ không phụ thuộc vào $p$, và $c^p/(p-1)! \to 0$. Có vô hạn số nguyên tố, và chỉ hữu hạn số trong chúng là ước của $l\,b\,D$. Vậy ta có thể chọn $p$ sao cho bất đẳng thức cuối cùng sai. Đây là một mâu thuẫn.
:::

Theo @prop:dlwt-equivalent, điều này cũng chứng minh @thm:dlwt-independence.

## Một hệ thức sai, từng bước một

::: example ex:dlwt-false-relation (Hai cộng hai hàm mũ)
Tổng hình thức $C = 2 + [\sqrt2] + [-\sqrt2]$ là đầy đủ. Giá trị của nó là $6.3563\ldots$. Ta giả sử rằng giá trị này bằng $0$, và theo dõi chứng minh cho đến khi nó gặp mâu thuẫn. Các dữ kiện là $n = 3$, $(\alpha_i) = (0, \sqrt2, -\sqrt2)$, $(\beta_i) = (2, 1, 1)$, $l = 1$ và $b = 2$. Ở đây $D_1 = -2$ và $D_2 = D_3 = 4$, nên $D = -32$. Số nguyên tố duy nhất cần tránh là $2$.

Với $p = 3$, các đa thức là $f_1$, $f_2$ trong @fig:dlwt-polynomials và $f_3(x) = -f_2(-x)$. Hệ thức đã giả sử cho
$$ J_1 = -(2F_1(0) + F_1(\sqrt2) + F_1(-\sqrt2)) = -230560, \qquad J_2, J_3 = -238592 \mp 29136\sqrt2 . $$
Tự đẳng cấu $\sqrt2 \mapsto -\sqrt2$ cố định $J_1$ và đổi chỗ $J_2$ với $J_3$. Tích là
$$ N = -12733443643064320 = (2!)^3 \cdot (-1591680455383040) . $$
Thừa số cuối cùng đồng dư với $1$ theo môđun $3$. Đồng dư thức dự đoán $(-1)^3 \cdot 2 \cdot (-32)^3 = 65536 \equiv 1$.

Các tích phân lại nói khác. Theo phép lấy tích phân số, chúng là $-1.852$, $2.840$, $-1.648$, với tích $8.67$. Với $p = 5$, hệ thức cho $N = (4!)^3 \cdot (-10565327879477146247374815625216)$, còn các tích phân có tích $5.90$. Nhưng một bội khác không của $(4!)^3 = 13824$ không thể bằng $5.90$. Vậy hệ thức là sai.
:::

Lập luận này cần đến phép lấy tích phân số. Cận trong chứng minh không cần đến nó: trên $[-\sqrt2, \sqrt2]$, ta có $\lvert x(x^2-2)\rvert \leq 1.0887$, và điều này cho $\lvert J_1J_2J_3\rvert \leq 32\,\bigl(2\sqrt2\,e^{\sqrt2}\bigr)^3 \cdot 1.0887^{3(p-1)}$. Tại $p = 7$, số này nhỏ hơn $240000$, còn $(6!)^3 = 373248000$. Hằng số thô của @lem:dlwt-small cần một số nguyên tố lớn hơn. @fig:dlwt-size cho thấy một cận kiểu này.

::: figure fig:dlwt-size {fig=t8-dlwt-size width=0.85}
Hai cận của $\lvert N\rvert$ trong @ex:dlwt-false-relation trên thang lôgarit. Cận trên dùng $\lvert x - \alpha_m\rvert \leq 2\sqrt2$ với mỗi thừa số. Nó nằm dưới $((p-1)!)^3$ kể từ $p = 67$.
:::

Các số $J_i$ nằm trong $\mathbb{Q}(\sqrt2)$. Với các số mũ khác, trường này có thể có bậc lớn. Một chương trình có thể tránh dùng trường đó. Đặt $g(x) = \prod_i(x - \alpha_i)$, một đa thức với hệ số hữu tỉ. Khi đó $J_i = \Psi(\alpha_i)$ với cùng một đa thức $\Psi$ có hệ số hữu tỉ, và $\prod_i\Psi(\alpha_i)$ là định thức của phép nhân với $\Psi$ trên $\mathbb{Q}[y]/(g)$. Hàm dưới đây tính định thức này.

```go file=examples/T8/hermite/dlwt_product.go region=norm
// NormMod returns the product of psi(a) over the zeros a of g, as the
// determinant of the multiplication by psi on Q[y]/(g). Index i belongs to y^i.
// The leading coefficient of g is 1, and psi has len(g)-1 coefficients.
func NormMod(psi, g []*big.Rat) *big.Rat {
    n := len(g) - 1
    m := mulRows(psi, g) // row i is y^i psi modulo g
    det := big.NewRat(1, 1)
    for c := range n {
        r := c
        for r < n && m[r][c].Sign() == 0 {
            r++
        }
        if r == n {
            return new(big.Rat)
        }
        if r != c {
            m[r], m[c] = m[c], m[r]
            det.Neg(det)
        }
        det.Mul(det, m[c][c])
        for r := c + 1; r < n; r++ {
            q := new(big.Rat).Quo(m[r][c], m[c][c])
            for j := c; j < n; j++ {
                m[r][j].Sub(m[r][j], new(big.Rat).Mul(q, m[c][j]))
            }
        }
    }
    return det
}
```

::: check chk:dlwt-proof
1. Với $C = 1 - 2[2]$, tính $D_1$, $D_2$, $D$ và $b$. Chứng minh tránh những số nguyên tố nào?
2. Tại sao trong @ex:dlwt-false-relation, $J_1$ là số hữu tỉ còn $J_2$ thì không?
3. Chứng minh dùng việc các số mũ liên hợp có hệ số bằng nhau ở chỗ nào?
:::
