---
title: Khử cắt
source: content/F7-type-theory/04-cut-elimination/04-cutel-hauptsatz.md
source_hash: "b32364df"
translator: agent
reviewed_by: ""
---

Mục này chứng minh Hauptsatz của Gentzen, định lý chính trong bài báo của ông [@gentzen1935]: mọi dãy suy diễn mà LJ + Cut suy dẫn được thì LJ suy dẫn được mà không cần phép cắt. Chứng minh là một chương trình lấy các phép cắt ra khỏi một phép suy dẫn từng cái một, và chương trình cho thấy cái giá phải trả: một phép suy dẫn có thể tăng theo hàm mũ khi các phép cắt của nó bị khử.

::: theorem thm:cutel-hauptsatz (Hauptsatz, Gentzen)
Nếu một dãy suy diễn suy dẫn được trong LJ + Cut thì nó suy dẫn được trong LJ.
:::

Định lý này là **khử cắt**. Cốt lõi của nó là một bổ đề về một phép cắt có các tiền đề không chứa phép cắt nào. Ta đo một công thức $D$ bằng số $|D|$ các phép nối của nó, và đo một phép suy dẫn $d$ bằng chiều cao $h(d)$ của nó (@def:cutel-height).

::: lemma lem:cutel-cut (Một phép cắt)
Nếu $d_1$ suy dẫn $\Gamma \Rightarrow D$ và $d_2$ suy dẫn $\Gamma, D \Rightarrow C$ trong LJ, thì $\Gamma \Rightarrow C$ suy dẫn được trong LJ.
:::

::: proof
Quy nạp theo cặp $(|D|, h(d_1) + h(d_2))$ với thứ tự từ điển: khẳng định có thể được dùng cho một công thức cắt có ít phép nối hơn với chiều cao bất kỳ, và cho cùng công thức cắt với tổng chiều cao nhỏ hơn. Có ba trường hợp.

*Trường hợp 1: $d_1$ kết thúc bằng một tiên đề hoặc một quy tắc trái.* Khi đó $D$ không đóng vai trò gì trong quy tắc cuối của $d_1$, và phép cắt di chuyển lên trong $d_1$. Nếu $d_1$ là tiên đề $\Gamma', p \Rightarrow p$, thì $D = p$ nằm trong $\Gamma$, và phép co (@thm:cutel-admissible) biến $\Gamma, D \Rightarrow C$ thành $\Gamma \Rightarrow C$. Nếu $d_1$ là $\mathrm{L}{\bot}$, thì $\bot$ nằm trong $\Gamma$ và $\Gamma \Rightarrow C$ là một trường hợp của $\mathrm{L}{\bot}$. Nếu $d_1$ kết thúc bằng $\mathrm{L}{\wedge}$ trên $A \wedge B$, với $\Gamma = \Gamma', A \wedge B$, tiền đề của nó suy dẫn $\Gamma', A, B \Rightarrow D$, và phép nghịch đảo (@prop:cutel-inversion) biến $d_2$ thành một phép suy dẫn của $\Gamma', A, B, D \Rightarrow C$ không cao hơn. Giả thiết quy nạp, với tổng chiều cao nhỏ hơn, cho $\Gamma', A, B \Rightarrow C$, và $\mathrm{L}{\wedge}$ cho $\Gamma \Rightarrow C$. Các quy tắc $\mathrm{L}{\vee}$ và $\mathrm{L}{\to}$ đi theo cùng cách: cắt mỗi tiền đề có vế phải là $D$ với $d_2$ đã được nghịch đảo cho khớp, và giữ nguyên tiền đề trái của $\mathrm{L}{\to}$.

