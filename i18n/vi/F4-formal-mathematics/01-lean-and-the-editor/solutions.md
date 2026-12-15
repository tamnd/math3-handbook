---
title: Lời giải
source: content/F4-formal-mathematics/01-lean-and-the-editor/solutions.md
source_hash: "b534a09a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ide-install
1. `elan` chính là tầng dưới cùng. `lake build` chạy Lake từ bộ công cụ, và nó kiểm tra dự án của bạn cùng với Mathlib, nên nó dùng cả bốn tầng. `lean --version` chạy bộ công cụ mà elan đã chọn, và in ra phiên bản của nó.
2. Hãy đóng tệp và mở thư mục của dự án (thư mục có `lakefile.toml`) bằng “Open Folder”. Sau đó mở `Basic.lean` từ danh sách các tệp của thư mục.
3. Chẳng hạn: chọn phiên bản Lean và Mathlib, giữ một dự án gồm nhiều tệp nhập lẫn nhau và xây dựng nó bằng `lake build`, và làm việc khi không có kết nối internet.
:::

::: answer chk:ide-file
1. `#eval (3 : ℕ) - 5 + 5` in ra `5`, vì trong `ℕ` hiệu $3 - 5$ là $0$. `#eval (3 : ℤ) - 5 + 5` in ra `3`.
2. `def` và `theorem` thêm một tên. `example` kiểm tra một phát biểu và chứng minh của nó nhưng không thêm tên nào. `#check`, `#eval` và `#print` chỉ đặt một câu hỏi.
3. `\forall x \in s, x \le 3`, với một dấu cách sau mỗi chữ viết tắt. Trình soạn thảo biến nó thành `∀ x ∈ s, x ≤ 3`.
:::

::: answer chk:ide-infoview
1. Các biến là `x` và `y`, có kiểu `ℝ`. Các giả thiết là `hx` và `hxy`. Đích là `0 < y`.
2. Giả thiết `hm` nói rằng có một số `r` với `m = r + r`. Sau `obtain`, ngữ cảnh có một số như vậy, `a`, và phương trình `ha`. Chúng nói mọi điều mà `hm` đã nói, ở một dạng mà `rw` dùng được.
3. Hai mục tiêu. Lean đọc `p ∧ q ∧ r` là `p ∧ (q ∧ r)`, nên các đích là `p` và `q ∧ r`. Một lần `constructor` thứ hai trên mục tiêu thứ hai lại tách nó ra.
:::

::: answer chk:ide-errors
1. (i) Không khớp kiểu: `Nat.le_refl 3` chứng minh `3 ≤ 3`, trong khi `2 ≤ 3` được chờ đợi. (ii) Định danh không xác định, `add_zeroo`; tên đúng là `add_zero`. (iii) Mục tiêu chưa giải xong: `left` để lại mục tiêu `p`, và không gì chứng minh nó. Hãy thêm `exact hp` sau `left`.
2. Dòng 12, lỗi đầu tiên. Một lỗi phía sau có thể là hệ quả của nó, và có thể biến mất khi dòng 12 được sửa.
3. Chứng minh của `main` dùng, trực tiếp hay qua các định lý khác, một khai báo chứa `sorry`. Hãy chạy `#print axioms` cho các định lý mà `main` dùng, và lần theo những định lý liệt kê `sorryAx`, cho tới khai báo có cảnh báo. Tìm từ `sorry` trong các tệp của dự án cũng tìm ra nó.
:::

::: answer chk:ide-project
1. Đổi thẻ `rev` trong `lakefile.toml`, và bộ công cụ trong `lean-toolchain`. Sau `lake update`, Lake viết một tệp `lake-manifest.json` mới.
2. `import MyProject.Sets.Basic`.
3. Lệnh `lake exe cache get`, lệnh tải về các tệp đã biên dịch của Mathlib.
:::

::: answer chk:ide-help
1. Tài liệu hiển thị Mathlib mới nhất. Bổ đề có thể mới hơn phiên bản của dự án của bạn, hoặc nó có thể có một tên mới mà phiên bản của bạn chưa có. (Lý do thứ ba: tên trên trang web nằm trong một không gian tên, và bạn đã viết nó mà không có không gian tên.)
2. `#help tactic linarith`. Rê chuột lên từ `linarith` cũng cho thấy cùng chuỗi tài liệu đó.
3. Hãy chép định nghĩa vào ví dụ, hoặc thay nó bằng một định nghĩa của Mathlib cho thấy cùng vấn đề. Ví dụ phải chạy được trong một tệp trống chỉ có `import Mathlib` và không có gì khác.
:::

