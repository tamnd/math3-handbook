---
title: "Hàm số là một cỗ máy"
source: content/S17-functions-and-graphs/01-function-machine/01-dom-machine.md
source_hash: "2c6a8536"
translator: agent
reviewed_by: ""
---

Một cỗ máy nhận một số, nhân đôi nó rồi cộng thêm 3. Cho 5 vào, thì 13 đi ra. Cho $-2$ vào, thì $-1$ đi ra. Cỗ máy không bao giờ do dự: với mỗi số đi vào, có đúng một số đi ra. Trong mục này ta làm cho ý tưởng đó trở nên chính xác.

## Đầu vào và đầu ra

Một quy tắc kiểu này xuất hiện ở nhiều nơi. Một cửa hàng bán bút với giá 2 mỗi chiếc, nên mỗi số lượng bút có một giá tiền. Một nhiệt kế ở cửa sổ cho một nhiệt độ ở mỗi giờ. Danh sách một lớp học cho mỗi học sinh một tháng sinh. Trong mỗi trường hợp có một tập các đầu vào, và mỗi đầu vào nhận đúng một đầu ra. Các quy tắc kiểu này là các **hàm số**.

::: definition def:dom-function (Hàm số)
Cho $A$ và $B$ là các tập hợp. Một hàm số $f$ từ $A$ đến $B$ là một quy tắc cho mỗi phần tử $x$ của $A$ tương ứng với đúng một phần tử của $B$. Phần tử này là đầu ra của $f$ tại $x$, và ta viết nó là $f(x)$. Ta viết $f \colon A \to B$ để nói “$f$ là một hàm số từ $A$ đến $B$”.
:::

Tập $A$ là **tập xác định** của $f$: tập các đầu vào được phép. Tập $B$ là **tập đích** của $f$: tập mà các đầu ra phải nằm trong đó. Các đầu ra không nhất thiết lấp đầy $B$. Tập các đầu ra thực sự xuất hiện có tên riêng của nó.

::: definition def:dom-range (Tập giá trị)
Cho $f \colon A \to B$ là một hàm số. **Tập giá trị** của $f$ là tập tất cả các đầu ra $f(x)$ với $x$ thuộc $A$. Vậy một số $y$ thuộc tập giá trị khi $y = f(x)$ với ít nhất một $x$ thuộc tập xác định.
:::

Mỗi đầu ra đều nằm trong tập đích, nên tập giá trị là một phần của tập đích. Nó có thể là toàn bộ tập đích, hoặc một tập nhỏ hơn.

::: example ex:dom-temperature
Một học sinh đọc nhiệt kế vào năm giờ trong một ngày.

| giờ | 6 | 9 | 12 | 15 | 18 |
|---|---|---|---|---|---|
| nhiệt độ (°C) | 14 | 19 | 25 | 24 | 18 |

Bảng này là một hàm số $T$. Tập xác định của nó là tập $\{6, 9, 12, 15, 18\}$, và $T(12) = 25$. Về tập đích, ta có thể lấy tập tất cả các số thực, vì một nhiệt độ là một số thực. Tập giá trị là tập $\{14, 18, 19, 24, 25\}$ gồm năm nhiệt độ trong bảng. @fig:dom-temperature biểu diễn hàm số này bằng năm điểm.
:::

::: figure fig:dom-temperature {fig=s17-dom-temperature width=0.8}
Hàm số $T$ của @ex:dom-temperature biểu diễn bằng năm điểm (giờ, nhiệt độ). Các vạch trên trục thẳng đứng cho thấy tập giá trị: năm nhiệt độ xuất hiện.
:::

Quy tắc của một hàm số có thể là một công thức, một bảng, một đồ thị hay một câu. Điều quan trọng là điều kiện trong định nghĩa: mỗi đầu vào có một đầu ra. Cỗ máy ở đầu mục là hàm số $f$ có tập xác định và tập đích đều là tập tất cả các số thực và có quy tắc $f(x) = 2x + 3$. Vậy $f(5) = 13$ và $f(-2) = -1$.

## Nhiều đầu vào cho một đầu ra

Một hàm số có thể cho cùng một đầu ra với hai đầu vào khác nhau. Định nghĩa không cấm điều này. Nó cấm hai đầu ra cho một đầu vào, và cấm một đầu vào không có đầu ra.

