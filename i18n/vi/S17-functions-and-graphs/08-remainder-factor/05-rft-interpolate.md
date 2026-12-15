---
title: "Một đa thức đi qua các điểm cho trước"
source: content/S17-functions-and-graphs/08-remainder-factor/05-rft-interpolate.md
source_hash: "4f9a2b43"
translator: agent
reviewed_by: ""
---

Qua hai điểm có hoành độ khác nhau có đúng một đường thẳng. Trong S14, Chương 4 ta tìm nó từ hệ số góc. Bây giờ hãy lấy ba điểm, $(0, 1)$, $(1, 3)$ và $(2, 7)$. Chúng không nằm trên một đường thẳng: hệ số góc từ điểm thứ nhất tới điểm thứ hai là 2, và từ điểm thứ hai tới điểm thứ ba là 4. Có một parabol $y = ax^2 + bx + c$ đi qua cả ba điểm không? Và có phải chỉ có một parabol như vậy không? Trong mục này ta trả lời các câu hỏi này với một số điểm bất kỳ.

## Đa thức nội suy

::: definition def:rft-interpolating (Đa thức nội suy)
Cho $x_0, x_1, \ldots, x_n$ là $n + 1$ số khác nhau, và cho $y_0, y_1, \ldots, y_n$ là các số. Một đa thức $p$ bằng 0 hoặc có bậc nhiều nhất là $n$, với $p(x_i) = y_i$ khi $i = 0, 1, \ldots, n$, là một **đa thức nội suy** cho các điểm $(x_0, y_0), \ldots, (x_n, y_n)$. Các số $x_i$ là các *mốc nội suy*.
:::

Đồ thị của một đa thức nội suy đi qua mọi điểm đã cho. Với hai điểm, đa thức nội suy có bậc nhiều nhất là 1, và đồ thị của nó là đường thẳng đi qua hai điểm đó. Với một điểm $(x_0, y_0)$, nó là số $y_0$.

## Sự tồn tại và tính duy nhất

Ý tưởng chính là xây dựng đa thức từ những phần đơn giản. Với mỗi mốc $x_i$, ta muốn có một đa thức $L_i$ có giá trị 1 tại $x_i$ và giá trị 0 tại mọi mốc khác. Theo định lí về nghiệm và nhân tử, $L_i$ phải có các nhân tử $x - x_j$ với mọi $j \ne i$. Vậy ta thử tích của chúng, và chia cho giá trị của tích đó tại $x_i$:
$$ L_i(x) = \frac{(x - x_0) \cdots (x - x_{i-1})(x - x_{i+1}) \cdots (x - x_n)}{(x_i - x_0) \cdots (x_i - x_{i-1})(x_i - x_{i+1}) \cdots (x_i - x_n)}. $$
Tử số có $n$ nhân tử, mỗi nhân tử ứng với một mốc khác $x_i$. Các mốc khác nhau, nên mẫu số là một tích các số khác 0, và phân thức xác định.

::: theorem thm:rft-interpolation (Nội suy)
Cho $x_0, \ldots, x_n$ là $n + 1$ số khác nhau, và cho $y_0, \ldots, y_n$ là các số. Khi đó có đúng một đa thức nội suy $p$ cho các điểm $(x_0, y_0), \ldots, (x_n, y_n)$. Đó là
$$ p(x) = y_0\,L_0(x) + y_1\,L_1(x) + \cdots + y_n\,L_n(x). $$
:::

::: proof
Sự tồn tại. Mỗi $L_i$ là một số nhân với một tích của $n$ nhân tử bậc 1, nên nó có bậc $n$. Tại chính mốc của nó, tử số và mẫu số bằng nhau, nên $L_i(x_i) = 1$. Tại một mốc khác $x_j$, tử số có nhân tử $x_j - x_j = 0$, nên $L_i(x_j) = 0$. Bây giờ lấy $p = y_0L_0 + \cdots + y_nL_n$. Theo @prop:poly-degree-sum, $p$ bằng 0 hoặc có bậc nhiều nhất là $n$. Tại mốc $x_j$, mọi hạng tử đều bằng 0 trừ $y_j\,L_j(x_j) = y_j$. Vậy $p(x_j) = y_j$ với mỗi $j$.

Tính duy nhất. Cho $p$ và $q$ là hai đa thức nội suy cho cùng các điểm. Cả hai đều bằng 0 hoặc có bậc nhiều nhất là $n$, và chúng bằng nhau tại $n + 1$ mốc khác nhau. Theo @thm:rft-identity, chúng có cùng các hệ số, nên $p = q$.
:::

Công thức của $p$ là *dạng Lagrange*. @fig:rft-lagrange minh họa nó với ba điểm ở đầu mục này.

