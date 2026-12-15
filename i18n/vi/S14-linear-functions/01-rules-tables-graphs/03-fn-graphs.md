---
title: Đồ thị của một quy tắc
source: content/S14-linear-functions/01-rules-tables-graphs/03-fn-graphs.md
source_hash: "5222d108"
translator: agent
reviewed_by: ""
---

Một bảng cho thấy một vài cặp gồm một đầu vào và đầu ra của nó. Mỗi cặp là hai số có thứ tự, nên nó là một điểm của [[coordinate-plane|mặt phẳng tọa độ]]: đầu vào theo chiều ngang và đầu ra theo chiều dọc. Khi ta biểu diễn các điểm của một bảng, ta thấy hình dạng của quy tắc. @fig:fn-plot cho thấy hai bảng dưới dạng các điểm. Bảng thứ nhất là hàm số bậc nhất $y = 3x + 1$. Bảng thứ hai là diện tích $y = x^{2}$ của một hình vuông có cạnh $x$.

::: figure fig:fn-plot {fig=s14-fn-plot width=0.95}
(a) Các điểm của $y = 3x + 1$ với $x = 0$ đến 4. Mỗi bậc nét đứt đi sang ngang 1 và lên 3. (b) Các điểm của diện tích $y = x^{2}$ với $x = 0$ đến 4. Các bậc đi sang ngang 1 và lên 1, 3, 5 và 7.
:::

Trong hình (a), các điểm đi lên theo một cầu thang có các bậc bằng nhau, và trông chúng như một hàng thẳng. Trong hình (b), các bậc cao dần, và hàng điểm cong lên. Sự khác nhau giữa hai hình là sự khác nhau giữa hai bảng mà ta đã thấy ở @sec:fn-steps.

## Các điểm trên đồ thị

Đồ thị của một quy tắc là tập hợp mọi điểm (đầu vào, đầu ra) của quy tắc. S17 gọi nó là [[function-graph>|đồ thị của một hàm số]]. Với quy tắc $y = 3x + 1$, đồ thị chứa các điểm $(0, 1)$, $(1, 4)$ và $(2, 7)$ của bảng. Nó cũng chứa một điểm cho mỗi đầu vào khác, như $(\tfrac{1}{3}, 2)$ và $(-2, -5)$. Một bảng cho thấy một vài điểm. Đồ thị có tất cả các điểm.

::: proposition prop:fn-on-graph (Một điểm trên đồ thị)
Điểm $(p, q)$ nằm trên đồ thị của hàm số bậc nhất $y = mx + b$ đúng khi $q = mp + b$.
:::

::: proof
Điểm $(p, q)$ nằm trên đồ thị khi $q$ là đầu ra của quy tắc với đầu vào $p$. Quy tắc cho đầu ra $mp + b$ với đầu vào $p$. Vậy điểm nằm trên đồ thị khi $q = mp + b$, và chỉ khi đó. Nếu $q$ là một số khác, điểm nằm phía trên hoặc phía dưới đồ thị, tại đầu vào $p$.
:::

Vậy để kiểm tra một điểm, ta [[substitution|thay]] tọa độ thứ nhất của nó vào công thức và so sánh kết quả với tọa độ thứ hai của nó. Đây cũng là cách kiểm tra một nghiệm của phương trình trong S11. Đồ thị của $y = mx + b$ là tập hợp các nghiệm $(x, y)$ của phương trình hai ẩn này.

::: example ex:fn-on-graph (Kiểm tra các điểm)
Những điểm nào sau đây nằm trên đồ thị của $y = -2x + 5$?

1. $(1, 3)$: $-2 \times 1 + 5 = 3$. Có.
2. $(4, -3)$: $-2 \times 4 + 5 = -3$. Có.
3. $(-1, 3)$: $-2 \times (-1) + 5 = 7$, và $7 \ne 3$. Không. Điểm $(-1, 7)$ nằm trên đồ thị, cao hơn $(-1, 3)$ 4 đơn vị.
4. $(0, 5)$: $-2 \times 0 + 5 = 5$. Có. Đây là điểm mà đồ thị cắt trục $y$.
:::

## Cầu thang của một hàm số bậc nhất

Cầu thang trong @fig:fn-plot (a) có các bậc bằng nhau. Điều này đúng với mọi hàm số bậc nhất, và @prop:fn-equal-steps cho ta lý do.

::: proposition prop:fn-staircase (Các bậc bằng nhau trên đồ thị)
Lấy các điểm của một hàm số bậc nhất $y = mx + b$ tại các đầu vào $x_1$, $x_1 + h$, $x_1 + 2h$, và cứ thế, với một bước cố định $h$. Từ mỗi điểm đến điểm tiếp theo, đồ thị đi sang ngang $h$ và đi lên $m \times h$. Khi $m \times h$ âm, đồ thị đi xuống một khoảng bằng số đối của nó.
:::

::: proof
Từ một đầu vào đến đầu vào tiếp theo, đầu vào tăng $h$. Theo @prop:fn-equal-steps, đầu ra tăng $m \times h$, ở mọi chỗ. Đầu vào là phần đi sang ngang, và đầu ra là phần đi lên. Vậy mỗi bậc của cầu thang là sang ngang $h$ và lên $m \times h$.
:::

