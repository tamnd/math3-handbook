---
title: "Diện tích như một hàm số"
source: content/S24-precalculus/10-area-rectangles/05-are-area-function.md
source_hash: "da3b12cf"
translator: agent
reviewed_by: ""
---

Cho đến giờ đoạn $[a, b]$ cố định, và diện tích là một số. Bây giờ giữ đầu mút trái $a$ cố định và cho đầu mút phải di chuyển. Khi đó diện tích phụ thuộc vào đầu mút phải, và nó trở thành một hàm số. Hàm số này ẩn chứa sự kiện sâu sắc nhất của chương: hệ số góc của nó là độ cao của đường cong.

## Hàm diện tích

::: definition def:are-area-function (Hàm diện tích)
Cho $f$ là một hàm số trên một khoảng chứa $a$. **Hàm diện tích** của $f$ từ $a$ là hàm số $A$ có giá trị $A(x)$, với $x \ge a$, là diện tích có dấu giữa đồ thị của $f$ và trục $x$ từ $a$ đến $x$. Ta đặt $A(a) = 0$.
:::

Ta viết biến của $f$ là $t$ khi vẽ nó, và giữ chữ $x$ cho đầu mút phải di động, như trong @fig:are-area-function. Các mục trước cho ngay hàm diện tích của nhiều hàm số.

| $f(t)$ | điểm đầu $a$ | $A(x)$ | lý do |
|---|---|---|---|
| $c$ (một hằng số $\ge 0$) | 0 | $cx$ | một hình chữ nhật |
| $t$ | 0 | $\frac{x^2}{2}$ | một tam giác |
| $t^2$ | 0 | $\frac{x^3}{3}$ | @thm:are-powers |
| $t^3$ | 0 | $\frac{x^4}{4}$ | @thm:are-powers |
| $\frac1t$ | 1 | $\ln x$ | @sec:are-sums |
| $9.8\,t$ | 0 | $4.9\,x^2$ | @ex:are-galileo |

Với một vận tốc, hàm diện tích từ lúc xuất phát là độ thay đổi vị trí tính đến thời điểm $x$. Vậy hàm diện tích của một vận tốc là vị trí, đo từ điểm xuất phát. Với một lưu lượng chảy, nó là thể tích trong bể. Một hàm diện tích là một tổng tích lũy, như số đọc của đồng hồ đo quãng đường.

::: figure fig:are-area-function {fig=s24-are-area-function width=0.8}
Bên trái, miền dưới $f(t) = t^2$ từ 0 đến $x$, có diện tích $A(x) = \frac{x^3}{3}$. Bên phải, đồ thị của $A$ với đường thẳng tiếp xúc với nó tại $x = 1$. Đường thẳng đó có hệ số góc 1, tức là $f(1)$.
:::

## Hệ số góc của hàm diện tích

Hãy nhìn lại bảng: hàm diện tích của $t^2$ là $\frac{x^3}{3}$, và của $t^3$ là $\frac{x^4}{4}$. Ở chỗ $f$ lớn, $A$ tăng nhanh, và ở chỗ $f$ nhỏ, $A$ tăng chậm. Ở chỗ $f$ âm, $A$ đi xuống. Tại $x$, $A$ tăng nhanh đến mức nào? Dời đầu mút phải từ $x$ đến $x + h$, với một $h > 0$ nhỏ. Diện tích tăng thêm một dải mỏng của miền từ $x$ đến $x + h$, và dải này gần như một hình chữ nhật có chiều cao $f(x)$ và độ rộng $h$:
$$ A(x + h) - A(x) \approx f(x)\,h, \qquad \text{nên} \qquad \frac{A(x + h) - A(x)}{h} \approx f(x). $$
Vế trái là hệ số góc của dây cung của đồ thị $A$ từ $x$ đến $x + h$, như trong @sec:sec-average-rate. Định lý tiếp theo làm cho chữ “gần như” trở nên chính xác với một $f$ đồng biến.

::: theorem thm:are-slope-height (Hệ số góc của diện tích là độ cao)
Cho $f \ge 0$ đồng biến trên một khoảng, cho $A$ là hàm diện tích của nó từ $a$, và cho $x$ và $x + h$ nằm trong khoảng đó, với $h > 0$. Khi đó
$$ f(x) \le \frac{A(x + h) - A(x)}{h} \le f(x + h). $$
Vậy nếu $f(x + h)$ tiến gần $f(x)$ tùy ý khi $h$ co lại thì hệ số góc của dây cung của $A$ từ $x$ đến $x + h$ dần tới $f(x)$.
:::

