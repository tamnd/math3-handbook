---
title: "Định lý"
source: content/P5-information-theory/11-rate-distortion/05-ratd-coding.md
source_hash: "c3ced809"
translator: agent
reviewed_by: ""
---

Phần đảo cho một ranh giới. Bây giờ ta chứng minh rằng có những mã đạt tới ranh giới này. Như trong Chương 9, mã là một bảng ngẫu nhiên, nhưng các hàng của bảng là các câu trả lời chứ không phải các từ mã. Bộ mã hóa tìm một hàng khớp với từ nguồn và gửi số thứ tự của hàng đó. @fig:ratd-codebook cho thấy việc tìm kiếm này.

::: figure fig:ratd-codebook {fig=p5-ratd-codebook width=1.0}
Một lần tìm kiếm trong một bảng ngẫu nhiên có 16 từ, mỗi từ gồm 12 bit cân đối. Một ô được tô đậm là số một. Bộ mã hóa so sánh từ nguồn ở trên cùng với các hàng và gửi số thứ tự của hàng gần nhất. Các số bên phải đếm các bit sai.
:::

## Các cặp khớp với nhau

“Khớp” nghĩa là gì? Cặp hai từ phải trông giống một cặp từ kênh thử tốt nhất. Ta dùng các từ điển hình đồng thời của @def:ccth-jointly-typical và thêm một điều kiện về độ méo.