::: example ex:rft-lagrange
Với các mốc 0, 1, 2 ta được
$$ L_0(x) = \frac{(x - 1)(x - 2)}{(0 - 1)(0 - 2)} = \frac{(x - 1)(x - 2)}{2}, \quad L_1(x) = \frac{x(x - 2)}{1 \cdot (-1)} = -x(x - 2), \quad L_2(x) = \frac{x(x - 1)}{2 \cdot 1}. $$
Với các giá trị 1, 3 và 7:
$$ p(x) = \frac{(x - 1)(x - 2)}{2} - 3x(x - 2) + \frac{7x(x - 1)}{2} = \frac{8x^2 - 10x + 2}{2} - 3x^2 + 6x = x^2 + x + 1. $$
Kiểm tra: $p(0) = 1$, $p(1) = 3$ và $p(2) = 7$. Theo định lí, $y = x^2 + x + 1$ là parabol hay đường thẳng duy nhất đi qua ba điểm đó.
:::

::: figure fig:rft-lagrange {fig=s17-rft-lagrange width=1}
(a) Các phần $L_0$, $L_1$ và $L_2$ với các mốc 0, 1 và 2. Mỗi phần có giá trị 1 tại mốc của chính nó và cắt trục $x$ tại hai mốc còn lại. (b) Tổng $1 \cdot L_0 + 3 \cdot L_1 + 7 \cdot L_2 = x^2 + x + 1$ đi qua các điểm $(0, 1)$, $(1, 3)$ và $(2, 7)$.
:::

## Cách thứ hai: thêm từng điểm một

Dạng Lagrange cho đa thức trong một bước. Một cách khác thêm từng điểm một, và khi tính bằng tay nó thường ngắn hơn. Bắt đầu với số 1, số này khớp với điểm thứ nhất $(0, 1)$. Để khớp cả điểm thứ hai, hãy cộng thêm một bội của $x$, bội này bằng 0 tại mốc thứ nhất: $1 + bx$ với $1 + b = 3$, nên $b = 2$. Để khớp điểm thứ ba, hãy cộng thêm một bội của $x(x - 1)$, bội này bằng 0 tại hai mốc đầu tiên: $1 + 2x + c\,x(x - 1)$ với $1 + 4 + 2c = 7$, nên $c = 1$. Kết quả là
$$ 1 + 2x + x(x - 1) = x^2 + x + 1, $$
cùng một đa thức, đúng như phần duy nhất của định lí đã hứa.

::: example ex:rft-sequence
Một dãy số bắt đầu bằng $1, 3, 7, 13, 21$. Hiệu của các số kề nhau là $2, 4, 6, 8$, và chúng tăng thêm 2 mỗi lần. Điều này gợi ý một đa thức bậc 2 theo vị trí $n = 0, 1, 2, 3, 4$. Đa thức đi qua ba điểm đầu tiên $(0, 1)$, $(1, 3)$ và $(2, 7)$ là $x^2 + x + 1$, theo phần trên. Nó cũng cho $3^2 + 3 + 1 = 13$ và $4^2 + 4 + 1 = 21$, nên nó khớp với cả năm số hạng.
:::

Ví dụ này tìm một đa thức khớp với các số hạng đã cho. Nó không chứng minh rằng dãy số tiếp tục theo cách đó. Dãy số chỉ là năm số mà ta được cho, và có nhiều quy tắc khớp với chúng.

## Những danh sách không xác định số hạng tiếp theo

::: example ex:rft-same-node
Đây là một phản ví dụ. Không có đa thức nội suy nào cho các điểm $(1, 2)$ và $(1, 5)$. Một đa thức có một giá trị tại 1, nên đồ thị của nó không thể đi qua cả hai điểm. Định lí cần các mốc khác nhau. Cùng một mốc với cùng một giá trị, chẳng hạn $(1, 2)$ hai lần, cho một điểm chứ không phải hai điểm.
:::

::: pitfall pit:rft-next-term
Một danh sách các giá trị không xác định giá trị tiếp theo. Danh sách 1, 2, 4, 8, 16 trông giống các lũy thừa của 2, với 32 là số tiếp theo. Nhưng đa thức nội suy cho các điểm $(n, 2^n)$ với $n = 0, 1, 2, 3, 4$ là
$$ p(x) = \frac{x^4 - 2x^3 + 11x^2 + 14x + 24}{24}, $$
và $p(5) = 31$ (@fig:rft-powers-of-two). Cả hai quy tắc đều cho 1, 2, 4, 8, 16, và chúng khác nhau sau đó. Thật ra, với mỗi số $c$ có một đa thức đi qua năm điểm này và $(5, c)$. Vậy một phỏng đoán về số hạng tiếp theo cần một lí do, chứ không chỉ một quy luật.
:::

::: figure fig:rft-powers-of-two {fig=s17-rft-powers-of-two width=0.8}
Các điểm $(n, 2^n)$ với $n = 0, 1, 2, 3, 4$ và đa thức nội suy đi qua chúng. Ứng với 5, đường cong có độ cao 31, trong khi $2^5 = 32$ (điểm rỗng).
:::

::: check chk:rft-interpolate
1. Tìm đa thức nội suy cho các điểm $(1, 4)$ và $(3, 10)$.
2. Tìm đa thức có bậc nhiều nhất là 2 đi qua $(0, 3)$, $(1, 2)$ và $(2, 3)$.
3. Bốn điểm nằm trên đường thẳng $y = 2x - 1$. Đa thức nội suy của chúng là gì?
4. Vì sao không có đa thức nội suy nào cho các điểm $(2, 0)$ và $(2, 1)$?
:::
