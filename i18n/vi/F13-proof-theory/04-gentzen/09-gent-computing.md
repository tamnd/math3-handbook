---
title: "Các tên trên máy tính"
source: content/F13-proof-theory/04-gentzen/09-gent-computing.md
source_hash: "45637823"
translator: agent
reviewed_by: ""
---

Định nghĩa của các tên đã là một chương trình. Gói `examples/F13/omegaproofs` chứa chương trình này, và các bảng cùng các số của Mục 4.8 lấy từ các phép kiểm thử của gói. Các công thức và các phép suy dẫn hữu hạn là của gói trong @sec:focl-computing, còn các mã là của @sec:onot-computing.

## Thuật toán

::: algorithm alg:gent-names (Một đường đi qua một phép suy dẫn vô hạn) {lean="none: chương trình trong examples/F13/omegaproofs kiểm tra thuật toán này bằng các phép kiểm thử"}
Đầu vào: một tên $h$, một giới hạn cho số bước, và một cách chọn một tiền đề của mỗi quy tắc.

1. Tính $r = \operatorname{rule}(h)$ bằng đệ quy theo biểu thức $h$, với các mệnh đề của @def:gent-names.
2. Nếu $r$ là một tiên đề, dừng lại.
3. Chọn một tiền đề $n$ của $r$: chỉ có 0 với một quy tắc có một tiền đề, 0 hoặc 1 với một quy tắc có hai tiền đề, và một số bất kỳ với quy tắc ω.
4. Thay $h$ bằng $h[n]$. Tính dãy suy diễn cuối, số thứ tự và số $c$ của tên mới. Trở lại bước 1, trừ khi đã đạt tới giới hạn.
:::

Theo @thm:gent-names, các số thứ tự giảm trên đường đi, và thứ tự của các mã là một thứ tự tốt. Vì vậy đường đi kết thúc ở một tiên đề ngay cả khi không có giới hạn. Nó đi qua một cây có thể có vô hạn nhánh, và nó chỉ nhìn vào một nhánh trong số đó.

Ba phép toán tạo ra một tên từ các tên khác. Chương trình lưu dãy suy diễn cuối, số thứ tự và số $c$ (gọi là `rank`) cùng với mỗi tên.

```go file=examples/F13/omegaproofs/name.go region=operations
// Invert puts the sign of inversion on h. It replaces c = ∀x B in the last sequent by B(k), and c = B_0 ∧ B_1 by B_k.
func Invert(c *Formula, k int, h *Name) *Name {
    return &Name{Kind: Inv, F: c, K: k, Sub: []*Name{h}, end: h.end.Minus(c).Plus(minor(c, k)), ord: h.ord,
        rank: h.rank}
}

// Reduce puts the sign of reduction on names h and g for sequents with c and ¬c. It exchanges them if needed, so that c
// is a conjunction, a formula ∀x B, a true literal or a formula X(n).
func Reduce(c *Formula, h, g *Name) *Name {
    n := cutelim.Not(c)
    if c.Op == cutelim.Or || c.Op == cutelim.Ex || TrueLit(n) || c.Op == cutelim.Lit && c.Rel == "X" && c.Neg {
        c, h, g = n, g, h
    }
    return &Name{Kind: Red, F: c, Sub: []*Name{h, g}, end: joined(c, h, g), ord: ordinals.Oplus(h.ord, g.ord),
        rank: max(h.rank, g.rank, c.Rank())}
}

// Eliminate puts the sign of elimination on h. It lowers the rank of each cut.
func Eliminate(h *Name) *Name {
    return &Name{Kind: Elim, Sub: []*Name{h}, end: h.end, ord: ordinals.Pow(h.ord), rank: max(h.rank-1, 0)}
}
```

Quy tắc cuối và các phần theo đúng từng chữ các trường hợp từ (a) đến (d) và các mệnh đề cho $\mathsf{I}$ và $\mathsf{E}$.

