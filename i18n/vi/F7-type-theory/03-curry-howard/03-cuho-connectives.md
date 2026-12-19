---
title: Hội, tuyển và mâu thuẫn
source: content/F7-type-theory/03-curry-howard/03-cuho-connectives.md
source_hash: "c580ae50"
translator: agent
reviewed_by: ""
---

Mục này thêm các phép nối khác vào sự tương ứng. Mỗi quy tắc của F2 cho $\wedge$, $\vee$ và $\bot$ trở thành một cách dựng hạng thức của Chương 2, với $\bot$ là một kiểu không có hàm tạo, và chứng minh của @thm:cuho-curry-howard vẫn đi qua với một trường hợp cho mỗi quy tắc. Lean viết cùng các hạng thức đó với các tên mà F4 đã dùng.

## Các quy tắc là các cách dựng hạng thức

Các quy tắc của F2 (@def:pnd-rule) là các quy tắc của @fig:pnd-rule-chart, và các quy tắc định kiểu của các tích và các tổng là các quy tắc của @sec:stlc-rules. Nếu ta viết $A \wedge B$ thay cho $A \times B$ và $A \vee B$ thay cho $A + B$, thì mỗi quy tắc của logic là một quy tắc định kiểu đã xóa các hạng thức:

| Quy tắc của F2 | Hạng thức của kết luận | Các tiền đề cho |
| --- | --- | --- |
| giả thiết $A$ có nhãn $n$ | $x_n$ | |
| ${\to}\mathrm{I}^{n}$ | $\lambda x_n{:}A.M$ | $M : B$ |
| ${\to}\mathrm{E}$ | $M N$ | $M : A \to B$, $N : A$ |
| ${\wedge}\mathrm{I}$ | $\langle M, N \rangle$ | $M : A$, $N : B$ |
| ${\wedge}\mathrm{E}$, trái | $\operatorname{fst} M$ | $M : A \wedge B$ |
| ${\wedge}\mathrm{E}$, phải | $\operatorname{snd} M$ | $M : A \wedge B$ |
| ${\vee}\mathrm{I}$, trái | $\operatorname{inl}_B M$ | $M : A$ |
| ${\vee}\mathrm{I}$, phải | $\operatorname{inr}_A M$ | $M : B$ |
| ${\vee}\mathrm{E}^{m,n}$ | $\operatorname{case} M \operatorname{of} \operatorname{inl} x_m \Rightarrow N_1 \mid \operatorname{inr} x_n \Rightarrow N_2$ | $M : A \vee B$, $N_1 : C$, $N_2 : C$ |
| ${\bot}\mathrm{E}$ | $\operatorname{abort}_A M$ | $M : \bot$ |
| RAA | không có | |

Quy tắc ${\vee}\mathrm{E}$ rút bỏ hai tập giả thiết: các giả thiết của $A$ có nhãn $m$ trong phép suy dẫn của $C$ thứ nhất, và các giả thiết của $B$ có nhãn $n$ trong phép suy dẫn thứ hai. Hạng thức case ràng buộc hai biến theo cùng cách, $x_m$ trong $N_1$ và $x_n$ trong $N_2$. Đây là cách đọc BHK của một chứng minh của $A \vee B$ đang vận hành: một hạng thức case nhìn xem chứng minh $M$ cho vế nào, và đi tiếp với nhánh cho vế đó.

Kiểu $\bot$ không có cách dựng hạng thức riêng và không có phép rút gọn nào tạo ra nó. Nó là kiểu rỗng. Hạng thức $\operatorname{abort}_A M$ nói rằng một chứng minh $M$ của $\bot$ có thể biến thành một chứng minh của một công thức $A$ bất kỳ; vì $\bot$ không có hạng thức đóng, như @sec:cuho-normalization chứng minh, điều này không bao giờ xảy ra trong một ngữ cảnh rỗng. Một phủ định $\neg A$ là kiểu $A \to \bot$ của các hàm vào kiểu rỗng: một chứng minh của $\neg A$ biến mỗi chứng minh của $A$ thành một chứng minh của $\bot$, và vì thế chỉ ra rằng không có chứng minh nào của $A$.

RAA không có cách dựng hạng thức. Không hạng thức nào của phép tính có kiểu đơn giản có kiểu $\neg\neg p \to p$, và @sec:cuho-inhabitation và @sec:cuho-kripke chứng minh điều này theo hai cách. @sec:cuho-classical nói một hạng thức cho RAA sẽ phải làm gì.

