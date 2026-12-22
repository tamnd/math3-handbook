---
title: "Các hệ thứ bậc"
source: content/F7-type-theory/10-universes/02-univ-hierarchy.md
source_hash: "00b3835d"
translator: agent
reviewed_by: ""
---

Một tháp các vũ trụ có thể được dựng theo hai cách, và mỗi cách có thể cho hoặc không cho một kiểu tự leo lên tháp. Mục này trình bày các lựa chọn của Coq, Agda và Lean, và cho thấy Lean đưa một kiểu lên một cấp như thế nào mà không cần tính tích lũy.

## Vũ trụ dưới dạng kiểu và dưới dạng mã

Trong một vũ trụ *kiểu Russell*, các hạng thức của một vũ trụ là các kiểu. Từ $A : \mathrm{Type}$ ta có thể viết ngay $x : A$, và quy tắc cho kiểu Π đọc như sau: nếu $A : \mathrm{Type}$ và $B : \mathrm{Type}$ dưới giả thiết $x : A$, thì $\Pi x{:}A.\,B : \mathrm{Type}$. Các loại của một hệ kiểu thuần là các vũ trụ thuộc dạng này, và các vũ trụ của Lean cũng vậy.

Trong một vũ trụ *kiểu Tarski*, các hạng thức của một vũ trụ $V$ là các mã, và một họ $\mathrm{El} : V \to \mathrm{Type}$ biến mỗi mã thành kiểu mà nó gọi tên. Vũ trụ có một mã $\hat{\mathbb{N}}$ với $\mathrm{El}\,\hat{\mathbb{N}} = \mathbb{N}$, và một mã $\hat{\Pi}\,a\,b$ cho mỗi $a : V$ và $b : \mathrm{El}\,a \to V$, với
$$ \mathrm{El}\,(\hat{\Pi}\,a\,b) = \Pi x{:}\mathrm{El}\,a.\,\mathrm{El}\,(b\,x). $$
Martin-Löf phát biểu các vũ trụ sau này của ông theo phong cách này. Một vũ trụ kiểu Tarski là một kiểu quy nạp gồm các mã cùng một họ đệ quy $\mathrm{El}$, nên nó có thể được dựng bên trong một lý thuyết kiểu mà không cần loại mới nào. @sec:univ-girard-paradox dùng phong cách này để phát biểu nghịch lý Girard bên trong Lean: một kiểu $V$ có một mã cho mỗi kiểu của `Type` sẽ cho ra `False`.

## Các vũ trụ tích lũy

::: definition def:univ-cumulative (Vũ trụ tích lũy)
Một tháp các vũ trụ $U_0 : U_1 : U_2 : \cdots$ là một hệ thứ bậc **vũ trụ tích lũy** nếu mỗi kiểu của một vũ trụ cũng là một kiểu của mọi vũ trụ ở trên nó: từ $\Gamma \vdash A : U_i$ và $i \le j$ ta có thể kết luận $\Gamma \vdash A : U_j$.
:::

::: lean def:univ-cumulative
:::

Với tính tích lũy, một hạng thức có thể có nhiều kiểu, mỗi kiểu trong một vũ trụ kể từ một cấp nào đó trở lên. Coq có các vũ trụ tích lũy: một kiểu của `Type@{i}` là một kiểu của `Type@{j}` với $i \le j$, và quy tắc chuyển đổi trở thành một quy tắc kiểu con. Lean không có tính tích lũy, và Agda mặc định cũng không. Trong Lean mỗi hạng thức có một kiểu duy nhất sai khác một đẳng thức định nghĩa, nên `ℕ : Type` chứ không phải `ℕ : Type 1`.

Một tháp không có tính tích lũy cần một cách để đưa một kiểu lên. Agda có một kiểu bản ghi `Lift` trong thư viện chuẩn của nó, còn Lean có `ULift` cho các kiểu và `PLift` cho các mệnh đề. @fig:univ-cumulative đặt hai tháp cạnh nhau.

::: figure fig:univ-cumulative {fig=f7-univ-cumulative width=1.0}
Hai tháp vũ trụ. Bên trái là một tháp tích lũy: mỗi vũ trụ chứa vũ trụ ở dưới nó, nên `ℕ`, chỉ vẽ một lần trong vũ trụ nhỏ nhất, cũng nằm trong `Type 1` và trong `Type 2`. Bên phải là tháp của Lean: mỗi kiểu có một vũ trụ, và `ULift.{1} ℕ` là một kiểu mới trong `Type 1`, nối với `ℕ` bởi `ULift.up` và `ULift.down`.
:::

## Phép nâng trong Lean

`ULift` là một cấu trúc có một trường. Khai báo của nó trong thư viện lõi như sau, ở đây dưới tên `MyULift`:

```lean
structure MyULift.{r, s} (α : Type s) : Type (max s r) where
  up ::
  down : α
```

nên `ULift.{r} α` chứa một hạng thức của `α`, và vũ trụ của nó là cái lớn hơn giữa vũ trụ của `α` và cấp `r`. `PLift` làm điều tương tự cho mọi loại, với `PLift : Sort u → Type u`, nên nó biến một mệnh đề thành một kiểu của `Type`.

::: proposition prop:univ-ulift (Nâng một kiểu)
Cho `α : Type u` và cho `v` là một cấp. Khi đó `ULift.{v} α : Type (max u v)`, và các ánh xạ `ULift.up` và `ULift.down` là nghịch đảo của nhau sai khác một đẳng thức định nghĩa: `(ULift.up a).down ≡ a` với mỗi `a : α`, và `ULift.up x.down ≡ x` với mỗi `x : ULift.{v} α`. Điều tương tự đúng cho `PLift` với `α : Sort u` và kết quả nằm trong `Type u`.
:::

::: proof
Một cấu trúc có thể được khai báo trong mọi vũ trụ chặn trên vũ trụ của mỗi trường. Trường `down : α` nằm trong `Type u`, và $u \le \max\,u\,v$, nên vũ trụ được khai báo `Type (max u v)` là hợp lệ. Phép chiếu `down` là hàm đệ quy nguyên thủy tại động cơ `fun _ => α` với trường hợp `fun a => a`. Quy tắc ι của nó (@def:indt-recursor) cho `(ULift.up a).down ≡ a`. Với phương trình thứ hai, Lean có quy tắc η cho cấu trúc: một hạng thức `x` thuộc một kiểu cấu trúc bằng nhau theo định nghĩa với hàm tạo áp dụng lên các phép chiếu của nó, tức là `ULift.up x.down`. Chứng minh cho `PLift` cũng vậy, với `PLift.up` và `PLift.down`.
:::

::: lean prop:univ-ulift
:::

Mathlib phát biểu mệnh đề này dưới dạng các tương đương `Equiv.ulift` và `Equiv.plift`. Lean yêu cầu người dùng chèn `ULift.up` và `ULift.down` ở những chỗ mà một hệ tích lũy không chèn gì cả. Đổi lại, kiểu của mỗi hạng thức là duy nhất, và phép kiểm tra chuyển đổi không cần kiểu con.

::: check chk:univ-hierarchy
1. Vũ trụ của `ULift.{3} Bool` là gì?
2. `PLift (1 = 1)` là một mệnh đề hay một kiểu trong `Type`?
:::
