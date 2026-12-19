---
title: Dãy suy diễn
source: content/F7-type-theory/04-cut-elimination/01-cutel-sequents.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trong suy diễn tự nhiên, một quy tắc tác động ở đáy của một phép suy dẫn, và một quy tắc loại bỏ tách một công thức ra từ phía trên: quy tắc ${\wedge}\mathrm{E}$ suy dẫn $A$ từ một phép suy dẫn của $A \wedge B$, mà phép suy dẫn này có thể lớn. Gentzen muốn một phép tính trong đó mọi quy tắc đều xây dựng một công thức và không quy tắc nào tách một công thức ra. Ông giữ nguyên các quy tắc đưa vào và biến các quy tắc loại bỏ thành các quy tắc đưa một phép nối vào một giả thiết. Để làm điều đó, một dòng của phép suy dẫn phải liệt kê các giả thiết của nó, và một dòng như vậy là một dãy suy diễn.

## Dãy suy diễn và các quy tắc của LJ

Các công thức là các công thức của Chương 3: các nguyên tử $p$, $q$, $r$, ..., công thức $\bot$, và $A \wedge B$, $A \vee B$ và $A \to B$, với $\neg A$ là viết tắt của $A \to \bot$.

::: definition def:cutel-sequent (Dãy suy diễn)
Một **dãy suy diễn** là một cặp $\Gamma \Rightarrow C$ gồm một đa tập hữu hạn $\Gamma$ các công thức, gọi là *vế trái* của nó, và một công thức $C$, gọi là *vế phải* của nó. Ta đọc nó là “các công thức của $\Gamma$ cho ta $C$”. Ta viết $\Gamma, A$ cho $\Gamma$ với thêm một bản sao của $A$, viết $\Gamma, \Delta$ cho hợp của hai đa tập với các bản sao được cộng lại, và viết $\Rightarrow C$ cho một dãy suy diễn có vế trái rỗng.
:::

Một đa tập là một tập trong đó một phần tử có thể xuất hiện nhiều hơn một lần: thứ tự của $p, q, p$ không quan trọng, nhưng hai bản sao của $p$ thì có. Vậy $p, q, p \Rightarrow r$ và $q, p, p \Rightarrow r$ là cùng một dãy suy diễn, còn $p, q \Rightarrow r$ là một dãy suy diễn khác.

::: definition def:cutel-lj (Phép tính LJ)
Các quy tắc của **phép tính dãy suy diễn** LJ là các quy tắc sau, trong đó $p$ là một nguyên tử, $\Gamma$ là một đa tập bất kỳ và $A$, $B$, $C$ là các công thức bất kỳ:
$$ \dfrac{}{\Gamma, p \Rightarrow p}\ \mathrm{Ax} \qquad \dfrac{}{\Gamma, \bot \Rightarrow C}\ \mathrm{L}{\bot} $$
$$ \dfrac{\Gamma \Rightarrow A \quad \Gamma \Rightarrow B}{\Gamma \Rightarrow A \wedge B}\ \mathrm{R}{\wedge} \qquad \dfrac{\Gamma, A, B \Rightarrow C}{\Gamma, A \wedge B \Rightarrow C}\ \mathrm{L}{\wedge} $$
$$ \dfrac{\Gamma \Rightarrow A}{\Gamma \Rightarrow A \vee B}\ \mathrm{R}{\vee}_1 \qquad \dfrac{\Gamma \Rightarrow B}{\Gamma \Rightarrow A \vee B}\ \mathrm{R}{\vee}_2 \qquad \dfrac{\Gamma, A \Rightarrow C \quad \Gamma, B \Rightarrow C}{\Gamma, A \vee B \Rightarrow C}\ \mathrm{L}{\vee} $$
$$ \dfrac{\Gamma, A \Rightarrow B}{\Gamma \Rightarrow A \to B}\ \mathrm{R}{\to} \qquad \dfrac{\Gamma, A \to B \Rightarrow A \quad \Gamma, B \Rightarrow C}{\Gamma, A \to B \Rightarrow C}\ \mathrm{L}{\to} $$
Các dãy suy diễn phía trên vạch là các *tiền đề* và dãy suy diễn phía dưới là *kết luận*. Trong một quy tắc trái, công thức $A \wedge B$, $A \vee B$ hoặc $A \to B$ của kết luận là *công thức chính*, và quy tắc *tác động lên* nó; trong một quy tắc phải, vế phải của kết luận là công thức chính. Đa tập $\Gamma$ là *ngữ cảnh*. Một *phép suy dẫn* là một cây hữu hạn các dãy suy diễn, trong đó mỗi dãy suy diễn cùng với các dãy suy diễn ngay phía trên nó là một trường hợp của một quy tắc; nó là một phép suy dẫn của dãy suy diễn ở gốc, gọi là *dãy suy diễn cuối*. Một dãy suy diễn là *suy dẫn được trong LJ* nếu nó có một phép suy dẫn.
:::

