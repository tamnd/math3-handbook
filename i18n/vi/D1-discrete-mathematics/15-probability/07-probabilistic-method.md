---
title: Phương pháp xác suất
source: content/D1-discrete-mathematics/15-probability/07-probabilistic-method.md
source_hash: "08941700"
translator: agent
reviewed_by: ""
---

Xác suất có thể chứng minh một đối tượng tồn tại mà không cần xây dựng nó. Hãy chọn một đối tượng ngẫu nhiên. Nếu nó có tính chất bạn muốn với một xác suất dương, thì có một đối tượng nào đó có tính chất này. Đây là **phương pháp xác suất**, mà P. Erdős đã biến thành một công cụ trung tâm của tổ hợp. Dạng đơn giản nhất của nó chỉ cần tính tuyến tính của kỳ vọng.

## Hai nguyên lý

::: proposition prop:dp-first-moment (Hai nguyên lý của phương pháp)
Cho $X$ là một biến ngẫu nhiên trên một không gian hữu hạn.

1. Có một kết cục $\omega$ với $X(\omega) \ge \mathbb{E}[X]$, và có một kết cục với $X(\omega) \le \mathbb{E}[X]$.
2. Nếu $X$ nhận giá trị trong $\{0, 1, 2, \dots\}$ và $\mathbb{E}[X] < 1$, thì $\mathbb{P}(X = 0) > 0$, nên có một kết cục với $X(\omega) = 0$.
:::

::: proof
Phần 1: nếu $X(\omega) < \mathbb{E}[X]$ với mọi kết cục, thì $\mathbb{E}[X] = \sum_\omega p(\omega) X(\omega) < \sum_\omega p(\omega) \, \mathbb{E}[X] = \mathbb{E}[X]$, điều này không thể xảy ra. Nửa còn lại cũng vậy, với các bất đẳng thức đảo chiều. Phần 2: theo @prop:dp-markov với $a = 1$, $\mathbb{P}(X \ge 1) \le \mathbb{E}[X] < 1$, và $X \ge 1$ ở mọi chỗ $X \ne 0$.
:::

::: lean prop:dp-first-moment
:::

Phần 1 nói rằng một biến ngẫu nhiên không thể luôn nằm dưới trung bình của nó. Phần 2 nói rằng nếu số biến cố xấu kỳ vọng nhỏ hơn 1, thì với một xác suất dương, không biến cố nào trong số đó xảy ra.

## Một lát cắt lớn

::: definition def:dp-cut (Lát cắt)
Cho $G$ là một đồ thị với tập đỉnh $V$. Với một tập con $S \subseteq V$, **lát cắt** $(S, V \setminus S)$ là tập các cạnh có một đầu trong $S$ và một đầu trong $V \setminus S$. Kích thước của nó là số các cạnh này.
:::

::: lean def:dp-cut
:::

Một đồ thị phải có một lát cắt lớn đến đâu? Một đồ thị hai phía có một lát cắt chứa mọi cạnh của nó. Đồ thị đầy đủ $K_3$ không có lát cắt nào chứa nhiều hơn 2 trong 3 cạnh của nó. Một tập $S$ ngẫu nhiên cho một cận tổng quát.

::: proposition prop:large-cut (Mọi đồ thị đều có một lát cắt lớn)
Mọi đồ thị có $m$ cạnh đều có một lát cắt với ít nhất $m/2$ cạnh.
:::

::: proof
Đặt mỗi đỉnh vào $S$ với xác suất $1/2$, một cách độc lập: không gian là không gian đều trên mọi tập con $S \subseteq V$. Gọi $X$ là kích thước của lát cắt $(S, V \setminus S)$. Với một cạnh $uv$, gọi $A_{uv}$ là biến cố $u$ và $v$ nằm ở hai phía khác nhau. Trong bốn cách chọn đồng khả năng các phía của $u$ và $v$, có hai cách tách chúng ra, nên $\mathbb{P}(A_{uv}) = 1/2$. Bây giờ $X$ đếm các biến cố $A_{uv}$ xảy ra, nên $\mathbb{E}[X] = m/2$ theo @eq:dp-count-mean. Theo phần 1 của @prop:dp-first-moment, có một tập $S$ với $X \ge m/2$.
:::

::: lean prop:large-cut
:::

@fig:large-cut cho thấy một lát cắt ngẫu nhiên của đồ thị Petersen. Chứng minh không cho quy tắc nào để tìm $S$, nhưng kỳ vọng cũng giúp được việc đó. Nếu bạn chạy `RandomCut` trong `examples/D1/simulate` vài lần, một nửa số cạnh là một kết quả điển hình, và vài lần thử sẽ tìm được một lát cắt ít nhất lớn như vậy. @exr:dp-cut-greedy đưa ra một phương pháp tìm được một lát cắt như vậy mà hoàn toàn không cần tính ngẫu nhiên.

