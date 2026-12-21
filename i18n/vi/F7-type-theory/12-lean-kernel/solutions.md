---
title: Lời giải
source: content/F7-type-theory/12-lean-kernel/solutions.md
source_hash: "07efb79b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lkern-role
1. Nhân kiểm tra. Bộ tinh chế trao hạng thức cho `addDecl`, nhân kiểm tra suy ra kiểu của nó và so sánh với kiểu đã phát biểu, phép so sánh thất bại, và khai báo không vào môi trường.
2. Mọi khai báo đều đi qua nhân kiểm tra, nên một lỗi trong nhân kiểm tra có thể để một phát biểu sai lọt qua. Một lỗi trong bộ tinh chế chỉ có thể làm một chứng minh thất bại. Nhân kiểm tra càng nhỏ thì người đọc càng phải kiểm tra và tin cậy ít mã hơn.
:::

::: answer chk:lkern-expressions
1. `lam a (sort zero) (lam b (sort zero) (bvar 1))`. `Prop` là `Sort 0`, và `a` là `bvar 1` vì có một toán tử ràng buộc, của `b`, nằm giữa nó và toán tử ràng buộc của chính nó.
2. Nó từ chối. Trước phép kiểm tra, nhân kiểm tra thử xem kiểu và giá trị có chứa `mvar` nào không, và khai báo không vào môi trường.
:::

::: answer chk:lkern-checking
1. Bước 3: `whnf_core` thực hiện bước β ở vế trái, rồi phép kiểm tra nhanh thấy cùng một hạng thức `OfNat.ofNat Nat 3 (instOfNatNat 3)` ở cả hai vế. Phép thứ hai là bước 9, η cho cấu trúc: vế trái là hàm tạo `Prod.mk` áp dụng vào hai phép chiếu, và vế phải là biến `p`.
2. Câu trả lời của bước 4 chỉ phụ thuộc vào các kiểu: nếu $h_1$ và $h_2$ có các kiểu bằng nhau là mệnh đề, thì hai chứng minh bằng nhau, bất kể chúng là gì. So sánh chúng chỉ tốn thời gian, vì một chứng minh có thể là một hạng thức lớn.
:::

::: answer chk:lkern-quotients
1. `Quot.ind` dựng một chứng minh của mệnh đề $P\,q$. Hai chứng minh bất kỳ của một mệnh đề đã bằng nhau theo định nghĩa nhờ bước 4 của @def:lkern-defeq, nên quy tắc này không bao giờ thay đổi một câu trả lời của phép kiểm tra.
2. `Quot.sound` được dùng một lần, để dựng $\mathrm{Quot.sound}\,h$, chứng minh mà `congrArg e` được áp dụng vào; nó không tham gia vào việc so sánh các kiểu. Quy tắc của `Quot.lift` là bước 3 của danh sách trong chứng minh.
:::

::: answer chk:lkern-axioms
1. `propext`, cho $U\,x = V\,x$, và `Quot.sound`, qua tính ngoại diên của hàm, cho $U = V$. `Classical.choice` không được dùng trong bước này.
2. Sau khi viết lại $U$ thành $V$, hạng thức $\mathrm{choose}\,h_U$ trở thành $\mathrm{choose}\,h'$, trong đó $h'$ là $h_U$ được chuyển dọc theo phương trình, một hạng thức khác với $h_V$. Chứng minh cần phần tử này là $v = \mathrm{choose}\,h_V$. Cả $h'$ và $h_V$ đều chứng minh $\exists x,\ V\,x$, nên tính không phân biệt chứng minh, bước 4 của @def:lkern-defeq, làm chúng bằng nhau theo định nghĩa, và `rfl` đóng mục tiêu.
:::

::: answer chk:lkern-print-axioms
1. Kiểu `(N → N) → N → N` của nó nêu tên `N`, và kiểu của một khai báo là một trong các lần dùng của nó. `N` là một tiên đề, và một tiên đề đạt tới chính nó qua một chuỗi gồm không lần dùng nào.
2. $D(d)$ rỗng, nên các khai báo không có tiên đề nào tạo thành một môi trường mà nhân kiểm tra chấp nhận và chứa $d$: định lý đúng trong lý thuyết kiểu của Lean mà không cần tiên đề nào cả.
:::

