---
title: "Hoàn thành bình phương"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/02-cs-completing.md
source_hash: "16660157"
translator: agent
reviewed_by: ""
---

Mục 1 đã giải $(x + h)^2 = k$. Hầu hết các phương trình không có sẵn dạng này. Phương trình $x^2 + 6x = 7$ có một $x^2$ và một $x$, và không có bình phương của một biểu thức trong ngoặc. Bây giờ ta học cách tạo ra một bình phương như vậy.

## Góc còn thiếu

Lấy một tấm hình vuông cạnh $x$ và sáu dải $x$ nhân 1. Diện tích của chúng là $x^2 + 6x$. Đặt ba dải dọc theo cạnh phải của hình vuông và ba dải dọc theo cạnh trên (@fig:cs-tiles). Kết quả gần là một hình vuông cạnh $x + 3$. Chỉ còn thiếu góc, và góc là một hình vuông $3$ nhân $3$.

::: figure fig:cs-tiles {fig=s15-cs-tiles width=0.8}
(a) Các tấm của $x^2 + 6x$: một hình vuông cạnh $x$, ba dải bên phải và ba dải bên trên. Góc $3$ nhân $3$ để trống. (b) Chín hình vuông đơn vị lấp đầy góc, và các tấm tạo thành một hình vuông cạnh $x + 3$. Vậy $x^2 + 6x + 9 = (x + 3)^2$.
:::

Với chín hình vuông đơn vị ở góc, các tấm tạo thành một hình vuông cạnh $x + 3$:
$$ x^2 + 6x + 9 = (x + 3)^2. $$
Vậy $x^2 + 6x + 9$ là một [[perfect-square-trinomial|tam thức chính phương]], như ở Chương 5. Không có chín hình vuông đơn vị, diện tích ít hơn 9:
$$ x^2 + 6x = (x + 3)^2 - 9. $$
Đây là đẳng thức ta cần. Nó biến $x^2 + 6x$ thành bình phương của một biểu thức trong ngoặc trừ đi một số. Số 3 là một nửa của 6, và $9 = 3^2$.

Với một hệ số $b$ tổng quát, cắt $bx$ thành hai dải $\frac{b}{2}$ nhân $x$. Đặt một dải bên phải và một dải bên trên. Góc còn thiếu là một hình vuông cạnh $\frac{b}{2}$, có diện tích $\left(\frac{b}{2}\right)^2$.

::: definition def:cs-complete (Phương pháp hoàn thành bình phương)
**Phương pháp hoàn thành bình phương** là bước viết $x^2 + bx$ thành bình phương của một biểu thức trong ngoặc trừ đi một số:
$$ x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \left(\frac{b}{2}\right)^2. $$
Số được thêm vào, $\left(\frac{b}{2}\right)^2$, là bình phương của một nửa hệ số của $x$.
:::

Ta cũng nói rằng ta *hoàn thành bình phương* trong $x^2 + bx$, hoặc trong $x^2 + bx + c$ khi có hạng tử tự do. Hình vẽ cần $b > 0$ và $x > 0$, vì độ dài là số dương. Đại số thì đúng với mọi số, và bây giờ ta chứng minh điều đó.

::: theorem thm:cs-complete (Hoàn thành bình phương)
Với mọi số $b$ và $x$,
$$ x^2 + bx = \left(x + \frac{b}{2}\right)^2 - \frac{b^2}{4}. $$
Vậy với mọi số $b$, $c$ và $x$,
$$ x^2 + bx + c = \left(x + \frac{b}{2}\right)^2 + c - \frac{b^2}{4}. $$ {#eq:cs-complete}
:::

::: proof
| Bước | Lý do |
|---|---|
| $\left(x + \frac{b}{2}\right)^2 = x^2 + 2 \cdot x \cdot \frac{b}{2} + \left(\frac{b}{2}\right)^2$ | bình phương của một tổng (@thm:sp-square-sum) |
| $= x^2 + bx + \frac{b^2}{4}$ | $2 \cdot \frac{b}{2} = b$ và $\left(\frac{b}{2}\right)^2 = \frac{b^2}{4}$ |
| $\left(x + \frac{b}{2}\right)^2 - \frac{b^2}{4} = x^2 + bx$ | trừ $\frac{b^2}{4}$ ở cả hai vế |
| $x^2 + bx + c = \left(x + \frac{b}{2}\right)^2 + c - \frac{b^2}{4}$ | cộng $c$ vào cả hai vế |
:::

Chứng minh chỉ có hai dòng, và nó đúng với $b$ âm và với phân số. Để kiểm tra một bình phương đã hoàn thành, hãy khai triển nó: kết quả phải là đa thức ban đầu.

::: example ex:cs-complete
(a) $x^2 + 8x$. Một nửa của 8 là 4, và $4^2 = 16$. Vậy $x^2 + 8x = (x + 4)^2 - 16$.

(b) $x^2 - 10x + 3$. Một nửa của $-10$ là $-5$, và $(-5)^2 = 25$. Vậy $x^2 - 10x + 3 = (x - 5)^2 - 25 + 3 = (x - 5)^2 - 22$.

(c) $x^2 + 5x$. Một nửa của 5 là $\frac{5}{2}$, và $\left(\frac{5}{2}\right)^2 = \frac{25}{4}$. Vậy $x^2 + 5x = \left(x + \frac{5}{2}\right)^2 - \frac{25}{4}$.

(d) $x^2 - x + 1$. Một nửa của $-1$ là $-\frac{1}{2}$, và $\left(-\frac{1}{2}\right)^2 = \frac{1}{4}$. Vậy $x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4}$.

