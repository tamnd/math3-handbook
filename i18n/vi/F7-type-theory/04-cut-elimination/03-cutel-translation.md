---
title: Suy diễn tự nhiên và dãy suy diễn
source: content/F7-type-theory/04-cut-elimination/03-cutel-translation.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Mục này dịch các hạng thức chứng minh của Chương 3, tức là các phép suy dẫn của suy diễn tự nhiên, thành các phép suy dẫn của LJ + Cut, và dịch ngược lại. Hai phép tính suy dẫn được cùng các dãy suy diễn. Phép dịch cũng cho thấy các phép cắt đến từ đâu: một phép loại bỏ có tiền đề chính không phải là một giả thiết trở thành một phép cắt, và một đường vòng trở thành một phép cắt trên một công thức mà một quy tắc phải đã đưa vào ở bước ngay trước.

Trong suốt mục này, $\Gamma = A_1, \ldots, A_n$ và $g$ là một ngữ cảnh $x_1 : A_1, \ldots, x_n : A_n$ gồm các biến phân biệt, sao cho các hạng thức chứng minh $M$ với $g \vdash M : C$ là các phép suy dẫn của $C$ từ các giả thiết $\Gamma$ (@thm:cuho-curry-howard).

## Từ hạng thức đến dãy suy diễn

Một phép đưa vào trở thành quy tắc phải cho phép nối của nó. Một phép loại bỏ $E[N]$ với phần chính $N$ có kiểu $A$ (theo ký hiệu của @sec:cuho-normalization) trở thành quy tắc trái cho $A$. Nếu $N$ là một biến $y$, thì $A$ đã nằm ở vế trái và quy tắc trái tác động lên nó. Nếu không, phép suy dẫn của $N$ cho $\Gamma \Rightarrow A$, và một phép cắt trên $A$ đặt $A$ vào bên trái.

::: theorem thm:cutel-translation (Suy diễn tự nhiên và LJ)
1. Nếu $g \vdash M : C$, thì $\Gamma \Rightarrow C$ có một phép suy dẫn trong LJ + Cut với một phép cắt cho mỗi phép loại bỏ của $M$ mà phần chính không phải là một biến.
2. Nếu $\Gamma \Rightarrow C$ có một phép suy dẫn trong LJ + Cut, thì $g \vdash M : C$ với một hạng thức chứng minh $M$ nào đó, và nếu phép suy dẫn không có phép cắt thì $M$ là chuẩn tắc.

Vậy $\Gamma \Rightarrow C$ suy dẫn được trong LJ + Cut khi và chỉ khi $C$ có một phép suy dẫn trực giác từ $\Gamma$.
:::

::: proof
Phần 1, bằng quy nạp theo $M$. Một biến có kiểu $C$ cho $\Gamma \Rightarrow C$ với $C$ nằm trong $\Gamma$, mà @lem:cutel-identity suy dẫn được. Nếu $M = \lambda x{:}A.N$, giả thiết quy nạp cho $\Gamma, A \Rightarrow B$ từ $N$, và $\mathrm{R}{\to}$ cho $\Gamma \Rightarrow A \to B$. Các cặp và các phép nhúng đi theo cùng cách, bằng $\mathrm{R}{\wedge}$, $\mathrm{R}{\vee}_1$ và $\mathrm{R}{\vee}_2$.

Cho $M = E[N]$ là một phép loại bỏ có phần chính $N$ là một biến $y : A$, sao cho $\Gamma = \Gamma', A$. Nếu $M = y P$ với $A = B \to C$, giả thiết quy nạp cho $\Gamma \Rightarrow B$ từ $P$, @lem:cutel-identity cho $\Gamma', C \Rightarrow C$, và $\mathrm{L}{\to}$ cho $\Gamma \Rightarrow C$. Nếu $M = \operatorname{fst} y$ với $A = C \wedge B$, thì $\mathrm{L}{\wedge}$ áp dụng cho dãy suy diễn đồng nhất $\Gamma', C, B \Rightarrow C$ cho $\Gamma \Rightarrow C$, và $\operatorname{snd} y$ cũng vậy. Nếu $M = \operatorname{abort}_C y$, thì $A = \bot$ và $\mathrm{L}{\bot}$ cho $\Gamma \Rightarrow C$. Nếu $M = \operatorname{case} y \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} z \Rightarrow N_2$ với $A = B_1 \vee B_2$, giả thiết quy nạp cho $\Gamma, B_1 \Rightarrow C$ và $\Gamma, B_2 \Rightarrow C$; khi đó $\mathrm{L}{\vee}$ cho $\Gamma, A \Rightarrow C$, với hai bản sao của $A$, và phép co (@thm:cutel-admissible) cho $\Gamma \Rightarrow C$.