::: answer chk:lkern-trust
1. `native_decide` đưa một tiên đề mới vào hạng thức của chứng minh, và `#print axioms` tìm thấy mọi tiên đề mà hạng thức đạt tới. `debug.skipKernelTC` không thay đổi gì trong hạng thức: khai báo vào môi trường cùng giá trị của nó, không được kiểm tra, và `#print axioms` đọc hạng thức, chứ không đọc lịch sử của phép kiểm tra.
2. Phần 4: phép kiểm tra quyết định một quan hệ không có tính bắc cầu, nên một hạng thức định kiểu tốt mà kiểu của nó cần một chuỗi các phép chuyển đổi có thể bị từ chối. Phần 3 nói rằng không phép kiểm tra quyết định được nào có thể tránh điều này.
:::

## Bài tập

::: solution exr:lkern-expr-succ
Với `set_option pp.all true`, Lean 4.36.0 in hạng thức ra là

```text
fun (x : Nat) =>
  @HAdd.hAdd.{0, 0, 0} Nat Nat Nat (@instHAdd.{0} Nat instAddNat) x
    (@OfNat.ofNat.{0} Nat (nat_lit 1) (instOfNatNat (nat_lit 1)))
```

Vậy cây là `lam x (const Nat [])` trên một xương sống gồm sáu phép áp dụng với đầu `const HAdd.hAdd [0, 0, 0]`. Các đối số của nó là `const Nat []` ba lần, thể hiện `app (app (const instHAdd [0]) (const Nat [])) (const instAddNat [])`, biến `bvar 0`, và chữ số `app (app (app (const OfNat.ofNat [0]) (const Nat [])) (lit (natVal 1))) (app (const instOfNatNat []) (lit (natVal 1)))`. Các nút `Nat`, `HAdd.hAdd`, `instHAdd`, `instAddNat`, `OfNat.ofNat` và `instOfNatNat` là `const`, nút `bvar` duy nhất là `x`, và hai nút `lit` là literal thô 1, được in ra là `nat_lit 1`.
:::

::: solution exr:lkern-beta-rfl
Cái thứ nhất là bước β, bước 1 của @def:lkern-whnf, và cái thứ hai là bước ζ, bước 2. Cả hai đều thuộc `whnf_core`, nên phép kiểm tra của @def:lkern-defeq dùng chúng ở bước 3. Ở đó vế trái rút gọn về `OfNat.ofNat Nat 3 (instOfNatNat 3)`, cùng một hạng thức với vế phải, và phép kiểm tra nhanh chấp nhận nó.
:::

::: solution exr:lkern-print-small
`t1` là `Or.inl hp`. Các hằng của nó là `Or` và `Or.inl`, một kiểu quy nạp và hàm tạo của nó, với các kiểu không nêu tên tiên đề nào, nên `'t1' does not depend on any axioms`. `t2` dùng `Classical.em`, nên nó thừa hưởng ba tiên đề của định lý này, và các hằng khác, `Or.elim`, `id` và `absurd`, không thêm tiên đề nào: `'t2' depends on axioms: [propext, Classical.choice, Quot.sound]`. Lean 4.36.0 in ra hai dòng này.
:::

::: solution exr:lkern-heights
Trong Lean 4.36.0, `a` có độ cao 2: giá trị `OfNat.ofNat Nat 1 (instOfNatNat 1)` của nó nêu tên `instOfNatNat`, có độ cao 1, và `OfNat.ofNat`, một `abbrev`, không được tính. `b` có độ cao 3, từ `a` và từ `instAddNat`, cả hai có độ cao 2, và `c` có độ cao 4. Vậy `c` có độ cao lớn nhất.

Trong phép kiểm tra `c ≡ b`, các bước 1 đến 4 không trả lời: các hằng khác nhau, và `Nat` không phải là một mệnh đề. Ở bước 5 cả hai đầu đều là các định nghĩa thông thường, và `c` có độ cao lớn hơn, nên nhân kiểm tra mở `c` thành `b`. Phép kiểm tra nhanh sau đó thấy `b` và `b` bằng nhau. Nhân kiểm tra không bao giờ mở `b`, và do đó không bao giờ mở `a`. Lean chấp nhận `example : c = b := rfl`.
:::

