---
title: "Màu"
source: content/C7-combinatorial-optimization/11-semidefinite/08-sdpr-coloring.md
source_hash: "db16f963"
translator: agent
reviewed_by: ""
---

Có người nói với bạn rằng một đồ thị có một triệu đỉnh có một cách tô ba màu, nhưng không nói cách tô đó. Tìm nó là NP-khó (@thm:ckl-colouring). Bạn cần bao nhiêu màu nếu bạn phải làm nhanh? Thuật toán tham lam dùng nhiều nhất $\Delta + 1$ màu, trong đó $\Delta$ là bậc lớn nhất (@thm:greedy-bound). Nó không dùng gì đến gợi ý kia.

## Ba hướng

Có thể vẽ ba màu thành ba vectơ đơn vị trong mặt phẳng với các góc 120 độ. Hai vectơ khác nhau có tích trong $-\frac12$. Nếu một đồ thị có một cách tô ba màu, hãy cho mỗi đỉnh vectơ của màu của nó. Khi đó hai đỉnh kề nhau có tích trong $-\frac12$. Bây giờ ta quên mặt phẳng và các màu, và chỉ giữ tính chất này.

::: definition def:sdpr-vector-coloring (Phép tô màu vectơ) {lean="none: Mathlib có SimpleGraph.Coloring, nhưng không có cách tô màu bằng vectơ"}
Một **phép tô màu vectơ** của một đồ thị với ba màu là một vectơ đơn vị $v_i$ cho mỗi đỉnh $i$ sao cho $v_i \cdot v_j \le -\frac12$ với mỗi cạnh $ij$.
:::

Điều kiện này nói rằng hai đỉnh kề nhau có góc ít nhất 120 độ. Với $k \ge 2$ màu, ta lấy cận $-\frac{1}{k-1}$, là tích trong của $k$ vectơ đơn vị ở một vị trí đối xứng. Chu trình có năm đỉnh có một phép tô màu vectơ trong mặt phẳng, với các góc 144 độ. Một đồ thị có $K_4$ thì không có phép tô nào như vậy: bốn vectơ đơn vị có các tích trong nhiều nhất là $-\frac12$ có tổng với bình phương độ dài nhiều nhất là $4 - 12 \cdot \frac12 < 0$.

Phải chăng một phép tô màu vectơ cũng chính là một cách tô màu? Trong mặt phẳng thì đúng, xem @exr:sdpr-dimension. Trong không gian thì không.

::: example ex:sdpr-groetzsch (Các vectơ cho một đồ thị cần bốn màu)
Đồ thị Grötzsch có 11 đỉnh: một chu trình $x_1, \dots, x_5$, các đỉnh $y_i$ được nối với hai đỉnh kề của $x_i$ trong chu trình, và một đỉnh $z$ được nối với mọi $y_i$. Nó không có cách tô ba màu nào (@exr:col-mycielski). Nhưng nó có một phép tô màu vectơ trong $\mathbb{R}^3$. Gọi $p_i$ là điểm ở góc $144^\circ \cdot i$ trên đường tròn đơn vị của mặt phẳng, và lấy $(p_i, 0)$ cho $x_i$, $\bigl( \frac{\sqrt3}{2} p_i, \frac12 \bigr)$ cho $y_i$ và $(0, 0, -1)$ cho $z$. Các cạnh $x_i x_{i+1}$ có $\cos 144^\circ = -0.809\ldots$ Các cạnh từ $y_i$ đến $x_{i \pm 1}$ có $\frac{\sqrt3}{2} \cos 144^\circ = -0.700\ldots$ Các cạnh $y_i z$ có đúng $-\frac12$.
:::

