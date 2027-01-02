---
title: "Một bộ kiểm tra nhỏ"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/07-hlea-checker.md
source_hash: "e8bdba08"
translator: agent
reviewed_by: ""
---

Lean có tính không phân biệt chứng minh được cài sẵn trong nhân kiểm tra của nó. Một bộ kiểm tra không có quy tắc này không khó viết, và mục này mô tả một bộ kiểm tra như vậy. Đó là gói Go trong examples/F11/checker, với khoảng 900 dòng và không dùng mã bên ngoài. Nó kiểm tra một lý thuyết kiểu có các kiểu Π, các kiểu Σ, các kiểu $\mathbf{2}$ và $\mathbb{N}$, các kiểu đồng nhất và một vũ trụ. Nó theo kế hoạch của nhân kiểm tra trong F7: [[bidirectional-type-checking|kiểm tra kiểu hai chiều]], và phép so sánh các kiểu bằng [[normalization-by-evaluation|chuẩn hóa bằng tính giá trị]].

## Các phần

@fig:hlea-checker cho thấy đường đi của một chứng minh qua chương trình. Một hạng thức được đọc từ văn bản. Hàm `Infer` tìm kiểu của một hạng thức, và `Check` so sánh một hạng thức với một kiểu đã cho. Một hạng thức λ và một cặp chỉ có thể được kiểm tra, vì chúng không cho thấy đầy đủ kiểu của chúng. Một phép áp dụng và một hàm khử có thể được suy ra kiểu. Khi một kiểu được chờ đợi mà một kiểu khác được tìm thấy, cả hai đều là giá trị, và `Same` so sánh chúng.

::: figure fig:hlea-checker {fig=f11-hlea-checker width=0.95}
Các phần của bộ kiểm tra. Một văn bản trở thành một hạng thức. `Check` và `Infer` gọi lẫn nhau, và `Infer` yêu cầu các giá trị khi một kiểu phụ thuộc vào một hạng thức. `Same` so sánh hai giá trị với các biến mới, và nó quyết định câu trả lời là có hay là một lỗi.
:::

Một giá trị là một hạng thức mà bước ngoài cùng của nó không thể đi tiếp. Các quy tắc tính nằm trong một hàm. Mỗi hàm khử tính toán khi đối số chính của nó là một hàm tạo, và đây là toàn bộ danh sách.

```go file=examples/F11/checker/nbe.go region=hlea-reduce
// reduce applies the computation rule of an eliminator whose principal
// argument is a constructor. There is no other rule.
func (g *Globals) reduce(v *Value) *Value {
    i, ok := principal[v.K]
    if !ok {
        return v
    }
    p := v.A[i].v
    switch {
    case v.K == App && p.K == Lam:
        return p.A[0].At(g, v.A[1].v)
    case v.K == Split && p.K == Pair:
        return v.A[1].At(g, p.A[0].v, p.A[1].v)
    case v.K == If && p.K == False:
        return v.A[1].v
    case v.K == If && p.K == True:
        return v.A[2].v
    case v.K == Ind && p.K == Zero:
        return v.A[1].v
    case v.K == Ind && p.K == Succ:
        n := p.A[0].v
        r := g.reduce(&Value{K: Ind, A: []Clo{v.A[0], v.A[1], v.A[2], now(n)}})
        return v.A[2].At(g, n, r)
    case v.K == J && p.K == Refl:
        return v.A[1].v
    }
    return v
}
```

Trường hợp cuối là quy tắc cho quy nạp đường: $\mathrm{J}$ tính toán trên $\mathrm{refl}$ và không trên gì khác. Nếu đường là một biến, hạng thức bị kẹt, và nó ở lại trong giá trị. `Same` áp dụng quy tắc η cho các hàm, và nó không có quy tắc η cho các cặp và không có quy tắc nào cho các chứng minh của đẳng thức. Vậy hai đường của cùng một kiểu chỉ bằng nhau đối với bộ kiểm tra khi chúng tính ra cùng một giá trị.

Quy tắc cho quy nạp đường là quy tắc có gốc của @thm:mltt-based-induction. Với $q : a = b$ trong $A$, động cơ $C(z, r)$ có thể dùng một đầu tự do $z$ và một đường $r : a = z$.

```go file=examples/F11/checker/check.go region=hlea-path
// path checks J(z r. C, c, q) for q : Id A a b by based path induction.
// The end z and the path r are variables in the motive C.
func (c *Checker) path(t *Term, id, q *Value) (*Value, error) {
    A, a, b := id.A[0], id.A[1], id.A[2]
    c.log("path     %s : %s", c.show(q), c.show(id))
    z := variable(len(c.env))
    free := &Value{K: Id, A: []Clo{A, a, now(z)}}
    err := c.under(t.A[0].Names, func() error {
        if err := c.IsType(t.A[0].T); err != nil {
            return fmt.Errorf("motive: %w", err)
        }
        c.log("motive   %s for %s : %s and %s : %s", c.show(c.eval(t.A[0].T)),
            c.names[len(c.names)-2], c.show(A.v), c.names[len(c.names)-1], c.show(free))
        return nil
    }, A.v, free)
    if err != nil {
        return nil, err
    }
    goal := c.at(t, 0, a.v, &Value{K: Refl, A: []Clo{a}})
    c.log("case     %s", c.show(goal))
    if err := c.Check(t.A[1].T, goal); err != nil {
        return nil, err
    }
    res := c.at(t, 0, b.v, q)
    c.log("result   %s", c.show(res))
    return res, nil
}
```

