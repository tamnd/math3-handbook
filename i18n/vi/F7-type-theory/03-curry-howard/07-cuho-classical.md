---
title: Logic cổ điển và điều khiển
source: content/F7-type-theory/03-curry-howard/07-cuho-classical.md
source_hash: "855e38d3"
translator: agent
reviewed_by: ""
---

Logic trực giác là một phần của logic cổ điển: nó có ít định lý hơn. Mục này chỉ ra rằng nó cũng có thể được đọc theo chiều ngược lại, như một logic chứa logic cổ điển thông qua một phép dịch. Sau đó mục này nói một hạng thức chứng minh cho RAA sẽ phải làm gì, và Lean làm gì thay vào đó.

## Phép dịch phủ định kép

Theo lối cổ điển $\neg\neg A$ và $A$ là tương đương, nhưng theo lối trực giác $\neg\neg A$ yếu hơn: nó nói rằng $A$ không thể bị bác bỏ, không nói rằng có một phép dựng cho $A$. Phép dịch đặt các phủ định kép vào một công thức tại những chỗ mà lập luận cổ điển cần chúng.

::: definition def:cuho-negative (Phép dịch âm)
**Phép dịch âm** $A^{\mathrm{N}}$ của một công thức $A$ được định nghĩa bằng quy nạp theo $A$:
$$ p^{\mathrm{N}} = \neg\neg p, \qquad \bot^{\mathrm{N}} = \bot, \qquad (A \wedge B)^{\mathrm{N}} = A^{\mathrm{N}} \wedge B^{\mathrm{N}}, \qquad (A \to B)^{\mathrm{N}} = A^{\mathrm{N}} \to B^{\mathrm{N}}, \qquad (A \vee B)^{\mathrm{N}} = \neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}}). $$
Với một tập $\Gamma$ các công thức, $\Gamma^{\mathrm{N}}$ là tập các bản dịch của các công thức của nó.
:::

Phép dịch giữ nguyên $\wedge$ và $\to$ và không có $\vee$ trong kết quả. Một phép tuyển trở thành phát biểu rằng hai vế không thể cùng bị bác bỏ, đó là nghĩa cổ điển của $\vee$ mà không khẳng định vế nào đúng. Vì $\neg A$ là $A \to \bot$, $(\neg A)^{\mathrm{N}} = \neg A^{\mathrm{N}}$. Gödel và Gentzen tìm ra phép dịch một cách độc lập năm 1933, và Kolmogorov đã cho một phép dịch cùng loại năm 1925 [@sorensen2006]. Gói tính nó:

```go file=examples/F7/cuho/kripke.go region=cuho-negative
// Negative gives the double negation translation of Gödel and Gentzen: p becomes ¬¬p, ⊥ stays, ∧ and → are kept,
// and A ∨ B becomes ¬(¬A' ∧ ¬B'), where A' and B' are the translations of A and B.
func Negative(a *Prop) *Prop {
    switch a.Kind {
    case Atom:
        return Not(Not(a))
    case Bot:
        return a
    case Imp:
        return Im(Negative(a.A), Negative(a.B))
    case And:
        return Cj(Negative(a.A), Negative(a.B))
    }
    return Not(Cj(Not(Negative(a.A)), Not(Negative(a.B))))
}
```

Bản dịch của luật bài trung $p \vee \neg p$ là $\neg(\neg\neg\neg p \wedge \neg\neg\neg\neg p)$, và cuộc tìm kiếm của @sec:cuho-inhabitation tìm ra hạng thức
$$ \lambda x_1{:}\neg\neg\neg p \wedge \neg\neg\neg\neg p.\operatorname{fst} x_1 (\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(\operatorname{snd} x_1 (\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))). $$
Bản dịch của $\neg\neg p \to p$ là $\neg\neg\neg\neg p \to \neg\neg p$, với hạng thức $\lambda x_1{:}\neg\neg\neg\neg p.\lambda x_2{:}\neg p.x_2(\operatorname{abort}_p(x_1(\lambda x_3{:}\neg\neg p.x_3(\lambda x_4{:}p.x_2 x_4))))$, và `ExampleNegative` kiểm tra rằng bản dịch $((\neg\neg p \to \neg\neg q) \to \neg\neg p) \to \neg\neg p$ của luật Peirce cũng có cư dân.

Bước làm cho phép dịch hoạt động là một bổ đề về phủ định kép. Một công thức $B$ là *ổn định* nếu $\vdash_{\mathrm{i}} \neg\neg B \to B$.

::: lemma lem:cuho-stable (Tính ổn định)
Với mọi công thức $A$, bản dịch $A^{\mathrm{N}}$ là ổn định.
:::

::: proof
Bằng quy nạp theo $A$. Ta dùng ba sự kiện có hạng thức ngắn: $\vdash_{\mathrm{i}} \neg\neg\neg C \to \neg C$, bởi $\lambda k.\lambda c.k(\lambda j.j\,c)$; $\vdash_{\mathrm{i}} \neg\neg(C \wedge D) \to \neg\neg C$, và tương tự cho $D$; và $\vdash_{\mathrm{i}} \neg\neg(C \to D) \to C \to \neg\neg D$.

