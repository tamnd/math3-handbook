---
title: Bài tập
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/exercises.md
source_hash: "c1e9e193"
translator: agent
reviewed_by: ""
---

::: exercise exr:arch-sqrt3 {level=1}
Chỉ ra bằng cách bình phương rằng $265/153 < \sqrt3 < 1351/780$. Sau đó chỉ ra rằng hai cận khác nhau đúng $1/39780$.
:::

::: exercise exr:arch-pi-width {level=1}
Viết $3\tfrac{10}{71}$ và $3\tfrac17$ dưới dạng số thập phân với sáu chữ số thập phân. Chỉ ra rằng khoảng giữa chúng có độ dài $1/497$, và rằng $3.14159$ nằm trong khoảng đó.
:::

::: exercise exr:arch-unit-segment {level=1}
Với mảnh của $y = x^2$ nằm dưới đường thẳng $y = 1$, tìm diện tích bằng một tích phân, và tìm diện tích của tam giác có các đỉnh $(-1, 1)$, $(1, 1)$ và $(0, 0)$. Sau đó chỉ ra rằng mỗi tam giác trong hai tam giác của vòng tiếp theo trong @ex:arch-segment-unit có diện tích $\frac18$.
:::

::: exercise exr:arch-finite-sum {level=1}
Kiểm tra $a + \frac{a}{4} + \frac{a}{16} + \frac13 \cdot \frac{a}{16} = \frac43 a$. Sau đó chứng minh @eq:arch-finite-sum theo một cách thứ hai: nhân tổng hữu hạn $\sum_{k=0}^n 4^{-k}$ với $1 - \frac14$.
:::

::: exercise exr:arch-sphere-surface {level=1}
Chỉ ra rằng một hình cầu bán kính $r$ có thể tích bằng hai phần ba thể tích của hình trụ của nó, và có diện tích mặt bằng hai phần ba diện tích mặt của hình trụ kể cả các đáy. Sau đó chỉ ra rằng mặt cong của hình trụ, không kể các đáy, bằng mặt của hình cầu.
:::

::: exercise exr:arch-doubling-bisector {level=2}
Chứng minh hai công thức truy hồi của @prop:arch-doubling từ @eq:arch-bisector, không dùng công thức góc chia đôi nào. Dùng $\cot(\pi/n) = n/P_n$ và $\csc(\pi/n) = n/p_n$, và quy tắc $\csc^2 - \cot^2 = 1$ tại góc $\pi/n$.
:::

::: exercise exr:arch-p96 {level=2}
Tính toán, bằng một chương trình hoặc một máy tính bỏ túi. Bắt đầu từ $P_6 = 2\sqrt3$ và $p_6 = 3$, và áp dụng @prop:arch-doubling bốn lần. Cho $P_{96}$ và $p_{96}$ với sáu chữ số thập phân, và cho độ rộng $P_{96} - p_{96}$.
:::

::: exercise exr:arch-lever-integrals {level=2}
Lấy parabol $y = 1 - x^2$ và dây cung từ $A = (-1, 0)$ tới $C = (1, 0)$. Tìm các điểm $F$, $K$ và $H$ của Method, Mệnh đề 1, các lát $s(x)$ và $t(x)$, và khoảng cách của mỗi lát tới $K$. Chỉ ra rằng các lát cân bằng, và rằng các mômen bằng nhau dưới dạng hai tích phân. Suy ra diện tích của mảnh.
:::

::: exercise exr:arch-spiral-60 {level=2}
Lấy đường xoắn ốc $r = \theta/\pi$. Chia ba góc $60^\circ$ bằng nó, như trong @prop:arch-spiral-trisect: tìm $OQ$, bán kính của đường tròn và góc của $R$. Sau đó giải thích vì sao thước kẻ và compa không tìm được điểm mà đường tròn này cắt đường xoắn ốc.
:::

