---
title: Đồ thị của một hàm số bậc nhất là một đường thẳng
source: content/S14-linear-functions/02-how-steep/03-slp-graph-line.md
source_hash: "046f37ca"
translator: agent
reviewed_by: ""
---

Trong Chương 1, ta đã vẽ các điểm của $y = 3x + 1$ với các đầu vào 0, 1, 2, 3 và 4. Chúng tạo thành một cầu thang có các bậc bằng nhau, và một cây thước đi qua tất cả các điểm đó. Nhưng một cây thước không phải là một phép chứng minh. Có thể các điểm cong đi một chút, ít hơn bề dày của nét bút chì. Và các đầu vào nằm giữa các số tự nhiên, như $\tfrac{1}{3}$ hay $2.5$, thì sao? Trong mục này, ta chứng minh rằng mọi điểm của đồ thị một [[linear-function|hàm số bậc nhất]] nằm trên một đường thẳng, và đường thẳng đó có hệ số góc $m$.

## Hệ số góc giữa hai điểm của đồ thị

Ta bắt đầu bằng đại số. Lấy hai điểm của đồ thị $y = mx + b$ và tìm hệ số góc giữa chúng.

::: proposition prop:slp-graph-slope (Hệ số góc giữa hai điểm của một đồ thị)
Cho $y = mx + b$ là một hàm số bậc nhất, và cho $(x_1, y_1)$ và $(x_2, y_2)$ là hai điểm của đồ thị của nó với $x_1 \neq x_2$. Khi đó hệ số góc giữa chúng là $m$.
:::

::: proof
Các điểm nằm trên đồ thị, nên $y_1 = mx_1 + b$ và $y_2 = mx_2 + b$. Độ dời dọc là
$$y_2 - y_1 = (mx_2 + b) - (mx_1 + b) = mx_2 - mx_1 = m \times (x_2 - x_1).$$
Độ dời ngang là $x_2 - x_1$, và nó khác 0. Vậy hệ số góc là $\frac{m \times (x_2 - x_1)}{x_2 - x_1} = m$.
:::

Đây là tính chất các bước bằng nhau của Chương 1 dưới một dạng mới. Ở đó, khi đầu vào tăng $h$ thì đầu ra tăng $m \times h$. Ở đây độ dời ngang là lượng tăng của đầu vào, và độ dời dọc là lượng tăng của đầu ra.

## Đồ thị là một đường thẳng

Giờ ta kết hợp đại số và hình học. Phép chứng minh dùng phép thử cho một điểm trên một đường thẳng, @prop:slp-test, từ mục trước.

::: theorem thm:slp-graph-line (Đồ thị của một hàm số bậc nhất là một đường thẳng)
Đồ thị của $y = mx + b$ là một đường thẳng có hệ số góc $m$. Đó là đường thẳng đi qua các điểm $(0, b)$ và $(1, m + b)$.
:::

::: proof
Các điểm $A = (0, b)$ và $B = (1, m + b)$ nằm trên đồ thị, vì $m \times 0 + b = b$ và $m \times 1 + b = m + b$. Cho $L$ là đường thẳng qua $A$ và $B$. Độ dời ngang từ $A$ đến $B$ là 1, nên $L$ không thẳng đứng, và hệ số góc của nó là $\frac{(m + b) - b}{1} = m$.

Trước hết ta chỉ ra rằng mỗi điểm của đồ thị nằm trên $L$. Điểm $A$ nằm trên $L$. Cho $C = (x, mx + b)$ là một điểm của đồ thị với $x \neq 0$. Theo @prop:slp-graph-slope, hệ số góc từ $A$ đến $C$ là $m$. Theo @prop:slp-test, $C$ nằm trên $L$.

Tiếp theo ta chỉ ra rằng mỗi điểm của $L$ nằm trên đồ thị. Cho $D = (x, y)$ là một điểm của $L$. Nếu $x = 0$, thì $D$ là điểm mà $L$ cắt trục thẳng đứng, và điểm đó là $A$. Vậy $D$ nằm trên đồ thị. Nếu $x \neq 0$, hệ số góc từ $A$ đến $D$ là $m$ theo @thm:slp-same. Vậy $\frac{y - b}{x - 0} = m$, từ đó $y - b = mx$ và $y = mx + b$. Vậy $D$ nằm trên đồ thị.

Vậy đồ thị và đường thẳng $L$ có cùng các điểm.
:::

@fig:slp-graph-line cho thấy phép chứng minh với $y = \tfrac{1}{2}x + 1$. Hai tam giác tô màu bắt đầu tại $A = (0, 1)$. Mỗi tam giác có độ dời dọc bằng $\tfrac{1}{2}$ độ dời ngang của nó.

::: figure fig:slp-graph-line {fig=s14-slp-graph-line width=0.65}
Đồ thị của $y = \tfrac{1}{2}x + 1$. Từ $A = (0, 1)$ đến $B = (1, \tfrac{3}{2})$, độ dời ngang là 1 và độ dời dọc là $\tfrac{1}{2}$. Từ $A$ đến $C = (4, 3)$, độ dời ngang là 4 và độ dời dọc là 2. Mọi điểm của đồ thị cho hệ số góc $\tfrac{1}{2}$ với $A$, nên nó nằm trên đường thẳng $AB$.
:::

