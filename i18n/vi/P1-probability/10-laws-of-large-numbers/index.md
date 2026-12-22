---
title: Các bất đẳng thức và luật số lớn
source: content/P1-probability/10-laws-of-large-numbers/index.md
source_hash: "ee6a8dff"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối và ghi lại tỉ lệ mặt ngửa. Sau 10 lần tung, tỉ lệ có thể là 0.3 hoặc 0.7. Sau 100 lần tung, nó hiếm khi nằm ngoài $[0.4, 0.6]$, và sau 10000 lần tung, nó hiếm khi nằm ngoài $[0.49, 0.51]$. @fig:lln-running-mean cho thấy bốn bản ghi như vậy. Mỗi bản ghi dao động lúc đầu, và mỗi bản ghi đều ổn định gần $\frac12$. Người ta đã biết điều này từ kinh nghiệm từ rất lâu trước khi có lý thuyết xác suất. Những người chơi cờ bạc dùng nó để định giá các trò chơi, và các công ty bảo hiểm dùng nó để định giá các hợp đồng bảo hiểm.

::: figure fig:lln-running-mean {fig=p1-running-mean width=1}
Tỉ lệ mặt ngửa trong $n$ lần tung đầu tiên của một đồng xu cân đối, với bốn lượt, mỗi lượt 10000 lần tung. Trục hoành dùng thang lôgarit. Dải màu xám là $\frac12 \pm 0.02$. Mỗi lượt dao động lúc đầu rồi ở lại gần $\frac12$.
:::

Mô hình của Chương 2 cho kinh nghiệm này một dạng chính xác. Cho $X_i$ bằng 1 nếu lần tung thứ $i$ ra mặt ngửa và bằng 0 nếu ra mặt sấp. Tỉ lệ mặt ngửa sau $n$ lần tung là trung bình $\overline{X}_n = \frac1n (X_1 + \cdots + X_n)$, một biến ngẫu nhiên. Khẳng định “trung bình ổn định gần $\frac12$” có thể mang hai nghĩa. Nó có thể có nghĩa là với mỗi $n$ lớn, trung bình gần $\frac12$ với xác suất gần 1. Hoặc nó có thể có nghĩa là cả dãy $\overline{X}_1, \overline{X}_2, \ldots$ hội tụ về $\frac12$, với xác suất 1. Khẳng định thứ nhất là luật yếu số lớn. Jakob Bernoulli chứng minh nó cho việc tung đồng xu trong cuốn sách năm 1713 của ông, sau hai mươi năm làm việc [@bernoulli1713]. Khẳng định thứ hai là luật mạnh số lớn. Với việc tung đồng xu, Émile Borel chứng minh nó năm 1909 [@borel1909]. Andrey Kolmogorov chứng minh nó năm 1930 cho mọi bản sao độc lập của một biến có kỳ vọng. Ông đưa nó vào cuốn sách năm 1933 của ông [@kolmogorov1933].

Chương này phát biểu chính xác và chứng minh các khẳng định đó. Trước hết, chương định nghĩa ba kiểu hội tụ cho biến ngẫu nhiên và chỉ ra chúng khác nhau thế nào. Sau đó chương chứng minh luật yếu từ bất đẳng thức Chebyshev của Chương 4. Cận Chebyshev giảm như $\frac1n$, nhưng xác suất thật của một độ lệch lớn giảm theo hàm mũ của $n$. Các cận của Chernoff và Hoeffding cho thấy điều này, và chúng cho những khoảng sai số tốt cho một trung bình. Với mômen bậc bốn và bổ đề của Borel và Cantelli, chương chứng minh luật mạnh. Cuối cùng là ba ứng dụng: ý nghĩa tần suất của xác suất, tích phân Monte Carlo, và một chứng minh của định lý xấp xỉ Weierstrass bằng việc tung đồng xu.

## Mục tiêu

Học xong chương này, bạn có thể:

- định nghĩa hội tụ theo xác suất, hội tụ hầu chắc chắn và hội tụ theo phân phối, chứng minh rằng mỗi kiểu kéo theo kiểu tiếp theo, và đưa ra các ví dụ cho thấy các chiều ngược lại sai;
- chứng minh luật yếu số lớn từ bất đẳng thức Chebyshev, và từ đó tính một cỡ mẫu;
- chứng minh và sử dụng các cận của Chernoff và Hoeffding, và so sánh chúng với cận Chebyshev;
- chứng minh luật mạnh cho các biến có mômen bậc bốn, và giải thích “hầu chắc chắn” thêm gì vào luật yếu;
- ước lượng một tích phân bằng phương pháp Monte Carlo với một khoảng sai số, trong Go;
- chứng minh định lý xấp xỉ Weierstrass bằng các đa thức Bernstein và luật yếu.

## Kiến thức cần có

Từ Chương 1, bạn cần các $\sigma$-đại số, tính liên tục của xác suất và chặn hợp (@def:sigma-algebra, @thm:continuity-of-probability, @thm:union-bound). Từ Chương 4, bạn cần kỳ vọng, phương sai và các bất đẳng thức Markov và Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality). Từ Chương 2, bạn cần tính độc lập và bổ đề thứ nhất của Borel và Cantelli (@thm:borel-cantelli-first). Từ Chương 7, bạn cần các biến ngẫu nhiên độc lập (@def:independent-random-variables) và các sự kiện rằng kỳ vọng của tích các biến độc lập là tích các kỳ vọng và các phương sai của chúng cộng lại (@thm:expectation-product-independent, @thm:variance-of-sum). Các ví dụ và bài tập dùng phân phối nhị thức và phân phối Poisson của Chương 5 (@def:binomial, @def:poisson). @sec:lln-exponential-bounds dùng hàm sinh mômen của Chương 9 (@def:mgf). Từ giáo trình giải tích, bạn cần giới hạn của dãy số, định lý Taylor (@thm:taylor-lagrange) và tính liên tục đều (@def:uniformly-continuous).
