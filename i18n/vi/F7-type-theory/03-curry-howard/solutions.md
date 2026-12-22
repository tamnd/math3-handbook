---
title: Lời giải
source: content/F7-type-theory/03-curry-howard/solutions.md
source_hash: "4357b9e7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cuho-correspondence
1. $\lambda x_1{:}p.\lambda x_2{:}q.x_1$, có kiểu $p \to q \to p$.
2. Không có phép suy dẫn nào. Trong $f(f x)$ quy tắc ${\to}\mathrm{E}$ cho $f x$ kiểu $q$, nhưng $f$ bên ngoài cần một đối số có kiểu $p$. Chương trình in `(→E) f needs p, but f x has type q`.
3. Ba hạng thức, $\lambda x{:}p.\lambda y{:}p.\lambda z{:}p.x$ và cùng hạng thức đó với $y$ hoặc $z$ làm thân. Một hạng thức đóng không có redex có kiểu này là ba $\lambda$ bao quanh một biến có kiểu $p$, vì không biến nào có kiểu $p$ có thể được áp dụng. Cũng có ba phép suy dẫn: ba quy tắc ${\to}\mathrm{I}$ ở trên một giả thiết $p$, mà một trong ba quy tắc rút bỏ.
:::

::: answer chk:cuho-connectives
1. $\lambda x_1{:}p \wedge q.\operatorname{fst} x_1$.
2. $\lambda h{:}p \vee q \to r.\langle \lambda x{:}p.h(\operatorname{inl}_q x), \lambda y{:}q.h(\operatorname{inr}_p y) \rangle$.
3. `Or.inl` cho ${\vee}\mathrm{I}$ trái, và `False.elim` cho ${\bot}\mathrm{E}$. Hạng thức `h.1` là ${\wedge}\mathrm{E}$ trái.
:::

::: answer chk:cuho-normalization
1. Đó là một đường vòng loại $\bot$: phép loại bỏ $\operatorname{snd}$ có một abort làm phần chính. Kết quả rút gọn của nó là $\operatorname{abort}_q f$.
2. Ba bước. Bước loại $\to$ cho $\lambda a{:}p.\lambda b{:}q.\langle \operatorname{snd} \langle a, b \rangle, \operatorname{fst} \langle a, b \rangle \rangle$, và hai bước loại $\wedge$ cho dạng chuẩn tắc $\lambda a{:}p.\lambda b{:}q.\langle b, a \rangle$.
3. Cả hai hạng thức đều chuẩn tắc. Trong mỗi hạng thức, phép loại bỏ duy nhất là case, và phần chính của nó là biến $x$, không phải một phép đưa vào, một abort hay một case.
:::

::: answer chk:cuho-inhabitation
1. Mục tiêu $(p \to q \to r) \to q \to p \to r$ cho ba $\lambda$, với $x_1 : p \to q \to r$, $x_2 : q$ và $x_3 : p$. Với mục tiêu $r$, chỉ $x_1$ có một đường đi kết thúc tại $r$, và đường đi đó đòi các đối số của $p$ và $q$, là $x_3$ và $x_2$. Hạng thức là $\lambda x_1{:}p \to q \to r.\lambda x_2{:}q.\lambda x_3{:}p.x_1 x_3 x_2$.
2. Có bốn đường đi. Đường đi rỗng kết thúc tại $p \wedge (q \to r)$, đường đi $\operatorname{fst}$ kết thúc tại $p$, đường đi $\operatorname{snd}$ kết thúc tại $q \to r$, và đường đi $\operatorname{snd}$ theo sau bởi một phép áp dụng kết thúc tại $r$. Chỉ đường đi cuối cùng đòi một đối số, có kiểu $q$.
3. Mục tiêu là biến $q$. Các đường đi của $(p \to q) \to p$ kết thúc tại $(p \to q) \to p$ và tại $p$, và đường đi của $p$ kết thúc tại $p$. Không đường đi nào kết thúc tại $q$ hay tại $\bot$, nên bước 5 của @alg:cuho-inhabit không tìm thấy gì.
:::

::: answer chk:cuho-kripke
1. Không thế giới nào cưỡng bức $\neg p$, vì $w_1$ cưỡng bức $p$ và ở trên cả hai thế giới. Vậy cả hai thế giới cưỡng bức $\neg\neg p$, và cả hai cưỡng bức $p \to \neg\neg p$.
2. Lấy $w_0 \leq w_1$ với $V(w_0) = \{p\}$ và $V(w_1) = \{p, q\}$. Không thế giới nào cưỡng bức $\neg q$, vì $w_1$ cưỡng bức $q$, nên cả hai thế giới cưỡng bức $\neg q \to \neg p$. Nhưng $w_0$ cưỡng bức $p$ và không cưỡng bức $q$, nên $w_0 \nVdash p \to q$. Vậy $w_0$ không cưỡng bức công thức.
3. Trong một mô hình có một thế giới, sự cưỡng bức là tính đúng dưới phép gán giá trị của thế giới đó, và một hằng đúng cổ điển đúng dưới mọi phép gán giá trị.
:::