*Trường hợp 2: $d_1$ kết thúc bằng một quy tắc phải, và $d_2$ không kết thúc bằng một quy tắc trái tác động lên $D$.* Lúc này $D$ là phức hợp, và phép cắt di chuyển lên trong $d_2$. Nếu $d_2$ là một tiên đề, nguyên tử $C$ của nó nằm trong $\Gamma, D$ và khác $D$, nên nó nằm trong $\Gamma$ và $\Gamma \Rightarrow C$ là một tiên đề; $\mathrm{L}{\bot}$ cũng vậy. Nếu $d_2$ kết thúc bằng một quy tắc phải, cắt $d_1$ với mỗi tiền đề, sau khi làm yếu $d_1$ bằng $A$ đối với tiền đề $\Gamma, D, A \Rightarrow B$ của $\mathrm{R}{\to}$, rồi áp dụng quy tắc. Nếu $d_2$ kết thúc bằng một quy tắc trái trên một công thức $E$ của $\Gamma$, mỗi tiền đề vẫn có $D$ ở bên trái; cắt nó với $d_1$ đã được nghịch đảo theo vế trái của tiền đề đó (hoặc với chính $d_1$, đối với tiền đề trái của $\mathrm{L}{\to}$), rồi áp dụng quy tắc. Trong mỗi phép cắt này, công thức cắt là $D$, phép suy dẫn lấy từ $d_1$ không cao hơn $d_1$, và tiền đề của $d_2$ thấp hơn $d_2$.

*Trường hợp 3: $d_1$ kết thúc bằng quy tắc phải cho $D$ và $d_2$ kết thúc bằng quy tắc trái cho $D$.* Phép cắt là *phép cắt chính*, và ta thay nó bằng các phép cắt trên các phần của $D$.

Nếu $D = A \wedge B$, các tiền đề của $d_1$ suy dẫn $\Gamma \Rightarrow A$ và $\Gamma \Rightarrow B$, và tiền đề của $d_2$ suy dẫn $\Gamma, A, B \Rightarrow C$. Một phép cắt trên $A$, giữa $\Gamma, B \Rightarrow A$ (phép làm yếu) và $\Gamma, B, A \Rightarrow C$, cho $\Gamma, B \Rightarrow C$, và một phép cắt trên $B$ với $\Gamma \Rightarrow B$ cho $\Gamma \Rightarrow C$. Cả hai công thức cắt đều có ít phép nối hơn $D$.

Nếu $D = A \vee B$ và $d_1$ kết thúc bằng $\mathrm{R}{\vee}_1$, tiền đề của nó suy dẫn $\Gamma \Rightarrow A$, và một phép cắt trên $A$ với tiền đề trái $\Gamma, A \Rightarrow C$ của $d_2$ cho $\Gamma \Rightarrow C$. Quy tắc $\mathrm{R}{\vee}_2$ cũng vậy với $B$.

Nếu $D = A \to B$, tiền đề của $d_1$ suy dẫn $\Gamma, A \Rightarrow B$, và các tiền đề của $d_2$ suy dẫn $\Gamma, A \to B \Rightarrow A$ và $\Gamma, B \Rightarrow C$. Ba phép cắt thay cho phép cắt trên $D$:

1. một phép cắt trên $D$ giữa $d_1$ và tiền đề trái của $d_2$ cho $\Gamma \Rightarrow A$; công thức cắt vẫn như cũ, nhưng tiền đề của $d_2$ thấp hơn $d_2$;
2. một phép cắt trên $A$ giữa phép suy dẫn này của $\Gamma \Rightarrow A$ và tiền đề $\Gamma, A \Rightarrow B$ của $d_1$ cho $\Gamma \Rightarrow B$;
3. một phép cắt trên $B$ giữa $\Gamma \Rightarrow B$ và tiền đề phải $\Gamma, B \Rightarrow C$ của $d_2$ cho $\Gamma \Rightarrow C$.

Phép cắt thứ hai và thứ ba có các tiền đề với chiều cao bất kỳ, điều mà phép quy nạp cho phép vì $|A| < |D|$ và $|B| < |D|$. Giả thiết quy nạp lần lượt khử từng phép cắt.
:::

@fig:cutel-principal vẽ trường hợp của một phép kéo theo. Đó là bước của chứng minh mà tại đó công thức cắt trở nên nhỏ hơn. Giống như các trường hợp 1 và 2, nó có thể làm phép suy dẫn lớn hơn: phép suy dẫn $d_1$ được dùng hai lần, một lần trong phép cắt mới thứ nhất và một lần, qua tiền đề của nó, trong phép cắt thứ hai.