Kiểm tra (b): $(x - 5)^2 - 22 = x^2 - 10x + 25 - 22 = x^2 - 10x + 3$.
:::

Khi $b$ lẻ, các dải có chiều rộng $\frac{b}{2}$, không phải là một số nguyên. Hình vẽ không thay đổi (@fig:cs-odd). Góc là một hình vuông cạnh $\frac{5}{2}$ và diện tích $\frac{25}{4} = 6\frac{1}{4}$, và sáu hình vuông đơn vị cùng một phần tư hình vuông đơn vị lấp đầy nó.

::: figure fig:cs-odd {fig=s15-cs-odd width=0.55}
Hoàn thành bình phương trong $x^2 + 5x$. Hai dải $\frac{5}{2}$ nhân $x$ được đặt ở hai cạnh của hình vuông cạnh $x$. Góc có cạnh $\frac{5}{2}$ và diện tích $\frac{25}{4}$, nên $x^2 + 5x + \frac{25}{4} = \left(x + \frac{5}{2}\right)^2$.
:::

## Trở lại với al-Khwarizmi

Bây giờ ta giải phương trình ở phần mở đầu bằng đại số. Trong $x^2 + 10x = 39$, một nửa của 10 là 5, nên ta cộng $5^2 = 25$ vào cả hai vế:
$$ x^2 + 10x + 25 = 39 + 25, \quad\text{nên}\quad (x + 5)^2 = 64. $$
Theo @prop:cs-shifted-square, $x + 5 = 8$ hoặc $x + 5 = -8$. Vậy $x = 3$ hoặc $x = -13$.

Al-Khwarizmi chỉ đưa ra nghiệm dương $x = 3$. Vào thời của ông, một nghiệm là một độ dài hoặc một số tiền, và người ta không chấp nhận số âm. Hình vẽ của chính ông hơi khác hình vẽ của ta [@oconnor1999a]. Ông cắt $10x$ thành bốn dải $\frac{10}{4} = 2\frac{1}{2}$ nhân $x$ và đặt mỗi dải ở một cạnh của hình vuông (@fig:cs-four-strips). Khi đó thiếu bốn góc, mỗi góc có diện tích $\left(2\frac{1}{2}\right)^2 = 6\frac{1}{4}$, nên tổng cộng là 25. Hình vuông đã hoàn thành có diện tích $39 + 25 = 64$ và cạnh 8. Cạnh của nó cũng bằng $x + 2\frac{1}{2} + 2\frac{1}{2} = x + 5$, nên $x = 3$.

::: figure fig:cs-four-strips {fig=s15-cs-four-strips width=0.55}
Hình vẽ của al-Khwarizmi cho $x^2 + 10x = 39$. Mỗi cạnh của hình vuông có một dải $2\frac{1}{2}$ nhân $x$. Bốn góc $2\frac{1}{2}$ nhân $2\frac{1}{2}$ có tổng diện tích 25. Hình vuông lớn có diện tích $39 + 25 = 64$ và cạnh $x + 5 = 8$.
:::

Hai hình vẽ cho cùng một diện tích thêm vào là 25. Trong cả hai, diện tích thêm vào là bình phương của một nửa hệ số của $x$: bốn góc cạnh $\frac{b}{4}$ có diện tích $4 \cdot \frac{b^2}{16} = \frac{b^2}{4}$.

