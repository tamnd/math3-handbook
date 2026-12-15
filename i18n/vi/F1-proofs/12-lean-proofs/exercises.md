---
title: Bài tập
source: content/F1-proofs/12-lean-proofs/exercises.md
source_hash: "60b551a7"
translator: agent
reviewed_by: ""
---

::: exercise exr:lp-find-goal {level=1}
Với mỗi khẳng định, hãy viết mục tiêu dưới dạng “Cho ... Khi đó ...”, nêu tên phương pháp chứng minh phù hợp với nó, và viết câu đầu và câu cuối của một chứng minh.

1. Với mọi số nguyên $a$ và $b$, nếu $a \mid b$ thì $a^2 \mid b^2$.
2. Hàm $f : \mathbb{R} \to \mathbb{R}$, $f(x) = 3x - 7$, là một song ánh.
3. Với mỗi $n \geq 1$, $1 + 3 + \dots + (2n - 1) = n^2$.
4. Không có số chẵn lớn nhất.
:::

::: exercise exr:lp-find-fault {level=1}
Mỗi chứng minh có một lỗi. Hãy tìm dòng có lỗi, gọi tên lỗi bằng các từ của @sec:common-faults, và cho biết khẳng định có đúng không.

1. Khẳng định: nếu $n^2$ lẻ thì $n$ lẻ. “Chứng minh: cho $n$ lẻ, $n = 2k + 1$. Khi đó $n^2 = 4k^2 + 4k + 1$ là số lẻ.”
2. Khẳng định: với mọi tập $A$, $B$, $C$, nếu $A \cup B = A \cup C$ thì $B = C$. “Chứng minh: bỏ $A$ ở cả hai vế.”
3. Khẳng định: $x^2 - 5x + 6 = 0$ có các nghiệm 2 và 3, và không có nghiệm nào khác. “Chứng minh: $x^2 - 5x + 6 = (x - 2)(x - 3)$. Chia cho $x - 2$ ta được $x = 3$, và chia cho $x - 3$ ta được $x = 2$.”
4. Khẳng định: với mỗi số thực $x > 0$ có một số thực $y > 0$ với $y < x$, nên có một số thực dương nhỏ nhất. “Chứng minh: cho $x > 0$ và $y = x / 2$.”
:::

::: exercise exr:lp-words {level=1}
Hãy viết lại chứng minh dưới đây bằng các từ của @sec:writing-proofs: mỗi câu một khẳng định, một lý do cho mỗi bước, và không dùng ký hiệu thay cho lời. “$m$ lẻ $\Rightarrow$ $m = 2k+1$, $n$ lẻ $\Rightarrow$ $n = 2k+1$, $m + n = 4k + 2 = 2(2k+1)$ $\therefore$ chẵn.” Sau đó hãy tìm lỗi thứ hai trong nó, lỗi này không nằm ở cách dùng từ.
:::

::: exercise exr:lp-lean-odd-square {level=1 lean=true}
Hãy hoàn thành chứng minh rằng bình phương của một số nguyên lẻ là số lẻ. Mathlib viết `Odd n` là “có một `k` với `n = 2 * k + 1`”.

```lean
example (n : ℤ) (h : Odd n) : Odd (n ^ 2) := by
  rcases h with ⟨k, hk⟩
  use sorry
  rw [hk]
  ring
```

Hãy tìm nhân chứng trên giấy trước.
:::

::: exercise exr:lp-lean-subset-trans {level=1 lean=true}
Hãy chứng minh trong Lean rằng $A \subseteq B$ và $B \subseteq C$ cho $A \subseteq C$. Hãy viết chứng minh trên giấy trước, rồi dùng `intro` và `exact`.

```lean
example {α : Type} (A B C : Set α) (h1 : A ⊆ B) (h2 : B ⊆ C) : A ⊆ C := by
  sorry
```

Gợi ý: `h1` là một hàm biến một chứng minh của `x ∈ A` thành một chứng minh của `x ∈ B`.
:::

