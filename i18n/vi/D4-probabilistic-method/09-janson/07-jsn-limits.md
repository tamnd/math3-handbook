---
title: Đuôi trên
source: content/D4-probabilistic-method/09-janson/07-jsn-limits.md
source_hash: "c9f170d8"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Janson chặn xác suất để một số đếm biến cố bằng $0$, và cùng phương pháp đó chặn xác suất để số đếm nhỏ hơn trung bình của nó rất nhiều (@exr:jsn-lower-tail). Nó không nói gì về xác suất để số đếm lớn hơn trung bình rất nhiều. Mục này cho thấy tại sao đuôi trên đó khó hơn, và nêu những gì chương này chưa đề cập.

## Đuôi trên của số tam giác

Gọi $X$ là số tam giác của $G(n, p)$, với $\mu = \binom{n}{3} p^3$ và $\Delta = 3(n - 3) p^2 \mu$ như trong @ex:jsn-triangles. Với $t \in (0, 1]$ cố định, cận cho đuôi dưới trong @exr:jsn-lower-tail cho
$$ \mathbb{P}\big( X \le (1 - t) \mu \big) \le \exp\Big( -\frac{t^2 \mu^2}{2 (\mu + \Delta)} \Big) = \exp\big( -\Theta\big( \min(n^3 p^3, \, n^2 p) \big) \big) . $$
Với đuôi trên $X \ge (1 + \eta) \mu$ và một $\eta > 0$ cố định, không có cận nào dạng này đúng. Một tập đỉnh nhỏ có thể mang nhiều tam giác. Nếu có $s$ đỉnh sinh ra một clique với $\binom{s}{3} \ge \eta \mu$ thì biến cố $X \ge (1 + \eta)\mu$ nhiều khả năng xảy ra. Điều này cần $s$ có bậc $np$, và clique đó có xác suất $p^{\binom{s}{2}} = e^{-\Theta(n^2 p^2 \ln(1/p))}$. Với $p = n^{-a}$ và $0 < a < 1$, xác suất này lớn hơn cận cho đuôi dưới rất nhiều.

S. Janson và A. Ruciński gọi bài toán này là “đuôi trên khét tiếng”, và so sánh các phương pháp cho nó [@jansonrucinski2002]. Với $p = n^{-a}$, trong đó $a \in (0, 1)$ cố định, và với một $\eta > 0$ cố định, câu trả lời là
$$ -\ln \mathbb{P}\big( X \ge (1 + \eta) \mu \big) = \Theta\big( n^2 p^2 \ln n \big) . $$
S. Chatterjee [@chatterjee2012] và, độc lập với ông, B. DeMarco và J. Kahn [@demarcokahn2012] đã chứng minh cận trên cho xác suất này năm 2012. Cận dưới cho xác suất đến từ clique ở trên. Vậy hai đuôi của cùng một số đếm có số mũ với bậc khác nhau.

## Đa thức của các biến độc lập

Số đếm $X$ là một đa thức bậc $3$ theo các biến chỉ báo của các cạnh. J. H. Kim và V. Vu đã chứng minh một cận cho đuôi trên của các đa thức như vậy, theo trung bình của các đạo hàm riêng của chúng [@kimvu2000]. Với số tam giác, cận của họ yếu hơn câu trả lời ở trên, nhưng nó áp dụng cho mọi đa thức có bậc cố định với hệ số không âm.

## Những gì chương chưa đề cập

Nguyên lý Poisson có một dạng định lượng. Phương pháp Stein-Chen chặn khoảng cách biến phân toàn phần giữa phân phối của một số đếm và một phân phối Poisson với $n$ cố định. Sắc số của một đồ thị ngẫu nhiên thưa tập trung mạnh: E. Shamir và J. Spencer chứng minh rằng nó chỉ nhận ít giá trị [@shamirspencer1987], và T. Łuczak chứng minh rằng nó chỉ nhận hai giá trị khi $p = n^{-a}$ với $a > 5/6$ [@luczak1991]. Tập D18 Đồ thị ngẫu nhiên trình bày các chủ đề này và sự tiến hóa của $G(n, p)$.

::: check chk:jsn-limits
1. Với $p = n^{-1/3}$, hãy so sánh các số mũ $n^2 p$ và $n^2 p^2 \ln n$ của hai đuôi của số tam giác.
2. Một clique trên $s$ đỉnh chứa bao nhiêu tam giác?
3. Tại sao bất đẳng thức Janson không chặn được $\mathbb{P}(X \ge 2\mu)$?
:::
