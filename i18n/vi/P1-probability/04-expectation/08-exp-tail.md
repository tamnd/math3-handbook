---
title: Công thức đuôi
source: content/P1-probability/04-expectation/08-exp-tail.md
source_hash: "09ad515f"
translator: agent
reviewed_by: ""
---

Gọi $N$ là số lần tung một đồng xu cân đối cho đến khi ra mặt ngửa lần đầu. Ở @sec:exp-discrete ta đã tìm được $\mathbb{E}[N] = 2$ bằng một tích Cauchy. Sau đây là một cách ngắn hơn. Viết $N$ thành một tổng các hàm chỉ thị: $N = \sum_{n \ge 1} \mathbf{1}_{\{N \ge n\}}$, vì đúng các hàm chỉ thị với $n = 1, \ldots, N$ bằng 1. Cả $n - 1$ lần tung đầu tiên đều ra mặt sấp với xác suất $2^{-(n-1)}$, nên
$$ \mathbb{E}[N] = \sum_{n=1}^{\infty} \mathbb{P}(N \ge n) = 1 + \tfrac12 + \tfrac14 + \cdots = 2 . $$
Bước chuyển từ tổng các hàm chỉ thị sang tổng các xác suất là tính tuyến tính cho vô hạn số hạng, và nó cần được chứng minh. Mục này đưa ra một chứng minh, đồng thời đưa ra cùng công thức đó cho các biến có mật độ.

## Công thức

::: proposition prop:tail-formula (Công thức đuôi)
1. Cho $N$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$. Khi đó, trong $[0, \infty]$,
$$ \mathbb{E}[N] = \sum_{n=1}^{\infty} \mathbb{P}(N \ge n) . $$
2. Cho $X \ge 0$ có một mật độ $f$ liên tục từng khúc và hàm phân phối $F$. Khi đó, trong $[0, \infty]$,
$$ \mathbb{E}[X] = \int_0^\infty \big(1 - F(x)\big) \, dx = \int_0^\infty \mathbb{P}(X > x) \, dx . $$
:::

::: proof
Phần 1. Đặt $p(k) = \mathbb{P}(N = k)$. Khi đó $\mathbb{P}(N \ge n) = \sum_{k \ge n} p(k)$, theo tính cộng tính đếm được. Mọi số hạng $p(k)$ với $1 \le n \le k$ đều không âm, và một tổng các số hạng không âm có thể được nhóm theo cách bất kỳ. Nhóm trước theo $n$ rồi theo $k$:
$$ \sum_{n=1}^{\infty} \sum_{k=n}^{\infty} p(k) = \sum_{k=1}^{\infty} \sum_{n=1}^{k} p(k) = \sum_{k=1}^{\infty} k \, p(k) = \mathbb{E}[N] . $$

Phần 2. Hàm phân phối $F$ liên tục, và $F' = f$ tại mỗi điểm mà $f$ liên tục (N1, Chương 11). Trên mỗi khúc mà $f$ liên tục, đạo hàm của $-x(1 - F(x))$ là $x f(x) - (1 - F(x))$. Lấy tích phân trên các khúc của $[0, M]$. Các số hạng biên của hai khúc kề nhau triệt tiêu nhau, vì $F$ liên tục, và ta được
$$ \int_0^M x f(x) \, dx = \int_0^M \big(1 - F(x)\big) \, dx - M \big(1 - F(M)\big) . $$
Nếu $\mathbb{E}[X] < \infty$, thì $M (1 - F(M)) = \int_M^\infty M f(x) \, dx \le \int_M^\infty x f(x) \, dx$, và đại lượng này dần tới 0 khi $M \to \infty$. Vậy hai tích phân trên $[0, M]$ có cùng giới hạn. Nếu $\mathbb{E}[X] = \infty$, thì $\int_0^M (1 - F) \ge \int_0^M x f(x) \, dx \to \infty$, và cả hai vế đều bằng $\infty$.
:::

::: lean prop:tail-formula
:::

Công thức đúng với mọi biến ngẫu nhiên $X \ge 0$, dưới dạng $\mathbb{E}[X] = \int_0^\infty \mathbb{P}(X > x) \, dx$; chứng minh tổng quát có trong N6. @fig:exp-tail-formula cho thấy ý nghĩa của công thức. Diện tích giữa đồ thị của $F$ và đường thẳng $y = 1$ chính là kỳ vọng. Trong trường hợp rời rạc, hãy cắt diện tích này thành các cột có độ rộng 1: cột trên $[n - 1, n)$ có chiều cao $\mathbb{P}(N \ge n)$. Thay vào đó, hãy cắt nó thành các hàng: hàng tại bước nhảy của $F$ ở $k$ có chiều cao $p(k)$ và chiều dài $k$. Hai cách cộng diện tích này chính là hai vế trong chứng minh của phần 1.

::: figure fig:exp-tail-formula {fig=p1-tail-formula width=1}
Kỳ vọng là diện tích phía trên hàm phân phối và phía dưới 1. (a) Lần tung đầu tiên ra mặt ngửa với một đồng xu cân đối: diện tích được tô là $\sum_n \mathbb{P}(N \ge n) = 2$, được cắt thành các cột. (b) Phân phối mũ với cường độ 1: diện tích giữa $F(x) = 1 - e^{-x}$ và 1 là $\int_0^\infty e^{-x} \, dx = 1$.
:::

## Ví dụ

