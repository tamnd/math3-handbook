---
title: Đệ quy trong Lean
source: content/F3-set-theory/04-transfinite-recursion/07-tfr-lean.md
source_hash: "5350aa36"
translator: agent
reviewed_by: ""
---

Mục này trình bày quy nạp, đệ quy và điểm bất động trong Lean và Mathlib. Như trước, bạn có thể đọc nó mà không chạy Lean, và văn bản giải thích từng dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Quy nạp

Mathlib phát biểu rằng một quan hệ `r : α → α → Prop` trên một kiểu `α` là bị chặn dưới tốt dưới dạng `WellFounded r`. Định nghĩa nói rằng mỗi phần tử là khả tiếp cận: bạn không thể đi xuống từ nó mãi mãi. Mathlib chứng minh rằng điều này giống với @def:tfr-well-founded, một phần tử tối tiểu trong mỗi tập khác rỗng.

```lean
example {α : Type} (r : α → α → Prop) (hr : WellFounded r) (P : α → Prop)
    (h : ∀ x, (∀ y, r y x → P y) → P x) (a : α) : P a :=
  hr.induction a h

example (P : Ordinal → Prop) (h : ∀ o, (∀ o' < o, P o') → P o) (o : Ordinal) : P o :=
  WellFoundedLT.induction o h

example : WellFounded (fun x y : ZFSet => x ∈ y) :=
  ZFSet.mem_wf
```

Ví dụ thứ nhất là @prop:tfr-well-founded-induction, với một tính chất `P` thay cho tập $X$. Giả thiết `h` nói: nếu `P` đúng tại mỗi phần tử `y` đứng trước `x`, thì nó đúng tại `x`. Ví dụ thứ hai là phần 2 của @thm:tfr-induction cho các số thứ tự của Mathlib. Cái tên nói rằng `<` trên `Ordinal` là bị chặn dưới tốt, và `WellFoundedLT.induction` là quy nạp trên nó. Ví dụ thứ ba là phần 1 của @prop:tfr-epsilon-well-founded: quan hệ thuộc trên các tập của mô hình ZFC trong Mathlib là bị chặn dưới tốt.

## Đệ quy

Định lý đệ quy là `WellFounded.fix`. Nó nhận quy tắc `G`, cho giá trị tại `x` từ `x` và các giá trị tại các phần tử đứng trước `x`, và nó trả về hàm $F$ của @thm:tfr-recursion-wf.

```lean
example {α β : Type} (r : α → α → Prop) (hr : WellFounded r)
    (G : ∀ x, (∀ y, r y x → β) → β) (x : α) :
    WellFounded.fix (C := fun _ => β) hr G x
      = G x (fun y _ => WellFounded.fix (C := fun _ => β) hr G y) :=
  WellFounded.fix_eq hr G x
```

Bổ đề `WellFounded.fix_eq` là phương trình của định lý: giá trị tại `x` là `G` áp dụng lên `x` và lên hàm gửi mỗi phần tử đứng trước `y` tới giá trị của nó. Các giá trị nằm trong một kiểu `β`. Đối số thứ hai của `G` nhận một chứng minh rằng `y` đứng trước `x`, nên nó là thu hẹp $F \restriction \operatorname{pred}_R(x)$. Đối số `(C := fun _ => β)` nói rằng kiểu của các giá trị không phụ thuộc vào `x`.

## Ba trường hợp

Với các số thứ tự, Mathlib cho phép đệ quy với ba trường hợp của @prop:tfr-three-cases dưới tên `Ordinal.limitRecOn`. Đoạn mã định nghĩa các lần lặp của @ex:tfr-iterates bằng nó, và kiểm tra ba quy tắc.

```lean
noncomputable def iter (f : Ordinal → Ordinal) (a o : Ordinal) : Ordinal :=
  Ordinal.limitRecOn o a (fun _ b => f b) (fun o _ g => ⨆ x : Set.Iio o, g x.1 x.2)

example (f : Ordinal → Ordinal) (a : Ordinal) : iter f a 0 = a :=
  Ordinal.limitRecOn_zero ..

example (f : Ordinal → Ordinal) (a o : Ordinal) : iter f a (o + 1) = f (iter f a o) :=
  Ordinal.limitRecOn_add_one ..

example (f : Ordinal → Ordinal) (a o : Ordinal) (h : Order.IsSuccLimit o) :
    iter f a o = ⨆ x : Set.Iio o, iter f a x.1 :=
  Ordinal.limitRecOn_limit _ _ _ _ h
```

