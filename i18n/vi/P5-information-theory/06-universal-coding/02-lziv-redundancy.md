---
title: "Mã và phân phối, độ dư thừa và độ hối tiếc"
source: content/P5-information-theory/06-universal-coding/02-lziv-redundancy.md
source_hash: "4eae4ba3"
translator: agent
reviewed_by: ""
---

Ta muốn so sánh các mã cho những văn bản có nguồn chưa biết. Để làm điều này, trước hết ta thay các mã bằng các phân phối. Khi đó chi phí thêm của một mã là một độ phân kỳ, và mọi công cụ của Chương 2 đều áp dụng được.

Cho $\mathcal{X}$ là một bảng chữ cái hữu hạn và cố định $n$. Giả sử một mã giải mã được duy nhất cho từ $x^n$ độ dài $\ell(x^n)$ tính bằng bit. Các số $q(x^n) = 2^{-\ell(x^n)}$ có tổng không vượt quá 1, như trong chứng minh của @thm:srcd-entropy-bound. Nếu tổng nhỏ hơn 1, ta tăng một trong các số đó cho tới khi tổng bằng 1. Vậy $q$ là một phân phối trên $\mathcal{X}^n$, và $\log \frac1{q(x^n)} \le \ell(x^n)$ với mỗi từ. Theo chiều ngược lại, cho $q$ là một phân phối tùy ý trên $\mathcal{X}^n$ sao cho $q(x^n) > 0$ với mọi từ. Theo @thm:srcd-arithmetic, có một mã tiền tố với
$$ \ell(x^n) < \log \frac1{q(x^n)} + 2 . $$ {#eq:lziv-code-law}
Vậy các mã cho các từ độ dài $n$ và các phân phối trên các từ này là như nhau, sai khác không quá 2 bit cho cả văn bản. Từ đây trở đi ta chọn các phân phối $q$, và ta gọi $\log \frac1{q(x^n)}$ là chi phí của $x^n$.

::: definition def:lziv-regret (Độ dư thừa và độ hối tiếc) {lean="none: chưa có trong Mathlib"}
Cho $\mathcal{P}$ là một tập các phân phối trên $\mathcal{X}^n$, và cho $q$ là một phân phối trên $\mathcal{X}^n$ sao cho $q(x^n) > 0$ với mọi từ. Độ dư thừa của $q$ đối với phân phối $p$ trong $\mathcal{P}$ là $D(p \,\Vert\, q)$. **Độ hối tiếc của một mã** có phân phối $q$ tại từ $x^n$, so với $\mathcal{P}$, là
$$ \max_{p \in \mathcal{P}} \log \frac{p(x^n)}{q(x^n)} , $$ {#eq:lziv-regret}
nếu có phân phối trong $\mathcal{P}$ cho $x^n$ một xác suất dương và giá trị lớn nhất tồn tại.
:::

Cả hai số đều so sánh hai chi phí. Nếu $X^n$ có phân phối $p$, thì $D(p \,\Vert\, q)$ là trung bình của $\log \frac1{q(X^n)} - \log \frac1{p(X^n)}$. Vậy độ dư thừa là số bit thêm trung bình so với một bộ mã hóa biết $p$. Độ hối tiếc không cần văn bản ngẫu nhiên. Hãy nhìn vào một văn bản sau khi mọi việc đã xong, và chọn phân phối trong $\mathcal{P}$ phù hợp nhất với văn bản đó. Độ hối tiếc là số bit mà phân phối này đã có thể tiết kiệm được. Mỗi độ dư thừa là trung bình của các số không vượt quá độ hối tiếc. Vậy, nếu các giá trị lớn nhất tồn tại,
$$ D(p \,\Vert\, q) = \sum_{x^n} p(x^n) \log \frac{p(x^n)}{q(x^n)} \le \max_{x^n} \max_{p' \in \mathcal{P}} \log \frac{p'(x^n)}{q(x^n)} \qquad \text{với mỗi } p \in \mathcal{P} . $$ {#eq:lziv-red-reg}
Một cận của độ hối tiếc với mọi từ là lời hứa mạnh hơn. Cận này đúng với mỗi văn bản và không nói gì về xác suất.

## Các đồng xu

Lớp đầu tiên của ta là tập tất cả các đồng xu. Với $\theta$ trong $[0, 1]$, gọi $p_\theta$ là phân phối của $n$ bit độc lập, mỗi bit bằng 1 với xác suất $\theta$. Một từ có $k$ số 1 có xác suất
$$ p_\theta(x^n) = \theta^k (1 - \theta)^{n - k} . $$ {#eq:lziv-coin}
Đồng xu nào phù hợp nhất với từ này? Đặt $t = \frac kn$. Khi đó
$$ \log \frac1{p_\theta(x^n)} = n \Big( t \log \frac1\theta + (1 - t) \log \frac1{1 - \theta} \Big) . $$
Biểu thức trong ngoặc là chi phí của một đồng xu có xác suất $t$ dưới niềm tin $\theta$. Theo @eq:mutu-cross, biểu thức này bằng $h(t)$ cộng với một độ phân kỳ. Theo @thm:mutu-nonnegative, nó ít nhất bằng $h(t)$, và đẳng thức xảy ra khi và chỉ khi $\theta = t$. Kết luận này gồm cả $t = 0$ và $t = 1$, với $0^0 = 1$. Vậy
$$ \max_\theta p_\theta(x^n) = 2^{-n h(k/n)} , $$ {#eq:lziv-best-coin}
và độ hối tiếc của $q$ tại từ $x^n$ là $\log \frac1{q(x^n)} - n \, h(\frac kn)$. Đây là số mà ta đã gọi là số bit thêm trong @sec:lziv-opening.

::: proposition prop:lziv-two-part (Đếm trước) {lean="none: chưa có trong Mathlib"}
Cho $n \ge 1$, và với một từ $x^n$ gồm các bit có $k$ số 1, đặt
$$ q^*(x^n) = \frac1{(n + 1) \binom nk} . $$ {#eq:lziv-two-part}
Đây là một phân phối trên $\{0, 1\}^n$. So với tất cả các đồng xu, độ hối tiếc của nó không vượt quá $\log(n + 1)$ tại mỗi từ, và đẳng thức xảy ra khi và chỉ khi $k = 0$ hoặc $k = n$.
:::

::: proof
Có $\binom nk$ từ có $k$ số 1, nên tổng cộng các từ này nhận $\frac1{n + 1}$. Lấy tổng theo $n + 1$ giá trị của $k$ ta được 1.

Cho $\theta$ là một đồng xu và giả sử $x^n$ có $k$ số 1. Mọi từ có $k$ số 1 đều có cùng xác suất $p_\theta(x^n)$, và tổng các xác suất này không vượt quá 1. Vậy $\binom nk p_\theta(x^n) \le 1$, và
$$ \frac{p_\theta(x^n)}{q^*(x^n)} = (n + 1) \binom nk p_\theta(x^n) \le n + 1 . $$
Đẳng thức cho đồng xu tốt nhất $\theta = \frac kn$ có nghĩa là $n$ lần tung đồng xu này luôn cho đúng $k$ số 1. Điều này đúng với $\theta = 0$ và $\theta = 1$. Với $0 < \theta < 1$, mỗi số đếm có xác suất dương, nên không có đẳng thức.
:::

Phân phối $q^*$ là phân phối của phương pháp thứ nhất trong @sec:lziv-opening, khi không làm tròn. Cận $\log (n + 1)$ quá lớn với hầu hết các từ. Với $n = 1000$ và $k = 100$, độ hối tiếc là 5.39 bit, còn $\log 1001 = 9.97$. Số các từ có $k$ số 1 nhỏ hơn nhiều so với $2^{n h(k/n)}$, và điều này trả lại một phần của cái giá. @exr:lziv-round tìm ra cùng cái giá này theo một cách khác: gửi một giá trị làm tròn của $\frac kn$.

Với một bảng chữ cái có $m$ chữ cái, cùng phương pháp này gửi số đếm của mọi chữ cái trừ một. Độ hối tiếc của phương pháp này không vượt quá $(m - 1) \log (n + 1)$. Mục 4.5 đã dùng ý tưởng này cho một tập từ với một tốc độ cố định (@thm:aepr-universal). Ở đây độ dài có thể thay đổi theo văn bản.

## Mã phổ dụng

Đối với một lớp nguồn, ta đòi hỏi rằng chi phí thêm cho mỗi chữ cái mất dần.

::: definition def:lziv-universal (Mã phổ dụng) {lean="none: chưa có trong Mathlib"}
Cho $\mathcal{S}$ là một tập các nguồn dừng với bảng chữ cái hữu hạn $\mathcal{X}$. Với mỗi $n \ge 1$, cho một mã giải mã được duy nhất cho các từ trong $\mathcal{X}^n$, với các độ dài $\ell_n(x^n)$. Dãy mã này là một **mã phổ dụng** cho $\mathcal{S}$ nếu với mỗi nguồn trong $\mathcal{S}$, ký hiệu $\overline H$ là tốc độ entropy của nguồn đó, ta có
$$ \frac1n \, \mathbb{E} \, \ell_n(X^n) \to \overline H \qquad (n \to \infty) . $$ {#eq:lziv-universal}
:::

Các mã không được phụ thuộc vào nguồn. Theo @thm:srcd-entropy-bound và @thm:aepr-rate-exists, với mỗi mã, vế trái ít nhất bằng $\frac1n H(X^n) \ge \overline H$. Vậy định nghĩa đòi hỏi giới hạn tốt nhất có thể, cho mọi nguồn của lớp cùng một lúc. Tốc độ hội tụ có thể khác nhau từ nguồn này sang nguồn khác.

::: example ex:lziv-universal-coins (Tất cả các đồng xu)
Lấy mã số học cho phân phối $q^*$ của @prop:lziv-two-part. Với một đồng xu $\theta$, độ dài trung bình nhỏ hơn $n h(\theta) + D(p_\theta \,\Vert\, q^*) + 2$, và theo @eq:lziv-red-reg, số này không vượt quá $n h(\theta) + \log(n + 1) + 2$. Chia cho $n$. Giới hạn là $h(\theta)$, nên mã này phổ dụng cho tất cả các đồng xu. Ở đây tốc độ hội tụ là như nhau cho mọi đồng xu.

Mã này không phổ dụng cho tất cả các nguồn dừng. Nguồn lặp lại mãi mãi một bit cân đối có tốc độ 0, và mã này tốt cho nguồn đó, vì các từ $00 \ldots 0$ và $11 \ldots 1$ tốn $\log (n + 1)$ bit. Nhưng hãy lấy nguồn luân phiên, là $0101 \ldots$ hoặc $1010 \ldots$ với xác suất bằng nhau. Nguồn này cũng có tốc độ 0, và một nửa số bit của nó là 1. Mã chỉ nhìn thấy số đếm và phải trả khoảng 1 bit cho mỗi chữ cái.
:::

::: pitfall pit:lziv-one-text (Một mã cho một văn bản)
Câu “Mã này cần 5 bit cho văn bản của tôi” nói lên rất ít. Với mỗi văn bản riêng lẻ, có một mã gán từ mã 0 cho văn bản đó. Độ hối tiếc so sánh $q$ với một lớp $\mathcal{P}$, và phân phối $q$ được chọn trước khi nhìn thấy văn bản.
:::

::: check chk:lziv-redundancy
1. Tính độ hối tiếc của $q^*$ tại một từ với $n = 2$ và $k = 1$.
2. Giả sử $\mathcal{P}$ chỉ chứa phân phối đều trên $\{0, 1\}^n$. Với phân phối $q$ nào thì giá trị lớn nhất của độ hối tiếc là nhỏ nhất?
3. Một tập $\mathcal{P}$ chứa $M$ phân phối. Gọi $q$ là trung bình của các phân phối này, với trọng số $\frac1M$ cho mỗi phân phối. Chỉ ra rằng độ hối tiếc của $q$ không vượt quá $\log M$.
:::
