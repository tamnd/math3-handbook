---
title: Các quy tắc cấu trúc
source: content/F7-type-theory/04-cut-elimination/02-cutel-structural.md
source_hash: "c78198cb"
translator: agent
reviewed_by: ""
---

Phép tính của Gentzen có ba quy tắc không nhắc đến phép nối nào, gọi là các *quy tắc cấu trúc*. Phép hoán đổi thay đổi thứ tự các công thức ở bên trái, và LJ không cần nó, vì các vế trái của LJ là các đa tập. Hai quy tắc còn lại là phép làm yếu và phép co:
$$ \dfrac{\Gamma \Rightarrow C}{\Gamma, A \Rightarrow C}\ \mathrm{W} \qquad\qquad \dfrac{\Gamma, A, A \Rightarrow C}{\Gamma, A \Rightarrow C}\ \mathrm{C} $$
Phép làm yếu thêm một giả thiết không được dùng đến, và phép co dùng một giả thiết hai lần. Mục này chỉ ra rằng LJ không cần chúng như các quy tắc: hễ tiền đề suy dẫn được trong LJ thì kết luận cũng vậy, với một phép suy dẫn không cao hơn. Sau đó mục này thêm vào quy tắc mà phần còn lại của chương bàn đến, đó là phép cắt.

Một quy tắc là *chấp nhận được* trong LJ nếu kết luận của nó suy dẫn được hễ các tiền đề của nó suy dẫn được. Nó là *chấp nhận được bảo toàn chiều cao* nếu, thêm vào đó, một phép suy dẫn chiều cao $h$ của tiền đề cho một phép suy dẫn của kết luận có chiều cao nhiều nhất là $h$.

## Phép làm yếu

::: lemma lem:cutel-weaken (Phép làm yếu)
Nếu $\Gamma \Rightarrow C$ có một phép suy dẫn chiều cao $h$ thì $\Gamma, A \Rightarrow C$ có một phép suy dẫn chiều cao $h$, với mọi công thức $A$.
:::

::: proof
Thêm $A$ vào vế trái của mọi dãy suy diễn của phép suy dẫn. Mỗi bước vẫn là một trường hợp của quy tắc của nó, vì mỗi quy tắc của LJ cho phép một ngữ cảnh bất kỳ: một tiên đề $\Gamma, p \Rightarrow p$ trở thành tiên đề $\Gamma, A, p \Rightarrow p$, và trong mọi quy tắc khác $A$ đi vào ngữ cảnh của kết luận và của mỗi tiền đề. Cây có cùng hình dạng, nên có cùng chiều cao.
:::

```go file=examples/F7/seq/admissible.go region=cutel-weaken
// Weaken adds a to the left side of every sequent of d: a derivation of Γ ⇒ C becomes one of Γ, a ⇒ C with the
// same height (lem:cutel-weaken).
func Weaken(d *Deriv, a *P) *Deriv {
    return down(d, func(g []*P) []*P { return with(g, a) }, func(p *Deriv) *Deriv { return Weaken(p, a) })
}
```

Hàm phụ `down` dựng lại bước cuối của một phép suy dẫn với một vế trái mới và các tiền đề mới, và `with` thêm các công thức vào một vế trái.

## Nghịch đảo

Một quy tắc là *khả nghịch* nếu các tiền đề của nó suy dẫn được hễ kết luận của nó suy dẫn được. Hầu hết các quy tắc của LJ đều như vậy, và đây là điều cho phép một quá trình tìm kiếm áp dụng chúng mà không phải lựa chọn.

::: proposition prop:cutel-inversion (Nghịch đảo)
Cho $h$ là chiều cao của một phép suy dẫn của dãy suy diễn bên trái. Mỗi dãy suy diễn bên phải có một phép suy dẫn với chiều cao nhiều nhất là $h$.

1. Từ $\Gamma, A \wedge B \Rightarrow C$, dãy suy diễn $\Gamma, A, B \Rightarrow C$.
2. Từ $\Gamma, A \vee B \Rightarrow C$, các dãy suy diễn $\Gamma, A \Rightarrow C$ và $\Gamma, B \Rightarrow C$.
3. Từ $\Gamma, A \to B \Rightarrow C$, dãy suy diễn $\Gamma, B \Rightarrow C$.
4. Từ $\Gamma \Rightarrow A \to B$, dãy suy diễn $\Gamma, A \Rightarrow B$.
5. Từ $\Gamma \Rightarrow A \wedge B$, các dãy suy diễn $\Gamma \Rightarrow A$ và $\Gamma \Rightarrow B$.
:::

