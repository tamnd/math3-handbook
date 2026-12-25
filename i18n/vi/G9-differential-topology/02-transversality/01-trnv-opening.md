---
title: "Một phép đẩy nhẹ"
source: content/G9-differential-topology/02-transversality/01-trnv-opening.md
source_hash: "0572f351"
translator: agent
reviewed_by: ""
---

Những hình nào vẫn giữ nguyên dạng sau một thay đổi nhỏ, và có phải hình nào cũng biến được thành một hình như vậy? Mục này xét ba trường hợp nhỏ và quy định các từ ngữ cho cả chương.

## Một tiếp tuyến

Tiếp tuyến của parabol $y = x^2$ tại $p = (1/2, 1/4)$ có hệ số góc $1$, nên góc của nó với trục $x$ là $45°$. Quay tiếp tuyến này quanh $p$ một góc $\theta$ với $0 < |\theta| < 90°$. Đường thẳng mới có hệ số góc $t = \tan(45° + \theta)$, trừ khi $\theta = 45°$. Trên đường thẳng này $y - 1/4 = t (x - 1/2)$, và trên parabol $y - 1/4 = (x - 1/2)(x + 1/2)$. Vậy các điểm chung có $x = 1/2$ hoặc $x = t - 1/2$. Với $\theta \neq 0$ ta có $t \neq 1$, nên hai điểm này khác nhau. Với $\theta = 5°$, hệ số góc xấp xỉ $1.1918$ và điểm thứ hai có $x \approx 0.6918$. Với $\theta = 0.1°$, điểm này có $x \approx 0.5035$. Bây giờ, tại $p$ hai đường cắt nhau theo góc $|\theta|$. Vậy đường thẳng hoành với parabol tại $p$ với mọi góc $\theta \neq 0$, dù nhỏ đến đâu.

Với $\theta = 45°$, đường thẳng thẳng đứng và hoành với parabol, và chỉ có một điểm chung. Khi $\theta$ tiến gần tới $45°$, điểm thứ hai chạy ra vô cực dọc theo parabol. Vậy số điểm chung có thể thay đổi giữa các vị trí hoành, nếu một điểm có thể chạy thoát. Với một ánh xạ của một đa tạp compact và một đa tạp con $Z$ là tập con đóng, số điểm vẫn giữ nguyên chừng nào mọi ánh xạ trung gian đều hoành với $Z$ (@cor:trnv-constant-count).

## Một tập mức và điểm tới hạn của nó

Cho $f(x, y) = xy$ trên $\mathbb{R}^2$. Tập mức $f^{-1}(0)$ là hợp của hai trục tọa độ, và đây không phải là một đa tạp con. Có hai cách để hỏi về một hàm tốt hơn ở gần $f$, và hai câu hỏi này có câu trả lời khác nhau.

*Ta có thể làm cho $0$ trở thành một giá trị chính quy không?* Có. Điểm tới hạn duy nhất của $f + \varepsilon$ là $(0, 0)$, với giá trị $\varepsilon$. Với $\varepsilon \neq 0$, số $0$ là một giá trị chính quy của $f + \varepsilon$, và tập mức $xy = -\varepsilon$ là một hypebol.

*Ta có thể loại bỏ điểm tới hạn không?* Không có thay đổi nhỏ nào với đạo hàm cấp một nhỏ làm được điều đó. Cho $g$ là một hàm trơn với $|\nabla g - \nabla f| \leq 1$ trên đĩa đơn vị đóng $D^2$. Đặt
$$ G(x, y) = \Bigl( x - \frac{\partial g}{\partial y}(x, y), \ y - \frac{\partial g}{\partial x}(x, y) \Bigr) . $$
Vì $\nabla f = (y, x)$, vectơ $G(x, y)$ có độ dài $|\nabla g - \nabla f| \leq 1$. Vậy $G$ biến $D^2$ vào chính nó, và theo định lý Brouwer (@thm:fgrp-brouwer) ánh xạ này có một điểm bất động. Tại điểm bất động, $\nabla g = 0$. Vậy $g$ có một điểm tới hạn trong đĩa.

Hai câu hỏi trên là hai điều kiện về tính hoành. Điều kiện thứ nhất nói về $f \colon \mathbb{R}^2 \to \mathbb{R}$ và đa tạp con $\{0\}$. Điều kiện thứ hai nói về cặp $(f, df)$ và tập mà tại đó $df = 0$. @sec:trnv-generic cho thấy $f$ đã thỏa mãn sẵn điều kiện thứ hai.

