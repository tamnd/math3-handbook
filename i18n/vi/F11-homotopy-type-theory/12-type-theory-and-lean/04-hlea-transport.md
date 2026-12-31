---
title: "Các tương đương trong Lean"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/04-hlea-transport.md
source_hash: "2a76ca4c"
translator: agent
reviewed_by: ""
---

Lean không có đường giữa các kiểu mang dữ liệu, và thay vào đó Mathlib dùng các tương đương. Với các kiểu `α` và `β`, cấu trúc `Equiv`, viết là `α ≃ β`, có bốn trường. Đó là một ánh xạ `toFun`, một ánh xạ `invFun`, và các chứng minh `left_inv` và `right_inv` rằng hai ánh xạ là nghịch đảo của nhau.

Trong cuốn sách này, một tương đương là một [[bi-invertible-map|ánh xạ khả nghịch hai phía]], tức là có một nghịch đảo trái và một nghịch đảo phải, chứ không phải một ánh xạ kèm theo một nghịch đảo hai phía. Với một ánh xạ giữa các tập hợp, cách chọn này không tạo ra khác biệt. Một nghịch đảo hai phía được xác định bởi ánh xạ, và hai phương trình là các mệnh đề, nên các dữ liệu `invFun`, `left_inv` và `right_inv` tạo thành một kiểu có nhiều nhất một phần tử. Với các kiểu nói chung, sự khác biệt là có thật. Theo @rem:uafe-qinv, các nghịch đảo hai phía của ánh xạ đồng nhất của $A$, cùng với các đồng luân của chúng, tạo thành một kiểu tương đương với $\prod_{x : A} (x = x)$. Kiểu này có thể có nhiều phần tử.

## Các cấu trúc dọc theo một tương đương

Trong @sec:uafe-structure, tính đơn trị biến $e : A \simeq B$ thành một đường, và phép vận chuyển dọc theo đường đó chuyển mỗi cấu trúc trên $A$ sang $B$. Trong Lean ta phải viết công thức của cấu trúc mới và chứng minh các luật của nó. Kết quả sau đây nói rằng với đại số, việc này luôn thực hiện được, và không có sự lựa chọn nào.

Cho $e : A \simeq B$. Một phép toán $k$ ngôi trên $B$ là một ánh xạ $\omega : B^k \to B$, và một hằng là một phép toán $0$ ngôi. Một phương trình là một cặp hạng thức dựng từ các biến và các phép toán, chẳng hạn $x \cdot x^{-1} = 1$. Phương trình đúng nếu hai vế của nó bằng nhau với mọi giá trị của các biến.

::: proposition prop:hlea-transport (Đại số đi dọc theo một tương đương) {lean="none: Mathlib has the cases of groups and rings as Equiv.group and Equiv.ring; no tie in math3-lean yet"}
Trong Lean cho $e : A \simeq B$ là một `Equiv`.

1. Với mỗi phép toán $k$ ngôi $\omega$ trên $B$, có đúng một phép toán $\omega_A$ trên $A$ với $e(\omega_A(x_1, \ldots, x_k)) = \omega(e(x_1), \ldots, e(x_k))$ với mọi $x_i : A$. Phép toán đó là
$$ \omega_A(x_1, \ldots, x_k) := e^{-1}\bigl(\omega(e(x_1), \ldots, e(x_k))\bigr) . $$
2. Cho một họ các phép toán trên $B$, và mang mỗi phép toán sang $A$ theo phần 1. Khi đó mỗi phương trình đúng trong $B$ cũng đúng trong $A$.
3. Với mỗi cấu trúc nhóm trên $B$, có đúng một cấu trúc nhóm trên $A$ mà với nó $e$ là một đẳng cấu. Điều tương tự đúng với các vành.
:::

::: proof
Phần 1. Áp dụng $e$ cho công thức. Vì $e(e^{-1}(y)) = y$, phép toán thỏa mãn điều kiện. Nếu $\omega'$ cũng thỏa mãn điều kiện, thì $e(\omega'(x_1, \ldots, x_k)) = e(\omega_A(x_1, \ldots, x_k))$. Áp dụng $e^{-1}$ cho cả hai vế, và dùng tính ngoại diên của hàm.

Phần 2. Cho $s$ là một hạng thức theo các biến $v_1, \ldots, v_m$. Viết $s_A$ và $s_B$ cho các giá trị của nó trong $A$ và trong $B$. Ta khẳng định rằng
$$ e\bigl(s_A(x_1, \ldots, x_m)\bigr) = s_B\bigl(e(x_1), \ldots, e(x_m)\bigr) . $$
Điều này được chứng minh bằng quy nạp theo $s$. Với một biến, cả hai vế đều là $e(x_i)$. Với một phép toán áp dụng cho các hạng thức nhỏ hơn, đó là phần 1 và giả thiết quy nạp cho các hạng thức này. Bây giờ cho phương trình của $s$ và $t$ đúng trong $B$. Khi đó vế phải của khẳng định cho $s$ và cho $t$ bằng nhau, nên $e(s_A(x)) = e(t_A(x))$ với mọi $x$. Áp dụng $e^{-1}$.

