---
title: Bài tập
source: content/F7-type-theory/08-inductive-types/exercises.md
source_hash: "f81b12b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:indt-bool-rec {level=1}
Hãy viết kiểu của `Bool.rec` theo @def:indt-recursor, và hai quy tắc ι của nó. Chứng minh rằng với động cơ `fun _ => A` nó là phép điều kiện.
:::

::: exercise exr:indt-iota-tree {level=1}
Cho `t = Tree.node Tree.leaf 7 Tree.leaf`. Hãy viết hạng thức sau một bước ι của `Tree.rec z s t`, và hạng thức không có hàm đệ quy nguyên thủy mà các bước ι đạt tới. Số bước có khớp với @prop:indt-iota không?
:::

::: exercise exr:indt-which-positive {level=1}
Những hàm tạo nào sau đây của `T` là dương ngặt? Với mỗi hàm tạo không dương ngặt, hãy chỉ ra lần xuất hiện hỏng.

1. `c : (Nat → T) → T`
2. `c : (T → Nat) → T`
3. `c : ((Nat → T) → Nat) → T`
4. `c : (n : Nat) → Fin n → T → T`
5. `c : Prod T T → T`
:::

::: exercise exr:indt-cases-on {level=1}
Hãy định nghĩa `casesOn : {motive : Nat → Sort u} → (n : Nat) → motive 0 → ((k : Nat) → motive (k + 1)) → motive n` từ `Nat.rec`, và kiểm tra hai quy tắc ι của nó. Dùng nó để định nghĩa hàm số liền trước.
:::

::: exercise exr:indt-add-mul {level=2}
Hãy viết phép cộng và phép nhân thành các hạng thức $\mathit{add}$ và $\mathit{mul}$ của Hệ T đệ quy theo đối số thứ hai, như $\mathit{pred}$ trong @sec:indt-system-t. Đếm số bước β và bước ι mà bộ tính giá trị của `examples/F7/indt` thực hiện trên $\mathit{add}\,\underline{m}\,\underline{n}$ và trên $\mathit{mul}\,\underline{m}\,\underline{n}$, như các hàm của $m$ và $n$, và so sánh với `indt -t`.
:::

::: exercise exr:indt-tree-rec {level=2}
Hãy định nghĩa bằng `Tree.rec` số nút `size : Tree α → Nat` và ảnh gương `mirror : Tree α → Tree α`, hàm đổi chỗ hai cây con tại mỗi nút. Chứng minh `size (mirror t) = size t` bằng `Tree.rec` vào `Prop`.
:::

::: exercise exr:indt-nat-w-bool {level=2}
Cho $A = \mathrm{Bool}$, $B\,\mathrm{false} = \mathrm{Empty}$ và $B\,\mathrm{true} = \mathrm{Unit}$, và cho $N = \mathrm{W}_{a : A}\,B\,a$.

1. Hãy định nghĩa $\mathrm{zero}, \mathrm{succ}$ và, bằng $\mathrm{W.rec}$, một hàm $\mathit{dbl} : N \to N$ với $\mathit{dbl}\,\mathrm{zero} = \mathrm{zero}$ và $\mathit{dbl}\,(\mathrm{succ}\,w) = \mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,w))$.
2. Tính $\mathit{dbl}\,(\mathrm{succ}\,\mathrm{zero})$ bằng các bước ι.
3. Chứng minh rằng $\mathit{dbl}\,(\mathrm{sup}\,\mathrm{false}\,f)$ và $\mathrm{zero}$ bằng nhau theo định nghĩa với mọi $f : \mathrm{Empty} \to N$, nhưng $\mathrm{sup}\,\mathrm{false}\,f$ và $\mathrm{zero}$ thì không, và tính ngoại diên của hàm chứng minh được chúng bằng nhau.
:::

::: exercise exr:indt-ev {level=2}
Với họ `Ev` của @sec:indt-families:

1. Hãy viết kiểu của `Ev.rec` theo công thức có chỉ số.
2. Chứng minh `Ev n → ∃ k, n = k + k` bằng `Ev.rec`.
3. Chứng minh `¬ Ev 3` bằng `Ev.rec` và một động cơ sai tại chỉ số 3.
:::

