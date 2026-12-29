---
title: Phương pháp giả định, hình chóp cụt và hình tròn
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/08-meso-false-position.md
source_hash: "fbfc98eb"
translator: agent
reviewed_by: ""
---

Ba bài toán Ai Cập khép lại phần toán học của chương. Mỗi bài có một quy tắc mà ta chứng minh được, và mỗi bài đặt ra một câu hỏi mà văn bản không trả lời.

## Phương pháp giả định một lần

Bài toán 24 của cuộn giấy cói Rhind bắt đầu: “Một lượng mà phần thứ bảy của nó được cộng vào nó thì thành 19” [@peet1923, p. 61]. Người chép lấy số thử 7, có phần thứ bảy là 1, và được $7 + 1 = 8$. Rồi ông chia 19 cho 8, được $2 + 1/4 + 1/8$, và nhân với 7. Đáp số là $16 + 1/2 + 1/8$. Phép chứng minh là một phép kiểm tra: một phần bảy là $2 + 1/4 + 1/8$, và tổng là 19 (p. 61). Peet gọi phương pháp này là một “giả định sai” theo sau là một phép tính tỉ lệ (p. 60).

Theo ngôn ngữ hiện đại, ta giải $f(x) = c$. **Phương pháp giả định một lần** lấy một giá trị đoán $g$, tính $f(g)$, và cho đáp số $g \cdot c/f(g)$. Ở đây $f(x) = x + x/7$, $g = 7$ và $c = 19$.

::: proposition prop:meso-false-position (Khi nào phương pháp giả định một lần cho kết quả đúng) {lean="none: a fact about linear functions used for one historical method"}
Cho $f(x) = kx + m$ với $k \ne 0$, và cho $c$ là một số. Nếu $m = 0$, thì với mọi giá trị đoán $g \ne 0$, số $g c/f(g)$ là nghiệm của $f(x) = c$. Nếu $m \ne 0$, thì một giá trị đoán $g$ với $f(g) \ne 0$ cho nghiệm chỉ khi $g$ đã là nghiệm.
:::

::: proof
Cho $m = 0$. Khi đó $f(g) = kg \ne 0$ và $f(gc/(kg)) = k \cdot c/k = c$.

Cho $m \ne 0$. Nghiệm là $x^* = (c - m)/k$. Viết $x_g = gc/(kg + m)$. Khi đó $x_g = x^*$ có nghĩa là $gck = (c - m)(kg + m)$. Khai triển vế phải thành $ckg + cm - mkg - m^2$. Phương trình trở thành $0 = m(c - kg - m)$. Vì $m \ne 0$, điều này nói rằng $kg = c - m$, tức là $g = x^*$.
:::

Với $x + 1 = 3$, giá trị đoán 1 cho $1 \cdot 3/2 = 3/2$, nhưng nghiệm là 2. Các bài toán 24 và 25 của cuộn giấy cói đều có dạng $kx = c$ (p. 61). Phương pháp giả định hai lần, với hai giá trị đoán, cũng giải được $kx + m = c$, nhưng đó là một phương pháp khác.

## Hình chóp cụt của cuộn giấy cói Moscow

Touraeff công bố bài toán của cuộn giấy cói Moscow vào năm 1917. Trong bản dịch của ông, người chép bình phương 4 được 16, nhân đôi 4 được 8, bình phương 2 được 4, và cộng chúng lại được 28. Ông lấy một phần ba của 6, tức là 2, và lấy 28 hai lần. “Đây là 56. Bạn sẽ thấy nó đúng.” [@touraeff1917, p. 101]. Touraeff thấy rằng các bước theo đúng công thức của chúng ta cho thể tích của một hình chóp cụt, với đáy là hình vuông cạnh 4, mặt trên là hình vuông cạnh 2 và chiều cao 6 (@fig:meso-frustum). Ông không thấy được người chép đã đi đến diện tích trung bình nhân $\sqrt{4 \cdot 16} = 8$ như thế nào, và viết rằng “điều đó chỉ có thể là bằng kinh nghiệm” (p. 101).

