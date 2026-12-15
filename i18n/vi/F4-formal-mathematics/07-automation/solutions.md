---
title: Lời giải
source: content/F4-formal-mathematics/07-automation/solutions.md
source_hash: "6308614a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:auto-simp
1. Nó thay mục tiêu bằng dạng chuẩn tắc và dừng. Chứng minh tiếp tục với mục tiêu mới. `simp` chỉ thất bại khi nó không viết lại được gì cả, với `simp made no progress`.
2. Nó viết lại `2 * n` thành `F4.double n`, còn `F4.double_eq` viết lại `F4.double n` trở về `2 * n`, nên hai bổ đề lặp vô hạn. Vế phải của nó cũng không đơn giản hơn vế trái.
3. Dòng `simp only [...]` mà `simp?` in ra. Nó gọi tên các bổ đề của nó, nên một thay đổi của tập simp không thay đổi những gì nó làm.
:::

::: answer chk:auto-numbers
1. `decide` tính thể hiện của `Decidable (Nat.Prime n)` bằng cách mở các định nghĩa trong nhân, và với 1009 việc này chạm tới giới hạn đệ quy. `norm_num` chứng minh tính nguyên tố bằng một ước nhỏ nhất và phép tính số học nhanh của nhân trên các chữ số, nên độ lớn của số ít quan trọng hơn nhiều.
2. Có với mục tiêu thứ nhất: phương trình $2x = 1$ không có nghiệm nguyên, vì $2x$ chẵn, và đây là suy luận tuyến tính trên `ℤ`. Không với mục tiêu thứ hai: với `omega`, `x * x` là một nguyên tử $a$, và nó báo phản ví dụ có thể có $a \le -1$. Hãy dùng `nlinarith` hoặc `positivity`.
3. Không. Với $a = 5$ và $b = 7$, vế trái là $0$ và vế phải là $-2$. Nó đúng khi $b \le a$.
:::

::: answer chk:auto-algebra
1. Có với mục tiêu thứ nhất, vì nó đúng trong mọi vành giao hoán. Không với mục tiêu thứ hai: `ring` để lại `a * b * 2 + a ^ 2 + b ^ 2 = a ^ 2 + b ^ 2`, vì dạng chuẩn tắc của nó không dùng việc $2 = 0$ trong `ZMod 2`. Tactic `grind` chứng minh được nó.
2. Hiệu của hai phương trình: `linear_combination h1 - h2`, trong đó `h1 : 2 * x + y = 3` và `h2 : x + y = 2`.
3. Trong Lean, $x / 0 = 0$, nên `x * (x + 1) / x = x + 1` sai khi $x = 0$. Một tactic không thể chứng minh một mục tiêu sai. `field_simp` dùng các giả thiết trong ngữ cảnh và chứng minh các điều kiện phụ như $2 \ne 0$ về các chữ số, nhưng $x \ne 0$ không phải là một sự kiện mà nó tính được.
:::

::: answer chk:auto-inequalities
1. Viết các giả thiết thành $x - 2 \le 0$, $y - 3 \le 0$ và $6 - x - y \le 0$. Tổng với các hệ số $1, 1, 1$ là $1 \le 0$.
2. Điểm $x = 8/7$, $y = 10/7$ thỏa mãn $x + 2y = 4$ và $3x - y = 2$, và $x > 1$. Một chứng chỉ cho `x ≤ 1` sẽ chứng minh rằng $x \le 1$ đúng tại mọi điểm của tập, nên nó không thể tồn tại.
3. `0 < x ^ 2` sai khi $x = 0$, và một bình phương chỉ nhận dấu $\ge 0$. Trong `x ^ 2 + 1`, bình phương $\ge 0$ và $1 > 0$, nên tổng $> 0$.
:::

