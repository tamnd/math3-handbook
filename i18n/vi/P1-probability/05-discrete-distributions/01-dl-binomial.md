---
title: Phân phối Bernoulli và phân phối nhị thức
source: content/P1-probability/05-discrete-distributions/01-dl-binomial.md
source_hash: "75fdca01"
translator: agent
reviewed_by: ""
---

Một bài kiểm tra có 10 câu hỏi, mỗi câu có bốn phương án, và đúng một phương án là đúng. Một học sinh không biết gì chọn ngẫu nhiên một phương án cho mỗi câu. Điểm đạt là 5. Khả năng học sinh đó đạt là bao nhiêu? Mỗi câu hỏi là một phép thử có hai kết quả, đúng hoặc sai, và khả năng trả lời đúng mỗi lần là $\frac14$, bất kể điều gì đã xảy ra ở các câu khác. Số câu trả lời đúng là tổng của 10 phép thử như vậy. Mục này cho phân phối của nó.

## Một phép thử

Biến ngẫu nhiên đơn giản nhất nhận hai giá trị. Ta gọi giá trị 1 là thành công và giá trị 0 là thất bại, bất kể phép thử là gì.

::: definition def:bernoulli (Phân phối Bernoulli)
Cho $0 \le p \le 1$. Một biến ngẫu nhiên $X$ có **phân phối Bernoulli** với tham số $p$ nếu $\mathbb{P}(X = 1) = p$ và $\mathbb{P}(X = 0) = 1 - p$. Ta viết $X \sim \operatorname{Ber}(p)$.
:::

::: lean def:bernoulli
:::

Hàm chỉ thị $\mathbf{1}_A$ của một biến cố $A$ với $\mathbb{P}(A) = p$ có phân phối $\operatorname{Ber}(p)$, và mỗi biến Bernoulli là hàm chỉ thị của biến cố $\{X = 1\}$. Chương 4 đã tính $\mathbb{E}[\mathbf{1}_A] = p$ và $\operatorname{Var}(\mathbf{1}_A) = p(1 - p)$ (@ex:exp-variance-examples). Các ví dụ là một lần tung đồng xu có xác suất ra mặt ngửa là $p$, một trẻ sơ sinh là bé gái, và một bóng đèn hỏng trong năm đầu tiên. Mỗi ví dụ là một phép thử Bernoulli một khi ta nói rõ kết quả nào là thành công.

## Nhiều phép thử

Bây giờ lặp lại phép thử $n$ lần, một cách độc lập. Chương 2 đã dựng một không gian xác suất cho việc này: trong mô hình của @thm:cp-coin-tossing, các biến cố $H_1, H_2, \ldots$ “thành công ở phép thử thứ $i$” độc lập toàn phần, mỗi biến cố có xác suất $p$. Gọi $X$ là số lần thành công trong $n$ phép thử đầu tiên.

::: definition def:binomial (Phân phối nhị thức)
Cho $n \ge 1$ là một số nguyên và $0 \le p \le 1$. Một biến ngẫu nhiên $X$ có **phân phối nhị thức** với các tham số $n$ và $p$ nếu
$$ \mathbb{P}(X = k) = \binom{n}{k} p^k (1 - p)^{n - k}, \qquad k = 0, 1, \ldots, n . $$
Ta viết $X \sim \operatorname{Bin}(n, p)$.
:::

::: lean def:binomial
:::

Số lần thành công trong $n$ phép thử độc lập, mỗi phép thử có xác suất thành công $p$, có phân phối này. Một chuỗi phép thử có đúng $k$ lần thành công là một từ gồm $n$ chữ cái với $k$ chữ số một. Mỗi từ như vậy có xác suất $p^k (1 - p)^{n-k}$, do tính độc lập, và có $\binom{n}{k}$ từ như vậy, mỗi từ ứng với một cách chọn vị trí của các lần thành công. Định lý nhị thức cho thấy tổng các xác suất bằng $(p + 1 - p)^n = 1$, nên định nghĩa cho một hàm khối xác suất. Phân phối $\operatorname{Bin}(1, p)$ chính là $\operatorname{Ber}(p)$.