Peet thêm vào một mối nghi ngờ. Lời giải đúng nếu 6 là chiều cao thẳng đứng, nhưng từ đó có thể có nghĩa là chiều cao xiên của hình. “Với bằng chứng hiện có, chúng ta không có cách nào quyết định điều này” [@peet1923, p. 93]. Một bản tiền ấn phẩm gần đây (chưa được bình duyệt) gọi văn bản này là bài toán 14. Nó gợi ý rằng những người chép đã cắt ba bản sao của hình chóp cụt thành ba hình hộp, như Lưu Huy đã làm khoảng 2000 năm sau [@siegmundschultze2022]. Tác giả của nó nói rằng ông không phải là chuyên gia và lập luận từ các nguồn thứ cấp.

::: figure fig:meso-frustum {fig=f12-meso-frustum width=0.5}
Một hình chóp cụt có cạnh đáy $a$, cạnh mặt trên $b$ và chiều cao $h$. Các cạnh bên xiên của nó gặp nhau tại đỉnh của một hình chóp có chiều cao $H$. Trong bài toán Moscow, $a = 4$, $b = 2$, $h = 6$ và $H = 12$.
:::

::: proposition prop:meso-frustum (Thể tích của hình chóp cụt) {lean="none: a volume formula proved from the volume of a pyramid in school geometry"}
Một mặt phẳng song song với đáy cắt một hình chóp có đáy là hình vuông cạnh $a$. Phần nằm giữa đáy và mặt phẳng là một hình chóp cụt có mặt trên là hình vuông cạnh $b$, trong đó $0 < b < a$, và chiều cao $h$. Thể tích của nó là
$$ V = \frac{h}{3}\left(a^2 + ab + b^2\right). $$ {#eq:meso-frustum}
:::

::: proof
Gọi $H$ là chiều cao của hình chóp. Mặt phẳng cắt ra một hình chóp nhỏ hơn có chiều cao $H - h$. Phép vị tự có tâm tại đỉnh và tỉ số $(H - h)/H$ biến đáy thành mặt trên, nên $b = a(H - h)/H$. Do đó $H = ah/(a - b)$ và $H - h = bh/(a - b)$. Theo @thm:cone-pyramid-volume, hình chóp cụt có thể tích
$$ \begin{aligned} V &= \frac{1}{3} a^2 H - \frac{1}{3} b^2 (H - h) = \frac{h}{3} \cdot \frac{a^3 - b^3}{a - b} \\ &= \frac{h}{3}\left(a^2 + ab + b^2\right). \end{aligned} $$
Bước cuối dùng $a^3 - b^3 = (a - b)(a^2 + ab + b^2)$.
:::

Với $a = 4$, $b = 2$ và $h = 6$, @eq:meso-frustum cho $2 \cdot 28 = 56$, đúng theo thứ tự các bước của cuộn giấy cói. Công thức chứng minh rằng quy tắc là đúng. Nó không cho ta biết những người chép đã tìm ra quy tắc như thế nào.

## Hình tròn của Rhind 50

Bài toán 50 viết: “Phương pháp tính một mảnh đất hình tròn có đường kính 9 khet. Diện tích đất của nó là bao nhiêu? Bạn phải trừ đi một phần chín của nó, tức là 1; còn lại 8.” [@peet1923, p. 90]. Rồi người chép nhân 8 với 8 và được 64. Vậy quy tắc là $A = (d - d/9)^2 = (8d/9)^2$ (@fig:meso-rhind50).

::: figure fig:meso-rhind50 {fig=f12-meso-rhind50 width=0.45}
Một hình tròn đường kính 9 và một hình vuông cạnh 8 có cùng tâm. Hình tròn có diện tích $81\pi/4 \approx 63.62$, và hình vuông có diện tích 64.
:::

Diện tích thật là $\pi d^2/4$. Hai giá trị bằng nhau nếu $\pi = 4 \cdot 64/81 = 256/81 = 3.1605$. Giá trị này lớn hơn $\pi$ là 0.60%, và Peet đánh giá quy tắc là một phép xấp xỉ tốt (p. 21). Văn bản không đưa ra lý do nào cho phần chín.

::: check chk:meso-false-position

1. Rhind 25 hỏi một lượng mà khi cộng nửa của nó vào nó thì được 16 (p. 61). Giải bài toán bằng phương pháp giả định với giá trị đoán 2.
2. Đặt $b = 0$ rồi $b = a$ trong @eq:meso-frustum. Bạn được những khối nào?
3. Một người chép trừ đi một phần mười của đường kính rồi bình phương. Quy tắc này ngầm cho giá trị nào của $\pi$?
:::