## Bài tập

::: hint exr:ide-first-run
Lean tính toán với các số tự nhiên có độ lớn bất kỳ.
:::

::: solution exr:ide-first-run
Khung infoview cho thấy bốn câu trả lời dưới đây, mỗi dòng một câu.

```text
4
1267650600228229401496703205376
2 ^ 100 : ℕ
"Lean 4"
```

Số `2 ^ 100` có kiểu `ℕ`, và Lean lưu một số tự nhiên với bao nhiêu chữ số tùy nó cần. Vậy `#eval` tính giá trị chính xác, không phải một giá trị được làm tròn đến một số chữ số cố định như máy tính bỏ túi làm. Dòng `#check` cho kiểu và không tính toán. Dòng cuối nối ba chuỗi ký tự.
:::

::: hint exr:ide-type-symbols
Hai chữ cái Hy Lạp là `\e` (hay `\epsilon`) và `\de` (hay `\delta`). Phép nghịch đảo `⁻¹` là `\-1`.
:::

::: solution exr:ide-type-symbols
Mười hai ký hiệu là `→` (`\to`), `ℝ` (`\R`), `↦` (`\mapsto`), `∀` (`\forall`), `ε` (`\e`), `∃` (`\exists`), `δ` (`\de`), `ℕ` (`\N`), `∩` (`\cap`), `⊆` (`\sub`), `∪` (`\cup`) và `⁻¹` (`\-1`). Lean in các kiểu của ba dòng như dưới đây.

```text
fun f a => ∀ ε > 0, ∃ δ > 0, ∀ (x : ℝ), |x - a| < δ → |f x - f a| < ε : (ℝ → ℝ) → ℝ → Prop
∀ (s t : Set ℕ), s ∩ t ⊆ s ∪ t : Prop
fun x => x⁻¹ : ℝ → ℝ
```

Dòng đầu tiên, bằng lời: với mọi $\varepsilon > 0$ có một $\delta > 0$ sao cho mỗi $x$ với $|x - a| < \delta$ đều có $|f(x) - f(a)| < \varepsilon$. Đây là phát biểu rằng $f$ liên tục tại $a$. Lệnh `#check` cho kiểu của hàm đưa $f$ và $a$ tới phát biểu này: một hàm vào `Prop`.
:::

::: solution exr:ide-predict
Lean in ra các dòng dưới đây.

```text
3
7 / 2
1
2
3
1 < 2 : Prop
```

Phép chia trong `ℕ` làm tròn xuống, nên $7 / 2 = 3$. Trong `ℚ` nó chính xác, và Lean in phân số $7/2$ là `7 / 2`. Dấu `%` là số dư, và trong `ℤ` số dư không bao giờ âm: $-7 = 3 \cdot (-3) + 2$. Trong `ℕ`, $2 - 3 = 0$, nên dòng thứ năm là $0 + 3 = 3$. Dòng cuối là một phát biểu, nên kiểu của nó là `Prop`.
:::

::: solution exr:ide-goal-steps
Các mục tiêu thay đổi như sau.

1. Trước dòng đầu tiên, ngữ cảnh là `a b c : ℕ`, `h1 : a ∣ b` và `h2 : b ∣ c`, và đích là `a ∣ c`.
2. Lệnh `obtain` thứ nhất đặt `k : ℕ` và `hk : b = a * k` vào chỗ của `h1`.
3. Lệnh `obtain` thứ hai đặt `l : ℕ` và `hl : c = b * l` vào chỗ của `h2`.
4. Sau `use k * l`, đích là `c = a * (k * l)`, và mục tiêu có tên `case h`.
5. Sau `rw [hl, hk]`, đích là `a * k * l = a * (k * l)`. Sau đó `ring` đóng nó lại, và không còn mục tiêu nào.
:::

::: hint exr:ide-fix-five
Ở câu 3, giả thiết là phần phải thay đổi. Ở câu 5, tactic quá yếu đối với một bình phương.
:::

