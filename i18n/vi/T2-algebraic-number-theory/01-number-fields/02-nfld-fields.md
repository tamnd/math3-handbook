---
title: "Trường số"
source: content/T2-algebraic-number-theory/01-number-fields/02-nfld-fields.md
source_hash: "f77bce9c"
translator: agent
reviewed_by: ""
---

Các số $a + b\sqrt{-26}$ với $a$ và $b$ hữu tỉ tạo thành một trường có số chiều $2$ trên $\mathbb{Q}$. Các phương trình bậc cao hơn dẫn đến các trường có số chiều lớn hơn.

::: definition def:nfld-number-field (Trường số)
Một **trường số** là một trường $K$ chứa $\mathbb{Q}$ và có số chiều hữu hạn như một không gian vectơ trên $\mathbb{Q}$. Số chiều $n = [K : \mathbb{Q}]$ là bậc của $K$.
:::

::: lean def:nfld-number-field
:::

Một trường số bậc $2$ là một *trường bậc hai*, và một trường số bậc $3$ là một *trường bậc ba*. Theo A5, @thm:fext-finite-algebraic, mọi phần tử $\alpha$ của $K$ là đại số trên $\mathbb{Q}$, và bậc của đa thức tối tiểu $m_\alpha$ của nó chia hết $n$. Trong một trường bậc ba, bậc này là $1$ hoặc $3$, nên mỗi phần tử nằm ngoài $\mathbb{Q}$ sinh ra trường.

Định nghĩa không đặt $K$ vào trong các số phức. Điều này là quan trọng: trường $\mathbb{Q}[x]/(x^3 - 2)$ nằm trong $\mathbb{C}$ theo ba cách, và không cách nào tốt hơn các cách khác. Khi ta viết $\mathbb{Q}(\sqrt[3]{2})$ hay $\mathbb{Q}(i)$, ta gọi tên một bản sao như vậy.

## Một phần tử sinh là đủ

