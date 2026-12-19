---
title: Một phép tính không có vòng lặp
source: content/F7-type-theory/04-cut-elimination/06-cutel-g4ip.md
source_hash: "7a4993f1"
translator: agent
reviewed_by: ""
---

Một phép tìm kiếm trong LJ có thể chạy mãi mãi, và chứng minh của @prop:cutel-decidable chỉ dừng nó được bằng một cận tăng như $s \cdot 2^s$. Mục này đưa ra phép tính G4ip của Dyckhoff [@dyckhoff1992], cũng được Hudelmaier tìm ra [@hudelmaier1993], trong đó mọi tiền đề nhỏ hơn kết luận của nó. Một phép tìm kiếm trong phép tính này dừng trên mọi dãy suy diễn, không cần cận và không cần kiểm tra vòng lặp, và đó là phép tìm kiếm mà tactic `itauto` của Lean thực hiện.

## Chỗ LJ lặp

Lấy dãy suy diễn $(p \to q) \to p \Rightarrow p$, phần cốt lõi của luật Peirce. Nó không phải là một tiên đề, và quy tắc duy nhất áp dụng được là $\mathrm{L}{\to}$ trên $(p \to q) \to p$. Tiền đề phải $p \Rightarrow p$ là một tiên đề, và tiền đề trái là
$$ (p \to q) \to p \Rightarrow p \to q. $$
Có hai quy tắc áp dụng được cho nó. Quy tắc $\mathrm{R}{\to}$ cho $(p \to q) \to p, p \Rightarrow q$, mà trên đó $\mathrm{L}{\to}$ cho tiền đề trái $(p \to q) \to p, p \Rightarrow p \to q$, và $\mathrm{R}{\to}$ lại cho cùng dãy suy diễn với thêm một bản sao của $p$. Quy tắc $\mathrm{L}{\to}$ cho tiền đề trái chính là dãy suy diễn đó. @fig:cutel-loop vẽ cả hai. Một phép tìm kiếm thử $\mathrm{L}{\to}$ trước sẽ không bao giờ trả về, và một phép tìm kiếm thử $\mathrm{R}{\to}$ trước sẽ tạo ra các dãy suy diễn ngày càng dài. Trong cả hai trường hợp, nguyên nhân là tiền đề trái của $\mathrm{L}{\to}$, vốn giữ lại công thức chính của nó.

::: figure fig:cutel-loop {fig=f7-cutel-loop width=1.0}
Bên trái, phép tìm kiếm trong LJ cho $(p \to q) \to p \Rightarrow p$, từ dưới lên. Tiền đề trái của $\mathrm{L}{\to}$ trên $(p \to q) \to p \Rightarrow p \to q$ là chính dãy suy diễn đó, được mũi tên đánh dấu, và $\mathrm{R}{\to}$ thêm các bản sao của $p$ không dứt. Bên phải, phép tìm kiếm trong G4ip cho cùng dãy suy diễn. Quy tắc $\mathrm{L}{\to}{\to}$ thay $(p \to q) \to p$ bằng $q \to p$, và sau ba dãy suy diễn thì không quy tắc nào áp dụng được cho $q \to p, p \Rightarrow q$, nên phép tìm kiếm dừng mà không có phép suy dẫn nào.
:::

Cách khắc phục là nhìn vào bên trong $A$ trước khi áp dụng $\mathrm{L}{\to}$ trên $A \to E$, và dùng một quy tắc khác nhau cho mỗi dạng của $A$.

::: definition def:cutel-g4ip (G4ip)
Phép tính G4ip có tiên đề, $\mathrm{L}{\bot}$, các quy tắc phải và các quy tắc $\mathrm{L}{\wedge}$ và $\mathrm{L}{\vee}$ của LJ (@def:cutel-lj). Thay cho $\mathrm{L}{\to}$, nó có bốn quy tắc, theo dạng của công thức ở bên trái của phép kéo theo, trong đó $p$ là một nguyên tử:
$$ \dfrac{\Gamma, p, E \Rightarrow C}{\Gamma, p, p \to E \Rightarrow C}\ \mathrm{L}0{\to} \qquad \dfrac{\Gamma, A \to (B \to E) \Rightarrow C}{\Gamma, (A \wedge B) \to E \Rightarrow C}\ \mathrm{L}{\wedge}{\to} $$
$$ \dfrac{\Gamma, A \to E, B \to E \Rightarrow C}{\Gamma, (A \vee B) \to E \Rightarrow C}\ \mathrm{L}{\vee}{\to} \qquad \dfrac{\Gamma, B \to E \Rightarrow A \to B \qquad \Gamma, E \Rightarrow C}{\Gamma, (A \to B) \to E \Rightarrow C}\ \mathrm{L}{\to}{\to} $$
:::