::: solution exr:lkern-eta-pair
Cách viết `p.1` trong mã nguồn là `Prod.fst p`, một định nghĩa có giá trị là phép chiếu `proj Prod 0 p`. Với `p ≡ (p.1, p.2)`, các bước 1 đến 8 không trả lời: `p` là một biến, vế phải có hàm tạo `Prod.mk` ở đầu, và không bước δ nào áp dụng được ở đầu nào cả. Bước 9, η cho cấu trúc, so sánh `Prod.fst p` với `proj Prod 0 p` và `Prod.snd p` với `proj Prod 1 p`, và mỗi phép so sánh thành công sau một bước δ.

Với hai hàm, phép kiểm tra nhanh của bước 1 so sánh hai λ-hạng thức theo từng phần. Các miền đều là `Nat × Nat`, và các thân là `q` và `(q.1, q.2)` với một biến mới `q`, tức là lại phép kiểm tra thứ nhất. Vậy cả hai phép kiểm tra đều dùng η cho cấu trúc, và không phép nào dùng η cho hàm, vì cả hai vế của phép thứ hai đều là λ-hạng thức. Quy tắc η cho hàm cần đến khi một vế không phải là λ-hạng thức, như trong `f ≡ fun x => f x` với một biến `f`.
:::

::: solution exr:lkern-axioms-std
`Nat.add_comm` được chứng minh bằng đệ quy theo đối số thứ hai, với các bổ đề `Nat.zero_add` và `Nat.succ_add`, cũng được chứng minh bằng đệ quy. Phép đệ quy được biên dịch thành hàm đệ quy nguyên thủy của `Nat`, và các phép viết lại trở thành `Eq.mpr` và `congrArg`. Không hằng nào trong số này đạt tới một tiên đề, nên danh sách rỗng.

Trong `Classical.em`, `Classical.choice` đi vào qua `choose` và `choose_spec`, những hằng định nghĩa $u$, $v$ và các tính chất của chúng. `propext` đi vào trong `hpred`, nơi nó tạo ra $U\,x = V\,x$ từ hai phép kéo theo. `Quot.sound` đi vào qua `funext`, định lý biến các phương trình này thành $U = V$ (@thm:lkern-funext).
:::

::: solution exr:lkern-funext-steps
Chúng không bằng nhau theo định nghĩa. Phép kiểm tra so sánh các thân `0 + n` và `n` với một biến `n`, và `Nat.add 0 n` bị kẹt, vì `Nat.add` đệ quy theo đối số thứ hai. Lean từ chối `rfl` cho `f = g`.

Chứng minh là hạng thức của @thm:lkern-funext với $E\,k\,k' := \forall x,\ k\,x = k'\,x$, $e := \lambda q\,x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\lambda k\,k'\,p.\,p\,x)\,q$ và $h := \mathrm{Nat.zero\_add}$, có kiểu $\forall n,\ 0 + n = n$, tức là $E\,f\,g$ sau các bước β. Hạng thức $\mathrm{congrArg}\,e\,(\mathrm{Quot.sound}\,h)$ có kiểu $e\,(\mathrm{Quot.mk}\,E\,f) = e\,(\mathrm{Quot.mk}\,E\,g)$, và nhân kiểm tra so sánh nó với $f = g$. Cả hai có đầu `Eq`, nên bước 7 so sánh các đối số. Ở vế trái, một bước β biến $e\,(\mathrm{Quot.mk}\,E\,f)$ thành λ-hạng thức $\lambda x.\,\mathrm{Quot.lift}\,(\lambda k.\,k\,x)\,(\ldots)\,(\mathrm{Quot.mk}\,E\,f)$. Ở đây $f$ cũng là một λ-hạng thức, nên phép kiểm tra nhanh so sánh các thân, không cần η cho hàm. Bước ι của `Quot.lift` cho $(\lambda k.\,k\,x)\,f$, và hai bước β cho $0 + x$, thân của $f$. Vế phải cũng vậy với $g$ và $x$. Trong Lean, với các `let` của thư viện được viết ra:

```lean
theorem funext' {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}
    (h : ∀ x, f x = g x) : f = g :=
  let eqv (f g : (x : α) → β x) : Prop := ∀ x, f x = g x
  let extfunApp (q : Quot eqv) (x : α) : β x :=
    Quot.lift (fun (f : (x : α) → β x) => f x) (fun _ _ h => h x) q
  congrArg extfunApp (Quot.sound h)

theorem zfun : (fun n : Nat => 0 + n) = (fun n => n) := funext Nat.zero_add
```

`#print axioms` cho `[Quot.sound]` với cả hai.
:::

::: solution exr:lkern-quot-iota
$F\,(\mathrm{Quot.mk}\,r\,7)$ là $\mathrm{Quot.lift}\,(\lambda n.\,n \% 2)\,h\,(\mathrm{Quot.mk}\,r\,7)$. Bước ι của @eq:lkern-quot-iota cho $(\lambda n.\,n \% 2)\,7$, và một bước β cho $7 \% 2$. Đây là `HMod.hMod 7 2`, mà các bước δ mở thành `Nat.mod 7 2`, và số học của @prop:lkern-nat-literals cho literal 1. Vế phải `1` mở thành cùng literal đó, nên `rfl` thành công.

Với một biến `q`, hạng thức $\mathrm{Quot.lift}\,(\lambda n.\,n \% 2)\,h\,q$ ở dạng chuẩn tắc đầu yếu: bước ι cần `Quot.mk` ở đối số cuối, và `q` là một biến. Không bước nào của @def:lkern-defeq liên hệ nó với literal 1, nên Lean từ chối `rfl`. Cũng không thể chứng minh `F q = 1` với mọi `q`, bằng `Quot.ind` hay cách nào khác, vì $F\,(\mathrm{Quot.mk}\,r\,8) = 0$.
:::

::: solution exr:lkern-read-export
Các biểu thức 19 đến 21 là `s z`, `s (s z)` và `P (s (s z))`, và 23 là `P two`. Dòng 24 là kiểu Π với toán tử ràng buộc `h`, tên 16, có kiểu 21 và thân 23. Thân không dùng `bvar 0`, nên đây là mũi tên `P (s (s z)) → P two`. Dòng 25 là `fun h : P (s (s z)) => h`, với thân `bvar 0`. Dòng cuối là định lý có tên 15, kiểu 24 và giá trị 25: đó là `two_eq`. Các bảng là riêng biệt, nên tên 16 và biểu thức 16 là các đối tượng khác nhau. Để kiểm tra định lý, nhân kiểm tra suy ra kiểu `P (s (s z)) → P (s (s z))` của giá trị và so sánh với 24, điều này cần `P (s (s z)) ≡ P two`: δ `two`, δ `twice`, β và β, chính là vết của @sec:lkern-print-axioms.
:::

::: solution exr:lkern-native-decide
Với `theorem nd : (12345 : Nat) * 6789 = 83810205 := by native_decide`, Lean 4.36.0 in ra `'nd' depends on axioms: [nd._native.native_decide.ax_1_1]`. Tiên đề có kiểu `decide (12345 * 6789 = 83810205) = true`, và giá trị của `nd` là `of_decide_eq_true` áp dụng vào thể hiện `instDecidableEqNat` và vào tiên đề. `checkaxioms` từ chối `nd` vì tiên đề này không phải là một trong ba tiên đề (@prop:m3l-axioms-check). Phát biểu là đúng, nhưng chứng minh của nó dựa trên một lần chạy của trình biên dịch, điều mà nhân kiểm tra không kiểm tra. Một phát biểu sai: với `def liar (n : Nat) : Bool := true` và `@[implemented_by liar] def g (n : Nat) : Bool := false`, `native_decide` chứng minh `g 0 = true`, trong khi `rfl` chứng minh `g 0 = false`, và hai điều này cho `False`. Thuộc tính `implemented_by` làm điều đó thành có thể.
:::

::: solution exr:lkern-compute-axioms
Lấy tệp

```lean
theorem c1 : 2 + 2 = 4 := rfl
theorem c2 (f : Nat → Nat) : (fun x => f x + 0) = f := funext fun _ => rfl
theorem c3 (p : Prop) : p ∨ ¬p := Classical.em p
```