::: answer chk:cuho-classical
1. $\neg(\neg(\neg\neg p \to \neg\neg q) \wedge \neg\neg\neg r)$.
2. $\lambda k{:}\neg\neg\bot.k(\lambda x{:}\bot.x)$ và $\lambda k{:}\neg\neg\neg p.\lambda c{:}p.k(\lambda j{:}\neg p.j c)$.
3. Không. `#print axioms t` in ra rằng `t` không phụ thuộc vào tiên đề nào. Hạng thức là hạng thức của @sec:cuho-bhk với các tên của Lean.
:::

## Bài tập

::: solution exr:cuho-term-of-derivation
1. $\lambda x_1{:}p \to q.\lambda x_2{:}p \wedge r.\langle x_1(\operatorname{fst} x_2), \operatorname{snd} x_2 \rangle$, có kiểu $(p \to q) \to p \wedge r \to q \wedge r$.
2. $\lambda x_1{:}p \vee q.\operatorname{case} x_1 \operatorname{of} \operatorname{inl} x_2 \Rightarrow \operatorname{inr}_q x_2 \mid \operatorname{inr} x_3 \Rightarrow \operatorname{inl}_p x_3$, có kiểu $p \vee q \to q \vee p$.
3. $\lambda x_1{:}\neg(p \vee \neg p).x_1(\operatorname{inr}_p(\lambda x_2{:}p.x_1(\operatorname{inl}_{\neg p} x_2)))$, có kiểu $\neg\neg(p \vee \neg p)$.
:::

::: solution exr:cuho-derivation-of-term
`cuho -derive` in các phép suy dẫn với kết luận của mỗi quy tắc sau tên của nó, và các tiền đề thụt vào thêm một bậc:

```text
→I 1  (p → q → r) → q → p → r
  →I 2  q → p → r
    →I 3  p → r
      →E  r
        →E  q → r
          [1]  p → q → r
          [3]  p
        [2]  q
```

```text
→I 1  (p → q) → p → q
  →I 2  p → q
    →E  q
      →E  p → q
        →I 3  (p → q) → p → q
          →I 4  p → q
            →E  q
              [3]  p → q
              [4]  p
        [1]  p → q
      →E  p
        →I 5  p → p
          [5]  p
        [2]  p
```

Phép suy dẫn thứ hai có hai đường vòng, mỗi đường vòng ứng với một redex. Quy tắc ${\to}\mathrm{I}^{3}$ là tiền đề chính của ${\to}\mathrm{E}$ phía trên có kết luận $p \to q$, và ${\to}\mathrm{I}^{5}$ là tiền đề chính của ${\to}\mathrm{E}$ có kết luận $p$. `cuho -normalize` loại bỏ đường vòng thứ nhất, việc này tạo ra đường vòng mới $(\lambda b{:}p.f b)((\lambda c{:}p.c) a)$, và nó cần tổng cộng ba bước loại $\to$. Dạng chuẩn tắc là $\lambda f{:}p \to q.\lambda a{:}p.f a$.
:::

::: solution exr:cuho-three-p
1. $\lambda x{:}p.\lambda y{:}p.x$ và $\lambda x{:}p.\lambda y{:}p.y$. Như trong @chk:cuho-correspondence, một hạng thức chuẩn tắc đóng có kiểu này là hai $\lambda$ bao quanh một biến. Vậy có hai phép suy dẫn chuẩn tắc: giả thiết $p$ được rút bỏ bởi quy tắc ${\to}\mathrm{I}$ phía dưới hoặc bởi quy tắc phía trên.
2. Các hạng thức $\lambda f{:}p \to p.\lambda x{:}p.f^n x$, với $n$ lần áp dụng $f$, và $\lambda f{:}p \to p.f$ là đóng và chuẩn tắc, và chúng đôi một khác nhau. Theo @lem:stlc-closed-normal, với kiểu cơ sở $p$ thay cho $o$, đây là tất cả các hạng thức chuẩn tắc đóng có kiểu đó. Vậy $(p \to p) \to p \to p$ có vô hạn chứng minh chuẩn tắc, mỗi chứng minh ứng với một số Church.
:::

::: solution exr:cuho-de-morgan
1. Ba hạng thức là
$$ \lambda k{:}\neg(p \vee q).\langle \lambda x{:}p.k(\operatorname{inl}_q x), \lambda y{:}q.k(\operatorname{inr}_p y) \rangle, $$
$$ \lambda h{:}\neg p \wedge \neg q.\lambda d{:}p \vee q.\operatorname{case} d \operatorname{of} \operatorname{inl} x \Rightarrow \operatorname{fst} h\,x \mid \operatorname{inr} y \Rightarrow \operatorname{snd} h\,y, $$
$$ \lambda d{:}\neg p \vee \neg q.\lambda c{:}p \wedge q.\operatorname{case} d \operatorname{of} \operatorname{inl} x \Rightarrow x(\operatorname{fst} c) \mid \operatorname{inr} y \Rightarrow y(\operatorname{snd} c). $$
2. Lấy một gốc $w_0$ với $V(w_0) = \emptyset$ và hai thế giới $w_1$ và $w_2$ ở trên nó, với $V(w_1) = \{p\}$ và $V(w_2) = \{q\}$. Không thế giới nào cưỡng bức $p \wedge q$, nên mọi thế giới cưỡng bức $\neg(p \wedge q)$. Thế giới $w_0$ không cưỡng bức $\neg p$, vì $w_1$, và không cưỡng bức $\neg q$, vì $w_2$. Vậy $w_0 \nVdash \neg p \vee \neg q$, và $w_0$ không cưỡng bức phép kéo theo. `cuho -kripke` in mô hình này.
:::

