---
title: Vành đa thức
source: content/A4-rings/05-polynomial-rings/01-pring-polynomials.md
source_hash: "898d0b5e"
translator: agent
reviewed_by: ""
---

Chương 1 đã gặp vành $R[x]$ các đa thức với hệ số trong một vành giao hoán $R$, với quy tắc nhân @eq:rng-poly-product. Mục này làm định nghĩa trở nên chính xác, và nghiên cứu bậc, các phần tử khả nghịch và các đồng cấu đi ra từ $R[x]$. Trong chương này mọi vành đều giao hoán và có $1$.

## Đa thức như các dãy

Chữ $x$ là gì? Ở trường phổ thông nó đại diện cho một số. Nhưng trên $\mathbb{F}_p$ đa thức $x^p - x$ bằng không tại mọi điểm, theo định lý nhỏ Fermat (@cor:idom-fermat), và ta không muốn $x^p - x$ là đa thức không. Vậy một đa thức không phải là một hàm. Nó là danh sách các hệ số của nó.

::: definition def:pring-polynomial-ring (Vành đa thức)
Cho $R$ là một vành giao hoán. **Vành đa thức** $R[x]$ là tập các dãy $(a_0, a_1, a_2, \dots)$ các phần tử của $R$ chỉ có hữu hạn $a_i \neq 0$. Tổng được lấy theo từng số hạng. Tích của $(a_i)$ và $(b_j)$ là $(c_k)$ với
$$ c_k = \sum_{i + j = k} a_i b_j = a_0 b_k + a_1 b_{k-1} + \dots + a_k b_0 . $$
:::

::: lean def:pring-polynomial-ring
:::

Các tiên đề vành được kiểm tra trực tiếp. Tổng cho mỗi $c_k$ là hữu hạn, và chỉ có hữu hạn $c_k$ khác không. Phần tử không là $(0, 0, \dots)$ và phần tử đơn vị là $(1, 0, 0, \dots)$. Về tính kết hợp, hệ số chỉ số $k$ trong cả $(fg)h$ và $f(gh)$ đều là tổng các $a_i b_j c_l$ trên $i + j + l = k$. Phép nhân giao hoán vì $R$ giao hoán.

Đặt $x = (0, 1, 0, 0, \dots)$. Quy tắc nhân cho $x^n = (0, \dots, 0, 1, 0, \dots)$ với số $1$ ở chỉ số $n$. Đồng nhất $a$ trong $R$ với $(a, 0, 0, \dots)$, như Chương 1 đã làm. Khi đó
$$ (a_0, a_1, \dots, a_m, 0, \dots) = a_0 + a_1 x + \dots + a_m x^m , $$
và ta trở lại cách viết thông thường. Hai đa thức bằng nhau khi và chỉ khi chúng có cùng các hệ số. Phép nhân trong định nghĩa chính là quy tắc @eq:rng-poly-product. @fig:pring-coefficients biểu diễn nó dưới dạng một bảng.

::: figure fig:pring-coefficients {fig=a4-pring-coefficients width=0.85}
Tích $(1 + 2x + 3x^2)(4 + 5x)$. Trái: các hệ số của nhân tử thứ nhất dọc theo cạnh trên và của nhân tử thứ hai dọc theo cạnh bên, và mỗi ô chứa tích của hàng và cột của nó. Phải: các tổng trên các dải xiên giữa các đường nét đứt cho các hệ số $4, 13, 22, 15$ của tích.
:::

::: example ex:pring-coefficients (Một tích tính bằng bảng)
Trong $\mathbb{Z}[x]$, $(1 + 2x + 3x^2)(4 + 5x)$ có các hệ số
$$ c_0 = 1 \cdot 4 = 4, \quad c_1 = 1 \cdot 5 + 2 \cdot 4 = 13, \quad c_2 = 2 \cdot 5 + 3 \cdot 4 = 22, \quad c_3 = 3 \cdot 5 = 15 . $$
Trong $(\mathbb{Z}/6)[x]$ cùng tích đó là $4 + x + 4x^2 + 3x^3$. Trong $(\mathbb{Z}/5)[x]$ nó là $4 + 3x + 2x^2$, và bậc giảm, vì hệ số cao nhất $15$ bằng $0$ modulo $5$.
:::

