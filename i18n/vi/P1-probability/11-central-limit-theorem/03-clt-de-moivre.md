---
title: Định lý de Moivre và Laplace
source: content/P1-probability/11-central-limit-theorem/03-clt-de-moivre.md
source_hash: "af9609c7"
translator: agent
reviewed_by: ""
---

Trường hợp đầu tiên của định lý giới hạn trung tâm là phân phối nhị thức. Năm 1733, Abraham de Moivre tìm ra đường cong chuẩn như giới hạn của các xác suất nhị thức với $p = \frac12$, và ông in kết quả trong lần xuất bản thứ hai của cuốn sách của mình [@demoivre1738]. Laplace mở rộng nó cho mọi $p$ năm 1812 [@laplace1812]. Chứng minh không cần công cụ mới: đó là công thức Stirling (@thm:stirling) và một khai triển Taylor của lôgarit. Nó cũng cho nhiều hơn định lý tổng quát, vì nó mô tả từng xác suất $\mathbb{P}(S_n = k)$.

Cố định $0 < p < 1$ và đặt $q = 1 - p$. Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p$ (@def:binomial), với kỳ vọng $np$ và phương sai $npq$. Viết $\varphi(x) = \frac{1}{\sqrt{2\pi}} e^{-x^2/2}$ cho mật độ chuẩn tắc, và
$$ x_k = \frac{k - np}{\sqrt{npq}} $$
cho giá trị chuẩn hóa của $k$. Các giá trị kề nhau $x_k$ và $x_{k+1}$ cách nhau $h = \frac{1}{\sqrt{npq}}$.

::: theorem thm:de-moivre-laplace (de Moivre và Laplace)
Cho $S_n$ có phân phối nhị thức với các tham số $n$ và $p \in (0, 1)$, đặt $q = 1 - p$, và đặt $Z_n = \frac{S_n - np}{\sqrt{npq}}$.