Các quy tắc phải là các quy tắc đưa vào của suy diễn tự nhiên, với các giả thiết được viết ở bên trái. Các quy tắc trái làm công việc của các quy tắc loại bỏ: $\mathrm{L}{\wedge}$ nói rằng điều gì suy ra từ $A$ và $B$ thì suy ra từ $A \wedge B$, và $\mathrm{L}{\to}$ nói rằng nếu $\Gamma$ cho ta $A$ thì có thể thay $A \to B$ bằng $B$. Tiền đề trái của $\mathrm{L}{\to}$ giữ lại $A \to B$, và không tiền đề nào khác giữ lại công thức chính của nó; @sec:cutel-g4ip cho thấy vì sao điều này quan trọng đối với việc tìm kiếm.

LJ nguyên bản của Gentzen có nhiều quy tắc hơn: các quy tắc thêm một công thức vào vế trái, bỏ đi một bản sao thứ hai của nó, hoặc đổi thứ tự các công thức [@gentzen1935]. Phép tính ở trên không có quy tắc nào như vậy. Thứ tự không còn nữa vì $\Gamma$ là một đa tập, và @sec:cutel-structural chỉ ra rằng hai việc còn lại có thể làm mà không cần quy tắc. Phép tính ở dạng này bắt nguồn từ phép tính G3 của Kleene [@kleene1952], và trong [@troelstra2000] nó được gọi là G3ip. Ta giữ tên LJ cho nó.

Đây là một phép suy dẫn của $p \wedge q \Rightarrow q \wedge p$:
$$ \dfrac{\dfrac{\dfrac{}{p, q \Rightarrow q}\ \mathrm{Ax} \qquad \dfrac{}{p, q \Rightarrow p}\ \mathrm{Ax}}{p, q \Rightarrow q \wedge p}\ \mathrm{R}{\wedge}}{p \wedge q \Rightarrow q \wedge p}\ \mathrm{L}{\wedge} $$
Đọc từ dưới lên, nó là một quá trình tìm kiếm. Dãy suy diễn $p \wedge q \Rightarrow q \wedge p$ chỉ có thể kết thúc bằng $\mathrm{L}{\wedge}$ trên $p \wedge q$ hoặc bằng $\mathrm{R}{\wedge}$, và mỗi quy tắc đều cho biết cần tìm những tiền đề nào. Mọi công thức trong một tiền đề của một quy tắc của LJ là một công thức con của một công thức trong kết luận của nó, nên việc tìm kiếm không bao giờ phải đoán một công thức. @sec:cutel-consequences rút ra các hệ quả của điều này.

::: definition def:cutel-height (Chiều cao và kích thước)
*Chiều cao* của một phép suy dẫn là số quy tắc trên nhánh dài nhất của nó, và *kích thước* của nó là số quy tắc của nó. Một tiên đề $\mathrm{Ax}$ hoặc $\mathrm{L}{\bot}$ đứng một mình có chiều cao $1$ và kích thước $1$.
:::

Phép suy dẫn ở trên có chiều cao $3$ và kích thước $4$. Các chứng minh của chương này đi theo quy nạp trên chiều cao. Vì một tiền đề của một quy tắc có một phép suy dẫn với chiều cao nhỏ hơn kết luận của nó, đây là phép quy nạp trên phép suy dẫn của F2 (@lem:pnd-induction-derivations) dưới một dạng khác.

Tiên đề cần một nguyên tử. Một dãy suy diễn $\Gamma, A \Rightarrow A$ với $A$ phức hợp vẫn suy dẫn được, và phép suy dẫn tách $A$ ra ở cả hai vế.

