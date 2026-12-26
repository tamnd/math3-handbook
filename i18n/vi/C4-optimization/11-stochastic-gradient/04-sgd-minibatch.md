---
title: "Lô nhỏ và lấy trung bình"
source: content/C4-optimization/11-stochastic-gradient/04-sgd-minibatch.md
source_hash: "6ff420ae"
translator: agent
reviewed_by: ""
---

Mức nền của một cỡ bước hằng tỉ lệ với phương sai của gradient ngẫu nhiên. Có hai cách hạ mức nền này mà không cần bước nhỏ hơn: lấy trung bình nhiều gradient trong mỗi bước, hoặc lấy trung bình các điểm lặp.

## Các lô nhỏ

::: definition def:sgd-minibatch (Lô nhỏ)
Một **lô nhỏ** cỡ $b$ là một danh sách các chỉ số $i_1, \dots, i_b$ lấy từ $\{1, \dots, n\}$. Khi lấy mẫu có hoàn lại, các chỉ số độc lập và phân phối đều. Khi lấy mẫu không hoàn lại, chúng là $b$ chỉ số phân biệt, và mọi danh sách gồm $b$ chỉ số phân biệt đều có cùng xác suất. Gradient lô nhỏ tại $x$ là
$$ g = \frac1b \sum_{l=1}^b \nabla f_{i_l}(x) . $$ {#eq:sgd-minibatch}
SGD lô nhỏ là @eq:sgd-step với $g$ thay cho $\nabla f_{i_k}(x_k)$, với một lô nhỏ mới ở mỗi bước.
:::

::: lean def:sgd-minibatch
:::

::: algorithm alg:sgd-minibatch (SGD lô nhỏ) {lean="none: thủ tục rút các chỉ số ngẫu nhiên, nên kết quả của nó là ngẫu nhiên và không có giá trị chính xác để chứng minh"}
Đầu vào: các số hạng $f_1, \dots, f_n$, một điểm xuất phát $x_0$, các bước $\alpha_k$, cỡ lô $b$, một số bước $K$, và lựa chọn lấy mẫu có hay không hoàn lại.
1. đặt $x = x_0$
2. với $k = 0, 1, \dots, K - 1$:
3. | rút một lô nhỏ $i_1, \dots, i_b$
4. | đặt $g = \frac1b \sum_{l=1}^b \nabla f_{i_l}(x)$
5. | đặt $x = x - \alpha_k g$
6. trả về $x$
:::

Hàm `Minibatch` trong `examples/C4/stochastic/` rút các chỉ số không hoàn lại bằng $b$ bước đầu tiên của một phép xáo trộn ngẫu nhiên.

::: proposition prop:sgd-minibatch-variance (Phương sai của một lô nhỏ) {lean="none: các công thức phương sai cần các tổng trên mọi lô nhỏ có hoàn lại và không hoàn lại, điều dài để chứng minh trong Lean"}
Gradient lô nhỏ @eq:sgd-minibatch thỏa mãn $\mathbb{E}\, g = \nabla f(x)$ trong cả hai trường hợp. Khi lấy mẫu có hoàn lại,
$$ \mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} , $$ {#eq:sgd-minibatch-variance}
và khi lấy mẫu không hoàn lại, với $b \le n$,
$$ \mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} \cdot \frac{n - b}{n - 1} . $$ {#eq:sgd-minibatch-without}
:::

::: proof
Trong cả hai trường hợp mỗi chỉ số $i_l$ phân phối đều, nên mỗi số hạng của @eq:sgd-minibatch có trung bình $\frac1b \nabla f(x)$ theo @prop:sgd-unbiased, và $\mathbb{E}\, g = \nabla f(x)$ theo tính tuyến tính. Đặt $z_l = \nabla f_{i_l}(x) - \nabla f(x)$, để $g - \nabla f(x) = \frac1b \sum_l z_l$ và
$$ \Big\lVert \sum_{l=1}^b z_l \Big\rVert^2 = \sum_{l=1}^b \lVert z_l \rVert^2 + \sum_{l \ne m} \langle z_l, z_m \rangle . $$
Mỗi $\mathbb{E} \lVert z_l \rVert^2$ bằng $\sigma^2(x)$. Khi lấy mẫu có hoàn lại, $z_l$ và $z_m$ độc lập với trung bình $0$, nên mỗi số hạng chéo có trung bình $0$ theo @thm:rvr-independent, áp dụng cho từng thành phần. Điều này cho $b \sigma^2(x)/b^2$. Khi lấy mẫu không hoàn lại, cặp $(i_l, i_m)$ phân phối đều trên $n(n-1)$ cặp chỉ số phân biệt. Viết $w_i = \nabla f_i(x) - \nabla f(x)$, để $\sum_i w_i = 0$. Khi đó
$$ \mathbb{E} \langle z_l, z_m \rangle = \frac{1}{n(n-1)} \sum_{i \ne j} \langle w_i, w_j \rangle = \frac{1}{n(n-1)} \Big( \Big\lVert \sum_i w_i \Big\rVert^2 - \sum_i \lVert w_i \rVert^2 \Big) = -\frac{\sigma^2(x)}{n - 1} . $$
Có $b(b-1)$ số hạng chéo, nên $\mathbb{E} \lVert g - \nabla f(x) \rVert^2 = \frac{\sigma^2(x)}{b} \big( 1 - \frac{b - 1}{n - 1} \big)$, đó chính là @eq:sgd-minibatch-without.
:::

Một lô nhỏ cỡ $b$ chia phương sai cho $b$ và tốn $b$ gradient của các số hạng. Hai hiệu ứng này triệt tiêu nhau trong giai đoạn có nhiễu: một bước với $b$ gradient và bước $\alpha$ làm tốt xấp xỉ như $b$ bước, mỗi bước dùng một gradient và bước $\alpha/b$. Khi lấy mẫu không hoàn lại, phương sai nhỏ hơn một chút, và nó bằng $0$ với $b = n$, khi đó $g = \nabla f(x)$.

Lợi ích của các lô nhỏ nằm ở chỗ khác. Các $b$ gradient của một lô có thể được tính song song, nên một bước tốn khoảng thời gian của một gradient trên một máy có $b$ bộ xử lý. Và một gradient ít nhiễu hơn cho phép một bước dài hơn, cho tới bước của phương pháp hạ gradient khi $b = n$.

Sự đánh đổi này là chính xác trên ví dụ trung bình. Cố định lượng công việc ở một lượt, tức $n$ gradient của các số hạng, và dùng $n/b$ bước với các lô cỡ $b$ và bước $\alpha$. Nhiễu có phương sai $\sigma^2/b$, nên @eq:sgd-mean-floor với $\sigma^2/b$ và $k = n/b$ cho sai số
$$ \mathbb{E}(x - \bar a)^2 = q e_0 + \frac{\alpha \sigma^2}{b (2 - \alpha)} (1 - q) , \qquad q = (1 - \alpha)^{2n/b} . $$ {#eq:sgd-batch-tradeoff}
Số hạng thứ nhất, đến từ điểm xuất phát, tăng theo $b$, vì có ít bước hơn. Số hạng thứ hai, đến từ nhiễu, giảm như $1/b$. @fig:sgd-minibatch vẽ sai số cho các số của @fig:sgd-mean với $\alpha = 0.1$.

::: figure fig:sgd-minibatch {fig=c4-sgd-minibatch width=1}
Sai số @eq:sgd-batch-tradeoff sau một lượt SGD lô nhỏ trên trung bình của $1000$ số, với bước $0.1$ từ $x_0 = 3$, theo cỡ lô $b$ chạy qua các ước của $1000$, trên thang lôgarit. Các đường nét đứt là phần đến từ điểm xuất phát và phần đến từ nhiễu, và các hình tròn là trung bình trên $1000$ lần chạy tại $b = 1, 5, 20, 50, 200$. Sai số là $0.0173$ với $b = 1$ và $7.47$ với $b = 1000$, và nó nhỏ nhất tại $b = 20$, bằng $0.00111$.
:::

Các lô rút không hoàn lại đổi sai số tốt nhất, tại $b = 20$, thành $0.00109$, vì $(n - b)/(n - 1) = 0.98$.

Trong thực hành, các chỉ số thường được xáo trộn ở đầu mỗi lượt, gọi là một epoch, rồi được dùng theo thứ tự. Cách này thường hoạt động tốt hơn các lần rút độc lập, nhưng khi đó các bước của một epoch không độc lập, và việc phân tích khó hơn.

## Lấy trung bình các điểm lặp

Trên bài toán bình phương tối thiểu, SGD với một cỡ bước hằng đúng theo trung bình. Gradient $\nabla f(x) = H(x - x^*)$ với $H = A^{\mathsf T} A/n$ tuyến tính theo $x$, nên @eq:sgd-last-index cho
$$ \mathbb{E} x_{k+1} - x^* = (I - \alpha H)(\mathbb{E} x_k - x^*) , $$
và $\mathbb{E} x_k \to x^*$ với $0 < \alpha < 2/L$. Các điểm lặp di chuyển ngẫu nhiên quanh $x^*$, không có độ chệch. Trung bình theo thời gian của chúng triệt tiêu phần lớn chuyển động này.

::: definition def:sgd-average (Lấy trung bình các bước lặp)
**Lấy trung bình các bước lặp** trả về, thay cho điểm lặp cuối $x_k$ của SGD, trung bình
$$ \bar x_k = \frac1k \sum_{j=1}^k x_j , \qquad \text{computed as} \quad \bar x_k = \bar x_{k-1} + \frac1k (x_k - \bar x_{k-1}) . $$ {#eq:sgd-average}
:::

::: lean def:sgd-average
:::

::: algorithm alg:sgd-average (SGD với lấy trung bình các bước lặp) {lean="none: thủ tục rút các chỉ số ngẫu nhiên, nên kết quả của nó là ngẫu nhiên và không có giá trị chính xác để chứng minh"}
Đầu vào: như trong @alg:sgd-basic.
1. đặt $x = x_0$ và $\bar x = 0$
2. với $k = 1, \dots, K$:
3. | rút $i$ ngẫu nhiên đều từ $\{1, \dots, n\}$
4. | đặt $x = x - \alpha_{k-1} \nabla f_i(x)$ và $\bar x = \bar x + \frac1k (x - \bar x)$
5. trả về $\bar x$
:::

Trung bình tốn một lần cập nhật vectơ ở mỗi bước và không làm thay đổi lần chạy. Hàm `Average` trong `examples/C4/stochastic/` trả về cả $x_K$ lẫn $\bar x_K$.

@fig:sgd-averaging so sánh điểm lặp cuối với trung bình trên bài toán bình phương tối thiểu của @fig:sgd-opening, với cỡ bước hằng $0.1$. Trung bình giảm $26$ lần từ $k = 10^4$ đến $k = 10^5$. Lúc đầu trung bình kém hơn, vì nó vẫn còn nhớ các điểm lặp ban đầu ở xa $x^*$, một phần giảm như $1/k^2$.

::: figure fig:sgd-averaging {fig=c4-sgd-averaging width=1}
Khoảng cách giá trị trung bình trên $100$ lần chạy SGD với cỡ bước hằng $0.1$ trên bài toán bình phương tối thiểu của @fig:sgd-opening, theo $k$ trên thang lôgarit. Hai đường cong ứng với điểm lặp cuối $x_k$ và với trung bình $\bar x_k$ của @eq:sgd-average. Điểm lặp cuối ở gần $2 \cdot 10^{-3}$ và bằng $2.13 \cdot 10^{-3}$ tại $k = 10^5$. Trung bình bằng $9.97 \cdot 10^{-3}$, $1.49 \cdot 10^{-4}$ và $5.75 \cdot 10^{-6}$ tại $k = 10^3$, $10^4$ và $10^5$. Nó vượt qua điểm lặp cuối ở giữa $k = 10^3$ và $k = 10^4$.
:::

Với các bước giảm chậm hơn $1/k$, việc lấy trung bình là tối ưu theo một nghĩa chính xác. Polyak và Juditsky đã chứng minh điều này dưới các điều kiện về độ trơn, cho các bước như $\alpha_k = c k^{-\gamma}$ với $\frac12 < \gamma < 1$ [@polyak1992]. Khi đó $\sqrt{k} (\bar x_k - x^*)$ hội tụ theo phân phối tới một phân phối chuẩn với ma trận hiệp phương sai $H^{-1} S H^{-1}$. Ở đây $H = \nabla^2 f(x^*)$, và $S$ là ma trận hiệp phương sai của gradient ngẫu nhiên tại $x^*$. Không ước lượng nào dùng $k$ mẫu có hiệp phương sai tiệm cận nhỏ hơn, và phương pháp đạt được điều này mà không cần biết $H$ hay $\mu$.

Trong thực hành, một cỡ bước hằng thường được chạy cho tới khi khoảng cách giá trị ngừng giảm, ở mức nền của nó, rồi được chia cho một thừa số như $2$ hoặc $10$. Mỗi giai đoạn hạ mức nền theo thừa số đó.

::: check chk:sgd-minibatch
Cho $\sigma^2(x) = 2$ và $n = 5$. Tính phương sai của một gradient lô nhỏ với $b = 2$ khi lấy mẫu có hoàn lại và không hoàn lại, và với $b = 5$ khi lấy mẫu không hoàn lại. Trong @eq:sgd-batch-tradeoff với $n = 1000$, $\alpha = 0.1$ và $b = 1000$, tính $q$, và giải thích vì sao sai số gần $0.81 e_0$.
:::
