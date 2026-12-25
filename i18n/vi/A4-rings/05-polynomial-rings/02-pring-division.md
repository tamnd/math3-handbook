---
title: Phép chia có dư
source: content/A4-rings/05-polynomial-rings/02-pring-division.md
source_hash: "4b59d4b7"
translator: agent
reviewed_by: ""
---

Các tập sách phổ thông chia các đa thức với hệ số thực, và A2 chia các đa thức trên một trường bất kỳ. Trên $\mathbb{Z}$ phép chia có thể thất bại: không có đa thức $q$ nào với hệ số nguyên làm cho $x^2 - 2xq$ có bậc nhỏ hơn $1$, vì hệ số cao nhất của $2xq$ là số chẵn. Vấn đề nằm ở hệ số cao nhất $2$ của số chia, vốn không khả nghịch. Mục này chỉ ra rằng một số chia monic luôn dùng được, trên mọi vành giao hoán.

## Phép chia cho một đa thức monic

::: theorem thm:pring-division (Phép chia cho một đa thức monic)
Cho $R$ là một vành giao hoán, và cho $g \in R[x]$ là một đa thức monic bậc $n \geq 0$. Với mọi $f$ trong $R[x]$ có duy nhất các đa thức $q$ và $r$ trong $R[x]$ với
$$ f = qg + r , \qquad r = 0 \text{ hoặc } \deg r < n . $$
Điều tương tự đúng khi hệ số cao nhất của $g$ là một phần tử khả nghịch của $R$.
:::

::: proof
Sự tồn tại, bằng quy nạp theo bậc của $f$. Nếu $f = 0$ hoặc $\deg f < n$, lấy $q = 0$ và $r = f$. Cho $\deg f = m \geq n$, với hệ số cao nhất $a$. Khi đó $f_1 = f - a x^{m - n} g$ không có số hạng bậc $m$, vì $g$ là monic. Vậy $f_1 = 0$ hoặc $\deg f_1 < m$. Theo quy nạp $f_1 = q_1 g + r$ với $r = 0$ hoặc $\deg r < n$, và $f = (a x^{m-n} + q_1) g + r$.

Tính duy nhất. Cho $qg + r = q'g + r'$, cả hai đều có số dư đúng loại. Khi đó $(q - q')g = r' - r$. Nếu $q \neq q'$, hệ số cao nhất của $(q - q')g$ là hệ số cao nhất của $q - q'$ nhân với $1$, nên nó khác không. Theo @prop:pring-degree vế trái có bậc ít nhất là $n$, còn vế phải bằng $0$ hoặc có bậc nhỏ hơn $n$. Vậy $q = q'$, và khi đó $r = r'$. Nếu hệ số cao nhất $u$ của $g$ là một phần tử khả nghịch, áp dụng kết quả cho đa thức monic $u^{-1}g$.
:::

::: lean thm:pring-division
:::

Chứng minh này là phép chia dài, như trong các tập sách phổ thông. Mỗi bước loại bỏ hạng tử cao nhất của số dư. @fig:pring-long-division trình bày các bước chia $x^4 + 3x + 1$ cho $x^2 - x + 2$.

::: figure fig:pring-long-division {fig=a4-pring-long-division width=0.85}
Phép chia dài $x^4 + 3x + 1$ cho $x^2 - x + 2$ trong $\mathbb{Z}[x]$. Mỗi hàng ô là một đa thức, với một cột cho mỗi lũy thừa của $x$. Mỗi hạng tử $x^2$, $x$ và $-1$ của thương loại bỏ một hạng tử cao nhất. Thương là $x^2 + x - 1$, và số dư là $3$.
:::

::: example ex:pring-long-division (Một phép chia trên các số nguyên)
Chia $f = x^4 + 3x + 1$ cho $g = x^2 - x + 2$ trong $\mathbb{Z}[x]$. Các bước là
$$ \begin{aligned} f - x^2 g &= x^3 - 2x^2 + 3x + 1 , \\ (x^3 - 2x^2 + 3x + 1) - x g &= -x^2 + x + 1 , \\ (-x^2 + x + 1) + g &= 3 . \end{aligned} $$
Vậy $f = (x^2 + x - 1) g + 3$. Mỗi hệ số của thương là một số nguyên, vì ta không bao giờ chia cho thứ gì khác ngoài hệ số cao nhất $1$.
:::