::: solution exr:cuho-remove-detour
1. $M$ có kiểu $q \vee (p \to p)$. `cuho -derive` in phép suy dẫn:

```text
→E  q ∨ (p → p)
  →I 1  ((p → p) ∨ q → q ∨ (p → p)) → q ∨ (p → p)
    →E  q ∨ (p → p)
      [1]  (p → p) ∨ q → q ∨ (p → p)
      ∨I1  (p → p) ∨ q
        →I 2  p → p
          [2]  p
  →I 3  (p → p) ∨ q → q ∨ (p → p)
    ∨E 4,5  q ∨ (p → p)
      [3]  (p → p) ∨ q
      ∨I2  q ∨ (p → p)
        [4]  p → p
      ∨I1  q ∨ (p → p)
        [5]  q
```

2. Vết có ba bước:

```text
0  → detour   (λf:(p → p) ∨ q → q ∨ (p → p).f (inl[q] (λy:p.y))) (λs:(p → p) ∨ q.case s of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v)
1  → detour   (λs:(p → p) ∨ q.case s of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v) (inl[q] (λy:p.y))
2  ∨ detour   case inl[q] (λy:p.y) of inl u ⇒ inr[q] u | inr v ⇒ inl[p → p] v
3  normal     inr[q] (λy:p.y)
```

Bước thứ nhất đặt phép suy dẫn của hàm, ${\to}\mathrm{I}^{3}$ phía dưới, vào chỗ giả thiết $[1]$. Bước thứ hai đặt phép suy dẫn ${\vee}\mathrm{I1}$ của $(p \to p) \vee q$ vào chỗ giả thiết $[3]$, và quy tắc ${\vee}\mathrm{E}$ bây giờ có một phép đưa vào làm tiền đề chính. Bước thứ ba lấy nhánh trái, với phép suy dẫn của $p \to p$ ở chỗ $[4]$. Phép suy dẫn chuẩn tắc là giả thiết $[2]$ $p$, bên dưới nó là ${\to}\mathrm{I}^{2}$ với kết luận $p \to p$, và bên dưới nữa là ${\vee}\mathrm{I2}$ với kết luận $q \vee (p \to p)$.
3. Dạng chuẩn tắc $\operatorname{inr}_q(\lambda y{:}p.y)$ chứng minh vế phải, $p \to p$.
:::

::: solution exr:cuho-search-by-hand
Các cây của `cuho -inhabit` là:

```text
⊢ ((p → q) → r) → q → r   λx1
  (p → q) → r ⊢ q → r   λx2
    (p → q) → r, q ⊢ r   try x1: x1 (λx3:p.x2)
      (p → q) → r, q ⊢ p → q   λx3
        (p → q) → r, p, q ⊢ q   try x2: x2
term: λx1:(p → q) → r.λx2:q.x1 (λx3:p.x2)
```

```text
⊢ ¬¬(¬¬p → p)   λx1
  ¬(¬¬p → p) ⊢ ⊥   try x1: x1 (λx2:¬¬p.abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3))))
    ¬(¬¬p → p) ⊢ ¬¬p → p   λx2
      ¬(¬¬p → p), ¬¬p ⊢ p   try x2: abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3)))
        ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx3
          p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   try x2, then x1: x1 (λx4:¬¬p.x3)
            p, ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx4: fail
              p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   repeats a goal above: fail
            p, ¬(¬¬p → p), ¬¬p ⊢ ¬¬p → p   λx4
              p, ¬(¬¬p → p), ¬¬p ⊢ p   try x4, then x3: x3
                p, ¬(¬¬p → p), ¬¬p ⊢ ¬p   λx5: fail
                  p, ¬(¬¬p → p), ¬¬p ⊢ ⊥   repeats a goal above: fail
term: λx1:¬(¬¬p → p).x1 (λx2:¬¬p.abort[p] (x2 (λx3:p.x1 (λx4:¬¬p.x3))))
```

Trong cây thứ hai, mục tiêu $p, \neg(\neg\neg p \to p), \neg\neg p \vdash \bot$ được đáp ứng bởi $x_1$. Cuộc tìm kiếm thử $x_2 : \neg\neg p$ trước, việc này đòi $\neg p$. Mục tiêu đó cho một $\lambda$ cho $p$, và vì $p$ đã có trong tập, mục tiêu mới giống mục tiêu ở trên nó, nên nó thất bại ở bước 2. Điều tương tự xảy ra ở phía dưới, nơi cuộc tìm kiếm thử $x_4 : \neg\neg p$ cho mục tiêu $p$, và nó đòi $\neg p$. Đây là các thất bại duy nhất. Hạng thức được đọc như sau. Cho $x_1$ bác bỏ $\neg\neg p \to p$. Một chứng minh $x_3$ của $p$ cho chứng minh $\lambda x_4.x_3$ của $\neg\neg p \to p$, điều này mâu thuẫn với $x_1$; vậy $\neg p$ đúng. Khi đó từ $x_2 : \neg\neg p$ ta được $\bot$, và được $p$ bằng abort. Điều này chứng minh $\neg\neg p \to p$, lại mâu thuẫn với $x_1$.
:::

