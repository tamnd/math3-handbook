---
title: Lời giải
source: content/F3-set-theory/11-sets-in-lean/solutions.md
source_hash: "77879aa0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stl-types-sets
1. Kiểu của nó là `Set ℕ`, và theo định nghĩa `6 ∈ {n | n % 3 = 0}` là phát biểu `6 % 3 = 0`.
2. Một tập `A : Set α` nằm bên trong kiểu `α`, nên phần bù của nó là tập các hạng thức của `α` không thuộc `A`. Trong ZFC không có kiểu cố định nào bao quanh một tập, và phần bù của một tập sẽ là một lớp thực sự.
3. Không. Các phần tử của `evens : Set ℕ` là các số tự nhiên, và `evens` không phải là một số tự nhiên, nên `evens ∈ evens` không qua được bước kiểm tra kiểu.
:::

::: answer chk:stl-cardinal
1. Trong `Type 3`, theo @prop:stl-cardinal-quotient.
2. `#ℕ` thuộc `Cardinal.{0}` còn `#(ULift.{1} ℕ)` thuộc `Cardinal.{1}`, và Lean chỉ so sánh các hạng thức cùng một kiểu. Bạn phải nâng vế trái lên trước: `Cardinal.lift.{1} #ℕ = #(ULift.{1} ℕ)`.
3. Tính so sánh được của các kiểu, `Function.Embedding.total`, và do đó tính toàn phần của thứ tự trên các bản số.
:::

::: answer chk:stl-ordinal
1. Số thứ tự $5$: thứ tự trên `Fin 5` là một thứ tự tuyến tính hữu hạn có năm phần tử.
2. Rằng `α` tương đương với một kiểu nào đó trong `Type 0`.
3. `Ordinal.univ.{0, 1}` là một hạng thức của `Ordinal.{1}`, kiểu này nằm trong `Type 2`. `Ordinal.{0}` nằm trong `Type 1`.
:::

::: answer chk:stl-choice
1. Nó dùng `h.some`, đến từ `Classical.choice`, và Lean không thể tính ra một giá trị từ tiên đề đó.
2. `propext`, `Classical.choice` và `Quot.sound`.
3. Không. `decide` tính giá trị của một thủ tục quyết định, và `#print axioms` không cho thấy tiên đề nào với một chứng minh như vậy.
:::

::: answer chk:stl-zfset
1. Ví dụ `PSet.mk Bool A` với `A false = ∅` và `A true = {∅}`, và `PSet.mk (Fin 3) B` với `B 0 = ∅`, `B 1 = {∅}` và `B 2 = ∅`. Cây thứ hai lặp lại con $\emptyset$, và cả hai đều cho $\{\emptyset, \{\emptyset\}\}$.
2. Hai tiền tập hợp có cùng các phần tử có thể khác nhau như các cây, chẳng hạn bởi các kiểu chỉ số của chúng. ZFC cần tiên đề ngoại diên, nên `ZFSet` đồng nhất chúng.
3. Tiên đề chính quy (@def:zfc-foundation): mỗi tập khác rỗng có một phần tử rời với nó.
:::

::: answer chk:stl-milestone
1. `False`, với giả thiết `h : 2 ^ ℵ₀ = ℵ_ ω`.
2. Bổ đề `cof_aleph_omega` sẽ thay đổi. Độ đồng cuối của $\aleph_{\omega_1}$ là $\aleph_1$, nên chứng minh sẽ nhận được $\aleph_0 < \aleph_1$, đây không phải là mâu thuẫn. Một chứng minh cần thông tin khác, và @cor:cof-continuum-not-aleph-omega không cho thông tin đó.
3. Bổ đề `cof_omega` nói rằng $\operatorname{cf} \omega_\alpha = \operatorname{cf} \alpha$ chỉ với $\alpha$ là số thứ tự giới hạn. Với $\alpha$ là số thứ tự kế tiếp, $\omega_\alpha$ là chính quy.
:::

