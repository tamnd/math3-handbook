---
title: Lời giải
source: content/F1-proofs/12-lean-proofs/solutions.md
source_hash: "c7708aee"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:lp-read
1. Với mọi $f \colon A \to B$ và $g \colon B \to C$: nếu $\forall y \in B \; \exists x \in A \; f(x) = y$ và $\forall z \in C \; \exists y \in B \; g(y) = z$, thì $\forall z \in C \; \exists x \in A \; g(f(x)) = z$.
2. Câu “Giả sử $p \leq n$” mở đầu nó. Cụm “điều này không thể xảy ra với một số nguyên tố” kết thúc nó, và câu “Do đó $p > n$” nêu điều nó đã chứng minh.
3. $m = 6! + 1 = 721 = 7 \cdot 103$. Ước nguyên tố nhỏ nhất là $p = 7 > 6$; chứng minh cũng đúng với $p = 103$.
:::

::: answer chk:lp-write
1. “Cho $n$ là số lẻ. Khi đó $n = 2k + 1$ với một số nguyên $k$ nào đó. Do đó $n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, và $2k^2 + 2k$ là một số nguyên, nên $n^2$ là số lẻ.”
2. Từ “giả sử” (kèm “để đi đến mâu thuẫn”) mở đầu nó, và cụm “điều này mâu thuẫn với” khép nó lại.
3. Câu thứ ba: “Vì $f$ là toàn ánh, có $x \in A$ với $f(x) = y$.”
:::

::: answer chk:lp-faults
1. Nó chứng minh mệnh đề đảo: “nếu $n$ chẵn thì $n^2$ chẵn”. Khẳng định cần mệnh đề phản đảo: nếu $n$ lẻ thì $n^2$ lẻ.
2. Số nguyên tố 2 là số chẵn. Chứng minh quên rằng ước 2 của $2k$ có thể chính là số đó.
3. Mệnh đề thứ nhất đúng: lấy $\delta = \varepsilon / 2$. Mệnh đề thứ hai sai: với mỗi $\delta > 0$, cách chọn $\varepsilon = \delta$ làm nó sai.
:::

::: answer chk:lp-lean
1. Mục tiêu là `x ∈ A ∩ B`, với `hA : x ∈ A` và `hB : x ∈ B` trong ngữ cảnh.
2. Sau `rw [hk]` không có gì thay đổi, vì `b` không xuất hiện trong mục tiêu `c = a * (k * l)`, và `rw` thất bại khi nó không tìm thấy gì để viết lại. Trước hết `hl` phải đưa `b` vào mục tiêu.
3. `use 3`.
:::

::: answer chk:lp-find
1. `mul_comm` và `le_of_lt`.
2. Phát biểu của nó là `Nat.succ_le_of_lt : n < m → n.succ ≤ m`: nếu $n < m$ thì $n + 1 \leq m$.
3. Thay đổi mục tiêu: chứng minh một mệnh đề tổng quát hơn, hoặc tách mục tiêu thành các phần bằng `constructor` hay `have`. Thử `apply?`, tactic này liệt kê các bổ đề để lại các mục tiêu mới. Tìm trong tài liệu, Loogle hoặc LeanSearch theo dạng của mệnh đề. Nếu Mathlib không có bổ đề như vậy, hãy tự chứng minh nó thành một `theorem` riêng.
:::

::: answer chk:lp-checks
1. Không. Với $n = 0$, `0 - 1` bằng `0` trong `ℕ`, và `0 < 0` sai. Một mệnh đề đúng là `∀ n : ℕ, 0 < n → n - 1 < n`, và `omega` chứng minh được nó.
2. Chẳng hạn `theorem all_primes_odd : ∃ p : ℕ, p.Prime ∧ p % 2 = 1 := ⟨3, by norm_num⟩`. Nó nói rằng có một số nguyên tố lẻ, chứ không nói rằng mọi số nguyên tố đều lẻ.
3. Số 1. Số 0 không được chấp nhận: 2 chia hết 0, và 2 không bằng 1 cũng không bằng 0.
:::