::: solution exr:cuho-kripke-refute
Trong ba công thức đầu, lấy gốc $w_0$ với $V(w_0) = \emptyset$ và hai thế giới ở trên nó, $w_1$ với $V(w_1) = \{p\}$ và $w_2$ với $V(w_2) = \{q\}$. Trong mỗi trường hợp $w_0$ không cưỡng bức công thức.

1. $w_0 \nVdash p \to q$, vì $w_1$ cưỡng bức $p$ và không cưỡng bức $q$, và $w_0 \nVdash q \to p$, vì $w_2$.
2. Không thế giới nào cưỡng bức $p \wedge q$, nên mọi thế giới cưỡng bức $(p \wedge q) \to r$. Như trong phần 1, $w_0 \nVdash p \to r$ vì $w_1$, và $w_0 \nVdash q \to r$ vì $w_2$.
3. Mỗi thế giới có $w_1$ hoặc $w_2$ ở trên nó, nên không thế giới nào cưỡng bức $\neg(p \vee q)$, và $w_0 \Vdash \neg\neg(p \vee q)$. Nhưng $w_2 \Vdash \neg p$, nên $w_0 \nVdash \neg\neg p$, và $w_1 \Vdash \neg q$, nên $w_0 \nVdash \neg\neg q$.
4. Lấy $w_0$ với hai thế giới ở trên nó, $w_1$ với $V(w_1) = \{p\}$ và $w_2$ với $V(w_2) = \emptyset$. Thế giới $w_2$ cưỡng bức $\neg p$, nên $w_0$ và $w_2$ không cưỡng bức $\neg\neg p$, và thế giới duy nhất cưỡng bức $\neg\neg p$ là $w_1$, thế giới này cưỡng bức $p$. Vậy $w_0 \Vdash \neg\neg p \to p$. Nhưng $w_0 \nVdash p$, và $w_0 \nVdash \neg p$ vì $w_1$.

`cuho -kripke` in các mô hình này.
:::

::: solution exr:cuho-disjunction-use
1. Nếu $\vdash_{\mathrm{i}} (p \to q) \vee (q \to p)$, thì $\vdash_{\mathrm{i}} p \to q$ hoặc $\vdash_{\mathrm{i}} q \to p$ theo @prop:cuho-disjunction. Một phép suy dẫn trực giác là một phép suy dẫn cổ điển, nên một trong hai công thức sẽ là một hằng đúng. Nhưng $p \to q$ sai khi $p$ đúng và $q$ sai, và $q \to p$ sai trong trường hợp ngược lại. Tương tự, $\neg p$ sai khi $p$ đúng và $\neg\neg p$ sai khi $p$ sai, nên $\nvdash_{\mathrm{i}} \neg p \vee \neg\neg p$.
2. Không. Công thức không phải là một phép tuyển, nên tính chất tuyển không nói gì về nó. Luật Peirce và $\neg\neg p \to p$ cần cuộc tìm kiếm của @sec:cuho-inhabitation hoặc một mô hình Kripke, chẳng hạn mô hình có hai thế giới của @sec:cuho-kripke.
:::

::: solution exr:cuho-twenty
1. Mô hình cho $(\neg q \to \neg p) \to p \to q$ là mô hình của @chk:cuho-kripke, phần 2. Mô hình cho $((p \to q) \to q) \to (q \to p) \to p$ có $w_0 \leq w_1$, với $V(w_0) = \emptyset$ và $V(w_1) = \{p\}$. Không thế giới nào cưỡng bức $q$, nên cả hai thế giới cưỡng bức $q \to p$. Không thế giới nào cưỡng bức $p \to q$, vì $w_1$ cưỡng bức $p$ và không cưỡng bức $q$, nên cả hai thế giới cưỡng bức $(p \to q) \to q$. Nhưng $w_0 \nVdash p$.
2. Trong $\lambda x_1{:}\neg\neg\neg p.\lambda x_2{:}p.x_1(\lambda x_3{:}\neg p.x_3 x_2)$, phép áp dụng $x_3 x_2$ có kiểu $\bot$, nên $\lambda x_3{:}\neg p.x_3 x_2 : \neg\neg p$, và $x_1$ áp dụng cho nó có kiểu $\bot$. Hai $\lambda$ cho $\neg\neg\neg p \to \neg p$. Trong hạng thức
$$ \lambda x_1{:}\neg\neg p \to \neg\neg q.\lambda x_2{:}\neg(p \to q).x_2(\lambda x_3{:}p.\operatorname{abort}_q(x_1(\lambda x_4{:}\neg p.x_4 x_3)(\lambda x_4{:}q.x_2(\lambda x_5{:}p.x_4)))), $$
hạng thức $\lambda x_4{:}\neg p.x_4 x_3$ có kiểu $\neg\neg p$, nên $x_1$ áp dụng cho nó có kiểu $\neg\neg q$. Hạng thức $\lambda x_5{:}p.x_4$ có kiểu $p \to q$, nên $\lambda x_4{:}q.x_2(\lambda x_5{:}p.x_4)$ có kiểu $\neg q$. Phép áp dụng của hai hạng thức này có kiểu $\bot$, abort cho $q$, và $\lambda x_3$ cho $p \to q$, mà $x_2$ được áp dụng cho nó.
3. `cuho -inhabit` tìm ra
$$ \lambda x_1{:}\neg((\neg p \to p) \to p).x_1(\lambda x_2{:}\neg p \to p.x_2(\lambda x_3{:}p.x_1(\lambda x_4{:}\neg p \to p.x_3))). $$
Dưới giả thiết $x_1$ rằng $(\neg p \to p) \to p$ bị bác bỏ, một chứng minh $x_3$ của $p$ cho chứng minh $\lambda x_4.x_3$ của công thức và do đó một mâu thuẫn; vậy $\neg p$ đúng, và $x_2$ biến nó thành $p$.
:::