::: figure fig:large-cut {fig=d1-large-cut width=0.95}
Một lát cắt ngẫu nhiên của đồ thị Petersen, đồ thị có 15 cạnh. (a) Một đồng xu cân đối đặt mỗi đỉnh vào phía sáng hoặc phía tối; 9 cạnh đậm nối hai phía. (b) Phân phối của kích thước lát cắt trên tất cả $2^{10}$ cách chọn các phía. Trung bình của nó là $15/2$, được đánh dấu bằng đường nét đứt, nên có một lát cắt với ít nhất 8 cạnh. Lát cắt lớn nhất có 12 cạnh.
:::

## Đồ thị không có clique lớn và không có tập độc lập lớn

Một clique kích thước $k$ trong một đồ thị là một tập $k$ đỉnh đôi một kề nhau. Một tập độc lập kích thước $k$ là một tập $k$ đỉnh không có cạnh nào giữa chúng. Định lý Ramsey của Chương 14 nói rằng mọi đồ thị có đủ nhiều đỉnh đều có một trong hai thứ này. Bao nhiêu đỉnh là đủ? Năm 1947, Erdős chỉ ra rằng câu trả lời tăng theo hàm mũ của $k$. Lập luận của ông là ứng dụng đầu tiên của phương pháp xác suất.

::: proposition prop:dp-random-graph (Một đồ thị không có cả hai)
Cho $k \ge 3$ và $n \le 2^{k/2}$. Khi đó có một đồ thị trên $n$ đỉnh không có clique kích thước $k$ và không có tập độc lập kích thước $k$.
:::

::: proof
Lấy các đỉnh $1, \dots, n$, và cho mỗi cặp trong $\binom{n}{2}$ cặp là một cạnh với xác suất $1/2$, một cách độc lập. Như vậy mỗi đồ thị trong $2^{\binom{n}{2}}$ đồ thị trên các đỉnh này có cùng trọng số. Với một tập $K$ gồm $k$ đỉnh, gọi $A_K$ là biến cố $K$ là một clique hoặc một tập độc lập. $\binom{k}{2}$ cặp bên trong $K$ phải đều là cạnh hoặc đều không là cạnh, nên $\mathbb{P}(A_K) = 2 \cdot 2^{-\binom{k}{2}}$.

Gọi $X$ là số biến cố $A_K$ xảy ra. Theo @eq:dp-count-mean,
$$ \mathbb{E}[X] = \binom{n}{k} 2^{1 - \binom{k}{2}} < \frac{n^k}{k!} \cdot 2^{1 - k(k-1)/2} \le \frac{2^{k^2/2}}{k!} \cdot 2^{1 - k^2/2 + k/2} = \frac{2^{1 + k/2}}{k!} . $$
Ở đây ta đã dùng $\binom{n}{k} \le n^k / k!$ và $n^k \le 2^{k^2/2}$. Với $k \ge 3$, vế phải nhỏ hơn 1, vì $k! \ge 2^{1 + k/2}$ đúng với $k = 3$ và vế trái tăng nhanh hơn. Theo phần 2 của @prop:dp-first-moment, có một đồ thị với $X = 0$.
:::

::: lean prop:dp-random-graph
:::

Theo ngôn ngữ của Chương 14, điều này chứng minh $R(k, k) > 2^{k/2}$, chính là @thm:erdos-lower-bound. Với $k = 20$, nó cho một đồ thị trên 1024 đỉnh không có clique và không có tập độc lập kích thước 20. Chưa ai biết cách xây dựng một đồ thị như vậy với $k$ lớn: các cách xây dựng tường minh tốt nhất yếu hơn nhiều so với cách ngẫu nhiên.

::: remark rem:dp-method-limits (Phương pháp cho ta những gì)
Phương pháp chứng minh sự tồn tại, và thường nó cho nhiều hơn thế: trong @prop:large-cut, một tập ngẫu nhiên là tốt với một xác suất không nhỏ, nên vài lần thử ngẫu nhiên sẽ tìm được một tập như vậy. Trong @prop:dp-random-graph, kỳ vọng nhỏ hơn 1 rất nhiều khi $k$ lớn, nên gần như mọi đồ thị đều thỏa mãn. Thế nhưng để kiểm tra một đồ thị cho trước có 1024 đỉnh xem có clique kích thước 20 hay không, bạn sẽ phải xét khoảng $\binom{1024}{20}$ tập.
:::

::: check chk:dp-method
1. @prop:large-cut cho gì với đồ thị đầy đủ $K_4$? Tìm một lát cắt của $K_4$ có kích thước đó.
2. Trong chứng minh của @prop:dp-random-graph với $k = 4$ và $n = 4$, hãy tính $\mathbb{E}[X]$.
3. Một biến ngẫu nhiên nhận giá trị nguyên có trung bình $2.5$. Hãy chỉ ra rằng nó nhận một giá trị ít nhất bằng 3 tại một kết cục nào đó.
:::