Phép tính G4ip là một **phép tính dãy suy diễn không co**: không tiền đề nào của một quy tắc lại chứa công thức chính của nó, nên không quy tắc nào có một phép co ẩn. Một công thức $\bot \to E$ không có quy tắc nào; nó tương đương với $\top$, và nó nằm lại bên trái mà không được dùng. Mỗi quy tắc trong bốn quy tắc đều đúng đắn: các công thức trái mới của mỗi tiền đề suy ra được từ vế trái của kết luận trong LJ, nên kết luận suy ra được từ các tiền đề. Trong $\mathrm{L}0{\to}$, nguyên tử $p$ và $p \to E$ cho $E$; trong $\mathrm{L}{\wedge}{\to}$ và $\mathrm{L}{\vee}{\to}$, các công thức mới suy ra từ công thức cũ; và trong $\mathrm{L}{\to}{\to}$, công thức $B \to E$ suy ra từ $(A \to B) \to E$, và nếu $A \to B$ suy ra từ nó thì $E$ cũng vậy.

Quy tắc $\mathrm{L}{\to}{\to}$ là quy tắc loại bỏ vòng lặp. Nó nói: để dùng $(A \to B) \to E$, hãy chứng minh $A \to B$, nhưng với công thức yếu hơn $B \to E$ thay cho $(A \to B) \to E$. Như vậy là đủ, vì giả thiết $(A \to B) \to E$ chỉ có ích trong một chứng minh của $A \to B$ khi đã có $A$ trong tay, và khi đó $A \to B$ cũng như $B$, nên $B \to E$ làm được cùng việc đó.

## Phép tìm kiếm dừng

Ta gán cho mỗi công thức một trọng số:
$$ w(p) = w(\bot) = 1, \quad w(A \wedge B) = w(A) + w(B) + 2, \quad w(A \vee B) = w(A) + w(B) + 1, \quad w(A \to B) = w(A) + w(B) + 1. $$
Với hai đa tập hữu hạn $M$ và $N$ gồm các số, ta viết $N \prec M$ nếu $N$ nhận được từ $M$ bằng cách bỏ đi ít nhất một phần tử, và thêm vào, với mỗi phần tử bị bỏ, hữu hạn phần tử nhỏ hơn nó. *Trọng số* của một dãy suy diễn $\Gamma \Rightarrow C$ là đa tập các trọng số của các công thức của $\Gamma$ và của $C$.

::: theorem thm:cutel-g4ip-terminates (G4ip dừng)
Với mọi quy tắc của G4ip, trọng số của mỗi tiền đề nhỏ hơn trọng số của kết luận theo $\prec$. Vì vậy mọi nhánh của một phép suy dẫn trong G4ip, và mọi nhánh của một phép tìm kiếm phép suy dẫn, đều hữu hạn, và phép tìm kiếm một phép suy dẫn của một dãy suy diễn trong G4ip dừng.
:::

::: proof
Với mỗi quy tắc, ta gọi tên các công thức mà một tiền đề mất đi và các công thức mà nó có thêm, và kiểm tra rằng mỗi công thức có thêm nhẹ hơn một công thức mất đi.

Các quy tắc phải mất $C$ và có thêm các phần của nó, còn $\mathrm{L}{\wedge}$ và $\mathrm{L}{\vee}$ mất công thức chính và có thêm các phần của nó. Mọi phần đều nhẹ hơn toàn thể. Quy tắc $\mathrm{L}0{\to}$ mất $p \to E$ và có thêm $E$. Quy tắc $\mathrm{L}{\wedge}{\to}$ mất $(A \wedge B) \to E$, có trọng số $w(A) + w(B) + w(E) + 3$, và có thêm $A \to (B \to E)$, có trọng số $w(A) + w(B) + w(E) + 2$; đây là chỗ cần số $2$ trong trọng số của $\wedge$. Quy tắc $\mathrm{L}{\vee}{\to}$ mất $(A \vee B) \to E$, có trọng số $w(A) + w(B) + w(E) + 2$, và có thêm $A \to E$ và $B \to E$, mỗi công thức đều nhẹ hơn. Tiền đề trái của $\mathrm{L}{\to}{\to}$ mất $(A \to B) \to E$, có trọng số $w(A) + w(B) + w(E) + 2$, và $C$, và có thêm $B \to E$ và $A \to B$, mỗi công thức đều nhẹ hơn $(A \to B) \to E$; tiền đề phải mất $(A \to B) \to E$ và có thêm $E$.