::: figure fig:cutel-principal {fig=f7-cutel-principal width=1.0}
Phép cắt chính trên $A \to B$. Phía trên, phép cắt: tiền đề trái $d_1$ của nó kết thúc bằng $\mathrm{R}{\to}$ từ một phép suy dẫn $f_1$ của $\Gamma, A \Rightarrow B$, và tiền đề phải $d_2$ của nó kết thúc bằng $\mathrm{L}{\to}$ từ các phép suy dẫn $e_1$ của $\Gamma, A \to B \Rightarrow A$ và $e_2$ của $\Gamma, B \Rightarrow C$. Phía dưới, ba phép cắt của chứng minh @lem:cutel-cut thay thế nó: lại là phép cắt trên $A \to B$, nhưng với tiền đề thấp hơn $e_1$; sau đó là một phép cắt trên $A$ với $f_1$; rồi một phép cắt trên $B$ với $e_2$. Mỗi phép cắt có công thức cắt của nó ghi bên cạnh tên.
:::

::: proof (của @thm:cutel-hauptsatz)
Quy nạp theo số phép cắt. Nếu một phép suy dẫn có một phép cắt, lấy một phép cắt không có phép cắt nào phía trên nó. Các tiền đề của nó là các phép suy dẫn trong LJ, nên @lem:cutel-cut thay phép cắt và các phép suy dẫn phía trên nó bằng một phép suy dẫn trong LJ có cùng dãy suy diễn cuối. Phép suy dẫn mới có ít hơn một phép cắt.
:::

## Chương trình

Chứng minh của bổ đề là hàm `elim`, với cùng ba trường hợp. Mỗi lần gọi là một bước, và các bước được đếm.

```go file=examples/F7/seq/cut.go region=cutel-elim
// elim takes cut-free derivations d1 of Γ ⇒ D and d2 of Γ, D ⇒ C and gives a cut-free derivation of Γ ⇒ C, by the
// cases of the proof of lem:cutel-cut: d1 does not end with a rule for D (the cut moves up into d1); d2 does
// not end with a rule for D (the cut moves up into d2); or both do, and the cut is replaced by cuts on the parts
// of D. Each call is one step; steps counts them.
func elim(d1, d2 *Deriv, steps *int) *Deriv {
    *steps++
    g, dd, c := d1.Seq.Gamma, d1.Seq.C, d2.Seq.C
    switch d1.Rule {
    case Ax: // D is an atom of Γ: contract the two copies in d2
        return Contract(d2, dd)
    case LBot:
        return mk(g, c, LBot, nil)
    case LAnd:
        return mk(g, c, LAnd, d1.Main, elim(d1.Prem[0], InvAnd(d2, d1.Main), steps))
    case LOr:
        r0 := elim(d1.Prem[0], InvOr(d2, d1.Main, 0), steps)
        r1 := elim(d1.Prem[1], InvOr(d2, d1.Main, 1), steps)
        return mk(g, c, LOr, d1.Main, r0, r1)
    case LImp:
        return mk(g, c, LImp, d1.Main, d1.Prem[0], elim(d1.Prem[1], InvImpL(d2, d1.Main), steps))
    }
    // d1 ends with the right rule for D
    if !acts(d2, dd) {
        switch d2.Rule {
        case Ax:
            return mk(g, c, Ax, c)
        case LBot:
            return mk(g, c, LBot, nil)
        case RAnd, ROr1, ROr2:
            prem := make([]*Deriv, len(d2.Prem))
            for i, p := range d2.Prem {
                prem[i] = elim(d1, p, steps)
            }
            return mk(g, c, d2.Rule, nil, prem...)
        case RImp:
            return mk(g, c, RImp, nil, elim(Weaken(d1, c.A), d2.Prem[0], steps))
        case LAnd:
            return mk(g, c, LAnd, d2.Main, elim(InvAnd(d1, d2.Main), d2.Prem[0], steps))
        case LOr:
            r0 := elim(InvOr(d1, d2.Main, 0), d2.Prem[0], steps)
            r1 := elim(InvOr(d1, d2.Main, 1), d2.Prem[1], steps)
            return mk(g, c, LOr, d2.Main, r0, r1)
        }
        // L→ on a formula M of Γ: the left premise keeps Γ, the right one has B for M
        r0 := elim(d1, d2.Prem[0], steps)
        r1 := elim(InvImpL(d1, d2.Main), d2.Prem[1], steps)
        return mk(g, c, LImp, d2.Main, r0, r1)
    }
    // both premises end with a rule for D: cut on the parts of D
    switch dd.Kind {
    case cuho.And: // Γ ⇒ A and Γ ⇒ B against Γ, A, B ⇒ C
        r := elim(Weaken(d1.Prem[0], dd.B), d2.Prem[0], steps) // Γ, B ⇒ C
        return elim(d1.Prem[1], r, steps)
    case cuho.Or: // Γ ⇒ A against Γ, A ⇒ C, or Γ ⇒ B against Γ, B ⇒ C
        side := 0
        if d1.Rule == ROr2 {
            side = 1
        }
        return elim(d1.Prem[0], d2.Prem[side], steps)
    }
    // Γ, A ⇒ B against Γ, A → B ⇒ A and Γ, B ⇒ C
    a := elim(d1, d2.Prem[0], steps)  // Γ ⇒ A, a cut on D with a lower d2
    b := elim(a, d1.Prem[0], steps)   // Γ ⇒ B, a cut on A
    return elim(b, d2.Prem[1], steps) // Γ ⇒ C, a cut on B
}
```