## Lời giải bài tập

::: solution exr:lp-find-goal
1. Cho $a, b \in \mathbb{Z}$ với $a \mid b$. Khi đó $a^2 \mid b^2$. Một chứng minh trực tiếp. Câu đầu: “Cho $a \mid b$, chẳng hạn $b = ak$ với $k \in \mathbb{Z}$.” Câu cuối: “Vậy $b^2 = a^2 k^2$, và $a^2 \mid b^2$.”
2. Cho $f(x) = 3x - 7$. Khi đó $f$ là đơn ánh và toàn ánh. Hai chứng minh trực tiếp, hoặc một chứng minh với hàm ngược $g(y) = (y + 7)/3$. Câu đầu: “Ta chỉ ra rằng $g(y) = (y + 7)/3$ là một hàm ngược của $f$.” Câu cuối: “Vậy $f$ có hàm ngược, và $f$ là một song ánh.”
3. Cho $n \geq 1$. Khi đó $1 + 3 + \dots + (2n - 1) = n^2$. Quy nạp trên $n$. Câu đầu: “Ta dùng quy nạp trên $n$, bắt đầu từ $n = 1$.” Câu cuối: “Theo quy nạp, công thức đúng với mỗi $n \geq 1$.”
4. Không có số chẵn $m$ nào với $m \geq n$ với mọi số chẵn $n$. Một chứng minh bằng phản chứng. Câu đầu: “Giả sử $m$ là số chẵn lớn nhất.” Câu cuối: “Điều này mâu thuẫn với cách chọn $m$, vì $m + 2$ là số chẵn và lớn hơn.”
:::

::: solution exr:lp-find-fault
1. Chứng minh này chứng minh mệnh đề đảo, “nếu $n$ lẻ thì $n^2$ lẻ”. Khẳng định là đúng: mệnh đề phản đảo của nó, “nếu $n$ chẵn thì $n^2$ chẵn”, có một chứng minh trực tiếp.
2. “Bỏ $A$” không phải là một quy tắc của phép hợp; nó giản ước như thể $\cup$ là $+$. Khẳng định là sai: $A = \{1\}$, $B = \{1\}$, $C = \varnothing$ cho $A \cup B = A \cup C = \{1\}$, nhưng $B \neq C$.
3. Chia cho $x - 2$ là giả sử $x \neq 2$, và chia cho $x - 3$ là giả sử $x \neq 3$. Khẳng định là đúng. Một chứng minh đúng: một tích bằng 0 khi và chỉ khi có một thừa số bằng 0, nên $x = 2$ hoặc $x = 3$.
4. Các lượng từ sai thứ tự. Chứng minh chỉ ra $\forall x > 0 \; \exists y > 0 \; y < x$, và điều này đúng. Nó không cho một số thực dương nhỏ nhất, và cũng không có số nào như vậy: cùng chứng minh đó cho thấy mỗi số dương đều có một số dương nhỏ hơn.
:::

::: solution exr:lp-words
“Cho $m$ và $n$ là các số nguyên lẻ. Khi đó $m = 2k + 1$ và $n = 2l + 1$ với các số nguyên $k$ và $l$ nào đó. Do đó $m + n = 2k + 2l + 2 = 2(k + l + 1)$. Vì $k + l + 1$ là một số nguyên, $m + n$ là số chẵn.” Lỗi thứ hai là dùng chữ $k$ cho cả hai số, và như vậy chỉ chứng minh được khẳng định khi $m = n$ (@pit:pf-same-letter).
:::

::: solution exr:lp-lean-odd-square
Trên giấy, $(2k + 1)^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1$, nên nhân chứng là $2k^2 + 2k$:

```lean
example (n : ℤ) (h : Odd n) : Odd (n ^ 2) := by
  rcases h with ⟨k, hk⟩
  use 2 * k ^ 2 + 2 * k
  rw [hk]
  ring
```
:::

