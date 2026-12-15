---
title: "Hàm số cho bởi nhiều công thức"
source: content/S17-functions-and-graphs/04-absolute-value-functions/04-abs-pieces.md
source_hash: "21335f2a"
translator: agent
reviewed_by: ""
---

Một gói cước điện thoại có giá 10 mỗi tháng cho tối đa 100 phút gọi. Mỗi phút vượt quá 100 có giá 0.2. Chi phí hằng tháng $C(m)$ cho $m$ phút có hai công thức:
$$C(m) = \begin{cases} 10 & \text{nếu } 0 \le m \le 100, \\ 10 + 0.2(m - 100) & \text{nếu } m > 100. \end{cases}$$
Với 80 phút, dòng thứ nhất được dùng, và $C(80) = 10$. Với 150 phút, dòng thứ hai được dùng, và $C(150) = 10 + 0.2 \cdot 50 = 20$. Giá trị tuyệt đối của @prop:abs-cases có cùng dạng đó. Trong mục này ta nghiên cứu những hàm số như vậy nói chung.

## Định nghĩa

::: definition def:abs-piecewise (Hàm số cho bởi nhiều công thức)
Một hàm số được cho bởi nhiều công thức khi tập xác định của nó được chia thành các phần không chồng lên nhau, và hàm số có một công thức riêng trên mỗi phần.
:::

Các hàm số kiểu này là **hàm số cho bởi nhiều công thức**, còn được gọi là hàm số từng khúc. Để tính giá trị của một hàm số như vậy tại một số $a$, trước hết ta tìm phần chứa $a$, rồi ta dùng công thức của phần đó. Để vẽ đồ thị của nó, ta vẽ mỗi công thức chỉ trên phần của riêng nó.

Các phần không được chồng lên nhau. Nếu hai dòng của công thức cùng áp dụng cho một đầu vào, đầu vào đó có thể nhận hai đầu ra, và quy tắc không phải là một hàm số. Khi các phần chạm nhau tại một điểm, ta viết $\le$ ở một phía và $<$ ở phía kia, để điểm đó thuộc đúng một phần.

::: example ex:abs-pieces-draw (Một chỗ nối và một bước nhảy)
(a) Cho
$$f(x) = \begin{cases} x^2 & \text{nếu } x < 1, \\ 2 - x & \text{nếu } x \ge 1. \end{cases}$$
Khi đó $f(-2) = 4$, $f(1) = 2 - 1 = 1$ và $f(3) = -1$. Với $x < 1$, đồ thị là phần của parabol $y = x^2$ nằm bên trái $x = 1$. Nó tiến sát tới điểm $(1, 1)$. Với $x \ge 1$, nó là nửa đường thẳng $y = 2 - x$, xuất phát từ $(1, 1)$. Hai khúc nối với nhau tại $(1, 1)$.

(b) Cho
$$g(x) = \begin{cases} x + 1 & \text{nếu } x < 0, \\ x^2 & \text{nếu } x \ge 0. \end{cases}$$
Khi đó $g(0) = 0$, theo dòng thứ hai. Khúc bên trái tiến sát tới $(0, 1)$, nhưng $(0, 1)$ không nằm trên đồ thị, vì $g(0) = 0$. Ta vẽ một chấm rỗng tại $(0, 1)$ và một chấm đặc tại $(0, 0)$. Đồ thị có một bước nhảy tại $x = 0$. @fig:abs-pieces cho thấy cả hai đồ thị.
:::

::: figure fig:abs-pieces {fig=s17-abs-pieces width=1}
(a) Các khúc của $f$ nối với nhau tại $(1, 1)$. (b) Đồ thị của $g$ nhảy tại $x = 0$: chấm rỗng $(0, 1)$ không nằm trên đồ thị, còn chấm đặc $(0, 0)$ thì có.
:::

Một chấm rỗng đánh dấu một điểm mà khúc tiến sát tới nhưng không chứa. Một chấm đặc đánh dấu một điểm của đồ thị. Với hai dấu hiệu này, ta có thể đọc phép thử đường thẳng đứng của Chương 1 (@thm:dom-vertical-line) từ hình vẽ: phía trên $x = 0$ trong hình (b) có đúng một chấm đặc.

## Tổng các giá trị tuyệt đối theo từng khúc

Trong @ex:abs-sum-eq, ta đã bỏ dấu giá trị tuyệt đối của $|x - 1| + |x + 2|$ trên ba phần. Kết quả là một hàm số cho bởi nhiều công thức:
$$|x - 1| + |x + 2| = \begin{cases} -2x - 1 & \text{nếu } x < -2, \\ 3 & \text{nếu } -2 \le x \le 1, \\ 2x + 1 & \text{nếu } x > 1. \end{cases}$$
Cùng một phương pháp áp dụng được cho mọi tổng thuộc loại này.

