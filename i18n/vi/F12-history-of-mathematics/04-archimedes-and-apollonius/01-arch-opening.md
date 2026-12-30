---
title: Một mảnh parabol
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/01-arch-opening.md
source_hash: "b4b9db84"
translator: agent
reviewed_by: ""
---

Cắt parabol $y = x^2$ bằng một dây cung. Dây cung và cung nằm dưới nó giới hạn một *mảnh parabol*. Trong bản dịch của Heath, Mệnh đề 24 trong tác phẩm Quadrature of the Parabola của Archimedes viết [@heath1897, p. 251]:

> “Mọi mảnh được giới hạn bởi một parabol và một dây cung Qq đều bằng bốn phần ba tam giác có cùng đáy với mảnh đó và có chiều cao bằng nó.”

Tam giác có dây cung làm đáy. Đỉnh thứ ba của nó là điểm của cung nằm xa dây cung nhất, tức là điểm tại đó tiếp tuyến song song với dây cung.

## Kiểm tra bằng một tích phân

Cho dây cung nối $(a, a^2)$ và $(b, b^2)$ với $a < b$. Dây cung là đường thẳng $y = (a + b)x - ab$, và trên $[a, b]$ nó nằm trên parabol, vì $(a + b)x - ab - x^2 = (x - a)(b - x) \ge 0$. Theo định lý cơ bản của giải tích (@thm:ftc-second), mảnh parabol có diện tích
$$ S = \int_a^b (x - a)(b - x)\, dx = \frac{(b - a)^3}{6}. $$ {#eq:arch-segment-integral}
Tiếp tuyến $y = 2mx - m^2$ tại $x = m$ song song với dây cung khi $2m = a + b$. Vậy đỉnh thứ ba là $P = (m, m^2)$ với $m = (a + b)/2$. Khoảng cách theo phương thẳng đứng từ $P$ lên tới dây cung là $(m - a)(b - m) = (b - a)^2/4$. Diện tích tam giác bằng một nửa tích của khoảng cách thẳng đứng này với bề rộng nằm ngang $b - a$, nên
$$ T = \frac{1}{2}(b - a) \cdot \frac{(b - a)^2}{4} = \frac{(b - a)^3}{8}, \qquad \frac{S}{T} = \frac{8}{6} = \frac{4}{3}. $$
Với dây cung trên $y = 1$ ta có $a = -1$ và $b = 1$, nên $T = 1$ và $S = 4/3$. @fig:arch-parabola-segment cho thấy trường hợp này.

## Hai câu hỏi

Tích phân cho đáp số trong vài dòng, nhưng Archimedes không có tích phân. Vậy ta đặt hai câu hỏi, và chính Archimedes cũng tách riêng hai câu hỏi đó. Ông đã tìm ra tỉ số $4/3$ như thế nào? Ông đã chứng minh nó như thế nào?

Câu trả lời của ông cho câu hỏi thứ nhất nằm trong một bức thư gửi Eratosthenes, tác phẩm Method. Ở đó ông cân các lát mỏng của mảnh parabol với các lát của một tam giác trên một đòn bẩy. Sau đó ông nói rằng cách tìm này không được coi là một chứng minh (@sec:arch-method). Câu trả lời của ông cho câu hỏi thứ hai là chứng minh của Mệnh đề 24. Chứng minh này lấp đầy mảnh parabol bằng các tam giác, cộng một tổng hữu hạn và loại bỏ “lớn hơn” và “nhỏ hơn” bằng phương pháp vét cạn (@sec:arch-quadrature).

Chương này đọc Archimedes theo cách đó, với một phỏng đoán và một chứng minh cho mỗi kết quả. @sec:arch-texts kể các tác phẩm của ông đã đến với chúng ta như thế nào. @sec:arch-circle bàn về hình tròn và số $\pi$, và @sec:arch-spiral bàn về đường xoắn ốc và phép chia ba một góc. @sec:arch-apollonius và @sec:arch-tools chuyển sang Apollonius và các đường cônic, và @sec:arch-transmission hỏi việc các văn bản còn lại cho phép ta nói những gì.

::: check chk:arch-opening

1. Tìm diện tích của mảnh parabol của $y = x^2$ bị dây cung từ $(0, 0)$ tới $(2, 4)$ cắt ra, và diện tích tam giác của nó.
2. Vì sao điểm của cung nằm xa dây cung nhất là điểm tại đó tiếp tuyến song song với dây cung?
3. Chỉ ra rằng $(a + b)x - ab - x^2 = (x - a)(b - x)$.
:::
