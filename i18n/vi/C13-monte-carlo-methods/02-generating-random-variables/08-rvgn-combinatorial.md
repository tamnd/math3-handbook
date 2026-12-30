---
title: "Các hoán vị, các tập con và các điểm Poisson"
source: content/C13-monte-carlo-methods/02-generating-random-variables/08-rvgn-combinatorial.md
source_hash: "88dc23b7"
translator: agent
reviewed_by: ""
---

Một số mục tiêu không phải là số. Một phép kiểm định có thể cần một thứ tự ngẫu nhiên của $n$ phần tử, một mẫu ngẫu nhiên gồm $k$ bản ghi từ một tệp dài, hoặc các thời điểm ngẫu nhiên của một quá trình Poisson. Mỗi việc đó có một phương pháp chính xác ngắn gọn.

## Các số nguyên ngẫu nhiên và các phép xáo bài

Mọi bộ lấy mẫu tổ hợp đều cần một số nguyên đều trên $\{0, \dots, n - 1\}$. Hàm Below của gói phần mềm của chúng tôi lấy các từ $B$ và giữ lại từ đầu tiên có $B \ge t$, với $t = 2^{64} \bmod n$. Nó trả về $B \bmod n$. Các từ được giữ lại tạo thành tập $\{t, \dots, 2^{64} - 1\}$, có cỡ $2^{64} - t$ là một bội của $n$. Các từ độc lập và đều, nên từ được giữ lại đều trên tập này. Mỗi số dư ứng với cùng một số lượng từ được giữ lại, nên kết quả đều một cách chính xác. Một từ được giữ lại với xác suất lớn hơn $\frac12$.

::: proposition prop:rvgn-fisher-yates (Phép xáo bài Fisher-Yates) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $a_0, \dots, a_{n-1}$ đôi một khác nhau. Với $i = n - 1, n - 2, \dots, 1$, lấy $J_i$ đều trên $\{0, \dots, i\}$, độc lập với các lần lấy trước, và đổi chỗ $a_i$ với $a_{J_i}$. Khi đó mỗi thứ tự trong $n!$ thứ tự của các phần tử xuất hiện với xác suất $1 / n!$.
:::

::: proof
Bộ $(J_{n-1}, \dots, J_1)$ nhận $n (n - 1) \cdots 2 = n!$ giá trị, mỗi giá trị với xác suất $1 / n!$. Ta chỉ ra rằng các bộ khác nhau cho các thứ tự khác nhau. Vị trí $n - 1$ không bị động đến sau bước đầu tiên, nên phần tử cuối cùng của đầu ra là phần tử nằm ở vị trí $J_{n-1}$ lúc ban đầu. Vậy đầu ra xác định $J_{n-1}$. Các bước còn lại xáo trộn $n - 1$ vị trí đầu tiên, và bằng quy nạp theo $n$, đầu ra xác định $J_{n-2}, \dots, J_1$. Một đơn ánh giữa hai tập có $n!$ phần tử là một song ánh, nên mỗi thứ tự đến từ đúng một bộ.
:::

Đây là **phép xáo bài Fisher-Yates**, ở dạng của Durstenfeld [@durstenfeld1964]. Nó dùng $n - 1$ số nguyên ngẫu nhiên và $n - 1$ lần đổi chỗ. Với hạt giống $91$, mã nguồn của chúng tôi biến $(1, 2, 3, 4, 5)$ thành $(5, 2, 3, 1, 4)$.

```go file=examples/C13/rng/shuffle.go region=shuffle
// Shuffle puts a in a uniform random order by the Fisher-Yates method in
// the form of Durstenfeld (1964). It returns the number of calls to Below,
// which is len(a) - 1.
func Shuffle(s Source, a []int) int {
    calls := 0
    for i := len(a) - 1; i >= 1; i-- {
        j := int(Below(s, uint64(i+1)))
        calls++
        a[i], a[j] = a[j], a[i]
    }
    return calls
}
```

::: pitfall pit:rvgn-naive-shuffle (Đổi chỗ với một vị trí bất kỳ)
Một biến thể hay gặp đổi chỗ $a_i$ với $a_J$, với $J$ đều trên toàn bộ $\{0, \dots, n - 1\}$, ở mỗi bước $i = 0, \dots, n - 1$. Nó có $n^n$ bộ đồng khả năng. Với $n = 3$, đó là $27$ bộ cho $6$ thứ tự, và $27$ không phải là bội của $6$, nên các thứ tự không thể đồng khả năng.
:::

## Lấy mẫu hồ chứa

Một luồng $x_0, x_1, \dots$ đi qua một lần, và độ dài $n$ của nó không được biết trước. Ta muốn một tập con đều gồm $k$ phần tử, với bộ nhớ chỉ đủ cho $k$ phần tử.

::: proposition prop:rvgn-reservoir (Lấy mẫu hồ chứa) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Giữ $x_0, \dots, x_{k-1}$ trong $k$ ô. Với mỗi phần tử đến sau $x_t$, lấy $J$ đều trên $\{0, \dots, t\}$, độc lập với quá khứ, và đặt $x_t$ vào ô $J$ nếu $J < k$. Khi đó với mọi $t \ge k - 1$, tập nằm trong các ô sau phần tử $t$ đều trên $\binom{t+1}{k}$ tập con cỡ $k$ của $\{x_0, \dots, x_t\}$. Số lần thay thế kỳ vọng với một luồng có độ dài $n$ là $\sum_{s = k+1}^{n} k / s$.
:::