Biên dịch nó bằng `lean Cmp.lean -o Cmp.olean` và xuất nó bằng `LEAN_PATH=. leanexport Cmp -- c1 c2 c3 > cmp.ndjson`, lệnh này ghi 3 672 dòng với 160 khai báo. Rồi `lkern -axioms -only c1,c2,c3 cmp.ndjson` in ra

```text
read 3672 lines, 160 declarations
'c1' does not depend on any axioms
'c2' depends on axioms: [Quot.sound]
'c3' depends on axioms: [propext, Classical.choice, Quot.sound]
```

và `#print axioms` trong Lean 4.36.0 in ra đúng ba dòng đó. `c1` được kiểm tra bằng số học trên các literal, `c2` dùng `funext` và do đó dùng `Quot.sound`, và `c3` dùng `Classical.em`. `lkern -check cmp.ndjson` dừng ngay với `stopped: Eq has universe parameters`. Bản xuất liệt kê các phụ thuộc trước, và `Eq` là khai báo đầu tiên nằm ngoài mảnh của @alg:lkern-check, mảnh không có tham số vũ trụ và không có kiểu quy nạp.
:::

::: solution exr:lkern-diaconescu-lean
Chứng minh này dùng `Classical.choose` và `Classical.choose_spec` thay cho `Classical.em`:

```lean
theorem diaconescu (p : Prop) : p ∨ ¬p := by
  let U : Prop → Prop := fun x => x = True ∨ p
  let V : Prop → Prop := fun x => x = False ∨ p
  have exU : ∃ x, U x := ⟨True, Or.inl rfl⟩
  have exV : ∃ x, V x := ⟨False, Or.inl rfl⟩
  have hu : U (Classical.choose exU) := Classical.choose_spec exU
  have hv : V (Classical.choose exV) := Classical.choose_spec exV
  -- if p holds, U = V, so the two choices are equal
  have same : p → Classical.choose exU = Classical.choose exV := by
    intro hp
    have hUV : U = V := funext fun x =>
      propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have hch : ∀ (eU : ∃ x, U x) (eV : ∃ x, V x),
        Classical.choose eU = Classical.choose eV := by
      rw [hUV]; intro _ _; rfl
    exact hch exU exV
  rcases hu with hu | hp
  · rcases hv with hv | hp
    · right
      intro hp
      have e := same hp
      rw [hu, hv] at e
      exact e ▸ trivial
    · exact Or.inl hp
  · exact Or.inl hp
```

Lean 4.36.0 chấp nhận nó, và `#print axioms diaconescu` in ra `[propext, Classical.choice, Quot.sound]`. `rfl` sau `rw [hUV]` là tính không phân biệt chứng minh: cả hai vế là `choose` của một chứng minh của $\exists x,\ V\,x$. Dòng cuối biến $\mathrm{True} = \mathrm{False}$ thành một chứng minh của `False`.
:::

::: solution exr:lkern-diaconescu-bool
Đặt $U\,b := (b = \mathrm{true}) \vee p$ và $V\,b := (b = \mathrm{false}) \vee p$. Chúng đúng với `true` và với `false` nhờ vế trái của chúng, và tiên đề chọn cho $u$ và $v$ với $U\,u$ và $V\,v$. Nếu $p$ đúng, thì $U\,b \leftrightarrow V\,b$ với mỗi $b$, `propext` cho $U\,b = V\,b$, tính ngoại diên của hàm cho $U = V$, và như trong chứng minh của @thm:lkern-diaconescu, tính không phân biệt chứng minh cho $u = v$. Nếu vế phải của $U\,u$ hoặc của $V\,v$ đúng, thì có $p$. Nếu không thì $u = \mathrm{true}$ và $v = \mathrm{false}$, và $u \neq v$, nên $\neg p$.