::: example ex:exp-tail-examples (Tính kỳ vọng từ đuôi)
1. Lần tung đầu tiên ra mặt ngửa, khi xác suất ra mặt ngửa là $q$: $\mathbb{P}(N \ge n) = (1 - q)^{n - 1}$, nên $\mathbb{E}[N] = \sum_{n \ge 1} (1 - q)^{n-1} = \frac1q$, theo chuỗi hình học. Đây là kết quả của @sec:exp-discrete mà không cần tích Cauchy.
2. Phân phối mũ với cường độ $\lambda$: $\mathbb{P}(X > x) = e^{-\lambda x}$, nên $\mathbb{E}[X] = \int_0^\infty e^{-\lambda x} \, dx = \frac1\lambda$, mà không cần tích phân từng phần.
3. Số lớn hơn $M$ trong hai con xúc xắc: $\mathbb{P}(M \ge n) = 1 - \frac{(n-1)^2}{36}$ với $n = 1, \ldots, 6$, nên $\mathbb{E}[M] = 6 - \frac{0 + 1 + 4 + 9 + 16 + 25}{36} = \frac{161}{36}$, như trong @ex:exp-two-dice.
:::

Với một biến nhận cả hai dấu, hãy áp dụng công thức cho $X^+$ và $X^-$. Ta được $\mathbb{E}[X] = \int_0^\infty (1 - F(x)) \, dx - \int_{-\infty}^0 F(x) \, dx$ khi cả hai tích phân đều hữu hạn: diện tích phía trên $F$ ở bên phải, trừ đi diện tích phía dưới $F$ ở bên trái.

## Trò chơi St Petersburg

Một sòng bạc đưa ra một trò chơi. Tung một đồng xu cân đối cho đến khi ra mặt ngửa lần đầu. Nếu mặt ngửa xuất hiện ở lần tung thứ $N$, bạn thắng $Y = 2^N$ euro. Giá nào là công bằng (@fig:exp-st-petersburg)? Daniel Bernoulli công bố bài toán này năm 1738, trong kỷ yếu của viện hàn lâm St Petersburg [@bernoulli1738]. Khoản tiền thắng $2^n$ có xác suất $2^{-n}$, nên mỗi lần tung đóng góp 1 euro vào kỳ vọng:
$$ \mathbb{E}[Y] = \sum_{n=1}^{\infty} 2^n \cdot 2^{-n} = 1 + 1 + 1 + \cdots = \infty . $$
Theo ngôn ngữ của đuôi: với $2^{k-1} < y \le 2^k$, biến cố $Y \ge y$ chính là biến cố $N \ge k$, có xác suất $2^{1-k}$. Vậy $\frac1y < \mathbb{P}(Y \ge y) \le \frac2y$, và diện tích dưới đuôi phân kỳ như tích phân của $\frac1y$.

::: figure fig:exp-st-petersburg {fig=p1-st-petersburg width=1}
Trò chơi St Petersburg. (a) Các xác suất $2^{-n}$ của các khoản tiền thắng $2^n$ (cột) và phần đóng góp $2^n \cdot 2^{-n} = 1$ của các khoản này vào kỳ vọng (chấm): các tổng riêng của kỳ vọng tăng không bị chặn. (b) Tiền thắng trung bình của $n$ ván đầu tiên trong một lần mô phỏng (màu), so với $\log_2 n$ (xám). Trung bình tăng theo $n$ và nhảy vọt ở mỗi khoản tiền thắng lớn hiếm hoi.
:::

Vậy không có giá hữu hạn nào là công bằng theo nghĩa ở đầu chương này. Nhưng ít ai chịu trả dù chỉ 20 euro để chơi. Câu trả lời của Bernoulli là đánh giá tiền theo lôgarit của nó, chứ không theo số lượng: kỳ vọng của $\log_2 Y = N$ là 2, một con số khiêm tốn. Câu trả lời thứ hai nhìn vào nhà cái. Một sòng bạc có $2^{30}$ euro, khoảng một tỉ, không thể trả nhiều hơn số đó. Khoản tiền thắng $\min(2^N, 2^{30})$ có kỳ vọng $\sum_{n=1}^{30} 1 + 2^{30} \cdot 2^{-30} = 31$ euro. Câu trả lời thứ ba, của William Feller năm 1945 [@feller1945], hỏi giá nào cho $n$ ván là công bằng về lâu dài. Giá đó vào khoảng $\log_2 n$ euro cho mỗi ván, như @exr:exp-st-petersburg chỉ ra. @fig:exp-st-petersburg (b) so sánh tiền thắng trung bình với $\log_2 n$.

::: pitfall pit:exp-tail-index (Tổng đuôi bắt đầu từ đâu)
Tổng trong phần 1 bắt đầu từ $n = 1$, với $\mathbb{P}(N \ge 1)$. Một tổng bắt đầu từ $n = 0$ cộng thêm $\mathbb{P}(N \ge 0) = 1$, và cho $\mathbb{E}[N] + 1$. Một dạng tương đương là $\mathbb{E}[N] = \sum_{n \ge 0} \mathbb{P}(N > n)$. Ngoài ra, phần 1 dành cho các giá trị trong $\{0, 1, 2, \ldots\}$: với các giá trị khác, hãy dùng phần 2 hoặc dạng tổng quát.
:::

::: check chk:exp-tail
1. Dùng công thức đuôi để tìm kỳ vọng của số chấm trên một con xúc xắc cân đối.
2. Cho $X \ge 0$ có $\mathbb{P}(X > x) = (1 + x)^{-2}$ với $x \ge 0$. Tìm $\mathbb{E}[X]$. Cùng công thức đó với số mũ 1 có cho một kỳ vọng hữu hạn không?
3. Trong trò chơi St Petersburg với một sòng bạc chỉ trả được nhiều nhất $2^{20}$ euro, hãy tìm tiền thắng kỳ vọng.
:::