Vũ trụ $\mathcal{U}$ là một kiểu, và nó không là phần tử của chính nó. Với $\mathcal{U} : \mathcal{U}$, mọi kiểu đều sẽ có ít nhất một phần tử, theo nghịch lý Girard, mà F7 trình bày trong chương về các vũ trụ. Không có vũ trụ thứ hai ở trên nó, nên bộ kiểm tra không có họ nào vào $\mathcal{U}$ nhận $\mathcal{U}$ làm một giá trị. Không có đệ quy tổng quát. Việc phép tính giá trị kết thúc trên mỗi hạng thức đúng kiểu là định lý chuẩn hóa của lý thuyết này, mà chương trình dùng và không chứng minh. Chương trình cài đặt các quy tắc của một lý thuyết đã biết, và nó không chứng minh điều gì về lý thuyết này.

## Mười hai chứng minh

Tệp proofs.go chứa mười hai chứng minh của Chương 1 đến 3, và phép thử kiểm tra từng chứng minh. Ở đây $\mathrm{refl}$ được viết là `refl a`, và `J(z q. C, c, p)` là quy nạp đường theo `p`.

| Tên | Phát biểu | Trong cuốn sách này |
| --- | --- | --- |
| `sym`, `conc` | nghịch đảo và phép nối | @def:pths-concatenation |
| `ap`, `transport` | các ánh xạ và các họ trên các đường | Chương 2 |
| `based` | quy nạp đường có gốc | @thm:mltt-based-induction |
| `right-unit`, `left-unit`, `assoc` | các luật của phép nối | Chương 2 |
| `sigma-eta` | mỗi phần tử của một kiểu Σ là một cặp | @prop:mltt-sigma-eta |
| `false-true` | $0_{\mathbf{2}} = 1_{\mathbf{2}}$ cho một phần tử của mỗi kiểu | @prop:mltt-true-false |
| `zero-add` | $0 + n = n$ | @ex:mltt-zero-plus |
| `singleton` | các kiểu một điểm có gốc là co rút được | @prop:eqvt-singleton |

Chứng minh của `right-unit` là `refl p`, và chứng minh của `left-unit` cần quy nạp đường. Đây là cách chọn của Chương 2, nơi phép nối dùng quy nạp theo đường thứ hai. Với cách chọn ngược lại, hai chứng minh sẽ đổi chỗ cho nhau.

::: example ex:hlea-symmetry (Tính đối xứng, từng bước một)
Chứng minh của tính đối xứng là hạng thức `λA x y p. J(z q. Id A z x, refl x, p)`, được kiểm tra với kiểu của `sym`. Sau bốn biến, bộ kiểm tra phải kiểm tra hạng thức $\mathrm{J}$ với `Id A y x`. Chương trình ghi một nhật ký các bước của quy nạp đường:

```text
path     p : Id A x y
motive   Id A z x for z : A and q : Id A x z
case     Id A x x
refl x : Id A x x
result   Id A y x
```

Dòng thứ nhất là kiểu của đường. Dòng thứ hai cho thấy động cơ với hai biến của nó. Trong dòng thứ ba, $z$ trở thành $x$, và trường hợp cần chứng minh là $x = x$. Dòng thứ tư chấp nhận $\mathrm{refl}_x$ cho trường hợp đó. Trong dòng cuối, $z$ trở thành đầu $y$. Đây là kiểu được chờ đợi, nên chứng minh được chấp nhận.
:::

## Sáu hạng thức thất bại

Cùng tệp đó chứa sáu hạng thức sai, và phép thử so sánh mỗi thông báo với thông báo được chờ đợi.

- `wrong-end` dùng động cơ $x = z$ trong chứng minh của tính đối xứng. Kết quả là $x = y$, và thông báo là `Id A x y is not Id A y x`.
- `left-unit-refl` khẳng định luật đơn vị trái bằng $\mathrm{refl}$. Hai vế không phải là cùng một giá trị, vì phép quy nạp bị kẹt trên biến $p$.
- `sigma-eta-refl` khẳng định bằng $\mathrm{refl}$ rằng $z$ là một cặp. Điều này đúng trong Lean, còn ở đây nó chỉ là một đường.
- `funext-refl` khẳng định tính ngoại diên của hàm bằng $\mathrm{refl}$.
- `universe` dùng vũ trụ như một phần tử của chính nó.
- `K` là hạng thức thú vị. Nó khẳng định $p = \mathrm{refl}_a$ với mỗi vòng $p : a = a$, với động cơ $q = \mathrm{refl}_a$. Bộ kiểm tra trả lời:

```text
motive: refl a has no type Id A a z
```

Trong động cơ, đường $q$ có kiểu $a = z$ với một đầu tự do $z$, nên $q = \mathrm{refl}_a$ không phải là một kiểu. Đây là bước mà ta đã không làm được trong @sec:hlea-opening. Trong Lean khẳng định này đúng bằng `rfl`.

Hãy cẩn thận với ý nghĩa của câu trả lời này. Bộ kiểm tra từ chối một hạng thức, và điều này không cho thấy rằng không có hạng thức nào khác chứng minh [[axiom-k|tiên đề K]]. Việc không có hạng thức nào chứng minh nó là một định lý về mọi chứng minh, và định lý đó cần một mô hình. Mô hình grupoit của Hofmann và Streicher cho định lý đó (@thm:idty-hofmann-streicher).

::: check chk:hlea-checker

1. `Check` xử lý được những loại hạng thức nào mà `Infer` từ chối?
2. Vì sao `refl p` là một chứng minh của $p \bullet \mathrm{refl} = p$ trong bộ kiểm tra này?
3. Bạn sẽ thêm gì vào `Same` để cho bộ kiểm tra tính không phân biệt chứng minh của Lean đối với các kiểu đồng nhất, và khi đó `Same` cần thông tin nào? Điều gì sẽ xảy ra với `K`?
:::