## Các trường hợp của chứng minh

Chứng minh của @prop:cuho-proof-to-term trong @sec:cuho-correspondence đã cho các trường hợp của phép kéo theo. Các trường hợp mới đi theo bảng, và ta cho hai trường hợp trong số đó.

Nếu $D$ kết thúc bằng ${\vee}\mathrm{E}^{m,n}$, các phép suy dẫn tiền đề $D_0$ của $A \vee B$, $D_1$ của $C$ và $D_2$ của $C$ cho các hạng thức $M$, $N_1$ và $N_2$ theo giả thiết quy nạp. Các giả thiết mở của $D_1$ có nhãn $m$ có công thức $A$, nên $N_1$ được định kiểu trong ngữ cảnh $\Delta, x_m : A$, và $N_2$ theo cùng cách trong $\Delta, x_n : B$. Phép làm yếu và quy tắc định kiểu cho case cho $\Delta \vdash \operatorname{case} M \operatorname{of} \operatorname{inl} x_m \Rightarrow N_1 \mid \operatorname{inr} x_n \Rightarrow N_2 : C$. Theo chiều ngược lại, một hạng thức case trở thành quy tắc ${\vee}\mathrm{E}$ với các nhãn của hai biến ràng buộc của nó.

Nếu $D$ kết thúc bằng ${\bot}\mathrm{E}$ với kết luận $A$, phép suy dẫn tiền đề của $\bot$ cho $\Delta \vdash M : \bot$, và quy tắc ${\bot}\mathrm{E}$ cho hạng thức cho $\Delta \vdash \operatorname{abort}_A M : A$. Các trường hợp của ${\wedge}\mathrm{I}$, ${\wedge}\mathrm{E}$ và ${\vee}\mathrm{I}$ không có việc rút bỏ và đi như trường hợp của ${\to}\mathrm{E}$. Vậy @prop:cuho-proof-to-term và @thm:cuho-curry-howard đúng cho mọi phép nối: $\Gamma \vdash_{\mathrm{i}} A$ khi và chỉ khi $A$ có một hạng thức chứng minh trong một ngữ cảnh gồm các công thức của $\Gamma$.

## Ba lần trích xuất

Gói F2 viết các quy tắc là `andI`, `andE1`, `andE2`, `orI1`, `orI2`, `orE` và `botE`, và `Extract` có một trường hợp cho mỗi quy tắc. Đây là ba phép suy dẫn theo định dạng đó và các hạng thức mà `Extract` cho:

```text
(impI 1 {(p ∨ q) → (q ∨ p)} (orE 2 3 {q ∨ p} (hyp 1 {p ∨ q})
  (orI2 {q ∨ p} (hyp 2 {p})) (orI1 {q ∨ p} (hyp 3 {q}))))
λx1:p ∨ q.case x1 of inl x2 ⇒ inr[q] x2 | inr x3 ⇒ inl[p] x3 : p ∨ q → q ∨ p

(impI 1 {((p → q) ∧ (q → r)) → (p → r)} (impI 2 {p → r} (impE {r}
  (andE2 {q → r} (hyp 1 {(p → q) ∧ (q → r)}))
  (impE {q} (andE1 {p → q} (hyp 1 {(p → q) ∧ (q → r)})) (hyp 2 {p})))))
λx1:(p → q) ∧ (q → r).λx2:p.snd x1 (fst x1 x2) : (p → q) ∧ (q → r) → p → r

(impI 1 {p → (¬p → q)} (impI 2 {¬p → q} (botE {q} (impE {⊥} (hyp 2 {¬p}) (hyp 1 {p})))))
λx1:p.λx2:¬p.abort[q] (x2 x1) : p → ¬p → q
```

Hạng thức thứ nhất là hàm đổi chỗ của Chương 2 trên một tổng, với các nhãn $2$ và $3$ của ${\vee}\mathrm{E}$ làm tên của các biến ràng buộc. Hạng thức thứ hai đọc là: cho một cặp $x_1$ gồm một chứng minh của $p \to q$ và một chứng minh của $q \to r$, và một chứng minh $x_2$ của $p$, áp dụng nửa thứ nhất cho $x_2$, và nửa thứ hai cho kết quả. Hạng thức thứ ba là quy tắc ex falso quodlibet của F2 dưới dạng một hạng thức: $x_2$ áp dụng cho $x_1$ là một chứng minh của $\bot$, và abort biến nó thành một chứng minh của $q$.