::: example ex:dom-arrows
Cho $A = \{1, 2, 3, 4\}$ và $B = \{0, 1, 2, 3\}$. Với $x$ thuộc $A$, gọi $f(x)$ là số dư khi chia $x^2$ cho 4. Các bình phương là 1, 4, 9 và 16, nên
$$ f(1) = 1, \quad f(2) = 0, \quad f(3) = 1, \quad f(4) = 0. $$
Mỗi đầu vào có đúng một đầu ra, nên $f$ là một hàm số. Hai đầu vào cho 1, và hai đầu vào cho 0. Tập giá trị là $\{0, 1\}$, một tập nhỏ hơn tập đích $B$. Hình (a) của @fig:dom-arrows vẽ $f$ bằng các mũi tên.
:::

::: figure fig:dom-arrows {fig=s17-dom-arrows width=1}
Các sơ đồ mũi tên từ $A = \{1, 2, 3, 4\}$ đến $B = \{0, 1, 2, 3\}$. (a) Hàm số của @ex:dom-arrows: từ mỗi phần tử của $A$ có một mũi tên đi ra, và các mũi tên gặp nhau tại 0 và tại 1. (b) Có hai mũi tên đi ra từ phần tử 3: đây không phải là một hàm số. (c) Không có mũi tên nào đi ra từ phần tử 4: đây không phải là một hàm số từ $A$ đến $B$.
:::

Trong một sơ đồ mũi tên, phép kiểm tra rất dễ thấy. Quy tắc là một hàm số từ $A$ đến $B$ khi và chỉ khi từ mỗi phần tử của $A$ có một mũi tên, và chỉ một, đi ra. Một phần tử của $B$ có thể nhận bao nhiêu mũi tên đến cũng được, kể cả không có mũi tên nào.

::: example ex:dom-not-function
(a) Cho mỗi số $x \ge 0$ tương ứng với “một số có bình phương bằng $x$”. Đây không phải là một hàm số. Đầu vào 4 có hai số như vậy, $2$ và $-2$, và quy tắc không nói lấy số nào. Nếu ta luôn lấy số không âm, ta được hàm số $x \mapsto \sqrt{x}$, với $\sqrt{4} = 2$.

(b) Cho mỗi tháng trong năm tương ứng với “một học sinh của lớp sinh vào tháng đó”. Đây cũng không phải là một hàm số. Một tháng có thể không có học sinh nào như vậy, và một tháng có thể có ba học sinh.

(c) Cho mỗi học sinh của lớp tương ứng với tháng sinh của bạn ấy. Đây là một hàm số từ tập các học sinh đến tập mười hai tháng. Nhiều học sinh có thể có chung một tháng.
:::

Mũi tên $x \mapsto \sqrt{x}$ trong (a) là một cách viết ngắn gọn để gọi tên một hàm số bằng quy tắc của nó: “$x$ đi tới $\sqrt{x}$”. Vậy $f \colon \mathbb{R} \to \mathbb{R}$, $x \mapsto 2x + 3$ là cỗ máy ở đầu mục. Ở đây $\mathbb{R}$ là tập tất cả các số thực.

::: pitfall pit:dom-one-output (Một đầu ra, không phải một đầu vào)
Một số học sinh nghĩ rằng một hàm số phải cho các đầu ra khác nhau với các đầu vào khác nhau. Không nhất thiết như vậy. Quy tắc $x \mapsto x^2$ cho đầu ra 9 với cả 3 và $-3$, và nó là một hàm số. Điều kiện đặt lên các đầu vào: mỗi đầu vào có đúng một đầu ra. Chương 6 nghiên cứu các hàm số cũng cho các đầu ra khác nhau với các đầu vào khác nhau.
:::

## Tập giá trị có thể nhỏ hơn tập đích

Tập đích là một lựa chọn mà ta đưa ra khi gọi tên hàm số. Tập giá trị là một sự thật về hàm số. Ta phải tìm nó.

::: example ex:dom-range-squares
Gọi $g$ là hàm số từ tập các số nguyên đến tập các số nguyên với $g(n) = n^2$. Tập đích là tập tất cả các số nguyên. Tập giá trị là tập $\{0, 1, 4, 9, 16, \dots\}$ các số chính phương. Số 2 thuộc tập đích nhưng không thuộc tập giá trị, vì không có số nguyên nào có bình phương bằng 2.
:::