Quan hệ $\prec$ bị chặn dưới tốt trên các trọng số của các dãy suy diễn. Mọi trọng số trong một phép tìm kiếm xuất phát từ một dãy suy diễn $S$ đều không vượt quá trọng số lớn nhất $n$ trong $S$, vì mỗi công thức có thêm nhẹ hơn một công thức mất đi. Ánh xạ một đa tập $M$ gồm các số trong $\{1, \ldots, n\}$ tới vectơ $(c_n, c_{n-1}, \ldots, c_1)$, trong đó $c_k$ là số bản sao của $k$ trong $M$. Nếu $N \prec M$ và $k$ là phần tử bị bỏ lớn nhất thì $N$ có ít bản sao của $k$ hơn $M$ và có cùng số bản sao của mỗi phần tử lớn hơn, nên vectơ của $N$ nhỏ hơn theo thứ tự từ điển. Thứ tự từ điển trên các vectơ gồm $n$ số tự nhiên không có dãy giảm vô hạn, bằng quy nạp theo $n$: trong một dãy như vậy, thành phần đầu không bao giờ tăng, nên từ một lúc nào đó nó giữ nguyên, và từ lúc đó các thành phần còn lại tạo thành một dãy giảm vô hạn gồm các vectơ $n - 1$ số. Vậy một nhánh không có dãy giảm vô hạn các trọng số.

Cây tìm kiếm của một dãy suy diễn phân nhánh hữu hạn: tại mỗi nút chỉ có hữu hạn quy tắc và công thức chính để thử. Mỗi nhánh đều hữu hạn, nên theo bổ đề König (@thm:psc-konig), cây là hữu hạn, và phép tìm kiếm dừng.
:::

::: proposition prop:cutel-g4ip-equivalent (G4ip và LJ)
Một dãy suy diễn suy dẫn được trong G4ip khi và chỉ khi nó suy dẫn được trong LJ.
:::

::: proof
Nếu một dãy suy diễn suy dẫn được trong G4ip, hãy thay mỗi quy tắc của G4ip không phải là quy tắc của LJ bằng một đoạn phép suy dẫn trong LJ + Cut. Quy tắc $\mathrm{L}0{\to}$ là $\mathrm{L}{\to}$ với tiên đề $\Gamma, p, p \to E \Rightarrow p$ làm tiền đề trái. Với mỗi quy tắc trong ba quy tắc còn lại, LJ suy dẫn các công thức mới từ công thức chính, và một phép cắt trên mỗi công thức mới đưa vào tiền đề của G4ip, đã được làm yếu bằng công thức chính. Chẳng hạn, với $\mathrm{L}{\to}{\to}$, LJ suy dẫn $\Gamma, (A \to B) \to E \Rightarrow B \to E$, vì $B$ cho $A \to B$; một phép cắt trên $B \to E$ với tiền đề trái cho $\Gamma, (A \to B) \to E \Rightarrow A \to B$, và $\mathrm{L}{\to}$ với tiền đề phải cho kết luận. Sau đó @thm:cutel-hauptsatz khử các cắt.

Chiều ngược lại là định lý chính của [@dyckhoff1992], và ta không chứng minh nó ở đây. @exr:cutel-dyckhoff1992 cho thấy vì sao cách khắc phục đơn giản hơn, một quy tắc $\mathrm{L}{\to}$ mà tiền đề trái bỏ đi $A \to B$, làm mất các dãy suy diễn suy dẫn được, và G4ip giữ chúng lại như thế nào.
:::

Hàm `ToLJ` là nửa đầu của chứng minh, và `Eliminate` sau đó tạo ra một phép suy dẫn trong LJ. Với nửa sau, ta đưa ra bằng chứng chứ không phải một chứng minh. Phép kiểm thử `TestG4ip` lấy $3000$ công thức ngẫu nhiên theo các nguyên tử $p$, $q$ và $r$. Bộ chứng minh của G4ip suy dẫn được $674$ công thức trong số đó. Với mỗi công thức trong $2326$ công thức còn lại, chương trình của Chương 3 tìm được một phản mô hình Kripke có nhiều nhất năm thế giới, nên theo tính đúng đắn (@prop:cuho-kripke-sound), LJ cũng không suy dẫn được nó. Phép kiểm thử cũng kiểm tra từng phép suy dẫn trong $674$ phép suy dẫn, chuyển nó sang LJ, khử các cắt, và kiểm tra rằng hạng thức có công thức đó làm kiểu.

