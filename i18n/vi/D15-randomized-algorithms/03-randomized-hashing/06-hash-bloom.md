---
title: "Bộ lọc Bloom"
source: content/D15-randomized-algorithms/03-randomized-hashing/06-hash-bloom.md
source_hash: "05993d14"
translator: agent
reviewed_by: ""
---

Đôi khi một câu trả lời “có” sai hiếm hoi cho câu hỏi “$y$ có trong tập không?” không gây hại gì. Một chương trình kiểm tra chính tả có thể chấp nhận một vài từ sai, và một bộ nhớ đệm có thể đọc đĩa vô ích một vài lần. Khi đó ta không cần lưu các khóa. Năm 1970, Bloom đề xuất chỉ lưu một mảng bit [@bloom1970].

::: definition def:hash-bloom (Bộ lọc Bloom) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $m, k \ge 1$, và cho $h_1, \dots, h_k \colon U \to \{0, \dots, m - 1\}$ là các hàm băm. Một **bộ lọc Bloom** cho một tập $S \subseteq U$ là một mảng gồm $m$ bit. Lúc đầu mọi bit là $0$, và phép chèn một khóa $x$ đặt các bit $h_1(x), \dots, h_k(x)$ thành $1$. Một truy vấn $y$ được trả lời “có” nếu các bit $h_1(y), \dots, h_k(y)$ đều là $1$, và “không” nếu ngược lại. Một dương tính giả là câu trả lời “có” cho một $y \notin S$.
:::

Một khóa của $S$ luôn nhận câu trả lời “có”, nên bộ lọc không có âm tính giả. Bộ lọc dùng $m$ bit, dù các khóa lớn đến đâu. Trong mục này và mục sau, các hàm là ngẫu nhiên hoàn toàn: $k(n + 1)$ giá trị $h_i(x)$, với $n$ khóa của $S$, một truy vấn $y \notin S$ và $i = 1, \dots, k$, độc lập và phân phối đều trên $\{0, \dots, m - 1\}$. Trong $k$ giá trị của một khóa có thể có các giá trị trùng nhau. Trong mô hình này, tỷ lệ dương tính giả là một xác suất trên các hàm, cho một truy vấn cố định $y$.

@fig:hash-bloom cho thấy một bộ lọc với $m = 16$ và $k = 3$, trong đó các khóa $a$, $b$ và $c$ đặt các bit $\{1, 5, 12\}$, $\{3, 5, 9\}$ và $\{7, 12, 14\}$. Bây giờ $7$ bit là $1$, nên một truy vấn với ba giá trị ngẫu nhiên mới nhận một câu trả lời “có” sai với xác suất $(7/16)^3 \approx 0.084$.

::: figure fig:hash-bloom {fig=d15-hash-bloom width=0.8}
Một bộ lọc Bloom với $16$ bit và $k = 3$. Các khóa $a$, $b$ và $c$ đặt các bit $1$, $3$, $5$, $7$, $9$, $12$ và $14$ (tô màu). Truy vấn $w$ đọc các bit $3$, $7$ và $14$, đều là $1$, và nhận một câu trả lời “có” sai. Truy vấn $v$ đọc các bit $2$, $9$ và $12$, và bit $2$ là $0$, nên nó nhận câu trả lời “không”.
:::

Vậy tỷ lệ này phụ thuộc vào số bit vẫn là $0$. Mệnh đề sau cho thấy số này tập trung gần trung bình của nó.

::: proposition prop:hash-bloom-zeros (Số bit không) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Chèn $n$ khóa vào một bộ lọc Bloom với $m$ bit và $k$ hàm ngẫu nhiên hoàn toàn, và gọi $X$ là số bit vẫn là $0$. Khi đó
$$ \mathbb{E}X = m\Bigl(1 - \frac{1}{m}\Bigr)^{kn} , $$
và với mỗi $t > 0$,
$$ \mathbb{P}(X - \mathbb{E}X \ge t) \le e^{-2t^2/(kn)} \qquad \text{và} \qquad \mathbb{P}(X - \mathbb{E}X \le -t) \le e^{-2t^2/(kn)} . $$
:::