::: algorithm alg:cutel-eliminate (Khử các phép cắt)
Đầu vào: một phép suy dẫn $d$ trong LJ + Cut. Đầu ra: một phép suy dẫn trong LJ có cùng dãy suy diễn cuối, và một bản ghi cho mỗi phép cắt.

1. Thay phép suy dẫn của mỗi tiền đề của quy tắc cuối của $d$ bằng kết quả của nó qua thuật toán này, sao cho các tiền đề không có phép cắt nào.
2. Nếu quy tắc cuối không phải là một phép cắt, trả về $d$ với các tiền đề mới.
3. Nếu nó là một phép cắt, áp dụng thủ tục của @lem:cutel-cut (hàm `elim`) cho hai tiền đề, ghi lại công thức cắt, kích thước của các tiền đề, số bước và kích thước của kết quả, rồi trả về kết quả.
:::

```go file=examples/F7/seq/cut.go region=cutel-eliminate
// Eliminate removes every cut of d, the upper cuts first, and records each one.
func Eliminate(d *Deriv) (*Deriv, []CutStep) {
    var log []CutStep
    var walk func(d *Deriv) *Deriv
    walk = func(d *Deriv) *Deriv {
        prem := make([]*Deriv, len(d.Prem))
        for i, p := range d.Prem {
            prem[i] = walk(p)
        }
        if d.Rule != Cut {
            return mk(d.Seq.Gamma, d.Seq.C, d.Rule, d.Main, prem...)
        }
        steps := 0
        r := elim(prem[0], prem[1], &steps)
        r = mk(d.Seq.Gamma, d.Seq.C, r.Rule, r.Main, r.Prem...)
        log = append(log, CutStep{d.Main, prem[0].Size(), prem[1].Size(), r.Size(), steps})
        return r
    }
    return walk(d), log
}
```

Trên phép suy dẫn của @sec:cutel-translation, `seq -cut` in tiếp sau phép suy dẫn bản ghi của phép cắt, phép suy dẫn không có phép cắt và hạng thức của nó:

```text
cut on q ∧ p: premises of 5 and 2 rules, 5 steps, 2 rules after
cut-free: rules 3
R→   ⇒ p ∧ q → q
  L∧   p ∧ q ⇒ q
    Ax   p, q ⇒ q
term: λx1:p ∧ q.snd x1
```

Các bước như sau. Tiền đề trái kết thúc bằng $\mathrm{R}{\wedge}$ và tiền đề phải kết thúc bằng $\mathrm{L}{\wedge}$ trên $q \wedge p$, nên phép cắt là phép cắt chính (trường hợp 3). Nó trở thành một phép cắt trên $q$ và sau đó một phép cắt trên $p$. Phép cắt trên $q$ có tiền đề trái kết thúc bằng $\mathrm{L}{\wedge}$ trên $p \wedge q$, nên nó di chuyển lên trong tiền đề đó (trường hợp 1) và gặp tiên đề $p, q \Rightarrow q$, trở thành một phép co. Phép cắt trên $p$ đi theo cùng cách. Tổng cộng năm lần gọi để lại $\mathrm{L}{\wedge}$ trên một tiên đề, và hạng thức là dạng chuẩn mà phép rút gọn của Chương 3 cho ra, $\lambda x_1{:}p \wedge q.\operatorname{snd} x_1$. @fig:cutel-opening vẽ hai phép suy dẫn.