::: answer chk:stl-comparison
1. Kiểu `Ordinal.{0}`, nằm trong `Type 1`.
2. `3 : ℕ` và `π : ℝ` là các hạng thức, không phải các tập, và `∈` cần ở vế phải một tập có các phần tử mang kiểu của vế trái. `ℝ` không có thể hiện nào của quan hệ thuộc.
3. Bản số của `Cardinal.{0}`, như một bản số của `Cardinal.{1}`, là không đếm được, chính quy và giới hạn mạnh.
:::

## Bài tập

::: solution exr:stl-read
1. Với mọi tập $A$ và $B$ cùng kiểu, $A \cap B \subseteq A$. Đây là một sự kiện của F1, suy ra từ định nghĩa của giao.
2. Tập lũy thừa của $\mathbb{N}$ có bản số $2^{\aleph_0}$. Chứng minh viết lại $\#\mathcal{P}(\mathbb{N})$ thành $2^{\#\mathbb{N}}$, rồi $\#\mathbb{N}$ thành $\aleph_0$; đây là một phần của @prop:crd-continuum.
3. Mỗi bản số $c$ nhỏ hơn $2^c$: định lý Cantor.
:::

::: solution exr:stl-names
```lean
example (c : Cardinal) : c < 2 ^ c := cantor c
example (α β : Type) (f : α → β) (g : β → α)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    ∃ h : α → β, Function.Bijective h := Function.Embedding.schroeder_bernstein hf hg
example (κ : Cardinal) (h : ℵ₀ ≤ κ) : κ * κ = κ := mul_eq_self h
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
```

Đây là định lý Cantor, định lý Schröder-Bernstein, @thm:crd-hessenberg và nghịch lý Burali-Forti dưới dạng của @prop:stl-not-small.
:::

::: solution exr:stl-set-ops
```lean
def threes : Set ℕ := {n | n % 3 = 0}
def evens' : Set ℕ := {n | n % 2 = 0}
example : 6 ∈ evens' ∩ threes := ⟨rfl, rfl⟩
example : 4 ∉ evens' ∩ threes := fun h => absurd (show 4 % 3 = 0 from h.2) (by decide)
example : 3 ∈ evens' ∪ threes := Or.inr rfl
```

Một phần tử của một giao là một cặp chứng minh, nên `⟨rfl, rfl⟩` chứng minh `6 % 2 = 0` và `6 % 3 = 0`. Với phát biểu thứ hai, `h.2` sẽ chứng minh `4 % 3 = 0`, điều mà `decide` bác bỏ. Một phần tử của một hợp là một chứng minh của một vế; `Or.inr` lấy vế phải.
:::

::: solution exr:stl-card-bool
```lean
example : #Bool = 2 := by simp
example : #(Fin 2) = #Bool := mk_congr finTwoEquiv
```

`simp` biết bản số của một kiểu hữu hạn. `finTwoEquiv` là tương đương giữa `Fin 2` và `Bool`, và `mk_congr` biến nó thành một đẳng thức giữa các bản số, theo @prop:stl-cardinal-quotient.
:::

::: solution exr:stl-set-ext
```lean
example {α : Type} (A B C : Set α) : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_union]
  tauto
example {α : Type} (A B : Set α) : (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ := by
  ext x
  simp
```

Sau `ext x`, mục tiêu là `x ∈ A ∩ (B ∪ C) ↔ x ∈ A ∩ B ∨ x ∈ A ∩ C`. Bước `simp only` biến các quan hệ thuộc thành “và” và “hoặc”, và `tauto` chứng minh luật logic còn lại. Ở phát biểu thứ hai, `simp` làm cả hai bước.
:::

::: solution exr:stl-set-diff
```lean
example {α : Type} (A B : Set α) : A \ B ⊆ A := fun _ hx => hx.1
example {α : Type} (A B : Set α) : (A \ B) ∩ B = ∅ := by
  ext x
  simp only [Set.mem_inter_iff, Set.mem_sdiff, Set.mem_empty_iff_false, iff_false]
  tauto
```

Một chứng minh của `x ∈ A \ B` là một cặp gồm một chứng minh của `x ∈ A` và một chứng minh của `x ∉ B`, nên `hx.1` là thành phần thứ nhất. Ở phát biểu thứ hai, mục tiêu sau `simp only` là `¬ ((x ∈ A ∧ x ∉ B) ∧ x ∈ B)`.
:::

