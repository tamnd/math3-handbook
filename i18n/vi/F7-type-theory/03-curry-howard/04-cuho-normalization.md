---
title: Chuẩn hóa chứng minh
source: content/F7-type-theory/03-curry-howard/04-cuho-normalization.md
source_hash: "58566363"
translator: agent
reviewed_by: ""
---

Một phép suy dẫn có thể chứng minh một công thức theo một lối vòng vèo: nó đưa vào một phép nối rồi lập tức tháo nó ra lại. Mục này gọi một bước như thế là một đường vòng, chỉ ra rằng việc loại bỏ một đường vòng là một bước rút gọn của hạng thức chứng minh, và dùng các định lý chuẩn hóa của Chương 2 để chứng minh rằng mọi phép suy dẫn đều có thể làm cho không còn đường vòng. Một phép suy dẫn không có đường vòng chỉ dùng các công thức con của điều nó chứng minh, và ba sự kiện suy ra từ đó: logic trực giác là phi mâu thuẫn, nó có tính chất tuyển, và cuộc tìm kiếm của @sec:cuho-inhabitation chỉ cần nhìn vào các hạng thức chuẩn tắc.

## Đường vòng

Hãy nhìn một phép suy dẫn kết thúc bằng ${\to}\mathrm{E}$ mà tiền đề chính $A \to B$ của nó được suy dẫn bằng ${\to}\mathrm{I}$. Bên trái là một phép suy dẫn $D$ của $B$ từ giả thiết $A$ có nhãn $n$, được biến thành một phép suy dẫn của $A \to B$; bên phải là một phép suy dẫn $E$ của $A$. Khi đó quy tắc ${\to}\mathrm{E}$ cho $B$. Nhưng cùng $B$ đó có thể suy dẫn được mà không cần hai quy tắc này: lấy $D$, và thay vào chỗ mỗi lá $A$ có nhãn $n$ một bản sao của $E$. Kết quả là một phép suy dẫn của $B$ trong đó lần xuất hiện này của $A \to B$ không còn nữa. Trên các hạng thức, phép suy dẫn thứ nhất là $(\lambda x_n{:}A.M) N$ và phép thứ hai là $M[x_n := N]$, nên sự thay đổi là một bước $\beta$.

Điều tương tự xảy ra với các phép nối khác. Một cặp bị tháo ra ngay lập tức, $\operatorname{fst} \langle M, N \rangle$, là một phép suy dẫn của $A$ suy dẫn ra $A \wedge B$ chỉ để quên $B$; phép suy dẫn $M$ của $A$ làm cùng việc đó mà không có đường vòng. Một case trên một phép nhúng, $\operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$, suy dẫn ra $A \vee B$ từ $A$ rồi lập luận theo các trường hợp; nhánh thứ nhất với phép suy dẫn $M$ của $A$ đặt vào chỗ $x$ làm cùng việc đó.

Còn hai loại nữa, đến từ $\bot$ và $\vee$. Theo ký hiệu của các hạng thức, một *phép loại bỏ* là một hạng thức có một trong các dạng $M N$, $\operatorname{fst} M$, $\operatorname{snd} M$, $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$ và $\operatorname{abort}_A M$, và $M$ là *phần chính* của nó; đó là hạng thức của tiền đề chính của quy tắc. Một *phép đưa vào* là một hạng thức có một trong các dạng $\lambda x{:}A.M$, $\langle M, N \rangle$, $\operatorname{inl}_B M$ và $\operatorname{inr}_A M$. Một phép loại bỏ $E[M]$ với phần chính $M$ nói phép loại bỏ làm gì với $M$: chẳng hạn, $E[M] = M N$ hoặc $E[M] = \operatorname{fst} M$.

::: definition def:cuho-detour (Đường vòng)
Một **đường vòng** trong một hạng thức chứng minh là một hạng thức con thuộc một trong ba loại, và mỗi loại có một kết quả rút gọn.