Định nghĩa `iter f a o` là $F(o)$ với $F(0) = a$, $F(\beta + 1) = f(F(\beta))$ và cận trên nhỏ nhất tại các giới hạn. Ba đối số của nó sau `o` là ba trường hợp. Giá trị tại `0` là `a`. Quy tắc cho số thứ tự kế tiếp đưa giá trị trước đó `b` tới `f b`. Quy tắc cho một giới hạn `o` nhận hàm `g`, cho giá trị tại mỗi số thứ tự dưới `o`. Nó trả về cận trên nhỏ nhất `⨆` của các giá trị này trên tập `Set.Iio o` các số thứ tự dưới `o`. Từ `noncomputable` nói rằng Lean không thể chạy định nghĩa này như một chương trình, vì các số thứ tự không là các đối tượng hữu hạn. Ba ví dụ phát biểu ba quy tắc của @prop:tfr-three-cases, và `Order.IsSuccLimit o` nói rằng `o` là một giới hạn.

## Hàm chuẩn tắc và điểm bất động

```lean
example (a : Ordinal) : Order.IsNormal (a + ·) :=
  Ordinal.isNormal_add_right a

example (f : Ordinal → Ordinal) (hf : Order.IsNormal f) (a : Ordinal) :
    f (Ordinal.nfp f a) = Ordinal.nfp f a :=
  Ordinal.nfp_fp hf a

example (f : Ordinal → Ordinal) (a : Ordinal) (n : ℕ) : f^[n] a ≤ Ordinal.nfp f a :=
  Ordinal.iterate_le_nfp f a n

example : Ordinal.nfp (Ordinal.omega0 + ·) 0 = Ordinal.omega0 * Ordinal.omega0 :=
  Ordinal.nfp_add_zero Ordinal.omega0

example (f : Ordinal → Ordinal) (hf : Order.IsNormal f) (a : Ordinal) : a ≤ f a :=
  hf.strictMono.le_apply
```

`Order.IsNormal f` là @def:tfr-normal, và ví dụ thứ nhất là phần 1 của @ex:tfr-normal-examples. `Ordinal.nfp f a` của Mathlib, điểm bất động tiếp theo, là $\sup_n f^n(a)$, viết với `f^[n] a` cho $f^n(a)$. Ví dụ thứ hai và thứ ba là phần 1 của @thm:tfr-fixed-point: nó là một điểm bất động, và nó nằm trên mỗi lần lặp. Ví dụ thứ tư là @sec:tfr-normal: điểm bất động đầu tiên của $\alpha \mapsto \omega + \alpha$ là $\omega \cdot \omega = \omega^2$, trong đó `Ordinal.omega0` là $\omega$. Ví dụ cuối là @ex:tfr-increasing cho một hàm chuẩn tắc.

## Không có phép co Mostowski

Mathlib không có phép co Mostowski, và ta không đưa đoạn mã nào cho @thm:tfr-mostowski. Cái nó có là trường hợp của một thứ tự tốt trong @ex:tfr-collapse-well-order: `Ordinal.type` gửi một thứ tự tốt tới số thứ tự của nó. `Ordinal.typein` gửi một điểm tới số thứ tự của đoạn dưới nó, như trong @sec:wo-lean. Với quan hệ thuộc, `ZFSet.mem_wf` và phép đệ quy `WellFounded.fix` cho mọi phần mà chứng minh dùng đến.

::: check chk:tfr-lean
1. Trong đoạn mã cho `WellFounded.fix`, kiểu của đối số thứ hai của `G` là gì, và nó đại diện cho tập nào của chương?
2. Trường hợp nào trong ba trường hợp của `iter` dùng cận trên nhỏ nhất, và trên tập nào?
3. `f^[n] a` có nghĩa là gì? `Ordinal.nfp f a` là gì khi `f a = a`?
:::