::: proof
Bộ lọc là một hàm của $N = kn$ giá trị $\xi_1, \dots, \xi_N$ của các hàm tại các khóa, và các giá trị này độc lập và phân phối đều trên $\{0, \dots, m - 1\}$. Một bit $b$ vẫn là $0$ đúng khi không $\xi_j$ nào bằng $b$. Điều này có xác suất $(1 - \frac{1}{m})^{kn}$, và tính tuyến tính của kỳ vọng trên $m$ bit cho $\mathbb{E}X$.

Viết $X = f(\xi_1, \dots, \xi_N)$. Nếu một giá trị $\xi_j$ đổi từ $b$ thành $b'$ thì chỉ các bit $b$ và $b'$ có thể thay đổi. Bit $b'$ có thể đổi từ $0$ thành $1$, và bit $b$ có thể đổi từ $1$ thành $0$, nên $X$ thay đổi nhiều nhất $1$. Bất đẳng thức hiệu bị chặn (@thm:expo-bounded-differences) với mọi $c_j = 1$ và $C = kn$ cho cả hai đuôi.
:::

Viết $p_0 = (1 - \frac{1}{m})^{kn}$ cho tỷ phần kỳ vọng của các bit không. Với $t = \delta m$, tỷ phần $X/m$ cách $p_0$ không quá $\delta$ với xác suất ít nhất $1 - 2e^{-2\delta^2 m^2/(kn)}$, và xác suất này tiến tới $1$ với $m = 8n$, $k = 6$ và $n$ lớn.

Một truy vấn $y \notin S$ gặp một bit $1$ với xác suất $1 - X/m$ tại mỗi giá trị trong $k$ giá trị của nó. Công thức cổ điển của [@bloom1970] thay $X/m$ bằng trung bình của nó và cho tỷ lệ $(1 - p_0)^k$, hoặc xấp xỉ $(1 - e^{-kn/m})^k$ của nó. Bose và các đồng tác giả chỉ ra rằng công thức này không chính xác [@boseetal2008]. Mệnh đề sau cho thấy nó sai về phía nào, và sai nhiều nhất bao nhiêu.

::: proposition prop:hash-bloom-rate (Tỷ lệ dương tính giả) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Cho $m \ge 2$ và $n, k \ge 1$, và gọi $\rho$ là xác suất để một truy vấn $y \notin S$ cố định nhận câu trả lời “có”, với các hàm ngẫu nhiên hoàn toàn.

1. $\rho = \mathbb{E}\bigl[(1 - X/m)^k\bigr]$.
2. $(1 - e^{-kn/m})^k \le (1 - p_0)^k \le \rho$. Bất đẳng thức thứ hai là đẳng thức với $k = 1$, và là ngặt với $k \ge 2$.
3. Với mỗi $\delta > 0$,
$$ \rho \le \bigl(1 - e^{-kn/(m-1)} + \delta\bigr)^k + e^{-2\delta^2 m^2/(kn)} . $$
Với $\delta = \sqrt{kn\ln m}/m$, số hạng cuối là $1/m^2$.
:::

::: proof
*Phần 1.* Các giá trị $h_1(y), \dots, h_k(y)$ độc lập với bộ lọc và độc lập với nhau. Khi biết bộ lọc, mỗi giá trị rơi vào một bit $1$ với xác suất $(m - X)/m$, nên tất cả chúng rơi vào các bit $1$ với xác suất $(1 - X/m)^k$. Lấy kỳ vọng cho $\rho$.

*Phần 2.* Vì $1 - x \le e^{-x}$, ta có $p_0 = (1 - \frac{1}{m})^{kn} \le e^{-kn/m}$, và điều này cho bất đẳng thức thứ nhất. Đặt $\varphi(t) = (1 - t/m)^k$, một hàm lồi trên khoảng mở $(-1, m)$ chứa mọi giá trị của $X$. Bất đẳng thức Jensen (@thm:jensen) cho $\rho = \mathbb{E}\varphi(X) \ge \varphi(\mathbb{E}X) = (1 - p_0)^k$. Với $k = 1$, hàm $\varphi$ là afin, nên đẳng thức xảy ra. Với $k \ge 2$, hàm $\varphi$ là lồi ngặt, nên $\varphi(t) > \varphi(\mu) + \varphi'(\mu)(t - \mu)$ với $t \ne \mu = \mathbb{E}X$. Mà $X$ không phải là hằng số: cả $kn \ge 2$ giá trị có thể bằng nhau, khi đó $X = m - 1$, hoặc hai trong số chúng có thể khác nhau, khi đó $X \le m - 2$, và cả hai trường hợp có xác suất dương. Vậy $X \ne \mu$ với xác suất dương, và lấy kỳ vọng cho $\rho > \varphi(\mu)$.