1. Một phép loại bỏ mà phần chính là một phép đưa vào của cùng phép nối. Các kết quả rút gọn là
$$ (\lambda x{:}A.M) N \to M[x := N], \qquad \operatorname{fst} \langle M, N \rangle \to M, \qquad \operatorname{snd} \langle M, N \rangle \to N, $$
$$ \operatorname{case} (\operatorname{inl}_B M) \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2 \to N_1[x := M], $$
và tương tự cho $\operatorname{inr}_A M$ với $N_2[y := M]$. Ta gọi chúng là các đường vòng loại $\to$, $\wedge$ và $\vee$.
2. Một phép loại bỏ $E[\operatorname{abort}_B M]$ mà phần chính là một abort, thuộc loại $\bot$. Nếu $E[\operatorname{abort}_B M]$ có kiểu $C$, kết quả rút gọn của nó là $\operatorname{abort}_C M$.
3. Một phép loại bỏ $E[\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2]$ mà phần chính là một case, thuộc loại $\vee\mathrm{c}$. Kết quả rút gọn của nó là $\operatorname{case} M \operatorname{of} \operatorname{inl} x \Rightarrow E[N_1] \mid \operatorname{inr} y \Rightarrow E[N_2]$, với $x$ và $y$ được đổi tên trước nếu chúng tự do trong $E$.

Một bước $M \to M'$ thay một đường vòng trong $M$ bằng kết quả rút gọn của nó. Một hạng thức chứng minh là *chuẩn tắc* nếu nó không có đường vòng. Một phép suy dẫn có một đường vòng, hoặc là chuẩn tắc, nếu hạng thức chứng minh của nó có một đường vòng, hoặc là chuẩn tắc.
:::

Các bước thuộc loại thứ ba là các *phép chuyển giao hoán*. Một phép suy dẫn có ${\vee}\mathrm{E}$ suy dẫn ra $C$ hai lần, mỗi nhánh một lần, rồi loại bỏ $C$ ở dưới quy tắc; phép chuyển dời phép loại bỏ lên vào hai nhánh, nơi nó có thể gặp phép đưa vào của $C$ và tạo thành một đường vòng thuộc loại thứ nhất. Không có các bước này, một hạng thức chuẩn tắc vẫn có thể đưa vào một phép nối trong một nhánh của một case và loại bỏ nó ở dưới case, và tính chất công thức con dưới đây sẽ không đúng. Loại thứ hai làm điều tương tự cho ${\bot}\mathrm{E}$: một phép suy dẫn suy dẫn ra $B$ từ $\bot$ rồi loại bỏ $B$ có thể suy dẫn ra kết quả từ $\bot$ ngay lập tức.

Mỗi bước giữ nguyên kiểu: với loại thứ nhất chứng minh là chứng minh của @thm:stlc-subject-reduction với bổ đề thế @prop:stlc-substitution, và với hai loại kia kết quả rút gọn được định kiểu bằng cùng các quy tắc như hạng thức, theo thứ tự ngược lại. Vậy một bước biến một hạng thức chứng minh của $A$ thành một hạng thức chứng minh của $A$, và theo @thm:cuho-curry-howard biến một phép suy dẫn của $A$ thành một phép suy dẫn khác của $A$ từ cùng các giả thiết mở hoặc ít hơn.

@fig:cuho-detour cho thấy một đường vòng loại $\wedge$. Phép suy dẫn tạo cặp $\langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$ của $q \wedge p$ và lấy nửa thứ nhất của nó, tức là $\operatorname{snd} x_1$. Phép suy dẫn chuẩn tắc lấy nửa thứ hai của $x_1$ ngay lập tức.

::: figure fig:cuho-detour {fig=f7-cuho-detour width=1.0}
Một đường vòng và việc loại bỏ nó. Bên trái, phép suy dẫn của $p \wedge q \to q$ với hạng thức chứng minh $\lambda x_1{:}p \wedge q.\operatorname{fst} \langle \operatorname{snd} x_1, \operatorname{fst} x_1 \rangle$: quy tắc ${\wedge}\mathrm{I}$ tạo ra $q \wedge p$, và quy tắc ${\wedge}\mathrm{E}$ ở dưới nó lấy $q$ ra lại. Hai quy tắc của đường vòng được đánh dấu. Bên phải, phép suy dẫn chuẩn tắc sau một bước, với hạng thức chứng minh $\lambda x_1{:}p \wedge q.\operatorname{snd} x_1$; nhánh đã suy dẫn ra $p$ không còn nữa.
:::