::: proposition prop:abs-sum-pieces (Tổng các giá trị tuyệt đối)
Cho $f(x) = c_1|x - a_1| + c_2|x - a_2| + \dots + c_n|x - a_n| + mx + b$, với $a_1 < a_2 < \dots < a_n$. Khi đó $f$ là một hàm số cho bởi nhiều công thức. Trên mỗi phần $x \le a_1$, $a_1 \le x \le a_2$, cho đến $x \ge a_n$, công thức của nó là $px + q$ với các số $p$ và $q$ nào đó. Hai khúc kề nhau cho cùng một giá trị tại điểm chia giữa chúng.
:::

::: proof
Trên một phần, mỗi $x - a_i$ giữ nguyên một dấu. Vậy theo @prop:abs-cases, mỗi hạng tử $c_i|x - a_i|$ bằng $c_i(x - a_i)$ trên toàn bộ phần đó, hoặc bằng $-c_i(x - a_i)$ trên toàn bộ phần đó. Tổng của các hạng tử này và $mx + b$ có dạng $px + q$. Tại một điểm chia $a_i$, cả hai công thức kề nhau đều cho giá trị $f(a_i)$, vì mỗi công thức bằng $f(x)$ trên phần của nó, và $a_i$ nằm trong cả hai phần đóng.
:::

::: example ex:abs-difference (Hiệu của hai khoảng cách)
Viết $f(x) = |x| - |x - 2|$ theo từng khúc và tìm tập giá trị của nó.

Với $x < 0$: $f(x) = -x - (2 - x) = -2$. Với $0 \le x \le 2$: $f(x) = x - (2 - x) = 2x - 2$. Với $x > 2$: $f(x) = x - (x - 2) = 2$. Đồ thị nằm ngang ở độ cao $-2$, đi lên từ $(0, -2)$ đến $(2, 2)$, và sau đó nằm ngang ở độ cao 2. Tập giá trị là $[-2, 2]$, đúng như bất đẳng thức tam giác dự đoán: $\big||x| - |x - 2|\big| \le 2$ là khẳng định của @exr:abs-reverse.
:::

## Số lớn hơn và số nhỏ hơn trong hai số

Ta viết $\max(a, b)$ cho số lớn hơn trong hai số $a$ và $b$, và $\min(a, b)$ cho số nhỏ hơn. Nếu $a = b$, cả hai đều là $a$. Đây là những hàm số hai biến cho bởi nhiều công thức. Giá trị tuyệt đối cho một công thức duy nhất cho mỗi hàm số đó.

::: proposition prop:abs-max-min (Giá trị lớn nhất và giá trị nhỏ nhất)
Với mọi số thực $a$ và $b$,
$$\max(a, b) = \frac{a + b + |a - b|}{2}, \qquad \min(a, b) = \frac{a + b - |a - b|}{2}.$$
:::

::: proof
Nếu $a \ge b$ thì $|a - b| = a - b$. Phân số thứ nhất là $\frac{2a}{2} = a = \max(a, b)$, và phân số thứ hai là $\frac{2b}{2} = b = \min(a, b)$. Nếu $a < b$ thì $|a - b| = b - a$, và các phân số là $b = \max(a, b)$ và $a = \min(a, b)$.
:::

Công thức có một hình ảnh. Trung điểm của $a$ và $b$ là $\frac{a + b}{2}$, và một nửa khoảng cách giữa chúng là $\frac{|a - b|}{2}$. Từ trung điểm, đi một nửa khoảng cách sang phải ta được số lớn hơn, và sang trái ta được số nhỏ hơn.

::: example ex:abs-max-lines (Đường thẳng cao hơn trong hai đường thẳng)
Cho $h(x) = \max(x, 2 - x)$. Theo @prop:abs-max-min,
$$h(x) = \frac{x + (2 - x) + |x - (2 - x)|}{2} = \frac{2 + |2x - 2|}{2} = 1 + |x - 1|.$$
Vậy đồ thị của $h$ là một chữ V có đỉnh $(1, 1)$, nơi hai đường thẳng cắt nhau. Điều này khớp với hình vẽ: bên phải 1, đường thẳng $y = x$ cao hơn, và bên trái, đường thẳng $y = 2 - x$ cao hơn.
:::

::: pitfall pit:abs-overlap (Các khúc chồng lên nhau)
Quy tắc “$f(x) = x$ nếu $x \le 2$, và $f(x) = 3$ nếu $x \ge 2$” cho hai đầu ra với $x = 2$: các giá trị 2 và 3. Nó không phải là một hàm số. Quy tắc “$f(x) = x$ nếu $x \le 2$, và $f(x) = 4 - x$ nếu $x \ge 2$” là một hàm số, vì cả hai dòng đều cho 2 tại $x = 2$. Để tránh câu hỏi này, hãy giao mỗi điểm chia cho đúng một phần.
:::

::: check chk:abs-pieces
1. Cho $f(x) = 3 - x$ với $x \le 1$ và $f(x) = x^2 + 1$ với $x > 1$. Tìm $f(-1)$, $f(1)$ và $f(2)$. Các khúc có nối với nhau không?
2. Trong gói cước điện thoại, bao nhiêu phút cho chi phí bằng 25?
3. Viết $|x + 1| - 2|x - 1|$ theo từng khúc.
4. Dùng @prop:abs-max-min để viết $\min(x, 4)$ bằng một giá trị tuyệt đối.
:::
