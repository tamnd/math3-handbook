---
title: Hàm trong Lean
source: content/F1-proofs/05-functions/07-functions-in-lean.md
source_hash: "da68ac8e"
translator: agent
reviewed_by: ""
---

Mục này cho thấy trợ lý chứng minh Lean, cùng thư viện Mathlib của nó, viết các ý của chương này như thế nào. Bạn không cần chạy Lean để đọc mục này. Mỗi đoạn mã đều ngắn, và phần lời giải thích từng dòng. Chương 12 trở lại với Lean và viết những chứng minh dài hơn.

## Kiểu của hàm

Trong Lean, mỗi đối tượng có một kiểu, như ở @sec:russell-paradox. Các số tự nhiên tạo thành kiểu `ℕ`, và các số thực tạo thành kiểu `ℝ`. Với hai kiểu `α` và `β`, các hàm từ `α` tới `β` tạo thành một kiểu mới, viết là `α → β`. Vậy một hàm có một kiểu, giống như một số. Lean viết một quy tắc bằng từ `fun`, và áp dụng một hàm bằng cách viết đối số ngay sau nó, không có dấu ngoặc:

```lean
def double : ℕ → ℕ := fun n => 2 * n

#eval double 7          -- 14
#eval (fun n : ℕ => n ^ 2) 7   -- 49
```

Dòng đầu tiên định nghĩa một hàm `double` từ `ℕ` tới `ℕ`, là quy tắc $n \mapsto 2n$. Dòng `#eval double 7` yêu cầu Lean tính $\operatorname{double}(7)$. Phần chữ sau `--` là một chú thích cho người đọc.

Vì mọi hàm trong Lean đều có một kiểu `α → β`, mọi hàm đều có tập xác định và tập đích, đúng như @def:function đòi hỏi. Một hàm trong Lean là toàn phần: nó có giá trị tại mỗi phần tử của tập xác định. Chẳng hạn, Lean định nghĩa phép trừ trên `ℕ` sao cho kết quả không bao giờ ra khỏi `ℕ`, và `2 - 5` cho `0`. Đây không phải là phép trừ của các số nguyên, và @ex:fun-not-functions giải thích vì sao: trên $\mathbb{N}$, quy tắc $x \mapsto x - 5$ ở trường phổ thông không có giá trị nào trong $\mathbb{N}$ tại $x = 2$.

Phép hợp hàm là ký hiệu `∘`, với cùng thứ tự như trong @def:composition: `(g ∘ f) x` là `g (f x)`. Hàm đồng nhất là `id`.

## Đơn ánh và toàn ánh trong Mathlib

Mathlib định nghĩa các tính chất của @sec:injective-surjective gần như từng chữ. Ở dạng rút gọn, các định nghĩa như sau:

```lean
def Function.Injective (f : α → β) : Prop :=
  ∀ a₁ a₂, f a₁ = f a₂ → a₁ = a₂

def Function.Surjective (f : α → β) : Prop :=
  ∀ b, ∃ a, f a = b

def Function.Bijective (f : α → β) : Prop :=
  Function.Injective f ∧ Function.Surjective f
```

Kiểu `Prop` là kiểu của các phát biểu. Vậy `Function.Injective f` là một phát biểu về `f`, và một chứng minh của nó là một chứng minh của phát biểu “với mọi `a₁` và `a₂`, nếu `f a₁ = f a₂` thì `a₁ = a₂`”. Các ký hiệu `∀`, `∃`, `→` và `∧` là “với mọi”, “tồn tại”, “kéo theo” và “và” của Chương 1 và Chương 2.

Đây là một chứng minh rằng hàm `double` là đơn ánh:

```lean
example : Function.Injective double := by
  intro a b h
  have h2 : 2 * a = 2 * b := h
  omega
```