## Cái giá của việc khử cắt

Một phép cắt là một bổ đề, và khử nó nghĩa là chứng minh lại bổ đề tại mỗi chỗ nó được dùng. Nếu một bổ đề được dùng trong hai nhánh, chứng minh của nó bị sao chép, và nếu chứng minh của một bổ đề dùng một bổ đề khác hai lần, các bản sao nhân lên. Sau đây là một họ các dãy suy diễn mà điều này xảy ra ở mọi tầng.

Với $n \geq 0$, cho $\Gamma_n$ là đa tập gồm $q_0$ và, với $i = 1, \ldots, n$, các công thức
$$ a_i \vee b_i, \qquad q_{i-1} \to a_i \to q_i, \qquad q_{i-1} \to b_i \to q_i, $$
tất cả với các nguyên tử phân biệt. Dãy suy diễn $\Gamma_n \Rightarrow q_n$ suy dẫn được: từ $q_{i-1}$, một phép tách trường hợp trên $a_i \vee b_i$ cho $q_i$ trong cả hai trường hợp. Phép suy dẫn $D_n$ của hàm `Family` chứng minh mỗi $q_i$ một lần, như một bổ đề, rồi cắt nó vào:
$$ \dfrac{L_1 \qquad \dfrac{L_2 \qquad \dfrac{\vdots}{\Gamma_n, q_1, q_2 \Rightarrow q_n}}{\Gamma_n, q_1 \Rightarrow q_n}\ \mathrm{Cut}}{\Gamma_n \Rightarrow q_n}\ \mathrm{Cut} $$
trong đó $L_i$ suy dẫn $\Gamma_n, q_1, \ldots, q_{i-1} \Rightarrow q_i$ bằng $\mathrm{L}{\vee}$ trên $a_i \vee b_i$, và trong nhánh của $a_i$ bằng $\mathrm{L}{\to}$ trên $q_{i-1} \to a_i \to q_i$ và trên $a_i \to q_i$, trên ba tiên đề; nhánh của $b_i$ cũng vậy. Đỉnh của cột bên phải là tiên đề $\Gamma_n, q_1, \ldots, q_n \Rightarrow q_n$.

::: proposition prop:cutel-growth (Sự tăng trưởng của khử cắt)
Phép suy dẫn $D_n$ có $n$ phép cắt và $12n + 1$ quy tắc. Phép suy dẫn không có phép cắt mà @alg:cutel-eliminate tạo ra từ nó có $10 \cdot 2^n - 9$ quy tắc.
:::

::: proof
Mỗi bổ đề $L_i$ có $11$ quy tắc: $\mathrm{L}{\vee}$ và hai nhánh, mỗi nhánh $5$ quy tắc. Cùng với phép cắt của nó, mỗi tầng có $12$ quy tắc, và tiên đề ở đỉnh cho tổng $12n + 1$.

