---
title: "Đồ thị của hàm số"
source: content/S17-functions-and-graphs/01-function-machine/03-dom-graph.md
source_hash: "d2a509d1"
translator: agent
reviewed_by: ""
---

Một bảng cho thấy một vài giá trị của một hàm số. Một đồ thị cho thấy tất cả các giá trị cùng một lúc. Trong S14, Chương 1, và trong S15, Chương 9, ta đã vẽ đồ thị của các đường thẳng và các parabol. Bây giờ ta định nghĩa đồ thị của một hàm số bất kỳ, và tìm xem những đường cong nào trong mặt phẳng là đồ thị.

## Các điểm của đồ thị

::: definition def:dom-graph (Đồ thị của hàm số)
Cho $f$ là một hàm số có tập xác định và tập đích là các tập số thực. **Đồ thị của hàm số** $f$ là tập tất cả các điểm $(x, f(x))$ của mặt phẳng tọa độ, với $x$ thuộc tập xác định của $f$.
:::

Vậy một điểm $(a, b)$ nằm trên đồ thị của $f$ khi và chỉ khi hai điều kiện được thỏa mãn: $a$ thuộc tập xác định, và $b = f(a)$. Tọa độ thứ nhất là đầu vào, và tọa độ thứ hai là đầu ra. Ta cũng nói rằng đồ thị của $f$ là đường cong có phương trình $y = f(x)$.

::: example ex:dom-on-graph
Cho $f(x) = x^2 + 1$. Điểm $(2, 5)$ có nằm trên đồ thị không? Có, vì $f(2) = 4 + 1 = 5$. Điểm $(-3, 8)$ có nằm trên đồ thị không? Không, vì $f(-3) = 10 \ne 8$. Điểm $(5, 2)$ có nằm trên đồ thị không? Không: $f(5) = 26$. Điểm $(2, 5)$ nằm trên đồ thị, nhưng khi đổi thứ tự các tọa độ thì không.
:::

Đồ thị của một hàm số có tập xác định hữu hạn là một tập hữu hạn điểm, như trong @fig:dom-temperature. Khi tập xác định là một khoảng, đồ thị thường là một đường cong. Một hình vẽ chỉ cho thấy một phần của nó, và chỉ chính xác đến mức của cây bút chì. Định nghĩa, chứ không phải hình vẽ, quyết định những điểm nào thuộc đồ thị.

## Phép thử đường thẳng đứng

Những tập điểm nào là đồ thị của hàm số? Hãy nhìn một đường thẳng đứng $x = a$. Các điểm của nó có tọa độ thứ nhất là $a$. Một điểm của đồ thị của $f$ có tọa độ thứ nhất $a$ phải là điểm $(a, f(a))$. Chỉ có một điểm như vậy, và chỉ khi $a$ thuộc tập xác định.

::: theorem thm:dom-vertical-line (Phép thử đường thẳng đứng)
Cho $G$ là một tập điểm của mặt phẳng tọa độ. Khi đó $G$ là đồ thị của một hàm số khi và chỉ khi mỗi đường thẳng đứng cắt $G$ tại nhiều nhất một điểm. Trong trường hợp đó, tập xác định của hàm số là tập các số $a$ mà đường thẳng $x = a$ cắt $G$.
:::

Điều kiện này là **phép thử đường thẳng đứng**.

::: proof
Trước hết cho $G$ là đồ thị của một hàm số $f$ có tập xác định $A$. Lấy một đường thẳng đứng $x = a$. Nếu đường thẳng cắt $G$ tại một điểm $(a, b)$, thì $a$ thuộc $A$ và $b = f(a)$, theo định nghĩa đồ thị. Vậy mọi điểm chung của đường thẳng và $G$ đều là điểm $(a, f(a))$. Có nhiều nhất một điểm như vậy.

Bây giờ cho mỗi đường thẳng đứng cắt $G$ tại nhiều nhất một điểm. Gọi $A$ là tập các số $a$ mà đường thẳng $x = a$ cắt $G$. Với $a$ thuộc $A$, đường thẳng $x = a$ cắt $G$ tại đúng một điểm $(a, b)$. Đặt $f(a) = b$. Điều này cho mỗi phần tử của $A$ đúng một đầu ra, nên $f$ là một hàm số có tập xác định $A$. Đồ thị của nó là tập các điểm $(a, f(a))$, và đó là tất cả các điểm của $G$. Vậy $G$ là đồ thị của $f$.
:::

::: example ex:dom-circle
Đường tròn $x^2 + y^2 = 25$ không qua được phép thử (@fig:dom-vlt, hình (b)). Đường thẳng $x = 3$ cắt nó tại $(3, 4)$ và tại $(3, -4)$, vì $9 + 16 = 25$. Vậy đường tròn không phải là đồ thị của một hàm số: đầu vào 3 sẽ cần hai đầu ra.

Nửa trên của đường tròn qua được phép thử. Trên nó $y \ge 0$, nên $y = \sqrt{25 - x^2}$. Với mỗi $a$ thỏa mãn $-5 \le a \le 5$, đường thẳng $x = a$ cắt nửa trên tại đúng một điểm, và với các $a$ khác thì không cắt tại điểm nào. Vậy nửa trên là đồ thị của hàm số $x \mapsto \sqrt{25 - x^2}$ có tập xác định gồm các số từ $-5$ đến $5$.
:::