::: solution exr:lp-lean-subset-trans
Trên giấy: cho $x \in A$. Khi đó $x \in B$, vì $A \subseteq B$, và do đó $x \in C$, vì $B \subseteq C$.

```lean
example {α : Type} (A B C : Set α) (h1 : A ⊆ B) (h2 : B ⊆ C) : A ⊆ C := by
  intro x hx
  exact h2 (h1 hx)
```

Ở đây `h1 hx` là một chứng minh của `x ∈ B`, và `h2 (h1 hx)` là một chứng minh của `x ∈ C`.
:::

::: solution exr:lp-rewrite-proof
*Khẳng định.* $\sqrt3$ là số vô tỉ.

*Chứng minh.* Giả sử, để đi đến mâu thuẫn, rằng $\sqrt3 = \frac{a}{b}$ với các số nguyên $a$ và $b > 0$, và phân số này tối giản. Khi đó $a^2 = 3b^2$, nên $3 \mid a^2$. Vì 3 là số nguyên tố, suy ra $3 \mid a$. Đặt $a = 3c$. Khi đó $9c^2 = 3b^2$, nên $b^2 = 3c^2$, và theo cùng cách đó $3 \mid b$. Vậy 3 chia hết cả $a$ lẫn $b$, điều này mâu thuẫn với việc chọn phân số tối giản. Do đó $\sqrt3$ là số vô tỉ.

Bước “$3 \mid a^2$ cho $3 \mid a$” dùng sự kiện: một số nguyên tố chia hết một tích thì chia hết một thừa số (@thm:euclid-lemma). Nếu không dùng sự kiện này, ta có thể kiểm tra ba số dư của $a$ khi chia cho 3, như ở @thm:division-algorithm: bình phương của một số không phải là bội của 3 có số dư 1. Sự tồn tại của phân số tối giản dùng ước chung lớn nhất của Chương 8.
:::

::: solution exr:lp-converse-proof
1. Sinh viên đó đã chứng minh: nếu $x^2 + 1 \geq 2x$ thì $(x - 1)^2 \geq 0$.
2. *Chứng minh.* Cho $x \in \mathbb{R}$. Khi đó $(x - 1)^2 \geq 0$, vì một bình phương không âm. Khai triển ta được $x^2 - 2x + 1 \geq 0$, và cộng $2x$ vào hai vế ta được $x^2 + 1 \geq 2x$.
3. Khẳng định: với mỗi số thực $x$, $x = -x$. Chuỗi: “$x = -x$, nên $x^2 = (-x)^2$, nên $x^2 = x^2$, đúng.” Mỗi bước đều đúng, nhưng khẳng định sai với $x = 1$. Bước đầu tiên không đảo ngược được: $a^2 = b^2$ không cho $a = b$. Một bước nhân hai vế với 0 cũng hỏng theo cùng cách.
:::

::: solution exr:lp-lean-dvd-trans
Trên giấy: nếu $b = ak$ thì $bc = a(kc)$, nên nhân chứng là $kc$.

```lean
example (a b c : ℤ) (h : a ∣ b) : a ∣ b * c := by
  rcases h with ⟨k, hk⟩
  use k * c
  rw [hk]
  ring
```
:::

::: solution exr:lp-lean-decide-omega
1. `decide` chứng minh được nó: có mười trường hợp, mỗi trường hợp là một phép tính.
2. `omega` chứng minh được nó: đây là số học tuyến tính có số dư, và $n \bmod 6 = 5$ cho $n = 6q + 5 = 3(2q + 1) + 2$.
3. Không tactic nào: `decide` không kiểm tra được vô hạn trường hợp, và `omega` không xử lý $n^2$, vì nó không tuyến tính. Trên giấy: $n$ có số dư 0, 1 hoặc 2 khi chia cho 3, và khi đó $n^2$ có số dư 0, 1 hoặc 1.
4. `decide` chứng minh được nó, vì cả hai vế đều được tính ra. (`norm_num` cũng làm được.)
:::

