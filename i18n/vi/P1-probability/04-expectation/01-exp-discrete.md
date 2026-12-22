---
title: Kỳ vọng của một biến ngẫu nhiên rời rạc
source: content/P1-probability/04-expectation/01-exp-discrete.md
source_hash: "2b7b6854"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối đến khi ra mặt ngửa đầu tiên, và gọi $N$ là số lần tung. Khi đó $\mathbb{P}(N = n) = 2^{-n}$ với $n = 1, 2, 3, \ldots$ Trung bình bạn cần bao nhiêu lần tung? Con xúc xắc ở đầu chương có sáu giá trị, và ta đã lấy trung bình có trọng số $\sum x \, p(x)$. Ở đây cùng công thức đó cho một chuỗi,
$$ 1 \cdot \tfrac12 + 2 \cdot \tfrac14 + 3 \cdot \tfrac18 + 4 \cdot \tfrac{1}{16} + \cdots , $$
và ta phải hỏi chuỗi này có hội tụ không, và tổng của nó có phụ thuộc vào thứ tự các số hạng không.

## Định nghĩa

Cho $X$ là một biến ngẫu nhiên rời rạc với hàm khối xác suất $p_X$ (@def:pmf). Như vậy $X$ nhận giá trị trong một tập đếm được $S$, và $p_X(x) = \mathbb{P}(X = x)$ với $x \in S$. Nói chung, các giá trị trong $S$ không có thứ tự tự nhiên nào: $S$ có thể là tập các số nguyên, hoặc tập các số hữu tỉ. Vì vậy ta cần một tổng không phụ thuộc vào thứ tự, và theo @prop:ser-rearrange-absolute, sự hội tụ tuyệt đối cho một tổng như vậy.

::: definition def:expectation-discrete (Kỳ vọng của một biến ngẫu nhiên rời rạc)
Cho $X$ là một biến ngẫu nhiên rời rạc nhận giá trị trong một tập đếm được $S$, với hàm khối xác suất $p_X$. Nếu
$$ \sum_{x \in S} |x| \, p_X(x) < \infty , $$
thì $X$ có **kỳ vọng**, còn gọi là giá trị trung bình, và đó là số
$$ \mathbb{E}[X] = \sum_{x \in S} x \, p_X(x) . $$
Nếu tổng của $|x| \, p_X(x)$ bằng vô hạn thì $X$ không có kỳ vọng.
:::

::: lean def:expectation-discrete
:::

Khi $S$ hữu hạn, điều kiện luôn thỏa mãn, và $\mathbb{E}[X]$ là một trung bình có trọng số hữu hạn, như với con xúc xắc. Khi $S$ vô hạn, ta liệt kê nó thành $x_1, x_2, \ldots$ Điều kiện nói rằng chuỗi $\sum_k x_k \, p_X(x_k)$ hội tụ tuyệt đối. Khi đó, theo @prop:ser-rearrange-absolute, mọi cách liệt kê đều cho cùng một tổng, và $\mathbb{E}[X]$ được xác định tốt.

Với một biến ngẫu nhiên $X \ge 0$, các số hạng đều không âm, và tổng $\sum_x x \, p_X(x)$ luôn có giá trị trong $[0, \infty]$. Khi đó ta viết $\mathbb{E}[X] = \infty$ nếu tổng phân kỳ. Đây là một cách nói tiện lợi, nhưng một biến $X$ như vậy không có kỳ vọng theo nghĩa của @def:expectation-discrete.

## Ví dụ

