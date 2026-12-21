---
title: "Kiểu phụ thuộc trong Lean"
source: content/F7-type-theory/07-dependent-types/07-dept-lean.md
source_hash: "b07e3ea0"
translator: agent
reviewed_by: ""
---

Lean viết $\Pi x{:}A.B$ là `(x : A) → B` hoặc `∀ x : A, B`, và $\Sigma x{:}A.B$ là `(x : A) × B`, ký hiệu cho `Sigma (fun x : A => B)`.

```lean
#check @Vector.append
example : ((n : Nat) → Vector Nat n) = (∀ n : Nat, Vector Nat n) := rfl
example : ((n : Nat) × Fin (n + 1)) = Sigma (fun n : Nat => Fin (n + 1)) := rfl
#check ((n : Nat) ×' n > 2)
#check {n : Nat // n > 2}
```

Dòng đầu tiên in ra kiểu của hàm trong @fig:dept-opening:

```text
@Vector.append : {α : Type u_1} → {n m : Nat} → Vector α n → Vector α m → Vector α (n + m)
```

## Đối số ngầm định

Các biến buộc của `Vector.append` nằm trong ngoặc nhọn là ngầm định: Lean tìm ra chúng từ kiểu của các vectơ. Đây là một dịch vụ của sự tinh chế (@def:tac-elaboration), không phải một thay đổi trong lý thuyết kiểu: nhân kiểm tra (@def:tac-proof-kernel) kiểm tra một hạng thức có đủ cả năm đối số.

@fig:dept-elaboration theo dõi một lần dùng. Với `Vector.append v w` trong đó `v : Vector Nat 2` và `w : Vector Nat 3`, bộ tinh chế tạo các biến meta ${?}\alpha$, ${?}n$ và ${?}m$. Bài toán `Vector Nat 2 =?= Vector ?α ?n` cho ${?}\alpha := \mathrm{Nat}$ và ${?}n := 2$, và vectơ thứ hai cho ${?}m := 3$. Nhân kiểm tra `@Vector.append Nat 2 3 v w`, trong đó `@` tắt các biến buộc ngầm định:

```lean
def v : Vector Nat 2 := #v[1, 2]
def w : Vector Nat 3 := #v[3, 4, 5]
#check Vector.append v w
#check @Vector.append Nat 2 3 v w
example : Vector Nat 5 := Vector.append v w
```

Cả hai dòng `#check` đều in ra `v.append w : Vector Nat (2 + 3)`. Dòng cuối qua được nhờ quy tắc chuyển đổi, vì `2 + 3` tính ra `5`.

::: figure fig:dept-elaboration {fig=f7-dept-elaboration width=1.0}
Sự tinh chế `Vector.append v w`: một biến meta cho mỗi đối số ngầm định, phép hợp nhất với kiểu của `v` và `w`, và hạng thức đầy đủ được chuyển cho nhân kiểm tra, nơi nó được kiểm tra lại.
:::

Nhân quyết định đẳng thức định nghĩa theo một cách khác với @sec:dept-checking. Nó chỉ rút gọn hai vế cho tới khi có thể so sánh phần đầu của chúng, chỉ mở các định nghĩa khi buộc phải làm vậy, và thêm các quy tắc như η và tính không phân biệt chứng minh.

## Phép chuyển đổi trong thực tế

Một kiểu vectơ của riêng ta cho thấy quy tắc chuyển đổi giúp được ở đâu và không giúp được ở đâu. Phép cộng trên `Nat` được định nghĩa bằng đệ quy theo đối số thứ hai, nên `n + 0` tính ra `n`, nhưng `0 + n` không tính được khi `n` là một biến.

```lean
namespace Dept
inductive Vec (α : Type) : Nat → Type where
  | nil : Vec α 0
  | cons {n : Nat} : α → Vec α n → Vec α (n + 1)

def Vec.append {α : Type} {m : Nat} : {n : Nat} → Vec α n → Vec α m → Vec α (m + n)
  | _, .nil, w => w
  | _, .cons a v, w => .cons a (Vec.append v w)

example {α : Type} {n : Nat} (v : Vec α n) : Vec α (n + 0) := v
example {α : Type} {n : Nat} (v : Vec α n) : Vec α (0 + n) := by
  rw [Nat.zero_add]; exact v
end Dept
```

Các trường hợp của `Vec.append` cần `Vec α m` khớp với `Vec α (m + 0)`, và `(m + n) + 1` khớp với `m + (n + 1)`, và cả hai đều đúng nhờ tính toán. Với kiểu kết quả `Vec α (n + m)`, các trường hợp cần `0 + m` và `n + 1 + m`, vốn không tính được. Lean bác bỏ cả hai trường hợp, và thông báo cho trường hợp thứ hai là

```text
Type mismatch
  cons a (append v w)
has type
  Vec α (n✝ + m + 1)
but is expected to have type
  Vec α (n✝ + 1 + m)
```

Hai kiểu này bằng nhau với mỗi số, nhưng chỉ nhờ quy nạp, điều mà quy tắc chuyển đổi không làm. Ví dụ cuối cho thấy cách khắc phục: phép viết lại bằng `Nat.zero_add` biến đổi mục tiêu dọc theo một chứng minh của `0 + n = n`, một kiểu đồng nhất, chủ đề của Chương 11.

::: check chk:dept-lean
1. Hãy viết kiểu của `Vector.append` với mọi biến buộc tường minh, như một hạng thức của @def:dept-pi.
2. Bộ tinh chế giải tìm những gì trong `Vector.append v w`, và cái gì kiểm tra kết quả?
3. `example {n : Nat} (v : Dept.Vec Nat n) : Dept.Vec Nat (n + 1 + 0) := Dept.Vec.cons 0 v` có qua được kiểm tra kiểu không?
:::