::: solution exr:cuho-lean-terms
```lean
theorem syl' (p q r : Prop) : (p → q) ∧ (q → r) → p → r := fun h a => h.2 (h.1 a)
theorem orSwap (p q : Prop) : p ∨ q → q ∨ p := fun h => h.elim Or.inr Or.inl
theorem deMorgan1 (p q : Prop) : ¬(p ∨ q) → ¬p ∧ ¬q :=
  fun k => ⟨fun a => k (Or.inl a), fun b => k (Or.inr b)⟩
theorem deMorgan2 (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) :=
  fun d c => d.elim (fun n => n c.1) (fun n => n c.2)
theorem efq (p q : Prop) : p → ¬p → q := fun a n => absurd a n
theorem dne (p : Prop) : ¬¬p → p := fun h => Classical.byContradiction h
#print axioms syl'
#print axioms orSwap
#print axioms deMorgan1
#print axioms deMorgan2
#print axioms efq
#print axioms dne
```

`#print axioms` in ra rằng năm định lý đầu không phụ thuộc vào tiên đề nào. Với `dne` nó in ra `[propext, Classical.choice, Quot.sound]`. Chứng minh của `Classical.byContradiction` dùng luật bài trung, mà Lean chứng minh từ `Classical.choice`, như @sec:cuho-classical nói. Cần một tiên đề nào đó: kiểu $\neg\neg p \to p$ không có hạng thức đóng nào trong phép tính λ của chương này, như cuộc tìm kiếm và mô hình có hai thế giới chỉ ra.
:::

::: solution exr:cuho-negative-compute
1. $(p \wedge \neg q)^{\mathrm{N}} = \neg\neg p \wedge \neg\neg\neg q$, $(\neg\neg p \to p)^{\mathrm{N}} = \neg\neg\neg\neg p \to \neg\neg p$ và $(p \vee \neg p)^{\mathrm{N}} = \neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$.
2. $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_1(\lambda x_3{:}\neg\neg p.x_3 x_2)$. Ở đây $x_3 x_2 : \bot$, nên đối số của $x_1$ có kiểu $\neg\neg\neg p$.
3. Sau hai $\lambda$ mục tiêu là $\bot$, với $x_1 : \neg\neg\neg\neg p$ và $x_2 : \neg p$. Cuộc tìm kiếm thử biến mới nhất trước, và $x_2$ có một đường đi tới $\bot$ đòi $p$. Với mục tiêu $p$, các đường đi của $x_2$ và $x_1$ kết thúc tại $\bot$, nên cuộc tìm kiếm thử các abort, $x_2$ trước. Đường đi của $x_2$ lại đòi $p$, một mục tiêu lặp lại, và thất bại. Đường đi của $x_1$ đòi $\neg\neg\neg p$, và cuộc tìm kiếm thành công ở đó: nó tạo $\lambda x_3$, áp dụng $x_3$, việc này đòi $\neg p$, và tạo $\lambda x_4$. Tại mục tiêu $\bot$ với $x_4 : p$ nó thử $x_3 : \neg\neg p$ trước, việc này thất bại trên một mục tiêu lặp lại, và sau đó thử $x_2$ với đối số $x_4$. Hạng thức là $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(x_1(\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))$. Cuộc tìm kiếm trả về hạng thức đầu tiên nó tìm thấy, nên nó không bao giờ thử $x_1$ cho mục tiêu $\bot$.
:::

::: solution exr:cuho-stable-facts
1. $\lambda k{:}\neg\neg(C \wedge D).\lambda n{:}\neg C.k(\lambda x{:}C \wedge D.n(\operatorname{fst} x))$.
2. $\lambda k{:}\neg\neg(C \to D).\lambda c{:}C.\lambda n{:}\neg D.k(\lambda f{:}C \to D.n(f c))$.
3. $\lambda h{:}\neg\neg C \wedge \neg\neg D.\lambda n{:}\neg(C \wedge D).\operatorname{fst} h(\lambda c{:}C.\operatorname{snd} h(\lambda d{:}D.n \langle c, d \rangle))$.

Trong mỗi hạng thức, phép áp dụng trong cùng có kiểu $\bot$. Với $C = p$ và $D = q$, `TypeOf` kiểm tra ba hạng thức.
:::