::: definition def:ratd-typical-pair (Cặp điển hình theo độ méo) {lean="none: chưa có trong Mathlib"}
Cho $p$ là một phân phối trên $\mathcal{X}$ và $W$ là một kênh thử, và cho $(X, \hat X)$ là cặp có phân phối $p(x) W(\hat x \mid x)$. Cho $\varepsilon > 0$ và $\eta > 0$. Các từ $x^n$ và $\hat x^n$ là một **cặp điển hình theo độ méo** nếu chúng điển hình đồng thời đối với phân phối này với số $\varepsilon$, và nếu
$$ d(x^n, \hat x^n) \le \mathbb{E} \, d(X, \hat X) + \eta . $$ {#eq:ratd-typical-pair}
Ta viết $T^n$ cho tập các cặp này.
:::

::: lemma lem:ratd-typical-pair (Các cặp thật khớp với nhau) {lean="none: chưa có trong Mathlib"}
Cho $(X^n, \hat X^n)$ gồm $n$ cặp độc lập có phân phối $p(x) W(\hat x \mid x)$. Khi đó $(X^n, \hat X^n) \notin T^n$ với xác suất không vượt quá
$$ \beta_n = \frac{V_X + V_{\hat X} + V_{X \hat X}}{n \varepsilon^2} + \frac{\operatorname{Var} d(X, \hat X)}{n \eta^2} , $$ {#eq:ratd-beta}
trong đó các số $V$ là các phương sai thông tin của ba phân phối.
:::

::: proof
Số hạng thứ nhất là phần 1 của @thm:ccth-joint-aep. Số $d(X^n, \hat X^n)$ là trung bình của $n$ biến độc lập có phân phối của $d(X, \hat X)$. Theo @thm:chebyshev-inequality, số này vượt trung bình của nó một lượng lớn hơn $\eta$ với xác suất không vượt quá $\frac{\operatorname{Var} d(X, \hat X)}{n \eta^2}$. Ta cộng hai xác suất.
:::

Một cặp thật gần như luôn khớp. Nhưng các hàng của bảng không được tạo ra từ $x^n$. Chúng được lấy ngẫu nhiên mà không nhìn vào $x^n$, và một hàng như vậy chỉ khớp với xác suất khoảng $2^{-n I}$. Vậy ta cần khoảng $2^{nI}$ hàng thì mới có một hàng khớp. Bất đẳng thức tiếp theo phát biểu chính xác điều này.

::: lemma lem:ratd-many-trials (Nhiều lần thử) {lean="none: một liên kết mới, xem phần bài tập"}
Cho $0 \le a \le 1$, $0 \le b \le 1$, và cho $M \ge 1$ là một số nguyên. Khi đó
$$ (1 - ab)^M \le 1 - a + e^{-bM} . $$ {#eq:ratd-many-trials}
:::

::: proof
Với $b$ cố định, hàm $a \mapsto (1 - ab)^M$ là hàm lồi trên $[0, 1]$. Vậy đồ thị của hàm này nằm dưới đường thẳng đi qua hai đầu mút của đồ thị:
$$ (1 - ab)^M \le (1 - a) \cdot 1 + a (1 - b)^M \le 1 - a + (1 - b)^M . $$
Từ $1 - b \le e^{-b}$ suy ra $(1 - b)^M \le e^{-bM}$.
:::

Hãy xem $ab$ là xác suất để một hàng khớp. Nếu $a = 1$ thì xác suất để cả $M$ hàng đều không khớp là không quá $e^{-bM}$, và số này rất nhỏ ngay khi $M$ lớn hơn $\frac1b$ nhiều. Thừa số $a$ đo xem bản thân từ nguồn tốt đến mức nào.

## Chứng minh

::: theorem thm:ratd-coding (Định lý tốc độ theo độ méo) {lean="none: chưa có trong Mathlib"}
Cho các chữ cái của nguồn độc lập và có phân phối $p$ trên $\mathcal{X}$, và cho $d$ là một hàm độ méo. Với mỗi $D \ge D_{\min}$, mỗi $\delta > 0$ và mỗi $R > R(D)$, tồn tại một số $n_0$ sao cho với mỗi $n \ge n_0$, có một mã $(n, M)$ với $M \le 2^{nR}$ và với độ méo trung bình không vượt quá $D + \delta$.
:::

Kế hoạch gồm bốn bước.

1. Lấy một kênh thử tốt nhất $W$ ứng với $D$. Lấy ngẫu nhiên các hàng từ phân phối $r$ của đầu ra của kênh này.
2. Một hàng khớp với $x^n$ với xác suất ít nhất bằng $2^{-n (I + 3 \varepsilon)}$ lần xác suất để đầu ra của $W$ khớp.
3. Với $2^{nR}$ hàng và $R > I$, gần như luôn có một hàng khớp, theo @lem:ratd-many-trials.
4. Nếu không có hàng nào khớp thì thiệt hại không vượt quá giá trị lớn nhất của $d$. Điều này hiếm xảy ra đến mức chi phí của nó nhỏ hơn $\frac\delta2$.

::: proof
*Bảng.* Cho $W$ là một kênh thử tốt nhất ứng với $D$, đặt $I = I(p, W) = R(D)$, và gọi $r$ là phân phối của đầu ra của $W$. Chọn $\varepsilon > 0$ với $I + 3 \varepsilon < R$, và đặt $\eta = \frac\delta2$. Gọi $M$ là số nguyên lớn nhất với $M \le 2^{nR}$, nên $M \ge \frac12 \cdot 2^{nR}$. Lấy ngẫu nhiên một bảng gồm $M$ từ có độ dài $n$, trong đó tất cả $nM$ chữ cái độc lập và có phân phối $r$. Bộ mã hóa gửi số thứ tự của hàng đầu tiên $\hat x^n$ có $(x^n, \hat x^n) \in T^n$. Nếu không có hàng nào như vậy, bộ mã hóa gửi số 1.

*Một hàng.* Cố định một từ $x^n$ với $p(x^n) > 0$. Gọi $a(x^n)$ là tổng của $W(\hat x^n \mid x^n)$ trên mọi $\hat x^n$ có $(x^n, \hat x^n) \in T^n$. Đây là xác suất để đầu ra của $W$ ứng với đầu vào $x^n$ khớp với $x^n$. Với một cặp trong $T^n$, cận @eq:ccth-pointwise nói rằng
$$ p(x^n) \, r(\hat x^n) \ge 2^{-n (I + 3 \varepsilon)} \, p(x^n) \, W(\hat x^n \mid x^n) . $$
Ta chia cho $p(x^n)$ và cộng trên các từ $\hat x^n$ khớp. Vậy một hàng của bảng khớp với xác suất ít nhất là $a(x^n) \, b$, trong đó $b = 2^{-n (I + 3 \varepsilon)}$.

*Mọi hàng.* Các hàng độc lập với nhau. Theo @lem:ratd-many-trials, xác suất để tất cả các hàng đều không khớp là không quá
$$ \big( 1 - a(x^n) \, b \big)^M \le 1 - a(x^n) + e^{-bM} . $$
Bây giờ lấy trung bình theo từ nguồn. Trung bình của $a(X^n)$ là xác suất để một cặp thật khớp, nên $1 - \mathbb{E} \, a(X^n) \le \beta_n$ theo @lem:ratd-typical-pair. Tính theo cả bảng lẫn từ nguồn, xác suất để không có hàng nào khớp là không quá
$$ F_n = \beta_n + \exp \big( {-\tfrac12} \cdot 2^{n (R - I - 3 \varepsilon)} \big) , $$ {#eq:ratd-failure}
và $F_n \to 0$.

*Độ méo.* Nếu có một hàng khớp thì độ méo không vượt quá $D + \frac\delta2$. Trong trường hợp còn lại, độ méo không vượt quá $d_{\max}$, giá trị lớn nhất của $d$. Vậy trung bình theo cả bảng lẫn từ nguồn không vượt quá $D + \frac\delta2 + d_{\max} F_n$. Với mọi $n$ đủ lớn, số này không vượt quá $D + \delta$. Có hữu hạn bảng, và trung bình này là một trung bình trên các bảng. Vậy ít nhất một bảng có độ méo trung bình theo từ nguồn không vượt quá $D + \delta$.
:::

Chứng minh có các phần giống như chứng minh của @thm:ccth-coding, nhưng mối nguy thì khác. Ở đó, một hàng sai mà khớp thì gây hại, nên bảng phải nhỏ. Ở đây, một bảng không có hàng nào khớp thì gây hại, nên bảng phải lớn. Ranh giới là $2^{nI}$ trong cả hai trường hợp.

::: corollary cor:ratd-achievable (Không có phần thêm) {lean="none: chưa có trong Mathlib"}
Cho $D > D_{\min}$ và $R > R(D)$. Với mọi $n$ đủ lớn, tồn tại một mã $(n, M)$ với $M \le 2^{nR}$ và với độ méo trung bình không vượt quá $D$.
:::

::: proof
Hàm $R(\cdot)$ liên tục tại $D$ (@thm:ratd-function). Vậy tồn tại $\delta > 0$ với $D - \delta \ge D_{\min}$ và $R(D - \delta) < R$. Dùng @thm:ratd-coding cho $D - \delta$ và $\delta$.
:::

Cùng với @thm:ratd-converse, hệ quả này cho $R(D)$ ý nghĩa của nó. Với $D > D_{\min}$, số $R(D)$ là cận dưới đúng của các tốc độ của mọi mã có độ méo trung bình không vượt quá $D$.

Tại $D = D_{\min}$, phần thêm $\delta$ có thể là cần thiết. Với đồng xu có $p = 0.1$ và với tỉ lệ sai, ta có $R(0) = h(0.1) = 0.469$. Một mã có độ méo trung bình đúng bằng 0 phải trả lại tất cả $2^n$ từ, nên tốc độ của mã đó là 1. Một mã có tỉ lệ sai rất nhỏ có thể có tốc độ gần 0.469, như trong Chương 4.

## Các từ phải dài bao nhiêu?

Bảng trong mục mở đầu trả lời câu hỏi này cho đồng xu cân đối với nửa bit cho mỗi bit. Tỉ lệ sai trung bình là 0.1117 với $n = 1000$, và cận cho mọi độ dài là 0.1100. Vậy một bảng ngẫu nhiên có độ dài này kém cận 1.5 phần trăm. Với $n = 10$, phần kém là lớn, vì tỉ lệ sai là 0.1845.

Bản thân chứng minh cho các con số yếu hơn. Cho $D = 0.11$, nên $R(D) = 0.5001$, và lấy $n = 1000$, $\delta = 0.04$ và $\varepsilon = 0.06$. Ở đây $V_X = V_{\hat X} = 0$, $V_{X \hat X} = 0.891$ và $\operatorname{Var} d = 0.0979$, nên $\beta_n = 0.247 + 0.245 = 0.492$. Với $R = 0.7$, số hạng thứ hai của $F_n$ nhỏ hơn $10^{-1000}$. Cận cho độ méo trung bình là $0.11 + 0.02 + 0.49$, và cận này tệ hơn một phép đoán mò. Chứng minh này nhằm vào giới hạn chứ không nhằm đưa ra những con số tốt. Tổng chính xác @eq:ratd-random-table tốt hơn, vì tổng đó dùng dạng đặc biệt của nguồn.

::: check chk:ratd-coding
1. Chứng minh của @thm:ratd-coding dùng bất đẳng thức $R > R(D)$ ở đâu?
2. Tính cả hai vế của @eq:ratd-many-trials với $a = \frac12$, $b = \frac12$ và $M = 2$.
3. Bộ mã hóa trong chứng minh gửi hàng đầu tiên khớp. Chứng minh thay đổi thế nào nếu bộ mã hóa gửi một hàng có độ méo nhỏ nhất?
4. Trong trường hợp tổng quát, vì sao ta không thể lấy ngẫu nhiên các hàng từ phân phối $p$ của nguồn?
:::
