---
title: Hai điểm
source: content/S14-linear-functions/04-two-points/02-tpt-two-points.md
source_hash: "aed49ea7"
translator: agent
reviewed_by: ""
---

Qua hai điểm, ta vẽ được một đường thẳng bằng thước, và chỉ một mà thôi. Vậy hai điểm cho ta biết mọi điều về một đường thẳng. Nhưng làm thế nào để đi từ hai điểm đến phương trình của đường thẳng? Và nếu ta lấy hai điểm khác của cùng đường thẳng đó, ta có được cùng một phương trình không? Trong mục này, ta trả lời cả hai câu hỏi. Câu trả lời cho câu hỏi thứ hai là “có”, và ta chứng minh điều đó bằng đại số.

## Hệ số góc trước, rồi đến phương trình

Lấy các điểm $(1, 2)$ và $(3, 8)$. Một đường thẳng không thẳng đứng qua hai điểm này có một phương trình $y = mx + b$. Ta tìm $m$ trước, rồi tìm $b$.

::: example ex:tpt-two (Đường thẳng qua hai điểm)
Viết phương trình của đường thẳng qua $(1, 2)$ và $(3, 8)$. @fig:tpt-two-points vẽ đường thẳng này.

Bước 1. Tìm hệ số góc từ điểm thứ nhất đến điểm thứ hai: $m = \frac{8 - 2}{3 - 1} = \frac{6}{2} = 3$.

Bước 2. Dùng một điểm và hệ số góc trong dạng điểm và hệ số góc: $y - 2 = 3(x - 1)$.

Bước 3. Khai triển và giải tìm $y$: $y - 2 = 3x - 3$, nên $y = 3x - 1$.

Bước 4. Kiểm tra bằng điểm còn lại: $3 \times 3 - 1 = 9 - 1 = 8$. Điểm $(3, 8)$ nằm trên đường thẳng.
:::

::: figure fig:tpt-two-points {fig=s14-tpt-two-points width=0.55}
Đường thẳng qua $(1, 2)$ và $(3, 8)$. Độ dời ngang là 2 và độ dời dọc là 6, nên hệ số góc là 3. Đường thẳng cắt trục thẳng đứng tại $-1$, và phương trình của nó là $y = 3x - 1$.
:::

Ở Bước 2, ta cũng có thể dùng điểm $(3, 8)$: $y - 8 = 3(x - 3)$, nên $y = 3x - 9 + 8 = 3x - 1$. Đáp số vẫn như vậy. Ở Bước 4, ta kiểm tra điểm mà ta không dùng ở Bước 2. Phép kiểm tra này tốn ít công, và nó tìm ra hầu hết các lỗi về dấu.

Thay cho dạng điểm và hệ số góc, ta có thể tìm $b$ trực tiếp. Thay một điểm vào $y = 3x + b$: $2 = 3 \times 1 + b$, nên $b = -1$. Đây là cùng một việc, làm theo thứ tự khác.

## Định lý

Bây giờ ta làm cùng việc đó với các chữ. Điều này cho thấy phương pháp luôn dùng được, và nó chỉ cho một đáp số.

::: theorem thm:tpt-two-points (Đường thẳng qua hai điểm)
Cho $P = (x_1, y_1)$ và $Q = (x_2, y_2)$ là hai điểm với $x_1 \neq x_2$. Có đúng một phương trình $y = mx + b$ mà đồ thị đi qua cả hai điểm. Các số của nó là
$$m = \frac{y_2 - y_1}{x_2 - x_1} \quad \text{và} \quad b = y_1 - m x_1.$$
Đồ thị của nó là đường thẳng qua $P$ và $Q$.
:::