## Bộ chuẩn hóa

Bộ chuẩn hóa co đường vòng ngoài cùng bên trái cho tới khi không còn đường vòng nào, như bộ rút gọn của Chương 1 làm với các redex $\beta$, và nó in ra loại của mỗi đường vòng.

::: algorithm alg:cuho-normalize (Chuẩn hóa một hạng thức chứng minh)
Đầu vào: một hạng thức chứng minh $M$ với $\Gamma \vdash M : A$, và một giới hạn cho số bước. Đầu ra: các hạng thức của một dãy rút gọn từ $M$, với loại của mỗi bước.

1. Nếu $M$ là một đường vòng, thay nó bằng kết quả rút gọn của nó, như trong @def:cuho-detour; kết quả rút gọn loại $\bot$ dùng kiểu của $M$, mà ngữ cảnh $\Gamma$ cho.
2. Nếu không, tìm đường vòng ngoài cùng bên trái trong các phần của $M$, với $\Gamma$ được mở rộng thêm biến ràng buộc khi cuộc tìm kiếm đi vào dưới một $\lambda$ hoặc vào một nhánh của một case, và thay nó.
3. Lặp lại cho tới khi không còn đường vòng, hoặc cho tới khi đạt giới hạn.
:::

```go file=examples/F7/cuho/normalize.go region=cuho-detour
// contract gives the reduct of m if m is a detour, with the kind of the detour: an introduction followed by the
// elimination of the same connective (→, ∧, ∨), an elimination of the conclusion of ⊥E (⊥), or an elimination of
// the conclusion of ∨E (∨c, a commuting conversion). The context g gives the types of the free variables.
func contract(g Context, m *Term) (*Term, string) {
    if !elim(m) {
        return nil, ""
    }
    p := m.M
    switch {
    case m.Kind == App && p.Kind == Lam:
        return Subst(p.M, p.X, m.N), "→"
    case m.Kind == Fst && p.Kind == Pair:
        return p.M, "∧"
    case m.Kind == Snd && p.Kind == Pair:
        return p.N, "∧"
    case m.Kind == Case && p.Kind == Inl:
        return Subst(m.N, m.X, p.M), "∨"
    case m.Kind == Case && p.Kind == Inr:
        return Subst(m.P, m.Y, p.M), "∨"
    case p.Kind == Abort:
        a, err := TypeOf(g, m)
        if err != nil {
            panic(err)
        }
        return &Term{Kind: Abort, T: a, M: p.M}, "⊥"
    case p.Kind == Case:
        // E[case M of inl x ⇒ N | inr y ⇒ P] becomes case M of inl x ⇒ E[N] | inr y ⇒ E[P]; x and y are renamed
        // first if E has them free.
        avoid := FreeVars(m)
        c := *p
        if avoid[c.X] {
            z := fresh(c.X, avoid)
            c.N, c.X = Subst(c.N, c.X, Va(z)), z
        }
        if avoid[c.Y] {
            z := fresh(c.Y, avoid)
            c.P, c.Y = Subst(c.P, c.Y, Va(z)), z
        }
        e1, e2 := *m, *m
        e1.M, e2.M = c.N, c.P
        c.N, c.P = &e1, &e2
        return &c, "∨c"
    }
    return nil, ""
}

// Step contracts the leftmost outermost detour of m. It gives the reduct, the kind of the detour and its path, a
// string of 1, 2 and 3 for the parts M, N and P; ok is false if m is normal.
func Step(g Context, m *Term) (r *Term, kind, path string, ok bool) {
    if r, kind := contract(g, m); r != nil {
        return r, kind, "", true
    }
    parts := []**Term{&m.M, &m.N, &m.P}
    for i, q := range parts {
        if *q == nil {
            continue
        }
        h := g
        switch {
        case m.Kind == Lam && i == 0:
            h = g.extend(m.X, m.T)
        case m.Kind == Case && i > 0:
            s, err := TypeOf(g, m.M)
            if err != nil {
                panic(err)
            }
            if i == 1 {
                h = g.extend(m.X, s.A)
            } else {
                h = g.extend(m.Y, s.B)
            }
        }
        if s, kind, path, ok := Step(h, *q); ok {
            c := *m
            *([]**Term{&c.M, &c.N, &c.P}[i]) = s
            return &c, kind, fmt.Sprint(i+1) + path, true
        }
    }
    return m, "", "", false
}

// Normalize contracts detours, leftmost outermost first, until none is left or limit steps are done. It gives the
// terms of the reduction and the kinds of the steps.
func Normalize(g Context, m *Term, limit int) ([]*Term, []string, bool) {
    terms, kinds := []*Term{m}, []string{}
    for len(kinds) < limit {
        r, kind, _, ok := Step(g, m)
        if !ok {
            return terms, kinds, true
        }
        m = r
        terms, kinds = append(terms, m), append(kinds, kind)
    }
    return terms, kinds, false
}
```