::: figure fig:dom-vlt {fig=s17-dom-vlt width=1}
Phép thử đường thẳng đứng. (a) Parabol $y = x^2 - 2$ cắt mỗi đường thẳng đứng một lần: nó là một đồ thị. (b) Đường thẳng $x = 3$ cắt đường tròn $x^2 + y^2 = 25$ hai lần: nó không phải là một đồ thị. (c) Đường thẳng $x = 4$ cắt đường cong $x = y^2$ tại $(4, 2)$ và $(4, -2)$: nó không phải là một đồ thị.
:::

::: pitfall pit:dom-horizontal-test (Sai hướng)
Phép thử dùng các đường thẳng đứng, không phải các đường thẳng nằm ngang. Parabol $y = x^2$ cắt đường thẳng nằm ngang $y = 4$ hai lần, tại $x = 2$ và $x = -2$, và nó vẫn là đồ thị của một hàm số. Một đường thẳng nằm ngang cắt một đồ thị hai lần cho thấy hai đầu vào có cùng một đầu ra, và điều này được phép. Chương 6 dùng các đường thẳng nằm ngang cho một câu hỏi khác.
:::

## Đọc một đồ thị

Một đồ thị trả lời các câu hỏi về hàm số mà không cần công thức.

1. Giá trị $f(a)$: đi từ $a$ trên trục $x$ theo phương thẳng đứng đến đồ thị, rồi theo phương nằm ngang đến trục $y$.
2. Tập xác định: tập các điểm của trục $x$ nằm dưới hoặc trên đồ thị. Nó là bóng của đồ thị trên trục $x$.
3. Tập giá trị: bóng của đồ thị trên trục $y$.
4. Các nghiệm của $f(x) = c$: các tọa độ thứ nhất của những điểm mà đường thẳng nằm ngang $y = c$ cắt đồ thị.

Một kết quả đọc từ hình vẽ chỉ là gần đúng. Khi đó công thức cho câu trả lời chính xác.

::: example ex:dom-read
Cho $f(x) = \frac12 (x + 1)(x - 1)(x - 3)$ với mọi số thực $x$ (@fig:dom-read). Đồ thị cắt trục $x$ tại $-1$, $1$ và $3$, nên đó là các nghiệm của $f(x) = 0$. Đồ thị cắt trục $y$ tại $f(0) = \frac12 \cdot 1 \cdot (-1) \cdot (-3) = \frac32$.

Những đầu vào nào cho giá trị $\frac32$? Đường thẳng nằm ngang $y = \frac32$ cắt đồ thị ba lần, tại khoảng $x = -0.3$, $x = 0$ và $x = 3.3$. Bây giờ đến phần đại số. Khai triển: $f(x) = \frac12 (x^3 - 3x^2 - x + 3)$. Phương trình $f(x) = \frac32$ trở thành $x^3 - 3x^2 - x + 3 = 3$, tức là $x(x^2 - 3x - 1) = 0$. Vậy $x = 0$ hoặc $x^2 - 3x - 1 = 0$. Công thức nghiệm cho
$$ x = \frac{3 + \sqrt{13}}{2} \approx 3.30, \qquad x = \frac{3 - \sqrt{13}}{2} \approx -0.30. $$
Kết quả đọc từ đồ thị chính xác đến một chữ số thập phân.
:::

::: figure fig:dom-read {fig=s17-dom-read width=0.8}
Đồ thị của $f(x) = \frac12 (x + 1)(x - 1)(x - 3)$ và đường thẳng nằm ngang $y = \frac32$. Đường thẳng cắt đồ thị tại $x = 0$ và tại $x = \frac{3 \pm \sqrt{13}}{2}$, khoảng $-0.30$ và $3.30$.
:::

::: example ex:dom-two-graphs
Khi nào $x^2 - 2x$ lớn hơn $x + 4$? Hãy vẽ đồ thị của $f(x) = x^2 - 2x$ và $g(x) = x + 4$. Hai đồ thị gặp nhau khi $x^2 - 2x = x + 4$, tức là $x^2 - 3x - 4 = (x - 4)(x + 1) = 0$, tại $x = -1$ và $x = 4$. Parabol nằm phía trên đường thẳng ở bên trái $-1$ và ở bên phải $4$. Vậy $f(x) > g(x)$ khi và chỉ khi $x < -1$ hoặc $x > 4$. Chương 12 chứng minh những câu trả lời như vậy bằng một bảng xét dấu.
:::

::: check chk:dom-graph
1. Cho $f(x) = 2x^2 - 3$. Những điểm nào trong các điểm $(1, -1)$, $(-2, 5)$, $(0, 3)$ và $(-1, -1)$ nằm trên đồ thị của nó?
2. Đường thẳng $x = 2$ có phải là đồ thị của một hàm số không? Đường thẳng $y = 2$ thì sao?
3. Đường cong $y^2 = x + 1$ có phải là đồ thị của một hàm số không? Nửa dưới $y = -\sqrt{x + 1}$ của nó thì sao?
4. Trong @ex:dom-read, phương trình $f(x) = 5$ có bao nhiêu nghiệm? Hãy dùng đồ thị.
:::
