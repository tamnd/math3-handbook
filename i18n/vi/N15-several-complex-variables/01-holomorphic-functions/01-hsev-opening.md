---
title: "Từng biến một"
source: content/N15-several-complex-variables/01-holomorphic-functions/01-hsev-opening.md
source_hash: "3c2fbbb8"
translator: agent
reviewed_by: ""
---

Cho $g(x, y) = \frac{xy}{x^2 + y^2}$ là hàm trong @fig:hsev-real, với $g(0, 0) = 0$. Trên đường thẳng $y = tx$, không kể gốc tọa độ, hàm có giá trị $\frac{t}{1 + t^2}$. Vì $1 + t^2 \ge 2 \lvert t \rvert$, mọi giá trị đều nằm giữa $-\frac12$ và $\frac12$. Vậy $g$ bị chặn và trơn theo từng biến, nhưng không liên tục tại gốc tọa độ.

## Hai lần thử với biến phức

Ta hãy tìm một hàm của các biến phức $z$ và $w$ có cùng khuyết điểm này. Lần thử thứ nhất giữ nguyên công thức và đặt giá trị tuyệt đối ở mẫu số: $g_1(z, w) = \frac{zw}{\lvert z \rvert^2 + \lvert w \rvert^2}$. Hàm này bị chặn và có cùng bước nhảy. Nhưng với $w \ne 0$ cố định, hàm này không chỉnh hình theo $z$, vì $\lvert z \rvert^2$ có mặt trong mẫu số.

Lần thử thứ hai giữ nguyên các chữ: $g_2(z, w) = \frac{zw}{z^2 + w^2}$. Với $w \ne 0$ cố định, hàm này chỉnh hình theo $z$, trừ tại hai điểm. Mẫu số bằng 0 tại $z = iw$ và tại $z = -iw$, và tại hai điểm này $g_2$ có cực điểm.

Các số thực không nhìn thấy những điểm này, vì $x^2 + y^2 = 0$ chỉ đúng tại gốc tọa độ. Với các số phức, đẳng thức $z^2 + w^2 = 0$ đúng trên trọn hai đường thẳng.

## Vì sao các hàm bị chặn thì an toàn

Một hàm chỉnh hình một biến và bị chặn không thể thay đổi nhanh. Giả sử $h$ chỉnh hình trên đĩa $\lvert z \rvert < 1$ với $\lvert h \rvert \le M$. Bổ đề Schwarz cho ta
$$ \lvert h(z) - h(0) \rvert \le 2M \lvert z \rvert . $$ {#eq:hsev-slope}
Ta chứng minh điều này trong @prop:hsev-osgood. Cận này chỉ phụ thuộc vào $M$, không phụ thuộc vào $h$. Với các hàm thực, không có điều gì tương tự: hàm $\sin kx$ bị chặn bởi 1 với mỗi $k$, và độ dốc của nó tại 0 là $k$.

Lấy một hàm $f(z, w)$ trên tích của hai đĩa đơn vị với $\lvert f \rvert \le M$, và giả sử $f$ chỉnh hình theo từng biến. Ta đi từ $(0, 0)$ đến $(z, w)$ theo hai bước, trước hết đến $(z, 0)$ rồi đến $(z, w)$. Mỗi bước chỉ thay đổi một biến, và @eq:hsev-slope đúng cho bước đó. Vậy
$$ \lvert f(z, w) - f(0, 0) \rvert \le 2M \, (\lvert z \rvert + \lvert w \rvert) , $$ {#eq:hsev-two-steps}
và $f$ liên tục tại gốc tọa độ. Lập luận này không dùng được cho hàm bị chặn $g$ của hai biến thực, vì các độ dốc của $g$ không có một cận chung. Với $y$ cố định, độ dốc của $g$ tại $x = 0$ là $\frac1y$.

Nếu ta không biết $f$ có bị chặn hay không, thì lập luận dừng lại ngay ở dòng đầu. Khi đó, trước hết ta phải chỉ ra rằng $f$ bị chặn ở gần một điểm nào đó. Mục 4.3 làm điều này và bỏ được điều kiện bị chặn. Trong chương này, không có chứng minh nào dùng kết quả đó.

::: check chk:hsev-opening
1. Cho hàm $g(x, y) = \frac{x^2 y}{x^4 + y^2}$ giá trị 0 tại gốc tọa độ. Giới hạn của hàm tại gốc tọa độ dọc theo mỗi đường thẳng $y = tx$ là gì? Giá trị của hàm trên parabol $y = x^2$ là gì?
2. Với những $w$ nào thì $z \mapsto \frac{1}{z^2 + w^2}$ bị chặn trên đĩa $\lvert z \rvert < 1$?
3. Bước nào trong chứng minh của @eq:hsev-two-steps không đúng đối với hàm $g_1$?
:::
