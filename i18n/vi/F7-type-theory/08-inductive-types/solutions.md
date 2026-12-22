---
title: Lời giải
source: content/F7-type-theory/08-inductive-types/solutions.md
source_hash: "e87317f0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:indt-recursor
1. Ba tiền đề phụ, mỗi hàm tạo một tiền đề. Trường hợp của `succ` có một giả thiết `motive o`, và trường hợp của `lim` có một giả thiết `(a : Nat) → motive (f a)`, một giá trị của động cơ cho mỗi nhánh.
2. `Nat.rec z s (Nat.succ n) ⟶ s n (Nat.rec z s n)`.
:::

::: answer chk:indt-w
1. Các nhãn `Option α`, không có nhánh nào tại `none` và một nhánh tại `some a`: $B\,\mathrm{none} = \mathrm{Empty}$ và $B\,(\mathrm{some}\,a) = \mathrm{Unit}$.
2. Cây $\mathrm{sup}\,\mathrm{zero}\,e$, một lá có nhãn `zero`.
:::

## Bài tập

::: solution exr:indt-bool-rec
`Bool` có các hàm tạo `false` và `true`, không có đối số, nên mỗi tiền đề phụ là động cơ tại hàm tạo:
```text
Bool.rec : {motive : Bool → Sort u} → motive Bool.false → motive Bool.true → (t : Bool) → motive t
  Bool.rec x y Bool.false ⟶ x
  Bool.rec x y Bool.true ⟶ y
```
Với động cơ `fun _ => A`, kiểu là `A → A → Bool → A`, và các quy tắc ι là các quy tắc của biểu thức điều kiện: `Bool.rec x y b` là `if b then y else x`. Lưu ý thứ tự: `false` đứng trước trong khai báo của Lean.
:::

::: solution exr:indt-iota-tree
Quy tắc ι của `node` cho
$$ \mathrm{Tree.rec}\,z\,s\,t \to_\iota s\,\mathrm{leaf}\,7\,\mathrm{leaf}\,(\mathrm{Tree.rec}\,z\,s\,\mathrm{leaf})\,(\mathrm{Tree.rec}\,z\,s\,\mathrm{leaf}), $$
và thêm hai bước theo quy tắc của `leaf` cho $s\,\mathrm{leaf}\,7\,\mathrm{leaf}\,z\,z$. Có ba bước, và $t$ có ba hàm tạo của `Tree`, một `node` và hai `leaf`, đúng như @prop:indt-iota nói. Số 7 không phải là một hàm tạo của `Tree`.
:::

::: solution exr:indt-which-positive
1. Dương ngặt: `T` là kết quả của kiểu đối số, và kiểu biến buộc `Nat` không chứa `T`.
2. Không dương ngặt: `T` nằm bên trái mũi tên trong `T → Nat`.
3. Không dương ngặt: `T` nằm trong kiểu biến buộc `Nat → T`. Vị trí của nó là dương, ở bên trái hai mũi tên, nhưng @def:indt-positive đòi hỏi không có `T` trong bất kỳ biến buộc nào.
4. Dương ngặt: `Nat` và `Fin n` không chứa `T`, và đối số thứ ba là `T`.
5. Không dương ngặt theo @def:indt-positive: `T` nằm bên trong một đối số của `Prod`. Lean chấp nhận khai báo này như một kiểu lồng nhau, vì `Prod` dùng các đối số của nó theo cách dương ngặt (Chương 9).

Chương trình cho cùng các kết luận: với 2 và 3 nó in ra `T occurs to the left of an arrow`, và với 5 nó in ra `T occurs inside an argument of Prod, in Prod T T`.
:::

::: solution exr:indt-cases-on
Bỏ giả thiết đi: `casesOn n z s = Nat.rec (motive := motive) z (fun k _ => s k) n`. Khi đó `casesOn 0 z s` đi một bước ι tới `z`, và `casesOn (k + 1) z s` đi một bước ι tới `(fun k _ => s k) k (Nat.rec z (fun k _ => s k) k)` và hai bước β tới `s k`. Hàm số liền trước là `casesOn (motive := fun _ => Nat) n 0 (fun k => k)`. Lời gọi hàm đệ quy nguyên thủy trên `k` vẫn được tạo ra bởi bước ι nhưng không bao giờ được dùng, nên một chiến lược lười không bao giờ tính nó.
:::