::: solution exr:cuho-glue
1. Quy nạp theo $A$. Các trường hợp biến, $\bot$, $\wedge$ và $\vee$ chỉ xét thế giới $v$, hoặc suy ra từ giả thiết quy nạp. Với $A \to B$, các thế giới $u \geq v$ của $K$ đều nằm trong $K_w$, vì $u \geq v \geq w$, và chúng là các thế giới $u \geq v$ của $K_w$. Vậy mệnh đề cho $\to$ đặt cùng một câu hỏi trong cả hai mô hình, và giả thiết quy nạp cho cùng các câu trả lời cho $A$ và $B$.
2. Theo @thm:cuho-kripke-complete có một mô hình hữu hạn với một thế giới $w_1 \nVdash A$, và theo phần 1 mô hình $K_{w_1}$ là hữu hạn, có gốc $w_1$, và $w_1 \nVdash A$ trong nó. Đây là $K_1$, và $K_2$ có được theo cùng cách. Cho $K$ có các thế giới của $K_1$, của $K_2$ và $r$, với các thứ tự của $K_1$ và $K_2$, và với $r \leq u$ cho mỗi thế giới $u$. Đây là một thứ tự bộ phận, và $V$ đơn điệu, vì $V(r)$ rỗng. Các thế giới ở trên $r_1$ trong $K$ là các thế giới của $K_1$, nên theo phần 1, $r_1 \nVdash A$ trong $K$. Nếu $r \Vdash A$, thì $r_1 \Vdash A$ theo @lem:cuho-persistence, điều này sai. Vậy $r \nVdash A$, tương tự $r \nVdash B$, và do đó $r \nVdash A \vee B$.
3. Theo @prop:cuho-kripke-sound, mọi thế giới của mọi mô hình cưỡng bức một công thức suy dẫn được. Vậy $\nvdash_{\mathrm{i}} A \vee B$. Điều này chứng minh @prop:cuho-disjunction ở dạng: nếu $\vdash_{\mathrm{i}} A \vee B$, thì $\vdash_{\mathrm{i}} A$ hoặc $\vdash_{\mathrm{i}} B$.
:::

::: solution exr:cuho-unravel
1. Một dãy trong $T$ là một xích $w_0 < \dots < w_k$ gồm các thế giới khác nhau, nên $k < |W|$, và $T$ hữu hạn. Quan hệ “là một đoạn đầu của” là một thứ tự bộ phận. Các dãy ở dưới một dãy là các đoạn đầu của nó, chúng tạo thành một xích, và $(w)$ là một đoạn đầu của mỗi dãy, nên thứ tự là một cây với gốc $(w)$. Nếu $s$ là một đoạn đầu của $s'$, thế giới cuối cùng của $s$ là $\leq$ thế giới cuối cùng của $s'$, nên ánh xạ $V$ của $T$ đơn điệu.
2. Quy nạp theo $A$. Cho $s$ có thế giới cuối cùng $u$. Các trường hợp khác $\to$ là trực tiếp. Cho $u \Vdash A \to B$ trong $K$, và cho $s' \geq s$ cưỡng bức $A$ trong $T$. Thế giới cuối cùng $u'$ của $s'$ là $\geq u$ và cưỡng bức $A$ theo giả thiết quy nạp, nên nó cưỡng bức $B$, và $s' \Vdash B$. Ngược lại, cho $s \Vdash A \to B$ trong $T$, và cho $v \geq u$ cưỡng bức $A$ trong $K$. Nếu $v = u$, lấy $s' = s$; nếu không thì $u < v$, và $s'$ là $s$ theo sau bởi $v$. Trong cả hai trường hợp $s' \geq s$ và $s'$ cưỡng bức $A$ theo giả thiết quy nạp, nên $s' \Vdash B$ và $v \Vdash B$.
3. Nếu $w \nVdash A$ trong $K$, thì $(w) \nVdash A$ trong $T$ theo phần 2, và $T$ là một cây hữu hạn.
:::

::: solution exr:cuho-glivenko
1. Quy nạp theo $A$. Thế giới $v \geq w$ duy nhất là $w$, nên $w \Vdash B \to C$ đúng khi và chỉ khi $w \Vdash B$ kéo theo $w \Vdash C$, đó là bảng chân trị của $\to$. Các trường hợp khác là các bảng chân trị của $\wedge$ và $\vee$, và $\bot$ sai.
2. Bắt đầu tại $w$, và chừng nào còn một thế giới nào đó ở thực sự phía trên thế giới hiện tại, đi tới một thế giới như vậy. Các thế giới trên đường đi khác nhau, nên cuộc đi dừng sau ít hơn $|W|$ bước, tại một thế giới tối đại ở trên $w$.
3. Giả sử $\nvdash_{\mathrm{i}} \neg\neg A$. Theo @thm:cuho-kripke-complete một mô hình hữu hạn nào đó có một thế giới $w \nVdash \neg\neg A$, nên một $v \geq w$ nào đó cưỡng bức $\neg A$. Cho $u$ là một thế giới tối đại ở trên $v$. Khi đó $u \Vdash \neg A$ theo tính bền vững, nên $u \nVdash A$, và theo phần 1 công thức $A$ sai dưới phép gán giá trị $V(u)$. Vậy $A$ không phải là một hằng đúng.
4. Với $A = \neg\neg p \to p$, Glivenko cho $\neg\neg(\neg\neg p \to p)$, và bản dịch là $\neg\neg\neg\neg p \to \neg\neg p$. Với $A = p \vee \neg p$, Glivenko cho $\neg\neg(p \vee \neg p)$, và bản dịch là $\neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$. Glivenko đặt một phủ định kép trước toàn bộ công thức, còn bản dịch đặt các phủ định kép tại các biến và các phép tuyển. Với logic bậc nhất chỉ bản dịch có tác dụng: với định lý cổ điển $\forall x.(P x \vee \neg P x)$, công thức $\neg\neg \forall x.(P x \vee \neg P x)$ không suy dẫn được theo lối trực giác, còn bản dịch của Gödel và Gentzen mở rộng được với $(\forall x.A)^{\mathrm{N}} = \forall x.A^{\mathrm{N}}$.
:::