## Cùng các hạng thức trong Lean

F4 đọc các mệnh đề như các kiểu (@def:typ-propositions-as-types) và lưu mỗi chứng minh dưới dạng một hạng thức (@def:tac-proof-term). Các hạng thức là các hạng thức của bảng, dưới các tên khác. Trong Lean, `A ∧ B` là cấu trúc `And A B` với hàm tạo `And.intro` và các phép chiếu `And.left` và `And.right`, viết là `h.1` và `h.2`; `A ∨ B` là `Or A B` với các hàm tạo `Or.inl` và `Or.inr` và hàm khử `Or.elim`; `False` không có hàm tạo và có hàm khử `False.elim`; và `¬A` được định nghĩa là `A → False`. Các lệnh

```lean
#check @And.intro
#check @Or.elim
#check @False.elim
#check @absurd
```

in ra kiểu của các cách dựng hạng thức này:

```text
@And.intro : ∀ {a b : Prop}, a → b → a ∧ b
@Or.elim : ∀ {a b c : Prop}, a ∨ b → (a → c) → (b → c) → c
@False.elim : {C : Sort u_1} → False → C
@absurd : {a : Prop} → {b : Sort u_1} → a → ¬a → b
```

`Or.elim h f g` là hạng thức case với hai nhánh cho dưới dạng các hàm, và `absurd a na` là hạng thức $\operatorname{abort}_B(na\,a)$ của lần trích xuất thứ ba. Ba hạng thức ở trên, và hạng thức của $\neg\neg(A \vee \neg A)$ từ @sec:cuho-bhk, là các hạng thức Lean với các tên này:

```lean
variable (A B C : Prop)
example : A ∨ B → B ∨ A := fun h => h.elim (fun a => Or.inr a) (fun b => Or.inl b)
example : (A → B) ∧ (B → C) → A → C := fun h a => h.2 (h.1 a)
example : A → ¬A → B := fun a na => absurd a na
example : ¬¬(A ∨ ¬A) := fun k => k (Or.inr (fun a => k (Or.inl a)))
```

Lean kiểm tra từng hạng thức. Lean không cần các kiểu trên các biến ràng buộc, vì nó lấy chúng từ kiểu sau dấu hai chấm, và nó không cần các kiểu trên `Or.inl` và `Or.inr`, vì nó lấy nửa còn thiếu của tổng từ kiểu được chờ đợi. Khi kiểm tra dưới dạng `(fun h a => h.2 (h.1 a) : ∀ {A B C : Prop}, (A → B) ∧ (B → C) → A → C)`, hạng thức thứ hai được in ra là `fun {A B C} h a => h.right (h.left a)`: Lean thêm ba mệnh đề làm các đối số, và viết các phép chiếu bằng tên của chúng.

Các kiểu `And`, `Or` và `False` không được cài sẵn trong Lean. Chúng là các kiểu quy nạp, được định nghĩa trong thư viện bằng các phương tiện của Chương 8, và các hàm khử của chúng là các recursor của chương đó. Vậy trong Lean bảng không phải là một sự tương ứng giữa hai hệ: logic là một phần của lý thuyết kiểu, như F4 đã nói. Một định lý lưu hạng thức của nó, và `#print` cho thấy hạng thức đó. Với `theorem syl : (A → B) → (B → C) → A → C := fun f g a => g (f a)`, `#print syl` cho `fun A B C f g a => g (f a)`, và `#print axioms syl` nói rằng nó không phụ thuộc vào tiên đề nào.

::: check chk:cuho-connectives
1. Cho hạng thức chứng minh của phép suy dẫn `(impI 1 {(p ∧ q) → p} (andE1 {p} (hyp 1 {p ∧ q})))`.
2. Cho một hạng thức đóng có kiểu $(p \vee q \to r) \to (p \to r) \wedge (q \to r)$.
3. Trong Lean, trong số `h.1`, `Or.inl`, `False.elim` bạn sẽ dùng cái nào cho ${\vee}\mathrm{I}$ trái, và cái nào cho ${\bot}\mathrm{E}$?
:::