::: proof
Ta chứng minh phần 1 bằng quy nạp theo $h$; @exr:cutel-admissible-proof yêu cầu chứng minh các phần còn lại, có chứng minh cùng loại. Cho $d$ là một phép suy dẫn của $\Gamma, A \wedge B \Rightarrow C$ có chiều cao $h$, và xét quy tắc cuối của nó.

Nếu đó là $\mathrm{L}{\wedge}$ tác động lên $A \wedge B$, tiền đề của nó là $\Gamma, A, B \Rightarrow C$, với một phép suy dẫn chiều cao $h - 1$. Nếu đó là $\mathrm{Ax}$, thì $C$ là một nguyên tử của vế trái, khác $A \wedge B$, nên $C$ nằm trong $\Gamma$ và $\Gamma, A, B \Rightarrow C$ cũng là một tiên đề. Nếu đó là $\mathrm{L}{\bot}$, thì $\bot$ nằm trong $\Gamma$ và điều tương tự đúng. Trong mọi trường hợp khác, quy tắc tác động lên vế phải hoặc lên một công thức của $\Gamma$, và mỗi tiền đề của nó có $A \wedge B$ ở bên trái: một quy tắc trái chỉ bỏ đi công thức chính của nó, và tiền đề trái của $\mathrm{L}{\to}$ không bỏ đi gì cả. Các tiền đề có chiều cao nhỏ hơn $h$, nên giả thiết quy nạp thay $A \wedge B$ bằng $A, B$ trong mỗi tiền đề, với chiều cao không lớn hơn, và cùng quy tắc đó cho $\Gamma, A, B \Rightarrow C$ với chiều cao nhiều nhất là $h$.
:::

```go file=examples/F7/seq/admissible.go region=cutel-invert
// InvAnd turns a derivation of Γ, A ∧ B ⇒ C into one of Γ, A, B ⇒ C, no higher (prop:cutel-inversion).
func InvAnd(d *Deriv, ab *P) *Deriv {
    if acts(d, ab) {
        return d.Prem[0]
    }
    edit := func(g []*P) []*P { return with(without(g, ab), ab.A, ab.B) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvAnd(p, ab) })
}

// InvOr turns a derivation of Γ, A ∨ B ⇒ C into one of Γ, A ⇒ C (side 0) or of Γ, B ⇒ C (side 1).
func InvOr(d *Deriv, ab *P, side int) *Deriv {
    if acts(d, ab) {
        return d.Prem[side]
    }
    x := ab.A
    if side == 1 {
        x = ab.B
    }
    edit := func(g []*P) []*P { return with(without(g, ab), x) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvOr(p, ab, side) })
}

// InvImpL turns a derivation of Γ, A → B ⇒ C into one of Γ, B ⇒ C.
func InvImpL(d *Deriv, ab *P) *Deriv {
    if acts(d, ab) {
        return d.Prem[1]
    }
    edit := func(g []*P) []*P { return with(without(g, ab), ab.B) }
    return down(d, edit, func(p *Deriv) *Deriv { return InvImpL(p, ab) })
}

// InvImpR turns a derivation of Γ ⇒ A → B into one of Γ, A ⇒ B. Every premise of a left rule has A → B on the
// right, except the left premise of L→, which gets A by weakening.
func InvImpR(d *Deriv) *Deriv {
    ab := d.Seq.C
    if d.Rule == RImp {
        return d.Prem[0]
    }
    prem := make([]*Deriv, len(d.Prem))
    for i, p := range d.Prem {
        if d.Rule == LImp && i == 0 {
            prem[i] = Weaken(p, ab.A)
        } else {
            prem[i] = InvImpR(p)
        }
    }
    return mk(with(d.Seq.Gamma, ab.A), ab.B, d.Rule, d.Main, prem...)
}
```

Hàm `acts` cho biết quy tắc cuối có phải là một quy tắc trái tác động lên một công thức cho trước hay không. Với các tiên đề, các hàm rơi xuống `down`, hàm này giữ một tiên đề là một tiên đề với vế trái mới; đây chính là lập luận của chứng minh.