Với một biến, $p^{\mathrm{N}} = \neg\neg p$ là một phủ định, và mọi phủ định $\neg C$ đều ổn định theo sự kiện thứ nhất, với $\neg\neg\neg\neg p \to \neg\neg p$ là trường hợp $C = \neg p$. Bản dịch của một phép tuyển cũng là một phủ định, nên nó ổn định. Với $\bot$, hạng thức $\lambda k{:}\neg\neg\bot.k(\lambda x{:}\bot.x)$ có kiểu $\neg\neg\bot \to \bot$. Với $A \wedge B$, từ $\neg\neg(A^{\mathrm{N}} \wedge B^{\mathrm{N}})$ sự kiện thứ hai cho $\neg\neg A^{\mathrm{N}}$ và $\neg\neg B^{\mathrm{N}}$, và giả thiết quy nạp cho $A^{\mathrm{N}}$ và $B^{\mathrm{N}}$. Với $A \to B$, từ $\neg\neg(A^{\mathrm{N}} \to B^{\mathrm{N}})$ và $A^{\mathrm{N}}$ sự kiện thứ ba cho $\neg\neg B^{\mathrm{N}}$, và giả thiết quy nạp cho $B^{\mathrm{N}}$; sau đó ${\to}\mathrm{I}$ cho phép kéo theo.
:::

::: proposition prop:cuho-double-negation (Phép dịch phủ định kép)
$\Gamma \vdash A$ trong logic cổ điển khi và chỉ khi $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$.
:::

::: proof
Nếu $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$, thì $\Gamma^{\mathrm{N}} \vdash A^{\mathrm{N}}$ trong logic cổ điển. Theo lối cổ điển mỗi công thức tương đương với bản dịch của nó, bằng quy nạp theo công thức, vì $\neg\neg p$ tương đương với $p$ và $\neg(\neg B \wedge \neg C)$ với $B \vee C$. Vậy phép cắt với $\Gamma \vdash B^{\mathrm{N}}$ cho mỗi $B \in \Gamma$ và với $A^{\mathrm{N}} \vdash A$ cho $\Gamma \vdash A$.

Ngược lại, ta chỉ ra bằng quy nạp theo một phép suy dẫn cổ điển của $A$ từ $\Gamma$ rằng $\Gamma^{\mathrm{N}} \vdash_{\mathrm{i}} A^{\mathrm{N}}$. Mỗi quy tắc cho $\wedge$ và $\to$ dịch thành cùng quy tắc đó, vì phép dịch giữ nguyên các phép nối này. Một giả thiết dịch thành một giả thiết. Với ${\bot}\mathrm{E}$, ${\bot}\mathrm{E}$ cho $A^{\mathrm{N}}$ từ $\bot^{\mathrm{N}} = \bot$. Ba quy tắc còn lại cần thêm công sức.

${\vee}\mathrm{I}$: từ $A^{\mathrm{N}}$, hạng thức $\lambda k.\operatorname{fst} k\,a$, với $a$ là chứng minh cho trước của $A^{\mathrm{N}}$, chứng minh $\neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}})$. Quy tắc phải dùng $\operatorname{snd}$.

${\vee}\mathrm{E}$: ta có $\neg(\neg A^{\mathrm{N}} \wedge \neg B^{\mathrm{N}})$, và $C^{\mathrm{N}}$ từ $\Gamma^{\mathrm{N}}$ cùng với $A^{\mathrm{N}}$ và cùng với $B^{\mathrm{N}}$. Theo @lem:cuho-stable chỉ cần suy dẫn ra $\neg\neg C^{\mathrm{N}}$. Giả sử $\neg C^{\mathrm{N}}$. Khi đó có $\neg A^{\mathrm{N}}$, vì từ $A^{\mathrm{N}}$ ta được $C^{\mathrm{N}}$ và vì thế $\bot$; theo cùng cách có $\neg B^{\mathrm{N}}$; và cặp của hai cái này mâu thuẫn với tiền đề thứ nhất. Vậy ${\to}\mathrm{I}$ cho $\neg\neg C^{\mathrm{N}}$.

RAA: ta có $\bot$ từ $\Gamma$ cùng với $\neg A$, nên theo giả thiết quy nạp có $\bot$ từ $\Gamma^{\mathrm{N}}$ cùng với $(\neg A)^{\mathrm{N}} = \neg A^{\mathrm{N}}$. Khi đó ${\to}\mathrm{I}$ cho $\neg\neg A^{\mathrm{N}}$, và @lem:cuho-stable cho $A^{\mathrm{N}}$.
:::

Mệnh đề nhúng logic cổ điển vào logic trực giác: một định lý cổ điển $A$ trở thành định lý trực giác $A^{\mathrm{N}}$, và không mất gì cả. Theo nghĩa này logic trực giác phân biệt nhiều hơn logic cổ điển: nó có thể phát biểu cả $A$ lẫn $A^{\mathrm{N}}$, hai điều mà logic cổ điển không phân biệt được. Một hệ quả: nếu logic cổ điển chứng minh được $\bot$, thì logic trực giác sẽ chứng minh được $\bot^{\mathrm{N}} = \bot$, điều mà @prop:cuho-consistency loại trừ. Vậy định lý chuẩn hóa cũng chứng minh logic cổ điển là phi mâu thuẫn.