::: solution exr:indt-add-mul
Lấy
$$ \begin{gathered} \mathit{add} = \lambda m{:}\mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,m\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.S\,r)\,n, \\ \mathit{mul} = \lambda m{:}\mathbb{N}.\lambda n{:}\mathbb{N}.R_{\mathbb{N}}\,0\,(\lambda k{:}\mathbb{N}.\lambda r{:}\mathbb{N}.\mathit{add}\,r\,m)\,n. \end{gathered} $$
Với $\mathit{add}\,\underline{m}\,\underline{n}$, bộ đánh giá đi hai bước β tới $R\,\underline{m}\,g\,\underline{n}$. Mỗi $S$ của $\underline{n}$ cho một bước ι và hai bước β cho $g\,k\,r$, và số $0$ cuối cùng cho một bước ι: $2n + 2$ bước β và $n + 1$ bước ι.

Với $\mathit{mul}\,\underline{m}\,\underline{n}$, sau hai bước β đầu tiên, mỗi $S$ của $\underline{n}$ cho một bước ι, hai bước β cho trường hợp, rồi $\mathit{add}\,r\,\underline{m}$ với $r$ là một hạng thức hàm đệ quy nguyên thủy. Phép cộng đó tốn hai bước β, $m$ bước ι mỗi bước kèm hai bước β, và một bước ι tại $0$ trả về $r$. Số $0$ cuối cùng của $\underline{n}$ cho một bước ι. Vậy có $2 + n(2m + 4)$ bước β và $n(m + 2) + 1$ bước ι. `ExampleNormalize_counts` in ra

```text
add 2 3  : N = 5     8 β   4 ι
add 3 2  : N = 5     6 β   3 ι
mul 2 3  : N = 6    26 β  13 ι
mul 3 2  : N = 6    22 β  11 ι
```

đúng như các công thức nói. Số bước của $\mathit{mul}$ tăng theo $m n$, vì mỗi bước của phép đệ quy ngoài chạy $\mathit{add}$ trên $\underline{m}$.
:::

::: solution exr:indt-tree-rec
Động cơ của `size` và `mirror` không phụ thuộc vào cây. Chứng minh dùng động cơ `fun t => size (mirror t) = size t`, và trường hợp của nó cho `node` nhận hai giả thiết quy nạp:

```lean
noncomputable def Tree.size {α : Type} (t : Tree α) : Nat :=
  Tree.rec (motive := fun _ => Nat) 0 (fun _ _ _ sl sr => sl + sr + 1) t
noncomputable def Tree.mirror {α : Type} (t : Tree α) : Tree α :=
  Tree.rec (motive := fun _ => Tree α) Tree.leaf (fun _ a _ ml mr => Tree.node mr a ml) t
theorem size_mirror {α : Type} (t : Tree α) : Tree.size (Tree.mirror t) = Tree.size t :=
  Tree.rec (motive := fun t => Tree.size (Tree.mirror t) = Tree.size t) rfl
    (fun l _ r hl hr => by
      show Tree.size (Tree.mirror r) + Tree.size (Tree.mirror l) + 1 = Tree.size l + Tree.size r + 1
      rw [hl, hr]; omega) t
```

Tại `leaf` cả hai vế rút gọn về `0` bằng các bước ι, nên `rfl` chứng minh trường hợp này. Tại `node l a r`, các bước ι biến mục tiêu thành mục tiêu sau `show`, và các giả thiết `hl` và `hr` cùng tính giao hoán của phép cộng hoàn tất nó.
:::