Từ `by` mở đầu một chứng minh bằng các tactic. Mỗi tactic là một bước, và Lean cho bạn xem mục tiêu trước và sau mỗi bước. Tactic `intro a b h` là dòng đầu tiên của mọi chứng minh tính đơn ánh ở @sec:injective-surjective: “cho $a$ và $b$ là các số tự nhiên với $\operatorname{double}(a) = \operatorname{double}(b)$”. Giả thiết `h` nói rằng `double a = double b`. Dòng `have` viết lại giả thiết đó thành `2 * a = 2 * b`, đúng với nghĩa của `double`. Sau đó tactic `omega` kết thúc chứng minh. Đây là một thủ tục quyết định cho các phương trình và bất phương trình tuyến tính trên các số nguyên và số tự nhiên, và nó nhận ra rằng $2a = 2b$ buộc $a = b$.

## Hợp của các đơn ánh

Bây giờ ta chứng minh @prop:comp-injective trong Lean. Phát biểu áp dụng cho ba kiểu bất kỳ `α`, `β`, `γ` và hai hàm bất kỳ `f : α → β` và `g : β → γ`:

```lean
example {α β γ : Type} (f : α → β) (g : β → γ)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    Function.Injective (g ∘ f) := by
  intro a b h      -- h : (g ∘ f) a = (g ∘ f) b
  apply hf         -- goal: f a = f b
  apply hg         -- goal: g (f a) = g (f b)
  exact h
```

Hãy so sánh từng dòng với chứng minh của @prop:comp-injective.

- `intro a b h` nói: cho $a, b \in A$ với $(g \circ f)(a) = (g \circ f)(b)$.
- Lúc này mục tiêu là `a = b`. Giả thiết `hf` nói rằng `f a = f b` kéo theo `a = b`. Tactic `apply hf` dùng nó theo chiều ngược: để chứng minh `a = b`, chỉ cần chứng minh `f a = f b`.
- Tương tự, `apply hg` đưa mục tiêu `f a = f b` về `g (f a) = g (f b)`.
- Mục tiêu này chính là giả thiết `h`, vì theo định nghĩa của `∘`, `(g ∘ f) a` là `g (f a)`. Tactic `exact h` khép lại chứng minh.

Chứng minh trong sách đi tới, từ $g(f(a)) = g(f(b))$ tới $f(a) = f(b)$ rồi tới $a = b$. Chứng minh Lean đi lùi, từ mục tiêu $a = b$ về giả thiết. Cả hai hướng đều đúng, và người dùng Lean thường làm việc theo hướng lùi với `apply`. Mathlib có kết quả này với tên `Function.Injective.comp`, nên trong thực tế chứng minh chỉ là một dòng, `hg.comp hf`. Mathlib cũng có `Function.Surjective.comp` cho @prop:comp-surjective, và @exr:fun-lean-surjective-comp yêu cầu bạn viết chứng minh của nó.

## Ảnh, nghịch ảnh và hàm ngược

Với một tập `S : Set α`, Mathlib viết ảnh là `f '' S` và nghịch ảnh của `T : Set β` là `f ⁻¹' T`. Các dấu nháy giữ cho những ký hiệu này khác với phép áp dụng `f x` của một hàm cho một phần tử. Quy tắc “$a \in f^{-1}(T)$ nghĩa là $f(a) \in T$” đúng theo định nghĩa, và Mathlib gọi nó là `Set.mem_preimage`.

Một nghịch đảo trái là phát biểu `Function.LeftInverse g f`, nói rằng `∀ x, g (f x) = x`. Phần đầu của @prop:left-inverse-injective là bổ đề `Function.LeftInverse.injective`. @thm:bijective-iff-inverse là `Function.bijective_iff_has_inverse`. Mathlib cũng dựng một nghịch đảo trái của một đơn ánh, như ở @sec:inverse-functions. Cách dựng đó là `Function.invFun`, và nó dùng tiên đề chọn để chọn các phần tử.

::: check chk:fun-lean
1. Hàm `fun n : ℕ => n + 1` có kiểu gì? `#eval (fun n : ℕ => n + 1) 4` in ra gì?
2. Viết phát biểu “hàm $n \mapsto n + 1$ từ $\mathbb{N}$ tới $\mathbb{N}$ là đơn ánh” trong Lean, dùng `Function.Injective`.
3. Trong chứng minh về hợp của các đơn ánh, nếu bắt đầu từ mục tiêu `a = b`, thì sau `apply hf` mục tiêu là gì?
:::