Với cỗ máy $f(x) = 2x + 3$, tập giá trị là toàn bộ tập đích.

::: proposition prop:dom-linear-range (Tập giá trị của một quy tắc bậc nhất)
Cho $m \ne 0$ và $c$ là các số, và cho $f \colon \mathbb{R} \to \mathbb{R}$ là hàm số $f(x) = mx + c$. Khi đó tập giá trị của $f$ là tập $\mathbb{R}$ tất cả các số thực.
:::

::: proof
Tập giá trị là một phần của tập đích $\mathbb{R}$. Vậy ta phải chứng minh mỗi số thực $y$ thuộc tập giá trị. Cho $y$ là một số thực. Ta tìm một đầu vào $x$ với $mx + c = y$. Vì $m \ne 0$, số $x = \frac{y - c}{m}$ tồn tại, và
$$ f(x) = m \cdot \frac{y - c}{m} + c = (y - c) + c = y. $$
Vậy $y$ là một đầu ra của $f$, và $y$ thuộc tập giá trị.
:::

Chứng minh này cho thấy một phương pháp mà ta dùng trong suốt chương này. Để quyết định $y$ có thuộc tập giá trị hay không, hãy giải phương trình $f(x) = y$ theo $x$. Nếu có một nghiệm nằm trong tập xác định, thì $y$ thuộc tập giá trị. Mục 5 dùng phương pháp này cho các quy tắc khó hơn.

::: pitfall pit:dom-range-codomain (Tập giá trị và tập đích)
Đừng nhầm tập đích với tập giá trị. Với $g(n) = n^2$ trên tập các số nguyên, cả $2$ và $-1$ đều thuộc tập đích, và không số nào là một đầu ra. Tập giá trị là tập các đầu ra thực sự xuất hiện.
:::

## Khi nào hai hàm số bằng nhau?

Hai cỗ máy có thể được chế tạo theo những cách khác nhau mà vẫn làm cùng một việc.

::: definition def:dom-equal (Hai hàm số bằng nhau)
Hai hàm số $f$ và $g$ bằng nhau khi chúng có cùng tập xác định và cùng tập đích, và $f(x) = g(x)$ với mọi $x$ thuộc tập xác định.
:::

::: example ex:dom-equal
(a) Cho $f(x) = (x + 1)^2 - x^2$ và $g(x) = 2x + 1$, cả hai đều từ $\mathbb{R}$ đến $\mathbb{R}$. Các quy tắc trông khác nhau. Nhưng $(x + 1)^2 - x^2 = x^2 + 2x + 1 - x^2 = 2x + 1$ với mọi $x$. Vậy $f = g$.

(b) Cho $f(x) = x$ với mọi số thực $x$, và cho $h(x) = x$ với các số thực $x \ge 0$. Các quy tắc giống nhau, nhưng các tập xác định thì không. Vậy $f$ và $h$ là hai hàm số khác nhau. Chẳng hạn, $f(-1) = -1$, còn $h(-1)$ không tồn tại.
:::

Vậy một hàm số không chỉ là công thức của nó. Nó là công thức cùng với tập xác định của nó. Điều này quan trọng ở Mục 4, nơi một số công thức chỉ cho phép một số đầu vào, và ở Chương 6, nơi ta cố ý thu hẹp một tập xác định.

::: check chk:dom-machine
1. Một cỗ máy nhận một số, trừ đi 4 rồi nhân kết quả với 3. Hãy viết quy tắc của nó dưới dạng một công thức. Tìm các đầu ra với 0 và với $-1$, và đầu vào cho ra 0.
2. Những sơ đồ mũi tên nào từ $A = \{1, 2, 3\}$ đến $B = \{1, 2\}$ biểu diễn hàm số? (a) $1 \to 1$, $2 \to 1$, $3 \to 1$ (b) $1 \to 1$, $1 \to 2$, $2 \to 2$, $3 \to 1$ (c) $1 \to 2$, $3 \to 1$.
3. Với $f \colon \mathbb{R} \to \mathbb{R}$, $f(x) = 5 - 2x$, hãy tìm đầu vào có đầu ra 11. Vì sao mọi số thực đều thuộc tập giá trị?
4. Hai hàm số $f(x) = (x - 1)(x + 1) + 1$ và $g(x) = x^2$, cả hai đều từ $\mathbb{R}$ đến $\mathbb{R}$, có bằng nhau không?
:::