## Bộ chứng minh

Bộ chứng minh thử các quy tắc theo một thứ tự tiết kiệm công sức. Một quy tắc là *khả nghịch* nếu các tiền đề của nó suy dẫn được mỗi khi kết luận của nó suy dẫn được; khi đó phép tìm kiếm có thể áp dụng nó và không bao giờ phải quay lại. Trong G4ip, mọi quy tắc đều khả nghịch trừ $\mathrm{R}{\vee}_1$, $\mathrm{R}{\vee}_2$ và $\mathrm{L}{\to}{\to}$, và tiền đề phải của $\mathrm{L}{\to}{\to}$ suy dẫn được mỗi khi kết luận của nó suy dẫn được [@dyckhoff1992]. Vì vậy chỉ ba quy tắc này cần thử lại lần thứ hai.

::: algorithm alg:cutel-g4ip (Tìm kiếm trong G4ip)
Đầu vào: một dãy suy diễn $\Gamma \Rightarrow C$. Đầu ra: một phép suy dẫn trong G4ip, hoặc một nhánh mà trên đó phép tìm kiếm thất bại.

1. Nếu $C$ là một nguyên tử trong $\Gamma$, hoặc $\bot$ nằm trong $\Gamma$, thì trả về tiên đề hoặc $\mathrm{L}{\bot}$.
2. Nếu $\Gamma$ có một công thức mà $\mathrm{L}{\wedge}$, $\mathrm{L}{\vee}$, $\mathrm{L}0{\to}$, $\mathrm{L}{\wedge}{\to}$ hoặc $\mathrm{L}{\vee}{\to}$ áp dụng được thì áp dụng quy tắc đó cho công thức đầu tiên như vậy, tìm kiếm các tiền đề của nó, và trả về kết quả.
3. Nếu $C$ là $A \wedge B$ hoặc $A \to B$ thì áp dụng $\mathrm{R}{\wedge}$ hoặc $\mathrm{R}{\to}$ và tìm kiếm các tiền đề của nó.
4. Nếu $C$ là $A \vee B$ thì tìm kiếm $\Gamma \Rightarrow A$ rồi $\Gamma \Rightarrow B$, và trả về phép suy dẫn đầu tiên tìm được.
5. Với mỗi $(A \to B) \to E$ trong $\Gamma$, tìm kiếm hai tiền đề của $\mathrm{L}{\to}{\to}$, và trả về phép suy dẫn đầu tiên tìm được.
6. Trả về thất bại, cùng với nhánh thất bại đầu tiên.
:::

Theo @thm:cutel-g4ip-terminates, phép đệ quy dừng. Chương trình đếm các dãy suy diễn mà nó thử.