::: proof
Quy nạp theo $t$. Với $t = k - 1$, chỉ có một tập con. Giả sử khẳng định đúng với $t$, và cho $S$ là một tập con cỡ $k$ của $\{x_0, \dots, x_{t+1}\}$. Đặt $m = t + 2$, là số phần tử đã thấy.

Nếu $x_{t+1} \notin S$, các ô chứa $S$ khi và chỉ khi trước đó chúng chứa $S$ và $J \ge k$. Điều này có xác suất $\binom{m-1}{k}^{-1} \frac{m - k}{m} = \binom{m}{k}^{-1}$.

Nếu $x_{t+1} \in S$, trước đó các ô chứa $S \setminus \{x_{t+1}\}$ và một phần tử $y \notin S$, với $m - k$ cách chọn $y$, và $J$ là ô của $y$. Điều này có xác suất $(m - k) \binom{m-1}{k}^{-1} \frac{1}{m} = \binom{m}{k}^{-1}$.

Phần tử $x_t$ thay thế một phần tử với xác suất $k / (t + 1)$, và tổng theo $t = k, \dots, n - 1$ cho số lần thay thế.
:::

Số lần này là $k (H_n - H_k)$, với các số điều hòa $H_n$, và gần với $k \log(n / k)$. Với $n = 10^6$ và $k = 10$, nó bằng $114.6376$, so với $k \log(n/k) = 115.1293$. Vitter gọi phương pháp này là Algorithm R và đưa ra các phương pháp nhanh hơn, bỏ qua một số phần tử [@vitter1985].

Hàm Reservoir của shuffle.go cài đặt phương pháp này.

## Các quá trình Poisson trên một đường thẳng

P3 định nghĩa quá trình Poisson bằng các số đếm của nó (@def:mkv-poisson-process), xây dựng nó từ các khoảng cách mũ trong @eq:mkv-gaps, và chạy hai bộ lấy mẫu trong @alg:mkv-poisson. Ta phát biểu chúng cùng với chứng minh, và ta viết $\rho$ cho cường độ của quá trình, vì ở đây $\lambda$ là độ đo Lebesgue.

::: proposition prop:rvgn-poisson-process (Hai bộ lấy mẫu của một quá trình Poisson) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Cho $\rho > 0$ và $T > 0$.

1. Cho $E_1, E_2, \dots$ độc lập có phân phối $\operatorname{Exp}(1)$ và $T_j = (E_1 + \dots + E_j) / \rho$. Các điểm $T_j \le T$ là các điểm nằm trong $[0, T]$ của một quá trình Poisson cường độ $\rho$.
2. Cho $N \sim \operatorname{Poisson}(\rho T)$, và khi biết $N = n$, cho $U_1, \dots, U_n$ độc lập và đều trên $[0, T]$. Các giá trị đã sắp xếp $U_{(1)} < \dots < U_{(N)}$, cùng với $N$, có cùng phân phối đồng thời với các điểm của phần 1 cùng với số lượng của chúng.
:::

::: proof
1. Các khoảng cách $E_j / \rho$ độc lập và có phân phối $\operatorname{Exp}(\rho)$. Vậy theo @thm:mkv-poisson-increments, quá trình đếm @eq:mkv-gaps là một quá trình Poisson cường độ $\rho$.
2. Trong phần 1, số điểm nằm trong $[0, T]$ có phân phối $\operatorname{Poisson}(\rho T)$. Khi biết số này bằng $n$, theo @prop:mkv-order-statistics, các điểm có phân phối của $n$ điểm đều độc lập của $[0, T]$ xếp theo thứ tự tăng dần. Đây là phân phối trong phần 2.
:::

Bộ lấy mẫu thứ nhất đi dọc theo đường thẳng. Bộ lấy mẫu thứ hai cố định số đếm trước, nên nó phù hợp với một cửa sổ $[0, T]$ cho trước. Trong mặt phẳng, @prop:ppp-conditional của P4 cho cùng cách tách đó cho một quá trình điểm Poisson trên một tập bị chặn: một số đếm Poisson, rồi các điểm độc lập. @exr:rvgn-ppp-disc dùng nó trên một hình tròn.

::: example ex:rvgn-poisson-points (Cường độ 2 trên [0, 3])
Với $\rho = 2$, $T = 3$ và hạt giống $92$, bộ lấy mẫu dùng các khoảng cách trả về năm điểm: $0.4768$, $1.7670$, $2.0207$, $2.5517$ và $2.9365$. Sau đó cùng bộ sinh đó chạy bộ lấy mẫu thứ hai $200\,000$ lần. Số đếm trung bình là $5.9954 \pm 0.0055$, so với $\rho T = 6$. @fig:rvgn-poisson cho thấy cả hai bộ lấy mẫu.
:::

::: figure fig:rvgn-poisson {fig=c13-rvgn-poisson width=0.9}
(a) Quỹ đạo đếm $N_t$ của năm điểm của @ex:rvgn-poisson-points, xây dựng từ các khoảng cách mũ. (b) Các số đếm trong $[0, 3]$ của $10^4$ lần chạy bộ lấy mẫu đều với $\rho = 2$, so với các xác suất $\operatorname{Poisson}(6)$.
:::

::: check chk:rvgn-combinatorial

1. Với $n = 3$, trung bình Below dùng bao nhiêu từ?
2. Trong lấy mẫu hồ chứa với $k = 1$, xác suất để ô chứa $x_0$ ở cuối một luồng có độ dài $n$ là bao nhiêu?
3. Lấy $T = 1$ và $N = 2$ trong phần 2 của @prop:rvgn-poisson-process. Mật độ của điểm thứ nhất là gì?
:::
