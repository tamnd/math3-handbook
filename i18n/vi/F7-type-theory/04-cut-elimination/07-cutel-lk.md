---
title: Dãy suy diễn cổ điển
source: content/F7-type-theory/04-cut-elimination/07-cutel-lk.md
source_hash: "456dfe7d"
translator: agent
reviewed_by: ""
---

Gentzen đưa ra hai phép tính trong [@gentzen1935]: LJ cho logic trực giác và LK cho logic cổ điển. Sự khác biệt là nhỏ. Trong LK, một dãy suy diễn cũng có một đa tập các công thức ở bên phải, và các quy tắc là các quy tắc của LJ với vế phải tự do. Mục này đưa ra LK theo dạng của Kleene, được gọi là G3cp trong [@troelstra2000], chỉ ra rằng một phép tìm kiếm trong nó quyết định được chân lý cổ điển, và từ đó rút ra một chứng minh ngắn của khử cắt cho LK.

## Phép tính LK

Một dãy suy diễn của LK là $\Gamma \Rightarrow \Delta$, với các đa tập công thức $\Gamma$ và $\Delta$. Nó đúng dưới một phép gán chân trị (@def:plf-truth-assignment) nếu một công thức nào đó của $\Gamma$ sai hoặc một công thức nào đó của $\Delta$ đúng: hội của vế trái kéo theo tuyển của vế phải. Các quy tắc là
$$ \Gamma, p \Rightarrow \Delta, p\ \mathrm{Ax} \qquad \Gamma, \bot \Rightarrow \Delta\ \mathrm{L}{\bot} $$
$$ \dfrac{\Gamma, A, B \Rightarrow \Delta}{\Gamma, A \wedge B \Rightarrow \Delta}\ \mathrm{L}{\wedge} \qquad \dfrac{\Gamma \Rightarrow \Delta, A \qquad \Gamma \Rightarrow \Delta, B}{\Gamma \Rightarrow \Delta, A \wedge B}\ \mathrm{R}{\wedge} $$
$$ \dfrac{\Gamma, A \Rightarrow \Delta \qquad \Gamma, B \Rightarrow \Delta}{\Gamma, A \vee B \Rightarrow \Delta}\ \mathrm{L}{\vee} \qquad \dfrac{\Gamma \Rightarrow \Delta, A, B}{\Gamma \Rightarrow \Delta, A \vee B}\ \mathrm{R}{\vee} $$
$$ \dfrac{\Gamma \Rightarrow \Delta, A \qquad \Gamma, B \Rightarrow \Delta}{\Gamma, A \to B \Rightarrow \Delta}\ \mathrm{L}{\to} \qquad \dfrac{\Gamma, A \Rightarrow \Delta, B}{\Gamma \Rightarrow \Delta, A \to B}\ \mathrm{R}{\to} $$
trong đó $p$ là một nguyên tử. Có một quy tắc $\mathrm{R}{\vee}$ duy nhất, giữ cả hai phần, và tiền đề trái của $\mathrm{L}{\to}$ không giữ $A \to B$. LJ của Gentzen là LK với nhiều nhất một công thức ở bên phải của mỗi dãy suy diễn [@gentzen1935], và chính hạn chế này làm cho nó trở thành trực giác. Dưới hạn chế đó, $\mathrm{R}{\vee}$ phải chọn một phần, như $\mathrm{R}{\vee}_1$ và $\mathrm{R}{\vee}_2$ làm, và tiền đề trái của $\mathrm{L}{\to}$, có $A$ ở bên phải, mất đi công thức ở bên phải của kết luận.

Đây là luật Peirce trong LK, như `seq -lk "((p → q) → p) → p"` in ra:

```text
R→   ⇒ ((p → q) → p) → p
  L→   (p → q) → p ⇒ p
    R→   ⇒ p, p → q
      Ax   p ⇒ p, q
    Ax   p ⇒ p
```

Bước mà LJ không làm được là dòng thứ ba: dãy suy diễn $\Rightarrow p, p \to q$ giữ $p$ ở bên phải trong khi nó chứng minh $p \to q$, và tiên đề ở trên nó dùng $p$ này. Trong LJ, vế phải của tiền đề trái của $\mathrm{L}{\to}$ sẽ chỉ được là $p \to q$, và $p \Rightarrow q$ không suy dẫn được. Luật $\neg\neg p \to p$ cũng diễn ra như vậy:

```text
R→   ⇒ ¬¬p → p
  L→   ¬¬p ⇒ p
    R→   ⇒ p, ¬p
      Ax   p ⇒ p, ⊥
    L⊥   ⊥ ⇒ p
```

## Tìm kiếm quyết định chân lý cổ điển

Mọi quy tắc của LK có một tính chất mà LJ không có: một phép gán chân trị bác bỏ kết luận khi và chỉ khi nó bác bỏ một tiền đề nào đó. Với $\mathrm{L}{\to}$, kết luận sai dưới $v$ nếu mọi công thức của $\Gamma$ và $A \to B$ đều đúng và mọi công thức của $\Delta$ đều sai; khi đó $A$ sai hoặc $B$ đúng, và do đó tiền đề trái hoặc tiền đề phải sai. Các quy tắc khác được kiểm tra theo cùng cách. Vì vậy thứ tự của các quy tắc không quan trọng, và một phép tìm kiếm không bao giờ phải quay lui.

::: algorithm alg:cutel-lk (Tìm kiếm trong LK)
Đầu vào: một dãy suy diễn $\Gamma \Rightarrow \Delta$. Đầu ra: một phép suy dẫn trong LK, hoặc một phép gán chân trị bác bỏ dãy suy diễn.

1. Nếu một nguyên tử của $\Delta$ nằm trong $\Gamma$, hoặc $\bot$ nằm trong $\Gamma$, thì trả về tiên đề hoặc $\mathrm{L}{\bot}$.
2. Nếu $\Gamma$ hoặc $\Delta$ có một công thức không phải là nguyên tử hay $\bot$ thì áp dụng quy tắc cho công thức đó, ưu tiên vế trái, và tìm kiếm từng tiền đề. Nếu một tiền đề cho một phép gán thì trả về phép gán đó; ngược lại trả về quy tắc đặt trên các phép suy dẫn của các tiền đề.
3. Ngược lại, mọi công thức đều là nguyên tử hoặc $\bot$, không nguyên tử nào nằm ở cả hai vế, và $\bot$ không nằm ở bên trái. Trả về phép gán làm cho các nguyên tử của $\Gamma$ đúng và mọi nguyên tử khác sai.
:::

```go file=examples/F7/seq/lk.go region=cutel-lk
// ProveLK searches for a derivation of Γ ⇒ Δ in G3cp. Each rule of G3cp loses nothing, so the search takes the
// first formula that is not an atom and never goes back. If it gets stuck at a sequent of atoms, it gives the
// assignment that makes the atoms of the left side true and the others false, which refutes Γ ⇒ Δ.
func ProveLK(g, delta []*P) (*LK, map[string]bool) {
    for _, c := range delta {
        if c.Kind == cuho.Atom && index(g, c) >= 0 {
            return &LK{g, delta, Ax, c, nil}, nil
        }
    }
    if index(g, cuho.Falsum()) >= 0 {
        return &LK{g, delta, LBot, nil, nil}, nil
    }
    step := func(rule string, m *P, prem ...[2][]*P) (*LK, map[string]bool) {
        var ds []*LK
        for _, p := range prem {
            d, refute := ProveLK(p[0], p[1])
            if d == nil {
                return nil, refute
            }
            ds = append(ds, d)
        }
        return &LK{g, delta, rule, m, ds}, nil
    }
    for _, m := range g {
        rest := without(g, m)
        switch m.Kind {
        case cuho.And:
            return step(LAnd, m, [2][]*P{with(rest, m.A, m.B), delta})
        case cuho.Or:
            return step(LOr, m, [2][]*P{with(rest, m.A), delta}, [2][]*P{with(rest, m.B), delta})
        case cuho.Imp:
            return step(LImp, m, [2][]*P{rest, with(delta, m.A)}, [2][]*P{with(rest, m.B), delta})
        }
    }
    for _, m := range delta {
        rest := without(delta, m)
        switch m.Kind {
        case cuho.And:
            return step(RAnd, m, [2][]*P{g, with(rest, m.A)}, [2][]*P{g, with(rest, m.B)})
        case cuho.Or:
            return step("R∨", m, [2][]*P{g, with(rest, m.A, m.B)})
        case cuho.Imp:
            return step(RImp, m, [2][]*P{with(g, m.A), with(rest, m.B)})
        }
    }
    refute := map[string]bool{}
    for _, a := range g {
        if a.Kind == cuho.Atom {
            refute[a.Name] = true
        }
    }
    for _, a := range delta {
        if a.Kind == cuho.Atom {
            refute[a.Name] = false
        }
    }
    return nil, refute
}
```

