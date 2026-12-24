---
title: Thêm các định lý đẳng cấu
source: content/A2-advanced-linear-algebra/02-quotients/04-quo-more-isomorphisms.md
source_hash: "3ad30608"
translator: agent
reviewed_by: ""
---

Hai đẳng cấu nữa được suy ra từ đẳng cấu thứ nhất. Chúng so sánh các không gian thương của tổng và các không gian thương của không gian thương. Cả hai đều có được bằng cách tìm một ánh xạ có hạt nhân và ảnh phù hợp.

## Định lý đẳng cấu thứ hai

::: theorem thm:quo-second-isomorphism (Định lý đẳng cấu thứ hai)
Cho $U$ và $W$ là các không gian con của $V$. Khi đó $u + (U \cap W) \mapsto u + W$ là một đẳng cấu
$$ U / (U \cap W) \cong (U + W) / W . $$ {#eq:quo-second-iso}
:::

::: proof
Cho $T \colon U \to (U + W)/W$ biến $u$ thành $u + W$. Nó là tuyến tính, vì nó là ánh xạ thương của $U + W$ thu hẹp lên $U$. Nó là toàn ánh: một lớp kề $(u + w) + W$ bằng $u + W$, vì $w$ thuộc $W$. Hạt nhân của nó là tập các $u$ thuộc $U$ với $u \in W$, tức là $U \cap W$. Bây giờ áp dụng @thm:quo-first-isomorphism.
:::

::: lean thm:quo-second-isomorphism
:::

Định lý nói rằng thêm $U$ vào $W$ thì thêm được đúng bằng phần mà $U$ có bên ngoài $W$. Trong trường hợp hữu hạn chiều, @thm:quo-dimension biến @eq:quo-second-iso thành
$$ \dim U - \dim (U \cap W) = \dim (U + W) - \dim W , $$
đó là công thức số chiều cho tổng của A1 (@thm:dimension-of-sum). @fig:quo-diamond vẽ bốn không gian cùng hai không gian thương mà định lý cho tương ứng với nhau.

::: figure fig:quo-diamond {fig=a2-quo-diamond width=0.8}
Bốn không gian con của định lý đẳng cấu thứ hai, mỗi cạnh đi lên một không gian lớn hơn. Hai cạnh ở màu thứ nhất mang các không gian thương đẳng cấu, $U/(U \cap W) \cong (U + W)/W$. Đổi chỗ $U$ và $W$ cho điều tương tự với hai cạnh còn lại.
:::

::: example ex:quo-two-planes (Hai mặt phẳng trong không gian)
Cho $U$ và $W$ là hai mặt phẳng khác nhau qua 0 trong $\mathbb{R}^3$. Chúng cắt nhau theo một đường thẳng $L = U \cap W$, và $U + W = \mathbb{R}^3$. Định lý nói rằng $U/L \cong \mathbb{R}^3/W$. Cả hai vế đều là đường thẳng: các lớp kề của $L$ trong $U$ là các đường thẳng của $U$ song song với $L$, và các lớp kề của $W$ là các mặt phẳng song song với $W$. Mỗi đường thẳng của $U$ song song với $L$ nằm trong đúng một mặt phẳng song song với $W$.
:::

## Định lý đẳng cấu thứ ba

::: theorem thm:quo-third-isomorphism (Định lý đẳng cấu thứ ba)
Cho $U \subseteq W$ là các không gian con của $V$. Khi đó $W/U$ là một không gian con của $V/U$, và $(v + U) + W/U \mapsto v + W$ là một đẳng cấu
$$ (V/U) / (W/U) \cong V/W . $$ {#eq:quo-third-iso}
:::

::: proof
Tập $W/U$ gồm các lớp kề $w + U$ với $w$ thuộc $W$ đóng với các phép toán của $V/U$, nên nó là một không gian con. Cho $T \colon V/U \to V/W$ biến $v + U$ thành $v + W$. Nó được xác định tốt theo @thm:quo-universal, áp dụng cho ánh xạ thương $V \to V/W$, ánh xạ này bằng không trên $U$ vì $U \subseteq W$. Nó là toàn ánh. Hạt nhân của nó là tập các $v + U$ với $v$ thuộc $W$, tức là $W/U$. Bây giờ áp dụng @thm:quo-first-isomorphism.
:::

::: lean thm:quo-third-isomorphism
:::

Nói bằng lời: lấy thương theo $U$ rồi theo ảnh của $W$ cũng giống như lấy thương theo $W$ ngay một lần. @fig:quo-third-isomorphism minh họa ba ánh xạ.

::: figure fig:quo-third-isomorphism {fig=a2-quo-third-isomorphism width=0.8}
Định lý đẳng cấu thứ ba. Hai ánh xạ thương từ $V$ và ánh xạ $V/U \to V/W$ có hạt nhân $W/U$ tạo thành một tam giác giao hoán: đi xuống theo cạnh phải sau $q_U$ cũng giống như $q_W$.
:::

## Các không gian con của một không gian thương

Chứng minh của @thm:quo-third-isomorphism đã dùng điều sau: mỗi không gian con $W$ nằm giữa $U$ và $V$ cho không gian con $W/U$ của $V/U$. Mọi không gian con của $V/U$ đều có dạng này.

::: theorem thm:quo-correspondence (Các không gian con của một không gian thương)
Cho $U$ là một không gian con của $V$, với ánh xạ thương $q \colon V \to V/U$. Các ánh xạ $W \mapsto W/U = q(W)$ và $S \mapsto q^{-1}(S)$ là các song ánh ngược nhau giữa các không gian con $W$ của $V$ chứa $U$ và các không gian con $S$ của $V/U$. Chúng bảo toàn quan hệ bao hàm.
:::

::: proof
Nghịch ảnh $q^{-1}(S)$ là một không gian con, vì $q$ là tuyến tính. Nó chứa $U = q^{-1}(0)$. Vì $q$ là toàn ánh, $q(q^{-1}(S)) = S$. Nếu $W$ chứa $U$, thì $q^{-1}(q(W))$ là tập các $v$ với $v + U = w + U$ với một $w$ nào đó thuộc $W$, tức là $v \in w + U \subseteq W$. Vậy $q^{-1}(q(W)) = W$. Cả hai ánh xạ đều bảo toàn quan hệ bao hàm, như ảnh và nghịch ảnh luôn làm.
:::

::: lean thm:quo-correspondence
:::

Vậy các không gian con của $V/U$ là một bản sao của phần các không gian con của $V$ nằm phía trên $U$. Ví dụ, với một đường thẳng $L$, các đường thẳng của $\mathbb{R}^3/L$ tương ứng với các mặt phẳng của $\mathbb{R}^3$ chứa $L$.

::: check chk:quo-more-isomorphisms
1. Trong $\mathbb{R}^4$ cho $U$ sinh bởi $e_1, e_2$ và $W$ sinh bởi $e_2, e_3$. Tìm số chiều của cả hai vế của @eq:quo-second-iso.
2. Những không gian con nào của $\mathbb{R}^3$ tương ứng với các không gian con của $\mathbb{R}^3/W$ khi $W$ là một mặt phẳng?
:::
