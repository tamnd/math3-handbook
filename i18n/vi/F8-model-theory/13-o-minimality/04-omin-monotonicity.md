---
title: "Các hàm một biến"
source: content/F8-model-theory/13-o-minimality/04-omin-monotonicity.md
source_hash: "501adfc4"
translator: agent
reviewed_by: ""
---

Một hàm đa thức một biến là hằng, hoặc lần lượt tăng và giảm trên hữu hạn khoảng. Hàm $x^2$ trên $\mathbb{R}$ cần một chỗ cắt, tại $0$. Mục này chứng minh rằng mọi hàm định nghĩa được một biến trong một cấu trúc o-cực tiểu đều có dáng điệu như vậy. Ở đây ta không cần phép toán nhóm nào. Trong mục này và mọi mục về sau, $\mathfrak{M}$ là một cấu trúc o-cực tiểu, trừ khi có nói khác.

Một hàm $f$ từ một khoảng tới $M$ là *tăng ngặt* nếu $x < y$ kéo theo $f(x) < f(y)$, là *giảm ngặt* nếu $x < y$ kéo theo $f(x) > f(y)$, và là [[strictly-monotone|đơn điệu ngặt]] nếu nó thuộc một trong hai loại này.

::: theorem thm:omin-monotonicity (Định lý đơn điệu)
Cho $f \colon (a, b) \to M$ là một hàm định nghĩa được, với $a < b$ trong $M_\infty$. Khi đó có các điểm $a = a_0 < a_1 < \dots < a_k = b$ sao cho trên mỗi khoảng $(a_{i-1}, a_i)$, hàm $f$ là hằng, hoặc đơn điệu ngặt và liên tục.
:::

Đây là **định lý đơn điệu**. @fig:omin-monotonicity cho thấy một hàm có ba chỗ cắt.

::: figure fig:omin-monotonicity {fig=f8-omin-monotonicity width=0.72}
Đồ thị của một hàm nửa đại số trên $(-3, 3)$ với các chỗ cắt tại $-1$, $1$ và $2$. Trên bốn mảnh, hàm lần lượt là tăng, giảm, hằng và tăng. Tại $-1$ và $2$, hàm có bước nhảy. Tại $1$, hàm liên tục, nhưng vẫn cần chỗ cắt vì dáng điệu của hàm thay đổi. Hình vẽ không cho thấy cách tìm ra các chỗ cắt.
:::

Chứng minh có bốn bước. Ba bước đầu tìm một khoảng tốt bên trong mỗi khoảng $I \subseteq (a, b)$ cho trước. Bước cuối ghép các khoảng tốt lại với nhau. Ta dùng hai lần nhận xét sau: thứ tự đảo ngược $(M, >)$ cho ta một cấu trúc o-cực tiểu có cùng các tập định nghĩa được.

::: lemma lem:omin-injective (Hằng hoặc đơn ánh)
Mỗi khoảng $I \subseteq (a, b)$ chứa một khoảng mà trên đó $f$ là hằng hoặc là đơn ánh.
:::

::: proof
Nếu có một tập $\{x \in I : f(x) = y\}$ vô hạn, thì tập ấy chứa một khoảng, và trên khoảng này $f$ là hằng. Giả sử mọi tập như vậy đều hữu hạn. Khi đó $f(I)$ vô hạn và chứa một khoảng $J$. Với $y \in J$, gọi $g(y)$ là phần tử nhỏ nhất $x \in I$ thỏa mãn $f(x) = y$. Khi đó $f(g(y)) = y$, nên $g$ là đơn ánh và $g(J)$ vô hạn. Tập $g(J)$ chứa một khoảng, và trên $g(J)$, hàm $f$ là đơn ánh.
:::

::: lemma lem:omin-monotone (Các hàm đơn ánh)
Giả sử $f$ là đơn ánh trên khoảng $I$. Khi đó $f$ đơn điệu ngặt trên một khoảng nào đó chứa trong $I$.
:::

::: proof
Cho $x \in I$. Theo @lem:omin-germs, ta có $f(y) > f(x)$ với mọi $y$ gần $x$ về bên phải, hoặc $f(y) < f(x)$ với mọi $y$ như vậy. Ở bên trái cũng thế. Vậy $I$ là hợp của bốn tập định nghĩa được, mỗi tập ứng với một cặp dấu, và một trong các tập ấy chứa một khoảng. Ta thay $I$ bằng khoảng này. Bây giờ mọi điểm của $I$ có cùng dáng điệu. Ta lại viết $I = (a, b)$.