::: exercise exr:arch-neusis-exists {level=2}
Cho một đường tròn có tâm $O$ và bán kính $r$, và cho $0 < \angle AOE < 135^\circ$ với $x = \angle AOE / 3$. Đặt $C$ trên tia $OD$ ngược hướng với $E$, với $OC = 2r\cos x$. Chỉ ra rằng một đường thẳng qua $C$ cắt đường tròn tại $B$ và $A$, với $B$ nằm giữa $C$ và $A$ và $BC = r$. Điều gì không còn đúng tại $135^\circ$?
:::

::: exercise exr:arch-parabola-cone {level=2}
Lấy hình nón với $\tan\alpha = \frac34$ và điểm $P$ ở khoảng cách $s = 5$ tới đỉnh hình nón. Cắt hình nón bằng mặt phẳng qua $P$ song song với một đường sinh, như trong @prop:arch-symptoms với $\varphi = \alpha$. Tìm $\ell$ trực tiếp từ phương trình của hình nón, không dùng @eq:arch-symptom. Sau đó tìm các tung độ tại $x = 5$.
:::

::: exercise exr:arch-hyperbola {level=2}
Đặt $\ell = 2b^2/a$ và $d = 2a$ trong tính chất đặc trưng của đường hypebol, $y^2 = \ell x + \frac{\ell}{d}x^2$. Chỉ ra rằng phép đổi biến $X = x + a$ cho $X^2/a^2 - y^2/b^2 = 1$.
:::

::: exercise exr:arch-fact3 {level=3}
Chứng minh sự kiện 3 của @thm:arch-circle-area: với mỗi $e > 0$ có một đa giác đều nội tiếp và một đa giác đều ngoại tiếp mà diện tích của chúng khác $C$ ít hơn $e$. Bắt đầu từ các hình vuông và nhân đôi số cạnh. Với cả hai loại đa giác, chỉ ra rằng mỗi lần nhân đôi lấy đi nhiều hơn một nửa khoảng chênh giữa đa giác và hình tròn. Sau đó dùng @lem:eucl-x1.
:::

::: exercise exr:arch-convergence {level=3}
Đặt $\theta = \pi/n$. Chỉ ra rằng $P_n - p_n = n\tan\theta\,(1 - \cos\theta)$. Với $n \ge 6$, chỉ ra rằng $P_n - p_n \le \pi^3/(\sqrt3\,n^2) < 18/n^2$. Suy ra rằng $P_n$ và $p_n$ tiến tới $\pi$.
:::

::: exercise exr:arch-multitude {level=4 source=netzsaitotchernetska2001}
Đọc, mở. Đọc Netz, Saito và Tchernetska [@netzsaitotchernetska2001, pp. 25-26] và Method, Mệnh đề 14 trong bản dịch của Heath [@heath1912, from p. 43]. Viết ra điều mà lập luận cần từ cụm từ “bằng nhau về số lượng”. Sau đó viết ra điều mà một người đọc hiện đại có thể thêm vào, và văn bản ủng hộ những điều thêm vào nào trong số đó.
:::

## Cùng trao đổi

1. Archimedes nói rằng đòn bẩy “đã cho một kiểu dấu hiệu” và không cho chứng minh. Một máy tính tính một tích phân tới hai mươi chữ số thập phân cũng cho một dấu hiệu. Điều gì sẽ biến một trong hai thứ đó thành một chứng minh?
2. Heath viết rằng mọi nhà nghiên cứu có thẩm quyền đều gán ba cái tên cho Apollonius, nhưng từ chỉ đường elip có ở ba chỗ trong các bản chép tay của Archimedes, người sống trước ông. Heath quyết định rằng từ đó không thuộc về chỗ ấy. Bạn sẽ muốn thấy gì trước khi đồng ý với ông, và một cuốn sách lịch sử nên phát biểu một sự kiện như thế như thế nào?
3. Trước năm 1906, không ai đọc được Method. Chúng ta sẽ tin gì về cách Archimedes tìm ra các kết quả của ông nếu bản viết đè vẫn bị mất?