Nếu phần chính $N$ không phải là một biến, giả thiết quy nạp cho $\Gamma \Rightarrow A$ từ $N$. Cách dựng ở đoạn trước, với một bản sao mới của $A$ thay cho $y$, cho $\Gamma, A \Rightarrow C$; các phép suy dẫn mà nó lấy từ các phần khác của $M$ nhận thêm $A$ bằng phép làm yếu (@lem:cutel-weaken). Một phép cắt trên $A$ cho $\Gamma \Rightarrow C$. Đây là chỗ duy nhất tạo ra một phép cắt. Chứng minh dùng phép co và phép làm yếu, mà @thm:cutel-admissible và @lem:cutel-weaken cho ta trong LJ; cùng các chứng minh đó vẫn đúng trong LJ với quy tắc cắt, vì quy tắc cắt có cùng ngữ cảnh ở các tiền đề và ở kết luận.

Phần 2, bằng quy nạp theo phép suy dẫn, với một hạng thức cho mỗi quy tắc. $\mathrm{Ax}$ cho một biến của $g$ có kiểu $p$, và $\mathrm{L}{\bot}$ cho $\operatorname{abort}_C y$ với một biến $y : \bot$. Các quy tắc phải cho các phép đưa vào. Với các quy tắc trái, cho $y : A$ là một biến của $g$ ứng với công thức chính, và $g'$ là ngữ cảnh $g$ bỏ đi biến đó. Nếu tiền đề của $\mathrm{L}{\wedge}$, với $A = B \wedge D$, có hạng thức $N$ trong $g', x_1 : B, x_2 : D$, lấy $N[x_1 := \operatorname{fst} y][x_2 := \operatorname{snd} y]$. Nếu các tiền đề của $\mathrm{L}{\vee}$ có các hạng thức $N_1$ và $N_2$, lấy $\operatorname{case} y \operatorname{of} \operatorname{inl} x_1 \Rightarrow N_1 \mid \operatorname{inr} x_2 \Rightarrow N_2$. Nếu các tiền đề của $\mathrm{L}{\to}$, với $A = B \to D$, có các hạng thức $S$ trong $g$ và $N$ trong $g', x : D$, lấy $N[x := y S]$. Một phép cắt trên $D$ với các hạng thức tiền đề $N$ trong $g$ và $P$ trong $g, x : D$ cho $(\lambda x{:}D.P) N$. Mỗi hạng thức có kiểu $C$ theo các quy tắc định kiểu của Chương 3 và bổ đề thế (@prop:stlc-substitution).

Nếu phép suy dẫn không có phép cắt, mọi phép loại bỏ mà cách dựng này tạo ra là $\operatorname{fst} y$, $\operatorname{snd} y$, $y S$, một phép xét trường hợp trên $y$ hoặc một abort của $y$, với một biến $y$ là phần chính, và các phép thế chỉ đặt các hạng thức $\operatorname{fst} y$, $\operatorname{snd} y$ và $y S$ vào chỗ các biến. Vậy phần chính của mọi phép loại bỏ của $M$ là một biến hoặc một phép loại bỏ thuộc ba loại đầu, không bao giờ là một phép đưa vào, một phép xét trường hợp hay một abort, và $M$ không có đường vòng nào (@def:cuho-detour).

Câu cuối cùng của định lý suy ra từ các phần 1 và 2 và @thm:cuho-curry-howard.
:::

Phần thứ nhất là hàm `FromTerm`:

```go file=examples/F7/seq/translate.go region=cutel-from-nd
// FromTerm turns a proof term m of type C in the context g, a natural deduction derivation written as a term, into
// a derivation of Γ ⇒ C in LJ, where Γ lists the types of g. An introduction becomes a right rule, and an
// elimination becomes the left rule for its major premise. If the major premise is not a variable, a cut on its
// type comes first, so that every detour of m becomes a cut on a formula that a right rule made in the step before.
func FromTerm(g cuho.Context, m *cuho.Term) (*Deriv, error) {
    if _, err := cuho.TypeOf(g, m); err != nil {
        return nil, err
    }
    return fromTerm(g, m), nil
}

// fromTerm is FromTerm for a term that has a type in g, and so has each of its parts.
func fromTerm(g cuho.Context, m *cuho.Term) *Deriv {
    gamma := make([]*P, len(g))
    for i, b := range g {
        gamma[i] = b.Type
    }
    c, _ := cuho.TypeOf(g, m)
    ext := func(x string, a *P) cuho.Context {
        return append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: a})
    }
    switch m.Kind {
    case cuho.Var:
        return Id(without(gamma, c), c)
    case cuho.Lam:
        return mk(gamma, c, RImp, nil, fromTerm(ext(m.X, m.T), m.M))
    case cuho.Pair:
        return mk(gamma, c, RAnd, nil, fromTerm(g, m.M), fromTerm(g, m.N))
    case cuho.Inl:
        return mk(gamma, c, ROr1, nil, fromTerm(g, m.M))
    case cuho.Inr:
        return mk(gamma, c, ROr2, nil, fromTerm(g, m.M))
    }
    // an elimination: the left rule for its major premise, of type a. If the major premise is a variable, a is in Γ
    // and the left rule acts on it. Otherwise a cut on a comes first, whose right premise Γ, a ⇒ C ends with the
    // left rule.
    a, _ := cuho.TypeOf(g, m.M)
    if m.M.Kind == cuho.Var {
        return left(g, gamma, m, a, c, false)
    }
    return mk(gamma, c, Cut, a, fromTerm(g, m.M), left(g, with(gamma, a), m, a, c, true))
}

// left gives a derivation of Γ ⇒ C, with a in Γ, that ends with the left rule for a, for the elimination m whose
// major premise has the type a. Its other premises come from the parts of m. The left rules of LJ drop the formula
// they act on, except L→ in its left premise, so a case takes a second copy of a and contracts it afterwards. If
// cut is true, a is the cut formula, which g does not have, and the derivations of the parts are weakened by a.
func left(g cuho.Context, gamma []*P, m *cuho.Term, a, c *P, cut bool) *Deriv {
    rest := without(gamma, a)
    sub := func(x string, b *P, n *cuho.Term) *Deriv {
        h := g
        if x != "" {
            h = append(append(cuho.Context{}, g...), cuho.Binding{Name: x, Type: b})
        }
        d := fromTerm(h, n)
        if cut {
            d = Weaken(d, a)
        }
        return d
    }
    switch m.Kind {
    case cuho.App: // L→ from Γ ⇒ A and Γ', C ⇒ C
        return mk(gamma, c, LImp, a, sub("", nil, m.N), Id(rest, c))
    case cuho.Fst: // L∧ from Γ', A, B ⇒ A
        return mk(gamma, c, LAnd, a, Weaken(Id(rest, a.A), a.B))
    case cuho.Snd:
        return mk(gamma, c, LAnd, a, Id(with(rest, a.A), a.B))
    case cuho.Case: // L∨ on a second copy of a, from Γ, A ⇒ C and Γ, B ⇒ C, then contraction
        d := mk(with(gamma, a), c, LOr, a, sub(m.X, a.A, m.N), sub(m.Y, a.B, m.P))
        return Contract(d, a)
    }
    return mk(gamma, c, LBot, nil) // abort
}
```

Phần thứ hai là hàm `ToTerm` của tệp `translate.go`, hàm này đi theo chứng minh từng quy tắc một và đặt tên các biến mới là $x_1$, $x_2$, ... theo thứ tự nó gặp chúng.