*Trường hợp 1: nhỏ hơn ở bên trái, lớn hơn ở bên phải.* Cho $x \in I$, và gọi $s$ là cận trên nhỏ nhất của tất cả các $q \in (x, b)$ sao cho $f > f(x)$ trên $(x, q)$. Giả sử $s < b$. Với $y < s$ gần $s$, ta có $f(x) < f(y) < f(s)$. Với $y > s$ gần $s$, ta có $f(y) > f(s) > f(x)$. Vậy $f > f(x)$ trên một $(x, q)$ nào đó với $q > s$, mâu thuẫn. Do đó $s = b$, và $f(y) > f(x)$ với mọi $y > x$ trong $I$. Vậy $f$ tăng ngặt trên $I$.

*Trường hợp 2: lớn hơn ở bên trái, nhỏ hơn ở bên phải.* Ta đảo ngược thứ tự của các giá trị. Theo Trường hợp 1, hàm $f$ giảm ngặt trên $I$.

*Trường hợp 3: lớn hơn ở cả hai bên.* Khi đó $f$ có một cực tiểu địa phương ngặt tại mỗi điểm của $I$. Ta chỉ ra rằng điều này không thể xảy ra.

Gọi $B$ là tập tất cả các $x \in I$ sao cho $f(y) > f(x)$ với mọi $y \in (x, b)$. Nếu $B$ chứa một khoảng $(c, b)$, thì $f$ tăng ngặt trên khoảng này, và ở bên trái các điểm của khoảng ấy, các giá trị nhỏ hơn, mâu thuẫn. Vậy $B$ không gặp một $(c, b)$ nào đó. Ta thay $I$ bằng khoảng này, và bây giờ $B = \emptyset$.

Cho $x \in I$. Ta khẳng định rằng $f(y) < f(x)$ với mọi $y$ gần $b$. Nếu không, thì $f(y) > f(x)$ với mọi $y$ gần $b$. Gọi $d \geq x$ là phần tử nhỏ nhất sao cho $f > f(x)$ trên $(d, b)$. Nếu $d = x$, thì $x \in B$. Nếu $d > x$ và $f(d) < f(x)$, thì $d \in B$. Nếu $d > x$ và $f(d) > f(x)$, thì $f > f(d) > f(x)$ ở gần $d$ về bên trái, và $d$ không phải là phần tử nhỏ nhất như vậy. Mọi trường hợp đều không thể xảy ra, nên khẳng định là đúng.

Bây giờ gọi $\beta(x) \geq x$ là phần tử nhỏ nhất sao cho $f < f(x)$ trên $(\beta(x), b)$. Vì $f > f(x)$ ở gần $x$ về bên phải, ta có $\beta(x) > x$. Nếu $f(\beta(x)) > f(x)$, thì $f > f(x)$ cả ở gần $\beta(x)$ về bên phải, và điều này sai. Vậy $f(\beta(x)) < f(x)$. Theo cách chọn $\beta(x)$, bất đẳng thức $f < f(x)$ không đúng ở gần $\beta(x)$ về bên trái, nên $f > f(x)$ ở đó. Do đó $v = \beta(x)$ có tính chất sau:

$$ \text{có } c < v < d \text{ trong } I \text{ sao cho } f(y) > f(z) \text{ với mọi } y \in (c, v) \text{ và mọi } z \in (v, d) . \qquad (1) $$

Tập tất cả các $v \in I$ thỏa mãn (1) là định nghĩa được, và nó có các phần tử lớn hơn $x$ với mỗi $x \in I$. Vậy tập này chứa một khoảng $(c, b)$. Ta thay $I$ bằng khoảng ấy. Khi đó mọi điểm của $I$ có tính chất (1) và là các cực tiểu địa phương ngặt.

Tính chất là một cực tiểu địa phương ngặt không thay đổi nếu ta đảo ngược thứ tự của $I$. Vậy lập luận từ đầu đến đây, áp dụng cho thứ tự đảo ngược, cho ta một khoảng $I' \subseteq I$ sao cho mỗi $v \in I'$ có tính chất đối xứng: có $c < v < d$ sao cho $f(z) > f(y)$ với mọi $z \in (v, d)$ và $y \in (c, v)$. Điều này mâu thuẫn với (1).

*Trường hợp 4: nhỏ hơn ở cả hai bên.* Ta đảo ngược thứ tự của các giá trị và dùng Trường hợp 3.
:::

