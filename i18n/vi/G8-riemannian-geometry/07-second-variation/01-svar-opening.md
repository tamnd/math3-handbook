---
title: "Những cung quá dài"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/01-svar-opening.md
source_hash: "5691c0ae"
translator: agent
reviewed_by: ""
---

## Phép tính trên mặt cầu

Cho $\gamma(t) = (\cos t, \sin t, 0)$ với $0 \le t \le L$ là một cung của xích đạo của $S^2$. Đẩy nó về phía bắc một độ cao $u(t) = \varepsilon \sin\frac{\pi t}{L}$, bằng $0$ tại cả hai đầu mút. Ta được đường cong $c_\varepsilon = \cos u \, \gamma + \sin u \, e_3$. Đạo hàm của nó có phần $u'$ dọc theo kinh tuyến và phần $\cos u$ dọc theo vĩ tuyến. Vậy
$$ L(c_\varepsilon) = \int_0^L \sqrt{u'^2 + \cos^2 u} \, dt = L + \frac12 \int_0^L (u'^2 - u^2) \, dt + O(\varepsilon^4) . $$ {#eq:svar-pushed-length}
Giá trị trung bình của $\sin^2$ và của $\cos^2$ trên $[0, L]$ ở đây đều là $\frac12$, nên
$$ L(c_\varepsilon) = L + \frac{\varepsilon^2 L}{4} \Big( \frac{\pi^2}{L^2} - 1 \Big) + O(\varepsilon^4) . $$ {#eq:svar-sphere-length}
Với $L > \pi$, hệ số của $\varepsilon^2$ âm, và với $\varepsilon \ne 0$ nhỏ thì đường cong $c_\varepsilon$ ngắn hơn cung. Với $L = 4$, hệ số này là $\frac{\pi^2}{16} - 1 = -0.383$.

Có hai tác động ngược nhau trong @eq:svar-pushed-length. Số hạng $u'^2$ là cái giá phải trả khi rời khỏi đường trắc địa. Trên một cung dài, phép đẩy thoai thoải, và cái giá này nhỏ. Số hạng $-u^2$ là phần được lợi, vì một vĩ tuyến ngắn hơn xích đạo. Nó đến từ độ cong $1$ của mặt cầu.

## Cùng phép tính đó với số chiều bất kỳ

Trên một đa tạp, ta đẩy dọc theo một trường $V(t) = \sin\frac{\pi t}{L} E(t)$, trong đó $E$ là một trường đơn vị song song vuông góc với $\gamma$. Hệ số $1$ của $u^2$ trở thành độ cong thiết diện $K(E, \gamma')$. Nếu độ cong này ít nhất là $k > 0$ dọc theo một đường trắc địa có độ dài $L > \pi/\sqrt{k}$, thì phép đẩy làm ngắn đường cong. Với số chiều $n$, có $n - 1$ hướng $E$ vuông góc, và tổng các độ cong của chúng là $\operatorname{Ric}(\gamma', \gamma')$. Nếu tổng này ít nhất là $(n - 1)k$, thì phép đẩy làm ngắn đường cong theo ít nhất một hướng.

Vậy trong một đa tạp đầy đủ với $\operatorname{Ric} \ge (n-1)k > 0$, không đường trắc địa ngắn nhất nào dài hơn $\pi/\sqrt{k}$. Theo @thm:hori-hopf-rinow, giữa hai điểm bất kỳ luôn có một đường trắc địa ngắn nhất. Do đó đường kính không quá $\pi/\sqrt{k}$. Đây là định lý của @sec:svar-bonnet-myers. Công thức dùng cho nó nằm trong @sec:svar-second.

Biến phân bậc hai cho biết nhiều hơn nữa. Sau điểm liên hợp đầu tiên của nó, một đường trắc địa không còn ngắn nhất so với các đường cong ở gần (@sec:svar-jacobi). Số cách độc lập để làm nó ngắn đi là số điểm liên hợp ở bên trong (@sec:svar-index). @sec:svar-cut hỏi từ đâu nó thôi ngắn nhất so với mọi đường cong. @sec:svar-synge dùng các đường trắc địa đóng thay cho các đường trắc địa dài.

::: check chk:svar-opening
1. Tính hệ số của $\varepsilon^2$ trong @eq:svar-sphere-length với $L = 2$ và với $L = 2\pi$.
2. Với phép đẩy $\varepsilon \sin\frac{2\pi t}{L}$ trên một cung có độ dài $L$, hiệu $L(c_\varepsilon) - L$ bằng bao nhiêu, sai khác $O(\varepsilon^4)$? Từ $L$ nào trở đi thì nó làm ngắn cung?
3. Trong mặt phẳng, đẩy đoạn thẳng $(t, 0)$, $0 \le t \le L$, đi một độ cao $u(t) = \varepsilon \sin\frac{\pi t}{L}$. Công thức nào thay cho @eq:svar-sphere-length?
:::