::: solution exr:lp-lean-fix-statement
1. `s1` sai với $n = 0$ và $n = 1$, khi `n - 2` bằng 0. Hãy thêm giả thiết `(h : 2 ≤ n)`; khi đó `omega` chứng minh được nó.
2. `s2` chỉ nói nửa đầu. Hãy thêm nửa sau: `0 ≤ x ^ 2 ∧ (x ^ 2 = 0 ↔ x = 0)`.
3. `s3` nói rằng có một số chẵn. Có vô hạn số chẵn: `∀ n : ℕ, ∃ m, n < m ∧ Even m`.
4. `s4` sai với $b = 0$, khi `a / 0 * 0 = 0`. Hãy thêm giả thiết `(hb : b ≠ 0)`.

Các mệnh đề đã sửa, cùng chứng minh:

```lean
theorem s1 (n : ℕ) (h : 2 ≤ n) : n - 2 + 2 = n := by omega
theorem s2 (x : ℝ) : 0 ≤ x ^ 2 ∧ (x ^ 2 = 0 ↔ x = 0) := ⟨sq_nonneg x, by simp⟩
theorem s3 : ∀ n : ℕ, ∃ m, n < m ∧ Even m :=
  fun n => ⟨2 * n + 2, by omega, ⟨n + 1, by ring⟩⟩
theorem s4 (a b : ℚ) (hb : b ≠ 0) : a / b * b = a := by field_simp
```
:::

## Gợi ý

::: hint exr:lp-formalize-three
1. Trên giấy, $(k + 1)^3 + 2(k + 1) = (k^3 + 2k) + 3(k^2 + k + 1)$. Trong Lean, sau `rcases ih with ⟨c, hc⟩`, hãy dùng `use c + k ^ 2 + k + 1` và viết lại bằng đẳng thức này, được chứng minh bằng `ring`:

```lean
theorem three_dvd (n : ℕ) : 3 ∣ n ^ 3 + 2 * n := by
  induction n with
  | zero => norm_num
  | succ k ih =>
    rcases ih with ⟨c, hc⟩
    use c + k ^ 2 + k + 1
    rw [show (k + 1) ^ 3 + 2 * (k + 1) = (k ^ 3 + 2 * k) + 3 * (k ^ 2 + k + 1) by ring, hc]
    ring
```

2. Hãy tách thành ba số dư bằng `omega`, và rút gọn bằng `Nat.pow_mod`:

```lean
theorem sq_mod_three (n : ℕ) : n ^ 2 % 3 ≠ 2 := by
  rcases (by omega : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2) with h | h | h <;>
    simp [Nat.pow_mod, h]
```

Ký hiệu `<;>` chạy tactic tiếp theo trên mỗi mục tiêu trong ba mục tiêu.

3. Chứng minh của @ex:lp-dvd-trans với hai nhân chứng và `use u * k + v * l`:

```lean
theorem dvd_lin (d a b u v : ℤ) (ha : d ∣ a) (hb : d ∣ b) : d ∣ u * a + v * b := by
  rcases ha with ⟨k, hk⟩
  rcases hb with ⟨l, hl⟩
  use u * k + v * l
  rw [hk, hl]
  ring
```
:::

::: hint exr:lp-intent
1. Nó nói rằng không có số hữu tỉ $q$ nào với $q = 2q$, điều này sai ($q = 0$), và nó không nói gì về $\sqrt2$. Tốt hơn: `Irrational (Real.sqrt 2)`, hoặc `¬ ∃ q : ℚ, q * q = 2`.
2. Nó đúng, vì $A = A$ với mỗi tập $A$, và nó không nói gì về $f$. Tốt hơn: `∃ A : Set ℕ, ∀ n, f n ≠ A`, hoặc `¬ Function.Surjective f`.
3. Nó đúng với $i = j$. Tốt hơn: `∃ i j, i ≠ j ∧ f i = f j`.
4. Nó sai với $b = 0$, khi `a * 0 / 0 = 0`. Tốt hơn: thêm `(hb : 0 < b)`.
:::