::: proof
Trước hết, ta chứng minh rằng có nhiều nhất một phương trình như vậy. Giả sử đồ thị của $y = mx + b$ đi qua $P$ và $Q$. Khi đó
$$y_1 = m x_1 + b \quad \text{và} \quad y_2 = m x_2 + b.$$
Ta trừ phương trình thứ nhất khỏi phương trình thứ hai. Số $b$ mất đi:
$$y_2 - y_1 = m x_2 - m x_1 = m(x_2 - x_1).$$
Vì $x_2 - x_1 \neq 0$, ta có thể chia cho nó: $m = \frac{y_2 - y_1}{x_2 - x_1}$. Khi đó phương trình thứ nhất cho $b = y_1 - m x_1$. Vậy $m$ và $b$ chỉ có thể là hai số này.

Tiếp theo, ta chứng minh rằng các số này thỏa mãn. Cho $m$ và $b$ là hai số của định lý. Khi đó $m x_1 + b = m x_1 + y_1 - m x_1 = y_1$, nên $P$ nằm trên đồ thị. Và
$$m x_2 + b = m x_2 + y_1 - m x_1 = y_1 + m(x_2 - x_1) = y_1 + (y_2 - y_1) = y_2,$$
nên $Q$ cũng nằm trên đồ thị.

Cuối cùng, theo Chương 2, đồ thị của $y = mx + b$ là một đường thẳng. Nó đi qua $P$ và $Q$, nên nó là đường thẳng qua $P$ và $Q$.
:::

Số $m$ của định lý là hệ số góc từ $P$ đến $Q$, như Chương 2 đã định nghĩa.

## Hai điểm bất kỳ cho cùng một phương trình

Một đường thẳng có nhiều điểm. Nếu ta lấy hai điểm khác của cùng đường thẳng, các bước sẽ cho cùng một phương trình.

::: proposition prop:tpt-any-two (Việc chọn hai điểm không quan trọng)
Cho $L$ là một đường thẳng không thẳng đứng, và cho $R$ và $S$ là hai điểm khác nhau của $L$. Phương pháp của @thm:tpt-two-points, dùng với $R$ và $S$, cho phương trình $y = mx + b$ của $L$ từ Chương 3, dù ta chọn các điểm $R$ và $S$ nào.
:::

::: proof
Theo định lý của Chương 3, $L$ là đồ thị của một phương trình $y = mx + b$. Đường thẳng $L$ không thẳng đứng, nên $R$ và $S$ có tọa độ thứ nhất khác nhau. Cả hai điểm đều nằm trên $L$, nên đồ thị của $y = mx + b$ đi qua cả hai. Theo @thm:tpt-two-points, chỉ có một phương trình có tính chất này. Vậy phương pháp, dùng với $R$ và $S$, cho $y = mx + b$.
:::

Vậy ta có thể nói về phương trình “của” đường thẳng qua hai điểm. Hai người học chọn hai cặp điểm khác nhau của đường thẳng vẫn có cùng một đáp số.

## Một ví dụ thứ hai với phân số

::: example ex:tpt-fractions (Số âm và phân số)
Viết phương trình của đường thẳng qua $(-4, 5)$ và $(2, 1)$.

Bước 1. Hệ số góc là $m = \frac{1 - 5}{2 - (-4)} = \frac{-4}{6} = -\tfrac{2}{3}$.

Bước 2. Dùng điểm $(2, 1)$: $y - 1 = -\tfrac{2}{3}(x - 2)$.

Bước 3. Khai triển: $y - 1 = -\tfrac{2}{3}x + \tfrac{4}{3}$, nên $y = -\tfrac{2}{3}x + \tfrac{7}{3}$.

Bước 4. Kiểm tra bằng $(-4, 5)$: $(-\tfrac{2}{3}) \times (-4) + \tfrac{7}{3} = \tfrac{8}{3} + \tfrac{7}{3} = \tfrac{15}{3} = 5$.
:::

## Hai điểm nằm điểm này trên điểm kia

Điều gì xảy ra khi hai điểm có cùng tọa độ thứ nhất? Khi đó độ dời ngang bằng 0, và hệ số góc không xác định. @fig:tpt-vertical cho thấy trường hợp này ở bên trái.