::: lemma lem:cutel-identity (Đồng nhất)
Với mọi đa tập $\Gamma$ và mọi công thức $A$, dãy suy diễn $\Gamma, A \Rightarrow A$ suy dẫn được trong LJ.
:::

::: proof
Quy nạp theo $A$. Nếu $A$ là một nguyên tử, dùng $\mathrm{Ax}$, và nếu $A = \bot$, dùng $\mathrm{L}{\bot}$. Nếu $A = B \wedge C$, giả thiết quy nạp cho $\Gamma, C, B \Rightarrow B$ và $\Gamma, B, C \Rightarrow C$; $\mathrm{R}{\wedge}$ cho $\Gamma, B, C \Rightarrow B \wedge C$ và $\mathrm{L}{\wedge}$ cho $\Gamma, B \wedge C \Rightarrow B \wedge C$. Nếu $A = B \vee C$, giả thiết quy nạp cho $\Gamma, B \Rightarrow B$ và $\Gamma, C \Rightarrow C$, rồi $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ và sau đó $\mathrm{L}{\vee}$ cho $\Gamma, B \vee C \Rightarrow B \vee C$. Nếu $A = B \to C$, giả thiết quy nạp cho $\Gamma, B \to C, B \Rightarrow B$ và $\Gamma, B, C \Rightarrow C$, đó là các tiền đề của $\mathrm{L}{\to}$ với kết luận $\Gamma, B \to C, B \Rightarrow C$, và $\mathrm{R}{\to}$ cho $\Gamma, B \to C \Rightarrow B \to C$.
:::

Hàm `Id` của gói xây dựng phép suy dẫn này.

## Một bộ kiểm tra phép suy dẫn

Gói `examples/F7/seq` dùng các công thức của `examples/F7/cuho`. Một `Sequent` có một slice `Gamma` mà nó xem như một đa tập và một công thức `C`, và một `Deriv` có dãy suy diễn cuối của nó, tên quy tắc cuối cùng, công thức chính (công thức cắt đối với phép cắt của @sec:cutel-structural) và các phép suy dẫn của các tiền đề.

::: algorithm alg:cutel-lj (Kiểm tra một phép suy dẫn trong LJ)
Đầu vào: một phép suy dẫn $d$. Đầu ra: không có gì nếu mọi bước của $d$ là một trường hợp của một quy tắc của LJ, và nếu không thì một bước không phải như vậy, cùng với lý do. Các tiền đề của một quy tắc được kiểm tra trước quy tắc, nên bước được báo cáo có các bước đúng phía trên nó.

1. Kiểm tra các phép suy dẫn của các tiền đề của $d$; nếu một trong số chúng thất bại, trả về thất bại đó.
2. Kiểm tra rằng quy tắc cuối của $d$ có đúng số tiền đề.
3. Với $\mathrm{Ax}$, kiểm tra rằng vế phải là một nguyên tử của vế trái, và với $\mathrm{L}{\bot}$, kiểm tra rằng $\bot$ nằm ở bên trái. Với một quy tắc phải, kiểm tra rằng vế phải có phép nối của quy tắc và mỗi tiền đề là dãy suy diễn mà quy tắc đòi hỏi, với các vế trái được so sánh như các đa tập. Với một quy tắc trái, kiểm tra rằng công thức chính nằm ở bên trái với phép nối của quy tắc, bỏ đi một bản sao của nó, và so sánh các tiền đề theo cùng cách.
:::