Phần 3. Một nhóm là một tập hợp với một phép nhân, một phần tử đơn vị và một ánh xạ nghịch đảo thỏa mãn các phương trình. Phần 1 cho ba phép toán và phần 2 cho các phương trình. Ánh xạ $e$ là một song ánh và tôn trọng các phép toán, nên nó là một đẳng cấu. Nếu $e$ là một đẳng cấu với một cấu trúc nhóm khác trên $A$, thì nó giữ phép nhân, và do đó theo các luật nhóm nó cũng giữ phần tử đơn vị và phép nghịch đảo. Vậy các phép toán của cấu trúc đó thỏa mãn điều kiện của phần 1, và chúng là các phép toán của phần 1. Một vành được mô tả bằng các phương trình theo cùng cách đó.
:::

Mathlib làm đúng như vậy. Định nghĩa `Equiv.group` nhận `e : α ≃ β` và một cấu trúc nhóm trên `β`, và nó trả về một cấu trúc nhóm trên `α`. Bổ đề `Equiv.mul_def` phát biểu công thức của phần 1 cho phép nhân:

$$ x \cdot y = e^{-1}\bigl(e(x) \cdot e(y)\bigr) . $$

Có thêm các định nghĩa thuộc loại này, mỗi định nghĩa cho một cấu trúc, trong đó có `Equiv.ring`. Mỗi định nghĩa liệt kê các phép toán, và một bổ đề như `Function.Injective.group` chứng minh lại các luật cho riêng cấu trúc đó. Phần 2 bao quát chúng trong một câu, nhưng nó là một định lý về các hạng thức, và Mathlib không tự áp dụng nó cho mỗi cấu trúc.

Hãy so sánh cái giá này với @prop:uafe-transport-structure. Ở đó một đường trong vũ trụ chuyển mọi cấu trúc, và cùng với nó chuyển mọi tính chất $Q$ của cấu trúc, dù $Q$ là gì. Ở đây phần 2 chỉ chuyển các phương trình. Tính chất $X = B$ của một kiểu $X$ không phải là một phương trình. Một quy tắc chuyển tính chất đó dọc theo $e$ sẽ biến mỗi `Equiv` thành một đẳng thức giữa các kiểu, và Lean không có quy tắc như vậy.

## Cái gì còn lại như một định lý về tập hợp

Một số kết quả của Chương 3 đến 7 có một cái bóng hữu ích trong Lean, và Mathlib có cái bóng đó dưới một tên khác. Ta đã mở từng tên trong Mathlib tại bản commit của @sec:hlea-classical.

| Trong cuốn sách này | Trong Lean | Tên |
| --- | --- | --- |
| các thớ co rút được cho một tương đương | một ánh xạ mà mỗi thớ của nó có đúng một phần tử thì có một nghịch đảo hai phía | `Function.bijective_iff_existsUnique`, `Function.bijective_iff_has_inverse` |
| $f \sim g$ cho $f = g$ | giống hệt | `funext` |
| phép chặt cụt mệnh đề $\lVert A \rVert_{-1}$ | một mệnh đề | `Nonempty A` |
| ảnh của một ánh xạ | kiểu con các giá trị | `Set.rangeFactorization` |
| các thương là hữu hiệu | $[a] = [b]$ cho $R(a, b)$ | `Quotient.exact` |

Bổ đề thứ hai của hàng đầu tiên dùng tiên đề `Classical.choice`, vì `∃!` che giấu phần tử.

Một kết quả thay đổi bản chất của nó. Phép chọn trong lý thuyết kiểu (@thm:mltt-choice-map) là một định lý ở đây, vì “với mỗi $x$ có $y$” cho ta một hàm. Trong Lean, phát biểu `∀ x, ∃ y, R x y` che giấu $y$, và việc chuyển sang một hàm là định lý `Classical.axiomOfChoice`. Định lý đó dựa trên tiên đề `Classical.choice`.

::: check chk:hlea-transport

1. Cho $e : A \simeq B$ và cho $1_B$ là phần tử đơn vị của một nhóm $B$. Phần tử đơn vị của nhóm trên $A$ là gì?
2. Cho $e : \mathbf{2} \simeq \mathbf{2}$ là phép đổi chỗ. Hãy mang $\mathrm{or}$ từ vế phải sang vế trái theo phần 1 của @prop:hlea-transport. Bạn được phép toán nào?
3. Vì sao phần 2 của mệnh đề không bao quát tiên đề “$0 \ne 1$” của một trường? Tiên đề này có còn đi dọc theo $e$ không?
:::