::: proof
Hiệu $A(x + h) - A(x)$ là diện tích của dải của miền từ $x$ đến $x + h$. Đây là @prop:are-between với một dải: dải nằm giữa hình chữ nhật có chiều cao $f(x)$ và hình chữ nhật có chiều cao $f(x + h)$, cả hai có độ rộng $h$. Vậy $f(x)\,h \le A(x + h) - A(x) \le f(x + h)\,h$. Chia cho $h > 0$. Với khẳng định thứ hai, lấy $h = \frac1n$. Thương bị kẹp giữa $f(x)$ và $f\big(x + \frac1n\big)$, nên theo @thm:sql-squeeze nó dần tới $f(x)$ mỗi khi $f\big(x + \frac1n\big) \to f(x)$.
:::

Điều đó cũng đúng với một $f$ nghịch biến, với các bất đẳng thức đổi chiều, và với $h < 0$. Với các hàm số của cuốn sách này, điều kiện về $f(x + h)$ được thỏa mãn. Một hàm số có đồ thị nhảy vọt thì phá vỡ nó, và N1 nghiên cứu điều kiện này dưới tên gọi tính liên tục.

::: example ex:are-cube-slope (Hệ số góc của x lập phương chia 3)
Với $A(x) = \frac{x^3}{3}$, hàm diện tích của $t^2$, hệ số góc của dây cung là
$$ \frac{A(x + h) - A(x)}{h} = \frac{(x + h)^3 - x^3}{3h} = \frac{3x^2 h + 3x h^2 + h^3}{3h} = x^2 + xh + \frac{h^2}{3}. $$
Khi $h = \frac1n \to 0$, nó dần tới $x^2 = f(x)$, đúng như @thm:sec-power dự đoán. Tại $x = 1$ hệ số góc là 1, và @fig:are-area-function thể hiện điều đó bằng đường thẳng tiếp xúc với đồ thị của $A$ tại $\left(1, \frac13\right)$.
:::

## Diện tích từ hệ số góc

Định lý có tác dụng theo cả hai chiều. Nó tính hệ số góc từ diện tích, và nó cũng tính diện tích từ hệ số góc. Giả sử ta tìm hàm diện tích của một $f$ nào đó, và ta đoán được một hàm số $G$ có hệ số góc tại mọi $x$ là $f(x)$. Khi đó hàm diện tích $A$ và hàm đoán $G$ có cùng hệ số góc ở mọi nơi. Hai hàm số có cùng hệ số góc ở mọi nơi thì sai khác nhau một hằng số, một sự kiện mà N1 chứng minh. Vì $A(a) = 0$,
$$ A(x) = G(x) - G(a), \qquad \text{và diện tích từ } a \text{ đến } b \text{ là } G(b) - G(a). $$

::: example ex:are-fourth-power (Diện tích dưới t mũ bốn)
Đoán $G(x) = \frac{x^5}{5}$ cho $f(t) = t^4$. Hệ số góc của dây cung của nó là
$$ \frac{(x + h)^5 - x^5}{5h} = x^4 + 2x^3 h + 2x^2 h^2 + x h^3 + \frac{h^4}{5}, $$
theo định lý nhị thức, và nó dần tới $x^4$ khi $h \to 0$. Vậy diện tích dưới $t^4$ từ 1 đến 2 là $\frac{32}{5} - \frac15 = \frac{31}{5} = 6.2$. Một tổng điểm giữa với mười dải cho $6.1883$, khớp với kết quả đó.
:::

Đây là mối liên hệ giữa hai câu hỏi của Chương 9 và của chương này. Chương 9 hỏi hệ số góc của một đường cong, và chương này hỏi diện tích dưới nó. Định lý nói rằng hai câu hỏi ngược nhau: hệ số góc của hàm diện tích là hàm số ban đầu. Giải tích được xây dựng trên mối liên hệ này, và N1 chứng minh nó trong trường hợp tổng quát nhất.

::: pitfall pit:are-start (Điểm đầu có ý nghĩa)
Hàm diện tích phụ thuộc vào điểm đầu của nó. Hàm diện tích của $t$ từ 0 là $\frac{x^2}{2}$, còn từ 2 thì nó là $\frac{x^2}{2} - 2$. Cả hai có hệ số góc $x$ tại $x$. Các điểm đầu khác nhau cho các hàm số sai khác nhau một hằng số, và hiệu đó là diện tích giữa hai điểm đầu. Khi bạn tính một diện tích bằng $G(b) - G(a)$, mọi hàm đoán $G$ có đúng hệ số góc đều dùng được, vì hằng số triệt tiêu.
:::

::: check chk:are-area-function
1. Viết hàm diện tích của $f(t) = 3$ từ $a = 1$, và của $f(t) = 2t$ từ $a = 0$.
2. Dùng bảng để tìm diện tích dưới $t^3$ từ 2 đến 3.
3. Tính hệ số góc của dây cung của $A(x) = \frac{x^2}{2}$ từ $x$ đến $x + h$, và giới hạn của nó khi $h \to 0$.
4. Hàm diện tích của một vận tốc $v$ từ 0 là $A(x) = 3x^2 - x^3$ với $0 \le x \le 3$. Vật ở đâu tại $x = 2$? Tại $x = 2$ nó có đang tiến không?
:::