::: proof (Chứng minh của @thm:omin-monotonicity)
Theo hai bổ đề, mỗi khoảng $I \subseteq (a, b)$ chứa một khoảng $I'$ mà trên đó $f$ là hằng hoặc đơn điệu ngặt. Giả sử $f$ tăng ngặt trên $I'$. Tập $f(I')$ vô hạn, nên nó chứa một khoảng, và ta lấy $u < v$ trong $I'$ sao cho $(f(u), f(v)) \subseteq f(I')$. Khi đó $f$ là một song ánh tăng từ $(u, v)$ tới $(f(u), f(v))$. Tôpô được xác định bởi thứ tự, nên $f$ liên tục trên $(u, v)$. Trường hợp giảm chứng minh tương tự.

Gọi $x \in (a, b)$ là *tốt* nếu có một khoảng quanh $x$ mà trên đó $f$ là hằng, hoặc tăng ngặt và liên tục, hoặc giảm ngặt và liên tục. Tập các điểm tốt là định nghĩa được, vì có thể viết các điều kiện này với các lượng từ chạy trên $M$. Ta đã thấy rằng phần bù của tập này không chứa khoảng nào. Vậy chỉ có hữu hạn điểm không tốt. Đó là các chỗ cắt $a_1 < \dots < a_{k-1}$.

Đặt $J = (a_{i-1}, a_i)$. Ba loại điểm tốt cho ta ba tập con mở, định nghĩa được của $J$. Chúng rời nhau, và $J$ là hợp của chúng. Vì $J$ là liên thông định nghĩa được, mọi điểm của $J$ thuộc cùng một loại. Nếu $f$ là hằng địa phương trên $J$, thì với $x \in J$, tập $\{y \in J : f(y) = f(x)\}$ vừa mở vừa đóng trong $J$, nên tập này là $J$. Nếu $f$ tăng ngặt ở gần mỗi điểm, thì Trường hợp 1 của @lem:omin-monotone chỉ ra rằng $f$ tăng ngặt trên $J$. Trường hợp giảm chứng minh tương tự. Một hàm liên tục ở gần mỗi điểm thì liên tục.
:::

::: corollary cor:omin-limits (Giới hạn tại hai đầu mút)
Cho $f \colon (a, b) \to M$ là một hàm định nghĩa được. Khi đó các giới hạn của $f(x)$ khi $x \to a$ và khi $x \to b$ tồn tại trong $M_\infty$.
:::

::: proof
Trên một khoảng $(c, b)$ nào đó, hàm là hằng hoặc đơn điệu ngặt. Giả sử hàm tăng ngặt. Nếu các giá trị của hàm bị chặn trên, gọi $s$ là cận trên nhỏ nhất của chúng (@prop:omin-supremum), còn nếu không bị chặn trên, đặt $s = \infty$. Với mỗi $u < s$, có một giá trị $f(x)$ lớn hơn $u$, và khi đó $u < f(y) \leq s$ với mọi $y \in (x, b)$. Vậy $f(y) \to s$. Các trường hợp khác chứng minh tương tự.
:::

::: remark rem:omin-continuous-curve (Đường cong trở thành liên tục)
Cho $\gamma \colon (0, \infty) \to M^n$ là một ánh xạ định nghĩa được, chẳng hạn ánh xạ trong @cor:omin-curve-selection. Áp dụng định lý cho từng tọa độ trong $n$ tọa độ. Có $\varepsilon > 0$ sao cho $\gamma$ liên tục trên $(0, \varepsilon)$, và trên khoảng này mỗi tọa độ là hằng hoặc đơn điệu ngặt. Vậy trong một mở rộng ngôn ngữ o-cực tiểu của một nhóm có thứ tự, mỗi điểm thuộc bao đóng của một tập định nghĩa được $X$ là giới hạn của một đường cong định nghĩa được, liên tục và gồm các điểm của $X$.
:::

::: example ex:omin-dirichlet (Điều mà định lý loại trừ)
Hàm trên $\mathbb{R}$ có giá trị $1$ tại các số hữu tỉ và giá trị $0$ tại các số vô tỉ không định nghĩa được trong bất kỳ cấu trúc o-cực tiểu nào, vì tập các không điểm của hàm này không chứa khoảng nào và vô hạn. Một hàm tăng ngặt có vô hạn bước nhảy cũng vậy: tại một bước nhảy, hàm không liên tục.
:::

::: check chk:omin-monotonicity

1. Tìm các chỗ cắt của $f(x) = \lvert x^2 - 1 \rvert$ trên $\mathbb{R}$.
2. Chứng minh của @lem:omin-monotone dùng giả thiết $f$ là đơn ánh ở chỗ nào?
3. Cho $f \colon (0, 1) \to (0, 1)$ là một hàm định nghĩa được. Chỉ ra rằng giới hạn của $f(x)$ khi $x \to 0$ tồn tại trong $M$.
:::
