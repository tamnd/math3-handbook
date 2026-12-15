---
title: Lời giải
source: content/F4-formal-mathematics/05-mathlib-layout/solutions.md
source_hash: "d3508a68"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mlib-what
1. Lean tạo ra các khai báo của riêng nó cho nhiều lệnh, chẳng hạn các định nghĩa phụ của một `match` và các phương trình của một định nghĩa đệ quy. Không ai viết chúng, và đếm chúng sẽ làm thư viện trông lớn hơn thực tế.
2. Một định nghĩa chỉ hữu ích khi có các sự kiện về nó. Mỗi khái niệm mới đi kèm nhiều bổ đề nhỏ: nó tương tác thế nào với phép cộng, với thứ tự, với mỗi ánh xạ và mỗi trường hợp đặc biệt.
3. Các thay đổi khác được hợp nhất trong khi một pull request chờ, và hai thay đổi mà mỗi cái tự dựng được vẫn có thể cùng nhau làm hỏng thư viện. Bors dựng trên nhánh master hiện tại, nên nhánh master luôn dựng được.
:::

::: answer chk:mlib-folders
1. Hàm liên tục nằm trong `Topology`, đạo hàm trong `Analysis` (trong `Analysis/Calculus`), và số nguyên tố trong `Data/Nat/Prime`, với lý thuyết sâu hơn trong `NumberTheory`.
2. Lean báo lỗi `Unknown constant` khi nó elaborate lệnh, nên `#eval` không bao giờ chạy: dấu backquote kép kiểm tra tên vào lúc đó. Tên `nat.prime` là của mathlib3; Mathlib 4 viết `Nat.Prime`.
3. Định thức cần các tổng trên các hoán vị và các sự kiện về chúng. `Data/Matrix` chứa dữ liệu cơ bản để nhiều tệp có thể import nó với chi phí thấp, và lý thuyết hoán vị sẽ làm nó tốn kém.
:::

::: answer chk:mlib-imports
1. `Mathlib.Logic.Basic` giữ độ sâu 0 và `Mathlib.Order.Basic` giữ độ sâu 1. `Mathlib.Algebra.Group` giờ import một tệp có độ sâu 1, nên độ sâu của nó là 2, và `Mathlib.Algebra.Order` import các tệp có độ sâu 1 và 2, nên độ sâu của nó là 3.
2. Độ sâu của mỗi tệp sẽ lớn hơn độ sâu của tệp kia ít nhất một, nên nó sẽ lớn hơn chính nó. Không số nào có tính chất này. Chương trình dừng với lỗi `import cycle through ...`, và Lean từ chối import thứ hai.
3. Chỉ chính tệp đó. Không tệp nào ở trên nó trong đồ thị, nên không tệp nào khác phụ thuộc vào nó.
:::

::: answer chk:mlib-namespaces
1. Nó có nghĩa là `F4.double`. Bên ngoài không gian tên bạn viết `F4.double`, hoặc `double` sau `open F4`.
2. `Function.Injective.comp hf hg`, vì kiểu của `hf` có đầu là `Function.Injective`. Định lý nói rằng `f ∘ g` là đơn ánh khi `f` và `g` là đơn ánh.
3. Kiểu của `h` là `LT.lt a b`, nên Lean tìm `LT.lt.trans`, một bí danh của `lt_trans`. Người viết chỉ cần biết rằng `h` là một bất đẳng thức chặt.
:::

::: answer chk:mlib-naming
1. `mul_comm`, và `add_nonneg`. Cả hai đều có trong Mathlib với các phát biểu này.
2. `m < n.succ ↔ m ≤ n`: vế trái có `lt` và `succ` theo thứ tự này, và `iff` theo sau.
3. `a / a = 1`. Nó cần `a ≠ 0`, vì `0 / 0 = 0` trong Lean. Đầu ra của `#check div_self` cho thấy giả thiết `(h : a ≠ 0)`.
:::