## Một phép cắt là một đường vòng

Lấy hạng thức $\lambda x{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x, \operatorname{fst} x \rangle$ của @fig:cuho-detour. Phép loại bỏ $\operatorname{fst}$ của nó có phần chính là cặp, nên phép dịch tạo ra một phép cắt, trên kiểu $q \wedge p$ của cặp. Lệnh `seq -cut` dịch một hạng thức đóng và in phép suy dẫn:

```text
R→   ⇒ p ∧ q → q
  Cut  p ∧ q ⇒ q   cut formula q ∧ p
    R∧   p ∧ q ⇒ q ∧ p
      L∧   p ∧ q ⇒ q
        Ax   p, q ⇒ q
      L∧   p ∧ q ⇒ p
        Ax   p, q ⇒ p
    L∧   p ∧ q, q ∧ p ⇒ q
      Ax   p ∧ q, q, p ⇒ q
rules 9, cuts 1
```

Tiền đề trái của phép cắt kết thúc bằng $\mathrm{R}{\wedge}$, phép đưa vào của $q \wedge p$, và tiền đề phải kết thúc bằng $\mathrm{L}{\wedge}$ tác động lên $q \wedge p$, phép loại bỏ. Tổng quát, một đường vòng loại thứ nhất (@def:cuho-detour) là một phép loại bỏ có phần chính là một phép đưa vào của cùng phép nối, nên phép cắt của nó có tiền đề trái kết thúc bằng quy tắc phải cho công thức cắt và tiền đề phải kết thúc bằng quy tắc trái cho công thức đó. @sec:cutel-hauptsatz gọi một phép cắt như vậy là *phép cắt chính*, và khử nó bằng các phép cắt trên các phần của công thức cắt, giống như một bước rút gọn khử đường vòng.

Không phải phép cắt nào cũng là một đường vòng. Hạng thức $\lambda x{:}(p \to q) \wedge (p \to r).\lambda y{:}p.\langle \operatorname{fst} x\, y, \operatorname{snd} x\, y \rangle$ là chuẩn tắc, nhưng hai phép áp dụng của nó có các phần chính $\operatorname{fst} x$ và $\operatorname{snd} x$, không phải là biến, và `seq -cut` tạo ra một phép suy dẫn gồm $21$ quy tắc với hai phép cắt, trên $p \to q$ và trên $p \to r$. Các tiền đề trái của chúng kết thúc bằng $\mathrm{L}{\wedge}$, không phải bằng một quy tắc phải. Khử chúng cho một phép suy dẫn gồm $11$ quy tắc mà hạng thức của nó là cùng hạng thức chuẩn tắc đó. Các quy tắc trái của phép tính dãy suy diễn chỉ có thể tác động lên các công thức của vế trái, trong khi một phép loại bỏ của suy diễn tự nhiên có thể tác động lên kết luận của một phép loại bỏ khác; các phép cắt của phép dịch bù đắp cho sự khác biệt này.

Theo chiều ngược lại, phần 2 của định lý đọc một phép cắt trên $D$ thành redex $(\lambda x{:}D.P) N$, một đường vòng loại $\to$. Vậy các phép suy dẫn không có phép cắt của LJ cho các hạng thức chuẩn tắc, và các phép cắt cho các đường vòng, sai khác các phép cắt mà phép dịch tạo ra vì lý do nêu trên.

::: check chk:cutel-translation
1. Phép dịch tạo ra bao nhiêu phép cắt cho hạng thức $\lambda x{:}p \to q.\lambda y{:}q \to r.\lambda z{:}p.y (x z)$? Vì sao?
2. Phần 2 của @thm:cutel-translation cho hạng thức nào ứng với phép suy dẫn của $p \wedge q \Rightarrow q \wedge p$ ở @sec:cutel-sequents, với $x_1 : p \wedge q$?
3. Một phép suy dẫn kết thúc bằng một phép cắt trên $p \to p$ có các tiền đề suy dẫn $\Rightarrow p \to p$ và $p \to p \Rightarrow p \to p$. Phần 2 cho redex nào ứng với nó?
:::