::: answer chk:auto-search
1. Không. Với $p$ sai và $q$ đúng, $p \to q$ và $\neg p$ đúng, còn $\neg q$ thì không. `tauto` thất bại, và thông báo của nó cho thấy mục tiêu.
2. Các lớp là $\{b, f(a)\}$, $\{c, f(b)\}$, $\{a\}$ và $\{f(c)\}$, và phủ định của mục tiêu $f(c) \ne c$ không gặp mâu thuẫn nào. Mục tiêu không chứng minh được: lấy $f(n) = n + 1$, $a = 0$, $b = 1$ và $c = 2$.
3. Logic mệnh đề quyết định được, và `tauto` đầy đủ cho nó. `aesop` tìm kiếm với một tập hữu hạn các quy tắc và giới hạn, trong một logic không có phép tìm kiếm đầy đủ nào, nên nó có thể dừng trước khi tìm ra một chứng minh.
:::

::: answer chk:auto-limits
1. Mục tiêu sai; mục tiêu nằm ngoài lớp của tactic, chẳng hạn qua một nguyên tử; hoặc tactic không đầy đủ hay hết thời gian. Một phản ví dụ, như phản ví dụ mà `omega` in ra, cho thấy lý do thứ nhất. Các nguyên tử trong thông báo lỗi cho thấy lý do thứ hai. Một trường hợp nhỏ hơn, hoặc một `maxHeartbeats` lớn hơn, cho thấy lý do thứ ba.
2. Heartbeat đếm bộ nhớ được cấp phát, vốn như nhau trên mỗi máy. Số giây phụ thuộc vào máy và tải của nó, nên một giới hạn tính bằng giây sẽ làm một chứng minh qua được trên máy này và thất bại trên máy khác.
3. Gọi tên bổ đề, hoặc yêu cầu `simpa` đóng mục tiêu:

```lean
example (a b : ℕ) (h : a = b) : a + 0 = b := by rw [add_zero]; exact h
example (a b : ℕ) (h : a = b) : a + 0 = b := by simpa using h
```

Dạng thứ hai vẫn dùng tập simp, nhưng nó đóng mục tiêu, nên một thay đổi của tập simp không thể để lại một mục tiêu khác cho dòng tiếp theo.
:::

## Bài tập

::: solution exr:auto-one-tactic
`ring` chứng minh đồng nhất thức, còn `norm_num` chứng minh các chữ số và số nguyên tố. `omega` chứng minh các số dư, `linarith` chứng minh dãy, và `positivity` chứng minh tổng của một hàm mũ và một bình phương. `tauto` chứng minh mệnh đề logic, `fun_prop` chứng minh tính liên tục, `field_simp` chứng minh phân thức với `hx`, và `gcongr` chứng minh tổng.

```lean
example (x : ℝ) : (x + 1) ^ 2 = x ^ 2 + 2 * x + 1 := by ring
example : (7 : ℝ) / 2 - 1 / 2 = 3 := by norm_num
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by omega
example (x y z : ℝ) (h1 : x < y) (h2 : y < z) : x < z + 1 := by linarith
example (x : ℝ) : 0 < Real.exp x + x ^ 2 := by positivity
example (p q : Prop) : p ∧ q → q ∧ p := by tauto
example : Continuous (fun x : ℝ => Real.exp x * x) := by fun_prop
example : Nat.Prime 101 := by norm_num
example (x : ℝ) (hx : x ≠ 0) : 1 / x * x = 1 := by field_simp
example (a b c : ℝ) (h : a ≤ b) : a + c ≤ b + c := by gcongr
```
:::

::: solution exr:auto-simp-question
Tại phiên bản cố định của cuốn sách này, `simp?` in ra các dòng sau, theo thứ tự:

```text
simp only [List.append_nil]
simp only [mul_one, add_zero, pow_one]
simp only [lt_add_iff_pos_left, Order.lt_add_one_iff, zero_le]
simp only [Std.le_refl, inf_of_le_left]
simp only [ne_eq, Decidable.not_not]
```

Dòng thứ ba và thứ tư khó đoán. Với `0 < n + 1`, tập simp viết lại mục tiêu qua một bổ đề về thứ tự, còn `s ∩ s` là infimum `s ⊓ s` của dàn các tập hợp. Một phiên bản khác của Mathlib có thể in ra các tên khác.
:::

::: solution exr:auto-which-tactic
Bảng cho kết quả tại phiên bản cố định; một dấu nghĩa là tactic chứng minh được mục tiêu.

