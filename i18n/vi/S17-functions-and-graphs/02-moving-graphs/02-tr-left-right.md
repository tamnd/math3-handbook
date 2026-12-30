---
title: "Sang trái và sang phải"
source: content/S17-functions-and-graphs/02-moving-graphs/02-tr-left-right.md
source_hash: "bc653d31"
translator: agent
reviewed_by: ""
---

Một chiếc đèn bật lúc 12 giờ trưa, và nhiệt độ của nó theo một hàm số $T(t)$, với $t$ là số giờ sau 12 giờ trưa. Ngày hôm sau, chiếc đèn bật lúc 3 giờ chiều. Lúc 5 giờ chiều, nó đã sáng được 2 giờ, nên nhiệt độ của nó là $T(2)$. Tại thời điểm $t$ giờ sau 12 giờ trưa, nó đã sáng được $t - 3$ giờ, và nhiệt độ của nó là $T(t - 3)$. Mọi sự kiện của ngày đầu tiên đều xảy ra muộn hơn 3 giờ. Trên trục thời gian, đồ thị dịch sang phải 3 đơn vị, mặc dù công thức trừ đi 3. Mục này giải thích dấu đó.

## Thay đổi đầu vào trước cỗ máy

Cho $h$ là một số, và đặt $g(x) = f(x - h)$. Cỗ máy $g$ trước hết trừ $h$ khỏi đầu vào, rồi cho $f$ chạy. Vậy $g$ nhận $x$ khi và chỉ khi $f$ nhận $x - h$. Tập xác định của $g$ là tập các số $a + h$ với $a$ thuộc tập xác định của $f$.

::: theorem thm:tr-horizontal (Phép tịnh tiến theo phương ngang)
Cho $f$ là một hàm số, $h$ là một số, và $g(x) = f(x - h)$ với mọi $x$ mà $x - h$ thuộc tập xác định của $f$. Khi đó một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm $(a + h, b)$ nằm trên đồ thị của $g$. Vậy đồ thị của $g$ là đồ thị của $f$ được dịch sang phải $h$ đơn vị khi $h > 0$, và sang trái $-h$ đơn vị khi $h < 0$.
:::

::: proof
Lấy $(a, b)$ trên đồ thị của $f$. Khi đó $a$ thuộc tập xác định của $f$ và $b = f(a)$. Số $x = a + h$ có $x - h = a$ thuộc tập xác định của $f$, nên $x$ thuộc tập xác định của $g$, và $g(a + h) = f(a + h - h) = f(a) = b$. Vậy $(a + h, b)$ nằm trên đồ thị của $g$.

Bây giờ lấy $(c, b)$ trên đồ thị của $g$. Đặt $a = c - h$. Khi đó $a$ thuộc tập xác định của $f$, và $b = g(c) = f(c - h) = f(a)$. Vậy $(a, b)$ nằm trên đồ thị của $f$, và $(c, b) = (a + h, b)$. Mọi điểm của đồ thị của $g$ đều nhận được theo cách này.
:::

Phép biến đổi này là một **phép tịnh tiến theo phương ngang**. Mỗi điểm di chuyển dọc theo một đường nằm ngang một khoảng như nhau $|h|$, nên hình dạng không thay đổi. Các giá trị của $g$ là các giá trị của $f$, tại những đầu vào khác. Vậy tập giá trị giữ nguyên, và tập xác định dịch chuyển $h$ đơn vị.

## Vì sao dấu có vẻ sai

Chứng minh cho ta lý do. Đồ thị của $g$ phải đạt tại $a + h$ độ cao mà $f$ đạt tại $a$. Đầu vào của $g$ phải lớn hơn $h$ để đầu vào của $f$ bằng $a$. Vậy $g$ chậm hơn $h$ đơn vị, và một đồ thị chậm hơn thì nằm bên phải. Một cách kiểm tra tốt là dùng một điểm. Hãy hỏi: “$g$ làm ở đâu điều mà $f$ làm tại 0?” Câu trả lời là tại nơi $x - h = 0$, tức là tại $x = h$.

::: example ex:tr-shape-right
@fig:tr-right cho thấy đồ thị của $y = f(x - 2)$ với hàm số $f$ của @fig:tr-shape. Điểm cao nhất $(-1, 3)$ của $f$ di chuyển tới $(1, 3)$, vì $1 - 2 = -1$. Điểm thấp nhất $(1, 0)$ di chuyển tới $(3, 0)$. Tập xác định $[-3, 3]$ trở thành $[-1, 5]$: đầu vào $x$ được chấp nhận khi $-3 \le x - 2 \le 3$, tức là khi $-1 \le x \le 5$. Tập giá trị vẫn là $[0, 3]$.
:::

::: figure fig:tr-right {fig=s17-tr-right width=0.8}
Đồ thị của $f$ (nét liền) và của $y = f(x - 2)$ (nét đứt). Mỗi điểm di chuyển sang phải 2 đơn vị. Tập xác định $[-3, 3]$ trở thành $[-1, 5]$, và tập giá trị $[0, 3]$ không thay đổi.
:::