Định lý có hai phần, và cả hai đều quan trọng. Phần thứ nhất nói rằng các điểm của đồ thị không cong ra khỏi đường thẳng, kể cả tại các đầu vào như $\tfrac{1}{3}$. Phần thứ hai nói rằng đường thẳng không có điểm thừa nào nằm ngoài đồ thị. Vậy khi ta vẽ đường thẳng qua hai điểm của đồ thị, cả đường thẳng là đồ thị, và mọi điểm của nó đều thỏa mãn $y = mx + b$.

Từ nay ta gọi $m$ là hệ số góc của hàm số bậc nhất $y = mx + b$, và ta nói “đường thẳng $y = mx + b$”. Chương 3 học số thứ hai, $b$.

::: example ex:slp-draw-graph (Vẽ đồ thị bằng hai điểm)
Vẽ đồ thị của $y = -2x + 3$.

Bước 1. Chọn hai đầu vào cách xa nhau, để hình vẽ được chính xác: $x = -1$ và $x = 3$.

Bước 2. Tìm các đầu ra: $(-2) \times (-1) + 3 = 5$ và $(-2) \times 3 + 3 = -3$. Các điểm là $(-1, 5)$ và $(3, -3)$.

Bước 3. Vẽ đường thẳng qua hai điểm.

Bước 4. Kiểm tra bằng một điểm thứ ba. Với $x = 1$, đầu ra là $(-2) \times 1 + 3 = 1$, và đường thẳng đi qua $(1, 1)$. Hệ số góc của đường thẳng là $\frac{(-3) - 5}{3 - (-1)} = \frac{-8}{4} = -2$, chính là $m$.
:::

## Quan hệ tỉ lệ thuận

Một [[proportional-relationship|quan hệ tỉ lệ thuận]] $y = kx$ từ S9 là một hàm số bậc nhất với $m = k$ và $b = 0$. Vậy định lý nói rằng đồ thị của nó là đường thẳng đi qua gốc tọa độ với hệ số góc $k$. [[constant-of-proportionality|Hệ số tỉ lệ]] chính là hệ số góc.

Ví dụ, táo có giá 3 cho mỗi ki-lô-gam. Số tiền của $x$ kg là $y = 3x$. Đồ thị là đường thẳng đi qua $(0, 0)$ và $(1, 3)$, với hệ số góc 3. Hệ số góc là [[unit-rate|tỉ suất đơn vị]], tức là giá của 1 kg. Trong S9, ta đã thấy rằng đồ thị của một quan hệ tỉ lệ thuận là một đường thẳng đi qua gốc tọa độ. Giờ ta có một phép chứng minh, và ta biết rằng độ dốc của nó là tỉ suất đơn vị.

::: example ex:slp-not-line (Một phản ví dụ)
Đồ thị của $y = x^{2}$ không phải là một đường thẳng. Lấy các điểm $(0, 0)$, $(1, 1)$ và $(2, 4)$ của đồ thị. Hệ số góc từ $(0, 0)$ đến $(1, 1)$ là 1. Hệ số góc từ $(0, 0)$ đến $(2, 4)$ là $\tfrac{4}{2} = 2$. Theo @thm:slp-same, hai cặp điểm trên một đường thẳng cho cùng một hệ số góc. Vậy ba điểm không nằm trên một đường thẳng. Đồ thị cong, và S15 sẽ vẽ nó.
:::

::: pitfall pit:slp-first-number (Hệ số góc là số đứng trước x)
Mai đọc hệ số góc của $y = 5 - 2x$ là 5, vì 5 là số đầu tiên trong công thức. Nhưng hệ số góc là số nhân với $x$. Viết công thức thành $y = -2x + 5$: hệ số góc là $-2$. Một phép kiểm tra bằng hai điểm xác nhận điều đó. Với $x = 0$ và $x = 1$, các đầu ra là 5 và 3, nên đường thẳng xuống thấp 2 với mỗi đơn vị sang phải.
:::

::: check chk:slp-graph-line
1. Tìm hệ số góc của mỗi đường thẳng: $y = 4x - 7$, $y = 6 - x$, $y = \tfrac{2}{3}x$, $y = 8$.
2. Tìm hai điểm của đường thẳng $y = 3x - 2$, và dùng chúng để kiểm tra rằng hệ số góc của nó là 3.
3. Điểm $(5, 13)$ có nằm trên đường thẳng $y = 3x - 2$ không? Điểm $(-1, -4)$ thì sao?
4. Một chiếc ô tô dùng 6 lít nhiên liệu cho mỗi 100 km. Viết quy tắc cho lượng nhiên liệu $f$ tính bằng lít khi đi $d$ km, và cho biết hệ số góc của đồ thị của nó.
:::
