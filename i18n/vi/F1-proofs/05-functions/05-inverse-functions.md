---
title: Hàm ngược
source: content/F1-proofs/05-functions/05-inverse-functions.md
source_hash: "edce2110"
translator: agent
reviewed_by: ""
---

Hàm $f(x) = 3x + 2$ nhân với 3 rồi cộng thêm 2. Để đảo ngược nó, bạn trừ đi 2 rồi chia cho 3. Hàm $g(y) = \tfrac{y - 2}{3}$ làm việc này là hàm ngược của $f$. Mục này hỏi những hàm nào có thể đảo ngược được, và câu trả lời là: đúng các song ánh.

## Hàm ngược của một hàm

::: definition def:inverse-function (Hàm ngược)
Cho $f \colon A \to B$. Một hàm $g \colon B \to A$ là một **hàm ngược** của $f$ nếu
$$ g \circ f = \operatorname{id}_A \qquad\text{và}\qquad f \circ g = \operatorname{id}_B , $$
tức là $g(f(a)) = a$ với mỗi $a \in A$ và $f(g(b)) = b$ với mỗi $b \in B$. Một hàm có hàm ngược được gọi là khả nghịch.
:::

::: lean def:inverse-function
:::

Cần cả hai đẳng thức. Đẳng thức thứ nhất nói rằng $g$ đảo ngược $f$. Đẳng thức thứ hai nói rằng $f$ đảo ngược $g$. Với $f(x) = 3x + 2$ và $g(y) = \tfrac{y - 2}{3}$, ta kiểm tra cả hai:
$$ g(f(x)) = \frac{(3x + 2) - 2}{3} = x, \qquad f(g(y)) = 3 \cdot \frac{y - 2}{3} + 2 = y . $$

Một hàm có nhiều nhất một hàm ngược. Giả sử $g$ và $h$ đều là hàm ngược của $f$. Khi đó, nhờ @prop:fun-comp-assoc,
$$ g = g \circ \operatorname{id}_B = g \circ (f \circ h) = (g \circ f) \circ h = \operatorname{id}_A \circ h = h . $$
Vậy ta có thể nói “hàm ngược” của $f$, và viết nó là $f^{-1}$. Hai hàm $f$ và $f^{-1}$ đảo ngược lẫn nhau, nên $f$ là hàm ngược của $f^{-1}$, và $(f^{-1})^{-1} = f$.

## Hàm ngược và song ánh

::: theorem thm:bijective-iff-inverse (Một hàm khả nghịch khi và chỉ khi nó là song ánh)
Một hàm $f \colon A \to B$ có hàm ngược khi và chỉ khi $f$ là song ánh.
:::

::: proof
Trước hết giả sử $f$ có hàm ngược $g$. Để chứng tỏ $f$ là đơn ánh, cho $f(a) = f(a')$. Áp dụng $g$ cho cả hai vế: $g(f(a)) = g(f(a'))$, nên $a = a'$. Để chứng tỏ $f$ là toàn ánh, lấy $b \in B$. Khi đó $a = g(b)$ là một phần tử của $A$ với $f(a) = f(g(b)) = b$. Vậy $f$ là song ánh.