| mục tiêu | `ring` | `linarith` | `omega` | `positivity` |
| --- | --- | --- | --- | --- |
| $(a + b)^2 = a^2 + 2ab + b^2$ | có | có | | |
| $2x \le x + y$ | | có | | |
| $n - 3 \le n$ trong `ℕ` | | | có | |
| $0 \le x^2 + y^2$ | | | | có |
| $n \% 2 = 0 \lor n \% 2 = 1$ | | | có | |
| $x < 3 \to x \le 2$ trong `ℤ` | | có | có | |
| $0 < 2^n$ | | | | có |
| $a/2 + a/2 = a$ | | có | | |
| $0 \le x^2 - 2x + 1$ | | | | |
| $n \cdot 0 + 5 = 5$ | có | có | có | |

`omega` chỉ làm việc trên `ℕ` và `ℤ`, còn `positivity` chỉ trên các mục tiêu dạng `0 < e`, `0 ≤ e` hoặc `e ≠ 0`. Có hai dấu gây bất ngờ. `linarith` chứng minh được phương trình thứ nhất, vì nó khai triển các tích và lũy thừa thành các đơn thức trước khi bắt đầu. Mỗi đơn thức bậc hai trở thành một nguyên tử, và khi đó hai vế là cùng một biểu thức tuyến tính theo các nguyên tử này. `linarith` cũng chứng minh được mục tiêu thứ sáu, vì trên `ℤ` nó thay $x < 3$ bằng $x + 1 \le 3$. Mục tiêu $0 \le x^2 - 2x + 1$ cần bình phương $(x - 1)^2$: `positivity` thấy một hiệu, còn các tactic khác không thấy bình phương nào.

```lean
example (x : ℝ) : 0 ≤ x ^ 2 - 2 * x + 1 := by nlinarith [sq_nonneg (x - 1)]
```
:::

::: solution exr:auto-simp-lemma
```lean
def F4.triple (n : ℕ) : ℕ := 3 * n

@[simp] theorem F4.triple_add (a b : ℕ) :
    F4.triple (a + b) = F4.triple a + F4.triple b := by
  unfold F4.triple; ring

example (a b c : ℕ) :
    F4.triple (a + b + c) = F4.triple a + F4.triple b + F4.triple c := by
  simp only [F4.triple_add]
```

`simp?` in ra `simp only [F4.triple_add, Nat.add_left_cancel_iff]`. Khi ta chạy dòng đó, linter cho các đối số simp không dùng đến nói rằng `Nat.add_left_cancel_iff` không cần thiết, nên chứng minh ở trên chỉ giữ `F4.triple_add`. Bổ đề đẩy `F4.triple` vào trong, xuống các biến, như `Nat.cast_add` đẩy một phép ép kiểu. Khi đó các bổ đề simp khác có thể làm việc trên các tổng. Với chiều kia trong cùng tập simp, hai bổ đề viết lại qua lại, như `F4.f_eq` và `F4.g_eq`.
:::

::: solution exr:auto-linear-combination
(a) $(x + 2y - 5) + 2(3x - y - 1) = 7x - 7$, nên mục tiêu $x - 1 = 0$ là tổng chia cho 7. (b) Mục tiêu là $(a - 1)^2 - 4 = 0$. Từ $a - b - 1 = 0$ nhân với $a - 1 + b$ bạn được $(a - 1)^2 - b^2$, và $b^2 - 4$ là giả thiết thứ hai.

```lean
example (x y : ℝ) (h1 : x + 2 * y = 5) (h2 : 3 * x - y = 1) : x = 1 := by
  linear_combination (h1 + 2 * h2) / 7
example (a b : ℝ) (h1 : a = b + 1) (h2 : b ^ 2 = 4) : a ^ 2 - 2 * a + 1 = 4 := by
  linear_combination (a - 1 + b) * h1 + h2
```
:::

