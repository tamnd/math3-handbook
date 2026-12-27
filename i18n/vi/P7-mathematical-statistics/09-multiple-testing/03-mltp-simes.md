---
title: "Bất đẳng thức Simes và quy tắc Hochberg"
source: content/P7-mathematical-statistics/09-multiple-testing/03-mltp-simes.md
source_hash: "1e5959cd"
translator: agent
reviewed_by: ""
---

Nếu mọi giá trị p của một họ giả thuyết đều khá nhỏ thì đây là bằng chứng chống lại cả họ, ngay cả khi giá trị nhỏ nhất không quá nhỏ. John Simes đã dùng ý này để xây dựng một kiểm định cho tất cả các giả thuyết cùng lúc [@simes1986].

## Kiểm định Simes

Sắp xếp các giá trị p: $p_{(1)} \le \cdots \le p_{(m)}$. Kiểm định Simes bác bỏ giả thuyết nói rằng mọi $H_i$ đều đúng nếu $p_{(k)} \le \frac{k \alpha}{m}$ với ít nhất một $k$. Trường hợp $k = 1$ là kiểm định Bonferroni, nên mỗi khi Bonferroni bác bỏ thì Simes cũng bác bỏ, và đôi khi Simes bác bỏ cả khi Bonferroni không bác bỏ (@fig:mltp-simes). Theo **bất đẳng thức Simes**, mức của kiểm định này vẫn là $\alpha$ khi các giá trị p độc lập.