::: exercise exr:indt-sigma {level=2}
Cặp phụ thuộc `Sigma β`, với `β : α → Type`, có một hàm tạo duy nhất `mk : (a : α) → β a → Sigma β`. Hãy định nghĩa các phép chiếu của nó theo @prop:indt-projection, viết động cơ của mỗi phép chiếu, và nói vì sao phép chiếu thứ hai cần quy tắc ι của phép chiếu thứ nhất để có kiểu.
:::

::: exercise exr:indt-acc-nat {level=2}
Hãy chứng minh `∀ n : Nat, Acc (· < ·) n` bằng `Nat.rec`. Dùng động cơ `fun n => ∀ m, m < n → Acc (· < ·) m`.
:::

::: exercise exr:indt-compute {level=2 compute=true}
Hãy chạy `indt -all`, lệnh kiểm tra mười sáu khai báo của `Chapter` và in ra hàm đệ quy nguyên thủy cùng các quy tắc ι của mỗi khai báo tốt. So sánh kiểu của mỗi hàm đệ quy nguyên thủy với kết quả của `#check @T.rec` trong Lean, và giải thích từng chỗ khác nhau.
:::

::: exercise exr:indt-lean-wtype {level=2 lean=true}
Với cây nhị phân `WTree α` của @sec:indt-w-types, hãy định nghĩa `WTree.size : WTree α → Nat`, số nút, bằng `WType.elim`. Chứng minh `WTree.size (WTree.node l a r) = WTree.size l + WTree.size r + 1` bằng `rfl`, và tính kích thước của cây trong @fig:indt-w-tree. Rồi đọc `#check @WType.equivSigma`, và chứng minh rằng nghịch đảo của nó gửi `⟨a, f⟩` tới `WType.mk a f`.
:::

::: lean exr:indt-lean-wtype
:::

::: exercise exr:indt-family-rec-type {level=3}
Hãy mở rộng @thm:indt-recursor-type cho các họ quy nạp của @def:indt-family: viết tiền đề phụ của một hàm tạo có chỉ số, và chứng minh rằng mỗi quy tắc ι giữ nguyên kiểu. Kiểm tra đầy đủ bước của `Vec.rec` tại `Vec.cons a v`.
:::

::: exercise exr:indt-negative-bool {level=3}
Cho `E` có một hàm tạo duy nhất `mk : (E → Bool) → E`, và cho `unmk : E → E → Bool` là phép phân tích trường hợp của nó, với bước `unmk (mk f) → f`. Hãy chứng minh rằng suy ra được `False`. Lưu ý rằng `E` nằm trong `Type`.
:::

::: exercise exr:indt-w-initial-list {level=3}
Hãy phát biểu @thm:indt-w-initial cho `List α`, với hàm tử $X \mapsto 1 + \alpha \times X$, và chứng minh nó bằng `List.rec`. Chứng minh rằng ở đây tính duy nhất không cần tính ngoại diên của hàm.
:::

::: exercise exr:indt-compile-alt {level=3}
Hãy biên dịch `alt` của @sec:indt-compile bằng tay: cho `motive` và `F` như trong @prop:indt-compile, sao cho $g$ thỏa mãn các phương trình của `alt`, và tính $g\,[5, 3, 2]$ từ $b_l$.
:::

::: exercise exr:indt-dybjer1994 {level=4 source=dybjer1994}
Dybjer đưa ra một lược đồ quy tắc cho các họ quy nạp. Hãy viết nó cho một chỉ số kiểu $I$: một hàm tạo nhận các đối số không đệ quy $\vec{a}$ và các đối số đệ quy $(\vec{y} : \vec{B}) \to T\,(e(\vec{a}, \vec{y}))$, và trả về $T\,(e_0(\vec{a}))$. Đọc ra các quy tắc khử và đẳng thức, kiểm tra rằng `Vec`, `Fin` và `Ev` khớp với lược đồ, và nói vì sao một chỉ số không được dùng một đối số đệ quy.
:::

::: exercise exr:indt-paulinmohring1993 {level=4 source=paulinmohring1993}
Trong phép tính các cấu trúc quy nạp, một mệnh đề quy nạp có hai hàm tạo chỉ khử được vào các mệnh đề. Hãy chỉ ra vì sao: với một hàm khử của `Or` vào `Type`, định nghĩa `f : A ∨ A → Bool` với `f (Or.inl a) = true` và `f (Or.inr a) = false`, và dùng tính không phân biệt chứng minh để chứng minh `False` từ một chứng minh của `A`. Những mệnh đề quy nạp nào có thể khử vào `Type` mà không gặp lỗi này?
:::
