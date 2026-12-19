---
title: Các hệ quả của khử cắt
source: content/F7-type-theory/04-cut-elimination/05-cutel-consequences.md
source_hash: "94ab60f0"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn không có cắt dựng dãy suy diễn cuối của nó từ các phần của các công thức của nó và không từ gì khác. Mục này rút ra bốn hệ quả: tính chất công thức con, tính phi mâu thuẫn cùng với tính chất tuyển, tính quyết định được, và định lý nội suy của Craig. Chương 3 đã chứng minh ba hệ quả đầu từ các hạng thức chứng minh chuẩn tắc; ở đây chúng đến từ dạng của các quy tắc, và các chứng minh ngắn hơn.

## Tính chất công thức con

::: proposition prop:cutel-subformula (Tính chất công thức con)
Mọi công thức trong một phép suy dẫn trong LJ là một công thức con của một công thức của dãy suy diễn cuối của nó.
:::

::: proof
Với mỗi quy tắc của LJ, mọi công thức của một tiền đề là một công thức con của một công thức của kết luận: các quy tắc phải và các quy tắc trái cho $\wedge$ và $\vee$ thay một công thức bằng các phần của nó, và các tiền đề của $\mathrm{L}{\to}$ có $A$ ở bên phải và $B$ ở bên trái, cả hai đều là phần của $A \to B$. Quy nạp theo chiều cao cho khẳng định với toàn bộ phép suy dẫn.
:::

Cùng với @thm:cutel-hauptsatz, một dãy suy diễn suy dẫn được trong LJ + Cut có một phép suy dẫn trong đó mọi công thức là một công thức con của dãy suy diễn cuối. Đây là nghĩa mà theo đó một chứng minh qua các bổ đề luôn có thể được thay bằng một chứng minh trực tiếp.

## Tính phi mâu thuẫn và tính chất tuyển

Dãy suy diễn $\Rightarrow \bot$ không suy dẫn được trong LJ + Cut. Theo @thm:cutel-hauptsatz, nếu suy dẫn được thì nó sẽ suy dẫn được trong LJ, và không quy tắc nào của LJ kết thúc bằng $\Rightarrow \bot$: một tiên đề và $\mathrm{L}{\bot}$ cần một công thức ở bên trái, một quy tắc trái cần một công thức để tác động lên, và một quy tắc phải tạo ra một công thức phức hợp ở bên phải. Vậy LJ + Cut phi mâu thuẫn, và theo @thm:cutel-translation, suy diễn tự nhiên trực giác cũng vậy.

::: proposition prop:cutel-disjunction (Tính chất tuyển)
Nếu $\Rightarrow A \vee B$ suy dẫn được trong LJ + Cut thì $\Rightarrow A$ hoặc $\Rightarrow B$ suy dẫn được.
:::

::: proof
Lấy một phép suy dẫn trong LJ, theo @thm:cutel-hauptsatz. Vế trái của dãy suy diễn cuối của nó rỗng, nên quy tắc cuối cùng của nó không phải là một tiên đề, $\mathrm{L}{\bot}$ hay một quy tắc trái. Nó là một quy tắc phải cho $\vee$, và tiền đề của nó là $\Rightarrow A$ hoặc $\Rightarrow B$.
:::

Chứng minh chỉ nhìn vào quy tắc cuối cùng. Hãy so sánh với @prop:cuho-disjunction, vốn cần đến hình dạng của mọi hạng thức chuẩn tắc.

## Tính quyết định được

Tính chất công thức con giới hạn các công thức, nhưng không giới hạn số bản sao của một công thức ở bên trái, và quy tắc $\mathrm{L}{\to}$ giữ công thức chính của nó trong tiền đề trái. Vì vậy phép tìm kiếm của @sec:cutel-sequents có thể chạy mãi mãi, và @sec:cutel-g4ip chỉ ra một dãy suy diễn mà trên đó điều này xảy ra. Các quy tắc cấu trúc của @sec:cutel-structural cho một cận trên của chiều cao mà ta cần tìm kiếm.