Gói `zpoly` chia theo cùng cách. Nó cho phép một số chia có hệ số cao nhất $1$ hoặc $-1$, các phần tử khả nghịch của $\mathbb{Z}$, và trả về một lỗi với mọi số chia khác:

```go file=examples/A4/zpoly/zpoly.go region=divmonic
// DivModMonic returns q and r with f = q g + r and deg r < deg g. The
// leading coefficient u of g must be 1 or -1. Each step removes the leading
// term of r with the multiple (lead r / u) x^(deg r - deg g) of g, and the
// quotient lead r / u is an integer because u is a unit of Z.
func DivModMonic(f, g Poly) (q, r Poly, err error) {
    if g.IsZero() || g.Lead().CmpAbs(big.NewInt(1)) != 0 {
        return Zero(), Zero(), ErrNotMonic
    }
    u := g.Lead()
    q, r = Zero(), f
    for !r.IsZero() && r.Deg() >= g.Deg() {
        a := new(big.Int).Mul(r.Lead(), u) // lead r / u, since u = 1/u
        t := Monomial(1, r.Deg()-g.Deg()).Scale(a)
        q = q.Add(t)
        r = r.Sub(t.Mul(g))
    }
    return q, r, nil
}
```

Trên một trường $F$ mọi đa thức khác không đều có hệ số cao nhất là một phần tử khả nghịch. Vậy $F[x]$ có phép chia có dư cho mọi $g$ khác không, và bậc là một hàm Euclid (@def:ufd-euclidean). Đây là cách Chương 4 đã chứng minh rằng $F[x]$ là một PID (@cor:ufd-polynomial-field). Vành $\mathbb{Z}[x]$ không phải một PID (@exr:ufd-zx-not-pid), nên không tồn tại hàm Euclid nào trên nó.

## Định lý về nghiệm và nhân tử trong một vành

Chia cho đa thức monic $x - c$. Số dư là một hằng số, và các tập sách phổ thông đã tìm được giá trị của nó (@thm:rft-remainder, @thm:rft-factor). Cùng chứng minh đó dùng được trên mọi vành giao hoán.

::: proposition prop:pring-factor-theorem (Định lý Bézout và định lý về nghiệm và nhân tử)
Cho $R$ là một vành giao hoán, $f \in R[x]$ và $c \in R$.

1. $f = (x - c)q + f(c)$ với một đa thức $q$ nào đó trong $R[x]$.
2. $x - c$ chia hết $f$ khi và chỉ khi $f(c) = 0$.
3. Hạt nhân của phép lấy giá trị tại $c$ là iđêan $(x - c)$, và $R[x]/(x - c) \cong R$.
:::

::: proof
Theo @thm:pring-division, $f = (x - c)q + r$ với $r$ là một hằng số. Phép lấy giá trị tại $c$ là một đồng cấu (@prop:pring-universal), nên $f(c) = 0 \cdot q(c) + r = r$. Đây là phần 1, và phần 2 suy ra từ nó. Hạt nhân của phép lấy giá trị gồm các $f$ với $f(c) = 0$, tức là các bội của $x - c$ theo phần 2. Ánh xạ là toàn ánh, vì một hằng số $a$ đi tới $a$. Định lý đẳng cấu thứ nhất (@thm:rquo-first-isomorphism) cho phần 3.
:::

::: lean prop:pring-factor-theorem
:::

## Có bao nhiêu nghiệm

Chương 3 đã chứng minh rằng một đa thức khác không trên một miền nguyên có không quá số nghiệm bằng bậc của nó (@prop:idom-roots). Định lý về nghiệm và nhân tử cho một dạng mạnh hơn.