Vì $\mathbb{Q}$ có đặc số $0$, mọi mở rộng hữu hạn của $\mathbb{Q}$ đều tách được (A5, @thm:sepn-char-zero). Vậy định lý phần tử nguyên thủy áp dụng được cho mỗi trường số $K$ (A5, @thm:sepn-primitive-element), và $K = \mathbb{Q}(\theta)$ với một $\theta \in K$ nào đó. Đặt $f = m_\theta$, có bậc $n$. Theo A5, @thm:fext-simple-structure, các số $1, \theta, \dots, \theta^{n-1}$ tạo thành một cơ sở của $K$ trên $\mathbb{Q}$, và
$$ \mathbb{Q}[x]/(f) \cong K, \qquad u(x) + (f) \mapsto u(\theta) . $$ {#eq:nfld-presentation}
Vậy một trường số được cho bởi một đa thức bất khả quy. Bảng dưới đây cho bốn trường sẽ trở lại trong cuốn sách này.

| Trường | $f(x)$ | $n$ | Một cơ sở trên $\mathbb{Q}$ |
| --- | --- | --- | --- |
| $\mathbb{Q}(\sqrt 2)$ | $x^2 - 2$ | 2 | $1, \sqrt 2$ |
| $\mathbb{Q}(i)$ | $x^2 + 1$ | 2 | $1, i$ |
| $\mathbb{Q}(\sqrt[3]{2})$ | $x^3 - 2$ | 3 | $1, \sqrt[3]{2}, \sqrt[3]{4}$ |
| $\mathbb{Q}(\zeta_5)$ | $x^4 + x^3 + x^2 + x + 1$ | 4 | $1, \zeta_5, \zeta_5^2, \zeta_5^3$ |

Ở đây $\zeta_5 = e^{2\pi i/5}$, và đa thức cuối cùng bất khả quy theo A5, @thm:cycl-irreducible. Như các tập điểm, bốn trường trông khác nhau. Các số $a + b\sqrt 2$ nằm trên đường thẳng thực và trù mật trong nó, còn các số $a + bi$ trù mật trong mặt phẳng. Trường $\mathbb{Q}(\sqrt[3]{2})$ cũng nằm trên đường thẳng thực, nhưng hai bản sao khác của nó trong $\mathbb{C}$ thì không. @sec:nfld-embeddings vẽ những hình cho thấy mọi bản sao cùng một lúc.

::: example ex:nfld-sqrt23 (Một trường có hai căn bậc hai)
Trường $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có bậc $4$, và $\theta = \sqrt 2 + \sqrt 3$ sinh ra nó. Từ $\theta^2 = 5 + 2\sqrt 6$ ta được $(\theta^2 - 5)^2 = 24$, nên $\theta$ là một nghiệm của
$$ f(x) = x^4 - 10x^2 + 1 . $$
Đây là đa thức tối tiểu của $\theta$ (A5, @ex:fext-minpoly-sqrt23). Các phần tử sinh cũ là các đa thức theo phần tử sinh mới: $\theta^3 = 11\sqrt 2 + 9\sqrt 3$, nên
$$ \sqrt 2 = \tfrac12(\theta^3 - 9\theta), \qquad \sqrt 3 = \tfrac12(11\theta - \theta^3) . $$
:::

## Tính toán trong một trường số

Theo @eq:nfld-presentation, một chương trình lưu một phần tử của $K$ dưới dạng một đa thức $u$ có bậc nhỏ hơn $n$ với hệ số hữu tỉ. Tích là một tích của các đa thức, được rút gọn modulo $f$. Nghịch đảo đến từ thuật toán Euclid cho $f$ và $u$.

::: algorithm alg:nfld-arithmetic (Số học trong $\mathbb{Q}(\theta) = \mathbb{Q}[x]/(f)$)
Đầu vào: $f$ monic và bất khả quy có bậc $n$, và $u, v \in \mathbb{Q}[x]$ có bậc nhỏ hơn $n$.

1. tích: nhân $u$ với $v$, và trả về số dư của $uv$ khi chia cho $f$
2. nghịch đảo, với $u \neq 0$: đặt $(r_0, t_0) = (f, 0)$ và $(r_1, t_1) = (u, 1)$
3. | chừng nào $r_1$ không là hằng: cho $q$ và $r$ là thương và số dư của $r_0$ khi chia cho $r_1$, và thay $(r_0, t_0), (r_1, t_1)$ bằng $(r_1, t_1), (r, t_0 - qt_1)$
4. | trả về $t_1/r_1$
5. đa thức tối tiểu: viết $1, u, u^2, \dots$ thành các vectơ trong $\mathbb{Q}^n$, tìm $k$ nhỏ nhất sao cho $u^k = \sum_{i < k} c_iu^i$, và trả về $x^k - \sum_{i < k} c_ix^i$
:::

::: lean alg:nfld-arithmetic
:::

Tại mỗi thời điểm $r_0 - t_0u$ và $r_1 - t_1u$ là các bội của $f$. Điều này đúng lúc bắt đầu, và bước 3 giữ nó. Các số dư có bậc giảm dần, và ước chung lớn nhất của chúng là $\gcd(f, u) = 1$, vì $f$ bất khả quy và $u$ có bậc nhỏ hơn. Vậy vòng lặp kết thúc với một hằng $r_1 \neq 0$, và khi đó $t_1u = r_1$ trong $K$. Bước 5 dừng tại một $k \leq n$ nào đó, và nó trả về đa thức monic có bậc nhỏ nhất nhận $u(\theta)$ làm nghiệm, chính là đa thức tối tiểu (A5, @prop:fext-minpoly-unique).

```go file=examples/T2/nfld/nfld.go region=inverse
// Inverse returns the inverse of u. At each step r0 - t0*u and r1 - t1*u are
// multiples of F, and the degree of r1 falls until r1 is a constant c != 0.
func (k Field) Inverse(u Poly) (Poly, error) {
    r0, r1 := k.F, u
    t0, t1 := Poly(nil), NewPoly(1)
    for len(r1) > 1 {
        q, r := r0.DivMod(r1)
        r0, r1 = r1, r
        t0, t1 = t1, t0.AddMul(big.NewRat(-1, 1), q.Mul(t1))
    }
    if len(r1) == 0 {
        return nil, errors.New("nfld: u is 0, or F is not irreducible")
    }
    return Poly(nil).AddMul(new(big.Rat).Inv(r1[0]), t1), nil
}
```

::: example ex:nfld-cbrt10-inverse (Một nghịch đảo có mẫu số)
Cho $\theta = \sqrt[3]{10}$ và $u = \theta - 1$. Ở đây một phép chia là đủ: $x^3 - 10 = (x - 1)(x^2 + x + 1) - 9$. Vậy $(\theta - 1)(\theta^2 + \theta + 1) = 9$, và
$$ \frac{1}{\theta - 1} = \frac{1 + \theta + \theta^2}{9} . $$
Ba lần số này là $b = (1 + \theta + \theta^2)/3 = 3/(\theta - 1)$. Nó trở lại trong mục sau với một điều bất ngờ.
:::

::: check chk:nfld-fields
1. Một trường bậc ba có chứa $\sqrt 2$ không?
2. Tính $\theta^5$ trong $\mathbb{Q}(\theta) = \mathbb{Q}[x]/(x^3 - 2)$, và nghịch đảo của $\theta$.
3. Bước 5 của @alg:nfld-arithmetic trả về gì với $u = 2$?
:::