Các bậc của cầu thang có cùng chiều rộng và cùng chiều cao ở mọi chỗ. Chương 2 dùng các tam giác đồng dạng để chỉ ra rằng những điểm như vậy nằm trên cùng một đường thẳng, và mọi điểm của đồ thị nằm giữa chúng cũng nằm trên đường thẳng đó. Bây giờ, ta vẽ đồ thị của một hàm số bậc nhất qua các điểm của nó bằng thước, và kiểm tra đường thẳng bằng một điểm thứ ba.

::: example ex:fn-method-graph (Vẽ đồ thị của một hàm số bậc nhất)
Vẽ đồ thị của $y = -2x + 3$ với các đầu vào từ $-1$ đến 3.

Bước 1. Lập một bảng với các đầu vào $-1$, 0, 1, 2 và 3. Các đầu ra là $5$, $3$, $1$, $-1$ và $-3$.

Bước 2. Vẽ các trục. Các đầu vào đi từ $-1$ đến 3, và các đầu ra đi từ $-3$ đến 5. Vậy hãy ghi số trên trục $x$ từ $-2$ đến 4 và trên trục $y$ từ $-4$ đến 6.

Bước 3. Biểu diễn năm điểm $(-1, 5)$, $(0, 3)$, $(1, 1)$, $(2, -1)$ và $(3, -3)$. Mỗi bậc đi sang ngang 1 và đi xuống 2, vì $m = -2$.

Bước 4. Các điểm tạo thành một hàng thẳng. Hãy vẽ một đường thẳng qua chúng bằng thước.

Bước 5. Kiểm tra: đầu vào $\tfrac{1}{2}$ cho $-1 + 3 = 2$. Điểm $(\tfrac{1}{2}, 2)$ nằm trên đường thẳng của bạn, ở chính giữa $(0, 3)$ và $(1, 1)$.
:::

## Các chấm hay một đường thẳng?

Đồ thị của một câu chuyện có thể là một hàng chấm, hoặc cả một đường thẳng. Điều đó phụ thuộc vào các đầu vào có nghĩa. @fig:fn-dots-or-line cho thấy hai trường hợp.

::: figure fig:fn-dots-or-line {fig=s14-fn-dots-or-line width=0.95}
(a) Giá vé, mỗi vé 5. Bạn có thể mua 0, 1, 2 vé hoặc nhiều hơn, nhưng không mua được $2\tfrac{1}{2}$ vé, nên đồ thị là một hàng chấm. (b) Nước trong một bể: 10 lít lúc bắt đầu và mỗi phút thêm 4 lít. Mọi thời điểm đều có nghĩa, nên đồ thị là cả một đường thẳng. Sau 2.5 phút, bể chứa 20 lít.
:::

Vé có quy tắc $y = 5x$, và nước có quy tắc $y = 4t + 10$. Cả hai đều là hàm số bậc nhất. Với vé, chỉ các số tự nhiên 0, 1, 2, ... là đầu vào, nên đồ thị là các điểm rời nhau. Với nước, mọi thời điểm từ lúc bắt đầu đến lúc bể đầy đều là đầu vào, nên đồ thị là cả một đoạn đường thẳng. Riêng công thức không quyết định hình dạng của đồ thị. Câu chuyện quyết định quy tắc nhận những đầu vào nào.

::: example ex:fn-join (Một phản ví dụ)
Mai vẽ đồ thị số bánh xe của $x$ chiếc xe đạp, $y = 2x$, với $x = 0$ đến 5. Bạn ấy nối các điểm bằng một đường thẳng. Nhưng đường thẳng đi qua điểm $(2\tfrac{1}{2}, 5)$, và hai chiếc rưỡi xe đạp thì không có nghĩa. Đồ thị của quy tắc này là sáu chấm $(0, 0)$, $(1, 2)$, ..., $(5, 10)$, không có đường nào nối giữa chúng. Một đường nét đứt qua các chấm có thể giúp mắt nhìn. Nó không phải là một phần của đồ thị.
:::

::: pitfall pit:fn-scale (Các vạch không đều trên một trục)
Khi Leo vẽ một đồ thị, bạn ấy viết các đầu ra 1, 4, 7, 10 cách đều nhau trên trục $y$, mỗi số trên một dòng của giấy kẻ ô vuông. Khi đó các điểm của $y = 3x + 1$ trông giống các điểm của $y = x + 1$. Các vạch trên một trục phải có các bước số bằng nhau ứng với các bước độ dài bằng nhau. Hãy chọn một bước cho mỗi trục, như 1, 2 hoặc 5 cho mỗi ô, và giữ nguyên bước đó dọc theo cả trục.
:::

::: check chk:fn-graphs
1. Những điểm nào trong các điểm $(2, 1)$, $(-1, -8)$ và $(0, -5)$ nằm trên đồ thị của $y = 3x - 5$?
2. Vẽ đồ thị của $y = x - 2$ với các đầu vào từ $-2$ đến 4.
3. Một vé xe buýt giá 2, và giá của $n$ vé là $2n$. Có nên nối các điểm của đồ thị không? Hãy nói vì sao.
4. Trên đồ thị của $y = 4x - 1$, các điểm có các đầu vào 1, 3, 5 và 7. Mỗi bậc từ một điểm đến điểm tiếp theo đi sang ngang bao xa và đi lên bao xa?
:::