```go file=examples/F7/seq/g4ip.go region=cutel-g4ip
// Prove searches for a derivation of Γ ⇒ C in G4ip. It first applies the rules that lose nothing (the axiom, L⊥,
// L∧, L∨, R∧, R→, L0→, L∧→ and L∨→), then tries R∨1, R∨2 and L→→ in turn. Every premise is smaller than its
// conclusion in the order of thm:cutel-g4ip-terminates, so the search stops. On failure it gives a failed branch:
// the sequents from Γ ⇒ C up to one at which no rule succeeds. Calls counts the sequents tried.
func Prove(g []*P, c *P) (d *Deriv, failed []Sequent, calls int) {
    var prove func(g []*P, c *P) (*Deriv, []Sequent)
    prove = func(g []*P, c *P) (*Deriv, []Sequent) {
        calls++
        s := Sequent{g, c}
        step := func(rule string, m *P, prem ...Sequent) (*Deriv, []Sequent) {
            ds := make([]*Deriv, len(prem))
            for i, p := range prem {
                d, f := prove(p.Gamma, p.C)
                if d == nil {
                    return nil, append([]Sequent{s}, f...)
                }
                ds[i] = d
            }
            return mk(g, c, rule, m, ds...), nil
        }
        if c.Kind == cuho.Atom && index(g, c) >= 0 {
            return mk(g, c, Ax, c), nil
        }
        if index(g, cuho.Falsum()) >= 0 {
            return mk(g, c, LBot, nil), nil
        }
        for _, m := range g {
            rest := without(g, m)
            switch {
            case m.Kind == cuho.And:
                return step(LAnd, m, Sequent{with(rest, m.A, m.B), c})
            case m.Kind == cuho.Or:
                return step(LOr, m, Sequent{with(rest, m.A), c}, Sequent{with(rest, m.B), c})
            case m.Kind != cuho.Imp:
            case m.A.Kind == cuho.Atom && index(rest, m.A) >= 0:
                return step(L0Imp, m, Sequent{with(rest, m.B), c})
            case m.A.Kind == cuho.And:
                return step(LAndImp, m, Sequent{with(rest, cuho.Im(m.A.A, cuho.Im(m.A.B, m.B))), c})
            case m.A.Kind == cuho.Or:
                return step(LOrImp, m, Sequent{with(rest, cuho.Im(m.A.A, m.B), cuho.Im(m.A.B, m.B)), c})
            }
        }
        switch c.Kind {
        case cuho.And:
            return step(RAnd, nil, Sequent{g, c.A}, Sequent{g, c.B})
        case cuho.Imp:
            return step(RImp, nil, Sequent{with(g, c.A), c.B})
        }
        var first []Sequent
        try := func(d *Deriv, f []Sequent) *Deriv {
            if d == nil && first == nil {
                first = f
            }
            return d
        }
        if c.Kind == cuho.Or {
            if d := try(step(ROr1, nil, Sequent{g, c.A})); d != nil {
                return d, nil
            }
            if d := try(step(ROr2, nil, Sequent{g, c.B})); d != nil {
                return d, nil
            }
        }
        for _, m := range g {
            if m.Kind == cuho.Imp && m.A.Kind == cuho.Imp {
                rest := without(g, m)
                p0 := Sequent{with(rest, cuho.Im(m.A.B, m.B)), m.A}
                if d := try(step(LImpImp, m, p0, Sequent{with(rest, m.B), c})); d != nil {
                    return d, nil
                }
            }
        }
        if first == nil {
            first = []Sequent{s}
        }
        return nil, first
    }
    d, failed = prove(g, c)
    return d, failed, calls
}
```

Trên dãy suy diễn Peirce, `seq -prove "(p → q) → p ⇒ p"` in ra

```text
no derivation, 3 sequents tried; a failed branch:
0  (p → q) → p ⇒ p
1  q → p ⇒ p → q
2  q → p, p ⇒ q
```

đó chính là nửa bên phải của @fig:cutel-loop. Ở dãy suy diễn cuối cùng, $q \to p$ cần $q$, và không gì cho được nó. Trên một công thức có phép suy dẫn, `seq -prove "((p → q) → p) → (p → q) → q"` tìm được một phép suy dẫn gồm $8$ quy tắc sau $8$ dãy suy diễn:

```text
R→   ⇒ ((p → q) → p) → (p → q) → q
  R→   (p → q) → p ⇒ (p → q) → q
    L→→  (p → q) → p, p → q ⇒ q
      R→   p → q, q → p ⇒ p → q
        L0→  p → q, q → p, p ⇒ q
          Ax   q → p, p, q ⇒ q
      L0→  p → q, p ⇒ q
        Ax   p, q ⇒ q
rules 8, sequents tried 8
```

Với cờ `-lj`, lệnh làm tiếp: `ToLJ` tạo phép suy dẫn trong LJ, với $16$ quy tắc và một phép cắt trên $q \to p$, và `Eliminate` (@alg:cutel-eliminate) khử phép cắt, còn lại $10$ quy tắc. Từ phép suy dẫn không có cắt này, `ToTerm` (@sec:cutel-translation) đọc ra hạng thức
$$ \lambda x_1{:}(p \to q) \to p.\,\lambda x_2{:}p \to q.\,x_2\,(x_1\,(\lambda x_3{:}p.\,x_2\,x_3)). $$

Lệnh `seq -twenty` chạy bộ chứng minh trên hai mươi công thức của Chương 3 và so sánh số dãy suy diễn mà nó thử với số nút của phép tìm kiếm một cư dân ở đó (@alg:cuho-inhabit):