## Từ ngữ của chương này

Mọi đa tạp đều trơn, Hausdorff và thỏa tiên đề đếm được thứ hai. Các chữ $M$, $N$ và $P$ chỉ các đa tạp không có biên, còn $X$ chỉ một đa tạp có thể có biên $\partial X$. Với $x \in \partial X$, không gian tiếp xúc $T_xX$ vẫn là một không gian vectơ có số chiều $\dim X$, và nó chứa $T_x(\partial X)$ như một không gian con có số chiều $\dim X - 1$. Với một ánh xạ $f$ trên $X$, ta viết $\partial f$ cho hạn chế của $f$ trên $\partial X$.

Cho $Z \subseteq N$ là một đa tạp con nhúng không có biên. Một ánh xạ trơn $f \colon X \to N$ là hoành với $Z$ tại một điểm $x$ nếu $f(x) \notin Z$, hoặc nếu
$$ df_x(T_xX) + T_{f(x)}Z = T_{f(x)}N . $$ {#eq:trnv-transverse-at}
Ánh xạ này là hoành với $Z$, viết là $f \pitchfork Z$, nếu điều trên đúng tại mỗi $x \in X$. Khi $X$ không có biên, đây chính là @def:pou-transverse. Một phép ngập hoành với mọi $Z$. Nếu $\dim X < \operatorname{codim} Z$ thì $f \pitchfork Z$ có nghĩa là $f(X)$ không gặp $Z$.

::: example ex:trnv-planes (Hai mặt phẳng trong không gian bốn chiều)
Gọi $P$ là mặt phẳng gồm các điểm $(x_1, x_2, 0, 0)$ trong $\mathbb{R}^4$, và cho $Q$ là mặt phẳng sinh bởi $(\mathbf{a}, \mathbf{b})$ và $(\mathbf{c}, \mathbf{d})$ với $\mathbf{a}, \mathbf{b}, \mathbf{c}, \mathbf{d} \in \mathbb{R}^2$. Hai mặt phẳng này sinh ra $\mathbb{R}^4$ khi và chỉ khi ma trận $D$ cỡ $2 \times 2$ với các cột $\mathbf{b}$ và $\mathbf{d}$ khả nghịch. Khi đó chúng hoành với nhau, và chúng chỉ gặp nhau tại $\mathbf{0}$. Nếu $D$ suy biến, chúng gặp nhau theo một đường thẳng hoặc trùng nhau, và chúng không hoành với nhau. Thay $D$ bằng $D + sI$. Định thức của ma trận mới là một đa thức bậc $2$ theo $s$, nên nó khác $0$ với mỗi $s \neq 0$ đủ nhỏ.

Trong $\mathbb{R}^3$, hai mặt phẳng khác nhau đi qua $\mathbf{0}$ luôn gặp nhau theo một đường thẳng. Hình ảnh trong không gian ba chiều che mất một sự thật: trong không gian bốn chiều, hai mặt nói chung gặp nhau tại các điểm riêng lẻ.
:::

::: pitfall pit:trnv-crossing (Cắt nhau theo một góc là chưa đủ)
Hai đường thẳng trong $\mathbb{R}^3$ cắt nhau theo góc vuông trông có vẻ hoành với nhau. Nhưng các phương của chúng chỉ sinh ra một mặt phẳng, nên chúng không hoành với nhau. Trong $\mathbb{R}^3$, hai đường cong hoành với nhau khi và chỉ khi chúng không gặp nhau. Điều kiện đòi hỏi hai không gian tiếp xúc lấp đầy không gian xung quanh, chứ không chỉ đòi hỏi chúng khác nhau.
:::

::: check chk:trnv-opening
1. Với những hệ số góc $t$ nào thì đường thẳng đi qua $(0, 0)$ với hệ số góc $t$ hoành với đường cong $y = x^3$?
2. Cho $f(x) = x^2$ trên $\mathbb{R}$. Hãy tìm một hàm gần $f$ không có không điểm, và giải thích vì sao mọi hàm $g$ với $|g' - f'| < 1$ trên $[-1, 1]$ đều có điểm tới hạn.
3. Cho $Z$ là một mặt phẳng trong $\mathbb{R}^5$ và cho $f \colon S^2 \to \mathbb{R}^5$ là một ánh xạ trơn. Điều kiện $f \pitchfork Z$ nói gì?
:::