`ExampleTrace` in ra hai dãy rút gọn. Dãy thứ nhất có một đường vòng loại $\to$ và một đường vòng loại $\wedge$; dãy thứ hai bắt đầu bằng một phép chuyển giao hoán, phép này tạo ra hai đường vòng loại $\to$ từ một phép áp dụng của một case:

```text
0  → detour   λz:p ∧ (p → q).(λx:p.snd z x) (fst ⟨fst z, snd z⟩)
1  ∧ detour   λz:p ∧ (p → q).snd z (fst ⟨fst z, snd z⟩)
2  normal     λz:p ∧ (p → q).snd z (fst z)
0  ∨c detour  λz:p ∨ p.λw:q.(case z of inl x ⇒ λv:q.⟨x, v⟩ | inr y ⇒ λv:q.⟨y, w⟩) w
1  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ (λv:q.⟨x, v⟩) w | inr y ⇒ (λv:q.⟨y, w⟩) w
2  → detour   λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ (λv:q.⟨y, w⟩) w
3  normal     λz:p ∨ p.λw:q.case z of inl x ⇒ ⟨x, w⟩ | inr y ⇒ ⟨y, w⟩
```

Trong dãy thứ nhất, hạng thức chuẩn tắc nói: áp dụng nửa thứ hai của $z$, một chứng minh của $p \to q$, cho nửa thứ nhất. Đường vòng đã tạo một cặp gồm hai nửa của $z$ rồi tháo nó ra lại. Lệnh `cuho -normalize` in cùng vết đó cho một hạng thức đóng bất kỳ; với hạng thức $\lambda f{:}\bot.\operatorname{fst} (\operatorname{abort}_{p \wedge q} f)$ nó làm một bước loại $\bot$ tới $\lambda f{:}\bot.\operatorname{abort}_p f$.

## Chuẩn hóa

::: theorem thm:cuho-normalization (Chuẩn hóa chứng minh)
1. Trong mảnh không có $\vee$, mọi hạng thức chứng minh đều chuẩn hóa mạnh: không có dãy bước vô hạn nào xuất phát từ nó.
2. Mọi hạng thức chứng minh đều có một dạng chuẩn tắc: một dãy bước nào đó xuất phát từ nó kết thúc ở một hạng thức chuẩn tắc [@prawitz1965].
:::

Vậy mọi phép suy dẫn trực giác đều có thể biến thành một phép suy dẫn chuẩn tắc của cùng công thức từ cùng các giả thiết mở hoặc ít hơn. Ta chứng minh phần 1 và lấy phần 2 từ Prawitz.