::: answer chk:mlib-style
1. Một cảnh báo để việc dựng tiếp tục, nên các lỗi sẽ chồng chất. Là một lỗi, nó làm dừng việc dựng trong CI, và pull request không thể được hợp nhất cho tới khi tác giả sửa nó hoặc đánh dấu khai báo bằng `@[nolint ...]` kèm một lý do.
2. `simp` viết lại `x * 1` thành `x` bằng `mul_one` trước, nên vế trái không bao giờ xuất hiện khi `simp` tìm nó. Quy tắc nên được phát biểu cho `x`.
3. Xóa đi sẽ làm hỏng ngay mỗi dự án dùng tên đó. Bí danh cho mỗi dự án thời gian để chuyển, và cảnh báo cho nó biết tên mới.
:::

## Bài tập

::: solution exr:mlib-guess-ten
```lean
#check add_comm
#check mul_assoc
#check add_zero
#check mul_zero
#check sub_self
#check lt_trans
#check le_antisymm
#check abs_nonneg
#check add_pos
#check lt_irrefl

example (a b : ℝ) (ha : 0 < a) (hb : 0 < b) : 0 < a + b := add_pos ha hb
```

Cả mười tên đều tồn tại. Hai trong số chúng có điều bất ngờ. `mul_assoc` phát biểu `a * b * c = a * (b * c)`: Lean đọc `a * b * c` là `(a * b) * c`, nên định lý đi từ cách nhóm bên trái sang cách nhóm bên phải, ngược chiều với sự kiện như đã cho. Và `add_pos` tại phiên bản cố định có một phát biểu tổng quát hơn, `b < c → 0 < a → b < c + a`. Sự kiện như đã cho là trường hợp $b = 0$ của nó, và `add_pos ha hb` chứng minh nó, vì Lean tìm ra trường hợp này bằng phép hợp nhất.
:::

::: solution exr:mlib-find-files
```lean
open Lean in
/-- The module that declares the constant `n`. -/
def F4.moduleOf (n : Name) : CoreM Name := do
  let env ← getEnv
  let some i := env.getModuleIdxFor? n | throwError "{n} is not imported"
  return env.header.moduleNames[i.toNat]!

#eval F4.moduleOf ``Finset.card
#eval F4.moduleOf ``Real.sqrt
#eval F4.moduleOf ``Matrix.det
#eval F4.moduleOf ``Nat.gcd
#eval F4.moduleOf ``ZMod
```

```text
`Mathlib.Data.Finset.Card
`Mathlib.Analysis.Real.Sqrt
`Mathlib.LinearAlgebra.Matrix.Determinant.Basic
`Init.Data.Nat.Gcd
`Mathlib.Data.ZMod.Defs
```

Căn bậc hai nằm trong `Analysis`, vì Mathlib định nghĩa nó từ thứ tự và tính đầy đủ của số thực, bằng các công cụ của giải tích. `Nat.gcd` nằm trong chính Lean, trong `Init`, vì Lean cần nó cho số học của riêng mình.
:::

::: solution exr:mlib-read-header
(a) `Mathlib.Algebra.Order.Ring.Lemmas`, `Mathlib.Data.Nat.Prime.Defs` và `Mathlib.Tactic.NormNum`, cùng với mọi tệp mà các tệp này import.

(b) `B` dùng được các khai báo công khai của chính tệp này, và các khai báo của hai tệp mà nó import bằng `public import`. Import thường của `Mathlib.Tactic.NormNum` chỉ phục vụ tệp này, nên `B` phải tự import nó để dùng nó.

(c) Lớn hơn một so với độ sâu lớn nhất của các import của nó: $55 + 1 = 56$.
:::

::: solution exr:mlib-dot-read
```lean
section