::: proposition prop:tpt-vertical (Hai điểm nằm điểm này trên điểm kia)
Cho $P = (k, y_1)$ và $Q = (k, y_2)$ là hai điểm khác nhau có cùng tọa độ thứ nhất $k$. Khi đó đường thẳng qua $P$ và $Q$ là đường thẳng đứng $x = k$. Không có phương trình $y = mx + b$ nào mà đồ thị chứa cả hai điểm.
:::

::: proof
Hai điểm khác nhau và có cùng tọa độ thứ nhất, nên $y_1 \neq y_2$. Cả hai điểm đều thỏa mãn $x = k$, và theo Chương 3, đồ thị của $x = k$ là một đường thẳng. Vậy nó là đường thẳng qua $P$ và $Q$.

Giả sử đồ thị của $y = mx + b$ đi qua cả hai điểm. Khi đó $y_1 = mk + b$ và $y_2 = mk + b$, nên $y_1 = y_2$. Điều này sai. Vậy không có phương trình như vậy.
:::

::: figure fig:tpt-vertical {fig=s14-tpt-vertical width=0.8}
Bên trái: các điểm $(3, -1)$ và $(3, 4)$ có cùng tọa độ thứ nhất. Đường thẳng qua chúng là đường thẳng đứng $x = 3$, và nó không có hệ số góc. Bên phải: các điểm $(-2, 3)$ và $(4, 3)$ có cùng tọa độ thứ hai. Đường thẳng qua chúng là đường thẳng nằm ngang $y = 3$, với hệ số góc 0.
:::

Trường hợp đặc biệt còn lại nằm ở bên phải của @fig:tpt-vertical. Hai điểm có cùng tọa độ thứ hai, như $(-2, 3)$ và $(4, 3)$, cho hệ số góc $\frac{3 - 3}{4 - (-2)} = 0$. Phương pháp của @thm:tpt-two-points vẫn dùng được như thường: $b = 3 - 0 \times (-2) = 3$, và đường thẳng là $y = 3$.

::: example ex:tpt-same-point (Một phản ví dụ)
“Hai điểm” $(2, 5)$ và $(2, 5)$ là một điểm. Phương pháp không dùng được: độ dời ngang và độ dời dọc đều bằng 0, và $\frac{0}{0}$ không phải là một số. Và không có một đường thẳng duy nhất: mọi đường thẳng qua $(2, 5)$ đều đi qua cả hai “điểm”. Để xác định một đường thẳng, ta cần hai điểm khác nhau.
:::

::: pitfall pit:tpt-order (Lẫn thứ tự khi tính hệ số góc)
Lan tính hệ số góc qua $(1, 2)$ và $(3, 8)$ là $\frac{8 - 2}{1 - 3} = -3$. Cô ấy lấy độ dời dọc từ điểm thứ nhất đến điểm thứ hai, nhưng lấy độ dời ngang từ điểm thứ hai đến điểm thứ nhất. Dấu của đáp số bị sai. Hãy lấy cả hai hiệu theo cùng một thứ tự: $\frac{8 - 2}{3 - 1}$, hoặc $\frac{2 - 8}{1 - 3}$. Cả hai đều cho 3. Nhìn hình vẽ cũng giúp ích: đường thẳng đi lên về bên phải, nên hệ số góc của nó phải dương.
:::

::: check chk:tpt-two-points
1. Viết phương trình của đường thẳng qua $(2, 3)$ và $(5, 9)$.
2. Viết phương trình của đường thẳng qua $(-1, 4)$ và $(3, -2)$.
3. Viết phương trình của đường thẳng qua $(-5, 2)$ và $(-5, 7)$, và của đường thẳng qua $(-5, 2)$ và $(1, 2)$.
4. Bao tìm đường thẳng qua $(0, 1)$ và $(4, 3)$, còn Thu tìm đường thẳng qua $(2, 2)$ và $(6, 4)$. Thu nói hai bạn tìm được cùng một đường thẳng. Thu có đúng không?
:::
