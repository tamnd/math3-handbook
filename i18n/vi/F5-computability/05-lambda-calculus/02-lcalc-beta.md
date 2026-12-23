---
title: "Phép β-rút gọn"
source: content/F5-computability/05-lambda-calculus/02-lcalc-beta.md
source_hash: "4853c0a8"
translator: agent
reviewed_by: ""
---

Một hạng thức tính toán bằng cách áp dụng các phép trừu tượng hóa của nó cho các đối số của chúng, mỗi lần một phép áp dụng.

::: definition def:lcalc-beta (Phép β-rút gọn)
Một **β-redex** là một hạng thức có dạng $(\lambda x.\, M) N$, và contractum của nó là $M[N/x]$. Một hạng thức $P$ rút gọn về $Q$ trong một bước, viết là $P \to_\beta Q$, khi $Q$ là $P$ với một redex trong nó được thay bằng contractum của redex đó. **Phép β-rút gọn** $P \twoheadrightarrow_\beta Q$ là bao đóng phản xạ và bắc cầu của $\to_\beta$: đi từ $P$ tới $Q$ trong không hoặc nhiều bước. Phép chuyển đổi β $P =_\beta Q$ là quan hệ tương đương nhỏ nhất chứa $\to_\beta$.
:::

::: lean def:lcalc-beta
:::

Redex có thể nằm ở bất kỳ đâu trong $P$, kể cả dưới một $\lambda$. Vậy $(\lambda x.\, x x) a \to_\beta a a$, và $(\lambda x y.\, x) a b \to_\beta (\lambda y.\, a) b \to_\beta a$ trong $2$ bước.

Một hạng thức có nhiều redex thì có nhiều kết quả rút gọn. @fig:lcalc-reduction-graph vẽ mọi hạng thức mà $(\lambda x.\, x x)((\lambda y.\, y) z)$ rút gọn về. Co redex ngoài trước sẽ sao chép redex trong, và khi đó redex trong phải được co hai lần.

::: figure fig:lcalc-reduction-graph {fig=f5-lcalc-reduction-graph width=1.0}
Bên trái: đồ thị rút gọn của $(\lambda x.\, x x)((\lambda y.\, y) z)$, với $6$ hạng thức và $7$ bước. Thứ tự chuẩn, đường bên trái, cần $3$ bước để tới $z z$, còn thứ tự áp dụng cần $2$. Bên phải: $\Omega = (\lambda x.\, x x)(\lambda x.\, x x)$ chỉ rút gọn về chính nó, và $(\lambda x.\, y)\, \Omega$ tới $y$ trong một bước theo thứ tự chuẩn, trong khi thứ tự áp dụng rút gọn $\Omega$ mãi mãi.
:::

## Dạng chuẩn

::: definition def:lcalc-normal-form (Dạng chuẩn β)
Một hạng thức ở **dạng chuẩn β** khi nó không chứa redex nào. Một hạng thức $M$ có dạng chuẩn $N$ khi $M \twoheadrightarrow_\beta N$ và $N$ ở dạng chuẩn β.
:::

::: lean def:lcalc-normal-form
:::

Một hạng thức ở dạng chuẩn là một kết quả đã xong, như $\lambda f x.\, f (f x)$ hoặc $x (\lambda y.\, y)$. Không phải hạng thức nào cũng có dạng chuẩn. Hạng thức
$$ \Omega = (\lambda x.\, x x)(\lambda x.\, x x) $$ {#eq:lcalc-omega}
có kết quả rút gọn duy nhất là chính nó, nên phép rút gọn của nó kéo dài mãi mãi, như một vòng lặp vô tận. Một hạng thức có dạng chuẩn vẫn có thể có một phép rút gọn vô tận: $(\lambda x.\, y)\, \Omega$ cho $y$ trong một bước, hoặc cho lại chính nó hết lần này đến lần khác.

## Chiến lược

Một chiến lược chọn redex để co. Có hai chiến lược chuẩn.

- *Thứ tự chuẩn* co redex trái nhất ngoài nhất, tức redex bắt đầu xa nhất về bên trái: hàm trước đối số.
- *Thứ tự áp dụng* co redex trái nhất trong số các redex không chứa redex nào khác: đối số trước hàm.

@fig:lcalc-reduction-graph so sánh hai chiến lược. Thứ tự chuẩn chậm hơn trên một số hạng thức, nhưng nó tìm ra dạng chuẩn mỗi khi dạng chuẩn tồn tại (@thm:lcalc-standardization).

::: algorithm alg:lcalc-reduce (Một bước rút gọn)
Đầu vào: một hạng thức $t$ và một chiến lược, chuẩn hoặc áp dụng. Đầu ra: hạng thức sau một bước, hoặc “chuẩn” khi $t$ ở dạng chuẩn β.

1. nếu $t = \lambda x.\, M$ và $M$ đi một bước tới $M'$ thì trả về $\lambda x.\, M'$
2. nếu $t = P Q$, chiến lược là chuẩn, và $P = \lambda x.\, M$ thì trả về $M[Q/x]$
3. nếu $t = P Q$ thì thử một bước trong $P$, rồi một bước trong $Q$, và trả về kết quả đầu tiên thành công
4. nếu $t = P Q$ và $P = \lambda x.\, M$ thì trả về $M[Q/x]$
5. trả về “chuẩn”: $t$ là một biến, hoặc không trường hợp nào áp dụng được
:::

```go file=examples/F5/lambda/reduce.go region=reduce
// Step contracts one redex of t, chosen by s, and reports false when t is
// in β-normal form. A redex is a term (λx. M) N, and its contractum is M
// with N for x.
func Step(t *Term, s Strategy) (*Term, bool) {
    switch t.Kind {
    case KLam:
        if b, ok := Step(t.F, s); ok {
            return Lam(t.Name, b), true
        }
    case KApp:
        if s == Normal && t.F.Kind == KLam {
            return inst(t.F.F, 0, t.A), true
        }
        if f, ok := Step(t.F, s); ok {
            return App(f, t.A), true
        }
        if a, ok := Step(t.A, s); ok {
            return App(t.F, a), true
        }
        if t.F.Kind == KLam {
            return inst(t.F.F, 0, t.A), true
        }
    }
    return t, false
}
```

`Normalize` lặp lại bước này cho tới một giới hạn. Cần có giới hạn, vì không chương trình nào quyết định được một hạng thức có dạng chuẩn hay không (@exr:lcalc-undecidable).

::: check chk:lcalc-beta
1. Hãy rút gọn $(\lambda x y.\, y x) a (\lambda z.\, z)$ về dạng chuẩn, và đếm số bước.
2. Những hạng thức nào trong $\lambda x.\, x x$, $x (\lambda y.\, y)\, z$ và $\lambda x.\, (\lambda y.\, y) x$ ở dạng chuẩn β?
:::
