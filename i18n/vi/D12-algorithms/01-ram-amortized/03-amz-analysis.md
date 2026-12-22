---
title: "Trường hợp xấu nhất, trường hợp trung bình và các công cụ phân tích"
source: content/D12-algorithms/01-ram-amortized/03-amz-analysis.md
source_hash: "7cff8178"
translator: agent
reviewed_by: ""
---

Hãy tìm $x$ trong một danh sách 10 số khác nhau bằng cách so sánh nó lần lượt với từng số. Nếu $x$ là số đầu tiên, một phép so sánh tìm ra nó. Nếu nó là số cuối cùng, hoặc không có trong danh sách, cần mười phép so sánh. Nếu $x$ nằm trong danh sách tại một chỗ ngẫu nhiên, mỗi chỗ có xác suất $1/10$, và số phép so sánh trung bình là $(1 + 2 + \dots + 10)/10 = 5.5$. Một thuật toán có nhiều loại chi phí, và mục này đặt tên cho chúng. Rồi mục đưa ra các công cụ để tính chúng: chặn tổng bằng tích phân, độ lớn của $n!$, và giải hệ thức truy hồi bằng một phỏng đoán.

## Trường hợp xấu nhất và trường hợp trung bình

::: definition def:amz-worst-case (Chi phí trong trường hợp xấu nhất)
Gọi $c(I)$ là số bước của một thuật toán trên đầu vào $I$. **Chi phí trong trường hợp xấu nhất** của nó là hàm
$$ T(n) = \max \{\, c(I) : I \text{ là một đầu vào có kích thước } n \,\} . $$
:::

::: lean def:amz-worst-case
:::

Đây là thời gian chạy của D1. Nó là một sự bảo đảm: không đầu vào nào có kích thước $n$ tốn nhiều hơn $T(n)$. Khi cuốn sách này nói “chi phí” mà không thêm chữ nào nữa, nó muốn nói chi phí trong trường hợp xấu nhất.

::: definition def:amz-average-case (Chi phí trung bình)
Với mỗi $n$, cố định một phân phối xác suất trên các đầu vào có kích thước $n$, và gọi $I_n$ là một đầu vào ngẫu nhiên có phân phối đó. **Chi phí trung bình** của thuật toán là kỳ vọng
$$ A(n) = \mathbb{E}[c(I_n)] = \sum_{I} \Pr[I_n = I] \, c(I) . $$
:::

::: lean def:amz-average-case
:::

Chi phí trung bình nhiều nhất là bằng chi phí trong trường hợp xấu nhất, vì một giá trị trung bình nhiều nhất là bằng giá trị lớn nhất. Nó phụ thuộc vào phân phối, và phân phối phải phù hợp với cách dùng thuật toán.

::: example ex:amz-search-average (Tìm kiếm tuyến tính trong trường hợp trung bình)
Cho $x$ là một trong $n$ số của danh sách, tại một chỗ $K$ phân phối đều trên $\{1, \dots, n\}$. Tìm kiếm tuyến tính thực hiện $K$ phép so sánh, nên chi phí trung bình của nó là $\mathbb{E}[K] = (1 + 2 + \dots + n)/n = (n+1)/2$. Chi phí trong trường hợp xấu nhất của nó là $n$. Cả hai đều là $\Theta(n)$. Nếu $x$ ở chỗ 1 với xác suất $1/2$ và phân phối đều trên các chỗ còn lại trong trường hợp ngược lại, thì giá trị trung bình là $1/2 + (n+2)/4$, nhỏ hơn nhưng vẫn là $\Theta(n)$.
:::

## O nhỏ và omega nhỏ