::: solution exr:ide-fix-five
1. Không khớp kiểu: `hab` chứng minh `a < b`, trong khi `a ≤ b` được chờ đợi. Hãy dùng `hab.le`.
2. Định danh không xác định: bổ đề là `mul_add`.
3. Tactic thất bại: đích `x = 5` không có `x + 0`, thứ mà `rw [h]` tìm. Hãy rút gọn `h` trước: `rw [add_zero] at h` biến nó thành `x = 5`.
4. Mục tiêu chưa giải xong: `constructor` đã tạo ra hai mục tiêu, và `exact hq` chỉ đóng mục tiêu thứ nhất. Hãy chứng minh mục tiêu thứ hai bằng `exact hp`.
5. Tactic thất bại: `linarith` chỉ dùng các sự kiện tuyến tính, và nó không thể dùng $x \geq 2$ để chặn $x^2$. Khẳng định là đúng. Tactic `nlinarith` nhân các giả thiết với nhau, và với $(x - 2)(x - 2) \geq 0$ nó tìm ra chứng minh.

```lean
example (a b : ℝ) (hab : a < b) : a ≤ b := hab.le

example (a b c : ℕ) : a * (b + c) = a * b + a * c := mul_add a b c

example (x : ℕ) (h : x + 0 = 5) : x = 5 := by
  rw [add_zero] at h
  exact h

example (p q : Prop) (hp : p) (hq : q) : q ∧ p := by
  constructor
  · exact hq
  · exact hp

example (x : ℝ) (hx : 2 ≤ x) : 4 ≤ x ^ 2 := by
  nlinarith
```
:::

::: solution exr:ide-sorry-hunt
Chỉ `t1` bị cảnh báo, vì chỉ `t1` chứa từ `sorry`. Định lý `t2` dùng `t1`, và `t4` dùng `t2`, nên cả hai phụ thuộc vào `sorryAx`. Định lý `t3` thì không, và chứng minh của nó không dùng tiên đề nào cả.

```text
warning: declaration uses `sorry`
't2' depends on axioms: [sorryAx]
't3' does not depend on any axioms
't4' depends on axioms: [sorryAx]
```

Mathlib có bổ đề `Nat.le_mul_self`, bổ đề mà `exact?` tìm ra. Với nó, không còn `sorryAx` nào.

```lean
theorem t1' (n : ℕ) : n ≤ n * n := Nat.le_mul_self n
```
:::

::: solution exr:ide-bullets
Mỗi lần `constructor` tạo ra hai mục tiêu, và mỗi mục tiêu có một dấu chấm. Dấu chấm thứ hai chứa lần `constructor` thứ hai và hai mục tiêu của nó, sâu hơn một bậc.

```lean
example (p q r : Prop) (hp : p) (hq : q) (hr : r) : p ∧ (q ∧ r) := by
  constructor
  · exact hp
  · constructor
    · exact hq
    · exact hr
```
:::

::: solution exr:ide-mwe
Định nghĩa `u` và định lý `u_pos` không đóng vai trò gì trong chỗ thất bại. Chỗ thất bại là `linarith` không chứng minh được $y \leq y^2$ với một số tự nhiên $y$, và `u n` là một số như vậy. Vậy một tệp ba dòng cho thấy cùng lỗi đó mà không có định nghĩa riêng nào.

Tệp có dòng `import Mathlib`, và bên dưới là `example (x : ℕ) : x ≤ x ^ 2 := by linarith`. Thông báo ở dưới đây.

```text
linarith failed to find a contradiction
x : ℕ
a✝ : x ^ 2 < x
⊢ False
failed
```

Tactic `nlinarith` của @pit:ide-false-claim chứng minh được nó, và bổ đề `Nat.le_self_pow` cũng vậy, bổ đề nói rằng $a \leq a^n$ với $n \neq 0$.

```lean
example (x : ℕ) : x ≤ x ^ 2 := by
  nlinarith

example (x : ℕ) : x ≤ x ^ 2 := Nat.le_self_pow two_ne_zero x
```
:::

::: solution exr:ide-read-docs
Lean in ra ba phát biểu dưới đây.

```text
@Finset.sum_range_succ : ∀ {M : Type u_1} [inst : AddCommMonoid M] (f : ℕ → M) (n : ℕ),
  ∑ x ∈ Finset.range (n + 1), f x = ∑ x ∈ Finset.range n, f x + f n
@Nat.lt_two_pow_self : ∀ {n : ℕ}, n < 2 ^ n
@Nat.lt_add_one_of_le : ∀ {n m : ℕ}, n ≤ m → n < m + 1
```

Bằng lời: tổng của $f(x)$ trên $x$ thuộc $\{0, \dots, n\}$ bằng tổng trên $\{0, \dots, n - 1\}$ cộng với $f(n)$. Mỗi số tự nhiên $n$ nhỏ hơn $2^n$. Nếu $a \leq b$ thì $a < b + 1$. Bổ đề thứ nhất nằm trong mô đun `Mathlib.Algebra.BigOperators.Group.Finset.Basic`, tệp `Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`.
:::