Bây giờ giả sử $f$ là song ánh. Lấy $b \in B$. Vì $f$ là toàn ánh, có một $a \in A$ với $f(a) = b$. Vì $f$ là đơn ánh, chỉ có một $a$ như vậy: nếu $f(a) = b = f(a')$, thì $a = a'$. Vậy quy tắc đưa $b$ tới phần tử duy nhất $a \in A$ với $f(a) = b$ gán cho mỗi $b \in B$ đúng một phần tử của $A$. Nó xác định một hàm $g \colon B \to A$. Theo cách định nghĩa $g$, ta có $f(g(b)) = b$ với mỗi $b \in B$. Với mỗi $a \in A$, phần tử $g(f(a))$ là phần tử duy nhất được $f$ biến thành $f(a)$. Vì chính $a$ là một phần tử như vậy, $g(f(a)) = a$. Vậy $g$ là một hàm ngược của $f$.
:::

::: lean thm:bijective-iff-inverse
:::

Chứng minh cũng cho bạn biết cách tìm hàm ngược: giải $f(a) = b$ theo ẩn $a$. Khi phương trình có đúng một nghiệm với mỗi $b$, nghiệm đó là $f^{-1}(b)$. Điều này giải thích ký hiệu của @def:preimage. Khi $f$ là một song ánh, nghịch ảnh $f^{-1}(\{b\})$ là tập một phần tử $\{f^{-1}(b)\}$. Vậy hai nghĩa của $f^{-1}$ khớp với nhau.

::: example ex:fun-inverse-root (Căn bậc hai như một hàm ngược)
Hàm $h \colon [0, \infty) \to [0, \infty)$, $h(x) = x^2$, là song ánh theo @pit:fun-domain-codomain-matter. Hàm ngược của nó là $h^{-1}(y) = \sqrt{y}$. Thật vậy, $\sqrt{x^2} = x$ với $x \geq 0$ và $(\sqrt{y})^2 = y$ với $y \geq 0$. Trên toàn bộ $\mathbb{R}$, đẳng thức thứ nhất sai: $\sqrt{(-3)^2} = 3$.
:::

Nếu $f \colon \mathbb{R} \to \mathbb{R}$, hoặc một phần của nó, có hàm ngược, thì đồ thị của $f^{-1}$ là ảnh đối xứng của đồ thị của $f$ qua đường thẳng $y = x$. Một điểm $(a, b)$ nằm trên đồ thị của $f$ khi $b = f(a)$, tức là khi $a = f^{-1}(b)$, tức là khi $(b, a)$ nằm trên đồ thị của $f^{-1}$. Phép đối xứng qua $y = x$ đổi chỗ hai tọa độ. @fig:inverse-mirror vẽ điều này cho hàm bình phương và hàm căn bậc hai.

::: figure fig:inverse-mirror {fig=f1-inverse-mirror width=0.5}
Đồ thị của $y = x^2$ với $0 \leq x \leq 2$ và đồ thị của hàm ngược $y = \sqrt{x}$ của nó. Điểm $(1.5, 2.25)$ của đồ thị thứ nhất và điểm $(2.25, 1.5)$ của đồ thị thứ hai đối xứng với nhau qua đường thẳng nét đứt $y = x$.
:::

::: proposition prop:fun-inverse-composite (Hàm ngược của một hàm hợp)
Nếu $f \colon A \to B$ và $g \colon B \to C$ là song ánh, thì $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
:::

::: proof
Hàm hợp $g \circ f$ là song ánh theo @cor:fun-comp-bijective, nên nó có hàm ngược. Ta kiểm tra rằng $f^{-1} \circ g^{-1}$ thỏa mãn cả hai đẳng thức của @def:inverse-function. Nhờ tính kết hợp,
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ (g^{-1} \circ g) \circ f = f^{-1} \circ \operatorname{id}_B \circ f = f^{-1} \circ f = \operatorname{id}_A , $$
và tương tự $(g \circ f) \circ (f^{-1} \circ g^{-1}) = \operatorname{id}_C$. Vì hàm ngược là duy nhất, nó bằng $f^{-1} \circ g^{-1}$.
:::

::: lean prop:fun-inverse-composite
:::

Bạn đi tất rồi đi giày. Để làm ngược lại, bạn cởi giày trước rồi mới cởi tất. Thứ tự bị đảo lại, như trong mệnh đề.

## Nghịch đảo trái và nghịch đảo phải

Một hàm không phải là song ánh thì không có hàm ngược. Nhưng nó có thể có một hàm đảo ngược nó từ một phía.

::: definition def:left-inverse (Nghịch đảo trái và nghịch đảo phải)
Cho $f \colon A \to B$. Một hàm $g \colon B \to A$ là một **nghịch đảo trái** của $f$ nếu $g \circ f = \operatorname{id}_A$. Một hàm $h \colon B \to A$ là một **nghịch đảo phải** của $f$ nếu $f \circ h = \operatorname{id}_B$.
:::

::: lean def:left-inverse
:::

Chữ “trái” chỉ vị trí của $g$ trong $g \circ f$. Một hàm ngược vừa là nghịch đảo trái vừa là nghịch đảo phải.

::: proposition prop:left-inverse-injective (Nghịch đảo một phía)
Cho $f \colon A \to B$.

1. Nếu $f$ có một nghịch đảo trái, thì $f$ là đơn ánh.
2. Nếu $f$ có một nghịch đảo phải, thì $f$ là toàn ánh.
:::

::: proof
1. Gọi $g$ là một nghịch đảo trái, và cho $f(a) = f(a')$. Khi đó $a = g(f(a)) = g(f(a')) = a'$.
2. Gọi $h$ là một nghịch đảo phải, và lấy $b \in B$. Khi đó $a = h(b)$ thỏa mãn $f(a) = f(h(b)) = b$.
:::