::: exercise exr:lp-rewrite-proof {level=2}
Sau đây là bản nháp đầu tiên của một chứng minh. Hãy viết lại nó cho tốt, theo thứ tự của @sec:writing-proofs.

“Khẳng định: $\sqrt{3}$ là số vô tỉ. Cần $\sqrt3 \neq a/b$. Vậy $3b^2 = a^2$ tức là $3 \mid a^2$ nên $3 \mid a$ (nguyên tố) nên $a = 3c$, $3b^2 = 9c^2$, $b^2 = 3c^2$ tương tự nên $3 \mid b$, nhưng tối giản. Xong.”

Hãy cho biết bước nào dùng một sự kiện của Chương 8 hoặc Chương 9, và đó là sự kiện nào.
:::

::: exercise exr:lp-converse-proof {level=2}
Một sinh viên chứng minh “với mọi số thực $x$, $x^2 + 1 \geq 2x$” bằng chuỗi: “$x^2 + 1 \geq 2x$, nên $x^2 - 2x + 1 \geq 0$, nên $(x - 1)^2 \geq 0$, đúng.”

1. Sinh viên đó đã chứng minh điều gì?
2. Hãy viết một chứng minh đúng theo thứ tự đúng.
3. Hãy tìm một khẳng định cùng dạng, với một chuỗi cùng kiểu kết thúc ở một mệnh đề đúng, mà khẳng định lại sai.
:::

::: exercise exr:lp-lean-dvd-trans {level=2 lean=true}
Hãy sửa chứng minh của @ex:lp-dvd-trans để nó chứng minh: nếu $a \mid b$ thì $a \mid bc$, với mọi số nguyên $a$, $b$ và $c$.

```lean
example (a b c : ℤ) (h : a ∣ b) : a ∣ b * c := by
  sorry
```

Bạn đưa ra nhân chứng nào với `use`?
:::

::: exercise exr:lp-lean-decide-omega {level=2 lean=true}
Với mỗi mệnh đề, hãy quyết định xem `decide`, `omega` hay không tactic nào chứng minh được nó, rồi thử câu trả lời của bạn trong Lean.

1. `∀ n < 10, n ^ 2 % 3 ≠ 2`
2. `∀ n : ℕ, n % 6 = 5 → n % 3 = 2`
3. `∀ n : ℕ, n ^ 2 % 3 ≠ 2`
4. `(2 : ℕ) ^ 10 = 1024`

Với mệnh đề mà không tactic nào chứng minh được, hãy đưa ra một chứng minh trên giấy.
:::

::: exercise exr:lp-lean-fix-statement {level=2 lean=true}
Mỗi mệnh đề Lean dưới đây không nói đúng điều mà chú thích của nó nói. Hãy giải thích vì sao, và sửa nó.

```lean
-- n - 2 + 2 = n for each natural number n
theorem s1 (n : ℕ) : n - 2 + 2 = n := sorry
-- the square of each real number is at least 0, and 0 only for 0
theorem s2 (x : ℝ) : 0 ≤ x ^ 2 := sorry
-- there are infinitely many even numbers
theorem s3 : ∃ n : ℕ, Even n := sorry
-- a / b * b = a for rational numbers
theorem s4 (a b : ℚ) : a / b * b = a := sorry
```

:::

::: exercise exr:lp-formalize-three {level=3 lean=true}
Hãy viết mỗi mệnh đề trong Lean và chứng minh nó.

1. Với mỗi số tự nhiên $n$, $3 \mid n^3 + 2n$. Hãy dùng quy nạp, như ở Chương 7.
2. Với mỗi số tự nhiên $n$, $n^2 \bmod 3 \neq 2$. Hãy dùng ba trường hợp của số dư của $n$, như ở @thm:division-algorithm.
3. Với mọi số nguyên $d$, $a$, $b$, $u$ và $v$, nếu $d \mid a$ và $d \mid b$ thì $d \mid ua + vb$. Đây là phần 3 của @prop:divides-rules.

Hãy viết mỗi chứng minh trên giấy trước, rồi so sánh hai chứng minh.
:::

