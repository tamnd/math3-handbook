---
title: Nội dung và đa thức nguyên bản
source: content/A4-rings/05-polynomial-rings/04-pring-content.md
source_hash: "991a4d4b"
translator: agent
reviewed_by: ""
---

Đa thức $12x^2 + 18x + 6$ có nhân tử chung $6$ trong các hệ số của nó, và $12x^2 + 18x + 6 = 6(2x^2 + 3x + 1)$. Nhân tử $6$ là một hằng số, và trên $\mathbb{Q}$ nó là một phần tử khả nghịch. Trên $\mathbb{Z}$ thì không: trong $\mathbb{Z}[x]$ phân tích thành các phần tử bất khả quy là $2 \cdot 3 \cdot (2x + 1)(x + 1)$, với hai nhân tử hằng. Mục này tách phần hằng của một đa thức trên một UFD.

Từ đây đến hết chương, $R$ là một UFD và $K = \operatorname{Frac} R$ là trường các thương của nó. Các trường hợp chính là $R = \mathbb{Z}$ với $K = \mathbb{Q}$, và $R = F[t]$ với $K = F(t)$.

## Nội dung

Trong một UFD mọi tập hữu hạn phần tử đều có một ước chung lớn nhất, duy nhất sai khác phần tử liên kết (@sec:ufd-ufd). Viết mỗi phần tử thành một phần tử khả nghịch nhân với một tích các phần tử nguyên tố, cho phép số mũ $0$. Khi đó ước chung lớn nhất lấy số mũ nhỏ nhất của mỗi phần tử nguyên tố.

::: definition def:pring-content (Nội dung)
Cho $f = a_0 + a_1 x + \dots + a_n x^n$ là một đa thức khác không trong $R[x]$. **Nội dung** của $f$, ký hiệu $\operatorname{cont}(f)$, là một ước chung lớn nhất của các hệ số $a_0, \dots, a_n$.
:::

::: lean def:pring-content
:::

Nội dung được xác định sai khác phần tử liên kết. Trong $\mathbb{Z}[x]$ ta chọn dấu sao cho $f / \operatorname{cont}(f)$ có hệ số cao nhất dương, và đây là giá trị mà gói `zpoly` trả về. Vậy $\operatorname{cont}(12x^2 + 18x + 6) = 6$ và $\operatorname{cont}(-6x^2 + 4) = -2$.

::: definition def:pring-primitive (Đa thức nguyên bản)
Một đa thức khác không $f$ trong $R[x]$ là một **đa thức nguyên bản** khi nội dung của nó là một phần tử khả nghịch. Một cách tương đương, không phần tử nguyên tố nào của $R$ chia hết mọi hệ số của $f$.
:::

::: lean def:pring-primitive
:::

Hai dạng này trùng nhau, vì một nội dung không khả nghịch có một nhân tử nguyên tố, và phần tử nguyên tố đó chia hết mọi hệ số. Mọi đa thức monic đều nguyên bản. Trên một trường mọi phần tử khác không đều khả nghịch, nên mọi đa thức khác không đều nguyên bản, và khái niệm này không cho gì cả.

::: example ex:pring-primitive (Nguyên bản và không nguyên bản)
1. Trong $\mathbb{Z}[x]$, $2x^2 + 3x + 1$ và $6x^2 + 10x + 15$ là nguyên bản. Đa thức thứ hai không có hệ số nào bằng $\pm 1$, và mỗi hai hệ số của nó có chung một số nguyên tố, nhưng không số nguyên tố nào chia hết cả ba.
2. Trong $\mathbb{Z}[x]$, $4x + 6$ không nguyên bản. Nội dung của nó là $2$.
3. Trong $R[y]$ với $R = \mathbb{Q}[x]$, đa thức $x y^2 + x^2 y + x$ có nội dung $x$, và $y^2 + x y + 1$ là nguyên bản.
:::

## Phần nguyên bản

::: proposition prop:pring-content-primitive (Nội dung nhân với một đa thức nguyên bản)
Mọi $f$ khác không trong $R[x]$ là một tích $f = c f_1$ với $c = \operatorname{cont}(f)$ trong $R$ và $f_1$ nguyên bản. Nếu cũng có $f = d g_1$ với $d \in R$ và $g_1$ nguyên bản, thì $d = uc$ và $g_1 = u^{-1} f_1$ với một phần tử khả nghịch $u$ của $R$.
:::

::: proof
Nội dung $c$ chia hết mỗi hệ số $a_i$, nên $a_i = c b_i$ với $b_i \in R$, và $f = c f_1$ với $f_1 = \sum b_i x^i$. Với mỗi phần tử nguyên tố $p$, số mũ nhỏ nhất của $p$ trong các $a_i$ bằng số mũ của nó trong $c$ cộng với số mũ nhỏ nhất của nó trong các $b_i$. Hai số đầu bằng nhau theo cách chọn $c$, nên số mũ nhỏ nhất trong các $b_i$ bằng $0$. Vậy không phần tử nguyên tố nào chia hết mọi $b_i$, và $f_1$ là nguyên bản.

Bây giờ cho $f = d g_1$ với $g_1$ nguyên bản. Cùng cách đếm số mũ đó, với $d$ thay cho $c$, chỉ ra rằng $d$ là một ước chung lớn nhất của các hệ số của $f$. Vậy $d \sim c$ (@def:ufd-associates), chẳng hạn $d = uc$. Khi đó $c f_1 = uc g_1$, và vì $R[x]$ là một miền nguyên, $f_1 = u g_1$.
:::