::: example ex:dl-quiz (Một ví dụ giải chi tiết: bài kiểm tra)
Gọi $X \sim \operatorname{Bin}(10, \frac14)$ là số câu trả lời đúng của học sinh đoán mò. Khi đó
$$ \mathbb{P}(X = 2) = \binom{10}{2} \Big(\frac14\Big)^2 \Big(\frac34\Big)^8 = 45 \cdot \frac{3^8}{4^{10}} \approx 0.282 . $$
Khả năng đạt là $\mathbb{P}(X \ge 5) = \sum_{k=5}^{10} \binom{10}{k} 4^{-k} (\frac34)^{10-k} \approx 0.078$. Vậy một học sinh đoán mò đạt khoảng một lần trong mười ba lần. Điểm có khả năng xảy ra cao nhất là 2, và điểm trung bình là $10 \cdot \frac14 = 2.5$, theo @thm:binomial-mean-variance dưới đây.
:::

Một phản ví dụ: rút 10 lá bài từ một bộ 52 lá, lần lượt từng lá và không bỏ lại, rồi đếm số lá cơ. Mỗi lá là lá cơ với xác suất $\frac14$, nhưng các lần rút không độc lập: sau ba lá cơ, lá tiếp theo là lá cơ với xác suất $\frac{10}{49}$, không phải $\frac{13}{49}$. Vậy số lá cơ không có phân phối nhị thức. Phân phối của nó là phân phối siêu bội, và @sec:dl-hypergeometric cho thấy nó gần với $\operatorname{Bin}(10, \frac14)$ khi bộ bài lớn.

## Kỳ vọng và phương sai

Số lần thành công trong phân phối nhị thức là tổng của $n$ hàm chỉ thị, mỗi hàm ứng với một phép thử. Tính tuyến tính cho ngay kỳ vọng, $np$, như Chương 4 đã chỉ ra. Ở đây ta tính kỳ vọng và phương sai từ các xác suất. Phương pháp này dùng một đẳng thức của các hệ số nhị thức, và nó cũng dùng được cho các phân phối khác.

::: theorem thm:binomial-mean-variance (Kỳ vọng và phương sai của phân phối nhị thức)
Nếu $X \sim \operatorname{Bin}(n, p)$ thì $\mathbb{E}[X] = np$ và $\operatorname{Var}(X) = np(1 - p)$.
:::

::: proof
Với $1 \le k \le n$, ta có $k \binom{n}{k} = n \binom{n-1}{k-1}$, vì cả hai vế đều đếm số cách chọn một đội $k$ người từ $n$ người cùng một đội trưởng trong đội. Vậy, với $j = k - 1$,
$$ \mathbb{E}[X] = \sum_{k=1}^{n} n \binom{n-1}{k-1} p^k (1-p)^{n-k} = np \sum_{j=0}^{n-1} \binom{n-1}{j} p^j (1-p)^{n-1-j} = np , $$
vì tổng cuối cùng là tổng các xác suất của $\operatorname{Bin}(n - 1, p)$. Tương tự, $k(k-1) \binom{n}{k} = n(n-1) \binom{n-2}{k-2}$ với $2 \le k \le n$, và các bước giống hệt cho $\mathbb{E}[X(X-1)] = n(n-1) p^2$. (Với $n = 1$, cả hai vế đều bằng 0.) Vậy, theo @prop:variance-formula,
$$ \operatorname{Var}(X) = \mathbb{E}[X(X - 1)] + \mathbb{E}[X] - \mathbb{E}[X]^2 = n(n-1)p^2 + np - n^2 p^2 = np(1 - p) . $$
:::

::: lean thm:binomial-mean-variance
:::

Độ lệch chuẩn $\sqrt{np(1-p)}$ tăng như $\sqrt{n}$, trong khi kỳ vọng tăng như $n$. Vậy tỉ lệ thành công $X/n$ có kỳ vọng $p$ và độ lệch chuẩn $\sqrt{p(1-p)/n}$, tiến tới 0. Đây là dấu hiệu đầu tiên của luật số lớn ở Chương 10.

## Hình dạng

