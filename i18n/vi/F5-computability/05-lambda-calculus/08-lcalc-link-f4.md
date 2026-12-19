---
title: "Liên kết: hạng thức có kiểu trong Lean"
source: content/F5-computability/05-lambda-calculus/08-lcalc-link-f4.md
source_hash: "e5922b97"
translator: agent
reviewed_by: ""
---

## λ-hạng thức có kiểu {#sec:lcalc-typed-link link=F4}

Mục này nối chương với các [[typed-term|hạng thức có kiểu]] của F4 (@def:typ-typed-term). Một hạng thức của Lean như `fun x => x + 1` là một [[lambda-abstraction|trừu tượng hóa lambda]], $\lambda x.\, x + 1$, và việc áp dụng nó cho `3` rồi tính toán là một bước β. Đẳng thức định nghĩa của Lean (@def:typ-definitional-equality) bao gồm phép chuyển đổi β, nên `rfl` chứng minh $(\lambda x.\, M) N = M[N/x]$.

Khác biệt nằm ở kiểu. Mỗi hạng thức Lean có một kiểu, và một hàm có một [[function-type|kiểu hàm]] $\alpha \to \beta$ cho biết nó nhận những đối số nào. Hạng thức $\lambda x.\, x x$ không có kiểu: nếu $x \colon \alpha$ thì $x x$ cũng cần $x \colon \alpha \to \beta$, mà không kiểu $\alpha$ nào bằng $\alpha \to \beta$. Các hạng thức có kiểu đơn giản luôn tới một dạng chuẩn, như F7 chứng minh, nên chúng không thể định nghĩa mọi hàm đệ quy bộ phận.

Số Church giữ được kiểu. Số $c_n$ nhận một hàm $f \colon \alpha \to \alpha$ và một điểm xuất phát $x \colon \alpha$, nên nó có kiểu $(\alpha \to \alpha) \to \alpha \to \alpha$, và các hạng thức của @eq:lcalc-arith cho $\mathsf{succ}$ và $\mathsf{add}$ đều có kiểu:

```lean
def Church (α : Type) := (α → α) → α → α

variable {α : Type}

def Church.add (m n : Church α) : Church α := fun f x => m f (n f x)

def two : Church α := fun f x => f (f x)
def three : Church α := fun f x => f (f (f x))
def five : Church α := fun f x => f (f (f (f (f x))))

example : Church.add (two : Church α) three = five := rfl
```

Hạt nhân rút gọn cả hai vế về $\lambda f x.\, f^5 x$. Lean có đệ quy từ các bộ đệ quy (recursor) và đệ quy có cơ sở tốt (well-founded), không phải từ điểm bất động, và giữ các chương trình được đánh dấu `partial` ở ngoài các chứng minh.

Các số Church với $\mathsf{mult}$, và một chứng minh rằng số Church của $m + n$ là tổng của các số Church của $m$ và $n$, là nội dung của @exr:lcalc-lean.