::: solution exr:cuho-linear
1. Cho $w$ là một thế giới, và giả sử $w \nVdash p \to q$ và $w \nVdash q \to p$. Khi đó một $v \geq w$ nào đó cưỡng bức $p$ và không cưỡng bức $q$, và một $u \geq w$ nào đó cưỡng bức $q$ và không cưỡng bức $p$. Thứ tự là tuyến tính, nên $v \leq u$ hoặc $u \leq v$. Nếu $v \leq u$, thì $u \Vdash p$ theo tính bền vững, điều này sai. Nếu $u \leq v$, thì $v \Vdash q$, điều này sai. Vậy $w$ cưỡng bức một trong hai phép kéo theo.
2. Cho $w \nVdash \neg p$. Khi đó một $v \geq w$ nào đó cưỡng bức $p$. Với mỗi $u \geq w$, mô hình có một thế giới $t$ ở trên $u$ và $v$, và $t \Vdash p$ theo tính bền vững, nên $u \nVdash \neg p$. Vậy không thế giới nào ở trên $w$ cưỡng bức $\neg p$, và $w \Vdash \neg\neg p$.
3. Mô hình bên trái là tuyến tính, và do đó có hướng. Mô hình ở giữa và mô hình bên phải không tuyến tính và không có hướng, vì hai thế giới phía trên của chúng không có thế giới chung nào ở trên chúng. Mô hình ở giữa bác bỏ $\neg p \vee \neg\neg p$, nên theo phần 2 nó không thể có hướng.
:::

::: solution exr:cuho-howard1980
1. Trong mỗi quy tắc, $x$ là một biến cá thể và $t$ là một hạng thức của ngôn ngữ:
$$ \dfrac{\Gamma \vdash M : A}{\Gamma \vdash \lambda x.M : \forall x.A}\ {\forall}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : \forall x.A}{\Gamma \vdash M t : A[x := t]}\ {\forall}\mathrm{E} $$
$$ \dfrac{\Gamma \vdash M : A[x := t]}{\Gamma \vdash \langle t, M \rangle : \exists x.A}\ {\exists}\mathrm{I} \qquad \dfrac{\Gamma \vdash M : \exists x.A \quad \Gamma, y : A \vdash N : C}{\Gamma \vdash \operatorname{let} \langle x, y \rangle = M \operatorname{in} N : C}\ {\exists}\mathrm{E} $$
Trong ${\forall}\mathrm{I}$, $x$ không tự do trong các công thức của $\Gamma$. Trong ${\exists}\mathrm{E}$, $x$ không tự do trong $C$ hay trong các công thức của $\Gamma$. Đây là các điều kiện biến riêng.
2. Các đường vòng là $(\lambda x.M) t \to M[x := t]$, loại $\forall$, và $\operatorname{let} \langle x, y \rangle = \langle t, M \rangle \operatorname{in} N \to N[x := t][y := M]$, loại $\exists$. Một phép loại bỏ của một $\operatorname{let}$ cho một phép chuyển giao hoán, như với case. Các chứng minh dùng một bổ đề: nếu $\Gamma \vdash M : A$, thì $\Gamma[x := t] \vdash M[x := t] : A[x := t]$, trong đó $\Gamma[x := t]$ đặt $t$ thay cho $x$ trong mỗi công thức của $\Gamma$. Bổ đề đúng theo quy nạp trên phép suy dẫn, vì mỗi quy tắc vẫn là một quy tắc sau khi đặt $t$ thay cho $x$. Với $\forall$, $x$ không tự do trong $\Gamma$, nên tiền đề $\Gamma \vdash M : A$ của ${\forall}\mathrm{I}$ và bổ đề cho $\Gamma \vdash M[x := t] : A[x := t]$. Với $\exists$, bổ đề áp dụng cho $\Gamma, y : A \vdash N : C$ cho $\Gamma, y : A[x := t] \vdash N[x := t] : C$, vì $x$ không tự do trong $\Gamma$ hay $C$, và @prop:stlc-substitution với $\Gamma \vdash M : A[x := t]$ cho $\Gamma \vdash N[x := t][y := M] : C$.
3. Một chứng minh $M$ của $\forall x.A$ là một hàm đưa một hạng thức $t$ tới một chứng minh của $A[x := t]$, và kiểu của kết quả thay đổi theo đối số. Đây là kiểu của các hàm phụ thuộc, kiểu $\Pi$ của Chương 7. Một chứng minh $\langle t, M \rangle$ của $\exists x.A$ là một cặp trong đó kiểu $A[x := t]$ của phần thứ hai phụ thuộc vào phần thứ nhất, kiểu $\Sigma$ của Chương 7. Trong Lean, `∀ x, A x` là một kiểu $\Pi$, và hàm tạo `Exists.intro` của `∃ x, A x` nhận một cặp như vậy.
:::