::: solution exr:auto-casts
```lean
example (n : ℕ) : ((n * (n + 1) : ℕ) : ℝ) = (n : ℝ) ^ 2 + n := by push_cast; ring
example (n : ℕ) (h : 1 ≤ n) : ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by push_cast [h]; ring
example (n : ℕ) (h : 1 ≤ n) : ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by omega
example : ¬ ∀ n : ℕ, ((n - 1 : ℕ) : ℤ) = (n : ℤ) - 1 := by
  intro h
  have h0 := h 0
  norm_num at h0
example (n : ℕ) (h : ((n : ℝ) - 1) ^ 2 = 0) : n = 1 := by
  have : (n : ℝ) = 1 := by nlinarith [sq_nonneg ((n : ℝ) - 1)]
  exact_mod_cast this
```

Với (c), $n = 0$ cho $0 - 1 = 0$ trong `ℕ`, nên vế trái là $0$ và vế phải là $-1$. Trong (d), `nlinarith` chứng minh phương trình trên `ℝ` từ hai bất đẳng thức, và `exact_mod_cast` bỏ phép ép kiểu.
:::

::: solution exr:auto-gcongr
```lean
example (x y : ℝ) (hx : 0 ≤ x) (h : x ≤ y) : x ^ 3 + 1 ≤ y ^ 3 + 1 := by gcongr
example (b c : ℝ) (hb : 0 < b) (h : b ≤ c) : 1 / c ≤ 1 / b := by gcongr
example (x y : ℝ) (h : x ≤ y) : Real.exp x ≤ Real.exp y := by gcongr
```

Không có `hb`, `gcongr` để lại mục tiêu `0 < b`. Khi đó mệnh đề sai: với $b = -1$ và $c = 1$ nó nói $1 \le -1$.
:::

::: solution exr:auto-congruence-by-hand
Viết $f^k(a)$ cho $f$ áp dụng $k$ lần. Theo giả thiết thứ nhất và tính đồng dư, $f^5(a) = f^2(f^3(a)) = f^2(a)$, nên giả thiết thứ hai cho $f^2(a) = a$. Khi đó $f^3(a) = f(f^2(a)) = f(a)$, và giả thiết thứ nhất cho $f(a) = a$.

```lean
example (f : ℕ → ℕ) (a : ℕ) (h1 : f (f (f a)) = a)
    (h2 : f (f (f (f (f a)))) = a) : f a = a := by grind
example (f : ℕ → ℕ) (a : ℕ) (h1 : f (f (f a)) = a)
    (h2 : f (f (f (f (f a)))) = a) : f a = a := by
  have h3 : f (f a) = a := by rw [h1] at h2; exact h2
  rw [h3] at h1; exact h1
```

Lệnh `rw` thứ nhất thay `f (f (f a))` bên trong của `h2` bằng `a`, và lệnh thứ hai thay `f (f a)` bên trong của `h1` bằng `a`.
:::

::: solution exr:auto-farkas-two
(a) $1 \cdot (3 - 2x) + 2 \cdot (x - 1) = 1$, nên tổng của $3 - 2x \le 0$ và hai lần $x - 1 \le 0$ là $1 \le 0$. (b) Với các hệ số $1, 1, 2$ cho $4 - x - y \le 0$, $x - y \le 0$ và $y - 1 \le 0$, tổng là $2 \le 0$. (c) Cận trên là $y \le 1$, và các cận dưới là $y \ge 4 - x$ và $y \ge x$. Hai cặp cho $4 - x \le 1$ và $x \le 1$, tức là $x \ge 3$ và $x \le 1$. Phép khử $x$ cho $3 \le 1$. Các nhân tử mà phép khử này thu được lại là $1, 1, 2$.

```lean
example (x : ℝ) (h1 : 2 * x ≥ 3) (h2 : x ≤ 1) : False := by linarith
example (x y : ℝ) (h1 : x + y ≥ 4) (h2 : x - y ≤ 0) (h3 : y ≤ 1) : False := by linarith
```
:::

::: solution exr:auto-simp-loop
`add_comm` chỉ hoán vị các biến của nó, và `simp` chỉ dùng một bổ đề như vậy khi kết quả nhỏ hơn theo một thứ tự cố định trên các hạng thức. Vì vậy nó viết lại `b + a` thành `a + b` hoặc theo chiều ngược lại, nhưng không bao giờ viết ngược trở lại. `F4.f_eq` và `F4.g_eq` không phải là các hoán vị: chúng đổi hàm, và cả hai kết quả lớn như nhau, nên `simp` dùng chúng mỗi lần. Hãy giữ một chiều và mở định nghĩa của hàm kia:

```lean
example (a b : ℕ) : a + b = b + a := by simp [add_comm]

def F4.f (n : ℕ) : ℕ := n
def F4.g (n : ℕ) : ℕ := n
theorem F4.f_eq (n : ℕ) : F4.f n = F4.g n := rfl

example (n : ℕ) : F4.f n = n := by simp [F4.f_eq, F4.g]
```
:::

::: solution exr:auto-omega-linarith
`omega` chứng minh được cả ba mục tiêu. `linarith` thất bại trên (a) và (b), ngay cả với giả thiết $b \le a$: với nó, `a - b` là một nguyên tử, một biến mới không có quan hệ nào với $a$ và $b$. `omega` biết quy tắc của phép trừ trong `ℕ`: nó tách thành trường hợp $b \le a$, nơi $a - b$ là hiệu thông thường, và trường hợp $a < b$, nơi $a - b = 0$. Trên `ℝ`, `linarith` chứng minh $(a - b) + b = a$ ngay lập tức. Bổ đề cho (b) là `Nat.sub_add_cancel`.

```lean
example (a b : ℕ) : a ≤ a - b + b := by omega
example (a b : ℕ) (h : b ≤ a) : a - b + b = a := by omega
example (a b : ℕ) : a - (a - b) = min a b := by omega
example (a b : ℝ) : a - b + b = a := by linarith
example (a b : ℕ) (h : b ≤ a) : a - b + b = a := Nat.sub_add_cancel h
```
:::

::: solution exr:auto-ringnf-compute
Hàm `counts` trong các phép kiểm thử của gói tính các lũy thừa với các biến $a, b, c, d$, và phép kiểm thử `TestCounts` in ra kết quả của nó:

```go file=examples/F4/ringnf/ringnf_test.go region=count
// counts returns the number of monomials and the sum of the coefficients
// of the normal form of (x1 + ... + xk)^n, with the variables a, b, c, d.
func counts(k, n int) (int, *big.Int) {
    vars := []string{"a", "b", "c", "d"}
    sum := variable(vars[0])
    for _, v := range vars[1:k] {
        sum = Add(sum, variable(v))
    }
    p := Pow(sum, n)
    total := new(big.Int)
    for _, c := range p {
        total.Add(total, c)
    }
    return len(p), total
}
```

Với $k = 3$ nó in ra các số đếm $3, 6, 10, 15, 21, 28$ và các tổng $3, 9, 27, 81, 243, 729$; với $k = 4$ là các số đếm $4, 10, 20, 35, 56, 84$ và các tổng $4^n$. Số đơn thức là $\binom{n + k - 1}{k - 1}$, và tổng các hệ số là $k^n$.

Một đơn thức bậc $n$ theo $k$ biến là một danh sách số mũ $e_1 + \dots + e_k = n$ với $e_i \ge 0$. Viết $n$ ngôi sao và $k - 1$ vạch thành một hàng; các ngôi sao trước vạch thứ nhất cho $e_1$, các ngôi sao giữa hai vạch đầu tiên cho $e_2$, và cứ thế. Đây là một song ánh, và có $\binom{n + k - 1}{k - 1}$ hàng như vậy. Với tổng, hãy đặt mỗi biến bằng $1$: lũy thừa trở thành $k^n$, và mỗi đơn thức trở thành hệ số của nó.

Với $(a + b + c)^n$ số đếm là $(n + 1)(n + 2)/2$, tăng từ 6 lên 153 giữa $n = 2$ và $n = 16$, và các hệ số tăng như $3^n$. `ring` dựng dạng chuẩn tắc của cả hai vế, nên thời gian của nó tăng theo cả hai, nhanh hơn số đếm: ở @fig:auto-timing nó tăng khoảng 70 lần.
:::

::: solution exr:auto-fm-compute
Phép kiểm thử `TestPugh` viết mỗi cận thành một `Ineq`, giải hệ, khử $y$ và tìm kiếm các điểm nguyên gần bóng:

```go file=examples/F4/fm/fm_test.go region=pugh
sys := []Ineq{
    ineq(false, -27, -11, -13), // 27 <= 11x + 13y
    ineq(false, 45, 11, 13),    // 11x + 13y <= 45
    ineq(false, 10, -7, 9),     // -10 <= 7x - 9y
    ineq(false, 4, 7, -9),      // 7x - 9y <= 4
}
x, _ := Solve(sys, 2)
t.Logf("rational solution %v", x)
// eliminate y and print the inequalities without y
rows := make([]row, len(sys))
for i, q := range sys {
    rows[i] = row{Ineq: q}
}
for _, r := range eliminate(rows, 1) {
    t.Logf("%v x <= %v", r.A[0], r.B)
}
// search the integer points with x in [0, 3] and y in [-5, 5]
found := 0
for i := int64(0); i <= 3; i++ {
    for j := int64(-5); j <= 5; j++ {
        if Satisfies(sys, []*big.Rat{rat(i), rat(j)}) {
            found++
        }
    }
}
t.Logf("integer solutions: %d", found)
```

```text
rational solution [3/2 3/2]
0/1 x <= 234/1
190/1 x <= 457/1
-190/1 x <= -113/1
0/1 x <= 126/1
integer solutions: 0
```

Vậy các nghiệm hữu tỉ có $113/190 \le x \le 457/190$, khoảng $0.59 \le x \le 2.41$. Các số nguyên trong khoảng này là $1$ và $2$. Với $x = 1$, các cận của $y$ là $16/13 \le y \le 17/9$, khoảng từ $1.23$ đến $1.89$, và với $x = 2$ chúng là $10/9 \le y \le 23/13$, khoảng từ $1.11$ đến $1.77$. Không khoảng nào chứa một số nguyên, nên hệ không có nghiệm nguyên. `linarith` làm việc trên các trường sắp thứ tự, và theo bổ đề Farkas một chứng chỉ chỉ tồn tại khi không có nghiệm hữu tỉ. Ở đây $(3/2, 3/2)$ là một nghiệm như vậy, nên không có chứng chỉ nào tồn tại.
:::

::: solution exr:auto-nlinarith-hints
(a) $((a + b)/2)^2 - ab = (a - b)^2/4$. (b) $a^2 + b^2 + c^2 - ab - bc - ca = \frac{1}{2}((a - b)^2 + (b - c)^2 + (c - a)^2)$. (c) $a^3 + b^3 - a^2 b - a b^2 = (a + b)(a - b)^2$, một tích của hai thừa số không âm. Không có gợi ý, `nlinarith` thất bại trên (b).

```lean
example (a b : ℝ) : a * b ≤ ((a + b) / 2) ^ 2 := by nlinarith [sq_nonneg (a - b)]
example (a b c : ℝ) : a * b + b * c + c * a ≤ a ^ 2 + b ^ 2 + c ^ 2 := by
  nlinarith [sq_nonneg (a - b), sq_nonneg (b - c), sq_nonneg (c - a)]
example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) : a ^ 3 + b ^ 3 ≥ a ^ 2 * b + a * b ^ 2 := by
  nlinarith [mul_nonneg (add_nonneg ha hb) (sq_nonneg (a - b))]
```
:::

::: solution exr:auto-aesop-rule
Không có quy tắc cho `F4.Od`, `aesop` thất bại ngay:

```text
error: Tactic `aesop` failed, made no progress
Initial goal:
  ⊢ F4.Od 5
```

Với mệnh đề đó, nó chứng minh được mục tiêu, và `aesop?` in ra các bước:

```lean
inductive F4.Od : ℕ → Prop
  | one : F4.Od 1
  | step (n : ℕ) : F4.Od n → F4.Od (n + 2)

example : F4.Od 5 := by aesop (add safe constructors F4.Od)
example : F4.Od 5 := by
  apply F4.Od.step
  apply F4.Od.step
  apply F4.Od.one
```

Một quy tắc là an toàn khi nó không bao giờ biến một mục tiêu chứng minh được thành một mục tiêu không chứng minh được. Hàm tạo `step` chỉ áp dụng cho một mục tiêu `F4.Od (n + 2)`, và nó để lại `F4.Od n`. Nếu `F4.Od (n + 2)` chứng minh được, thì chứng minh của nó phải kết thúc bằng `step`, vì `one` chỉ chứng minh `F4.Od 1`, nên `F4.Od n` cũng chứng minh được. Hàm tạo `one` không để lại mục tiêu nào.
:::

