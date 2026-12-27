---
title: "Hai ánh xạ của một mặt xuyến"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/01-hflw-opening.md
source_hash: "3b67f10c"
translator: agent
reviewed_by: ""
---

Trên $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ cho $\omega = dx \wedge dy$. Ở đây $x$ đóng vai trò của $q$ và $y$ đóng vai trò của $p$. Ta so sánh hai ánh xạ giữ nguyên $\omega$.

## Một phép tịnh tiến

Cho $\tau(x, y) = (x + \frac13, y)$. Đạo hàm của $\tau$ là ánh xạ đồng nhất, nên $\tau^*\omega = \omega$. Không điểm nào bất động, vì $\frac13$ không phải là số nguyên. Ánh xạ này là điểm cuối của đường $\tau_t(x, y) = (x + \frac t3, y)$, $0 \le t \le 1$, và mỗi $\tau_t$ giữ nguyên diện tích. Vậy từ ánh xạ đồng nhất ta đi tới được $\tau$ mà không xé rách và không làm thay đổi diện tích.

## Dòng của một hàm

Cho $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ với $\varepsilon > 0$. Phương trình Hamilton là
$$ x' = \frac{\partial H}{\partial y} = -2\pi\varepsilon\sin 2\pi y , \qquad y' = -\frac{\partial H}{\partial x} = 2\pi\varepsilon\sin 2\pi x . $$ {#eq:hflw-torus-flow}
Cho $\varphi$ là dòng sau thời gian $1$. Nó giữ nguyên diện tích theo @thm:dfm-hamiltonian-flow. Trường bằng $0$ tại bốn điểm có các tọa độ là $0$ hoặc $\frac12$, nên $\varphi$ giữ cố định các điểm này.

Ta khẳng định rằng $\varphi$ không có điểm bất động nào khác nếu $\varepsilon < 1/\pi^2$. Giả sử $z(t)$ là một nghiệm không hằng và có $z(1) = z(0)$ trên mặt xuyến. Độ dài của trường nhiều nhất là $2\sqrt2\,\pi\varepsilon < 1$. Vậy đường cong đã nâng lên $\mathbb{R}^2$ di chuyển ít hơn $1$ trong thời gian $1$, và nó cũng khép lại. Cho $v = z'$, và cho $m > 0$ là giá trị lớn nhất của $|v|$. Đạo hàm của trường có chuẩn không quá $4\pi^2\varepsilon$, nên $|v'| \le 4\pi^2\varepsilon\,m$. Trung bình của $v$ trên chu kỳ $1$ là $z(1) - z(0) = 0$. Do đó với mỗi $t$
$$ |v(t)| = \Bigl| \int_{t - 1/2}^{t + 1/2} (v(t) - v(s))\,ds \Bigr| \le 4\pi^2\varepsilon\,m \int_{t - 1/2}^{t + 1/2} |t - s|\,ds = \pi^2\varepsilon\,m . $$ {#eq:hflw-short-orbit}
Tại chỗ $|v|$ lớn nhất, điều này cho $1 \le \pi^2\varepsilon$, và điều đó sai. Vậy $\varphi$ có đúng bốn điểm bất động. Hai trong số đó là điểm cực đại $(0, 0)$ và điểm cực tiểu $(\frac12, \frac12)$ của $H$. Hai điểm kia là các điểm yên ngựa.

## Có sự khác nhau địa phương nào không?

Lấy một đĩa nhỏ và một trong hai ánh xạ. Theo @cor:hflw-ball-isotopy ở cuối chương này, có một dòng Hamilton nào đó trên mặt phẳng có cùng tác dụng lên đĩa. Vậy ở gần mỗi điểm phép tịnh tiến trông giống như dòng của một hàm. Trong mặt phẳng điều này đúng cho cả phép tịnh tiến. Hàm $H = \frac13y$ có trường hằng $\frac13\partial_x$, và dòng của nó tại thời điểm $1$ là $(x, y) \mapsto (x + \frac13, y)$.

Trên mặt xuyến $\frac13y$ không phải là một hàm, vì nó thay đổi $\frac13$ khi đi quanh vòng $x = 0$. Điều này cho thấy *trường* $\frac13\partial_x$ không thuộc về hàm nào. Nó chưa cho thấy *ánh xạ* $\tau$ không phải là điểm cuối của một dòng Hamilton. Một đường khác từ ánh xạ đồng nhất đến $\tau$ có thể tốt hơn. Nó có thể là dòng của một hàm $H_t$ thay đổi theo thời gian và dời các điểm một cách phức tạp. Ta phải loại trừ mọi đường như vậy cùng một lúc.

Số điểm bất động cho một gợi ý nhưng không cho một chứng minh. Lập luận trên cần đến cận của $\varepsilon$, và một hàm lớn có thể sẽ dời mọi điểm. Thật ra nó không thể làm thế. Mỗi dòng Hamilton trên $T^2$ có một điểm bất động tại thời điểm $1$, và Chương 12 chứng minh điều này bằng một phương pháp khác. Ở đây ta tìm một câu trả lời cần ít hơn. Ta đếm diện tích đi qua một vòng.

::: check chk:hflw-opening
1. Trong bốn điểm bất động của $\varphi$, điểm nào là điểm cực đại của $H$, và các điểm ở gần nó quay theo chiều nào?
2. Viết phép tịnh tiến của $\mathbb{R}^2$ theo $(a, b)$ như dòng của một hàm tại thời điểm $1$.
3. Có bao nhiêu diện tích đi qua vòng $x = 0$ từ trái sang phải trong đường $\tau_t$? Bao nhiêu diện tích đi qua vòng $y = 0$?
:::