::: solution exr:cuho-statman1979
Với một phép gán giá trị $v$ cho các biến bị ràng buộc ở trên một lần xuất hiện $\varphi$, cho $\Delta_v$ chứa $t_p$ nếu $v(p)$ đúng và $f_p$ nếu $v(p)$ sai. Các biến này bao gồm các biến tự do của $\varphi$. Ta chứng minh rằng $\varphi$ đúng dưới $v$ khi và chỉ khi $\Gamma, \Delta_v \vdash_{\mathrm{i}} a_\varphi$, bằng quy nạp theo $\varphi$. Với $\varphi = \Phi$, $\Delta_v$ rỗng, và đây là khẳng định cần chứng minh.

Nếu $\varphi$ đúng dưới $v$: với một biến $p$, $t_p \in \Delta_v$, và công thức $t_p \to a_\varphi$ cho $a_\varphi$; $\neg p$ cũng vậy với $f_p$. Với $\psi \wedge \chi$ và $\psi \vee \chi$, dùng giả thiết quy nạp và các công thức của trường hợp đó. Với $\forall p.\psi$, $\psi$ đúng dưới $v$ với $p$ đúng và với $p$ sai, nên giả thiết quy nạp cho $\Gamma, \Delta_v, t_p \vdash a_\psi$ và $\Gamma, \Delta_v, f_p \vdash a_\psi$. Khi đó ${\to}\mathrm{I}$ cho $t_p \to a_\psi$ và $f_p \to a_\psi$, và công thức của trường hợp đó cho $a_\varphi$. Với $\exists p.\psi$, một trong hai là đủ.

Nếu $\Gamma, \Delta_v \vdash a_\varphi$: theo @thm:cuho-normalization có một hạng thức chuẩn tắc của $a_\varphi$. Kiểu là một nguyên tử và không có $\wedge$, $\vee$ hay $\bot$, nên theo @lem:cuho-normal-shape hạng thức là một xương sống $x\,N_1 \cdots N_k$, và đường đi trong kiểu của $x$ kết thúc tại $a_\varphi$. Một đường đi của một phép kéo theo kết thúc tại chính phép kéo theo đó hoặc tại vế phải của một trong các mũi tên của nó. Nguyên tử $a_\varphi$ là nguyên tử cuối cùng chỉ của các công thức của $\Gamma$ cho lần xuất hiện $\varphi$, và nó xuất hiện trong các công thức khác chỉ ở bên trái một mũi tên. Vậy $x$ là một trong các công thức cho $\varphi$, và các $N_i$ là các đối số của nó. Nếu $\varphi = p$, thì $N_1$ là một hạng thức của $t_p$. Không công thức nào của $\Gamma$ kết thúc bằng $t_p$, nên đầu của $N_1$ nằm trong $\Delta_v$, và $t_p \in \Delta_v$: $p$ đúng. Trường hợp $\neg p$ cũng vậy. Với $\wedge$ và $\vee$, các đối số cho các hạng thức của $a_\psi$, hoặc của $a_\chi$, hoặc của cả hai, và giả thiết quy nạp áp dụng được. Với $\forall p.\psi$, các đối số có các kiểu $t_p \to a_\psi$ và $f_p \to a_\psi$. Áp dụng cho một biến mới, chúng cho $\Gamma, \Delta_v, t_p \vdash a_\psi$ và $\Gamma, \Delta_v, f_p \vdash a_\psi$. Vì $p$ bị ràng buộc một lần, $\Delta_v$ không có $t_p$ cũng không có $f_p$, nên đây là các tập $\Delta$ của hai phép gán giá trị mở rộng $v$. Giả thiết quy nạp nói rằng $\psi$ đúng dưới cả hai, nên $\varphi$ đúng. Trường hợp $\exists p.\psi$ cũng vậy với một đối số.

Tập $\Gamma$ có nhiều nhất hai công thức cho mỗi lần xuất hiện của một công thức con, mỗi công thức có nhiều nhất năm nguyên tử. Do đó công thức $C_1 \to \dots \to C_m \to a_\Phi$, với các công thức $C_i$ của $\Gamma$, có kích thước tuyến tính theo kích thước của $\Phi$. Công thức này có cư dân khi và chỉ khi $\Phi$ đúng. Mỗi công thức Boole có lượng từ có thể được đưa về dạng của bài tập trong thời gian đa thức, bằng cách đổi tên các biến bị ràng buộc và đẩy $\neg$ vào trong. Giá trị chân lý của các công thức Boole có lượng từ là PSPACE-đầy đủ, nên bài toán cư trú cho $\to$ là PSPACE-khó.
:::