::: solution exr:ide-project
Tệp `MyProject/Odd.lean`:

```lean
def oddSum (n : ℕ) : ℕ := ∑ i ∈ Finset.range n, (2 * i + 1)

theorem oddSum_eq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => simp [oddSum]
  | succ k ih =>
    rw [oddSum, Finset.sum_range_succ, ← oddSum, ih]
    ring
```

Nó bắt đầu bằng `import Mathlib`. Tệp `MyProject/OddUse.lean` bắt đầu bằng `import MyProject.Odd` và chứa định lý dưới đây.

```lean
theorem oddSum_hundred : oddSum 100 = 10000 := by
  rw [oddSum_eq]
  norm_num
```

Tệp `MyProject.lean` có các dòng `import MyProject.Odd` và `import MyProject.OddUse`. Nếu `Odd.lean` cũng nhập `MyProject.OddUse`, hai tệp nhập lẫn nhau, và Lake dừng với một lỗi nêu tên vòng lặp nhập. Một tệp chỉ có thể dùng những gì đã được kiểm tra trước nó, nên các lệnh nhập phải có một thứ tự.
:::

::: hint exr:ide-twice-sum
Quy nạp theo `n`. Ở bước quy nạp, `Finset.sum_range_succ` tách số hạng cuối ra, `mul_add` nhân phân phối, và sau đó `ih` và `ring` kết thúc.
:::

::: solution exr:ide-twice-sum
```lean
example (n : ℕ) : 2 * ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    ring
```

Phát biểu có thừa số 2 vì phép chia trong `ℕ` làm tròn xuống. Dạng với $n(n + 1) / 2$ cũng đúng, vì $n(n + 1)$ chẵn, nhưng mỗi bước trong chứng minh của nó phải xử lý việc làm tròn. Dạng với thừa số 2 chỉ cần `ring`.
:::

::: solution exr:ide-source
Bổ đề nằm trong tệp `Mathlib/Algebra/BigOperators/Group/Finset/Basic.lean`. Trình soạn thảo cho thấy định lý `prod_range_succ`, định lý nói rằng tích trên $\{0, \dots, n\}$ bằng tích trên $\{0, \dots, n - 1\}$ nhân với $f(n)$. Dòng phía trên nó là `@[to_additive]`. Thuộc tính này tạo ra một định lý thứ hai từ định lý thứ nhất, với mỗi tích được đổi thành một tổng và mỗi `*` thành `+`, và định lý đó là `Finset.sum_range_succ`. Vậy phiên bản tổng không có mã nguồn riêng, và cú nhấp đi tới phiên bản tích. Chương 5 nói thêm về `to_additive`.

Định lý đứng trước nó là `prod_range_succ_comm`, cùng phát biểu đó với $f(n)$ đứng trước tích. Chuỗi tài liệu ở đầu tệp có tiêu đề “Big operators”, và nó nói rằng tệp chứng minh các định lý về tích và tổng có chỉ số chạy trên một `Finset`.
:::

::: solution exr:ide-release-notes
Câu trả lời phụ thuộc vào các phiên bản bạn chọn. Với mỗi mục của ghi chú, hãy hỏi liệu một tệp trước đó chạy được giờ có thể thất bại không. Bốn loại mục có thể làm hỏng một tệp. Đó là một khai báo bị đổi tên hay bị xóa, một tactic có kết quả thay đổi (như ở các bổ đề mà `simp` dùng), một tùy chọn có giá trị mặc định thay đổi, và một thay đổi cú pháp. Riêng một tính năng mới thì không làm hỏng gì.

Người dùng phát hiện ra bằng `lake build` trên phiên bản mới. Một khai báo bị đổi tên thường có trước hết một bí danh lỗi thời, mà cảnh báo của nó nêu tên mới. Một tactic bị thay đổi gây ra một tactic thất bại hay các mục tiêu chưa giải xong ở dòng đã dùng nó.

Các tên cũ và các cách hoạt động cũ tốn công để giữ, và chúng ngăn thiết kế trở nên tốt hơn. Lean 4 đã không giữ cú pháp của Lean 3 [@demoura2021], và toàn bộ Mathlib đã phải chuyển sang. Vì thế cộng đồng làm cho mỗi thay đổi đều thấy được, với một thông báo lỗi thời và một ghi chú, và mỗi dự án chọn khi nào chuyển sang.
:::