::: lean prop:left-inverse-injective
:::

Đây là hai nửa của phần đầu trong chứng minh của @thm:bijective-iff-inverse. Các mệnh đề đảo cũng đúng, với một điều kiện và một ý tưởng mới. @fig:left-right-inverse vẽ cả hai.

::: figure fig:left-right-inverse {fig=f1-left-right-inverse width=0.95}
(a) Một đơn ánh $f$ (màu đen) và một nghịch đảo trái $g$ (có màu). Hàm $g$ đưa $f(1) = a$ về 1 và $f(2) = b$ về 2, và đưa phần tử $c$, vốn không phải là giá trị của $f$, tới 1. (b) Một toàn ánh $f$ (màu đen) và một nghịch đảo phải $h$ (có màu). Với mỗi phần tử của $B$, hàm $h$ chọn một phần tử được $f$ biến thành nó: $h(b) = 3$, dù $h(b) = 2$ cũng được.
:::

Cho $f \colon A \to B$ là đơn ánh, và cho $A$ có ít nhất một phần tử $a_0$. Ta dựng một nghịch đảo trái $g$. Với $b$ trong tập giá trị của $f$, có đúng một $a$ với $f(a) = b$, và ta đặt $g(b) = a$. Với $b$ nằm ngoài tập giá trị, ta đặt $g(b) = a_0$. Khi đó $g(f(a)) = a$ với mỗi $a \in A$. Phần tử $a_0$ cần cho các phần tử nằm ngoài tập giá trị, và điều kiện $A \neq \varnothing$ bảo đảm có nó. (Hàm rỗng từ $\varnothing$ tới $B$ là đơn ánh, nhưng khi $B \neq \varnothing$ thì không có hàm nào từ $B$ tới $\varnothing$.)

Cho $f \colon A \to B$ là toàn ánh. Để có một nghịch đảo phải $h$, với mỗi $b \in B$ ta phải chọn một phần tử $h(b)$ của tập khác rỗng $f^{-1}(\{b\})$. Khi $B$ hữu hạn, ta lần lượt chọn từng phần tử một. Khi $B$ vô hạn, ta cần thực hiện vô hạn lần chọn cùng một lúc, và các tiên đề thông thường của tập hợp không chứng minh được điều đó là khả thi nếu không có thêm một tiên đề. Tiên đề thêm vào này là tiên đề chọn: với mỗi họ các tập khác rỗng, có một hàm chọn ra một phần tử từ mỗi tập. @exr:fun-right-inverse-choice yêu cầu bạn dùng nó để dựng nghịch đảo phải.

::: check chk:fun-inverses
1. Tìm hàm ngược của $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 2x$, và kiểm tra cả hai đẳng thức của @def:inverse-function.
2. Cho $f \colon \{1, 2\} \to \{a, b, c\}$ với $f(1) = c$ và $f(2) = a$. Tìm hai nghịch đảo trái khác nhau của $f$. Vì sao $f$ không có nghịch đảo phải?
3. Cho $f \colon \mathbb{R} \to \mathbb{R}$ là một song ánh. $(f^{-1} \circ f)(7)$ bằng bao nhiêu? $f^{-1}(f^{-1}(f(f(7))))$ bằng bao nhiêu?
:::