::: proposition prop:cutel-decidable (LJ quyết định được)
Có một thuật toán quyết định, với mỗi dãy suy diễn, nó có suy dẫn được trong LJ hay không.
:::

::: proof
Cố định một dãy suy diễn $S$, cho $\mathrm{Sub}$ là tập các công thức con của các công thức của nó, và cho $s$ là số phần tử của $\mathrm{Sub}$. Theo @prop:cutel-subformula, mọi dãy suy diễn $\Gamma \Rightarrow C$ trong một phép suy dẫn của $S$ có các công thức nằm trong $\mathrm{Sub}$. Với một dãy suy diễn suy dẫn được, cho $h^*(\Gamma \Rightarrow C)$ là chiều cao nhỏ nhất của các phép suy dẫn của nó.

Giá trị $h^*(\Gamma \Rightarrow C)$ chỉ phụ thuộc vào tập các công thức của $\Gamma$ và vào $C$, chứ không phụ thuộc vào số bản sao. Thật vậy, nếu $\Gamma$ và $\Gamma'$ có cùng các công thức thì phép co đưa $\Gamma$ về tập các công thức của nó và phép làm yếu đưa tập này tới $\Gamma'$, và cả hai đều giữ nguyên chiều cao (@lem:cutel-weaken, @thm:cutel-admissible).

