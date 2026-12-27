---
title: "Trộn một hình vuông có chu kỳ"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/01-genf-opening.md
source_hash: "f110240b"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông có các cạnh đối diện được dán lại, tức là mặt xuyến $T^2$. Ta khuấy nó trong một đơn vị thời gian. Chuyển động giữ nguyên diện tích, và khi kết thúc nó không làm khối tâm dịch chuyển. Có điểm nào phải trở về chỗ của mình không?

## Hai điều kiện

Cho $\varphi_t$ là một chuyển động của $T^2$ với $\varphi_0 = \mathrm{id}$. Ta theo dõi các điểm trong mặt phẳng. Điều này cho các ánh xạ $\tilde\varphi_t$ của $\mathbb{R}^2$ với $\tilde\varphi_0 = \mathrm{id}$ và $\tilde\varphi_t(z + k) = \tilde\varphi_t(z) + k$ với $k \in \mathbb{Z}^2$. Điều kiện thứ nhất là $\varphi_t$ giữ nguyên diện tích. Điều kiện thứ hai là trung bình của độ dịch chuyển bằng không,
$$ \int_{[0, 1]^2}\bigl( \tilde\varphi_1(z) - z \bigr)\,dz = 0 . $$ {#eq:genf-center}
Phép tịnh tiến theo $(\frac13, 0)$ thỏa mãn điều kiện thứ nhất mà không thỏa mãn điều kiện thứ hai, và nó không có điểm bất động. Vậy chỉ diện tích thì không đủ.

Dòng của một hàm $H_t$ trên $T^2$ thỏa mãn cả hai điều kiện. Trung bình của vận tốc của nó tại mỗi thời điểm là tích phân của các đạo hàm của một hàm tuần hoàn, và tích phân này bằng không (@prop:genf-lift). Từ đây trở đi ta nghiên cứu các dòng như vậy.

Điều kiện @eq:genf-center nói rằng các điểm không thể cùng đi sang phải. Nó không nói rằng có một điểm đứng yên. Một điểm có thể đi sang phải, một điểm khác đi lên, và một điểm thứ ba đi xuống và sang trái. Trong mặt phẳng, hai tọa độ phải bằng không tại cùng một điểm.

## Vì sao các định lý thường gặp không nói gì

Định lý Brouwer (@cor:exc-brouwer) cần một hình cầu. Với các không gian khác, đặc trưng Euler thay vào chỗ đó: một đa tạp đóng có $\chi \ne 0$ không có chuyển động nhỏ nào mà không có điểm bất động. Mặt xuyến có $\chi = 0$, và các phép tịnh tiến của nó là các chuyển động không có điểm bất động. Vậy một chứng minh phải dùng cả diện tích lẫn @eq:genf-center.

Với các chuyển động nhỏ ta biết một chứng minh. Nếu một dòng Hamilton trên một đa tạp đóng luôn ở gần ánh xạ đồng nhất, thì các điểm bất động của nó là các điểm tới hạn của một hàm trên đa tạp (@thm:lagr-small-fixed-points). Một hàm trên $T^2$ có một điểm cực đại và một điểm cực tiểu, và @sec:genf-conley-zehnder chỉ ra rằng nó luôn có một điểm tới hạn thứ ba. Vậy một chuyển động nhỏ có ít nhất ba điểm bất động. Với một chuyển động lớn thì không có hàm nào như vậy trên $T^2$.

::: example ex:genf-two-shears (Hai phép trượt lớn tùy ý)
Cho $a, b > 0$. Trước hết dịch $x$ một đoạn $a\sin 2\pi y$, rồi dịch $y$ một đoạn $-b\sin 2\pi x$:
$$ x_1 = x + a\sin 2\pi y , \qquad y_1 = y - b\sin 2\pi x_1 . $$ {#eq:genf-two-shears}
Mỗi bước là dòng của một hàm tại thời điểm $1$, lần lượt là của $-\frac{a}{2\pi}\cos 2\pi y$ và của $-\frac{b}{2\pi}\cos 2\pi x$. Một điểm của mặt phẳng trở về khi và chỉ khi $\sin 2\pi y = 0$ và, tiếp theo, $\sin 2\pi x = 0$. Vậy với mọi $a$ và $b$, dù lớn đến đâu, bốn điểm của mặt xuyến trở về trên một đường đóng trong mặt phẳng: $(0, 0)$, $(\frac12, 0)$, $(0, \frac12)$ và $(\frac12, \frac12)$.
:::

Ở đây ta giải được lần lượt từng tọa độ. Trong @fig:genf-mixing có thêm hai phép trượt nữa, với $\cos$ thay cho $\sin$. Bây giờ các phương trình trộn lẫn vào nhau, và ta không thấy lý do nào để chúng phải có nghiệm. Chương trình tìm được $14$ nghiệm với biên độ $.4$ và chỉ bốn nghiệm với biên độ $.1$. Những nghiệm cuối cùng này có thể biến mất nốt không?

## Ý tưởng

Với hai phép trượt, ta có thể đọc bốn điểm đó theo một cách khác. Lấy hàm
$$ V(x', y) = -\frac1{2\pi}\bigl( a\cos 2\pi y + b\cos 2\pi x' \bigr) $$ {#eq:genf-two-shears-v}
của $x$ *mới* và $y$ *cũ*. Khi đó @eq:genf-two-shears nói rằng $x_1 - x = \partial_yV$ và $y_1 - y = -\partial_xV$ tại điểm $(x_1, y)$. Vậy các điểm bất động là các điểm tới hạn của một hàm trên mặt xuyến, dù chuyển động là lớn. Ta làm được điều này vì ta đã trộn các tọa độ cũ và mới.

Không phải chuyển động nào cũng mô tả được bằng một hàm loại này. Nhưng mỗi chuyển động là tích của các bước nhỏ, và mỗi bước nhỏ có một hàm như vậy. Chứng minh cộng các hàm này dọc theo các đường có $N$ góc. Cái giá phải trả là một không gian lớn hơn, tích của xuyến với một không gian vectơ.

::: check chk:genf-opening
1. Tính độ dịch chuyển trung bình của phép trượt thứ nhất trong @eq:genf-two-shears và của phép tịnh tiến theo $(\frac13, 0)$.
2. Tìm mọi điểm bất động trên mặt xuyến của phép trượt thứ nhất với $a = \frac12$ và với $a = 1$. Những điểm nào trong số đó trở về trên một đường đóng trong mặt phẳng?
3. Kiểm tra @eq:genf-two-shears-v bằng cách lấy đạo hàm.
:::