::: example ex:tr-sqrt-left
Hàm số $g(x) = \sqrt{x + 2}$ là $f(x - h)$ với $f(x) = \sqrt x$ và $h = -2$, vì $x + 2 = x - (-2)$. Vậy đồ thị của nó là đồ thị của $\sqrt x$ được dịch sang trái 2 đơn vị. Điểm đầu $(0, 0)$ di chuyển tới $(-2, 0)$. Tập xác định $[0, \infty)$ trở thành $[-2, \infty)$, phù hợp với điều kiện $x + 2 \ge 0$.
:::

::: example ex:tr-reciprocal-right
Đồ thị của $y = \frac{1}{x - 2}$ là đồ thị của $y = \frac1x$ được dịch sang phải 2 đơn vị. Hàm số $\frac1x$ chỉ không nhận 0, nên $\frac{1}{x - 2}$ chỉ không nhận $x = 2$. Đồ thị của $\frac1x$ tiến gần tới trục $y$ là đường thẳng $x = 0$. Đồ thị đã dịch chuyển tiến gần tới đường thẳng $x = 2$. Chương 11 gọi một đường thẳng như vậy là một đường tiệm cận.
:::

## Hai phép tịnh tiến cùng lúc

Dạng đỉnh $y = a(x - h)^2 + k$ của S15 dùng cả hai phép tịnh tiến. S15 đã chứng minh rằng đồ thị của nó là đồ thị của $y = ax^2$ được dịch sang phải $h$ đơn vị và lên trên $k$ đơn vị (@prop:par-vertex-form). Hai định lý của chương này nay chứng minh điều đó cho mọi hàm số.

::: proposition prop:tr-shifts-commute (Hai phép tịnh tiến)
Đặt $g(x) = f(x - h) + k$. Một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $(a + h, b + k)$ nằm trên đồ thị của $g$. Kết quả là như nhau nếu ta dịch lên trên trước rồi dịch sang phải, hoặc dịch sang phải trước rồi dịch lên trên.
:::

::: proof
Đặt $u(x) = f(x - h)$. Khi đó $g(x) = u(x) + k$. Theo @thm:tr-horizontal, $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi $(a + h, b)$ nằm trên đồ thị của $u$. Theo @thm:tr-vertical, điều này đúng khi và chỉ khi $(a + h, b + k)$ nằm trên đồ thị của $g$. Theo thứ tự ngược lại, đặt $w(x) = f(x) + k$. Khi đó $g(x) = w(x - h)$, và cùng hai định lý đó cho cùng các điểm.
:::

::: example ex:tr-delay
Một người đi xe đạp đi với tốc độ không đổi 6 m mỗi giây. Vị trí của người đó trên đường, tính bằng mét kể từ một cây cầu, sau 12 giờ trưa $t$ giây là $d(t) = 6t$. Một vị trí âm là một điểm ở phía sau cây cầu. Người bạn của người đó đi với cùng tốc độ, nhưng xuất phát muộn hơn 3 giây và ở phía sau cây cầu 10 m. Vị trí của người bạn tại thời điểm $t$ là $6(t - 3) - 10 = 6t - 28$ với $t \ge 3$. Đồ thị của nó là đồ thị của $d$ được dịch sang phải 3 đơn vị và xuống dưới 10 đơn vị. Hai đường thẳng song song, nên từ $t = 3$ trở đi khoảng cách giữa hai người luôn là $6t - (6t - 28) = 28$ mét.
:::

::: pitfall pit:tr-inside-outside (Bên trong và bên ngoài)
Hai hàm số $f(x - 3)$ và $f(x) - 3$ khác nhau. Hàm số thứ nhất dịch đồ thị sang phải 3 đơn vị, và hàm số thứ hai dịch nó xuống dưới 3 đơn vị. Với $f(x) = x^2$ và $x = 0$, ta được $f(0 - 3) = 9$ và $f(0) - 3 = -3$. Một thay đổi bên trong dấu ngoặc tác động lên hoành độ $x$. Một thay đổi bên ngoài tác động lên tung độ $y$.
:::

::: pitfall pit:tr-direction (Hướng của một phép tịnh tiến)
Đồ thị của $f(x + 4)$ nằm bên trái đồ thị của $f$ 4 đơn vị, không phải bên phải. Viết $x + 4 = x - (-4)$, nên $h = -4$. Để kiểm tra, hãy tìm nơi đầu vào mới của $f$ bằng 0: $x + 4 = 0$ tại $x = -4$.
:::

::: check chk:tr-left-right
1. Điểm $(5, 2)$ nằm trên đồ thị của $f$. Điểm nào nằm trên đồ thị của $y = f(x + 3)$, và điểm nào nằm trên đồ thị của $y = f(x - 1) + 4$?
2. Mô tả đồ thị của $y = (x + 1)^2 - 5$ như một đồ thị đã dịch chuyển của $y = x^2$. Cho biết đỉnh và tập giá trị của nó.
3. Tập xác định của $f$ là $[0, 4]$. Tìm tập xác định của $g(x) = f(x - 2)$ và của $u(x) = f(x + 5)$.
4. Đồ thị của $y = \sqrt{x}$ được dịch sang phải 3 đơn vị và xuống dưới 1 đơn vị. Viết công thức của đồ thị mới, và tập xác định của nó.
:::