Chỉ bước $u \neq v$ thay đổi: `true` và `false` là các hàm tạo khác nhau của `Bool`, và `Bool.noConfusion` bác bỏ `true = false`, không cần đi vòng qua một chứng minh của `False`. Chứng minh này vẫn dùng `propext`: $U\,b$ và $V\,b$ là các mệnh đề khác nhau, không bằng nhau theo định nghĩa, và $U = V$ cần chúng bằng nhau; ta không chứng tỏ rằng mọi chứng minh đều cần nó. Trong Lean 4.36.0 phiên bản này phụ thuộc vào `[propext, Classical.choice, Quot.sound]`.
:::

::: solution exr:lkern-funext-proof
Trong chứng minh của @thm:lkern-funext, nhân kiểm tra biến $e\,(\mathrm{Quot.mk}\,E\,f)$ qua các bước β, ι và β thành $\lambda x.\,f\,x$, và các bước giống vậy biến $e\,(\mathrm{Quot.mk}\,E\,g)$ thành $\lambda x.\,g\,x$. Hai λ-hạng thức được so sánh qua các thân của chúng, nên khi không có η cho hàm, kiểu của hạng thức bằng nhau theo định nghĩa với $(\lambda x.\,f\,x) = (\lambda x.\,g\,x)$, và hạng thức chứng minh phương trình này.

Giả sử $f = \lambda x.\,f\,x$ chứng minh được với mỗi $f$. Khi đó $f = \lambda x.\,f\,x = \lambda x.\,g\,x = g$, nhờ hạng thức ở trên và nhờ tính đối xứng và tính bắc cầu, nên `funext` đúng. Ngược lại, giả sử có `funext`. Vì $(\lambda y.\,f\,y)\,x$ rút gọn về $f\,x$ bằng một bước β, $\lambda x.\,\mathrm{rfl}$ chứng minh $\forall x,\ f\,x = (\lambda y.\,f\,y)\,x$, và `funext` cho $f = \lambda x.\,f\,x$.
:::

::: solution exr:lkern-axiom-closure-go
Gọi $G$ là đồ thị có các cạnh là các lần dùng của @def:lkern-axiom-dependency, mà `Deps` liệt kê. Khi đó $D(d)$ là tập các tiên đề đạt tới được từ $d$ trong $G$. Phương pháp của Tarjan xuất ra các thành phần liên thông mạnh sao cho một thành phần đến sau mỗi thành phần mà nó có cạnh đi tới. Với một thành phần $C$, chương trình đặt $S(C)$ là các tiên đề trong $C$ cùng với $S(C')$ với mỗi thành phần $C'$ có một cạnh từ $C$.

Ta chứng minh $S(C) = D(d)$ với mỗi $d$ trong $C$, bằng quy nạp theo thứ tự xuất. Mỗi $C'$ có một cạnh từ $C$ đến trước $C$, nên $S(C') = D(d')$ với các phần tử $d'$ của nó. Một đường đi từ $d$ hoặc ở lại trong $C$ hoặc rời nó bằng một cạnh tới một $C'$ nào đó. Vậy một tiên đề đạt tới được từ $d$ nằm trong $C$ hoặc trong một $D(d')$ nào đó, và do đó nằm trong $S(C)$. Ngược lại, các phần tử của $C$ đạt tới được nhau, và qua cạnh đó chúng đạt tới mỗi $C'$, nên mỗi phần tử của $S(C)$ đạt tới được từ $d$. Một tiên đề nằm trong thành phần của chính nó và đạt tới chính nó. Chương trình sắp mỗi tập bằng `Cmp`, tức là `Name.lt` (@prop:lkern-print-axioms), và in nó ra theo cùng dạng.
:::

::: solution exr:lkern-eta-structure-proof
Đặt $s = S.\mathrm{mk}\,\vec{p}\,(\mathrm{proj}\,S\,0\,t) \dots (\mathrm{proj}\,S\,(n-1)\,t)$. Trước hết, giả sử đầu của $t$ là một định nghĩa. Ở bước 5, đầu của $s$ là một hàm tạo và đầu của $t$ là một định nghĩa, nên nhân kiểm tra mở $t$. Đặt $t_0 = t$, và gọi $t_{j+1}$ là $t_j$ sau một bước δ và `whnf_core`, cho tới $t_k$, hạng thức có đầu không phải là một định nghĩa. Ta chứng minh bằng quy nạp theo $k - j$ rằng phép kiểm tra chứng minh được $t_j \equiv s$. Với $j = k$, phép kiểm tra đi tới bước 9 với $t_k$, và so sánh $\mathrm{proj}\,S\,i\,t$ với $\mathrm{proj}\,S\,i\,t_k$. Đây là hai phép chiếu của cùng một trường, và bước 6 so sánh $t$ với $t_k$, hai hạng thức mà chính $k$ bước δ đó nối lại. Với $j < k$, phép kiểm tra $t_j \equiv s$ đi một bước δ tới phép kiểm tra $t_{j+1} \equiv s$, phép này thành công theo giả thiết quy nạp.