@fig:dl-binomial-shapes vẽ các hàm khối xác suất của phân phối nhị thức. Với $p = \frac12$, các cột đối xứng qua $\frac{n}{2}$, vì $\binom{n}{k} = \binom{n}{n-k}$. Với $p$ nhỏ, khối xác suất nằm gần 0 và phía bên phải kéo dài. Khi $n$ tăng, các cột trải rộng ra như $\sqrt{n}$ và có hình quả chuông. Chương 11 giải thích hình quả chuông đó.

::: figure fig:dl-binomial-shapes {fig=p1-binomial-shapes width=1}
Các hàm khối xác suất của phân phối nhị thức. (a) $n = 10$ với $p = 0.1$, $0.5$ và $0.8$: khối xác suất dịch sang phải khi $p$ tăng, và mốt là $\lfloor (n+1)p \rfloor$. (b) $p = 0.3$ với $n = 10$, $30$ và $100$, vẽ bằng các chấm nối bởi đường thẳng: các xác suất trải rộng ra và có hình quả chuông quanh $np$.
:::

::: proposition prop:dl-binomial-mode (Các xác suất nhị thức tăng rồi giảm)
Cho $X \sim \operatorname{Bin}(n, p)$ với $0 < p < 1$, và đặt $b(k) = \mathbb{P}(X = k)$. Khi đó $b(k + 1) > b(k)$ khi $k < (n + 1)p - 1$, và $b(k+1) < b(k)$ khi $k > (n + 1)p - 1$. Vậy $b$ lớn nhất tại $k = \lfloor (n + 1) p \rfloor$, và cũng tại $(n+1)p - 1$ khi $(n+1)p$ là một số nguyên.
:::

::: proof
Với $0 \le k < n$,
$$ \frac{b(k + 1)}{b(k)} = \frac{\binom{n}{k+1}}{\binom{n}{k}} \cdot \frac{p}{1 - p} = \frac{(n - k) \, p}{(k + 1)(1 - p)} . $$
Tỉ số này lớn hơn 1 khi và chỉ khi $(n - k) p > (k + 1)(1 - p)$, tức là khi $k < (n+1)p - 1$. Vậy các giá trị tăng khi $k < (n+1)p - 1$ và giảm sau đó. Giá trị lớn nhất đạt tại $k$ đầu tiên thỏa $k \ge (n+1)p - 1$, tức là $\lceil (n+1)p - 1 \rceil$. Số này bằng $\lfloor (n+1)p \rfloor$ khi $(n+1)p$ không là số nguyên. Khi nó là số nguyên, tỉ số tại $k = (n+1)p - 1$ bằng 1, và cả $k$ lẫn $k + 1$ đều cho giá trị lớn nhất.
:::

::: lean prop:dl-binomial-mode
:::

Với bài kiểm tra, $(n + 1)p = \frac{11}{4}$, nên mốt là 2, như @ex:dl-quiz đã tìm ra.

::: pitfall pit:dl-binomial-conditions (Kiểm tra hai điều kiện)
Một số đếm có phân phối nhị thức chỉ khi các phép thử độc lập và xác suất thành công như nhau ở mọi phép thử. Số ngày mưa trong một tuần không thỏa điều kiện thứ nhất, vì mưa thường kéo dài. Số mặt ngửa khi tung 10 đồng xu khác nhau không thỏa điều kiện thứ hai, nếu các đồng xu lệch theo những cách khác nhau. Kỳ vọng của một tổng các hàm chỉ thị vẫn là tổng các kỳ vọng, theo tính tuyến tính, nhưng các xác suất và phương sai thay đổi.
:::

::: check chk:dl-binomial
1. Gieo một con xúc xắc cân đối 6 lần. Tìm xác suất có đúng hai lần ra mặt sáu, và kỳ vọng của số lần ra mặt sáu.
2. Điều nào có khả năng xảy ra cao hơn: ít nhất một lần ra mặt sáu trong 4 lần gieo một con xúc xắc, hay ít nhất một lần ra hai mặt sáu trong 24 lần gieo hai con xúc xắc?
3. Cho $X \sim \operatorname{Bin}(n, p)$. Chứng minh rằng $n - X \sim \operatorname{Bin}(n, 1 - p)$.
:::