Bây giờ với mỗi dãy suy diễn suy dẫn được $T$, ta dựng một phép suy dẫn $e(T)$, bằng quy nạp theo $h^*(T)$: lấy một phép suy dẫn của $T$ có chiều cao nhỏ nhất, và thay phép suy dẫn của mỗi tiền đề $T'$ của quy tắc cuối cùng của nó bằng $e(T')$. Vì $h^*(T') \leq h^*(T) - 1$, quy nạp cho thấy $e(T)$ có chiều cao $h^*(T)$, và dọc theo mọi nhánh của $e(T)$, giá trị của $h^*$ giảm thực sự sau mỗi bước. Do đó hai dãy suy diễn trên một nhánh có các giá trị $h^*$ khác nhau, nên chúng khác nhau ở tập các công thức bên trái hoặc ở công thức bên phải. Có nhiều nhất $2^s$ tập và $s$ vế phải, nên một nhánh có nhiều nhất $s \cdot 2^s$ dãy suy diễn, và $h^*(S) \leq s \cdot 2^s$.

Vậy $S$ suy dẫn được khi và chỉ khi nó có một phép suy dẫn có chiều cao không quá $s \cdot 2^s$. Mỗi dãy suy diễn là kết luận của hữu hạn thể hiện của các quy tắc, nên có hữu hạn phép suy dẫn như vậy, và một phép tìm kiếm qua tất cả chúng quyết định được câu hỏi.
:::

Cận này lớn, và phép tìm kiếm mà nó cho thì chậm. @sec:cutel-g4ip đưa ra một phép tính trong đó mọi phép tìm kiếm tự dừng.

## Nội suy

Nếu $A \to B$ là một hằng đúng của logic cổ điển và $A$ và $B$ có chung một số nguyên tử thì có một công thức $I$ theo các nguyên tử chung sao cho $A \to I$ và $I \to B$ là các hằng đúng: lấy $I$ là công thức nói rằng “một phép gán nào đó cho các nguyên tử của $A$ nằm ngoài $B$ làm $A$ đúng”, viết bằng $\vee$ trên hữu hạn lựa chọn. Craig đã chứng minh định lý cho logic vị từ bằng một phép tính không có cắt [@craig1957]. Với logic trực giác, ta không có bảng chân trị, nhưng phép suy dẫn không có cắt cho ta công thức đó.

::: theorem thm:cutel-interpolation (Nội suy Craig)
Cho $\Gamma_1, \Gamma_2 \Rightarrow C$ suy dẫn được trong LJ. Khi đó có một công thức $I$ sao cho $\Gamma_1 \Rightarrow I$ và $\Gamma_2, I \Rightarrow C$ suy dẫn được trong LJ, và mọi nguyên tử của $I$ xuất hiện cả trong $\Gamma_1$ lẫn trong $\Gamma_2, C$. Đặc biệt, nếu $A \Rightarrow B$ suy dẫn được thì có một công thức $I$ với $A \Rightarrow I$ và $I \Rightarrow B$ suy dẫn được, mà các nguyên tử của nó xuất hiện trong cả $A$ lẫn $B$.
:::

Công thức $I$ là một công thức nội suy, và định lý này là **nội suy Craig**. Nó có thể không có nguyên tử nào; khi đó nó được dựng từ $\bot$ và công thức $\top$, mà ta định nghĩa là $\bot \to \bot$. Dãy suy diễn $\Gamma \Rightarrow \top$ suy dẫn được với mọi $\Gamma$, bằng $\mathrm{R}{\to}$ trên $\mathrm{L}{\bot}$. Chứng minh là của Maehara, và nó đi lên một phép suy dẫn không có cắt, luôn giữ trong tay hai phần của vế trái.

::: proof
Quy nạp theo chiều cao của một phép suy dẫn $d$ trong LJ của $\Gamma_1, \Gamma_2 \Rightarrow C$, với mọi cách chia vế trái thành $\Gamma_1$ và $\Gamma_2$. Ta nói rằng một công thức của vế trái *thuộc phần 1* hoặc *thuộc phần 2*. Trong mỗi trường hợp, ta đưa ra $I$ và để bạn đọc kiểm tra rằng các nguyên tử của nó nằm đúng chỗ, điều này suy ra từ cùng tính chất đó của các công thức nội suy của các tiền đề.

*Tiên đề* $\Gamma, p \Rightarrow p$. Nếu $p$ thuộc phần 1, lấy $I = p$: khi đó $\Gamma_1 \Rightarrow p$ và $\Gamma_2, p \Rightarrow p$ là các tiên đề. Nếu $p$ thuộc phần 2, lấy $I = \top$: khi đó $\Gamma_1 \Rightarrow \top$, và $\Gamma_2, \top \Rightarrow p$ là một tiên đề. Quy tắc $\mathrm{L}{\bot}$ cũng vậy, với $I = \bot$ nếu $\bot$ thuộc phần 1 và $I = \top$ nếu không.

*Các quy tắc phải.* Với $\mathrm{R}{\wedge}$, các tiền đề cho $I_1$ và $I_2$ với cùng cách chia, và $I = I_1 \wedge I_2$: ta được $\Gamma_1 \Rightarrow I_1 \wedge I_2$ bằng $\mathrm{R}{\wedge}$, và $\Gamma_2, I_1 \wedge I_2 \Rightarrow A \wedge B$ bằng $\mathrm{L}{\wedge}$, $\mathrm{R}{\wedge}$ và phép làm yếu. Với $\mathrm{R}{\vee}$, lấy công thức nội suy của tiền đề. Với $\mathrm{R}{\to}$, đặt $A$ vào phần 2: một công thức nội suy $I$ của $\Gamma_1 \mid \Gamma_2, A \Rightarrow B$ cho $\Gamma_2, I \Rightarrow A \to B$ bằng $\mathrm{R}{\to}$, và các nguyên tử của nó trong $\Gamma_2, A, B$ nằm trong $\Gamma_2, A \to B$.

*Các quy tắc trái cho $\wedge$ và $\vee$.* Các phần của công thức chính đi vào phần của nó. Với $\mathrm{L}{\wedge}$, tiền đề cho $I$ của kết luận. Với $\mathrm{L}{\vee}$ trên $A \vee B$ thuộc phần 1, các tiền đề cho $I_1$ và $I_2$, và $I = I_1 \vee I_2$: ta được $\Gamma_1 \Rightarrow I_1 \vee I_2$ bằng $\mathrm{L}{\vee}$ và $\mathrm{R}{\vee}$, và $\Gamma_2, I_1 \vee I_2 \Rightarrow C$ bằng $\mathrm{L}{\vee}$. Ở phần 2, $I = I_1 \wedge I_2$.

*$\mathrm{L}{\to}$ trên $A \to B$ thuộc phần 2.* Tiền đề trái $\Gamma, A \to B \Rightarrow A$, với cùng cách chia, cho $J$ với $\Gamma_1 \Rightarrow J$ và $\Gamma_2, J \Rightarrow A$. Tiền đề phải, với $B$ thuộc phần 2, cho $K$ với $\Gamma_1 \Rightarrow K$ và $\Gamma_2', B, K \Rightarrow C$, trong đó $\Gamma_2 = \Gamma_2', A \to B$. Lấy $I = J \wedge K$. Khi đó $\Gamma_1 \Rightarrow J \wedge K$, và $\Gamma_2, J \wedge K \Rightarrow C$ suy ra bằng $\mathrm{L}{\wedge}$ và $\mathrm{L}{\to}$ trên $A \to B$ từ hai dãy suy diễn ở trên, sau khi làm yếu.

*$\mathrm{L}{\to}$ trên $A \to B$ thuộc phần 1.* Ở đây tiền đề trái có $A$ ở bên phải, và $A$ đến từ phần 1, nên ta chia nó theo cách ngược lại: với $\Gamma_2$ là phần thứ nhất, nó cho $J$ với $\Gamma_2 \Rightarrow J$ và $\Gamma_1, J \Rightarrow A$. Tiền đề phải, với $B$ thuộc phần 1, cho $K$ với $\Gamma_1', B \Rightarrow K$ và $\Gamma_2, K \Rightarrow C$, trong đó $\Gamma_1 = \Gamma_1', A \to B$. Lấy $I = J \to K$. Để có $\Gamma_1 \Rightarrow J \to K$, áp dụng $\mathrm{R}{\to}$ rồi $\mathrm{L}{\to}$ trên $A \to B$ cho $\Gamma_1, J \Rightarrow A$ và cho $\Gamma_1', J, B \Rightarrow K$. Để có $\Gamma_2, J \to K \Rightarrow C$, áp dụng $\mathrm{L}{\to}$ trên $J \to K$ cho $\Gamma_2, J \to K \Rightarrow J$ (từ $\Gamma_2 \Rightarrow J$ bằng phép làm yếu) và cho $\Gamma_2, K \Rightarrow C$. Các nguyên tử của $J$ xuất hiện trong $\Gamma_2$ và trong $\Gamma_1, A$, nên trong $\Gamma_1$, và các nguyên tử của $K$ xuất hiện trong $\Gamma_1$ và trong $\Gamma_2, C$.

Với khẳng định cuối, lấy $\Gamma_1 = A$ và $\Gamma_2$ rỗng.
:::

Hàm `Interpolate` chính là chứng minh này. Nó còn rút gọn bằng các luật của $\top$ và $\bot$, chẳng hạn $\top \wedge A = A$, để các công thức nội suy giữ được nhỏ; công thức đã rút gọn tương đương với công thức của chứng minh và không có nguyên tử mới.

```go file=examples/F7/seq/interp.go region=cutel-interpolate
// Interpolate reads an interpolant off a cut-free derivation of Γ1, Γ2 ⇒ C, where g1 lists Γ1 (thm:cutel-
// interpolation): a formula I with Γ1 ⇒ I and Γ2, I ⇒ C, whose atoms occur both in Γ1 and in Γ2, C. It goes up
// the derivation and keeps track of which part each formula of Γ belongs to. At the left premise of L→ the two
// parts change roles, since the formula A on the right of that premise comes from the part that holds A → B.
func Interpolate(d *Deriv, g1 []*P) (*P, error) {
    g2 := minus(d.Seq.Gamma, g1)
    c, m := d.Seq.C, d.Main
    in1 := m != nil && index(g1, m) >= 0
    sub := func(i int, g1 []*P) (*P, error) { return Interpolate(d.Prem[i], g1) }
    two := func(g1a, g1b []*P, join func(a, b *P) *P) (*P, error) {
        a, err := sub(0, g1a)
        if err != nil {
            return nil, err
        }
        b, err := sub(1, g1b)
        if err != nil {
            return nil, err
        }
        return simp(join(a, b)), nil
    }
    switch d.Rule {
    case Ax:
        if index(g1, c) >= 0 {
            return c, nil
        }
        return Top(), nil
    case LBot:
        if index(g1, cuho.Falsum()) >= 0 {
            return cuho.Falsum(), nil
        }
        return Top(), nil
    case RAnd:
        return two(g1, g1, cuho.Cj)
    case ROr1, ROr2, RImp:
        return sub(0, g1)
    case LAnd:
        if in1 {
            return sub(0, with(without(g1, m), m.A, m.B))
        }
        return sub(0, g1)
    case LOr:
        if in1 {
            rest := without(g1, m)
            return two(with(rest, m.A), with(rest, m.B), cuho.Dj)
        }
        return two(g1, g1, cuho.Cj)
    case LImp:
        if in1 { // J with Γ2 ⇒ J and Γ1, J ⇒ A; K from the right premise; I = J → K
            return two(g2, with(without(g1, m), m.B), cuho.Im)
        }
        return two(g1, g1, cuho.Cj)
    }
    return nil, fmt.Errorf("%s at %s: the derivation has a cut", d.Rule, d.Seq)
}
```

Lệnh `seq -interpolate` nhận một dãy suy diễn có một vạch đứng giữa $\Gamma_1$ và $\Gamma_2$. Nó tìm một phép suy dẫn bằng bộ chứng minh của @sec:cutel-g4ip, chuyển nó sang LJ, khử các cắt, đọc ra công thức nội suy và in nó sau `interpolant:`. Sáu ví dụ:

| đầu vào | công thức nội suy |
|---|---|
| `p ∧ q \| q → r ⇒ r ∨ s` | `q` |
| `p → q, p \| q → r ⇒ r` | `q` |
| `p ∨ q, ¬p \| q → r ⇒ r` | `q` |
| `p \| p → q ∧ r ⇒ q` | `p` |
| `s ∧ (p ∨ q) \| (p → r) ∧ (q → r) ⇒ r ∨ t` | `p ∨ q` |
| `p → q \| (p → q) → r ⇒ r` | `p → q` |

Ở dòng thứ ba, $p \vee q$ và $\neg p$ cùng nhau cho $q$, và $q$ là tất cả những gì phần bên phải cần. Ở dòng thứ năm, nguyên tử $s$ chỉ có trong phần 1 và $t$ chỉ có ở bên phải, và không nguyên tử nào trong hai nguyên tử đó nằm trong công thức nội suy. Dòng cuối dùng cả hai trường hợp của $\mathrm{L}{\to}$. Quy tắc trên $(p \to q) \to r$ thuộc phần 2 cho $I = J \wedge K$, với $K = \top$, vì tiền đề phải của nó có $r$ thuộc phần 2. Trong tiền đề trái của nó, $\mathrm{R}{\to}$ đặt $p$ vào phần 2, và quy tắc trên $p \to q$ thuộc phần 1 cho phép kéo theo $J = p \to q$. Chương trình viết $(p \to q) \wedge \top$ thành $p \to q$.

::: check chk:cutel-consequences
1. Vì sao không thể có một phép suy dẫn không có cắt của $\Rightarrow p \vee q$? Hãy dùng chứng minh của @prop:cutel-disjunction.
2. Hãy cho một công thức nội suy của $p \wedge q \mid \;\Rightarrow q \vee r$.
3. Trong chứng minh của @prop:cutel-decidable, $s$ bằng bao nhiêu với dãy suy diễn $\Rightarrow p \to p$, và cận của chiều cao là bao nhiêu?
:::