Danh sách thiếu một số quy tắc. Các quy tắc $\mathrm{R}{\vee}_1$ và $\mathrm{R}{\vee}_2$ không khả nghịch: $p \vee q \Rightarrow p \vee q$ suy dẫn được theo @lem:cutel-identity, nhưng cả $p \vee q \Rightarrow p$ lẫn $p \vee q \Rightarrow q$ đều không. Tiền đề trái của $\mathrm{L}{\to}$ cũng không được xác định bởi kết luận: $p \to q \Rightarrow p \to q$ suy dẫn được, nhưng $p \to q \Rightarrow p$ thì không. Với $p \vee q \Rightarrow p$, không tiên đề nào áp dụng được, và quy tắc duy nhất còn lại là $\mathrm{L}{\vee}$, có tiền đề $q \Rightarrow p$ không là kết luận của quy tắc nào cả. Với $p \to q \Rightarrow p$, quy tắc duy nhất áp dụng được là $\mathrm{L}{\to}$, có tiền đề trái lại là $p \to q \Rightarrow p$; vậy một phép suy dẫn có chiều cao nhỏ nhất sẽ chứa một phép suy dẫn thấp hơn của cùng dãy suy diễn đó, điều này không thể xảy ra. Một quá trình tìm kiếm phải thử các quy tắc này với quay lui, và @sec:cutel-g4ip xây dựng dựa trên điều này.

## Phép co

::: theorem thm:cutel-admissible (Phép làm yếu và phép co là chấp nhận được)
Phép làm yếu và phép co là chấp nhận được bảo toàn chiều cao trong LJ: một phép suy dẫn chiều cao $h$ của $\Gamma \Rightarrow C$ cho một phép suy dẫn chiều cao $h$ của $\Gamma, A \Rightarrow C$, và một phép suy dẫn chiều cao $h$ của $\Gamma, A, A \Rightarrow C$ cho một phép suy dẫn của $\Gamma, A \Rightarrow C$ có chiều cao nhiều nhất là $h$.
:::

::: proof
Phép làm yếu là @lem:cutel-weaken. Với phép co, ta dùng quy nạp theo $h$, cho mọi $\Gamma$, $A$ và $C$ cùng một lúc. Cho $d$ suy dẫn $\Gamma, A, A \Rightarrow C$ với chiều cao $h$.

Nếu quy tắc cuối của $d$ không tác động lên một bản sao của $A$, thì, như trong chứng minh của @prop:cutel-inversion, một tiên đề vẫn là một tiên đề khi bớt đi một bản sao của $A$, và trong mọi quy tắc khác cả hai bản sao của $A$ đều nằm trong vế trái của mỗi tiền đề. Giả thiết quy nạp bỏ đi một bản sao khỏi mỗi tiền đề, và cùng quy tắc đó cho $\Gamma, A \Rightarrow C$.

Nếu quy tắc cuối tác động lên một bản sao của $A$, ta xét dạng của $A$.

Nếu $A = B \wedge D$, tiền đề là $\Gamma, A, B, D \Rightarrow C$, có chiều cao $h - 1$. Phép nghịch đảo (@prop:cutel-inversion, phần 1) cho $\Gamma, B, D, B, D \Rightarrow C$ với chiều cao nhiều nhất là $h - 1$, giả thiết quy nạp áp dụng hai lần cho $\Gamma, B, D \Rightarrow C$ với chiều cao nhiều nhất là $h - 1$, và $\mathrm{L}{\wedge}$ cho $\Gamma, A \Rightarrow C$.

Nếu $A = B \vee D$, các tiền đề là $\Gamma, A, B \Rightarrow C$ và $\Gamma, A, D \Rightarrow C$. Phép nghịch đảo (phần 2) biến tiền đề thứ nhất thành $\Gamma, B, B \Rightarrow C$ và tiền đề thứ hai thành $\Gamma, D, D \Rightarrow C$, giả thiết quy nạp co chúng lại, và $\mathrm{L}{\vee}$ cho $\Gamma, A \Rightarrow C$.

Nếu $A = B \to D$, các tiền đề là $\Gamma, A, A \Rightarrow B$, vì tiền đề trái của $\mathrm{L}{\to}$ giữ cả hai bản sao, và $\Gamma, A, D \Rightarrow C$. Giả thiết quy nạp biến tiền đề thứ nhất thành $\Gamma, A \Rightarrow B$. Phép nghịch đảo (phần 3) biến tiền đề thứ hai thành $\Gamma, D, D \Rightarrow C$, và giả thiết quy nạp biến nó thành $\Gamma, D \Rightarrow C$. Khi đó $\mathrm{L}{\to}$ cho $\Gamma, A \Rightarrow C$.