::: theorem thm:pring-roots (Nghiệm và nhân tử tuyến tính)
Cho $R$ là một miền nguyên, và cho $f \in R[x]$ khác không có bậc $n$. Nếu $c_1, \dots, c_k$ là các nghiệm phân biệt của $f$ trong $R$, thì
$$ (x - c_1)(x - c_2) \cdots (x - c_k) \text{ chia hết } f . $$
Vậy $f$ có nhiều nhất $n$ nghiệm trong $R$.
:::

::: proof
Quy nạp theo $k$. Với $k = 1$ đây là @prop:pring-factor-theorem. Cho $k \geq 2$. Viết $f = (x - c_1)q$. Với $j \geq 2$,
$$ 0 = f(c_j) = (c_j - c_1) q(c_j) , $$
và $c_j - c_1 \neq 0$. Vì $R$ là một miền nguyên, $q(c_j) = 0$. Vậy $c_2, \dots, c_k$ là $k - 1$ nghiệm phân biệt của $q$, và theo quy nạp $(x - c_2) \cdots (x - c_k)$ chia hết $q$. Khi đó tích của cả $k$ nhân tử chia hết $f$. Tích này là monic bậc $k$, nên các bội khác không của nó có bậc ít nhất là $k$ theo @prop:pring-degree. Vậy $k \leq n$.
:::

::: lean thm:pring-roots
:::

Giả thiết miền nguyên là cần thiết. Trong $\mathbb{Z}/8$, đa thức $x^2 - 1$ có bốn nghiệm $1, 3, 5, 7$ (@fig:pring-roots-z8). Nó cũng có hai phân tích khác nhau thành các nhân tử tuyến tính monic,
$$ x^2 - 1 = (x - 1)(x + 1) = (x - 3)(x + 3) , $$
vì $9 = 1$ trong $\mathbb{Z}/8$. Và $(x - 1)(x - 3) = x^2 + 4x + 3$ không chia hết $x^2 - 1$: cả hai đều là monic bậc $2$, và chúng khác nhau.

::: figure fig:pring-roots-z8 {fig=a4-pring-roots-z8 width=0.8}
Các giá trị của $x^2 - 1$ tại tám phần tử của $\mathbb{Z}/8$, dưới dạng các cột cao từ $0$ đến $7$. Bốn điểm được đánh dấu $1, 3, 5, 7$ là nghiệm. Một đa thức bậc $2$ trên một miền nguyên có nhiều nhất hai nghiệm.
:::

Trên $\mathbb{F}_p$ định lý cho một công thức tích. Mỗi $a$ trong $\mathbb{F}_p$ là một nghiệm của $x^p - x$ theo định lý nhỏ Fermat. Vậy tích của $p$ nhân tử $x - a$ chia hết $x^p - x$. Cả hai đều là monic bậc $p$, nên
$$ x^p - x = \prod_{a \in \mathbb{F}_p} (x - a) . $$ {#eq:pring-fermat-product}
Đây là một đồng nhất thức đa thức, không chỉ là một đồng nhất thức giữa các hàm. @exr:pring-lagrange rút ra định lý Wilson từ nó.

::: pitfall pit:pring-function (Một đa thức không phải là hàm của nó)
Trên $\mathbb{F}_2$ các đa thức $x^2 + x$ và $0$ cho cùng một hàm, vì cả hai đều bằng $0$ tại $0$ và tại $1$. Chúng là các đa thức khác nhau. Trên một miền nguyên vô hạn điều này không thể xảy ra: nếu $f$ và $g$ trùng nhau tại vô hạn điểm, thì $f - g$ có vô hạn nghiệm, nên $f - g = 0$ theo @thm:pring-roots.
:::

::: check chk:pring-division
1. Chia $x^3 + 2x + 5$ cho $x - 2$ trong $\mathbb{Z}[x]$, và kiểm tra số dư bằng @prop:pring-factor-theorem.
2. Chia $3x^3 + x$ cho $x^2 + 1$ trong $(\mathbb{Z}/4)[x]$.
3. Tìm các nghiệm của $x^2 - 4$ trong $\mathbb{Z}/12$, và viết $x^2 - 4$ thành tích các nhân tử tuyến tính monic theo hai cách khác nhau.
:::