*Phần 3.* Ta có $\ln(1 - \frac{1}{m}) = -\ln(1 + \frac{1}{m - 1}) \ge -\frac{1}{m - 1}$, nên $p_0 \ge e^{-kn/(m-1)}$. Gọi $G$ là biến cố $X/m > p_0 - \delta$. Trên $G$,
$$ \Bigl(1 - \frac{X}{m}\Bigr)^k \le (1 - p_0 + \delta)^k \le \bigl(1 - e^{-kn/(m-1)} + \delta\bigr)^k . $$
Ngoài $G$, biến $(1 - X/m)^k$ nhiều nhất là $1$, và $\mathbb{P}(G^c) = \mathbb{P}(X - \mathbb{E}X \le -\delta m) \le e^{-2\delta^2 m^2/(kn)}$ theo @prop:hash-bloom-zeros. Cộng hai phần này lại cho cận của $\rho$. Với $\delta$ đã cho, số mũ là $2\delta^2 m^2/(kn) = 2\ln m$.
:::

Vậy công thức cổ điển cho số quá thấp, nhưng chỉ thấp một chút khi $m$ lớn. Với $m = 8n$, $k = 6$ và $n = 10^6$, phần 3 với $\delta = 0.001221$ cho cận trên $0.021878$, nên tỷ lệ thật nằm giữa $0.02158$ và $0.02188$.

Với các bộ lọc nhỏ, sai số lớn. Số bit một là $m - X$, và theo phép đếm các toàn ánh, $m - X = j$ có xác suất $\binom{m}{j} j!\,S(kn, j)/m^{kn}$, trong đó $S(N, j)$ là một số Stirling loại hai. Vậy
$$ \rho = \sum_{j=1}^{m} \Bigl(\frac{j}{m}\Bigr)^k \binom{m}{j} \frac{j!\,S(kn, j)}{m^{kn}} , $$ {#eq:hash-bloom-exact}
và đây là công thức chính xác của [@boseetal2008]. Phép thử `TestBloomExact` tính nó bằng các phân số chính xác, và kiểm tra nó bằng cách duyệt hết trong các trường hợp nhỏ. Phép thử thấy tỷ lệ chính xác lớn hơn $(1 - p_0)^k$ với mọi $m \le 12$, $n \le 4$ và $2 \le k \le 6$. Với $m = 8$, $n = 1$ và $k = 6$, tỷ lệ chính xác là $0.043438$, so với $(1 - p_0)^k = 0.028046$ và $(1 - e^{-kn/m})^k = 0.021577$. Trong các bộ lọc lớn, các số này gần nhau. Phép thử `TestBloomSim` tạo $100$ bộ lọc với $m = 8000$, $n = 1000$ và $k = 6$, bằng bộ sinh `rand.NewPCG(2026, 8)`, và hỏi mỗi bộ lọc $10^5$ truy vấn mới. Số bit không trung bình là $3779.52$, so với $\mathbb{E}X = 3778.76$. Tỷ phần của các câu trả lời “có” sai là $0.021498$, so với $(1 - p_0)^k = 0.021583$, cách nhau khoảng một sai số chuẩn.

::: pitfall pit:hash-bloom-rate (Tỷ lệ này là cho một truy vấn)
Tỷ lệ $\rho$ là xác suất của một câu trả lời “có” sai cho một truy vấn $y$ không phụ thuộc vào các hàm. Nó không phải là tỷ phần của các câu trả lời “có” sai trong một bộ lọc cố định; tỷ phần đó là $(1 - X/m)^k$ và thay đổi theo từng bộ lọc. Một truy vấn lặp lại với cùng $y$ nhận cùng câu trả lời, nên các truy vấn lặp lại không phải là các phép thử độc lập.
:::

::: check chk:hash-bloom

1. Một bộ lọc Bloom có thể trả lời “không” cho một khóa của $S$ không?
2. Với $m = 16$, $k = 3$ và $n = 3$, $\mathbb{E}X$ bằng bao nhiêu?
3. Vì sao $\rho$ bằng $(1 - p_0)^k$ khi $k = 1$?
:::