Trường hợp $A$ là một nguyên tử hoặc $\bot$ không thể xảy ra ở đây, vì không quy tắc nào tác động lên một nguyên tử hoặc lên $\bot$ ở bên trái. Trong mỗi trường hợp, phép suy dẫn mới có chiều cao nhiều nhất là $h$.
:::

Chứng minh là một chương trình. Hàm `Contract` đi theo nó từng trường hợp một.

```go file=examples/F7/seq/admissible.go region=cutel-contract
// Contract turns a derivation of Γ, A, A ⇒ C into one of Γ, A ⇒ C, no higher (thm:cutel-admissible). If the last
// rule acts on one copy of A, the other copy is taken apart by an inversion, and the parts are contracted.
func Contract(d *Deriv, a *P) *Deriv {
    g, c := without(d.Seq.Gamma, a), d.Seq.C
    if !acts(d, a) {
        return down(d, func(h []*P) []*P { return without(h, a) }, func(p *Deriv) *Deriv { return Contract(p, a) })
    }
    switch a.Kind {
    case cuho.And:
        p := InvAnd(d.Prem[0], a) // Γ', A, B, A, B ⇒ C
        return mk(g, c, LAnd, a, Contract(Contract(p, a.A), a.B))
    case cuho.Or:
        p0 := Contract(InvOr(d.Prem[0], a, 0), a.A)
        p1 := Contract(InvOr(d.Prem[1], a, 1), a.B)
        return mk(g, c, LOr, a, p0, p1)
    }
    p0 := Contract(d.Prem[0], a)               // Γ', A → B ⇒ A
    p1 := Contract(InvImpL(d.Prem[1], a), a.B) // Γ', B ⇒ C
    return mk(g, c, LImp, a, p0, p1)
}
```

Chứng minh của phép co cần các phép nghịch đảo bảo toàn chiều cao: giả thiết quy nạp áp dụng được cho phép suy dẫn đã nghịch đảo chỉ vì nó không cao hơn tiền đề. Điều tương tự sẽ đúng trong chứng minh của Hauptsatz.

## Quy tắc cắt

::: definition def:cutel-cut (Phép cắt)
**Quy tắc cắt** là quy tắc
$$ \dfrac{\Gamma \Rightarrow D \qquad \Gamma, D \Rightarrow C}{\Gamma \Rightarrow C}\ \mathrm{Cut} $$
với mọi đa tập $\Gamma$ và mọi công thức $D$ và $C$. Công thức $D$ là *công thức cắt*. LJ cùng với quy tắc cắt là phép tính LJ + Cut.
:::

Phép cắt là cách một nhà toán học dùng một bổ đề: chứng minh $D$ từ $\Gamma$, rồi dùng $D$ cùng với $\Gamma$ để chứng minh $C$. Nó đúng đắn đối với cách đọc các dãy suy diễn, và nó là quy tắc làm cho các phép suy dẫn ngắn lại. Nó cũng là quy tắc duy nhất phá vỡ tính chất công thức con: công thức cắt $D$ không xuất hiện trong kết luận, nên một quá trình tìm kiếm đọc phép cắt từ dưới lên sẽ phải đoán nó trong vô hạn công thức. Hauptsatz của Gentzen, trong @sec:cutel-hauptsatz, nói rằng quy tắc cắt là chấp nhận được trong LJ. Trước đó, @sec:cutel-translation chỉ ra rằng các phép cắt là những gì suy diễn tự nhiên tạo ra từ các quy tắc loại bỏ của nó.

::: check chk:cutel-structural
1. Áp dụng phép làm yếu với $r$ cho phép suy dẫn của $p \wedge q \Rightarrow q \wedge p$ ở @sec:cutel-sequents. Điều gì thay đổi?
2. Tìm một phép suy dẫn của $p \to q, p \Rightarrow q$ và nghịch đảo nó theo phần 3 của @prop:cutel-inversion. Bạn được dãy suy diễn nào?
3. Vì sao chứng minh của @thm:cutel-admissible cần phần 3 của @prop:cutel-inversion mà không cần một dạng của nó cho tiền đề trái của $\mathrm{L}{\to}$?
:::