::: solution exr:indt-nat-w-bool
1. Cho $e : \mathrm{Empty} \to N$ là hàm đi ra từ kiểu rỗng, $\mathrm{zero} = \mathrm{sup}\,\mathrm{false}\,e$ và $\mathrm{succ}\,w = \mathrm{sup}\,\mathrm{true}\,(\lambda \_.\,w)$. Trường hợp $s : (a : \mathrm{Bool}) \to (B\,a \to N) \to (B\,a \to N) \to N$ của $\mathit{dbl} = \mathrm{W.rec}\,s$ là một phép phân tích trường hợp theo nhãn, $s\,\mathrm{false}\,f\,h = \mathrm{zero}$ và $s\,\mathrm{true}\,f\,h = \mathrm{succ}\,(\mathrm{succ}\,(h\,()))$, bằng `Bool.rec` với động cơ $\lambda a.\,(B\,a \to N) \to (B\,a \to N) \to N$. Khi đó $\mathit{dbl}\,(\mathrm{succ}\,w) \to_\iota s\,\mathrm{true}\,(\lambda \_.\,w)\,(\lambda b.\,\mathit{dbl}\,w)$, hạng thức rút gọn về $\mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,w))$, và $\mathit{dbl}\,\mathrm{zero}$ rút gọn về $\mathrm{zero}$.
2. $\mathit{dbl}\,(\mathrm{succ}\,\mathrm{zero})$ rút gọn về $\mathrm{succ}\,(\mathrm{succ}\,(\mathit{dbl}\,\mathrm{zero}))$ bằng một bước ι của $\mathrm{W}$, một bước ι của `Bool` và các bước β, rồi về $\mathrm{succ}\,(\mathrm{succ}\,\mathrm{zero})$ bằng thêm một bước mỗi loại.
3. $\mathit{dbl}\,(\mathrm{sup}\,\mathrm{false}\,f) \to_\iota s\,\mathrm{false}\,f\,(\dots) \to \mathrm{zero}$ với mọi $f$, vì trường hợp tại `false` không nhìn vào $f$. Nhưng $\mathrm{sup}\,\mathrm{false}\,f = \mathrm{sup}\,\mathrm{false}\,e$ đòi hỏi $f = e$, và hai hàm đi ra từ `Empty` chỉ bằng nhau nhờ tính ngoại diên của hàm, như trong chứng minh của @prop:indt-nat-w. Với một biến $f$, các hạng thức $\mathrm{sup}\,\mathrm{false}\,f$ và $\mathrm{sup}\,\mathrm{false}\,e$ là các dạng chuẩn tắc khác nhau, nên chúng không bằng nhau theo định nghĩa. Vậy $\mathit{dbl}$ không phân biệt được các cây này, nhưng đẳng thức giữa chúng cần một chứng minh, và tính ngoại diên của hàm cho một chứng minh như vậy.
:::

::: solution exr:indt-ev
1. Động cơ nhận chỉ số:
```text
Ev.rec : {motive : (a : Nat) → Ev a → Prop} → motive 0 Ev.zero → ((n : Nat) → (h : Ev n) → motive n h → motive (n + 2) (Ev.add_two n h)) → {a : Nat} → (t : Ev a) → motive a t
```
2 và 3. Với khẳng định thứ nhất, trường hợp của `add_two` biến $n = k + k$ thành $n + 2 = (k + 1) + (k + 1)$. Với khẳng định thứ hai, động cơ `fun n _ => n ≠ 1 ∧ n ≠ 3` đúng tại 0, và từ $n \ne 1$ suy ra $n + 2 \ne 3$:

```lean
theorem Ev.half {n : Nat} (h : Ev n) : ∃ k, n = k + k :=
  Ev.rec (motive := fun n _ => ∃ k, n = k + k) ⟨0, rfl⟩
    (fun n _ ⟨k, hk⟩ => ⟨k + 1, by omega⟩) h
theorem not_ev_three : ¬ Ev 3 := fun h =>
  (Ev.rec (motive := fun n _ => n ≠ 1 ∧ n ≠ 3) ⟨by decide, by decide⟩
    (fun n _ ⟨h1, _⟩ => ⟨by omega, by omega⟩) h).2 rfl
```

Riêng động cơ `fun n _ => n ≠ 3` thì không đủ: trường hợp của `add_two 1 h` sẽ cần $1 \ne 3 \to 3 \ne 3$.
:::

::: solution exr:indt-sigma
Với động cơ $\lambda \_.\,\alpha$, đặt $\mathrm{fst} = \lambda s.\,\mathrm{Sigma.rec}\,(\lambda a\,b.\,a)\,s$. Với động cơ $\lambda s.\,\beta\,(\mathrm{fst}\,s)$, đặt $\mathrm{snd} = \lambda s.\,\mathrm{Sigma.rec}\,(\lambda a\,b.\,b)\,s$. Hàm đệ quy nguyên thủy đòi một trường hợp có kiểu $(a : \alpha) \to (b : \beta\,a) \to \beta\,(\mathrm{fst}\,(\mathrm{mk}\,a\,b))$. Trường hợp $\lambda a\,b.\,b$ có kiểu $(a : \alpha) \to \beta\,a \to \beta\,a$, và hai kiểu này khớp nhau chỉ vì $\mathrm{fst}\,(\mathrm{mk}\,a\,b) \to_\iota a$, như trong chứng minh của @prop:indt-projection với $m = 2$. Trong Lean:

```lean
noncomputable def fst' {α : Type} {β : α → Type} (s : Sigma β) : α :=
  Sigma.rec (motive := fun _ => α) (fun a _ => a) s
noncomputable def snd' {α : Type} {β : α → Type} (s : Sigma β) : β (fst' s) :=
  Sigma.rec (motive := fun s => β (fst' s)) (fun _ b => b) s
```
:::

::: solution exr:indt-acc-nat
Tại 0 không có $m < 0$ nào. Tại $n + 1$, cho $m < n + 1$. Để chứng minh `Acc (· < ·) m`, ta áp dụng `Acc.intro` và lấy $k < m$; khi đó $k < n$, và giả thiết tại $n$ cho `Acc (· < ·) k`. Động cơ tại $n + 1$ cho khẳng định tại $n$:

```lean
theorem acc_lt (n : Nat) : Acc (· < ·) n :=
  Nat.rec (motive := fun n => ∀ m, m < n → Acc (· < ·) m)
    (fun m h => absurd h (Nat.not_lt_zero m))
    (fun n ih m h => Acc.intro m fun k hk => ih k (by omega)) (n + 1) n (Nat.lt_succ_self n)
```

Riêng động cơ `fun n => Acc (· < ·) n` thì không dùng được: trường hợp tại $n + 1$ cần `Acc` tại mọi $k < n + 1$, còn giả thiết chỉ cho nó tại $n$.
:::

::: solution exr:indt-compute
`indt -all` chấp nhận mười hai khai báo và từ chối `D`, `Bad`, `P` và `Rose`, với các thông báo của @sec:indt-positivity. Hãy khai báo `Tree`, `Ord`, `Vec`, `Fin` và `Point` trong một không gian tên riêng, vì Lean và Mathlib đã dùng các tên `Tree`, `Ord` và `Fin` cho những thứ khác. Khi đó với các kiểu này và với `Nat`, `Bool` và `List`, với `set_option pp.fieldNotation false`, Lean in ra cùng các kiểu, chỉ sai khác ở những điểm ký hiệu sau:

1. Khi Mathlib được mở, Lean viết `ℕ` thay cho `Nat`. Nó đặt tên các cấp vũ trụ là `u_1` và `u_2`. `List` của nó nhận `α : Type u_2`, vì `List` của lõi được định nghĩa tại mọi vũ trụ kiểu.
2. Lean in các hàm tạo theo ký hiệu riêng của chúng: `false`, `true`, `[]`, `head :: tail` và `{ x := x, y := y }` cho `Point.mk x y`. Nó gộp các biến buộc cùng kiểu, như `(x y : ℕ)`.
3. Động cơ của `Empty.rec` là tường minh, vì không trường hợp nào cố định nó.
4. Với `Ev` và `Acc`, có kiểu rơi vào `Prop`, Lean viết các kiểu Π bằng `∀` và ẩn các chứng minh trong kết quả dưới dạng `⋯`.
5. Động cơ của `Acc.rec` trong Lean rơi vào `Sort u_1`, không phải `Prop`: `Acc` có thể khử vào mọi loại, một quy tắc mà Chương 10 giải thích. `Acc` của Lean cũng nhận `α : Sort u_2`, và viết `Acc r y` ở chỗ chương trình viết `Acc α r y`.
6. `WType.rec` của Lean có cùng dạng với `W.rec`, với `WType.mk` thay cho `W.mk`.

Không sai khác nào trong số này là sai khác về quy tắc.
:::

::: solution exr:indt-lean-wtype
Trường hợp của `WType.elim` nhận một nhãn và các giá trị của các nhánh, dưới dạng một cặp phụ thuộc:

```lean
def TreeB (α : Type) : Option α → Type
  | none => Empty
  | some _ => Bool
abbrev WTree (α : Type) := WType (TreeB α)
def WTree.leaf {α : Type} : WTree α := ⟨none, Empty.elim⟩
def WTree.node {α : Type} (l : WTree α) (a : α) (r : WTree α) : WTree α :=
  ⟨some a, fun b : Bool => cond b r l⟩

def WTree.size {α : Type} : WTree α → Nat :=
  WType.elim Nat fun
    | ⟨none, _⟩ => 0
    | ⟨some _, f⟩ => f false + f true + 1
theorem WTree.size_node {α : Type} (l : WTree α) (a : α) (r : WTree α) :
    WTree.size (WTree.node l a r) = WTree.size l + WTree.size r + 1 := rfl
example : WTree.size (WTree.node WTree.leaf 5 (WTree.node WTree.leaf 6 WTree.leaf)) = 2 := rfl

#check @WType.equivSigma  -- {α : Type u_1} → (β : α → Type u_2) → WType β ≃ (a : α) × (β a → WType β)
example {α : Type} {β : α → Type} (a : α) (f : β a → WType β) :
    (WType.equivSigma β).symm ⟨a, f⟩ = WType.mk a f := rfl
```

Phương trình cho `node` đúng bằng `rfl`, vì `WType.elim` được định nghĩa bằng đệ quy cấu trúc và các bước ι rút gọn cả hai vế. Phép tương đương đi từ một cây tới nhãn và các nhánh của nó, và đi ngược lại bằng `WType.mk`; cả hai chiều đều là các bước ι, nên nghịch đảo là `WType.mk` bằng `rfl`.
:::

::: solution exr:indt-family-rec-type
Với một họ, một hàm tạo có kiểu $c : (\vec{a} : \vec{A}) \to T\,\vec{p}\,\vec{e}$, và một đối số đệ quy có kiểu $A_l = (\vec{y} : \vec{B}) \to T\,\vec{p}\,\vec{\imath}_l$. Tiền đề phụ của nó là
$$ M_c = (\vec{a} : \vec{A}) \to H_{l_1} \to \cdots \to H_{l_q} \to \mathrm{motive}\,\vec{e}\,(c\,\vec{a}), \qquad H_l = (\vec{y} : \vec{B}) \to \mathrm{motive}\,\vec{\imath}_l\,(a_l\,\vec{y}), $$
và hàm đệ quy nguyên thủy kết thúc bằng $\{\vec{\imath}\} \to (t : T\,\vec{p}\,\vec{\imath}) \to \mathrm{motive}\,\vec{\imath}\,t$. Quy tắc ι là $T.\mathrm{rec}\,\vec{f}\,\{\vec{e}\}\,(c_j\,\vec{a}) \to f_j\,\vec{a}\,\vec{h}$, với $h_l = \lambda \vec{y}.\,T.\mathrm{rec}\,\vec{f}\,\{\vec{\imath}_l\}\,(a_l\,\vec{y})$.

Nếu vế trái có kiểu, thì $c_j\,\vec{a} : T\,\vec{p}\,\vec{e}$, nên các chỉ số ẩn là $\vec{e}$, và vế trái có kiểu $\mathrm{motive}\,\vec{e}\,(c_j\,\vec{a})$. Ở vế phải, $f_j\,\vec{a}$ có kiểu $H_{l_1} \to \cdots \to \mathrm{motive}\,\vec{e}\,(c_j\,\vec{a})$. Dưới $\vec{y} : \vec{B}$, hạng thức $a_l\,\vec{y}$ có kiểu $T\,\vec{p}\,\vec{\imath}_l$, nên hàm đệ quy nguyên thủy tại các chỉ số $\vec{\imath}_l$ áp dụng được, và $h_l : H_l$. Chứng minh là chứng minh của @thm:indt-recursor-type với các chỉ số được mang theo.

Với `Vec`, bước là `Vec.rec nil cons {n + 1} (Vec.cons a v) ⟶ cons a v (Vec.rec nil cons {n} v)`, với `v : Vec α n`. Vế trái có kiểu `motive (n + 1) (Vec.cons a v)`. Ở vế phải, `cons : (a : α) → {n : Nat} → (v : Vec α n) → motive n v → motive (n + 1) (Vec.cons a v)` nhận `a`, `v` và giả thiết `Vec.rec nil cons v : motive n v`, nên vế phải có cùng kiểu.
:::