::: theorem thm:cutel-lk (Tính đầy đủ không có cắt của LK)
Một dãy suy diễn $\Gamma \Rightarrow \Delta$ suy dẫn được trong LK khi và chỉ khi nó đúng dưới mọi phép gán chân trị. @alg:cutel-lk dừng trên mọi dãy suy diễn, và nó trả về một phép suy dẫn nếu dãy suy diễn đúng dưới mọi phép gán, và một phép gán bác bỏ nếu không.
:::

::: proof
Mỗi tiền đề của một quy tắc có ít hơn kết luận của nó một phép nối, nên phép tìm kiếm dừng. Mỗi quy tắc đều đúng đắn, vì một phép bác bỏ kết luận cũng bác bỏ một tiền đề, nên một dãy suy diễn suy dẫn được đúng dưới mọi phép gán. Nếu phép tìm kiếm kết thúc tại một dãy suy diễn gồm các nguyên tử ở bước 3 thì phép gán bác bỏ dãy suy diễn đó: nó làm mọi nguyên tử ở bên trái đúng và mọi nguyên tử ở bên phải sai, và $\bot$ không nằm ở bên trái. Một phép bác bỏ một tiền đề là một phép bác bỏ kết luận, nên phép gán đi xuống theo nhánh tới $\Gamma \Rightarrow \Delta$. Vậy nếu dãy suy diễn đúng dưới mọi phép gán thì phép tìm kiếm không thể trả về phép gán nào, và nó trả về một phép suy dẫn.
:::

Phép kiểm thử `TestLK` chạy phép tìm kiếm trên $2000$ công thức ngẫu nhiên và kiểm tra rằng nó suy dẫn được đúng các hằng đúng của bảng chân trị. Trên $p \to q$, nó in ra `no derivation; refuted by p = 1, q = 0`.

Định lý này cho ngay khử cắt cho LK. Thêm vào LK quy tắc cắt
$$ \dfrac{\Gamma \Rightarrow \Delta, D \qquad \Gamma, D \Rightarrow \Delta}{\Gamma \Rightarrow \Delta}\ \mathrm{Cut}. $$
Nó đúng đắn: nếu một phép gán bác bỏ kết luận thì nó bác bỏ tiền đề trái hoặc tiền đề phải, tùy theo giá trị của $D$. Vậy một dãy suy diễn suy dẫn được trong LK + Cut đúng dưới mọi phép gán, và theo @thm:cutel-lk, nó suy dẫn được trong LK. Chứng minh này ngắn, nhưng nó không cho phương pháp nào để biến đổi một phép suy dẫn có cắt, và không cho cận nào cho kích thước của kết quả. Nó cũng phụ thuộc vào định lý đầy đủ, mà với logic vị từ thì cần một chứng minh riêng. Chứng minh của Gentzen cho LK [@gentzen1935] có các trường hợp của @lem:cutel-cut và cũng dùng được cho logic vị từ; trong bối cảnh đó, chi phí của việc khử các cắt lớn hơn nhiều so với @prop:cutel-growth. F13, Lý thuyết chứng minh, sẽ bàn tiếp về điều này.

::: check chk:cutel-lk
1. Hãy dùng @alg:cutel-lk trên $\Rightarrow p \vee \neg p$. Nó dùng những quy tắc nào?
2. @alg:cutel-lk trả về phép gán nào cho $(p \to q) \to p \Rightarrow q$?
3. Vì sao chứng minh của @thm:cutel-lk không dùng được cho LJ?
:::