::: theorem thm:mltp-simes (Simes) {lean="none: không có trong Mathlib"}
Cho $0 \le \alpha \le 1$, và cho $p_1, \ldots, p_m$ độc lập. Nếu các biến này có phân phối đều trên $[0, 1]$ thì
$$ P \Big( p_{(k)} \le \frac{k \alpha}{m} \ \text{ với một } k \le m \Big) = \alpha . $$ {#eq:mltp-simes}
Nếu mỗi $p_i$ chỉ thỏa mãn $P(p_i \le t) \le t$ với mọi $t \in [0, 1]$ thì xác suất này không vượt quá $\alpha$.
:::

::: proof
*Các giá trị p có phân phối đều.* Ta chứng minh bằng quy nạp theo $m$, cho mọi $\alpha$ cùng lúc. Với $m = 1$, khẳng định là $P(p_1 \le \alpha) = \alpha$, còn với $\alpha = 0$ thì cả hai vế bằng $0$. Cho $m \ge 2$ và $\alpha > 0$.

Giá trị lớn nhất không vượt quá $\alpha$ với xác suất $\alpha^m$, và khi đó biến cố xảy ra với $k = m$. Bây giờ giả sử giá trị lớn nhất là $u > \alpha$. Do tính đối xứng, ta có thể giả sử giá trị này là $p_m$, rồi nhân với $m$ ở cuối. Khi biết $p_m = u$, mọi giá trị khác đều nhỏ hơn $u$ với xác suất $u^{m - 1}$, và khi đó chúng độc lập và có phân phối đều trên $(0, u)$. Chỉ số $k = m$ không được tính, vì $u > \alpha$. Vậy biến cố nói rằng với một $k \le m - 1$ nào đó
$$ \frac{p_{(k)}}{u} \le \frac{k \alpha'}{m - 1} , \qquad \alpha' = \frac{(m - 1) \, \alpha}{m u} < 1 . $$
Các biến $\frac{p_i}{u}$, $i < m$, độc lập và có phân phối đều trên $(0, 1)$. Vậy khẳng định cho $m - 1$ cho ta xác suất $\alpha'$. Kết hợp lại, ta được
$$ \begin{aligned} \alpha^m + m \int_\alpha^1 u^{m - 1} \, \frac{(m - 1) \, \alpha}{m u} \, du &= \alpha^m + \alpha \int_\alpha^1 (m - 1) \, u^{m - 2} \, du \\ &= \alpha^m + \alpha \, (1 - \alpha^{m - 1}) = \alpha . \end{aligned} $$

*Trường hợp tổng quát.* Gọi $F_i$ là hàm phân phối của $p_i$, và cho $U_1, \ldots, U_m$ độc lập và có phân phối đều trên $(0, 1)$. Theo @prop:pspace-quantile-sample, các biến $F_i^{-1}(U_i)$ có cùng phân phối đồng thời với các $p_i$. Từ $F_i(t) \le t$ với $t \in [0, 1]$, ta được $F_i^{-1}(u) \ge u$. Vậy ta có thể giả sử $p_i \ge U_i$ với mọi $i$. Khi đó $p_{(k)} \ge U_{(k)}$ với mọi $k$, và biến cố đối với các $p_i$ là tập con của biến cố đối với các $U_i$, mà biến cố sau có xác suất $\alpha$.
:::

::: figure fig:mltp-simes {fig=p7-mltp-simes width=0.6}
Kiểm định Simes cho hai giá trị p với $\alpha = 0.4$. Kiểm định Bonferroni bác bỏ trong miền nhạt, nơi giá trị nhỏ hơn trong hai giá trị không vượt quá $0.2$. Kiểm định Simes có thêm hình vuông đậm, nơi cả hai giá trị không vượt quá $0.4$. Các con số là diện tích: $0.36$ cho miền nhạt và $0.04$ cho hình vuông đậm. Đường chéo đứt nét là đường thẳng $p_1 = p_2$.
:::

## Các quy tắc bắt đầu từ giá trị p lớn nhất

::: definition def:mltp-step-up (Thủ tục bước lên)
Cho $0 \le c_1 \le \cdots \le c_m$ là các giá trị tới hạn. **Thủ tục bước lên** với các giá trị này tìm $k$ lớn nhất sao cho $p_{(k)} \le c_k$ và bác bỏ các giả thuyết ứng với $k$ giá trị p nhỏ nhất. Nếu không có $k$ nào như vậy, thủ tục không bác bỏ giả thuyết nào.
:::

Thủ tục Holm bắt đầu từ giá trị p nhỏ nhất và dừng ở lần đầu tiên điều kiện không được thỏa mãn; một thủ tục bước lên bắt đầu từ giá trị p lớn nhất. Các giá trị p bằng nhau không gây khó khăn: nếu $R \ge 1$ là $k$ lớn nhất thì các giả thuyết bị bác bỏ chính là các giả thuyết có
$$ p_i \le c_R . $$ {#eq:mltp-cut}
Thật vậy, nếu $k > R$ và $p_{(k)} \le c_R$ thì $p_{(k)} \le c_k$, và $R$ không phải là chỉ số lớn nhất.

**Thủ tục Hochberg** là thủ tục bước lên với các giá trị tới hạn của Holm, $c_k = \frac{\alpha}{m - k + 1}$ [@hochberg1988]. Thủ tục này cần bất đẳng thức Simes cho các giá trị p đúng. Gọi $p^0_{(1)} \le \cdots \le p^0_{(m_0)}$ là các giá trị p đúng đã sắp xếp. Điều kiện là, với mỗi $P \in \mathcal{P}$ có $m_0 \ge 1$,
$$ P \Big( p^0_{(j)} \le \frac{j \alpha}{m_0} \ \text{ với một } j \le m_0 \Big) \le \alpha . $$ {#eq:mltp-simes-true}
Theo @thm:mltp-simes, điều kiện này đúng nếu các giá trị p đúng đều hợp lệ và độc lập với nhau.

::: proposition prop:mltp-hochberg (Quy tắc Hochberg) {lean="none: không có trong Mathlib"}
Giả sử các giá trị p đúng thỏa mãn @eq:mltp-simes-true. Khi đó thủ tục Hochberg kiểm soát tỉ lệ sai lầm theo họ ở mức $\alpha$. Thủ tục này bác bỏ mọi giả thuyết mà thủ tục Holm bác bỏ.
:::

::: proof
Giả sử thủ tục bác bỏ ít nhất một giả thuyết đúng. Gọi $k$ là số giả thuyết bị bác bỏ, đặt $c = p_{(k)}$, và gọi $j \ge 1$ là số giá trị p đúng không vượt quá $c$. Trong các giả thuyết đúng, $m_0 - j$ giả thuyết còn lại thuộc $m - k$ giả thuyết không bị bác bỏ, nên $m_0 - j \le m - k$. Vậy
$$ p^0_{(j)} \le c \le \frac{\alpha}{m - k + 1} \le \frac{\alpha}{m_0 - j + 1} \le \frac{j \alpha}{m_0} . $$
Bất đẳng thức cuối đúng vì $j (m_0 - j + 1) - m_0 = (j - 1)(m_0 - j) \ge 0$. Vậy biến cố của @eq:mltp-simes-true xảy ra, và xác suất của biến cố này không vượt quá $\alpha$.

Nếu thủ tục Holm bác bỏ $j$ giả thuyết thì $p_{(j)} \le \frac{\alpha}{m - j + 1}$. Vậy chỉ số lớn nhất của thủ tục bước lên ít nhất bằng $j$.
:::

Trong @ex:mltp-closure, quy tắc Hochberg xét $0.04 \le 0.05$ trước tiên và bác bỏ cả ba giả thuyết. Với mười lăm giá trị p của @eq:mltp-fifteen, cả hai quy tắc giữ lại ba kết quả. Nhưng quy tắc Holm hợp lệ dưới mọi kiểu phụ thuộc (@prop:hyt-holm), còn quy tắc Hochberg thì không.

## Kiểu phụ thuộc xấu nhất

Kiểm định Simes có thể sai đến mức nào nếu các giá trị p phụ thuộc lẫn nhau? Đặt $s_m = 1 + \frac12 + \cdots + \frac1m$.

::: proposition prop:mltp-simes-worst (Kiểm định Simes dưới sự phụ thuộc bất kỳ) {lean="none: không có trong Mathlib"}
1. Cho $0 \le \alpha \le 1$, và cho $p_1, \ldots, p_m$ là các biến ngẫu nhiên trên cùng một không gian thỏa mãn $P(p_i \le t) \le t$ với mọi $t \in [0, 1]$. Khi đó $P(p_{(k)} \le \frac{k \alpha}{m} \text{ với một } k) \le \alpha s_m$.
2. Nếu $\alpha s_m \le 1$ thì tồn tại một phân phối đồng thời của $m$ biến có phân phối đều sao cho dấu bằng xảy ra.
:::

::: proof
Với $\alpha = 0$, cả hai vế bằng $0$. Cho $\alpha > 0$.

*Phần 1.* Chia $[0, \alpha]$ thành $m$ ô có độ dài $\frac{\alpha}{m}$, và gán cho ô thứ $k$ trọng số $\frac1k$:
$$ g(p) = \frac1k \ \text{ với } \frac{(k - 1) \alpha}{m} < p \le \frac{k \alpha}{m} , \qquad g(p) = 0 \ \text{ với } p > \alpha , $$ {#eq:mltp-weight}
và $g(0) = 1$. Vì $\frac1k = \sum_{j = k}^{m - 1} \frac{1}{j (j + 1)} + \frac1m$, ta có
$$ g(p) = \sum_{j = 1}^{m - 1} \frac{1}{j (j + 1)} \, \mathbf{1} \Big\{ p \le \frac{j \alpha}{m} \Big\} + \frac1m \, \mathbf{1} \{p \le \alpha\} . $$
Mọi hệ số đều dương, nên
$$ E \, g(p_i) \le \sum_{j = 1}^{m - 1} \frac{\alpha}{m (j + 1)} + \frac{\alpha}{m} = \frac{\alpha s_m}{m} . $$ {#eq:mltp-weight-mean}
Nếu $p_{(k)} \le \frac{k \alpha}{m}$ thì ít nhất $k$ giá trị p có $g(p_i) \ge \frac1k$, và $\sum_i g(p_i) \ge 1$. Vậy xác suất không vượt quá $E \sum_i g(p_i) \le \alpha s_m$.

*Phần 2.* Với $m = 1$, lấy một biến có phân phối đều. Cho $m \ge 2$, khi đó $\alpha < 1$. Chọn một số ngẫu nhiên $K$ với $P(K = k) = \frac{\alpha}{k}$ khi $1 \le k \le m$ và $P(K = 0) = 1 - \alpha s_m$. Khi biết $K = k$, chọn $k$ trong $m$ chỉ số, mỗi tập $k$ chỉ số có cùng xác suất. Gán cho các chỉ số này các giá trị độc lập có phân phối đều trong $\big( \frac{(k - 1) \alpha}{m}, \frac{k \alpha}{m} \big]$, và gán cho các chỉ số còn lại các giá trị độc lập có phân phối đều trong $(\alpha, 1)$. Khi $K = k \ge 1$, có đúng $k$ giá trị không vượt quá $\frac{k \alpha}{m}$, nên biến cố xảy ra. Khi $K = 0$, biến cố không xảy ra. Vậy biến cố có xác suất $\alpha s_m$.

Mỗi $p_i$ có phân phối đều: biến này thuộc ô thứ $k$ với xác suất $\frac{\alpha}{k} \cdot \frac{k}{m} = \frac{\alpha}{m}$, bằng độ dài của ô. Vậy nó thuộc $(\alpha, 1)$ với xác suất $1 - \alpha$. Trong mỗi khoảng này, phân phối của nó là phân phối đều.
:::

Năm 1988, Hommel chứng minh rằng cận này có thể đạt được [@hommel1988]. Với $m = 15$, ta có $s_{15} = 3.3182$. Với $\alpha = 0.05$, xác suất có thể lớn tới $0.166$. Tổng $s_m$ chỉ tăng cỡ $\ln m$.

::: check chk:mltp-simes
1. Tính diện tích của miền trong @fig:mltp-simes với $\alpha$ tổng quát và so sánh với @thm:mltp-simes.
2. Các kiểm định Bonferroni và Simes với $\alpha = 0.05$ có bác bỏ khi các giá trị p là $0.012$, $0.02$, $0.024$, $0.3$, $0.5$, $0.9$ không?
3. Hai giá trị p luôn bằng nhau, và mỗi giá trị có phân phối đều. Xác suất của biến cố Simes là bao nhiêu?
:::