::: solution exr:indt-negative-bool
Cho $d = \lambda e.\,\mathrm{not}\,(\mathrm{unmk}\,e\,e) : E \to \mathrm{Bool}$ và $b = d\,(\mathrm{mk}\,d)$. Khi đó
$$ b \to_\beta \mathrm{not}\,(\mathrm{unmk}\,(\mathrm{mk}\,d)\,(\mathrm{mk}\,d)) \to \mathrm{not}\,(d\,(\mathrm{mk}\,d)) = \mathrm{not}\,b, $$
nên $b = \mathrm{not}\,b$ đúng theo tính phản xạ. Bằng phân tích trường hợp theo một giá trị boole $x$, $x \ne \mathrm{not}\,x$: các trường hợp là $\mathrm{true} \ne \mathrm{false}$ và $\mathrm{false} \ne \mathrm{true}$, đúng vì các hàm tạo khác nhau. Với $x = b$ điều này cho `False`. Lập luận này là của Cantor: $\mathrm{mk}$ sẽ là một ánh xạ từ $E \to \mathrm{Bool}$ vào $E$ có nghịch đảo trái. Nó chỉ cần một kiểu có hai giá trị khác nhau, không cần một loại phi vị từ, và hạng thức $b$ không có dạng chuẩn tắc, như trong phần 1 của @thm:indt-negative. Chương trình từ chối khai báo với thông báo `E occurs to the left of an arrow, in E`.
:::

::: solution exr:indt-w-initial-list
Một đại số cho $X \mapsto 1 + \alpha \times X$ trên $C$ là một giá trị $c_0 : C$ và một hàm $c_1 : \alpha \to C \to C$. Đặt $h = \mathrm{List.rec}\,c_0\,(\lambda x\,t\,r.\,c_1\,x\,r)$, phép gấp phải. Các quy tắc ι cho $h\,[\,] \equiv c_0$ và $h\,(x :: t) \equiv c_1\,x\,(h\,t)$ theo định nghĩa. Cho $k$ thỏa mãn cùng hai phương trình đó, và chứng minh $k\,l = h\,l$ bằng `List.rec` vào `Prop`. Tại $[\,]$ cả hai vế bằng $c_0$. Tại $x :: t$ giả thiết là $k\,t = h\,t$, và
$$ k\,(x :: t) = c_1\,x\,(k\,t) = c_1\,x\,(h\,t) = h\,(x :: t). $$
Bước ở giữa viết lại một giá trị, không phải một hàm. Trong kiểu W của các danh sách, các nhánh tại `some x` tạo thành một hàm $\mathrm{Unit} \to \mathrm{W}$, và ở đó bước này là $k \circ f = h \circ f$, cần đến tính ngoại diên của hàm. `List` có phần đuôi là một đối số có chính kiểu `List α`, với $r = 0$.
:::

::: solution exr:indt-compile-alt
Lấy động cơ `fun _ => Int`, sao cho $b_{x :: t} = \langle g\,t, b_t \rangle$ trong `List.below`. Cho $F$ là phép phân tích trường hợp
$$ F\,[\,]\,b = 0, \qquad F\,[a]\,b = a, \qquad F\,(a :: c :: l)\,b = a - c + b.2.1. $$
Kiểu của $b$ phụ thuộc vào danh sách. Trong trường hợp cuối, $b : \mathrm{List.below}\,(a :: c :: l)$ khai triển bằng các bước ι thành kiểu của các cặp $\langle v, \langle w, b' \rangle \rangle$ với $v$ là giá trị tại $c :: l$ và $w$ là giá trị tại $l$. Theo @prop:indt-compile, $g\,l \equiv F\,l\,b_l$, nên $g\,[\,] \equiv 0$, $g\,[a] \equiv a$, và $g\,(a :: c :: l) \equiv a - c + (b_{a :: c :: l}).2.1 = a - c + g\,l$, chính là các phương trình của `alt`. Với $l = [5, 3, 2]$, $b_l = \langle g\,[3, 2], \langle g\,[2], \langle g\,[\,], () \rangle \rangle \rangle$, và $g\,[5, 3, 2] \equiv 5 - 3 + g\,[2] \equiv 2 + 2 = 4$.
:::

