---
title: Hàm
source: content/F4-formal-mathematics/02-terms-and-types/02-typ-functions.md
source_hash: "e7f7823c"
translator: agent
reviewed_by: ""
---

Trong F1, một hàm từ $A$ đến $B$ là một tập các cặp, một tập con của $A \times B$ với một cặp cho mỗi phần tử của $A$ (@def:function). Trong Lean, một hàm là một hạng thức thuộc loại riêng, với một kiểu thuộc loại riêng. Mục này cho thấy cách viết hàm, áp dụng hàm, và đọc kiểu của chúng.

## Kiểu hàm

::: definition def:typ-function-type (Kiểu hàm) {lean="none: the arrow is a primitive of the type theory"}
Với các kiểu $\alpha$ và $\beta$, **kiểu hàm** $\alpha \to \beta$ là kiểu của các hàm từ $\alpha$ đến $\beta$. Nếu $f : \alpha \to \beta$ và $a : \alpha$, thì phép áp dụng $f\,a$ có kiểu $\beta$.
:::

Lean viết phép áp dụng `f` vào `a` là `f a`, với một dấu cách và không có ngoặc. Ngoặc chỉ dùng để nhóm: `f (a + 1)` áp dụng `f` vào `a + 1`, còn `f a + 1` cộng $1$ vào `f a`.

Một hàm được viết bằng `fun`. Hạng thức `fun x => x ^ 2 + 1` là hàm gửi `x` tới $x^2 + 1$. Đây là một **trừu tượng hóa lambda**: nó tạo ra một hàm từ một hạng thức `x ^ 2 + 1` có chứa biến `x`. (Tên gọi đến từ ký hiệu $\lambda x.\, x^2 + 1$ của Church [@church1940].) Lean in ra `fun x => ...`, và trình soạn thảo chấp nhận `↦` thay cho `=>`.

```lean
#check fun (x : ℕ) => x ^ 2 + 1
#eval (fun (x : ℕ) => x ^ 2 + 1) 3
def sq1 (x : ℕ) : ℕ := x ^ 2 + 1
#check sq1
#print sq1
```

```text
fun x => x ^ 2 + 1 : ℕ → ℕ
10
sq1 (x : ℕ) : ℕ
def sq1 : ℕ → ℕ :=
fun x => x ^ 2 + 1
```

Lệnh `def sq1 (x : ℕ) : ℕ := ...` là cách viết tắt của `def sq1 : ℕ → ℕ := fun x => ...`, và `#print` cho thấy cách viết đầy đủ. Biến `x` là biến buộc: `fun x => x ^ 2 + 1` và `fun y => y ^ 2 + 1` là cùng một hàm, cũng như $\sum_i a_i$ và $\sum_j a_j$ là cùng một tổng.

## Hàm hai đối số

Một hàm hai đối số nhận đối số thứ nhất và trả về một hàm nhận đối số thứ hai. Vì vậy kiểu của phép cộng trên `ℕ` là `ℕ → ℕ → ℕ`, mà Lean đọc là `ℕ → (ℕ → ℕ)`: mũi tên nhóm về bên phải. Cách viết hàm nhiều đối số này là *currying*, theo tên Haskell Curry. @fig:typ-function-arrow vẽ điều đó.

::: figure fig:typ-function-arrow {fig=f4-typ-function-arrow width=1.0}
Kiểu `ℕ → ℕ → ℕ` dưới dạng các hộp lồng nhau. Hàm `Nat.add` nhận `3` và trả về hàm `Nat.add 3`, có kiểu `ℕ → ℕ`. Hàm đó nhận `4` và trả về `7`. Vậy `Nat.add 3 4` là `(Nat.add 3) 4`.
:::

Phép áp dụng nhóm về bên trái, ngược với mũi tên: `Nat.add 3 4` là `(Nat.add 3) 4`. Mỗi quy tắc trong hai quy tắc làm cho quy tắc kia dễ đọc. Một hàm hai đối số có thể nhận một đối số và chờ đối số thứ hai.

```lean
#check Nat.add
#check Nat.add 3
#eval Nat.add 3 4
#eval List.map (Nat.add 10) [1, 2, 3]
```

```text
Nat.add : ℕ → ℕ → ℕ
Nat.add 3 : ℕ → ℕ
7
[11, 12, 13]
```

Dòng cuối đưa hàm `Nat.add 10` cho `List.map`, hàm này áp dụng nó vào từng phần tử của danh sách. Một hàm là một hạng thức như mọi hạng thức khác, nên nó có thể là một đối số và một kết quả.

## Hợp thành và tính toán

Hàm hợp $g \circ f$ của F1 là `g ∘ f` trong Lean (gõ `\circ`). Nó cũng là một hàm, định nghĩa bởi `fun x => g (f x)`.

```lean
#eval ((fun (x : ℕ) => x + 1) ∘ (fun x => 2 * x)) 5
#reduce fun (f g : ℕ → ℕ) => g ∘ f
```

```text
11
fun f g x => g (f x)
```

Lệnh `#eval` chạy một hạng thức như một chương trình và in ra giá trị. Lệnh `#reduce` tính toán với hạng thức theo các quy tắc của logic, và in kết quả ra dưới dạng một hạng thức. Quy tắc chính là *phép rút gọn beta*: một phép áp dụng `(fun x => t) a` rút gọn thành `t` với `a` thay cho `x`. Ở đây `#reduce` mở `∘` ra và rút gọn phép áp dụng, rồi dừng ở `fun f g x => g (f x)`, vì nó không biết `f` và `g`. Hai lệnh cho cùng kết quả trên các số. Chúng khác nhau ở cách đi tới đó, và @sec:typ-defeq quay lại với phép tính bên trong logic.

::: example ex:typ-two-ways (Một hàm hai đối số, viết hai lần)
Hàm đưa $a$ và $b$ tới $a^2 + b$ có thể viết với hai biến hay với các `fun` lồng nhau.

```lean
def f2 (a b : ℕ) : ℕ := a ^ 2 + b
def f2' : ℕ → ℕ → ℕ := fun a => fun b => a ^ 2 + b
example : f2 = f2' := rfl
example : f2 3 = fun b => 9 + b := rfl
```

Dòng thứ ba nói rằng hai định nghĩa cho cùng một hàm, và `rfl` chứng minh điều đó bằng cách mở cả hai ra. Dòng thứ tư áp dụng `f2` vào một đối số, và nhận được một hàm của `b`.
:::

Phần lớn các hàm trong Lean tính được giá trị của chúng, và `#eval` chạy chúng như chương trình. Mathlib cũng có những hàm mà không chương trình nào tính được, như việc chọn một cơ sở hay giới hạn của một dãy. Chúng được dựng bằng một tiên đề, và Lean đánh dấu các định nghĩa dùng tiên đề đó bằng từ `noncomputable`. Chương 3 quay lại với các tiên đề.

::: check chk:typ-functions
1. Kiểu của `fun (x : ℕ) (b : Bool) => if b then x else 0` là gì?
2. Lean đọc `f a b + c` như thế nào, và đọc `α → β → γ` như thế nào?
3. `#reduce (fun (f : ℕ → ℕ) => f (f 1)) (fun x => x + 3)` in ra gì?
:::