```text
1  p → p                                    G4ip true     2 sequents   search    2 nodes
2  p → q → p                                G4ip true     3 sequents   search    3 nodes
3  (p → q → r) → (p → q) → p → r            G4ip true     7 sequents   search    7 nodes
4  (p → q) → (q → r) → p → r                G4ip true     6 sequents   search    6 nodes
5  ((p → q) → p) → p                        G4ip false    4 sequents   search    4 nodes
6  ¬¬p → p                                  G4ip false    4 sequents   search    6 nodes
7  p → ¬¬p                                  G4ip true     4 sequents   search    5 nodes
8  ¬¬¬p → ¬p                                G4ip true     7 sequents   search    7 nodes
9  (p → q) → ¬q → ¬p                        G4ip true     6 sequents   search    7 nodes
10 (¬q → ¬p) → p → q                        G4ip false    5 sequents   search    7 nodes
11 p ∧ q → q ∧ p                            G4ip true     5 sequents   search    4 nodes
12 (p → q ∧ r) → (p → q) ∧ (p → r)          G4ip true    10 sequents   search    8 nodes
13 (p ∧ q → r) → p → q → r                  G4ip true     7 sequents   search    7 nodes
14 (p → q → r) → p ∧ q → r                  G4ip true     6 sequents   search    5 nodes
15 ¬(p ∧ ¬p)                                G4ip true     4 sequents   search    3 nodes
16 ¬¬(¬¬p → p)                              G4ip true     9 sequents   search   12 nodes
17 (¬¬p → ¬¬q) → ¬¬(p → q)                  G4ip true    17 sequents   search   15 nodes
18 ((p → q) → r) → q → r                    G4ip true     7 sequents   search    5 nodes
19 (¬p → p) → p                             G4ip false    4 sequents   search    4 nodes
20 ((p → q) → q) → (q → p) → p              G4ip false    5 sequents   search    8 nodes
```

Hai thủ tục cho cùng kết quả trên mọi công thức, và chi phí của chúng gần nhau trên các đầu vào nhỏ này. Phép tìm kiếm của Chương 3 cần kiểm tra các mục tiêu lặp lại để dừng, và nó không xử lý $\vee$; bộ chứng minh của G4ip không cần kiểm tra lẫn cận, và nó xử lý mọi phép nối.

## itauto của Lean

Mathlib, thư viện toán học cho Lean, có tactic `itauto`, một thủ tục quyết định cho logic mệnh đề trực giác. Tài liệu của nó nói rằng nó cài đặt G4ip và trích dẫn [@dyckhoff1992]. Nó trả về một hạng thức chứng minh, và hạng thức này không dùng tiên đề nào, nên nó là một chứng minh trực giác theo nghĩa của Chương 3. Tactic `tauto` của Mathlib chứng minh các hằng đúng cổ điển và dùng tiên đề chọn. Tệp dưới đây đã được kiểm tra bằng Lean 4 và Mathlib:

```lean
import Mathlib.Tactic.Tauto
import Mathlib.Tactic.ITauto

theorem g4ipTerm (A B : Prop) : ((A → B) → A) → (A → B) → B :=
  fun x1 x2 => x2 (x1 (fun x3 => x2 x3))
#print axioms g4ipTerm  -- does not depend on any axioms

theorem byITauto (A B : Prop) : ((A → B) → A) → (A → B) → B := by itauto
#print axioms byITauto  -- does not depend on any axioms

theorem byTauto (A B : Prop) : ((A → B) → A) → (A → B) → B := by tauto
#print axioms byTauto  -- [propext, Classical.choice, Quot.sound]

theorem nnem (A : Prop) : ¬¬(A ∨ ¬A) := by itauto
#print axioms nnem  -- does not depend on any axioms
```

Định lý đầu tiên là hạng thức mà chương trình của ta tìm được, viết trong Lean. Trên luật Peirce $((A \to B) \to A) \to A$, `itauto` thất bại với thông báo `itauto failed` và mục tiêu `h0 : (A → B) → A ⊢ A`, đúng chỗ phép tìm kiếm của G4ip thất bại, trong khi `tauto` chứng minh được nó bằng các tiên đề cổ điển.

::: check chk:cutel-g4ip
1. Quy tắc nào của G4ip áp dụng được cho $(p \wedge q) \to r, p, q \Rightarrow r$, và tiền đề của nó là gì?
2. Hãy tính trọng số của $(p \vee q) \to r$ và của các công thức mà $\mathrm{L}{\vee}{\to}$ đặt vào chỗ của nó.
3. Vì sao một phép tìm kiếm trong G4ip không bao giờ gặp cùng một dãy suy diễn hai lần trên một nhánh?
:::