Cho $r_i$ là kích thước của phép suy dẫn không có phép cắt mà thuật toán tạo ra từ phần của $D_n$ phía trên phép cắt trên $q_{i-1}$, tức là phần bắt đầu bằng phép cắt trên $q_i$; vậy $r_{n+1} = 1$, ứng với tiên đề ở đỉnh, và câu trả lời là $r_1$. Thuật toán khử các phép cắt phía trên trước, nên phép cắt trên $q_i$ được áp dụng cho $L_i$ và cho một phép suy dẫn không có phép cắt $R$ có kích thước $r_{i+1}$. Không quy tắc nào của $R$ tác động lên một công thức của tầng $i$ hay lên $q_i$, nên phép nghịch đảo trên các công thức này và phép co $q_i$ chỉ thay đổi các vế trái của $R$ chứ không thay đổi kích thước của nó. Bây giờ $L_i$ kết thúc bằng $\mathrm{L}{\vee}$, một quy tắc trái (trường hợp 1), nên phép cắt đi vào cả hai nhánh, với hai bản sao đã nghịch đảo của $R$. Trong mỗi nhánh, phép cắt đi qua $\mathrm{L}{\to}$ hai lần, mỗi lần giữ lại tiên đề của tiền đề trái, và gặp tiên đề $q_i \Rightarrow q_i$, trở thành một phép co của $R$. Mỗi nhánh cho $2 + 2 + r_{i+1}$ quy tắc, và cùng với $\mathrm{L}{\vee}$,
$$ r_i = 2 r_{i+1} + 9. $$
Vậy $r_i + 9 = 2 (r_{i+1} + 9)$, và $r_1 + 9 = 2^n (r_{n+1} + 9) = 10 \cdot 2^n$.
:::

Lệnh `seq -growth 10` dựng $D_n$ với $n = 0, \ldots, 10$, khử các phép cắt của nó, và cũng chạy bộ chứng minh của @sec:cutel-g4ip trên $\Gamma_n \Rightarrow q_n$:

```text
n  cuts  rules  cut-free  G4ip
0  0     1      1         1
1  1     13     11        9
2  2     25     31        27
3  3     37     71        75
4  4     49     151       195
5  5     61     311       483
6  6     73     631       1155
7  7     85     1271      2691
8  8     97     2551      6147
9  9     109    5111      13827
10 10    121    10231     30723
```

@fig:cutel-growth vẽ ba cột này. Mệnh đề nói về đầu ra của một thuật toán. Nó không nói rằng mọi phép suy dẫn không có phép cắt của $\Gamma_n \Rightarrow q_n$ đều lớn, và ta không chứng minh điều đó ở đây. Từ $n = 3$ trở đi, các phép suy dẫn mà G4ip tìm được còn lớn hơn nữa, và tỉ số của chúng với cột không có phép cắt tăng theo $n$ (@exr:cutel-growth-g4ip), vì bộ chứng minh tách trường hợp trên các phép tuyển mà không dùng bổ đề. Mỗi phép cắt trong $D_n$ có công thức cắt là một nguyên tử, nên sự tăng trưởng đến từ việc sao chép chứ không phải từ trường hợp chính. Với các công thức cắt phức hợp, và trong logic vị từ, sự tăng trưởng có thể lớn hơn nhiều; [@troelstra2000] đưa ra các chặn.

::: figure fig:cutel-growth {fig=f7-cutel-growth width=0.8}
Kích thước của ba phép suy dẫn của $\Gamma_n \Rightarrow q_n$, theo thang logarit, với $n = 0, \ldots, 10$: phép suy dẫn $D_n$ với $n$ phép cắt ($12n + 1$ quy tắc), phép suy dẫn không có phép cắt được tạo ra từ nó bởi @alg:cutel-eliminate ($10 \cdot 2^n - 9$ quy tắc), và phép suy dẫn mà bộ chứng minh G4ip tìm được. Các giá trị là những giá trị được in ra bởi `seq -growth 10`.
:::

Chứng minh của @lem:cutel-cut cũng cho thấy vì sao phép quy nạp của nó là theo cặp. Một phép cắt trên $D$ có thể tạo ra các phép cắt trên cùng công thức $D$ (các trường hợp 1 và 2), nhưng với các tiền đề thấp hơn, và trường hợp chính tạo ra các phép cắt trên các công thức nhỏ hơn, nhưng với các tiền đề có chiều cao bất kỳ.

::: check chk:cutel-hauptsatz
1. Trong chứng minh của @lem:cutel-cut, trường hợp nào áp dụng cho một phép cắt có tiền đề trái là tiên đề $p \Rightarrow p$? Nó trở thành gì?
2. Một phép cắt chính trên $p \vee q$ có tiền đề trái kết thúc bằng $\mathrm{R}{\vee}_2$. Phép cắt nào thay thế nó?
3. Theo @prop:cutel-growth, phép suy dẫn không có phép cắt với $n = 11$ có kích thước bao nhiêu?
:::