::: hint exr:lp-find-lemmas
Các tên, cùng các phát biểu mà `#check` in ra:

```text
@Nat.dvd_antisymm : ∀ {m n : ℕ}, m ∣ n → n ∣ m → m = n
Int.gcd_dvd_left : ∀ (a b : ℤ), ↑(a.gcd b) ∣ a
@mul_pos : ∀ {α : Type u_1} [inst : MulZeroClass α] {a b : α} [inst_1 : Preorder α]
  [PosMulStrictMono α], 0 < a → 0 < b → 0 < a * b
@Nat.exists_prime_and_dvd : ∀ {n : ℕ}, n ≠ 1 → ∃ p, Nat.Prime p ∧ p ∣ n
@Function.Injective.comp : ∀ {α : Sort u_1} {β : Sort u_2} {γ : Sort u_3} {g : β → γ}
  {f : α → β}, Function.Injective g → Function.Injective f → Function.Injective (g ∘ f)
```

Ở phần 2, ước chung lớn nhất của hai số nguyên trong Mathlib là một số tự nhiên, và mũi tên `↑` biến nó thành một số nguyên. Ở phần 3, bổ đề đúng trong mọi vành sắp thứ tự, nên nó có nhiều đối số trong dấu ngoặc vuông, mà Lean tự tìm. Ở phần 4, giả thiết là $n \neq 1$, yếu hơn $n \geq 2$: số 0 cũng có một ước nguyên tố.
:::

::: hint exr:lp-infinitely-many-primes
Phần 1 là chứng minh của @ex:lp-euclid, từng bước một. Tactic `by_contra h` cho `h : ¬ n < p`, và `not_lt.mp h` biến nó thành `p ≤ n`:

```lean
theorem exists_prime_gt' (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hm : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  have hp := Nat.minFac_prime hm
  refine ⟨(n.factorial + 1).minFac, ?_, hp⟩
  by_contra h
  have h1 : (n.factorial + 1).minFac ∣ n.factorial :=
    Nat.dvd_factorial hp.pos (not_lt.mp h)
  have h2 : (n.factorial + 1).minFac ∣ n.factorial + 1 := Nat.minFac_dvd _
  have h3 : (n.factorial + 1).minFac ∣ 1 := (Nat.dvd_add_right h1).mp h2
  exact hp.one_lt.ne' (Nat.dvd_one.mp h3)
```

Dòng `refine ⟨(n.factorial + 1).minFac, ?_, hp⟩` đưa ra nhân chứng và chứng minh tính nguyên tố, và để lại bất đẳng thức như một mục tiêu. Với phần 2, hãy giả sử tập có một cận trên $N$, và áp dụng phần 1 cho $N$:

```lean
theorem primes_infinite' : {p : ℕ | p.Prime}.Infinite := by
  apply Set.infinite_of_not_bddAbove
  rintro ⟨N, hN⟩
  rcases exists_prime_gt' N with ⟨p, hlt, hp⟩
  have := hN hp
  omega
```

`#print axioms primes_infinite'` chỉ cho thấy ba tiên đề chuẩn.
:::

::: hint exr:lp-my-prime
`Nat.prime_def` nói rằng `p.Prime` là `2 ≤ p ∧ ∀ m, m ∣ p → m = 1 ∨ m = p`. Vậy `rw [Nat.prime_def]` biến mục tiêu thành định nghĩa của `MyPrime'`, và `rfl` đóng nó lại. Với phần thứ hai, `MyPrime 0` không đúng tại $d = 2$:

```lean
theorem myPrime_iff (p : ℕ) (hp : p ≠ 1) : MyPrime p ↔ MyPrime' p := by
  constructor
  · intro h
    refine ⟨?_, h⟩
    by_contra h2
    have h0 : p = 0 := by omega
    have h3 := h 2 (by rw [h0]; exact dvd_zero 2)
    omega
  · intro h
    exact h.2
```
:::