D1 nói rằng $g$ tăng nhanh hơn $f$ khi $f(n)/g(n) \to 0$. Ta viết $f(n) = o(g(n))$ cho điều này, và $f(n) = \omega(g(n))$ khi $g(n) = o(f(n))$. Vậy $n = o(n \log n)$, $\log n = o(\sqrt{n})$ và $n^2 = \omega(n \log n)$, theo @prop:growth-hierarchy. Nếu $f(n) = o(g(n))$ thì $f(n) = O(g(n))$, nhưng $f(n)$ không là $\Omega(g(n))$. O nhỏ so sánh các tốc độ tăng, còn O lớn chặn chúng sai khác một hằng số.

## Tổng và tích phân

Chi phí thường là các tổng, như $\sum_{k=1}^{n} \log_2 k$ cho một vòng lặp có lượt thứ $k$ tốn $\log_2 k$. Một tích phân chặn một tổng như vậy từ cả hai phía.

::: proposition prop:amz-sum-integral (Chặn tổng bằng tích phân)
Cho $a < b$ là các số nguyên và $f$ không giảm trên $[a, b]$. Khi đó
$$ \sum_{k=a}^{b-1} f(k) \le \int_a^b f(x)\,dx \le \sum_{k=a+1}^{b} f(k) . $$
Nếu $f$ không tăng trên $[a, b]$ thì hai bất đẳng thức đổi chiều.
:::

::: proof
Với $k \le x \le k + 1$ ta có $f(k) \le f(x) \le f(k+1)$. Lấy tích phân trên $[k, k+1]$: $f(k) \le \int_k^{k+1} f(x)\,dx \le f(k+1)$. Cộng các bất đẳng thức này với $k = a, \dots, b - 1$. Với $f$ không tăng, mọi bất đẳng thức đều đổi chiều.
:::

::: lean prop:amz-sum-integral
:::

Với $f(x) = 1/x$ trên $[1, n+1]$ và trên $[1, n]$, mệnh đề này cho $\ln(n+1) \le H_n \le 1 + \ln n$ với số điều hòa $H_n = 1 + 1/2 + \dots + 1/n$, như ở @prop:harmonic-log. @fig:amz-sum-integral cho thấy trường hợp $f(x) = \log_2 x$. Vì $\ln x$ có nguyên hàm $x \ln x - x$, hàm $\log_2 x$ có nguyên hàm $x \log_2 x - x \log_2 e$.

::: figure fig:amz-sum-integral {fig=d12-amz-sum-integral width=0.8}
Tổng $\log_2 2 + \dots + \log_2 8 = \log_2 8!$ là diện tích của bảy hình chữ nhật. Hình chữ nhật trên $[k, k+1]$ có chiều cao $\log_2 k$, nên nó nằm dưới $\log_2 x$ và nằm trên $\log_2(x - 1)$. Diện tích 15.30 nằm giữa 13.90, tích phân của $\log_2 x$ từ 1 đến 8, và 16.99, tích phân của nó từ 1 đến 9.
:::

## Độ lớn của n!

Số $n!$ là số thứ tự của $n$ phần tử, và Chương 2 chỉ ra rằng sắp xếp bằng phép so sánh cần $\log_2 n!$ phép so sánh. Một ước lượng đầu tiên thì đơn giản. Mỗi thừa số trong $n$ thừa số của $n!$ nhiều nhất là $n$, nên $n! \le n^n$. Các thừa số $k$ với $k \geq n/2$ ít nhất là $n/2$, và có ít nhất $n/2$ thừa số như vậy, nên $n! \geq (n/2)^{n/2}$. Lấy lôgarit: $\frac{n}{2} \log_2 \frac{n}{2} \le \log_2 n! \le n \log_2 n$, và do đó $\log_2 n! = \Theta(n \log n)$. Các tích phân cũng cho số hạng thứ hai.

::: proposition prop:amz-log-factorial (Lôgarit của n!)
Với $n \geq 2$,
$$ n \log_2 n - (n - 1) \log_2 e \;\le\; \log_2 n! \;\le\; n \log_2 n - n \log_2 e + \log_2 n + 2 \log_2 e . $$
Vậy $\log_2 n! = n \log_2 n - n \log_2 e + O(\log n)$.
:::