::: solution exr:stl-card-fin
```lean
example (n : ℕ) : #(Fin n) = n := by simp
example : #(Fin 3 × Fin 4) = 12 := by simp
```

`simp` dùng `mk_fin` và quy tắc $\#(\alpha \times \beta) = \#\alpha \cdot \#\beta$, và nó tính $3 \cdot 4 = 12$ trong các bản số.
:::

::: solution exr:stl-aleph0
```lean
example : ℵ₀ + ℵ₀ = ℵ₀ := aleph0_add_aleph0
example : ℵ₀ * ℵ₀ = ℵ₀ := aleph0_mul_aleph0
example : ℵ₀ * ℵ₀ = ℵ₀ := mul_eq_self le_rfl
```

Trong chứng minh thứ ba, `mul_eq_self` cần $\aleph_0 \le \aleph_0$, và `le_rfl` cho điều đó.
:::

::: solution exr:stl-card-set-nat
```lean
example : #(Set ℕ) = 2 ^ ℵ₀ := by rw [mk_set, mk_nat]
example : #ℕ < #(Set ℕ) := by rw [mk_set]; exact cantor _
```

Sau `rw [mk_set]`, mục tiêu là $\#\mathbb{N} < 2^{\#\mathbb{N}}$, chính là định lý Cantor.
:::

::: solution exr:stl-continuum-omega-omega
```lean
theorem cof_aleph_omega_add : (ℵ_ (ω + ω)).ord.cof = ℵ₀ := by
  rw [ord_aleph, cof_omega (isSuccLimit_add ω isSuccLimit_omega0),
    cof_add _ omega0_ne_zero, cof_omega0]
example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ (ω + ω) := by
  intro h
  have key := lt_cof_ord_power (a := ℵ₀) (b := 2) le_rfl one_lt_two
  rw [h, cof_aleph_omega_add] at key
  exact lt_irrefl _ key
```

Số thứ tự $\omega + \omega$ là một số thứ tự giới hạn, theo `isSuccLimit_add`, nên $\operatorname{cf} \omega_{\omega + \omega} = \operatorname{cf}(\omega + \omega)$. Theo `cof_add`, $\operatorname{cf}(\omega + \omega) = \operatorname{cf} \omega = \aleph_0$. Phần còn lại là chứng minh của Mục 11.6 với $\omega + \omega$ thay cho $\omega$.
:::

::: solution exr:stl-omega-transitive
```lean
theorem mem_ofNat_mem_omega (n : ℕ) (z : ZFSet) (hz : z ∈ ZFSet.mk (PSet.ofNat n)) :
    z ∈ ZFSet.omega := by
  induction n generalizing z with
  | zero => exact absurd hz (ZFSet.notMem_empty z)
  | succ n ih =>
    have e : ZFSet.mk (PSet.ofNat (n + 1)) =
        insert (ZFSet.mk (PSet.ofNat n)) (ZFSet.mk (PSet.ofNat n)) := rfl
    rw [e, ZFSet.mem_insert_iff] at hz
    rcases hz with rfl | hz
    · exact ⟨⟨n⟩, PSet.Equiv.rfl⟩
    · exact ih z hz

example : ZFSet.omega.IsTransitive := by
  intro y hy z hz
  induction y using Quotient.inductionOn with
  | h x =>
    obtain ⟨⟨n⟩, h⟩ := hy
    rw [ZFSet.mk_eq, ZFSet.sound h] at hz
    exact mem_ofNat_mem_omega n z hz
```

Trên giấy: các phần tử của $\omega$ là các tập $n$, và các phần tử của $n + 1 = n \cup \{n\}$ là $n$ và các phần tử của $n$. Bằng quy nạp trên $n$, mỗi phần tử của $n$ là một phần tử của $\omega$. Trong Lean, tập của `PSet.ofNat 0` là tập rỗng, không có phần tử nào. Ở bước quy nạp, phần tử là tập của `PSet.ofNat n`, tập này thuộc `ZFSet.omega` tại chỉ số `n`, hoặc là một phần tử của nó, theo giả thiết quy nạp. Với định lý, một phần tử `y` của `ZFSet.omega` bằng theo nghĩa ngoại diên với một `PSet.ofNat n` nào đó, nên một phần tử `z` của `y` là một phần tử của tập đó.
:::