::: example ex:exp-discrete-examples (Kỳ vọng của các biến ngẫu nhiên rời rạc)
1. Một con xúc xắc cân đối: $\mathbb{E}[X] = \frac16 (1 + 2 + \cdots + 6) = \frac{21}{6} = 3.5$.
2. Một hằng số: nếu $X = c$ tại mọi kết cục thì $\mathbb{E}[X] = c \cdot 1 = c$.
3. Một hàm chỉ thị: với một biến cố $A$, gọi $\mathbf{1}_A$ là hàm bằng 1 trên $A$ và bằng 0 ngoài $A$. Khi đó $\mathbb{E}[\mathbf{1}_A] = 0 \cdot \mathbb{P}(A^c) + 1 \cdot \mathbb{P}(A) = \mathbb{P}(A)$. Một đồng xu có xác suất ra mặt ngửa $p$, được tính 1 điểm khi ra mặt ngửa, có giá trị trung bình $p$.
4. Mặt ngửa đầu tiên: $\mathbb{E}[N] = \sum_{n \ge 1} n \, 2^{-n}$. Các số hạng không âm, và tiêu chuẩn tỉ số (@thm:ratio-test) cho thấy chuỗi hội tụ. Ta tìm tổng của nó ở dưới đây.
:::

Để tính tổng của chuỗi cho mặt ngửa đầu tiên, xét một đồng xu có xác suất ra mặt ngửa $q \in (0, 1]$, sao cho $\mathbb{P}(N = n) = (1 - q)^{n - 1} q$. Đặt $r = 1 - q$. Với $0 \le r < 1$, chuỗi hình học $\sum_{n \ge 0} r^n = \frac{1}{1 - r}$ hội tụ tuyệt đối, nên tích Cauchy của nó với chính nó hội tụ về $\frac{1}{(1 - r)^2}$ (@thm:cauchy-product). Số hạng thứ $n$ của tích là $\sum_{k=0}^{n} r^k r^{n-k} = (n + 1) r^n$. Do đó
$$ \sum_{n=1}^{\infty} n r^{n-1} = \sum_{n=0}^{\infty} (n + 1) r^n = \frac{1}{(1 - r)^2} , \qquad \mathbb{E}[N] = q \sum_{n=1}^{\infty} n (1 - q)^{n-1} = \frac{q}{q^2} = \frac{1}{q} . $$
Một đồng xu cân đối cần trung bình 2 lần tung, và một con xúc xắc cần trung bình 6 lần gieo để ra mặt 6 đầu tiên. @sec:exp-tail đưa ra một chứng minh thứ hai, không dùng tích Cauchy.

## Phản ví dụ

Một biến ngẫu nhiên có thể có các xác suất với tổng bằng 1 mà vẫn không có kỳ vọng. Các xác suất phải dần tới 0, nhưng chúng có thể dần tới 0 quá chậm so với tổng có trọng số.

::: example ex:exp-no-mean-discrete (Không có kỳ vọng)
1. Cho $\mathbb{P}(X = n) = \frac{1}{n(n + 1)}$ với $n = 1, 2, 3, \ldots$ Các số này có tổng bằng 1, vì chuỗi này là một chuỗi rút gọn. Nhưng
$$ \sum_{n=1}^{\infty} n \cdot \frac{1}{n(n + 1)} = \sum_{n=1}^{\infty} \frac{1}{n + 1} = \infty $$
theo @prop:harmonic-diverges. Vậy $\mathbb{E}[X] = \infty$.
2. Cho $Y = (-1)^n n$ khi $X = n$, với $X$ như ở phần 1. Chuỗi $\sum_n (-1)^n n \cdot \frac{1}{n(n+1)} = \sum_n \frac{(-1)^n}{n + 1}$ hội tụ theo tiêu chuẩn Leibniz, nhưng không hội tụ tuyệt đối. Theo @thm:riemann-rearrangement, một thứ tự mới của các giá trị có thể cho một tổng bất kỳ. Vì vậy không tổng nào là tổng đúng, và $Y$ không có kỳ vọng.
:::

## Kỳ vọng như một tổng trên các kết cục

Trên một không gian xác suất rời rạc (@def:discrete-probability-space), ta cũng có thể lấy tổng trên các kết cục. Dạng này hữu ích khi $X$ là một hàm phức tạp của kết cục.