1. Dạng địa phương. Với mọi $A > 0$,
$$ \max_{k \,:\, |x_k| \le A} \Big| \frac{\sqrt{npq} \; \mathbb{P}(S_n = k)}{\varphi(x_k)} - 1 \Big| \to 0 \quad \text{khi } n \to \infty . $$ {#eq:clt-local}
2. Dạng tích phân. Với mọi $a < b$, $\mathbb{P}(a \le Z_n \le b) \to \Phi(b) - \Phi(a)$. Với mọi số thực $x$, $\mathbb{P}(Z_n \le x) \to \Phi(x)$.
:::

::: lean thm:de-moivre-laplace
:::

Dạng địa phương nói rằng $\mathbb{P}(S_n = k) \approx \frac{1}{\sqrt{npq}} \varphi(x_k)$: cột tại $k$ có chiều cao gần bằng mật độ chuẩn với kỳ vọng $np$ và phương sai $npq$. Tỉ số của hai đại lượng tiến về 1, đều theo $k$ trong phạm vi $A$ độ lệch chuẩn quanh kỳ vọng.

::: proof
Dạng địa phương. Trong chứng minh này, $o(1)$ là một đại lượng tiến về 0 khi $n \to \infty$, đều theo các $k$ với $|x_k| \le A$. Đặt $x = x_k$, nên $k = np + x\sqrt{npq}$ và $n - k = nq - x\sqrt{npq}$. Cả $\frac kn \to p$ và $\frac{n - k}{n} \to q$ đều hội tụ đều, vì $|x| \le A$. Đặc biệt, $k$ và $n - k$ tiến ra vô cùng.

Công thức Stirling cho $m! = \sqrt{2\pi m} \, (m/e)^m (1 + o(1))$ khi $m \to \infty$. Áp dụng nó cho $n!$, $k!$ và $(n - k)!$ trong $\mathbb{P}(S_n = k) = \frac{n!}{k! \, (n-k)!} p^k q^{n-k}$. Các lũy thừa của $e$ triệt tiêu, vì $k + (n - k) = n$, và
$$ \mathbb{P}(S_n = k) = \sqrt{\frac{n}{2\pi k (n - k)}} \; \Big(\frac{np}{k}\Big)^k \Big(\frac{nq}{n - k}\Big)^{n-k} (1 + o(1)) . $$
Căn bậc hai bằng $\frac{1}{\sqrt{2\pi npq}} (1 + o(1))$, vì $\frac{k(n - k)}{n^2} \to pq$ đều.

Với hai lũy thừa, viết $k = np(1 + u)$ và $n - k = nq(1 + v)$, với
$$ u = x \sqrt{\frac{q}{np}} , \qquad v = -x \sqrt{\frac{p}{nq}} . $$
Cả $|u|$ và $|v|$ đều không vượt quá $\frac{c}{\sqrt n}$ với một hằng số $c$ phụ thuộc vào $A$, $p$ và $q$. Lôgarit của các lũy thừa là
$$ L = -np(1 + u) \ln(1 + u) - nq(1 + v) \ln(1 + v) . $$
Hàm $g(u) = (1 + u)\ln(1 + u)$ có $g(0) = 0$, $g'(0) = 1$, $g''(0) = 1$ và đạo hàm bậc ba bị chặn trên $[-\frac12, \frac12]$. Theo định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), $g(u) = u + \frac{u^2}{2} + r(u)$ với $|r(u)| \le C|u|^3$ khi $|u| \le \frac12$. Bây giờ gom các số hạng:

1. Các số hạng bậc nhất triệt tiêu: $np \, u + nq \, v = x\sqrt{npq} - x\sqrt{npq} = 0$.
2. Các số hạng bậc hai cho $\frac12 (np \, u^2 + nq \, v^2) = \frac12 (x^2 q + x^2 p) = \frac{x^2}{2}$.
3. Các phần dư không vượt quá $C(np|u|^3 + nq|v|^3) \le \frac{2Cc^3}{\sqrt n}$.

Vậy $L = -\frac{x^2}{2} + o(1)$, và $e^L = e^{-x^2/2}(1 + o(1))$. Cùng với căn bậc hai, $\mathbb{P}(S_n = k) = \frac{1}{\sqrt{npq}} \varphi(x_k) (1 + o(1))$, chính là @eq:clt-local.

Dạng tích phân. Biến cố $a \le Z_n \le b$ là biến cố $S_n = k$ với một $k$ thỏa $a \le x_k \le b$. Lấy $A = \max(|a|, |b|)$. Theo dạng địa phương,
$$ \mathbb{P}(a \le Z_n \le b) = \sum_{a \le x_k \le b} h \, \varphi(x_k) \, (1 + o(1)) . $$
Các điểm $x_k$ trong $[a, b]$ tạo thành một lưới với bước $h \to 0$. Vậy $\sum h\varphi(x_k)$ là một tổng Riemann của $\int_a^b \varphi$, và nó tiến về $\Phi(b) - \Phi(a)$. Thừa số $1 + o(1)$ làm thay đổi tổng nhiều nhất $o(1)$ lần một đại lượng bị chặn.

Với $\mathbb{P}(Z_n \le x)$, lấy $A > |x|$. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\mathbb{P}(Z_n < -A) \le \frac{1}{A^2}$, và $\Phi(-A) \le \frac{1}{A^2}$ vì cùng lý do. Do đó
$$ |\mathbb{P}(Z_n \le x) - \Phi(x)| \le |\mathbb{P}(-A \le Z_n \le x) - (\Phi(x) - \Phi(-A))| + \frac{2}{A^2} . $$
Số hạng đầu tiến về 0, nên giới hạn trên của vế trái không vượt quá $\frac{2}{A^2}$. Vì $A$ tùy ý, vế trái tiến về 0.
:::

Chứng minh cũng cho thấy độ lớn của sai số. Phần dư trong bước 3 có bậc $\frac{|x|^3}{\sqrt n}$. Dấu của nó theo dấu của $x^3(q - p)$, và phần dư bằng 0 đến bậc này khi $p = \frac12$. Vậy xấp xỉ tốt hơn với đồng xu cân đối, và tốt hơn gần kỳ vọng so với ở các đuôi. @fig:clt-de-moivre so sánh hai đại lượng với $p = 0.3$.

::: figure fig:clt-de-moivre {fig=p1-de-moivre width=1}
Các xác suất nhị thức $\mathbb{P}(S = k)$ với $p = 0.3$ dưới dạng cột, cùng mật độ chuẩn với kỳ vọng $np$ và phương sai $np(1 - p)$. Trái: $n = 10$; khoảng chênh lớn nhất giữa một cột và đường cong là $0.0168$, và tỉ số giữa cột và đường cong tại kỳ vọng là $0.969$. Phải: $n = 100$; khoảng chênh là $0.0018$ và tỉ số là $0.997$. Các cột của $n = 10$ lệch sang phải; tại $n = 100$ độ lệch nhỏ.
:::

::: example ex:clt-tosses (Mười nghìn lần tung)
Tung một đồng xu cân đối 10000 lần. Số $S$ lần ra mặt ngửa có kỳ vọng 5000 và độ lệch chuẩn $\sqrt{10000 \cdot \frac14} = 50$. Dạng tích phân cho
$$ \mathbb{P}(4950 \le S \le 5050) = \mathbb{P}(-1 \le Z \le 1) \approx \Phi(1) - \Phi(-1) \approx 0.6827 . $$
Giá trị chính xác là $0.6875$. Chênh lệch đến từ hai giá trị đầu mút 4950 và 5050: mỗi giá trị có xác suất $\frac{1}{50}\varphi(1) \approx 0.0048$, và tích phân chỉ tính một nửa của mỗi giá trị. @sec:clt-uses sửa điều này bằng hiệu chỉnh liên tục. Trong @ex:lln-poll, luật yếu cần hàng nghìn lần tung cho một cận thô. Ở đây một giá trị của $\Phi$ cho ba chữ số đúng.
:::

## Bảng Galton

Năm 1889, Francis Galton mô tả một cỗ máy minh họa định lý [@galton1889]. Các viên bi rơi qua một tam giác các đinh. Tại mỗi đinh, một viên bi đi sang trái hoặc sang phải với xác suất $\frac12$, và sau $n$ hàng nó rơi vào một trong $n + 1$ ngăn. Một viên bi rơi vào ngăn $k$ khi nó đi sang phải $k$ lần, nên ngăn của nó có phân phối nhị thức với các tham số $n$ và $\frac12$. Chiều cao của các đống bi trong các ngăn theo đường cong của dạng địa phương. Một **bảng Galton** là một cỗ máy như vậy, hoặc mô phỏng của nó.

::: algorithm alg:galton-board (Bảng Galton)
Đầu vào: số hàng $n$ và số viên bi $m$. Đầu ra: các số đếm $c_0, \ldots, c_n$ của các ngăn.
1. đặt $c_k = 0$ với $k = 0, \ldots, n$
2. với $b = 1, \ldots, m$:
3. | đặt $k = 0$
4. | với $r = 1, \ldots, n$: với xác suất $\frac12$, đặt $k = k + 1$
5. | đặt $c_k = c_k + 1$
6. trả về $c_0, \ldots, c_n$
:::

::: lean alg:galton-board
:::

Hàm Go `Board` của `examples/P1/galton` chính là thuật toán. Một lời gọi `rng.IntN(2)` là một đồng xu cân đối.

```go file=examples/P1/galton/galton.go region=board
counts := make([]int, rows+1)
for b := 0; b < balls; b++ {
    k := 0 // the number of steps to the right
    for r := 0; r < rows; r++ {
        if rng.IntN(2) == 1 {
            k++
        }
    }
    counts[k]++
}
return counts
```

Mỗi số đếm $c_k$ có phân phối nhị thức với các tham số $m$ và $\binom{n}{k}2^{-n}$, nên kỳ vọng của nó là $m\binom nk 2^{-n}$. @fig:clt-galton-board cho thấy một bảng với 12 hàng và 1000 viên bi. Phép kiểm thử của gói thả 10000 viên bi qua 12 hàng và so sánh các số đếm với kỳ vọng của chúng bằng thống kê khi bình phương $\sum_k \frac{(c_k - e_k)^2}{e_k}$. Giá trị là $14.68$, thấp hơn nhiều so với $32.9$, ngưỡng mà một bảng đúng vượt qua với xác suất $0.001$.

::: figure fig:clt-galton-board {fig=p1-galton-board width=1}
(a) Một bảng Galton với 12 hàng đinh. Đường đi được vẽ đi sang phải 5 lần và rơi vào ngăn 5. (b) Số đếm của 1000 viên bi mô phỏng dưới dạng cột, các số đếm kỳ vọng $1000 \binom{12}{k} 2^{-12}$ dưới dạng chấm, và 1000 lần mật độ chuẩn với kỳ vọng 6 và phương sai 3. Ngăn 6 có 231 viên bi so với kỳ vọng $225.6$, và ngăn 5 có 203 so với $193.4$.
:::

::: pitfall pit:clt-small-p (Một p nhỏ cần một n lớn)
Xấp xỉ kém khi $np$ hoặc $nq$ nhỏ, ngay cả với $n$ lớn. Cho $n = 1000$ và $p = 0.002$, nên kỳ vọng là 2 và độ lệch chuẩn là $1.413$. Đường cong chuẩn đặt một khối lượng lớn dưới 0, nơi phân phối nhị thức không có khối lượng nào. Xấp xỉ chuẩn cho $\mathbb{P}(S \ge 8) \approx 4.95 \cdot 10^{-5}$, nhưng giá trị chính xác là $0.00108$, lớn hơn 22 lần. Phân phối Poisson với kỳ vọng 2 (@thm:poisson-limit) cho $0.00110$. Một quy tắc thông dụng đòi hỏi $npq \ge 10$ trước khi dùng đường cong chuẩn cho phân phối nhị thức.
:::

::: check chk:clt-de-moivre
1. Dùng dạng địa phương để xấp xỉ xác suất có đúng 50 lần mặt ngửa trong 100 lần tung một đồng xu cân đối.
2. Với $p$ nào thì phần dư trong bước 3 của chứng minh triệt tiêu đến bậc $\frac{1}{\sqrt n}$, và vì sao?
3. Một bảng Galton có 20 hàng. Khoảng 95 % số viên bi rơi vào giữa hai ngăn nào?
:::
