---
title: "Một hàm ở gần một không điểm"
source: content/N15-several-complex-variables/07-weierstrass-preparation/01-wprp-opening.md
source_hash: "3b12a6de"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm chỉnh hình ở gần $0$ trong mặt phẳng, không đồng nhất bằng $0$, với $f(0) = 0$. Khi đó $f(z) = z^k u(z)$ với một số $k \ge 1$ và một hàm chỉnh hình $u$ có $u(0) \ne 0$. Với mọi câu hỏi về không điểm và về phép chia, ta có thể bỏ qua $u$. Mỗi hàm đều dùng được như một lũy thừa của $z$.

Phát biểu tương tự cho hai biến là gì? Lấy

$$ f(z, w) = e^w - 1 - w + z = z + \frac{w^2}{2} + \frac{w^3}{6} + \frac{w^4}{24} + \cdots . $$ {#eq:wprp-opening}

Tập $f = 0$ là đồ thị $z = 1 + w - e^w$ trên đường thẳng $w$. Ta nhìn tập này từ phía kia: với một $z$ nhỏ cho trước, những $w$ nào ứng với $z$ đó? Trên đường tròn $|w| = 1$, ta có

$$ |e^w - 1 - w| \ge \frac{1}{2} - \sum_{m \ge 3} \frac{1}{m!} = \frac12 - \left(e - \frac52\right) = 3 - e > 0.28 . $$

Vậy với $|z| < 0.28$, trên đường tròn này số $z$ có giá trị tuyệt đối nhỏ hơn $e^w - 1 - w$. Theo định lý Rouché, trong đĩa $|w| < 1$ hàm $f(z, \cdot)$ có cùng số không điểm với $f(0, \cdot)$, và số đó là hai, tính cả cấp. Với $z \ne 0$, hai không điểm này khác nhau, vì trong đĩa này $\partial f/\partial w = e^w - 1$ bằng $0$ chỉ khi $w = 0$, và $f(z, 0) = z$.

Với $z = 0.1$, các không điểm là $0.0332 \pm 0.4447i$, sau khi làm tròn. Không có không điểm nào trong hai không điểm này là một hàm chỉnh hình của $z$ ở gần $0$: nếu $z$ đi một vòng quanh đường tròn trong @fig:wprp-zeros, thì hai không điểm đổi chỗ cho nhau. Nhưng tổng và tích của hai không điểm không thay đổi khi chúng đổi chỗ. Với $z = 0.1$, tổng và tích là $0.0664$ và $0.1989$. Nếu $w_1(z)$ và $w_2(z)$ là các không điểm, thì

$$ W(z, w) = (w - w_1(z))(w - w_2(z)) = w^2 + a_1(z) \, w + a_2(z) $$ {#eq:wprp-two-roots}

có cùng các không điểm với $f$ trong đĩa, với mỗi $z$ nhỏ. Nếu các hệ số $a_1 = -(w_1 + w_2)$ và $a_2 = w_1w_2$ chỉnh hình, thì ta có đa thức cần tìm. Trong @sec:wprp-preparation, ta sẽ thấy rằng các hệ số này chỉnh hình, và rằng

$$ a_1(z) = -\frac{2}{3}z + \frac{4}{135}z^2 + \frac{8}{8505}z^3 + \cdots, \qquad a_2(z) = 2z - \frac{1}{9}z^2 + 0 \cdot z^3 + \cdots . $$ {#eq:wprp-coefficients}

Không phải hàm nào cũng có hữu hạn không điểm $w$ trên mỗi $z$. Hàm $zw$ bằng $0$ trên toàn bộ đường thẳng $w$ nằm trên $z = 0$. Ở đây nguyên nhân là các tọa độ, và mục tiếp theo thay đổi chúng.

::: check chk:wprp-opening
Với $z = 0.1$, thay $z$ vào các số hạng của @eq:wprp-coefficients và so sánh với tổng và tích của các không điểm. Vì sao phải có $a_1(0) = a_2(0) = 0$?
:::