::: exercise exr:lp-intent {level=3}
Với mỗi mệnh đề, hãy tìm xem nó nói gì bằng lời, và nó có nói đúng điều mà tên của nó nói không. Nếu không, hãy viết một mệnh đề tốt hơn.

1. `theorem sqrt_two_irrational : ¬ ∃ q : ℚ, q = 2 * q`
2. `theorem cantor (f : ℕ → Set ℕ) : ∃ A : Set ℕ, A = A`
3. `theorem pigeonhole (f : Fin 5 → Fin 4) : ∃ i j, f i = f j`
4. `theorem div_cancel (a b : ℕ) : a * b / b = a`
:::

::: exercise exr:lp-find-lemmas {level=3 lean=true}
Hãy dùng `exact?`, `#check` hoặc tài liệu để tìm tên trong Mathlib của các sự kiện sau, và thử mỗi tên bằng `#check`.

1. Nếu $a \mid b$ và $b \mid a$ với các số tự nhiên, thì $a = b$.
2. Với các số nguyên, $\gcd(a, b) \mid a$.
3. Tích của hai số thực dương là số dương.
4. Mỗi số tự nhiên $n \geq 2$ có một ước nguyên tố.
5. Nếu $f$ và $g$ là đơn ánh thì $g \circ f$ cũng vậy.
:::

::: exercise exr:lp-infinitely-many-primes {level=4 lean=true source=joyce1996b}
Hãy chứng minh trong Lean rằng có vô hạn số nguyên tố, không dùng `Nat.exists_infinite_primes` và không dùng `Nat.infinite_setOf_prime`. Hãy theo Euclid (*Cơ sở*, Quyển IX, Mệnh đề 20) ở dạng của @ex:lp-euclid.

1. Hãy chứng minh `∃ p, n < p ∧ p.Prime` với mỗi `n`. Hãy lấy `p` là ước nguyên tố nhỏ nhất `(n.factorial + 1).minFac`. Bạn có thể dùng `Nat.minFac_prime`, `Nat.minFac_dvd`, `Nat.dvd_factorial`, `Nat.dvd_add_right` và `Nat.dvd_one`.
2. Hãy chứng minh rằng tập `{p : ℕ | p.Prime}` là vô hạn. Hãy dùng `Set.infinite_of_not_bddAbove`, bổ đề này nói rằng một tập số tự nhiên không có cận trên thì vô hạn.
:::

::: exercise exr:lp-my-prime {level=4 lean=true}
Hãy sửa định nghĩa `MyPrime` của @sec:what-lean-checks bằng cách thêm điều kiện $2 \leq p$, và chứng minh rằng định nghĩa mới khớp với định nghĩa của Mathlib:

```lean
def MyPrime' (p : ℕ) : Prop := 2 ≤ p ∧ ∀ d, d ∣ p → d = 1 ∨ d = p

example (p : ℕ) : MyPrime' p ↔ p.Prime := by
  sorry
```

Hãy tìm bổ đề `Nat.prime_def` và đọc phát biểu của nó trước. Sau đó hãy phát biểu và chứng minh trong Lean rằng `MyPrime` và `MyPrime'` chỉ khác nhau tại $p = 1$.
:::

## Cùng trao đổi

- Hãy lấy một chứng minh từ một chương trước. Một người đọc to nó lên, từng dòng một, và người kia nói sau mỗi dòng vì sao dòng đó đúng. Sau đó đổi vai.
- Mỗi người viết một chứng minh sai với một lỗi lấy từ @sec:common-faults. Hãy đổi bài cho nhau, và tìm lỗi trong bài của người kia.
- Với bạn, việc nào khó hơn: viết một chứng minh trên giấy, hay làm cho Lean chấp nhận một chứng minh mà bạn đã hiểu? Vì sao?
- Lean kiểm tra chứng minh nhưng không kiểm tra mệnh đề. Ai kiểm tra các mệnh đề của một thư viện Lean, và kiểm tra như thế nào?