::: solution exr:auto-omega-shadows
Theo ký hiệu của bài tập, hệ có hai cận dưới cho $y$, $27 - 11x \le 13y$ và $7x - 4 \le 9y$, và hai cận trên, $13y \le 45 - 11x$ và $9y \le 7x + 10$. Bốn cặp cho:

| cặp | bóng thực | bóng tối |
| --- | --- | --- |
| $27 - 11x \le 13 y$, $13 y \le 45 - 11x$ | $234 \ge 0$ | $234 \ge 144$ |
| $27 - 11x \le 13 y$, $9 y \le 7x + 10$ | $190x \ge 113$ | $190x \ge 209$ |
| $7x - 4 \le 9 y$, $13 y \le 45 - 11x$ | $190x \le 457$ | $190x \le 361$ |
| $7x - 4 \le 9 y$, $9 y \le 7x + 10$ | $126 \ge 0$ | $126 \ge 64$ |

Bóng thực là $113/190 \le x \le 457/190$, chứa các số nguyên 1 và 2. Bóng tối là $209/190 \le x \le 361/190$, khoảng từ $1.1$ đến $1.9$, không chứa số nguyên nào. Một điểm nguyên của bóng tối sẽ chứng minh rằng có một nghiệm, và một bóng thực rỗng sẽ chứng minh rằng không có nghiệm nào. Ở đây cả hai đều không xảy ra, nên phép kiểm tra Omega phải tìm kiếm trong bóng xám: một tập hữu hạn các bài toán nhỏ hơn, mỗi bài có một phương trình cho $y$, mà nó giải chính xác. `omega` của Lean tại phiên bản cố định không có cả bóng tối lẫn bóng xám, như tài liệu của nó nói. Nó không tìm thấy mâu thuẫn nào trong bóng thực, nên nó báo một phản ví dụ có thể có.
:::

::: solution exr:auto-grind-congruence
Các hạng thức là $a, f(a), f^2(a), f^3(a), f^4(a), f^5(a)$, lúc đầu mỗi hạng thức ở trong một lớp riêng.

1. Giả thiết $f^3(a) = a$ gộp thành $\{a, f^3(a)\}$.
2. Tính đồng dư: $f^3(a)$ và $a$ ở cùng một lớp, nên $f^4(a)$ và $f(a)$ cũng vậy: $\{f(a), f^4(a)\}$.
3. Tính đồng dư: $f^4(a)$ và $f(a)$ ở cùng một lớp, nên $f^5(a)$ và $f^2(a)$ cũng vậy: $\{f^2(a), f^5(a)\}$.
4. Giả thiết $f^5(a) = a$ gộp thành $\{a, f^2(a), f^3(a), f^5(a)\}$.
5. Tính đồng dư: $f^2(a)$ và $a$ ở cùng một lớp, nên $f^3(a)$ và $f(a)$ cũng vậy. Bây giờ cả sáu hạng thức ở cùng một lớp, nên $f(a) = a$.

Tính đúng đắn: ta chứng minh bằng quy nạp theo các bước rằng hai hạng thức bất kỳ của cùng một lớp bằng nhau theo các giả thiết và bốn quy tắc. Lúc đầu mỗi lớp có một hạng thức, và $t = t$ đúng theo tính phản xạ. Một lần gộp theo giả thiết $s = t$ nối lớp của $s$ và lớp của $t$. Với $u$ trong lớp thứ nhất và $v$ trong lớp thứ hai, $u = s$ và $t = v$ đúng theo giả thiết quy nạp, và $u = v$ suy ra theo tính bắc cầu. Một lần gộp theo tính đồng dư nối các lớp của $f(s)$ và $f(t)$, trong đó $s = t$ đúng theo giả thiết quy nạp; tính đồng dư cho $f(s) = f(t)$, và phần còn lại như trước. Tính đối xứng cho các phương trình theo chiều ngược lại.
:::
