---
title: "Tốc độ entropy"
source: content/P5-information-theory/04-equipartition/06-aepr-rate.md
source_hash: "6011e23f"
translator: agent
reviewed_by: ""
---

Các chữ cái của một văn bản không độc lập. Trong tiếng Anh, sau “q” là “u”, và sau dấu chấm là một dấu cách. Bóng đèn của @ex:entr-switch có cùng tính chất này ở dạng nhỏ: ban đầu bóng đèn sáng hoặc tắt với xác suất bằng nhau, và mỗi ngày nó đổi trạng thái với xác suất $0.1$. Mỗi ngày là một bit cân đối, nhưng bản ghi của $1000$ ngày chỉ có $469.5$ bit, vì
$$ H(X^{1000}) = H(X_1) + \sum_{k=2}^{1000} H(X_k \mid X^{k-1}) = 1 + 999 \cdot h(0.1) = 469.5 . $$ {#eq:aepr-lamp}
Vậy về lâu dài, một ngày tốn $0.469$ bit. Ta muốn có một con số như vậy cho mỗi nguồn có nhớ. Việc này cần một điều kiện: các quy tắc của nguồn không thay đổi theo thời gian.

::: definition def:aepr-stationary (Nguồn dừng) {lean="none: Mathlib có điều kiện về phép dịch chuyển, dưới dạng ánh xạ bảo toàn độ đo"}
Một nguồn với bảng chữ cái hữu hạn $\mathcal{X}$ là một dãy biến ngẫu nhiên $X_1, X_2, \ldots$ nhận giá trị trong $\mathcal{X}$. Nguồn này là nguồn dừng nếu với mỗi $n \ge 1$ và mỗi từ $w \in \mathcal{X}^n$
$$ \mathbb{P}(X_2 X_3 \ldots X_{n+1} = w) = \mathbb{P}(X_1 X_2 \ldots X_n = w) . $$ {#eq:aepr-stationary}
:::

Áp dụng @eq:aepr-stationary nhiều lần, ta thấy mỗi khối $X_{m+1} \ldots X_{m+n}$ có cùng phân phối với $X_1 \ldots X_n$. Nói riêng, mọi chữ cái có phân phối của $X_1$. Các chữ cái độc lập có cùng phân phối tạo thành một nguồn dừng. Bóng đèn cũng vậy: mỗi từ $w$ có xác suất $\frac12 \cdot 0.1^j \cdot 0.9^{n - 1 - j}$, trong đó $j$ là số lần đổi trạng thái trong $w$, và xác suất này không phụ thuộc vào ngày bắt đầu của từ. Một bóng đèn chắc chắn sáng vào ngày đầu tiên thì không phải là nguồn dừng.

Với một nguồn dừng, có hai con số tự nhiên cho chi phí của một chữ cái. Số thứ nhất là trung bình $\frac1n H(X^n)$ trên một khối dài. Số thứ hai là $H(X_n \mid X^{n-1})$, độ bất định của chữ cái tiếp theo khi đã biết mọi chữ cái trước nó. Hai số này có cùng giới hạn.

::: theorem thm:aepr-rate-exists (Tốc độ entropy) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một nguồn dừng với bảng chữ cái hữu hạn $\mathcal{X}$.

1. Các số $H(X_n \mid X^{n-1})$ không tăng theo $n$. Chúng có một giới hạn $\overline H \ge 0$.
2. Ta có $\frac1n H(X^n) \to \overline H$. Số $\overline H$ là **tốc độ entropy** của nguồn. Với mọi $n \ge 1$ ta có $\frac1n H(X^n) \ge H(X_n \mid X^{n-1}) \ge \overline H$.
3. Ta có $\overline H \le H(X_1)$, và dấu bằng xảy ra khi và chỉ khi các chữ cái $X_1, X_2, \ldots$ độc lập.

Với $n = 1$, ta hiểu $H(X_n \mid X^{n-1})$ là $H(X_1)$.
:::

::: proof
*Phần 1.* Viết $h_n = H(X_n \mid X^{n-1})$. Khi bỏ $X_1$ ra khỏi điều kiện, entropy chỉ có thể tăng hoặc giữ nguyên, theo @thm:entr-conditioning. Sau đó ta dịch đi một vị trí:
$$ h_{n+1} = H(X_{n+1} \mid X_1 X_2 \ldots X_n) \le H(X_{n+1} \mid X_2 \ldots X_n) = H(X_n \mid X_1 \ldots X_{n-1}) = h_n . $$ {#eq:aepr-decrease}
Bước thứ ba dùng giả thiết nguồn là nguồn dừng, vì một entropy có điều kiện chỉ phụ thuộc vào phân phối đồng thời. Một dãy không tăng và luôn $\ge 0$ có một giới hạn $\overline H \ge 0$.

*Phần 2.* Theo quy tắc dây chuyền (@thm:entr-chain-rule), $\frac1n H(X^n)$ là trung bình của $h_1, \ldots, h_n$. Mỗi số trong các số này ít nhất là $h_n$, và $h_n \ge \overline H$. Đây là khẳng định cuối cùng. Để tìm giới hạn, cho $m \ge 1$ cố định và $n > m$. Mỗi số trong $m$ số đầu tiên không vượt quá $h_1$, và mỗi số còn lại không vượt quá $h_{m+1}$, nên
$$ \overline H \le \frac1n H(X^n) \le \frac{m h_1 + (n - m) h_{m+1}}n . $$ {#eq:aepr-mean-limit}
Khi $n \to \infty$, vế phải tiến tới $h_{m+1}$. Với $m$ lớn, số này gần $\overline H$ tùy ý.

*Phần 3.* Ta có $\overline H \le h_n \le h_1 = H(X_1)$ với mọi $n$. Nếu các chữ cái độc lập, thì $h_n = H(X_n) = H(X_1)$ với mọi $n$, và $\overline H = H(X_1)$. Bây giờ giả sử $\overline H = H(X_1)$. Khi đó $h_n = H(X_1) = H(X_n)$ với mọi $n$, tức là $H(X_n \mid X^{n-1}) = H(X_n)$. Theo @thm:entr-conditioning, chữ cái $X_n$ độc lập với từ $X^{n-1}$. Vậy $\mathbb{P}(X^n = x^n) = \mathbb{P}(X^{n-1} = x^{n-1}) \, \mathbb{P}(X_n = x_n)$. Bằng quy nạp, xác suất của mỗi từ là tích lấy theo các chữ cái của nó, và điều này có nghĩa là mọi chữ cái độc lập.
:::

Tên gọi này là cách nói ngắn của “entropy tính trên mỗi chữ cái”. Đơn vị là bit cho mỗi chữ cái, và $\overline H$ nằm giữa $0$ và $\log \lvert \mathcal{X} \rvert$. Theo phần 2, $H(X^n) \ge n \overline H$ với mỗi $n$, nên một khối hữu hạn không bao giờ tốn ít hơn mức mà tốc độ entropy cho biết.

::: example ex:aepr-two-extremes (Hai nguồn với các chữ cái cân đối)
Cho $X_1, X_2, \ldots$ là các bit cân đối độc lập. Khi đó $\overline H = 1$. Bây giờ cho $B$ là một bit cân đối, và đặt $X_i = B$ với mọi $i$. Nguồn này là nguồn dừng, vì mỗi từ trong hai từ $00 \ldots 0$ và $11 \ldots 1$ có xác suất $\frac12$ với mỗi vị trí bắt đầu. Ở đây $H(X_1) = 1$ và $H(X_n \mid X^{n-1}) = 0$ với $n \ge 2$. Vậy $H(X^n) = 1$ với mọi $n$, và $\overline H = 0$. Một chữ cái của nguồn thứ hai cũng bất định như một chữ cái của nguồn thứ nhất. Tốc độ entropy nhận ra sự khác biệt.
:::

@fig:aepr-rate cho thấy cả hai dãy của @thm:aepr-rate-exists với một cỗ máy chuyển từ trạng thái $0$ sang $1$ với xác suất $0.1$ và từ $1$ sang $0$ với xác suất $0.4$. Entropy có điều kiện đạt đến giới hạn $0.569$ của nó ở chữ cái thứ hai. Trung bình cần lâu hơn nhiều: giá trị là $0.722$ với $n = 1$, $0.600$ với $n = 5$ và $0.577$ với $n = 20$. Mục tiếp theo tính các số này.

::: figure fig:aepr-rate {fig=p5-aepr-rate width=1.0}
Một xích dừng có hai trạng thái. Các điểm: $H(X_n \mid X^{n-1})$. Các vòng tròn: trung bình $\frac1n H(X^n)$. Đường nét đứt: tốc độ entropy $0.569$. Các điểm đạt đến giới hạn tại $n = 2$, vì nguồn là một xích Markov. Trung bình không bao giờ nằm dưới các điểm, và tiến chậm tới giới hạn. Trục tung bắt đầu từ $0.5$.
:::

Để tìm $\overline H$ từ dữ liệu, ta có thể đếm các từ độ dài $n$ trong một văn bản dài và tính $H(X^n) - H(X^{n-1}) = H(X_n \mid X^{n-1})$. Với các tần suất chính xác, số này là một cận trên của tốc độ entropy, theo @eq:aepr-decrease. Trong một văn bản ngắn, các số đếm thường cho giá trị quá nhỏ. Với $27$ ký tự đã có $27^4 = 531441$ từ độ dài $4$, nên văn bản phải dài. @sec:aepr-ergodic cho thấy Shannon đi xa hơn như thế nào bằng một ý tưởng khác.

::: check chk:aepr-rate
1. Một nguồn lặp lại khối $011$ mãi mãi, và điểm bắt đầu trong khối được chọn đều từ ba vị trí. Chỉ ra rằng đây là nguồn dừng, và tìm $H(X_1)$, $H(X_2 \mid X_1)$ và $\overline H$.
2. Một nguồn dừng có $H(X_1) = 1.5$ và $H(X_2 \mid X_1) = 1.2$. Bạn biết gì về $\overline H$ và về $H(X^{10})$?
3. Cho $X_1, X_2, \ldots$ là một nguồn dừng. Chỉ ra rằng nguồn gồm các cặp $Y_i = (X_{2i-1}, X_{2i})$ là nguồn dừng, và tốc độ entropy của nó là $2 \overline H$.
:::