::: pitfall pit:cs-one-side
Khi hoàn thành bình phương trong một phương trình, ta phải thêm số đó vào cả hai vế. Từ $x^2 + 6x = 7$, bước $(x + 3)^2 = 7$ là sai: vế trái đã tăng thêm 9, nên vế phải cũng phải tăng thêm 9. Bước đúng là $(x + 3)^2 = 16$, cho $x = 1$ hoặc $x = -7$.
:::

::: pitfall pit:cs-half
Số trong ngoặc là một nửa của $b$, chứ không phải $b$. Bình phương $(x + 6)^2 = x^2 + 12x + 36$ hoàn thành $x^2 + 12x$, chứ không phải $x^2 + 6x$. Và số được thêm vào là $\left(\frac{b}{2}\right)^2$, chứ không phải $\frac{b}{2}$ hay $b^2$. Kiểm tra bằng khai triển sẽ tìm ra cả hai lỗi.
:::

## Hoàn thành bình phương với dấu trừ

Khi $b$ âm, hình vẽ cắt bớt thay vì thêm vào. Lấy hình vuông cạnh $x$, với $x > 3$, và xét $x^2 - 6x + 9 = (x - 3)^2$ (@fig:cs-minus). Cắt một dải rộng 3 ở cạnh phải và một dải rộng 3 ở cạnh trên. Mỗi dải có diện tích $3x$. Hai dải chồng lên nhau ở một góc $3$ nhân $3$, nên cùng nhau chúng phủ $3x + 3x - 9 = 6x - 9$. Phần còn lại là một hình vuông cạnh $x - 3$:
$$ (x - 3)^2 = x^2 - (6x - 9) = x^2 - 6x + 9. $$

::: figure fig:cs-minus {fig=s15-cs-minus width=0.55}
Hình vuông cạnh $x$ bị cắt bỏ hai dải rộng 3. Hai dải chồng lên nhau ở một góc $3$ nhân $3$, góc này bị cắt bỏ hai lần. Vậy $(x - 3)^2 = x^2 - 6x + 9$: $+9$ đặt lại góc đã bị lấy đi hai lần.
:::

Đại số của @thm:cs-complete bao gồm trường hợp này với $b = -6$: $x^2 - 6x = (x - 3)^2 - 9$. Với các số, $x = 10$ cho $100 - 60 = 40$ ở vế trái và $49 - 9 = 40$ ở vế phải.

## Hoàn thành bình phương với các chữ khác

Chữ $x$ không có vai trò gì đặc biệt. Định lý đúng với mọi chữ, và cả khi một biểu thức đứng ở chỗ của $x$. Sau đây là hai cách dùng điều này.

::: example ex:cs-letters
(a) $t^2 - 3t = \left(t - \frac{3}{2}\right)^2 - \frac{9}{4}$.

(b) $x^2 + 4xy$. Xem $y$ như một số. Khi đó $b = 4y$, một nửa của nó là $2y$, và $x^2 + 4xy = (x + 2y)^2 - 4y^2$.

(c) $x^4 + 6x^2 + 5$. Đặt $u = x^2$. Khi đó $u^2 + 6u + 5 = (u + 3)^2 - 4$, nên $x^4 + 6x^2 + 5 = \left(x^2 + 3\right)^2 - 4$.

(d) $4x^2 + 12x$. Ở đây $4x^2 = (2x)^2$ và $12x = 6 \cdot (2x)$. Đặt $u = 2x$. Khi đó $u^2 + 6u = (u + 3)^2 - 9$, nên $4x^2 + 12x = (2x + 3)^2 - 9$.
:::

Ở (c), bình phương đã hoàn thành còn phân tích tiếp được thành nhân tử, vì $4 = 2^2$: $\left(x^2 + 3\right)^2 - 2^2 = \left(x^2 + 1\right)\left(x^2 + 5\right)$. Hoàn thành bình phương đôi khi là một con đường dẫn tới phân tích thành nhân tử. @exr:cs-quartic dùng con đường này cho một đa thức mà các phương pháp của Chương 5 không phân tích được thành nhân tử.

::: check chk:cs-completing
1. Hoàn thành bình phương: (a) $x^2 + 12x$ (b) $x^2 - 4x + 7$ (c) $x^2 + 3x - 1$.
2. Phải cộng thêm số nào vào $x^2 - 14x$ để được một đa thức chính phương? Hãy viết bình phương đó.
3. Giải $x^2 + 8x = 20$ bằng phương pháp hoàn thành bình phương.
4. Một học sinh viết $x^2 - 6x = (x - 6)^2 - 36$. Hãy tìm lỗi bằng một giá trị của $x$.
:::
