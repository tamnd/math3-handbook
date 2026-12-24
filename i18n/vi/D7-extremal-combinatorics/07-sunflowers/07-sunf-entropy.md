---
title: "Bốn quy tắc của entropy"
source: content/D7-extremal-combinatorics/07-sunflowers/07-sunf-entropy.md
source_hash: "785ce20f"
translator: agent
reviewed_by: ""
---

## Entropy

Entropy đo xem ta chưa biết bao nhiêu về một tập ngẫu nhiên trước khi nhìn thấy nó. Nó biến một câu hỏi về kích thước của một họ thành các câu hỏi về từng điểm. Trong mục này và mục tiếp theo, mọi biến ngẫu nhiên đều có hữu hạn giá trị.

::: definition def:sunf-entropy (Entropy và entropy có điều kiện)
Cho $X$ và $Y$ là các biến ngẫu nhiên trên cùng một không gian xác suất. *Entropy Shannon* của $X$ là
$$ H(X) = \sum_x \mathbb{P}(X = x) \, \log_2 \frac{1}{\mathbb{P}(X = x)} , $$
trong đó $x$ chạy qua các giá trị có $\mathbb{P}(X = x) > 0$. Với một giá trị $y$ có $\mathbb{P}(Y = y) > 0$, gọi $H(X \mid Y = y)$ là entropy của $X$ trong phân phối có điều kiện khi biết $Y = y$. *Entropy có điều kiện* của $X$ khi biết $Y$ là trung bình
$$ H(X \mid Y) = \sum_y \mathbb{P}(Y = y) \, H(X \mid Y = y) . $$
:::