Vậy phép tô màu vectơ là một sự nới lỏng của cách tô màu. Nó là một bài toán quy hoạch vectơ: cực tiểu hóa một số $t$ với điều kiện $v_i \cdot v_j \le t$ cho mỗi cạnh và $v_i \cdot v_i = 1$. Với một đồ thị tô được bằng ba màu, $t$ nhỏ nhất nhiều nhất là $-\frac12$. Các phương pháp được nêu trong Mục 11.5 cũng giải bài toán quy hoạch này. Từ mục đó, ta dùng điều sau mà không chứng minh: chúng tìm được trong thời gian đa thức các vectơ đơn vị với
$$ v_i \cdot v_j \le -\tfrac12 + \eta \quad \text{với mỗi cạnh } ij $$ {#eq:sdpr-nearly}
cho mỗi số hữu tỉ $\eta > 0$ mà ta nêu ra. Cách sửa trong @prop:sdpr-accuracy với $\varepsilon = \frac\eta3$ không làm phần tử nào thay đổi quá $\frac{2\eta}{3}$, và chính chương trình giải mất nhiều nhất $\frac\eta3$.

## Nhiều mặt phẳng cùng một lúc

Một mặt phẳng ngẫu nhiên tách hai đỉnh kề nhau với xác suất ít nhất khoảng $\frac{120}{180} = \frac23$. Xác suất để chúng ở cùng nhau nhiều nhất khoảng $\frac13$. Bây giờ lấy $t$ mặt phẳng ngẫu nhiên độc lập. Chúng cắt không gian thành nhiều nhất $2^t$ vùng, và mỗi vùng là một màu. Hai đỉnh kề nhau chỉ có cùng màu nếu không mặt phẳng nào tách chúng, và xác suất của điều này nhiều nhất khoảng $3^{-t}$. Với mỗi mặt phẳng, số màu tăng gấp 2 lần, và số cạnh xấu giảm 3 lần. @fig:sdpr-coloring cho thấy hai đường thẳng trong mặt phẳng.

::: figure fig:sdpr-coloring {fig=c7-sdpr-coloring width=0.95}
(a) Ba hướng của một cách tô ba màu, với các góc 120 độ. (b) Các vectơ của một phép tô màu vectơ trong mặt phẳng và hai đường thẳng ngẫu nhiên, một đường nét đứt và một đường chấm. Chúng tạo ra bốn vùng với các màu từ 1 đến 4. Đoạn đậm nối hai đỉnh kề nhau trong cùng một vùng, nên cạnh này là cạnh xấu.
:::

::: theorem thm:sdpr-coloring (Karger, Motwani và Sudan) {lean="none: Mathlib không có thuật toán xấp xỉ"}
Cho $G$ là một đồ thị có $n$ đỉnh, có bậc lớn nhất $\Delta \ge 1$ và có một cách tô ba màu mà ta không biết. Khi đó một thuật toán ngẫu nhiên tìm được một cách tô màu của $G$ với nhiều nhất
$$ 8 \, \Delta^{\log_3 2} \, (1 + \log_2 n) = O(\Delta^{0.631} \log n) $$
màu, trong thời gian kỳ vọng đa thức. Ở đây $\log_3 2 = 0.63092\ldots$
:::

::: proof
*Các mặt phẳng.* Đặt $t = \lceil \log_3 \Delta \rceil + 2 \ge 2$. Tính các vectơ với @eq:sdpr-nearly cho $\eta = \frac{1}{2t} \le \frac14$. Sau đó chọn $t$ mặt phẳng ngẫu nhiên độc lập, và cho hai đỉnh cùng màu nếu không mặt phẳng nào tách chúng. Có nhiều nhất $2^t \le 2^{\log_3 \Delta + 3} = 8 \, \Delta^{\log_3 2}$ màu.

*Một cạnh.* Gọi $\theta$ là góc của hai vectơ của một cạnh. Nếu $\cos\theta \le -\frac12$, thì $\theta \ge \frac{2\pi}{3}$. Nếu không, $\cos\theta$ nằm giữa $-\frac12$ và $-\frac12 + \eta \le -\frac14$. Ở đó hàm arccos có đạo hàm với độ lớn $\frac{1}{\sqrt{1 - s^2}} \le \frac{2}{\sqrt3}$, nên $\theta \ge \frac{2\pi}{3} - \frac{2\eta}{\sqrt3}$. Trong cả hai trường hợp,
$$ 1 - \frac\theta\pi \le \frac13 + \frac{2\eta}{\sqrt3 \, \pi} < \frac13 \Bigl( 1 + \frac{6}{5} \eta \Bigr) = \frac13 \Bigl( 1 + \frac{3}{5t} \Bigr) . $$
Các mặt phẳng độc lập với nhau. Vậy xác suất để cạnh này *xấu*, tức là hai đầu mút có cùng màu, nhiều nhất là $3^{-t} (1 + \frac{3}{5t})^t \le 3^{-t} e^{3/5} < 2 \cdot 3^{-t}$.

*Mọi cạnh.* Đồ thị có nhiều nhất $\frac{n\Delta}{2}$ cạnh. Số cạnh xấu kỳ vọng nhỏ hơn $\frac{n \Delta}{2} \cdot 2 \cdot 3^{-t} = n \Delta \, 3^{-t} \le \frac n9$, vì $3^t \ge 9\Delta$. Theo bất đẳng thức Markov, xác suất để số cạnh xấu ít nhất là $\frac n2$ nhiều nhất là $\frac29$. Vậy tính trung bình, sau nhiều nhất $\frac97$ lần thử, ta có ít hơn $\frac n2$ cạnh xấu. Bỏ đi một đầu mút của mỗi cạnh xấu. Khi đó còn lại hơn một nửa số đỉnh, và giữa chúng không có cạnh xấu nào. Các đỉnh này giữ màu của mình.

*Phần còn lại.* Ít hơn $\frac n2$ đỉnh chưa có màu. Cũng các vectơ đó dùng được cho đồ thị trên các đỉnh này, và bậc lớn nhất của nó nhiều nhất là $\Delta$. Vậy hãy lặp lại với các mặt phẳng mới và với $2^t$ màu mới. Sau $j$ vòng, còn ít hơn $\frac{n}{2^j}$ đỉnh. Vậy sau nhiều nhất $1 + \log_2 n$ vòng, không còn đỉnh nào. Các số màu cộng lại thành cận của định lý. Mỗi vòng có thời gian kỳ vọng đa thức.
:::

Nếu $\Delta = 0$, đồ thị không có cạnh nào, và một màu là đủ. Chứng minh chỉ dùng các vectơ chứ không dùng cách tô ba màu. Vậy định lý cũng đúng với mỗi đồ thị có một phép tô màu vectơ, như đồ thị Grötzsch.

Với các bậc nhỏ, thuật toán tham lam tốt hơn cận của chúng ta. Định lý nói về sự tăng trưởng. Karger, Motwani và Sudan còn đưa ra một cách làm tròn thứ hai, lấy các vectơ xa nhất theo một hướng ngẫu nhiên. Cách này cần $O(\Delta^{1/3} \sqrt{\log\Delta} \log n)$ màu [@kargermotwanisudan1998]. Ta không chứng minh điều này ở đây.

::: check chk:sdpr-coloring
1. Đưa ra một phép tô màu vectơ với ba màu cho chu trình có bảy đỉnh trong mặt phẳng.
2. Với $\Delta = 27$, chứng minh dùng bao nhiêu mặt phẳng và bao nhiêu màu trong một vòng?
3. Một đồ thị hai phía có một phép tô màu vectơ với $v_i = \pm e$. Một mặt phẳng ngẫu nhiên duy nhất làm gì với nó?
:::