Bây giờ giả sử dạng chuẩn tắc đầu yếu của $t$ là $S.\mathrm{mk}\,\vec{p}\,\vec{a}$. Sau các bước δ cả hai vế có đầu $S.\mathrm{mk}$, và bước 7 so sánh các đối số. Các tham số bằng nhau. Trường $i$ của $s$ là $\mathrm{proj}\,S\,i\,t$, hạng thức mà chính các bước δ đó cùng bước chiếu của @def:lkern-whnf rút gọn về $a_i$. Vậy các đối số bằng nhau, và phép kiểm tra thành công.
:::

::: solution exr:lkern-diaconescu1975
Cả hai tập đều là tập con của $\{0, 1\}$, được tạo bằng tiên đề tách với công thức $p$. $0 \in A$ và $1 \in B$, nên cả hai đều khác rỗng, và tiên đề chọn cho $f$ trên $\{A, B\}$ với $f(A) \in A$ và $f(B) \in B$. Nếu $f(A) = 1$ thì $1 = 0 \vee p$, nên có $p$. Nếu $f(B) = 0$ thì có $p$ theo cùng cách. Nếu không thì $f(A) = 0$ và $f(B) = 1$. Nếu $p$ đúng thì $A = \{0, 1\} = B$ theo tiên đề ngoại diên, và $f(A) = f(B)$, mâu thuẫn; vậy $\neg p$. Trong mỗi trường hợp ta có $p \vee \neg p$, và lập luận không dùng luật bài trung: mỗi lần chia trường hợp là theo đẳng thức của hai phần tử của $\{0, 1\}$, điều này quyết định được.

Tiên đề ngoại diên của tập hợp thay thế cho cả `propext` và `funext`: nó làm $A$ và $B$ bằng nhau khi chúng có cùng các phần tử, như `propext` và `funext` làm $U$ và $V$ bằng nhau. Vì $f$ là một hàm trên các tập, $f(A)$ chỉ phụ thuộc vào $A$; trong Lean bước này cần tính không phân biệt chứng minh. Goodman và Myhill đã đưa ra chứng minh này cho lý thuyết tập hợp kiến thiết [@goodman1978].
:::

::: solution exr:lkern-carneiro2019
Lấy hạng thức $\mathrm{id}_\alpha\,(\mathrm{id}_\beta\,e)$, trong đó $\mathrm{id}_\tau : \tau \to \tau$. Phép kiểm tra chấp nhận $\mathrm{id}_\beta\,e$ ở kiểu $\beta$, vì $e : \gamma$ và $\gamma \Leftrightarrow \beta$. Rồi nó chấp nhận $\mathrm{id}_\alpha\,(\mathrm{id}_\beta\,e)$ ở kiểu $\alpha$, vì $\beta \Leftrightarrow \alpha$. Hạng thức này rút gọn bằng một bước δ và một bước β về $\mathrm{id}_\alpha\,e$. Với hạng thức đó phép kiểm tra cần $\gamma \Leftrightarrow \alpha$, điều này thất bại, nên nó từ chối hạng thức ở kiểu $\alpha$, và ở mọi kiểu. Vậy phép rút gọn không bảo toàn kiểu đối với quan hệ mà nhân kiểm tra quyết định, dù nó bảo toàn kiểu đối với đẳng thức định nghĩa, một quan hệ có tính bắc cầu. Đây là ví dụ trong Mục 3.1.2 của Carneiro [@carneiro2019], và @sec:cic-limits cho các kiểu $\alpha$, $\beta$ và $\gamma$ thuộc loại này.
:::