::: proof
Ta có $\log_2 n! = \sum_{k=2}^{n} \log_2 k$, và $\log_2 x$ tăng. @prop:amz-sum-integral trên $[1, n]$ cho cận dưới
$$ \log_2 n! \geq \int_1^n \log_2 x\,dx = n \log_2 n - n \log_2 e + \log_2 e . $$
Trên $[1, n+1]$ nó cho $\log_2 n! \le (n+1) \log_2 (n+1) - n \log_2 e$. Mà $\log_2(n+1) = \log_2 n + \log_2(1 + 1/n) \le \log_2 n + (\log_2 e)/n$, vì $\ln(1 + y) \le y$. Vậy $(n+1) \log_2(n+1) \le n \log_2 n + \log_2 n + 2 \log_2 e$, ở đây ta đã dùng $(n+1)/n \le 2$. Điều này cho cận trên.
:::

::: lean prop:amz-log-factorial
:::

Với $n = 8$ các cận là $13.90 \le 15.30 \le 18.34$, và riêng tích phân trên $[1, 9]$ cho 16.99.

## Hệ thức truy hồi: phỏng đoán và chứng minh

D1 đã giải các hệ thức truy hồi của chia để trị bằng định lý thợ (@thm:master-theorem). Khi các kích thước không phải là lũy thừa của 2, hoặc hệ thức truy hồi có dạng khác, một phương pháp đơn giản vẫn dùng được: phỏng đoán câu trả lời, rồi chứng minh nó bằng quy nạp mạnh.

::: example ex:amz-guess (Sắp xếp trộn với n bất kỳ)
Sắp xếp trộn thực hiện nhiều nhất $T(n)$ phép so sánh, trong đó $T(1) = 0$ và $T(n) = T(\lceil n/2 \rceil) + T(\lfloor n/2 \rfloor) + n - 1$ với $n \geq 2$. Các giá trị nhỏ gợi ý phỏng đoán $T(n) \le n \lceil \log_2 n \rceil$. Nó đúng với $n = 1$. Cho $n \geq 2$ và $k = \lceil \log_2 n \rceil$, nên $n \le 2^k$ và $\lceil n/2 \rceil \le 2^{k-1}$. Vậy $\lceil \log_2 m \rceil \le k - 1$ với cả hai nửa $m = \lceil n/2 \rceil$ và $m = \lfloor n/2 \rfloor$, và giả thiết quy nạp cho
$$ T(n) \le \lceil n/2 \rceil (k - 1) + \lfloor n/2 \rfloor (k - 1) + n - 1 = nk - 1 < nk . $$
:::

::: pitfall pit:amz-guess-constant (Hằng số không được tăng)
Đây là một chứng minh sai rằng $T(n) = 2T(\lfloor n/2 \rfloor) + n$ cho $T(n) = O(n)$. “Giả sử $T(m) \le cm$ với $m < n$. Khi đó $T(n) \le 2c \lfloor n/2 \rfloor + n \le (c + 1) n = O(n)$.” Lỗi nằm ở chỗ: khẳng định là $T(n) \le cn$ với cùng $c$, và $(c+1)n$ không nhỏ hơn hay bằng $cn$. Thực ra $T(n) = \Theta(n \log n)$. Một phép quy nạp chứng minh một bất đẳng thức chính xác, chứ không chứng minh một phát biểu với $O$.
:::

::: check chk:amz-analysis
1. Một danh sách chứa $x$ với xác suất $1/2$, tại một chỗ phân phối đều, và không chứa nó trong trường hợp ngược lại. Chi phí trung bình của tìm kiếm tuyến tính là bao nhiêu?
2. Dùng @prop:amz-sum-integral để chặn $\sum_{k=1}^{n} \sqrt{k}$ từ cả hai phía.
3. Có phải $2^n = o(3^n)$ không? Có phải $\log_2 n! = o(n \log n)$ không?
:::