::: proposition prop:exp-outcome-sum (Tổng trên các kết cục)
Cho $(\Omega, \mathcal{P}(\Omega), \mathbb{P})$ là một không gian xác suất rời rạc với các trọng số $p$, và cho $X : \Omega \to \mathbb{R}$. Khi đó $X$ có kỳ vọng khi và chỉ khi $\sum_{\omega \in \Omega} |X(\omega)| \, p(\omega) < \infty$, và khi đó
$$ \mathbb{E}[X] = \sum_{\omega \in \Omega} X(\omega) \, p(\omega) . $$
:::

::: proof
Các giá trị của $X$ tạo thành một tập đếm được $S$, và các biến cố $\{X = x\}$ với $x \in S$ chia $\Omega$ thành các phần rời nhau. Một tổng các số hạng không âm trên một tập đếm được không thay đổi khi ta nhóm các số hạng, vì cả hai vế đều là cận trên đúng của cùng các tổng hữu hạn, như ở @sec:ps-discrete. Do đó
$$ \sum_{\omega \in \Omega} |X(\omega)| \, p(\omega) = \sum_{x \in S} \sum_{\omega : X(\omega) = x} |x| \, p(\omega) = \sum_{x \in S} |x| \, p_X(x) . $$
Điều này chứng minh khẳng định thứ nhất. Khi tổng hữu hạn, cách nhóm đó dùng được riêng cho các giá trị dương và riêng cho các giá trị âm của $X$, vì cả hai tổng đều hữu hạn. Trừ hai kết quả cho nhau.
:::

::: lean prop:exp-outcome-sum
:::

::: example ex:exp-two-dice (Ví dụ mẫu: số lớn hơn của hai con xúc xắc)
Gieo hai con xúc xắc cân đối, và gọi $M$ là số lớn hơn trong hai số. Tìm $\mathbb{E}[M]$.

Trước hết, tính theo các giá trị. $M \le m$ nghĩa là cả hai con xúc xắc đều ra số không quá $m$, nên $\mathbb{P}(M \le m) = \frac{m^2}{36}$. Suy ra $\mathbb{P}(M = m) = \frac{m^2 - (m-1)^2}{36} = \frac{2m - 1}{36}$, và
$$ \mathbb{E}[M] = \frac{1}{36} \sum_{m=1}^{6} m (2m - 1) = \frac{1 + 6 + 15 + 28 + 45 + 66}{36} = \frac{161}{36} \approx 4.47 . $$
Theo @prop:exp-outcome-sum, ta cũng có thể cộng $\max(a, b)$ trên 36 cặp $(a, b)$ rồi chia cho 36. Hàng $a = 6$ cho $6 \cdot 6 = 36$, hàng $a = 5$ cho $5 \cdot 5 + 6 = 31$, và cứ thế. Tổng là $36 + 31 + 27 + 24 + 22 + 21 = 161$, như trước.
:::

::: pitfall pit:exp-not-a-value (Giá trị trung bình không nhất thiết là một giá trị)
Giá trị trung bình của một con xúc xắc là 3.5, và không con xúc xắc nào ra 3.5. Giá trị trung bình cũng không phải là giá trị có khả năng xảy ra nhất: số lớn hơn của hai con xúc xắc có giá trị trung bình 4.47, và giá trị có khả năng xảy ra nhất của nó là 6. Giá trị trung bình là một điểm cân bằng, như ở @fig:exp-balance. Một giá trị ở rất xa với xác suất nhỏ có thể kéo nó đi rất xa.
:::

::: check chk:exp-discrete
1. Một biến ngẫu nhiên nhận các giá trị $-1$, $0$, $2$ với các xác suất $0.3$, $0.5$, $0.2$. Tìm kỳ vọng của nó.
2. Trong một cuộc xổ số, một vé giá 2 euro. Vé trúng 1000 euro với xác suất $0.001$ và không trúng gì trong trường hợp còn lại. Tìm số tiền lời kỳ vọng của một vé.
3. Cho $\mathbb{P}(X = n) = \frac{6}{\pi^2 n^2}$ với $n = 1, 2, \ldots$ Biến $X$ có kỳ vọng không?
:::
