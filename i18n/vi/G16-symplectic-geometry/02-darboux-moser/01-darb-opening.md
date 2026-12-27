---
title: "Một bản đồ trái đất có thể giữ nguyên điều gì"
source: content/G16-symplectic-geometry/02-darboux-moser/01-darb-opening.md
source_hash: "3f598cf9"
translator: agent
reviewed_by: ""
---

Một bản đồ của một phần trái đất là một ánh xạ từ một mảnh của mặt cầu tới mặt phẳng. Ta muốn nó giữ nguyên các khoảng cách, hoặc ít nhất là các diện tích. Hai mong muốn này có hai câu trả lời khác nhau.

## Khoảng cách: không

Lấy điểm $P$ của mặt cầu đơn vị và đường tròn gồm mọi điểm có khoảng cách $r < \pi$ tới $P$, đo dọc theo mặt cầu. Bán kính của nó trong không gian là $\sin r$, nên độ dài của nó là $2\pi \sin r$. Giả sử một ánh xạ $f$ từ một lân cận của $P$ tới mặt phẳng giữ nguyên các khoảng cách. Khi đó $f$ đưa đường tròn nhỏ vào đường tròn bán kính $r$ quanh $f(P)$ trong mặt phẳng. Một ánh xạ liên tục và đơn ánh từ một đường tròn tới một đường tròn thì toàn ánh, nên ảnh là toàn bộ đường tròn. Ánh xạ này giữ nguyên độ dài của các đường cong, vì độ dài là giới hạn của các tổng khoảng cách. Nhưng đường tròn trong mặt phẳng có độ dài $2\pi r$, và $\sin r < r$. Vậy không có ánh xạ nào như thế, dù lân cận nhỏ đến đâu. Con số đứng sau điều này là độ cong, mà một cuốn sách sau của kệ này xét cho mọi mêtric. Nó là một hàm trên đa tạp mà mỗi ánh xạ giữ nguyên khoảng cách phải tôn trọng.

## Diện tích: có

::: example ex:darb-cylinder (Phép chiếu lên hình trụ)
Cho $\theta$ là kinh độ và $h$ là độ cao trên mặt cầu đơn vị $S^2 \subset \mathbb{R}^3$. Ngoài các cực
$$ x = \sqrt{1 - h^2}\,\cos\theta , \quad y = \sqrt{1 - h^2}\,\sin\theta , \quad z = h . $$
Các vectơ tiếp xúc là $\partial_\theta = \sqrt{1 - h^2}\,(-\sin\theta, \cos\theta, 0)$ và $\partial_h = \bigl(-\frac{h\cos\theta}{\sqrt{1 - h^2}}, -\frac{h\sin\theta}{\sqrt{1 - h^2}}, 1\bigr)$. Chúng trực giao, và độ dài của chúng là $\sqrt{1 - h^2}$ và $1/\sqrt{1 - h^2}$. Vậy hình bình hành mà chúng sinh ra có diện tích $1$. Dạng diện tích của mặt cầu, với định hướng của pháp tuyến ngoài, là
$$ \sigma = d\theta \wedge dh . $$ {#eq:darb-sphere-area}
Ánh xạ $(\theta, h)$ tới hình trụ đã trải phẳng giữ nguyên mọi diện tích. Cả mặt cầu đi tới một hình chữ nhật có diện tích $2\pi \cdot 2 = 4\pi$, như trong @prop:stk-sphere-area. Miền giữa hai độ cao có diện tích $2\pi(h_2 - h_1)$, nên một đới cầu ở xích đạo có cùng diện tích với một chỏm cầu có cùng chiều cao.
:::

Đây là hệ tọa độ của @ex:cano-sphere. Thật ra mỗi dạng diện tích đều phẳng theo nghĩa này: ở gần mỗi điểm, một dạng diện tích $f \, dx \wedge dy$ với $f > 0$ trở thành $dX \wedge dY$ trong các tọa độ $X = x$ và $Y = \int f(x, s) \, ds$ (@prop:cano-darboux-planar). Vậy không thể phân biệt hai dạng diện tích ở gần một điểm.

## Câu hỏi trong số chiều bốn

Một dạng symplectic trên $\mathbb{R}^4$ có sáu hệ số. Các tọa độ mới là bốn hàm, nên phép đếm đầu tiên nói rằng ta không thể cho cả sáu hệ số các giá trị chuẩn của chúng. Một mêtric gặp cùng vấn đề đó, với mười hệ số, và ở đó độ cong là vật cản. Nhưng một dạng symplectic thì đóng, và điều này làm thay đổi phép đếm. Ở gần một điểm, nó là $d\beta$ với một $1$-dạng $\beta$ có bốn hệ số, và cộng $df$ vào $\beta$ không làm thay đổi gì.

::: example ex:darb-not-closed (Vì sao dạng phải đóng)
Trên $\mathbb{R}^4$ cho $\eta = dq_1 \wedge dp_1 + e^{q_1} dq_2 \wedge dp_2$. Dạng này không suy biến tại mỗi điểm. Nhưng $d\eta = e^{q_1} dq_1 \wedge dq_2 \wedge dp_2$ khác $0$ ở mọi nơi. Trong các tọa độ mà các hệ số là hằng số, đạo hàm ngoài sẽ bằng $0$. Vậy $\eta$ không có các tọa độ như thế ở gần bất kỳ điểm nào.
:::

Vậy $d\omega = 0$ là điều kiện cần để có các tọa độ mà trong đó $\omega$ là $\omega_0$. @thm:darb-darboux nói rằng nó cũng là điều kiện đủ, trong mọi số chiều. Một dạng symplectic không có hình dạng địa phương, mặc dù với $n \ge 2$ nó nhiều hơn hẳn một thể tích: @sec:slin-opening cho thấy các ánh xạ tuyến tính giữ nguyên thể tích mà không giữ nguyên dạng.

## Điều gì thấy được từ xa

Mặt cầu bán kính $1$ và mặt cầu bán kính $2$ trông như nhau ở gần mỗi điểm, khi ta chỉ nhìn thấy các dạng diện tích. Nhưng các diện tích là $4\pi$ và $16\pi$, và một vi phôi đưa dạng này đến dạng kia thì giữ nguyên tổng diện tích. Vậy có các dữ liệu toàn cục. Trên một đa tạp đóng, trong chương này ta tìm thấy hai loại dữ liệu như thế. Loại thứ nhất là tôpô của đa tạp, vốn phải cho phép có một dạng symplectic đã. Loại thứ hai là lớp đối đồng điều của dạng, chứa tổng diện tích trong số chiều $2$. Với một đường các dạng trên một đa tạp đóng, lớp này là điều duy nhất có ý nghĩa (@thm:darb-moser-stability). Nói chung còn nhiều hơn thế, và phần lớn các chương sau đi tìm nó. Kích thước của một hình cầu đặt vừa vào đa tạp là một ví dụ.

::: check chk:darb-opening
1. Tìm độ cao $h_0$ để chỏm cầu $h \ge h_0$ của mặt cầu đơn vị chiếm một phần ba toàn bộ diện tích.
2. Các tọa độ $(X, Y)$ nào ở gần $0$ cho $(1 + x^2 + y^2)\, dx \wedge dy = dX \wedge dY$ với $X = x$ và $Y(x, 0) = 0$?
3. Dạng $dq_1 \wedge dp_1 + (1 + p_2^2)\, dq_2 \wedge dp_2$ trên $\mathbb{R}^4$ có đóng không? Nó có không suy biến không?
:::