```go file=examples/F7/seq/seq.go region=cutel-check
// Check tests that every step of d is an instance of a rule of LJ, and gives the first step that is not.
func Check(d *Deriv) error {
    for _, p := range d.Prem {
        if err := Check(p); err != nil {
            return err
        }
    }
    return checkStep(d)
}

// checkStep tests the last step of d, and not its premises.
func checkStep(d *Deriv) error {
    g, c := d.Seq.Gamma, d.Seq.C
    bad := func(why string) error { return fmt.Errorf("%s at %s: %s", d.Rule, d.Seq, why) }
    n := map[string]int{Ax: 0, LBot: 0, RAnd: 2, LAnd: 1, ROr1: 1, ROr2: 1, LOr: 2, RImp: 1, LImp: 2, Cut: 2}
    want, ok := n[d.Rule]
    if !ok {
        return bad("no such rule")
    }
    if len(d.Prem) != want {
        return bad(fmt.Sprintf("%d premises, not %d", len(d.Prem), want))
    }
    prem := func(i int, gamma []*P, cc *P) bool {
        s := d.Prem[i].Seq
        return same(s.Gamma, gamma) && cuho.Equal(s.C, cc)
    }
    left := func(k cuho.PKind) ([]*P, bool) {
        if d.Main == nil || d.Main.Kind != k || index(g, d.Main) < 0 {
            return nil, false
        }
        return without(g, d.Main), true
    }
    switch d.Rule {
    case Ax:
        if c.Kind != cuho.Atom || index(g, c) < 0 {
            return bad("the right side is not an atom of the left side")
        }
    case LBot:
        if index(g, cuho.Falsum()) < 0 {
            return bad("no ⊥ on the left")
        }
    case RAnd:
        if c.Kind != cuho.And || !prem(0, g, c.A) || !prem(1, g, c.B) {
            return bad("the premises are not Γ ⇒ A and Γ ⇒ B")
        }
    case ROr1, ROr2:
        side := c.A
        if d.Rule == ROr2 {
            side = c.B
        }
        if c.Kind != cuho.Or || !prem(0, g, side) {
            return bad("the premise is not Γ ⇒ A or Γ ⇒ B")
        }
    case RImp:
        if c.Kind != cuho.Imp || !prem(0, with(g, c.A), c.B) {
            return bad("the premise is not Γ, A ⇒ B")
        }
    case LAnd:
        rest, ok := left(cuho.And)
        if !ok || !prem(0, with(rest, d.Main.A, d.Main.B), c) {
            return bad("the premise is not Γ, A, B ⇒ C")
        }
    case LOr:
        rest, ok := left(cuho.Or)
        if !ok || !prem(0, with(rest, d.Main.A), c) || !prem(1, with(rest, d.Main.B), c) {
            return bad("the premises are not Γ, A ⇒ C and Γ, B ⇒ C")
        }
    case LImp:
        rest, ok := left(cuho.Imp)
        if !ok || !prem(0, g, d.Main.A) || !prem(1, with(rest, d.Main.B), c) {
            return bad("the premises are not Γ, A → B ⇒ A and Γ, B ⇒ C")
        }
    case Cut:
        if d.Main == nil || !prem(0, g, d.Main) || !prem(1, with(g, d.Main), c) {
            return bad("the premises are not Γ ⇒ D and Γ, D ⇒ C")
        }
    }
    return nil
}
```

Hàm `Show` in một phép suy dẫn từ dãy suy diễn cuối trở lên, mỗi dòng một quy tắc, với các tiền đề của một quy tắc được thụt vào dưới nó. Ví dụ `ExampleCheck` của gói xây dựng phép suy dẫn ở trên, kiểm tra nó, rồi thay tiên đề bên phải bằng một bước khẳng định $q \Rightarrow p$:

```text
L∧   p ∧ q ⇒ q ∧ p
  R∧   p, q ⇒ q ∧ p
    Ax   p, q ⇒ q
    Ax   p, q ⇒ p
<nil>
Ax at q ⇒ p: the right side is not an atom of the left side
```

Lần kiểm tra thứ nhất không trả về lỗi, và Go in điều này thành `<nil>`. Lần thứ hai thất bại ở trên cùng, vì bộ kiểm tra kiểm tra các tiền đề trước. @sec:cutel-g4ip đưa ra bộ chứng minh tìm các phép suy dẫn, và lệnh `seq -prove` của nó in chúng theo cùng định dạng.

::: check chk:cutel-sequents
1. Cho một phép suy dẫn của $\Rightarrow p \to (q \to p)$ trong LJ.
2. Những quy tắc nào của LJ có thể kết thúc một phép suy dẫn của $p \vee q \Rightarrow q \vee p$? Những quy tắc nào trong số đó dẫn tới một phép suy dẫn?
3. $p, p \Rightarrow q \wedge p$ có phải cùng một dãy suy diễn với $p \Rightarrow q \wedge p$ không? Dãy nào trong hai dãy đó suy dẫn được?
:::