Gói `zpoly` lưu một đa thức trên $\mathbb{Z}$ dưới dạng lát cắt các hệ số của nó, hệ số tự do đứng đầu. Các hệ số là số nguyên của gói `math/big`, nên không tích nào bị tràn số. Phép nhân là vòng lặp kép của định nghĩa:

```go file=examples/A4/zpoly/zpoly.go region=mul
// Mul returns f g. The coefficient of x^k in f g is the sum of a_i b_j over
// i + j = k, the convolution of the two rows of coefficients.
func (f Poly) Mul(g Poly) Poly {
    if f.IsZero() || g.IsZero() {
        return Zero()
    }
    c := make([]*big.Int, len(f.c)+len(g.c)-1)
    for k := range c {
        c[k] = new(big.Int)
    }
    t := new(big.Int)
    for i, a := range f.c {
        for j, b := range g.c {
            c[i+j].Add(c[i+j], t.Mul(a, b))
        }
    }
    return Poly{trim(c)}
}
```

## Bậc và các phần tử khả nghịch

Bậc của một đa thức khác không $f = a_0 + \dots + a_m x^m$ với $a_m \neq 0$ là $m$, và $a_m$ là hệ số cao nhất của nó. Một đa thức là monic khi hệ số cao nhất của nó bằng $1$. Ta không gán bậc cho đa thức không. Gói dùng $-1$ cho nó.

::: proposition prop:pring-degree (Bậc của một tổng và một tích)
Cho $f$ và $g$ là các đa thức khác không trong $R[x]$ với các hệ số cao nhất $a$ và $b$.

1. Nếu $f + g \neq 0$, thì $\deg(f + g) \leq \max(\deg f, \deg g)$.
2. Nếu $fg \neq 0$, thì $\deg(fg) \leq \deg f + \deg g$. Hệ số của $x^{\deg f + \deg g}$ trong $fg$ là $ab$.
3. Nếu $ab \neq 0$, thì $\deg(fg) = \deg f + \deg g$. Điều này đúng với mọi $f$ và $g$ khác không khi $R$ là một miền nguyên, và khi đó $R[x]$ là một miền nguyên.
:::

::: proof
Đặt $m = \deg f$ và $n = \deg g$. Mọi hệ số có chỉ số lớn hơn $\max(m, n)$ đều bằng không trong $f$ và trong $g$, nên nó bằng không trong $f + g$. Trong tích, $c_k$ là tổng các số hạng $a_i b_j$ với $i + j = k$. Với $k > m + n$, mỗi số hạng có $i > m$ hoặc $j > n$, nên nó bằng không. Với $k = m + n$, số hạng duy nhất có thể khác không là $a_m b_n = ab$. Điều này cho phần 1 và phần 2. Phần 3 suy ra từ phần 2. Trong một miền nguyên, $ab \neq 0$ khi $a \neq 0$ và $b \neq 0$, nên $fg \neq 0$.
:::

::: lean prop:pring-degree
:::

Trên một vành có ước của không, bậc có thể giảm: trong $(\mathbb{Z}/6)[x]$, $(2x + 1)(3x + 1) = 6x^2 + 5x + 1 = 5x + 1$.

::: proposition prop:pring-units (Các phần tử khả nghịch của một vành đa thức)
Cho $R$ là một miền nguyên. Khi đó các phần tử khả nghịch của $R[x]$ là các đa thức hằng $a$ với $a \in R^{\times}$. Vậy $R[x]^{\times} = R^{\times}$.
:::

::: proof
Một phần tử khả nghịch $a$ của $R$ là một phần tử khả nghịch của $R[x]$, với cùng nghịch đảo. Ngược lại, cho $fg = 1$ trong $R[x]$. Khi đó $f \neq 0$ và $g \neq 0$, và @prop:pring-degree cho $\deg f + \deg g = \deg 1 = 0$. Vậy $f = a$ và $g = b$ là các hằng số, và $ab = 1$ trong $R$.
:::

::: lean prop:pring-units
:::

Vậy các phần tử khả nghịch của $\mathbb{Z}[x]$ là $\pm 1$, và các phần tử khả nghịch của $F[x]$ là các hằng số khác không, như trong A2. Giả thiết miền nguyên là cần thiết: Chương 1 đã tìm thấy $(2x + 1)^2 = 1$ trong $(\mathbb{Z}/4)[x]$. @exr:pring-nilpotent-units tìm mọi phần tử khả nghịch của $R[x]$ với mọi vành giao hoán $R$.

