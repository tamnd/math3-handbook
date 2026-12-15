---
title: Tập hợp như kiểu
source: content/F4-formal-mathematics/08-sets-functions-quotients/05-sfq-subtypes.md
source_hash: "30f574b9"
translator: agent
reviewed_by: ""
---

Một tập hợp `s : Set α` là một vị từ, nhưng nhiều phát biểu cần một kiểu: tập xác định của một hàm, kiểu của các hạng thức trong một `Equiv`, hay tập nền của một cấu trúc. Mục 4.2 đã gặp kiểu con `{x : α // p x}` (@def:cls-subtype). Mục này cho thấy Mathlib biến mỗi tập hợp thành một kiểu con như vậy, và điều đó có ý nghĩa gì với các hàm và các chứng minh của chúng.

## Phép ép kiểu từ tập hợp sang kiểu

Khi một tập hợp xuất hiện ở chỗ Lean chờ một kiểu, Lean chèn phép ép kiểu `↥s`. Đó là kiểu con `{x : α // x ∈ s}`, và một hạng thức của nó là một cặp gồm một phần tử và một chứng minh của việc thuộc:

```lean
def F4.nonneg : Set ℝ := {x | 0 ≤ x}

def F4.two : F4.nonneg := ⟨2, by norm_num [F4.nonneg]⟩

#check F4.two
#check (F4.two : ℝ)
```

```text
F4.two : ↑F4.nonneg
↑F4.two : ℝ
```

Kiểu của `F4.two` được in ra là `↑F4.nonneg`: mũi tên đánh dấu phép ép kiểu tập hợp thành một kiểu. Dòng thứ hai ép kiểu ngược lại: từ một hạng thức của kiểu con tới giá trị của nó trong `ℝ`, tức là `Subtype.val`. Với `x : ↥s`, giá trị là `x.val` hay `(x : α)`, và chứng minh của việc thuộc là `x.property` hay `x.2`. @fig:sfq-subtype vẽ hai chiều đó.

::: figure fig:sfq-subtype {fig=f4-sfq-subtype width=1.0}
Kiểu con `↥s` của tập `s` các số thực không âm. Mỗi hạng thức của nó là một cặp gồm một số thực và một chứng minh `h` rằng số đó thuộc `s`, và `Subtype.val` gửi cặp đó tới số đó. Số `-1` là một số thực, nhưng không hạng thức nào của `↥s` được ánh xạ tới nó.
:::

Phép ép kiểu dùng được cho mọi tập hợp. Toàn bộ tập `Set.univ` trở thành một kiểu, và một hàm có thể nhận một tập hợp rồi nhận một phần tử của nó:

```lean
#check ((Set.univ : Set ℕ) : Type)
#check fun (s : Set ℕ) (x : s) => x.val + 1
```

```text
↑Set.univ : Type
fun s x => ↑x + 1 : (s : Set ℕ) → ↑s → ℕ
```

Kiểu thứ hai là một kiểu hàm phụ thuộc, như ở Chương 2: kiểu của đối số `x` phụ thuộc vào đối số `s`.

## Hàm trên một tập hợp

F1 thường thu hẹp một hàm vào một phần của tập xác định của nó. Phép bình phương không phải là đơn ánh trên `ℝ`, nhưng nó là đơn ánh trên các số thực không âm. Trong Lean, có hai cách nói điều này. Cách thứ nhất định nghĩa một hàm trên kiểu con. Các giá trị của nó cũng phải nằm trong kiểu con, nên mỗi giá trị mang theo một chứng minh:

```lean
def F4.sq : F4.nonneg → F4.nonneg := fun x => ⟨(x : ℝ) ^ 2, by
  show (0 : ℝ) ≤ (x : ℝ) ^ 2
  positivity⟩

example : Function.Injective F4.sq := by
  intro x y h
  have hx : (0 : ℝ) ≤ x := x.2
  have hy : (0 : ℝ) ≤ y := y.2
  have h' : (x : ℝ) ^ 2 = (y : ℝ) ^ 2 := congrArg Subtype.val h
  apply Subtype.ext
  nlinarith [sq_nonneg ((x : ℝ) - y), sq_nonneg ((x : ℝ) + y)]
```

Dòng `show` mở việc thuộc `(x : ℝ) ^ 2 ∈ F4.nonneg` thành một bất đẳng thức mà `positivity` chứng minh được. Trong chứng minh tính đơn ánh, `h` là một phương trình giữa các cặp. Hạng thức `congrArg Subtype.val h` biến nó thành một phương trình giữa các giá trị, và `Subtype.ext` đưa mục tiêu `x = y` về `(x : ℝ) = y` theo cùng cách đó. Các chứng minh của việc thuộc không đóng vai trò gì trong phương trình, theo tính không phân biệt chứng minh.

Cách thứ hai giữ hàm trên `ℝ` và phát biểu tính đơn ánh trên tập hợp, bằng `Set.InjOn`:

```lean
example : Set.InjOn (fun x : ℝ => x ^ 2) {x | 0 ≤ x} := by
  intro x hx y hy h
  have hx' : 0 ≤ x := hx
  have hy' : 0 ≤ y := hy
  simp only at h
  nlinarith [sq_nonneg (x - y), sq_nonneg (x + y)]

example : ¬ Function.Injective (fun x : ℝ => x ^ 2) := by
  intro h
  have := @h (-1) 1 (by norm_num)
  norm_num at this
```

Cách thứ hai thường dễ hơn, vì không giá trị nào cần chứng minh. Mathlib dùng nó cho các phát biểu của giải tích: `Set.InjOn f s`, `Set.MapsTo f s t` và `Set.SurjOn f s t`. Cách thứ nhất là cần thiết khi kết quả phải là một kiểu, chẳng hạn cho một `Equiv`. Một ánh xạ đơn ánh cho một tương đương lên tập giá trị của nó, là một tập hợp được biến thành một kiểu:

```lean
#check Equiv.ofInjective (fun n : ℕ => 2 * n) (fun a b h => by simpa using h)
```

```text
Equiv.ofInjective (fun n => 2 * n) ⋯ : ℕ ≃ ↑(Set.range fun n => 2 * n)
```

Đây là song ánh của F1 giữa các số tự nhiên và các số chẵn, ở dạng của @def:sfq-equiv.

::: check chk:sfq-subtypes
1. Với `x : ↥s` và `s : Set ℝ`, `x.val` và `x.2` là gì?
2. Vì sao định nghĩa của `F4.sq` cần một chứng minh, còn `fun x : ℝ => x ^ 2` thì không?
3. Phát biểu nào đúng: `Function.Injective (fun x : ℝ => x ^ 2)` hay `Set.InjOn (fun x : ℝ => x ^ 2) {x | 0 ≤ x}`?
:::