Entropy chỉ phụ thuộc vào các xác suất, không phụ thuộc vào tên của các giá trị. Nếu $X$ chỉ lấy hai giá trị, với các xác suất $x$ và $1 - x$, thì $H(X) = h(x)$ với hàm số
$$ h(x) = - x \log_2 x - (1 - x) \log_2 (1 - x) \quad (0 < x < 1) , \qquad h(0) = h(1) = 0 . $$ {#eq:sunf-binary}
Hàm này liên tục trên $[0, 1]$, đối xứng qua $\frac 12$, và tăng trên $[0, \frac 12]$, vì $h'(x) = \log_2 \frac{1-x}{x}$. Giá trị lớn nhất của nó là $h(\frac 12) = 1$. @fig:sunf-entropy vẽ hàm này.

::: figure fig:sunf-entropy {fig=d7-sunf-entropy width=1}
Hàm $h$. Nếu một điểm không nằm trong một tập ngẫu nhiên với xác suất $x$, thì nó không nằm trong hợp của hai bản sao độc lập của tập đó với xác suất $x^2$. (a) Với $x = 0.8$, giá trị tăng từ $h(0.8) = 0.722$ lên $h(0.64) = 0.943$. (b) Với $x = 0.4$, giá trị giảm từ $h(0.4) = 0.971$ xuống $h(0.16) = 0.634$.
:::

Với nhiều biến, $H(X, Y)$ là entropy của cặp $(X, Y)$, và $H(X \mid Y, Z)$ có nghĩa là điều kiện là cặp $(Y, Z)$.

::: proposition prop:sunf-entropy-rules (Bốn quy tắc)
Cho $X$, $Y$, $X_1, \dots, X_n$ là các biến ngẫu nhiên có hữu hạn giá trị.

1. Nếu $X$ lấy $m$ giá trị với xác suất dương, thì $0 \le H(X) \le \log_2 m$. Ta có $H(X) = 0$ chỉ khi $m = 1$, và $H(X) = \log_2 m$ chỉ khi cả $m$ giá trị có cùng xác suất.
2. Ta có $H(X, Y) = H(Y) + H(X \mid Y)$, và do đó
$$ H(X_1, \dots, X_n) = \sum_{i=1}^n H(X_i \mid X_1, \dots, X_{i-1}) . $$ {#eq:sunf-chain}
3. Ta có $H(X \mid Y) \le H(X)$, và đẳng thức xảy ra nếu $X$ và $Y$ độc lập.
4. Ta có $H(X \mid Y) \le H(X \mid g(Y))$ với mỗi hàm $g$ trên các giá trị của $Y$.
:::

Số hạng ứng với $i = 1$ trong @eq:sunf-chain không có điều kiện và có nghĩa là $H(X_1)$. Quy tắc 2 là *quy tắc dây chuyền*. Quy tắc 3 và 4 nói rằng, tính trung bình, biết thêm thông tin không làm tăng entropy.

::: proof
Ta dùng $\log_2 t \le \frac{t - 1}{\ln 2}$ với $t > 0$, trong đó đẳng thức chỉ xảy ra khi $t = 1$. Ở đây $\ln$ là lôgarit tự nhiên. Ta viết $p(x) = \mathbb{P}(X = x)$, $p(y) = \mathbb{P}(Y = y)$ và $p(x, y) = \mathbb{P}(X = x, Y = y)$. Mọi tổng đều chạy qua các giá trị có xác suất dương.

*Quy tắc 1.* Mọi số hạng của $H(X)$ ít nhất là 0, và một số hạng bằng 0 chỉ khi $p(x) = 1$. Với cận trên, ta có
$$ H(X) - \log_2 m = \sum_x p(x) \log_2 \frac{1}{m \, p(x)} \le \frac{1}{\ln 2} \sum_x \Big( \frac 1m - p(x) \Big) = 0 , $$
và đẳng thức chỉ xảy ra nếu $m \, p(x) = 1$ với mọi $x$.

*Quy tắc 2.* Ta có $p(x, y) = p(y) \, \mathbb{P}(X = x \mid Y = y)$. Lấy $\log_2$ của nghịch đảo hai vế, nhân với $p(x, y)$, rồi cộng trên mọi cặp. Phần thứ nhất cho $\sum_y p(y) \log_2 \frac{1}{p(y)} = H(Y)$, và phần thứ hai cho $H(X \mid Y)$. Công thức cho $n$ biến suy ra bằng quy nạp, với $X = X_n$ và $Y = (X_1, \dots, X_{n-1})$.

*Quy tắc 3.* Theo quy tắc 2, $H(X \mid Y) = \sum p(x, y) \log_2 \frac{p(y)}{p(x, y)}$, và ta có $H(X) = \sum p(x, y) \log_2 \frac{1}{p(x)}$. Vậy
$$ H(X \mid Y) - H(X) = \sum_{x, y} p(x, y) \log_2 \frac{p(x) \, p(y)}{p(x, y)} \le \frac{1}{\ln 2} \sum_{x, y} \big( p(x) \, p(y) - p(x, y) \big) \le 0 . $$
Tổng cuối chạy qua các cặp có $p(x, y) > 0$. Trên các cặp này, tổng của các tích $p(x) p(y)$ không quá 1, còn tổng của các số $p(x, y)$ bằng 1. Với $X$ và $Y$ độc lập, mọi lôgarit đều bằng 0.

*Quy tắc 4.* Gọi $z$ là một giá trị của $g(Y)$ có xác suất dương, và áp dụng quy tắc 3 trong phân phối có điều kiện khi biết $g(Y) = z$. Nếu $g(y) = z$ thì điều kiện $Y = y$ đã bao gồm điều kiện $g(Y) = z$. Vậy
$$ \sum_{y : \, g(y) = z} \mathbb{P}(Y = y \mid g(Y) = z) \, H(X \mid Y = y) \le H(X \mid g(Y) = z) . $$
Nhân với $\mathbb{P}(g(Y) = z)$ rồi cộng trên mọi $z$.
:::

::: example ex:sunf-entropy (Ba tập)
Cho $A$ là một thành viên ngẫu nhiên của họ gồm $\emptyset$, $\{1\}$, $\{1, 2\}$, mỗi thành viên có xác suất $\frac 13$. Khi đó $H(A) = \log_2 3 = 1.585$. Bây giờ ta hỏi về điểm 1 trước, rồi hỏi về điểm 2. Đặt $A_i = 1$ nếu $i \in A$, và $A_i = 0$ nếu không. Ta có $\mathbb{P}(A_1 = 1) = \frac 23$, nên $H(A_1) = h(\frac 23) = 0.918$. Nếu $A_1 = 0$ thì $A_2 = 0$ và không còn gì chưa biết. Nếu $A_1 = 1$ thì $A_2$ bằng 0 hoặc 1 với cùng xác suất, và entropy bằng 1. Vậy $H(A_2 \mid A_1) = \frac 13 \cdot 0 + \frac 23 \cdot 1 = 0.667$. Tổng là $1.585$, như quy tắc dây chuyền nói.
:::

::: pitfall pit:sunf-entropy-value (Một giá trị của điều kiện có thể làm tăng entropy)
Quy tắc 3 nói về trung bình trên mọi giá trị của $Y$. Với một giá trị riêng lẻ, nó có thể sai. Tung một đồng xu cân đối $Y$. Nếu được mặt ngửa, gọi $X$ là kết quả của một đồng xu cân đối thứ hai, bằng 0 hoặc 1. Nếu được mặt sấp, đặt $X = 0$. Khi đó $\mathbb{P}(X = 1) = \frac 14$ và $H(X) = h(\frac 14) = 0.811$. Nhưng $H(X \mid Y = \text{ngửa}) = 1$ lớn hơn. Trung bình là $H(X \mid Y) = \frac 12$.
:::

## Các họ và entropy

Một thành viên ngẫu nhiên có phân phối đều của một họ $\mathcal{F}$ có entropy $\log_2 \lvert \mathcal{F} \rvert$. Đó là cách entropy đếm.

::: proposition prop:sunf-entropy-count (Các tần số chặn kích thước)
Cho $\mathcal{F}$ là một họ khác rỗng gồm các tập con của $[n]$, và gọi $p_i$ là tỉ phần các thành viên của họ này chứa $i$. Khi đó $\log_2 \lvert \mathcal{F} \rvert \le h(p_1) + \dots + h(p_n)$.
:::

::: proof
Gọi $A$ là một thành viên ngẫu nhiên có phân phối đều của $\mathcal{F}$, và $A_i$ như trong @ex:sunf-entropy. Tập $A$ và danh sách $(A_1, \dots, A_n)$ xác định lẫn nhau. Theo các quy tắc 1, 2 và 3, ta có
$$ \log_2 \lvert \mathcal{F} \rvert = H(A_1, \dots, A_n) = \sum_{i=1}^n H(A_i \mid A_1, \dots, A_{i-1}) \le \sum_{i=1}^n H(A_i) = \sum_{i=1}^n h(p_i) . $$
:::

::: example ex:sunf-binomial-sum (Một tổng các hệ số nhị thức)
Cho $0 \le \alpha \le \frac 12$, và cho $\mathcal{F}$ là họ gồm mọi tập con của $[n]$ có không quá $\alpha n$ điểm. Do tính đối xứng, mọi $p_i$ đều bằng nhau. Tổng của chúng là kích thước trung bình của một thành viên, và số này không quá $\alpha n$. Vậy $p_i \le \alpha$, và $h(p_i) \le h(\alpha)$. Ta được
$$ \sum_{0 \le a \le \alpha n} \binom na \le 2^{h(\alpha) n} . $$
Với $\alpha = \frac 13$, ta có $h(\frac 13) = \log_2 3 - \frac 23 = 0.918\ldots$ Đây là cận của Bước 2 trong chứng minh của @prop:sunf-cube.
:::

::: check chk:sunf-entropy
1. Một con xúc xắc cân đối cho kết quả $X$. Cho $Y$ bằng 0 nếu $X$ chẵn và bằng 1 nếu $X$ lẻ. Tìm $H(X)$, $H(Y)$ và $H(X \mid Y)$.
2. Khi nào thì $H(X \mid Y) = 0$?
3. Cho $\mathcal{F}$ là một họ gồm các tập con của $[n]$ với $n \ge 1$ và $\lvert \mathcal{F} \rvert \ge 2^{n/2}$. Chứng minh rằng có một điểm nằm trong ít nhất 11 phần trăm các thành viên. (Ta có $h(0.11) < 0.5$.)
:::