`TestNegative` kiểm tra mệnh đề trên 300 công thức ngẫu nhiên có $\vee$: bản dịch có một hạng thức, theo cuộc tìm kiếm của @sec:cuho-inhabitation, đúng khi công thức là một hằng đúng. Theo định lý đầy đủ của F2 (@thm:psc-completeness), một hằng đúng là một công thức có một phép suy dẫn cổ điển.

## Chứng minh cổ điển là điều khiển

Một hạng thức chứng minh của $\neg\neg A \to A$ sẽ biến một hàm $k$ có kiểu $\neg A \to \bot$ thành một chứng minh của $A$. Trong phép tính λ không có hạng thức nào như thế. Nhưng các ngôn ngữ lập trình có một phép toán thuộc loại này. Trong Scheme, `call/cc f` gọi $f$ với phần tiếp diễn hiện tại, tức là phần còn lại của tính toán, làm một đối số $k$; nếu $f$ gọi $k$ với một giá trị $a$, tính toán nhảy ngược lại và đi tiếp như thể `call/cc f` đã trả về $a$. Griffin nhận thấy rằng trong một ngôn ngữ có kiểu với phép toán này, các kiểu của các toán tử điều khiển là các luật cổ điển: `call/cc` có kiểu $((A \to B) \to A) \to A$ của luật Peirce, và toán tử $\mathcal{C}$ của Felleisen có kiểu $\neg\neg A \to A$ [@griffin1990].

Đọc qua BHK, `call/cc` giải thích một chứng minh cổ điển của $A \vee \neg A$ tính toán như thế nào. Trước hết nó trả lời “$\neg A$”, với một hàm mà, khi được cho một chứng minh $a$ của $A$, nhảy ngược lại thời gian và đổi câu trả lời thành “$A$, bởi $a$”. Một chương trình dùng câu trả lời không thể biết rằng câu trả lời đã bị đổi, vì cú nhảy hoàn tác mọi thứ nó đã làm với câu trả lời thứ nhất. Theo cách đọc này các chứng minh cổ điển có nội dung tính toán, dù không phải nội dung của BHK: tính chất tuyển không đúng, vì câu trả lời thứ nhất không phải là câu trả lời cuối cùng. Ta không phát triển điều này; phần ghi chú cho chỗ để đọc thêm.

## Lean làm gì

Logic của Lean là cổ điển, nhưng lý thuyết kiểu của nó không được thay đổi để cho các chứng minh cổ điển một cách tính toán. Luật bài trung là `Classical.em : ∀ (p : Prop), p ∨ ¬p`, một định lý mà Lean chứng minh từ tiên đề `Classical.choice` cùng với `propext` và `Quot.sound`, bằng lập luận của Diaconescu (@prop:tac-em-from-choice); Chương 12 cho chứng minh. Quy tắc RAA là `Classical.byContradiction : (¬p → False) → p`, mà Lean chứng minh từ cùng các tiên đề đó. Các hạng thức này không tính toán. Một tiên đề là một hằng có một kiểu và không có định nghĩa, và một hạng thức dùng nó bị kẹt khi Lean rút gọn nó: không có bước nào cho `Classical.choice`, như không có bước nào cho $\operatorname{abort}$ áp dụng cho một biến.

Lean theo dõi điều này. Với chứng minh của luật Peirce bằng cách xét các trường hợp của `Classical.em`,

```lean
theorem peirce (A B : Prop) : ((A → B) → A) → A :=
  fun h => (Classical.em A).elim id (fun na => h (fun a => absurd a na))
#print axioms peirce
```

in ra rằng `peirce` phụ thuộc vào các tiên đề `[propext, Classical.choice, Quot.sound]`, trong khi `syl` trực giác của @sec:cuho-connectives không phụ thuộc vào tiên đề nào. Với một mệnh đề mà một chương trình có thể quyết định, Lean có một luật bài trung kiến thiết: `Decidable.em : ∀ (p : Prop) [Decidable p], p ∨ ¬p` dùng thủ tục quyết định làm chứng minh, và `Decidable.em (n = 0)` cho một số tự nhiên `n` không phụ thuộc vào tiên đề nào. Vậy một chứng minh Lean chỉ dùng `Classical.em` cho các phát biểu quyết định được có thể tránh nó, và @prop:cuho-double-negation nói theo một cách khác khi nào có thể tránh tiên đề: một chứng minh cổ điển của $A$ cho một chứng minh trực giác của $A^{\mathrm{N}}$.

::: check chk:cuho-classical
1. Tính $((p \to q) \vee r)^{\mathrm{N}}$.
2. Cho một hạng thức đóng của $\neg\neg\bot \to \bot$ và một hạng thức đóng của $\neg\neg\neg p \to \neg p$.
3. `theorem t (p : Prop) : ¬¬(p ∨ ¬p) := fun k => k (Or.inr (fun a => k (Or.inl a)))` có phụ thuộc vào tiên đề nào không?
:::
