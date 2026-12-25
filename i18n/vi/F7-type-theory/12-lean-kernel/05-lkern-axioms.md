---
title: Ba tiên đề
source: content/F7-type-theory/12-lean-kernel/05-lkern-axioms.md
source_hash: "588176be"
translator: agent
reviewed_by: ""
---

Lean khai báo bốn tiên đề an toàn trong thư viện `Init` của nó, và tám tiên đề `unsafe`, chẳng hạn `lcProof`, chỉ dành cho trình biên dịch, mà nhân kiểm tra từ chối trong một khai báo an toàn. Trong bốn tiên đề đó, `sorryAx` đại diện cho một chứng minh còn thiếu (@sec:lkern-trust). Ba tiên đề còn lại là [[standard-axioms|các tiên đề chuẩn]] của F4 (@def:tac-standard-axioms). Mục này chứng minh định lý Diaconescu, như F4 đã hứa (@prop:tac-em-from-choice): tiên đề chọn, cùng với hai tiên đề kia, cho ra luật bài trung.

## Các tiên đề

Đây là ba khai báo, đúng như trong các tệp `Init/Core.lean` và `Init/Prelude.lean` của Lean 4.36.0:

```lean
axiom propext {a b : Prop} : (a ↔ b) → a = b
axiom Quot.sound : ∀ {α : Sort u} {r : α → α → Prop} {a b : α},
    r a b → Eq (Quot.mk r a) (Quot.mk r b)
axiom Classical.choice {α : Sort u} : Nonempty α → α
```

Với nhân kiểm tra, mỗi khai báo là một `axiomDecl` (@def:lkern-environment), có một kiểu và không có giá trị, nên không gì mở ra được nó.

Tiên đề `propext` (@def:sfq-propext) nói rằng hai mệnh đề tương đương thì bằng nhau. Tiên đề `Classical.choice` nhận một chứng minh rằng $A$ có một phần tử, tức một chứng minh của mệnh đề `Nonempty A`, và cho ra một phần tử của $A$. Vì mọi chứng minh của `Nonempty A` đều bằng nhau (@prop:lkern-proof-irrelevance), `Classical.choice` chọn một phần tử của mỗi kiểu khác rỗng, và lần nào cũng là cùng một phần tử.

Thư viện định nghĩa `Classical.choose` từ tiên đề này. Với một vị từ $P$ trên $A$ và một chứng minh $h$ của $\exists x,\ P\,x$, hạng thức `Classical.choose h` là một phần tử của $A$, và `Classical.choose_spec h` chứng minh rằng phần tử này có tính chất $P$.

## Định lý Diaconescu

::: theorem thm:lkern-diaconescu (Diaconescu)
Trong lý thuyết kiểu của Lean, với các tiên đề `Classical.choice` và `propext` và với tính ngoại diên của hàm, mỗi mệnh đề $p$ thỏa mãn $p \vee \neg p$.
:::

::: proof
Định nghĩa hai vị từ trên `Prop`:

$$
U\,x := (x = \mathrm{True}) \vee p, \qquad V\,x := (x = \mathrm{False}) \vee p .
$$ {#eq:lkern-diaconescu-uv}

Cả hai đều có một phần tử: $U\,\mathrm{True}$ đúng nhờ vế trái của nó, và $V\,\mathrm{False}$ đúng nhờ vế trái của nó. Gọi $h_U$ và $h_V$ là hai chứng minh tồn tại này, và cho $u := \mathrm{choose}\,h_U$ và $v := \mathrm{choose}\,h_V$, để $U\,u$ và $V\,v$ đúng nhờ `choose_spec`.

Trước hết, $p$ kéo theo $u = v$. Giả sử $p$. Khi đó với mỗi $x$, cả $U\,x$ và $V\,x$ đều đúng nhờ vế phải của chúng, nên $U\,x \leftrightarrow V\,x$, và `propext` cho $U\,x = V\,x$. Tính ngoại diên của hàm cho $U = V$. Bây giờ viết lại $U$ thành $V$ trong hạng thức $\mathrm{choose}\,h_U$: nó trở thành $\mathrm{choose}\,h'$, với $h'$ là một chứng minh của $\exists x,\ V\,x$. Theo tính không phân biệt chứng minh, $h' \equiv h_V$, nên $u = \mathrm{choose}\,h' = \mathrm{choose}\,h_V = v$.

Tiếp theo, xét hai sự kiện $U\,u$ và $V\,v$. Nếu vế phải của một trong hai đúng thì $p$ đúng, và suy ra $p \vee \neg p$. Trong trường hợp ngược lại, $u = \mathrm{True}$ và $v = \mathrm{False}$. Khi đó $u \neq v$, vì $\mathrm{True} = \mathrm{False}$ sẽ biến chứng minh của `True` thành một chứng minh của `False`. Theo phần thứ nhất, $p$ sẽ cho $u = v$, nên $\neg p$ đúng, và lại suy ra $p \vee \neg p$.
:::

::: lean thm:lkern-diaconescu
:::

Chứng minh dùng cả ba tiên đề: `Classical.choice` trong $u$ và $v$, `propext` trong $U\,x = V\,x$, và `Quot.sound` trong tính ngoại diên của hàm, thông qua @thm:lkern-funext. Nó cũng dùng tính không phân biệt chứng minh, một quy tắc của nhân kiểm tra chứ không phải một tiên đề. @fig:lkern-diaconescu vẽ hai trường hợp. Hàm chọn không thể biết nó đang ở trường hợp nào, nhưng hai câu trả lời của nó cho ta biết. Đây là định lý mà **định lý Diaconescu** gọi tên; Diaconescu đã chứng minh nó cho các topos [@diaconescu1975], ở đó tiên đề chọn làm cho logic của topos trở thành logic Boole.

::: figure fig:lkern-diaconescu {fig=f7-lkern-diaconescu width=1.0}
Hai vị từ trong chứng minh của Diaconescu, mỗi vị từ được vẽ như miền các mệnh đề mà tại đó nó đúng, với `True` và `False` được đánh dấu. Bên trái, $p$ sai: $U$ chỉ đúng với `True` và $V$ chỉ đúng với `False`, và phép chọn cho $u = \mathrm{True}$ và $v = \mathrm{False}$, hai giá trị khác nhau. Bên phải, $p$ đúng: $U$ và $V$ đúng với mọi mệnh đề và bằng nhau, nên các lựa chọn bằng nhau.
:::

Vậy logic của Lean là cổ điển. Thể hiện `Classical.propDecidable` làm cho mỗi mệnh đề quyết định được nhờ `Classical.choice`, mà không có thuật toán nào đằng sau, nên mã dùng nó phải được đánh dấu `noncomputable`.

## Classical.em, từng dòng một

Thư viện chứng minh định lý này với tên `Classical.em`, trong tệp `Init/Classical.lean`, bằng cùng lập luận đó:

```lean
theorem em (p : Prop) : p ∨ ¬p :=
  let U (x : Prop) : Prop := x = True ∨ p
  let V (x : Prop) : Prop := x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  let u : Prop := choose exU
  let v : Prop := choose exV
  have u_def : U u := choose_spec exU
  have v_def : V v := choose_spec exV
  have not_uv_or_p : u ≠ v ∨ p :=
    match u_def, v_def with
    | Or.inr h, _ => Or.inr h
    | _, Or.inr h => Or.inr h
    | Or.inl hut, Or.inl hvf =>
      have hne : u ≠ v := by simp [hvf, hut]
      Or.inl hne
  have p_implies_uv : p → u = v :=
    fun hp =>
    have hpred : U = V :=
      funext fun x =>
        have hl : (x = True ∨ p) → (x = False ∨ p) :=
          fun _ => Or.inr hp
        have hr : (x = False ∨ p) → (x = True ∨ p) :=
          fun _ => Or.inr hp
        show (x = True ∨ p) = (x = False ∨ p) from
          propext (Iff.intro hl hr)
    have h₀ : ∀ exU exV, @choose _ U exU = @choose _ V exV := by
      rw [hpred]; intros; rfl
    show u = v from h₀ _ _
  match not_uv_or_p with
  | Or.inl hne => Or.inr (mt p_implies_uv hne)
  | Or.inr h   => Or.inl h
```

::: proposition prop:lkern-em-classical (Classical.em) {lean="none: phát biểu nói về một hạng thức chứng minh và kết quả của lệnh print axioms, điều mà một phát biểu trong Lean không diễn đạt được"}
Hạng thức `Classical.em` của Lean 4.36.0 là chứng minh của @thm:lkern-diaconescu, và `#print axioms Classical.em` in ra `[propext, Classical.choice, Quot.sound]`.
:::

::: proof
Đọc hạng thức từng dòng một. Hai `let` định nghĩa $U$ và $V$ của @eq:lkern-diaconescu-uv; với nhân kiểm tra, chúng là các nút `letE`, được loại bỏ bằng các bước ζ. Hai `have` là các chứng minh tồn tại $h_U$ và $h_V$, còn `u`, `v`, `u_def` và `v_def` là các lựa chọn và tính chất của chúng. Hạng thức `not_uv_or_p` là phép phân tích trường hợp của phần thứ hai của chứng minh: `match` trở thành một phép áp dụng hàm đệ quy nguyên thủy của `Or`, và chiến thuật `simp` chứng minh $u \neq v$ từ $u = \mathrm{True}$ và $v = \mathrm{False}$. Hạng thức `p_implies_uv` là phần thứ nhất: `hpred` là $U = V$ nhờ `funext` và `propext`, và `h₀` viết lại $U$ thành $V$ bằng `rw`. Sau khi viết lại, cả hai vế đều là `choose` của một chứng minh của $\exists x,\ V\,x$, và `rfl` đóng mục tiêu nhờ tính không phân biệt chứng minh. `match` cuối cùng ghép hai phần lại với nhau, với `mt` cho mệnh đề phản đảo. Các hằng `choose` và `choose_spec` phụ thuộc vào `Classical.choice`, `funext` phụ thuộc vào `Quot.sound` (@thm:lkern-funext), và `propext` được dùng theo tên. Các hằng khác của hạng thức, trong đó có các hằng của chứng minh bằng `simp`, không thêm tiên đề nào khác, như `#print axioms` cho thấy trên từng hằng. Vậy danh sách có ba tiên đề này.
:::

::: check chk:lkern-axioms
1. Chứng minh của @thm:lkern-diaconescu dùng tiên đề nào trong ba tiên đề ở bước $U = V$?
2. Vì sao chứng minh cần $\mathrm{choose}\,h' = \mathrm{choose}\,h_V$ cho hai chứng minh $h'$ và $h_V$, và quy tắc nào của nhân kiểm tra cho ra điều đó?
:::
