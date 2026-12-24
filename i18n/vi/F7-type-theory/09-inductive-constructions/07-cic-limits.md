---
title: "Những gì các quy tắc không quyết định"
source: content/F7-type-theory/09-inductive-constructions/07-cic-limits.md
source_hash: "85decb00"
translator: agent
reviewed_by: ""
---

@thm:cic-decidable cần tính chuẩn hóa và tính hợp lưu. Mục này chỉ ra ba chỗ mà chúng tốn quá nhiều hoặc thất bại: thời gian của một phép kiểm tra chuyển đổi, tính bắc cầu của đẳng thức định nghĩa trong Lean, và tính chuẩn hóa trong Lean.

Thứ nhất, thời gian. Một phép kiểm tra chuyển đổi thực hiện tính toán, nên nó có thể tốn thời gian ngang với phép tính đó. Hệ T định nghĩa các hàm mà số học Peano chứng minh là toàn phần (@thm:indt-system-t-pa), trong đó có hàm Ackermann, và một chứng minh bằng `rfl` của $f\,k = m$ với một hàm $f$ như vậy phải tính $f\,k$. Nhân của Lean tính `Nat.add`, `Nat.mul` và vài hàm khác trên các chữ số ở dạng nhị phân, điều này xóa bỏ chi phí cho các chữ số nhưng không xóa bỏ nó trong trường hợp tổng quát.

Thứ hai, tính bắc cầu. Lean làm cho hai chứng minh của một mệnh đề bằng nhau theo định nghĩa, và cho phép mệnh đề `Acc r x` của @prop:indt-acc khử vào mọi loại. Gộp lại, hai điều này làm cho đẳng thức định nghĩa của Lean không có tính bắc cầu, trong khi $\equiv$ của @def:cic-judgement là một quan hệ tương đẳng và do đó có tính bắc cầu. Lấy $F : (x : \alpha) \to ((y : \alpha) \to r\,y\,x \to \mathrm{Acc}\,r\,y) \to ((y : \alpha) \to r\,y\,x \to \mathrm{Nat}) \to \mathrm{Nat}$, một điểm $x$ và một biến $h : \mathrm{Acc}\,r\,x$, và đặt $f\,F\,x\,p$ là $\mathrm{Acc.rec}\,F\,p$ với động cơ $\lambda \_\,\_.\,\mathrm{Nat}$. Đặt
$$ a = f\,F\,x\,h, \qquad b = f\,F\,x\,(\mathrm{Acc.intro}\,x\,h'), \qquad c = F\,x\,h'\,(\lambda y\,q.\,f\,F\,y\,(h'\,y\,q)), $$
trong đó $h' = \lambda y\,q.\,\mathrm{Acc.inv}\,h\,q$ cho các chứng minh tính khả truy của các điểm nằm dưới $x$.

::: proposition prop:cic-transitivity (Đẳng thức định nghĩa trong Lean không có tính bắc cầu, theo Carneiro) {lean="none: phát biểu nói về các phép kiểm tra mà Lean chấp nhận, điều mà một phát biểu trong Lean không diễn đạt được"}
Trong lý thuyết của Lean, $a \equiv b$ nhờ tính không phân biệt chứng minh và $b \equiv c$ nhờ một bước δ và một bước ι, nhưng Lean không chấp nhận $a \equiv c$. Đẳng thức định nghĩa có tính không phân biệt chứng minh, một quy tắc nằm ngoài @def:cic-judgement, là không quyết định được theo cách Lean định nghĩa nó [@carneiro2019].
:::

Lean 4.36.0 cho thấy phần thứ nhất. Với `f` như trên, `f F x h = f F x (Acc.intro x fun _ hy => Acc.inv h hy)` được `rfl` chấp nhận, và phương trình giữa `b` và `c` cũng vậy. Với `f F x h = c`, câu trả lời là

```text
error: Not a definitional equality: the left-hand side
  f F x h
is not definitionally equal to the right-hand side
  F x ⋯ fun y hy => f F y ⋯
```

và `Eq.trans` của hai chứng minh chứng minh được phương trình này, như một định lý chứ không phải theo định nghĩa. Phép kiểm tra so sánh $a$ với $b$ theo các đối số của chúng, vì cả hai đều là phép áp dụng của `f`, và $h$ cùng $\mathrm{Acc.intro}\,x\,h'$ là các chứng minh của một mệnh đề. Để so sánh $a$ với $c$, nó phải rút gọn $a$, và hàm đệ quy nguyên thủy trong đó bị kẹt ở biến $h$. Một nhân biến $h$ thành $\mathrm{Acc.intro}\,x\,h'$ để thực hiện bước đó sẽ làm điều tương tự với $h'\,y\,q$, và với các chứng minh bên trong nó, không bao giờ kết thúc. @fig:cic-transitivity vẽ ba hạng thức này. Carneiro chứng minh tính không quyết định được cho Lean 3 [@carneiro2019], và Lean 4 giữ lại hai quy tắc của ví dụ này.

::: figure fig:cic-transitivity {fig=f7-cic-transitivity width=1.0}
Ba hạng thức mà ở đó đẳng thức định nghĩa của Lean không có tính bắc cầu. Hạng thức $a$ và hạng thức $b$ bằng nhau nhờ tính không phân biệt chứng minh, vì $h$ và $\mathrm{Acc.intro}\,x\,h'$ chứng minh cùng một mệnh đề. Hạng thức $b$ và hạng thức $c$ bằng nhau nhờ một bước δ và một bước ι. Lean từ chối $a \equiv c$, vì hàm đệ quy nguyên thủy trong $a$ bị kẹt ở biến $h$.
:::

Thứ ba, tính chuẩn hóa. Trong @thm:cic-sn loại $*$ không có tính không phân biệt chứng minh theo định nghĩa. Lean thì có, và nó có một đẳng thức trong `Prop` mà hàm đệ quy nguyên thủy của nó tính trên mọi chứng minh $h : a = b$ ngay khi $a \equiv b$.

::: proposition prop:cic-abel-coquand (Sự thất bại của tính chuẩn hóa, theo Abel và Coquand) {lean="none: hạng thức không có dạng chuẩn cần một phép tính có Prop phi vị từ và một đẳng thức không phân biệt chứng minh, mà Lean không định nghĩa"}
Trong một lý thuyết kiểu có một loại phi vị từ `Prop` gồm các mệnh đề và một đẳng thức không phân biệt chứng minh, như trong Lean, tồn tại một hạng thức có kiểu mà không có dạng chuẩn tắc [@abel2020].
:::

Hạng thức này phỏng theo hạng thức không có dạng chuẩn tắc của Girard cho Hệ F với một bộ quyết định đẳng thức của các kiểu. Vậy nhân của Lean không đầy đủ: có những phán đoán đúng mà trên đó phép kiểm tra chuyển đổi không kết thúc. Các hạng thức này không động đến tính nhất quán: Carneiro chứng minh Lean 3 nhất quán tương đối với lý thuyết tập hợp có các bản số không đạt tới được, bằng một mô hình [@carneiro2019]. Nhưng không có định lý nào nói rằng phép kiểm tra chuyển đổi trong Lean luôn dừng.