::: proof
Phần 1 là chứng minh của Tait cho @thm:stlc-strong-normalization với các tích của @exr:stlc-products, và với hai thay đổi cho $\bot$. Đặt $\mathrm{Red}_\bot = \mathrm{SN}$, như với một nguyên tử, và gọi một hạng thức là *trung tính* nếu nó không phải là một phép trừu tượng hóa, không phải là một cặp và không phải là một abort. Khi đó các chứng minh của CR1 tới CR3 cho $A \to B$ và cho $A \wedge B$ đi qua như trước: trong trường hợp của CR3, một phép áp dụng $M N$ hoặc một phép chiếu $\operatorname{fst} M$ của một $M$ trung tính không có bước nào ở gốc, vì chỉ một phép đưa vào hoặc một abort ở đầu mới tạo ra một đường vòng ở gốc. Các biến là trung tính và vì thế khả quy, như trước. Còn lại là thêm trường hợp ${\bot}\mathrm{E}$ vào @thm:stlc-tait: nếu $M = \operatorname{abort}_A P$ với $\Gamma \vdash P : \bot$, thì $P[\vec{x} := \vec{N}] \in \mathrm{Red}_\bot = \mathrm{SN}$ theo giả thiết quy nạp, và @lem:cuho-abort cho $M[\vec{x} := \vec{N}] \in \mathrm{Red}_A$. Khi đó mọi hạng thức đều khả quy, và vì thế nằm trong SN theo CR1.

Phần 2 là định lý chuẩn hóa của Prawitz cho suy diễn tự nhiên trực giác, bao gồm cả các phép chuyển giao hoán. Ở mỗi giai đoạn Prawitz loại bỏ một đường vòng có bậc lớn nhất, như trong chứng minh của Turing cho @thm:stlc-weak-normalization, và để đếm các phép chuyển giao hoán ông đo các chuỗi kết luận của ${\vee}\mathrm{E}$, gọi là các đoạn, thay cho các công thức đơn lẻ [@prawitz1965].
:::

::: lemma lem:cuho-abort (Một abort của một hạng thức chuẩn hóa là khả quy)
Trong mảnh không có $\vee$, nếu $P \in \mathrm{SN}$ có kiểu $\bot$, thì $\operatorname{abort}_A P \in \mathrm{Red}_A$ với mọi công thức $A$.
:::

::: proof
Bằng quy nạp theo $A$. Một kết quả rút gọn một bước của $\operatorname{abort}_A P$ là $\operatorname{abort}_A P'$ với $P \to P'$, hoặc $\operatorname{abort}_A Q$ nếu $P = \operatorname{abort}_\bot Q$, một đường vòng loại $\bot$ ở gốc. Trong cả hai trường hợp hạng thức mới $P'$ hoặc $Q$ có một cặp $(\nu, |\cdot|)$ nhỏ hơn theo thứ tự so sánh $\nu$ trước rồi tới kích thước, vì $\nu(Q) \le \nu(P)$ và $Q$ nhỏ hơn $P$.

Nếu $A$ là một nguyên tử hoặc $\bot$, ta phải chỉ ra $\operatorname{abort}_A P \in \mathrm{SN}$. Bằng quy nạp theo cặp của $P$, mỗi kết quả rút gọn một bước nằm trong SN, nên $\operatorname{abort}_A P$ nằm trong SN.