::: solution exr:stl-not-small
```lean
example : ¬ Small.{0} Ordinal.{0} := not_small_ordinal
example : ¬ ∃ α : Type, Nonempty (Ordinal.{0} ≃ α) := by
  rintro ⟨α, ⟨e⟩⟩
  exact not_small_ordinal (Small.mk' e)
```

Một tương đương với một kiểu của `Type 0` làm cho `Ordinal.{0}` nhỏ, theo `Small.mk'`, điều này mâu thuẫn với `not_small_ordinal`. Trong Chương 3, mâu thuẫn là các số thứ tự sẽ tạo thành một tập. Ở đây kiểu của mọi số thứ tự của `Type 0` tồn tại, nhưng nó không thể là một kiểu của `Type 0`, đây là cùng lập luận đó ở tầng cao hơn một bậc (@prop:stl-not-small).
:::

::: solution exr:stl-pset-equal
```lean
example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = {∅} := by
  apply ZFSet.ext
  intro z
  rw [ZFSet.mem_singleton]
  induction z using Quotient.inductionOn with
  | h x =>
    rw [ZFSet.mk_eq, ZFSet.mk_mem_iff]
    constructor
    · rintro ⟨b, h⟩
      exact ZFSet.sound h
    · intro h
      exact ⟨true, ZFSet.exact h⟩
```

Theo tiên đề ngoại diên, chỉ cần chứng minh rằng một tập `z` là phần tử của vế trái khi và chỉ khi `z = ∅`. Viết `z` thành tập của một tiền tập hợp `x`. Khi đó `x` là một phần tử của tiền tập hợp khi `x` bằng theo nghĩa ngoại diên với một trong hai con của nó, và cả hai con đều là `∅`. Vậy quan hệ thuộc nói rằng `x` bằng theo nghĩa ngoại diên với `∅`, đó là phát biểu `ZFSet.mk x = ∅`. `ZFSet.sound` và `ZFSet.exact` chuyển qua lại giữa hai dạng.
:::

::: solution exr:stl-axioms
```lean
theorem pow_example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ₀ := (cantor ℵ₀).ne'
#print axioms pow_example
```

Bài báo về Mathlib nói rằng thư viện có nền tảng kiểu phụ thuộc và tập trung vào toán học cổ điển. Logic của Lean là một lý thuyết kiểu, và thư viện dùng ba tiên đề trên nền đó. Với `pow_example`, Lean liệt kê `propext`, `Classical.choice` và `Quot.sound`. Phần lớn các định lý về bản số cho thấy cả ba, vì thứ tự trên các bản số dùng tiên đề chọn: tính toàn phần của nó đến từ `Function.Embedding.total` (Mục 11.2). Một định lý được chứng minh bằng `decide` trên các số tự nhiên, như `two_ne_three` của Mục 11.4, không dùng tiên đề nào.
:::

::: solution exr:stl-ch-formal
```lean
def CH : Prop := (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1
example : CH ↔ (2 : Cardinal.{0}) ^ ℵ₀ = ℵ_ 1 := Iff.rfl
```

Han và van Doorn định nghĩa, bên trong Lean, các công thức của logic bậc nhất và lý thuyết ZFC như một tập các công thức như vậy. Giả thuyết continuum là một công thức của ngôn ngữ đó. Định lý của họ nói rằng cả nó lẫn phủ định của nó đều không có chứng minh hình thức từ ZFC, và họ chứng minh điều này bằng các mô hình giá trị Boole, được dựng trong Lean bằng phương pháp forcing. Phát biểu `CH` ở đây không phải là một công thức của ngôn ngữ đó: nó là một phát biểu của Lean về kiểu `Cardinal.{0}`. Vậy định lý của họ nói về tính khả chứng trong lý thuyết hình thức ZFC, và tự nó không giải quyết `CH` trong Lean.
:::