::: lean prop:pring-content-primitive
:::

Ta gọi $f_1$ là *phần nguyên bản* của $f$. Nó duy nhất sai khác một phần tử khả nghịch của $R$. @fig:pring-content biểu diễn cách tách cho $12x^2 + 18x + 6$.

::: figure fig:pring-content {fig=a4-pring-content width=0.85}
Đa thức $12x^2 + 18x + 6$ như một hàng ba ô hệ số, được tách thành nội dung $6$ và hàng $2, 3, 1$ của phần nguyên bản. Mỗi hệ số được vẽ bằng các thừa số nguyên tố của nó: các thừa số $2$ và $3$ chung cho cả ba ô chuyển sang nội dung, và phần còn lại ở lại trong phần nguyên bản.
:::

Cách tách tương tự dùng được cho một đa thức có hệ số trong $K$. Trước hết khử mẫu, sau đó rút nội dung ra.

::: proposition prop:pring-content-fraction (Đa thức trên trường các thương)
Mọi $h$ khác không trong $K[x]$ là một tích $h = c f_1$ với $c \in K$, $c \neq 0$, và $f_1$ là một đa thức nguyên bản trong $R[x]$. Nếu cũng có $h = d g_1$ với $d \in K$ và $g_1$ nguyên bản trong $R[x]$, thì $d = uc$ và $g_1 = u^{-1} f_1$ với một phần tử khả nghịch $u$ của $R$.
:::

::: proof
Cho $b \in R$ là tích các mẫu số của các hệ số của $h$. Khi đó $bh$ thuộc $R[x]$, và @prop:pring-content-primitive cho $bh = c' f_1$. Vậy $h = (c'/b) f_1$. Về tính duy nhất, cho $c f_1 = d g_1$, và viết $d/c = s/t$ với $s, t \in R$ khác không. Khi đó $t f_1 = s g_1$ trong $R[x]$. Cả hai vế đều là một phần tử của $R$ nhân với một đa thức nguyên bản, nên $s = ut$ với một phần tử khả nghịch $u$ của $R$ theo @prop:pring-content-primitive. Khi đó $d/c = u$, và $f_1 = u g_1$.
:::

::: lean prop:pring-content-fraction
:::

::: example ex:pring-content-fraction (Khử mẫu)
Cho $h = \tfrac12 x^2 - \tfrac13 x + \tfrac56$ trong $\mathbb{Q}[x]$. Nhân với $6$ để được $3x^2 - 2x + 5$, vốn nguyên bản. Vậy $h = \tfrac16 (3x^2 - 2x + 5)$. Với $k = \tfrac43 x + 2$, nhân với $3$ để được $4x + 6 = 2(2x + 3)$, nên $k = \tfrac23 (2x + 3)$.
:::

## Tính nội dung

Trên $\mathbb{Z}$ nội dung là một ước chung lớn nhất của các hệ số, được tính từng hệ số một bằng thuật toán Euclid của F1.

::: algorithm alg:pring-content (Nội dung và phần nguyên bản trên các số nguyên)
1. $c \gets 0$
2. với mỗi hệ số $a_i$ của $f$
3. | $c \gets \gcd(c, \lvert a_i \rvert)$
4. nếu hệ số cao nhất của $f$ âm
5. | $c \gets -c$
6. trả về $c$ và đa thức có các hệ số $a_i / c$
:::

Ước chung lớn nhất đầu tiên là $\gcd(0, \lvert a_0 \rvert) = \lvert a_0 \rvert$, nên vòng lặp không cần một khởi đầu đặc biệt. Mỗi phép chia ở bước 6 là chia hết. Gói `zpoly` làm theo các bước:

```go file=examples/A4/zpoly/zpoly.go region=content
// Content returns the content of f: the gcd of its coefficients, with the
// sign of the leading coefficient, so that f = Content(f) PrimitivePart(f)
// and the primitive part has a positive leading coefficient. The content of
// the zero polynomial is 0.
func Content(f Poly) *big.Int {
    g := new(big.Int)
    for _, a := range f.c {
        g.GCD(nil, nil, g, new(big.Int).Abs(a))
    }
    if !f.IsZero() && f.Lead().Sign() < 0 {
        g.Neg(g)
    }
    return g
}

// PrimitivePart returns f / Content(f), and 0 for the zero polynomial.
func PrimitivePart(f Poly) Poly {
    if f.IsZero() {
        return Zero()
    }
    c := Content(f)
    d := make([]*big.Int, len(f.c))
    for i, a := range f.c {
        d[i] = new(big.Int).Quo(a, c) // exact: c divides each coefficient
    }
    return Poly{d}
}

// IsPrimitive reports whether the gcd of the coefficients of f is 1.
func IsPrimitive(f Poly) bool { return Content(f).CmpAbs(big.NewInt(1)) == 0 }
```

::: check chk:pring-content
1. Tìm nội dung và phần nguyên bản của $15x^3 - 25x + 10$ và của $-8x^2 - 12$ trong $\mathbb{Z}[x]$.
2. Viết $\tfrac23 x^2 + \tfrac49 x - 2$ dưới dạng $c f_1$ với $c \in \mathbb{Q}$ và $f_1$ nguyên bản trong $\mathbb{Z}[x]$.
3. $2x + 4$ có nguyên bản trong $\mathbb{Q}[x]$ không? Trong $\mathbb{Z}[x]$ thì sao?
:::