Nếu $A = B \to C$, lấy $N \in \mathrm{Red}_B$; ta chỉ ra $(\operatorname{abort}_A P) N \in \mathrm{Red}_C$ bằng CR3 cho $C$, vì phép áp dụng này là trung tính. Ở đây $N \in \mathrm{SN}$ theo CR1, và ta dùng quy nạp theo $\nu(N)$ và cặp của $P$. Các kết quả rút gọn một bước của nó là: kết quả rút gọn $\operatorname{abort}_C P$ của đường vòng ở gốc, nằm trong $\mathrm{Red}_C$ theo giả thiết quy nạp theo kiểu; và các hạng thức $(\operatorname{abort}_A P') N$, $(\operatorname{abort}_A Q) N$ và $(\operatorname{abort}_A P) N'$, nằm trong $\mathrm{Red}_C$ theo quy nạp theo $\nu(N)$ và cặp của $P$, với CR2 cho $N'$. Nếu $A = B \wedge C$, cùng lập luận đó áp dụng cho $\operatorname{fst} (\operatorname{abort}_A P)$ và $\operatorname{snd} (\operatorname{abort}_A P)$.
:::

Các phép chuyển giao hoán là lý do định lý được tách làm hai. Tính chuẩn hóa mạnh cũng đúng khi có chúng, nhưng chứng minh cần nhiều hơn phương pháp của Tait như Chương 2 trình bày: các hạng thức khả quy của $A \vee B$ phải được định nghĩa thông qua các hạng thức case tháo chúng ra, và Girard cho chứng minh theo dạng này [@girard1989]. Các phép thử của gói kiểm tra định lý trên các ví dụ không có $\vee$: `TestNormalize` lấy 400 công thức ngẫu nhiên không có $\vee$, dựng một đường vòng từ hạng thức của mỗi công thức có hạng thức, rút gọn nó về một dạng chuẩn tắc, và kiểm tra rằng mỗi bước giữ nguyên kiểu. Các công thức không có $\vee$, nên phép thử không chạm tới các phép chuyển giao hoán của phần 2.

## Hình dạng của một hạng thức chuẩn tắc

Viết $S$ cho một *xương sống*, một biến kèm một danh sách các phép loại bỏ không phải case và không phải abort:
$$ S ::= x \mid S N \mid \operatorname{fst} S \mid \operatorname{snd} S. $$
Trong $S = x\,E_1 \cdots E_k$, biến $x$ là *đầu* của xương sống.

::: lemma lem:cuho-normal-shape (Hình dạng của các hạng thức chuẩn tắc)
Mọi hạng thức chứng minh chuẩn tắc đều có một trong các dạng
$$ N ::= \lambda x{:}A.N \mid \langle N, N \rangle \mid \operatorname{inl}_B N \mid \operatorname{inr}_A N \mid S \mid \operatorname{abort}_A S \mid \operatorname{case} S \operatorname{of} \operatorname{inl} x \Rightarrow N \mid \operatorname{inr} y \Rightarrow N, $$
trong đó các đối số $N$ trong các xương sống cũng là chuẩn tắc.
:::

::: proof
Bằng quy nạp theo hạng thức chuẩn tắc $M$. Nếu $M$ là một biến hoặc một phép đưa vào, nó có một trong các dạng, và các phần của nó là chuẩn tắc. Nếu $M$ là một phép loại bỏ, phần chính $P$ của nó là chuẩn tắc. Nó không phải là một phép đưa vào, vì khi đó $M$ sẽ là một đường vòng thuộc loại thứ nhất (một hạng thức có kiểu không thể loại bỏ một phép đưa vào của một phép nối khác). Nó không phải là một abort hay một case, vì khi đó $M$ sẽ là một đường vòng thuộc loại thứ hai hoặc thứ ba. Vậy theo giả thiết quy nạp $P$ là một xương sống, và $M$ là một xương sống dài hơn, hoặc $\operatorname{abort}_A P$, hoặc một case trên $P$.
:::

Bổ đề nói rằng một hạng thức chuẩn tắc được dựng thành hai tầng. Ở dưới, từ ngoài vào trong, là các phép đưa vào và các case; ở trên chúng, tại các lá, là các xương sống, bắt đầu từ một biến và chỉ tháo ra. Trong một phép suy dẫn, xương sống là một đường đi từ một giả thiết đi xuống qua các quy tắc loại bỏ, và các phép đưa vào đứng dưới nó. Prawitz gọi một đường đi như thế là một nhánh, và bổ đề nói rằng trên mỗi nhánh mọi phép loại bỏ đều đứng trước mọi phép đưa vào.

## Tính chất công thức con

::: theorem thm:cuho-subformula (Tính chất công thức con)
Cho $\Gamma \vdash N : A$ với $N$ chuẩn tắc. Khi đó kiểu của mỗi hạng thức con của $N$, trong ngữ cảnh mà nó xuất hiện, là một công thức con của $A$ hoặc của một công thức của $\Gamma$. Nói riêng mỗi công thức trong một phép suy dẫn chuẩn tắc của $A$ là một công thức con của $A$ hoặc của một giả thiết mở.
:::

Vậy các hạng thức chuẩn tắc có **tính chất công thức con**: một phép suy dẫn chuẩn tắc không dùng công thức nào không phải là một phần của kết luận hoặc của các giả thiết mở của nó. Các [[subformula|công thức con]] là các công thức con của F2: tập $\operatorname{Sub}(A)$ chứa $A$ và, nếu $A$ là $B \wedge C$, $B \vee C$ hoặc $B \to C$, chứa các tập $\operatorname{Sub}(B)$ và $\operatorname{Sub}(C)$.

::: proof
Trước hết ta chứng minh, với một xương sống $S$ có $\Gamma \vdash S : B$, rằng $B$ là một công thức con của kiểu của đầu của $S$. Điều này chứng minh bằng quy nạp theo $S$: kiểu của $S N$ là vế phải của kiểu của $S$, và kiểu của $\operatorname{fst} S$ hoặc $\operatorname{snd} S$ là một nửa của kiểu của $S$.

Bây giờ ta chứng minh định lý bằng quy nạp theo $N$, dùng các dạng của @lem:cuho-normal-shape. Nếu $N = \lambda x{:}B.N_1$ với $A = B \to C$, các kiểu trong $N_1$, theo giả thiết quy nạp, là các công thức con của $C$, của $B$ hoặc của $\Gamma$, và $B$ và $C$ là các công thức con của $A$. Các cặp và các phép nhúng cũng vậy. Nếu $N$ là một xương sống $x\,E_1 \cdots E_k$, đầu có kiểu $\Gamma(x)$, và mỗi tiền tố $x\,E_1 \cdots E_i$ có kiểu là một công thức con của $\Gamma(x)$. Một đối số $N_i$ trong $E_i$ có kiểu là vế trái $D$ của kiểu $D \to D'$ của tiền tố đứng trước nó, nên theo giả thiết quy nạp các kiểu trong $N_i$ là các công thức con của $D$ hoặc của $\Gamma$, và $D$ là một công thức con của $\Gamma(x)$. Nếu $N = \operatorname{abort}_A S$, các kiểu trong $S$ là các công thức con của $\Gamma$ theo trường hợp của xương sống, và kiểu của $N$ là chính $A$. Nếu $N = \operatorname{case} S \operatorname{of} \operatorname{inl} x \Rightarrow N_1 \mid \operatorname{inr} y \Rightarrow N_2$, thì $S$ có một kiểu $B \vee C$ thuộc $\operatorname{Sub}$ của một công thức của $\Gamma$, và các kiểu trong $N_1$ là các công thức con của $A$, của $B$ hoặc của $\Gamma$ theo giả thiết quy nạp; $B$ là một công thức con của $B \vee C$. Điều tương tự đúng cho $N_2$.
:::

Chứng minh dùng hình dạng của các hạng thức chuẩn tắc ở một chỗ: trong trường hợp của xương sống, kiểu đến từ đầu, không phải từ kết luận. Không có các phép chuyển giao hoán thì chứng minh thất bại ở chỗ này, vì phần chính của một phép loại bỏ có thể là một case mà kiểu của nó không là công thức con của cái gì cả. Phép suy dẫn của @fig:cuho-detour cho thấy sự thất bại đối với một đường vòng thuộc loại thứ nhất: $q \wedge p$ không phải là một công thức con của $p \wedge q \to q$, dù $p$ và $q$ là.

## Tính phi mâu thuẫn và tính chất tuyển

::: proposition prop:cuho-consistency (Tính phi mâu thuẫn)
Không có hạng thức chứng minh đóng nào của $\bot$. Vậy $\nvdash_{\mathrm{i}} \bot$: logic trực giác là phi mâu thuẫn.
:::

::: proof
Cho $\vdash M : \bot$. Theo @thm:cuho-normalization, $M$ có một dạng chuẩn tắc $N$, và $\vdash N : \bot$. Theo @lem:cuho-normal-shape, $N$ là một phép đưa vào, một xương sống, một abort của một xương sống hoặc một case trên một xương sống. Nó không phải là một phép đưa vào, vì không phép đưa vào nào có kiểu $\bot$. Trong ba dạng kia, $N$ là $S$, $\operatorname{abort}_\bot S$ hoặc một case trên $S$, với một xương sống $S$ không nằm bên trong một $\lambda$ hay một nhánh của $N$. Đầu của $S$ là một biến, và vì $S$ không nằm dưới biến ràng buộc nào của $N$, đầu là tự do trong $N$. Vậy $N$ không đóng, mâu thuẫn.
:::

::: proposition prop:cuho-disjunction (Tính chất tuyển)
Nếu $\vdash_{\mathrm{i}} A \vee B$, thì $\vdash_{\mathrm{i}} A$ hoặc $\vdash_{\mathrm{i}} B$.
:::

::: proof
Lấy một hạng thức đóng của $A \vee B$ và dạng chuẩn tắc $N$ của nó. Như trong chứng minh trước, $N$ không phải là một xương sống, một abort hay một case, vì các dạng này có một biến tự do. Vậy $N$ là một phép đưa vào có kiểu $A \vee B$, tức là $\operatorname{inl}_B N_1$ với $\vdash N_1 : A$ hoặc $\operatorname{inr}_A N_2$ với $\vdash N_2 : B$. Theo @thm:cuho-curry-howard, $\vdash_{\mathrm{i}} A$ trong trường hợp thứ nhất và $\vdash_{\mathrm{i}} B$ trong trường hợp thứ hai.
:::

**Tính chất tuyển** là cách đọc BHK của $\vee$ trở thành sự thật: một chứng minh của $A \vee B$ cho biết vế nào đúng, và dạng chuẩn tắc của chứng minh chỉ ra vế nào. Logic cổ điển không có tính chất này: theo lối cổ điển $\vdash p \vee \neg p$, nhưng cả $p$ lẫn $\neg p$ đều không suy dẫn được, vì mỗi công thức sai dưới một phép gán giá trị. Vậy mệnh đề cho thêm một chứng minh rằng $\nvdash_{\mathrm{i}} p \vee \neg p$.

Chứng minh cũng cho một phương pháp. Để tìm xem vế nào của một chứng minh đóng của $A \vee B$ là đúng, hãy chuẩn hóa nó và nhìn vào hàm tạo ngoài cùng. Hạng thức $(\lambda x{:}p \to p.\operatorname{inl}_q x)(\lambda y{:}p.y)$ có kiểu $(p \to p) \vee q$, và một bước loại $\to$ cho $\operatorname{inl}_q (\lambda y{:}p.y)$, nên vế trái đúng và $\lambda y{:}p.y$ chứng minh nó.

::: check chk:cuho-normalization
1. $\operatorname{snd} (\operatorname{abort}_{p \wedge q} f)$ là đường vòng loại nào, và kết quả rút gọn của nó là gì?
2. Chuẩn hóa $\lambda a{:}p.\lambda b{:}q.(\lambda x{:}p \wedge q.\langle \operatorname{snd} x, \operatorname{fst} x \rangle) \langle a, b \rangle$, và cho loại của mỗi bước.
3. Hạng thức $\lambda x{:}p \vee q.\operatorname{case} x \operatorname{of} \operatorname{inl} y \Rightarrow \operatorname{inr}_q y \mid \operatorname{inr} z \Rightarrow \operatorname{inl}_p z$ có chuẩn tắc không? $\operatorname{case} x \operatorname{of} \operatorname{inl} y \Rightarrow y \mid \operatorname{inr} z \Rightarrow z$ trong ngữ cảnh $x : p \vee p$ có chuẩn tắc không?
:::