variable (a b c : ℝ) (h : a ≤ b) (h' : b ≤ c) (p : ℕ) (hp : p.Prime)

#check h.trans h'
#check h.antisymm
#check hp.two_le
#check hp.pos
#check p.succ

end
```

```text
LE.le.trans h h' : a ≤ c
LE.le.antisymm h : b ≤ a → a = b
Nat.Prime.two_le hp : 2 ≤ p
Nat.Prime.pos hp : 0 < p
p.succ : ℕ
```

`h.trans h'` là `LE.le.trans h h'`, một chứng minh của `a ≤ c`. `h.antisymm` là `LE.le.antisymm h`, hạng thức này còn chờ một chứng minh của `b ≤ a` rồi cho `a = b`. `hp.two_le` và `hp.pos` là `Nat.Prime.two_le hp` và `Nat.Prime.pos hp`. `p.succ` là số `Nat.succ p`, mà Lean in ra là `p.succ`.
:::

::: solution exr:mlib-names-to-statements
`mul_self_nonneg a : 0 ≤ a * a`. `Nat.lt_succ_iff : m < n.succ ↔ m ≤ n`. `neg_add_cancel a : -a + a = 0`. `abs_sub_comm a b : |a - b| = |b - a|`. `Nat.le_of_lt_succ : m < n.succ → m ≤ n`. Mỗi phát biểu khớp với đầu ra của `#check`, trong Mục 5.5 hoặc bên dưới:

```lean
#check abs_sub_comm
#check Nat.le_of_lt_succ
```

```text
abs_sub_comm.{u_1} {α : Type u_1} [Lattice α] [AddGroup α] (a b : α) : |a - b| = |b - a|
Nat.le_of_lt_succ {m n : ℕ} : m < n.succ → m ≤ n
```
:::

::: solution exr:mlib-import-chain
Một chuỗi có bảy bước:

```text
Mathlib.LinearAlgebra.Dimension.Finrank
→ Mathlib.LinearAlgebra.Dimension.Basic
→ Mathlib.Data.Set.Card
→ Mathlib.SetTheory.Cardinal.Finite
→ Mathlib.Data.ZMod.Defs
→ Mathlib.Data.Nat.ModEq
→ Mathlib.Data.Int.GCD
→ Mathlib.Order.Basic
```

Không chuỗi nào ngắn hơn: một phép tìm kiếm trên đồ thị import từ tệp thứ nhất cho bảy là số bước ít nhất. Độ sâu cho một chặn yếu hơn. `Dimension.Finrank` có độ sâu 69 và `Order.Basic` có độ sâu 20. Mỗi bước làm giảm độ sâu ít nhất một (@prop:mlib-depth), nhưng một bước có thể làm giảm nhiều hơn, nên chỉ riêng độ sâu thì cho phép một chuỗi một bước. Chúng cho một chặn trên cho độ dài của chuỗi dài nhất: 49 bước.
:::

::: solution exr:mlib-namespace-file
```lean
namespace F4.Seq

/-- The sum of the first n odd numbers. -/
def oddSum : ℕ → ℕ
  | 0 => 0
  | n + 1 => oddSum n + (2 * n + 1)

theorem oddSum_eq_sq (n : ℕ) : oddSum n = n ^ 2 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [oddSum, ih]
    ring

end F4.Seq

example : F4.Seq.oddSum 10 = 100 := F4.Seq.oddSum_eq_sq 10

open F4.Seq in
example : oddSum 7 = 49 := oddSum_eq_sq 7
```
:::

::: solution exr:mlib-section-variables
```lean
section

variable {α : Type*} [LinearOrder α] (a b c : α)

theorem F4.min_le_left' : min a b ≤ a := min_le_left a b

theorem F4.min_comm' : min a b = min b a := min_comm a b

theorem F4.max_le_iff' : max a b ≤ c ↔ a ≤ c ∧ b ≤ c := max_le_iff

end

#check F4.min_le_left'
#check F4.min_comm'
#check F4.max_le_iff'
```

```text
F4.min_le_left'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : min a b ≤ a
F4.min_comm'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : min a b = min b a
F4.max_le_iff'.{u_1} {α : Type u_1} [LinearOrder α] (a b c : α) : max a b ≤ c ↔ a ≤ c ∧ b ≤ c
```

Hai định lý đầu nhận `α`, thể hiện, `a` và `b`, mà không nhận `c`, vì phát biểu của chúng không dùng nó. Định lý thứ ba nhận cả ba.
:::

::: solution exr:mlib-lint-repair
Có bốn lỗi. Định nghĩa `sq` không có docstring, và `sq_pos` có đối số không dùng tới `m`. Quy tắc simp `sq_add_zero` có vế trái `sq (n + 0)`, mà `simp` viết lại thành `sq n` bằng `add_zero` trước. Và `sq_le` có giả thiết không dùng tới `h`, vì `n ≤ n * n` đúng với mọi số tự nhiên, kể cả $0$. Tệp đã sửa ở dưới; báo cáo của `#lint` đếm mọi khai báo của tệp chứa các lời giải này.

```lean
namespace F4

/-- The square of a natural number. -/
def sq (n : ℕ) : ℕ := n * n

theorem sq_pos (n : ℕ) (h : 0 < n) : 0 < sq n := by
  unfold sq
  exact Nat.mul_pos h h

@[simp] theorem sq_eq (n : ℕ) : sq n = n * n := rfl

theorem sq_le (n : ℕ) : n ≤ sq n := Nat.le_mul_self n

end F4

#lint only docBlame unusedArguments simpNF
```

```text
-- Found 0 errors in 10 declarations (plus 8 automatically generated ones) in the current file with 3 linters


-- All linting checks passed!
```
:::

::: solution exr:mlib-folder-count
`NumberTheory` có 254 tệp và 79 557 dòng tại phiên bản cố định. Để đếm định lý, hãy thêm một trường `Theorems` vào `File`, đặt nó trong `Read` bằng số dòng bắt đầu bằng `theorem ` hoặc `lemma `, và cộng nó lại trong `Folders`. Trong các thư mục có ít nhất 40 tệp, nhiều dòng định lý nhất trên mỗi nghìn dòng là ở `SetTheory` (126), `Basic` (113), `Data` (111), `Order` (103) và `Logic` (95). Các thư mục này chứa nhiều bổ đề ngắn về các đối tượng cơ bản. Ít nhất là ở `Tactic` (16) và `CategoryTheory` (45), những thư mục có các tệp chứa chương trình và các cấu trúc dài.

Một dòng bắt đầu bằng `theorem` không phải lúc nào cũng là một định lý. Một định lý có thể bắt đầu bằng `protected theorem`, `private theorem` hoặc `@[simp] theorem` trên một dòng, và những định lý này bị bỏ sót. Thuộc tính `to_additive` tạo ra một định lý thứ hai từ một dòng. Và một dòng bên trong một chú thích có thể bắt đầu bằng từ đó.
:::

::: solution exr:mlib-rename
`positive_product` là `mul_pos`; `SquareNonneg` là `mul_self_nonneg`, ở dạng `snake_case` và với các từ của `a * a`; `le_from_lt` là `le_of_lt`; `prime_ge_2` là `Nat.Prime.two_le`, với `le` thay cho `ge` và nằm trong không gian tên của giả thiết của nó. Cả bốn đều tồn tại. Với `two_times`, vế trái là `n + n`, nên một tên sẽ bắt đầu bằng `add_self`. Mathlib không có dạng này: nó phát biểu `two_mul : 2 * n = n + n`, và một chứng minh dùng `(two_mul n).symm` hoặc viết lại bằng `← two_mul`.
:::

::: solution exr:mlib-reverse-closure
Hãy đảo chiều mỗi cạnh: lập một ánh xạ từ mỗi tệp tới các tệp import nó. Khi đó một phép tìm kiếm theo chiều rộng từ $b$ trên các cạnh đã đảo chiều thăm mỗi tệp import $b$ trực tiếp hoặc qua các tệp khác, và số đếm là số tệp được thăm, không tính $b$. Trên `tiny`, các số đếm là 3 cho `Mathlib.Logic.Basic`, 1 cho `Mathlib.Order.Basic` và `Mathlib.Algebra.Group`, và 0 cho `Mathlib.Algebra.Order`. Tại phiên bản cố định, phép tìm kiếm cho 7933 và 1673, như trong văn bản.

Một thay đổi ở một tệp khiến mỗi tệp ở trên nó phải biên dịch lại, nên chi phí của thay đổi tăng theo số đếm. Độ sâu của một tệp đo chuỗi bên dưới nó, chuỗi phải được biên dịch trước nó, và công việc đó không phải làm lại khi tệp thay đổi. Tệp `Order.Basic` có độ sâu 20 và số đếm 7933; tệp sâu nhất, ở độ sâu 178, có số đếm 0.
:::

::: solution exr:mlib-depth-proof
(a) Bắt đầu tại một đỉnh bất kỳ và đi theo các cạnh đi ra chừng nào còn đi được. Vì đồ thị không có chu trình, không đỉnh nào xuất hiện hai lần, nên cuộc đi kết thúc sau ít bước hơn số đỉnh, tại một đỉnh không có cạnh đi ra.

(b) Quy nạp theo số đỉnh. Đặt lên đầu một đỉnh $v$ không có cạnh đi ra, theo (a). Đồ thị bỏ đi $v$ không có chu trình, nên theo giả thiết quy nạp các đỉnh của nó có một danh sách như thế; đặt danh sách đó sau $v$. Mỗi cạnh của toàn bộ đồ thị hoặc nằm trong đồ thị nhỏ hơn, nơi nó đi từ đỉnh đứng sau tới đỉnh đứng trước, hoặc kết thúc tại $v$, đỉnh đứng đầu; không cạnh nào bắt đầu tại $v$.

(c) Liệt kê các đỉnh theo độ sâu tăng dần, theo thứ tự bất kỳ trong cùng một độ sâu. Theo @prop:mlib-depth, một cạnh $a \to b$ có $\operatorname{depth}(a) > \operatorname{depth}(b)$, nên $a$ đứng sau $b$. Hãy biên dịch các tệp theo thứ tự này: mỗi tệp đứng sau mọi tệp mà nó import.
:::

::: solution exr:mlib-one-library
Hai lý do cho một thư viện duy nhất. Thứ nhất, các phần khớp với nhau: một định lý về nhóm được phát biểu với cùng các định nghĩa như định lý về vành dùng nó, nên không cần chuyển đổi giữa các dự án. Bài báo năm 2020 nói rằng các tác giả đã “integrated their projects with each other and with mathlib itself” (tích hợp các dự án của họ với nhau và với chính mathlib) [@mathlib2020]. Thứ hai, một thay đổi ở một định nghĩa cơ bản được làm một lần, trong một pull request, và CI cho thấy ngay mỗi tệp bị hỏng, nên toàn bộ thư viện cùng chuyển động.

Hai cái giá. Thứ nhất, việc dựng: 7933 tệp phụ thuộc vào `Order.Basic`, và một thay đổi ở đó biên dịch lại gần như toàn bộ thư viện, nên các thay đổi ở tệp tầng thấp cần cẩn thận và cần duyệt. Thứ hai, việc duyệt: khoảng 1500 pull request đang mở cùng lúc, và mỗi cái chờ một người duyệt trong lĩnh vực của nó. Một dự án riêng sẽ không phải chờ ai. Các chuỗi dài của đồ thị import, với độ sâu trung bình 77.7, cho thấy các lĩnh vực phụ thuộc lẫn nhau. Đây cùng lúc là cái lợi và cái giá của một thư viện duy nhất.
:::

::: solution exr:mlib-port
Một tệp chỉ có thể được chuyển sau các tệp mà nó import, vì tệp đã dịch phải biên dịch được với chúng. Vì vậy việc chuyển đổi đi dần lên theo đồ thị import, từ độ sâu 0, và tại mỗi thời điểm các tệp có thể chuyển được là những tệp mà mọi import của chúng đã xong. Độ sâu chặn tốc độ của quá trình này. Một tệp ở độ sâu $d$ chờ một chuỗi $d$ tệp bên dưới nó, nên chuỗi dài nhất đặt ra một chặn dưới cho thời gian, dù có bao nhiêu người. Nhiều người có thể làm việc cùng lúc trên phần giữa rộng của @fig:mlib-import-depth, và các tệp có độ sâu lớn phải chờ các chuỗi của chúng.

Lean 4 mang tới các quy ước mới về kiểu chữ. Trong mathlib3 mọi tên đều ở dạng `snake_case`: số nguyên tố là `nat.prime`, và định lý là `nat.prime.two_le`. Trong Mathlib 4, kiểu và mệnh đề ở dạng `UpperCamelCase` và các không gian tên đi theo chúng, nên các tên là `Nat.Prime` và `Nat.Prime.two_le`.
:::
