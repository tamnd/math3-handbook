---
title: "Phần đảo yếu"
source: content/P5-information-theory/08-fano-converse/04-cnvs-converse.md
source_hash: "00f740c8"
translator: agent
reviewed_by: ""
---

Một mã biến một thông điệp thành một phép đoán về thông điệp đó, và mối liên hệ duy nhất giữa hai bên là kênh. Kênh mang không quá $nC$ bit. Bất đẳng thức Fano cho biết điều này có ý nghĩa gì đối với sai số.

::: theorem thm:cnvs-weak-converse (Phần đảo yếu) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ với dung lượng $C$. Mỗi mã $(n, M)$ với $M \ge 2$ và tốc độ $R = \frac1n \log M$ có sai số trung bình ít nhất là
$$ 1 - \frac CR - \frac1{nR} . $$ {#eq:cnvs-weak-converse}
Cận này đúng với mỗi bộ mã hóa và mỗi bộ giải mã, kể cả khi bộ giải mã dùng thêm sự ngẫu nhiên. Nói riêng, không tốc độ nào lớn hơn $C$ đạt được.
:::

::: proof
Giả sử thông điệp $m$ có phân phối đều trên $\{1, \ldots, M\}$. Đặt $X^n = x^n(m)$, gọi $Y^n$ là đầu ra, và gọi $\hat m$ là câu trả lời của bộ giải mã. Khi biết $X^n$, đầu ra không phụ thuộc vào thông điệp, và $\hat m$ được tạo ra từ $Y^n$. Vậy $m \to X^n \to Y^n$ và $m \to Y^n \to \hat m$ là các bộ ba Markov. Theo @thm:mutu-data-processing và @thm:cpty-n-letters,
$$ I(m; Y^n) \le I(X^n; Y^n) \le n C . $$ {#eq:cnvs-message-information}
Bước thứ nhất đọc bộ ba $m \to X^n \to Y^n$ theo chiều ngược lại, như @sec:mutu-data-processing cho phép. Xác suất của $\hat m \ne m$ là sai số trung bình của mã. Theo @cor:cnvs-uniform-guess, xác suất này ít nhất là $1 - \frac{nC + 1}{\log M}$, và $\log M = nR$.

Bây giờ cho $R > C$ và giả sử $R$ đạt được. Các mã trong định nghĩa có các tốc độ $R_n \ge R$. Sai số lớn nhất của các mã này ít nhất bằng sai số trung bình của chúng, và sai số trung bình ít nhất là $1 - \frac C{R_n} - \frac1{n R_n} \ge 1 - \frac CR - \frac1{nR}$. Giới hạn của vế phải là $1 - \frac CR > 0$. Vậy các sai số không dần tới 0.
:::

Định lý này được gọi là **phần đảo yếu**. Phần đảo yếu nói rằng các sai số không dần tới 0, nhưng không nói rằng chúng dần tới 1. Chứng minh ngắn vì mỗi bước có một định lý riêng: bất đẳng thức Fano cho phép đoán, bất đẳng thức xử lý dữ liệu cho bộ mã hóa, và Chương 7 cho $n$ lần dùng kênh.

::: corollary cor:cnvs-bsc (Kênh nhị phân đối xứng) {lean="none: chưa có trong Mathlib"}
Cho $0 \le \varepsilon \le 1$. Mỗi mã với $M \ge 2$ thông điệp, độ dài $n$ và tốc độ $R$ cho kênh nhị phân đối xứng với nhiễu $\varepsilon$ có sai số trung bình ít nhất là
$$ 1 - \frac{1 - h(\varepsilon)}R - \frac1{nR} . $$
:::

::: proof
Với mỗi phân phối đầu vào, $I(X; Y) = H(Y) - h(\varepsilon) \le 1 - h(\varepsilon)$, với đẳng thức khi $X$ là một bit cân đối, vì khi đó $Y$ cũng cân đối. Vậy kênh này có $C = 1 - h(\varepsilon)$.
:::

Chương đầu tiên của D5 (Lý thuyết mã) phát biểu cận này với cùng các hằng số, và nói rằng các công cụ nằm trong tập sách này. Vậy chỗ trống trong chương đó nay đã được lấp.

::: example ex:cnvs-bsc-numbers (Hai tốc độ với nhiễu 0.1)
Ở đây $C = 0.531$. Với $R = 0.6$, sai số ít nhất là $1 - \frac{0.531}{0.6} - \frac1{0.6 \, n}$. Với $n = 1000$, cận này là 0.1133, và khi $n \to \infty$, cận tăng tới 0.115. Với $R = 0.75$, hai số này là 0.2907 và 0.292.

Với các mã ngắn thì khác. Mã có hai phép kiểm tra có $n = 5$ và $R = 0.6$. Khi đó cận là $-0.218$, trong khi sai số thật là 0.213. Với $R = 0.6$, cận chỉ dương từ $n = 15$ trở đi.
:::

## Sai số của các bit

Một khối bị sai có thể có một bit sai hoặc nhiều bit sai. Một người mua dùng mã để gửi ảnh thì quan tâm đến tỉ lệ các bit sai. Giả sử thông điệp là một từ $S^k$ gồm $k \ge 1$ bit cân đối độc lập, tức là $M = 2^k$ và $R = \frac kn$. Bộ giải mã trả lời bằng một từ $\hat S^k$ gồm $k$ bit. *Sai số bit* của mã là
$$ b = \frac1k \sum_{j=1}^k \mathbb{P}(\hat S_j \ne S_j) , $$ {#eq:cnvs-bit-error}
tức là tỉ lệ trung bình của các bit sai.

::: proposition prop:cnvs-bit-error (Các bit cũng bị sai) {lean="none: chưa có trong Mathlib"}
Mỗi mã với $k = nR$ bit thông điệp như trên thỏa mãn
$$ R \, \big( 1 - h(b) \big) \le C . $$ {#eq:cnvs-bit-bound}
Vậy nếu $R > C$, thì $b \ge b_0$, trong đó $b_0$ là số giữa 0 và $\frac12$ với $h(b_0) = 1 - \frac CR$.
:::

::: proof
Đặt $b_j = \mathbb{P}(\hat S_j \ne S_j)$. Theo phần 3 của @thm:entr-chain-rule và @thm:entr-conditioning, $H(S^k \mid Y^n) \le \sum_j H(S_j \mid Y^n)$. Theo @thm:cnvs-fano cho hai chữ cái, mỗi số hạng không vượt quá $h(b_j)$. Hàm $h$ lõm trên $[0, 1]$ (@thm:entr-concave). Ta dùng bất đẳng thức trong định lý đó $k - 1$ lần, mỗi lần cho một số hạng mới của trung bình, và được
$$ H(S^k \mid Y^n) \le \sum_{j=1}^k h(b_j) \le k \, h(b) . $$
Mặt khác, $H(S^k \mid Y^n) = k - I(S^k; Y^n) \ge k - nC$ theo @eq:cnvs-message-information. Kết hợp lại, ta có $k (1 - h(b)) \le nC$, và ta chia cho $n$. Nếu $R > C$, thì $h(b) \ge 1 - \frac CR > 0$. Hàm $h$ tăng từ 0 đến 1 trên đoạn từ 0 đến $\frac12$, nên $b \ge b_0$ hoặc $b > \frac12$. Trong cả hai trường hợp, $b \ge b_0$.
:::

Cận này không chứa $n$. Với nhiễu 0.1 và $R = 0.6$, ta được $h(b) \ge 0.115$ và $b \ge 0.0154$. Tính trung bình, một thông điệp gồm 600 bit có ít nhất 9 bit sai. Với $R = 0.75$, cận là $b \ge 0.0513$.

@fig:cnvs-weak cho thấy cả hai cận. Khi tốc độ lớn hơn dung lượng một chút, sai số bit có thể rất nhỏ. Đường cong cho các khối bắt đầu với độ dốc 1. Đường cong cho các bit bắt đầu với độ dốc 0, vì $h$ dốc vô hạn tại 0. Sau đó độ dốc của đường cong này tăng nhanh đến mức hình vẽ hầu như không cho thấy đoạn đầu nằm ngang.

::: figure fig:cnvs-weak {fig=p5-cnvs-weak width=1.0}
Các cận dưới khi tốc độ lớn hơn dung lượng, theo tốc độ tính bằng bội của $C$. Đường cong trên là giới hạn $1 - \frac CR$ của cận cho các khối. Đường cong dưới là cận $b_0$ cho các bit, với $h(b_0) = 1 - \frac CR$.
:::

Các cận này tốt đến đâu? Giả sử có các mã với tốc độ nhỏ hơn $C$ một chút và với sai số nhỏ, như Chương 9 chứng minh. Khi đó một bên gửi với tốc độ $R > C$ có thể gửi an toàn một phần $\frac CR$ của các bit, và bên nhận tung một đồng xu cho các bit khác. Sai số bit là khoảng $\frac12 (1 - \frac CR)$. Với $R = 0.6$, sai số này là 0.0575, gần gấp bốn lần cận 0.0154.

::: check chk:cnvs-converse
1. Một mã cho một kênh với $C = 0.5$ có tốc độ 0.8. Khi $n \to \infty$, còn lại cận nào cho sai số trung bình?
2. Một kênh có dung lượng 0. Phần đảo yếu nói gì về một mã với $M = 2$ và về một mã với $M = 1024$? Sai số trung bình tốt nhất cho $M$ thông điệp bằng đúng bao nhiêu?
3. Chứng minh dùng giả thiết kênh không nhớ ở đâu?
4. Một mã với $R = 2C$ có sai số bit $b$. Chỉ ra rằng $b \ge 0.11$.
:::