```go file=examples/F13/omegaproofs/part.go region=rule
// Rule is the last rule of the derivation with the name h.
func (h *Name) Rule() Rule {
    switch h.Kind {
    case Inv:
        r := h.Sub[0].Rule()
        if r.uses(h.F) {
            return Rule{Kind: RepR}
        }
        return r
    case Red:
        if IsAxiom(h.end) {
            return Rule{Kind: AxR}
        }
        switch r := h.Sub[1].Rule(); {
        case r.uses(cutelim.Not(h.F)):
            return Rule{Kind: CutR, Main: minor(h.F, r.K)}
        case r.Kind == AxR:
            return h.Sub[0].Rule()
        default:
            return r
        }
    case Elim:
        r := h.Sub[0].Rule()
        if r.Kind == CutR {
            return Rule{Kind: RepR}
        }
        return r
    }
    return h.ownRule()
}

// Part is the name of the premise number n of h.
func (h *Name) Part(n int) *Name {
    switch h.Kind {
    case Inv:
        if r := h.Sub[0].Rule(); r.uses(h.F) {
            n = h.K
        }
        return Invert(h.F, h.K, h.Sub[0].Part(n))
    case Red:
        c, h0, h1 := h.F, h.Sub[0], h.Sub[1]
        switch r := h1.Rule(); {
        case r.uses(cutelim.Not(c)) && n == 0:
            return Invert(c, r.K, h0)
        case r.uses(cutelim.Not(c)):
            return Reduce(c, h0, h1.Part(0))
        case r.Kind == AxR:
            return h0.Part(n)
        default:
            return Reduce(c, h0, h1.Part(n))
        }
    case Elim:
        g := h.Sub[0]
        if r := g.Rule(); r.Kind == CutR {
            return Reduce(r.Main, Eliminate(g.Part(0)), Eliminate(g.Part(1)))
        }
        return Eliminate(g.Part(n))
    }
    return h.ownPart(n)
}

// uses says whether r is a logical rule with the main formula f.
func (r Rule) uses(f *Formula) bool { return r.Kind != CutR && r.Main != nil && r.Main.Eq(f) }
```

Hàm `Path` là đường đi của @alg:gent-names. Với tên `Small(3)` của @eq:gent-small-name và hai ký hiệu $\mathsf{E}$, hàm này cho ta mười dòng của @ex:gent-names.

## Một định lý của số học

Gói này còn có chứng minh của $\forall x \, (0 + x = x)$ từ @ex:gent-embedding, với ba phép cắt trên các tiên đề. Tên của chứng minh này có số thứ tự $\omega + 7$ và $c = 5$. Năm ký hiệu $\mathsf{E}$ cho ta một tên không có phép cắt, và số thứ tự của nó là một tháp gồm năm lũy thừa của $\omega$ với $\omega + 7$ ở trên đỉnh. Đường đi từ tên này bắt đầu bằng 8 phép lặp. Sau đó đến quy tắc ω với công thức chính $\forall x \, (0 + x = x)$. Nếu ta chọn tiền đề số 5 thì dãy suy diễn tiếp theo chứa $\bar{5} = \bar{5}$, và nó là một tiên đề. Như vậy chương trình tìm lại được phép suy dẫn với chiều cao 1 từ @ex:gent-left-identity, nếu không kể các phép lặp. Nó đã tính ra phép suy dẫn ấy từ chứng minh bằng quy nạp.

Các phép kiểm thử nói gì về @thm:gent-names? Một phép kiểm thử đi dọc theo 1000 đường ngẫu nhiên bắt đầu từ 50 tên. Một trong các tên ấy là tên có số thứ tự $\omega + 7$, hai tên là các tên nhỏ như trong @eq:gent-small-name, và các tên còn lại có các phép cắt trên những công thức ngẫu nhiên có hạng nhiều nhất là 4. Cứ hai đường thì một đường bắt đầu sau khi mọi phép cắt đã được khử. Tiền đề của mỗi quy tắc ω là một số ngẫu nhiên từ 0 đến 5. Ở mỗi bước, phép kiểm thử này kiểm tra ba phần của định lý. Trên các đường không có phép cắt, nó còn kiểm tra rằng không quy tắc nào là phép cắt và mỗi công thức là một công thức con của dãy suy diễn đầu tiên. Ở đây một trường hợp riêng $B(n)$ được tính là công thức con của $\forall x \, B(x)$ và của $\exists x \, B(x)$. Một phép kiểm thử khác kiểm tra các phép suy dẫn của tám tiên đề của $\mathsf{Q}$ cho các tiền đề từ 0 đến 7 của mỗi quy tắc ω. Với $\mathsf{T}(A)$, chương trình chỉ tìm nhân chứng đến số lớn nhất trong công thức, và cách làm này đúng với các tiên đề của $\mathsf{Q}$ nhưng không đúng với mỗi công thức tùy ý. Các phép kiểm thử không nói gì về những số lớn hơn hay về những tên khác. Với những trường hợp đó, ta có chứng minh.

::: check chk:gent-computing

1. Những dòng nào của hàm `Rule` là trường hợp (c) của phép rút gọn?
2. Vì sao đường đi từ một tên không có phép cắt cho $\bar{0} = \bar{1}$ không bao giờ đến bước 2 với một tiên đề?
3. Hàm `Part` chỉ gọi `Rule` cho các biểu thức nhỏ hơn. Lời gọi nào trong trường hợp `Red` cho thấy điều này?
:::
