---
title: "Một lỗ tự lấp kín"
source: content/N15-several-complex-variables/02-hartogs-extension/01-hart-opening.md
source_hash: "e1ea8dfb"
translator: agent
reviewed_by: ""
---

Cho $\Omega \ne \mathbb{C}$ là một miền trong mặt phẳng, và cho $a$ là một điểm trên biên của $\Omega$. Khi đó hàm $\frac{1}{z - a}$ chỉnh hình trên $\Omega$ và không có thác triển nào đến $a$. Vậy một hàm một biến có thể dừng lại tại bất kỳ điểm nào.

## Ba lần thử

Với hai biến, ta hãy tìm một hàm trên hình cầu đơn vị $B_2$ sao cho hàm này chỉ xấu tại gốc tọa độ.

*Một thương.* Nếu $g(0, 0) = 0$, thì $\frac1g$ xấu tại gốc tọa độ. Nhưng $g$ còn có các không điểm khác ở gần đó. Chẳng hạn, với $g = z^2 + w^3$, mỗi $w$ nhỏ cho ta hai không điểm $z = \pm \sqrt{-w^3}$. @exr:hsev-hurwitz chỉ ra rằng điều này luôn xảy ra: với $n \ge 2$, không điểm của một hàm chỉnh hình không bao giờ cô lập.

*Một điểm kỳ dị cốt yếu.* Hàm $e^{1/z}$ còn xấu hơn một cực điểm, nhưng hàm này xấu trên cùng đường thẳng $z = 0$ đó.

*Một chuỗi.* Tổng $\sum_{k \ge 1} 2^{-k} \frac{1}{z - k w}$ có vô hạn đường thẳng gồm các cực điểm, và mọi đường thẳng này đều đi qua gốc tọa độ.

Các hàm này là những thương, hoặc được xây dựng từ những thương. Liệu một cách xây dựng khác có thể cho ta một hàm có đúng một điểm xấu không?

## Các lát cắt nói lên điều gì

Giả sử $f$ chỉnh hình trên $B_2$ bỏ đi gốc tọa độ. Cố định $z$ và xét hàm một biến $w \mapsto f(z, w)$. Với $z \ne 0$, đường thẳng ứng với $z$ này không đi qua gốc tọa độ. Vậy $f(z, \cdot)$ chỉnh hình trên toàn bộ đĩa $\lvert w \rvert^2 < 1 - \lvert z \rvert^2$, và có chuỗi lũy thừa
$$ f(z, w) = \sum_{k \ge 0} a_k(z) w^k , \qquad a_k(z) = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = 1/2} \frac{f(z, \zeta)}{\zeta^{k+1}} \, d\zeta , \qquad 0 < \lvert z \rvert < \tfrac12 . $$ {#eq:hart-slices}
Chỉ có đường thẳng $z = 0$ đi qua điểm xấu.

Bây giờ hãy nhìn vào tích phân. Đường tròn $\lvert \zeta \rvert = \frac12$ nằm cách xa gốc tọa độ. Vậy tích phân cũng có nghĩa với $z = 0$, và phụ thuộc chỉnh hình vào $z$ với mọi $\lvert z \rvert < \frac12$. Các đường thẳng tốt chuyển các hệ số $a_k$ sang đường thẳng xấu.

Với $\frac1z$ trên mặt phẳng, không thể có điều gì tương tự. Ở đó chỉ có một đường thẳng, và đường thẳng này chứa điểm xấu.

Đó là chứng minh ở dạng ngắn gọn. Chứng minh này chỉ đòi hỏi một điều: một đường tròn trong đường thẳng xấu có thể dời được sang các đường thẳng tốt mà vẫn ở trong tập nơi $f$ được cho. Mục tiếp theo biến ý tưởng này thành một định lý, cho những tập lớn hơn một điểm rất nhiều.

::: check chk:hart-opening
1. Trong hình cầu $B_2$, hàm $\frac{1}{z^2 - w^2}$ không xác định ở đâu?
2. Cho $f(z, w) = \frac{\sin z}{z}$ với $z \ne 0$. Với những $k$ nào thì hệ số $a_k(z)$ trong @eq:hart-slices khác 0? Giới hạn của hệ số đó khi $z \to 0$ là gì?
3. Vì sao lập luận với @eq:hart-slices không dùng được cho một hàm trên $B_2$ bỏ đi đường thẳng $z = 0$?
:::