## Các ánh xạ đi ra từ một vành đa thức

Một đồng cấu đi ra từ $R[x]$ được xác định bởi tác động của nó trên $R$ và bởi ảnh của $x$. Và mọi cách chọn ảnh của $x$ đều được phép.

::: proposition prop:pring-universal (Tính chất phổ dụng của R[x])
Cho $\varphi : R \to S$ là một đồng cấu giữa các vành giao hoán, và cho $s \in S$. Có đúng một đồng cấu vành $\Phi : R[x] \to S$ với $\Phi(a) = \varphi(a)$ với $a \in R$ và $\Phi(x) = s$. Nó là
$$ \Phi(a_0 + a_1 x + \dots + a_m x^m) = \varphi(a_0) + \varphi(a_1) s + \dots + \varphi(a_m) s^m . $$
:::

::: proof
Một đồng cấu $\Phi$ có hai tính chất trên thỏa $\Phi(a_i x^i) = \Phi(a_i)\Phi(x)^i = \varphi(a_i) s^i$, và nó bảo toàn tổng. Vậy nó phải được cho bởi công thức, và có nhiều nhất một đồng cấu như vậy. Bây giờ định nghĩa $\Phi$ bằng công thức. Nó bảo toàn tổng, và $\Phi(1) = \varphi(1) = 1$. Với tích của $f = \sum a_i x^i$ và $g = \sum b_j x^j$,
$$ \Phi(f)\Phi(g) = \sum_{i, j} \varphi(a_i)\varphi(b_j) s^{i + j} = \sum_k \Big( \sum_{i + j = k} \varphi(a_i b_j) \Big) s^k = \Phi(fg) . $$
Bước đầu tiên dùng $s^i \varphi(b_j) = \varphi(b_j) s^i$, nên nó cần $S$ giao hoán.
:::

::: lean prop:pring-universal
:::

Ta viết $f(s)$ cho $\Phi(f)$ khi $\varphi$ đã rõ. Mệnh đề này cho phần lớn các đồng cấu của tập sách này.

::: example ex:pring-universal (Các ánh xạ xác định bởi giá trị của x)
1. Với $c \in R$, ánh xạ $R[x] \to R$, $f \mapsto f(c)$, là phép lấy giá trị tại $c$ (Chương 1). Ở đây $S = R$, $\varphi$ là ánh xạ đồng nhất, và $s = c$.
2. Phép rút gọn modulo một số nguyên tố $p$ là ánh xạ $\mathbb{Z}[x] \to \mathbb{F}_p[x]$ rút gọn từng hệ số. Ở đây $\varphi : \mathbb{Z} \to \mathbb{F}_p[x]$ là phép rút gọn, và $s = x$. Ta viết $\bar f$ cho ảnh của $f$. @sec:pring-gauss-lemma dùng ánh xạ này.
3. Ánh xạ $f(x) \mapsto f(x + 1)$ từ $R[x]$ vào $R[x]$ đến từ $s = x + 1$. Ánh xạ $f(x) \mapsto f(x - 1)$ hoàn tác nó, nên nó là một tự đẳng cấu của $R[x]$. Chương 6 dùng nó để kiểm tra tính bất khả quy của đa thức.
4. Ánh xạ $\mathbb{Z}[x] \to \mathbb{C}$ với $x \mapsto i$ có ảnh $\mathbb{Z}[i]$. Hạt nhân của nó là $(x^2 + 1)$, nên $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$ theo định lý đẳng cấu thứ nhất (@thm:rquo-first-isomorphism).
:::

::: check chk:pring-polynomials
1. Tính $(2 + x + 3x^2)(1 + 4x)$ trong $\mathbb{Z}[x]$, trong $(\mathbb{Z}/6)[x]$ và trong $(\mathbb{Z}/3)[x]$, và cho biết bậc của mỗi tích.
2. Tìm một đa thức bậc $1$ trong $(\mathbb{Z}/9)[x]$ là một phần tử khả nghịch.
3. Cho $\Phi : \mathbb{Q}[x] \to \mathbb{R}$ gửi $x$ tới $\sqrt 2$. $x^2 - 2$ có thuộc hạt nhân không? $x - 2$ thì sao?
:::