::: solution exr:indt-dybjer1994
Quy tắc hình thành là $T : I \to \mathrm{Type}$. Một hàm tạo có kiểu
$$ c : (\vec{a} : \vec{A}) \to \big((\vec{y} : \vec{B}_1) \to T\,(e_1(\vec{a}, \vec{y}))\big) \to \cdots \to \big((\vec{y} : \vec{B}_q) \to T\,(e_q(\vec{a}, \vec{y}))\big) \to T\,(e_0(\vec{a})), $$
trong đó $T$ không xuất hiện trong $\vec{A}$, $\vec{B}_l$ hay $e_l$ nào. Viết $u_1, \dots, u_q$ cho các đối số đệ quy. Quy tắc khử nhận một động cơ $C : (i : I) \to T\,i \to \mathrm{Type}$ và với mỗi hàm tạo một trường hợp
$$ (\vec{a} : \vec{A}) \to (\vec{u}) \to \big((\vec{y} : \vec{B}_1) \to C\,(e_1(\vec{a}, \vec{y}))\,(u_1\,\vec{y})\big) \to \cdots \to C\,(e_0(\vec{a}))\,(c\,\vec{a}\,\vec{u}), $$
và cho $\mathrm{rec} : (i : I) \to (t : T\,i) \to C\,i\,t$. Quy tắc đẳng thức là $\mathrm{rec}\,(e_0(\vec{a}))\,(c\,\vec{a}\,\vec{u}) = f_c\,\vec{a}\,\vec{u}\,(\lambda \vec{y}.\,\mathrm{rec}\,(e_l(\vec{a}, \vec{y}))\,(u_l\,\vec{y}))_l$, và nó bảo toàn kiểu theo lập luận của @exr:indt-family-rec-type. Ở đây các đối số không đệ quy đứng trước, như trong lược đồ của Dybjer.

Với `Vec α`, $I = \mathbb{N}$: `nil` không có đối số và $e_0 = 0$, còn `cons` có $\vec{a} = (a, n)$, một $u : T\,n$ và $e_0 = n + 1$. Với `Fin`, `zero` có $\vec{a} = (n)$ và $e_0 = n + 1$, còn `succ` có $\vec{a} = (n)$, $u : T\,n$ và $e_0 = n + 1$. Với `Ev`, `zero` có $e_0 = 0$, còn `add_two` có $\vec{a} = (n)$, $u : T\,n$ và $e_0 = n + 2$.

Chỉ số $e_l$ chỉ được dùng $\vec{a}$ và $\vec{y}$. Một hàm tạo như $c : (u : T\,0) \to T\,(\mathit{size}\,u) \to T\,1$, có chỉ số thứ hai dùng đối số đệ quy $u$, cần một hàm $\mathit{size}$ trên $T$ được định nghĩa cùng với $T$, và điều đó nằm ngoài lược đồ.
:::

::: solution exr:indt-paulinmohring1993
Cho $a : A$. Định nghĩa $f = \mathrm{Or.rec}\,(\lambda \_.\,\mathrm{true})\,(\lambda \_.\,\mathrm{false}) : A \vee A \to \mathrm{Bool}$, với động cơ $\lambda \_.\,\mathrm{Bool}$ trong `Type`. Các quy tắc ι cho $f\,(\mathrm{Or.inl}\,a) \equiv \mathrm{true}$ và $f\,(\mathrm{Or.inr}\,a) \equiv \mathrm{false}$. Các hạng thức $\mathrm{Or.inl}\,a$ và $\mathrm{Or.inr}\,a$ là các chứng minh của cùng một mệnh đề $A \vee A$, nên chúng bằng nhau theo tính không phân biệt chứng minh, và tính tương đẳng cho $\mathrm{true} = f\,(\mathrm{Or.inl}\,a) = f\,(\mathrm{Or.inr}\,a) = \mathrm{false}$, điều này chứng minh `False`. Lean, nơi tính không phân biệt chứng minh là một quy tắc của đẳng thức định nghĩa, và Coq, nơi nó có thể được thêm vào như một tiên đề, đều từ chối `Or.rec` với một động cơ trong `Type`.

Lỗi nằm ở chỗ giá trị của $f$ phân biệt được hai chứng minh. Một mệnh đề quy nạp có thể khử vào `Type` khi không hàm nào làm được điều đó: khi nó không có hàm tạo nào, hoặc có một hàm tạo mà mọi đối số đều là chứng minh hoặc xuất hiện trong các chỉ số của kiểu kết quả của nó. `False`, `True`, `And`, `Eq` và `Acc` thuộc loại này. Chương 10 phát biểu quy tắc này.
:::
