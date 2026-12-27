---
title: "Sai số nhỏ theo hàm mũ"
source: content/P5-information-theory/09-channel-coding/05-ccth-exponent.md
source_hash: "85536e58"
translator: agent
reviewed_by: ""
---

Bây giờ cố định một tốc độ $R < C$ và cho $n$ tăng. Các cận cho đến nay nói rằng sai số dần tới 0. Robert Gallager đã tìm ra một chứng minh ngắn rằng sai số dần tới 0 nhanh theo hàm mũ. Chứng minh này chặn xác suất của một hợp theo một cách linh hoạt hơn cận hợp.

Nếu các biến cố có các xác suất $a_1, a_2, \ldots$ thì xác suất của hợp của chúng không vượt quá $\min(1, \sum_i a_i)$. Với $0 < \rho \le 1$ ta có $\min(1, a) \le a^\rho$ với mọi $a \ge 0$. Vậy xác suất đó không vượt quá $(\sum_i a_i)^\rho$. Với $\rho = 1$, đây là cận hợp. Một $\rho$ nhỏ hơn thì tốt hơn khi tổng lớn hơn 1.

Với một phân phối $p$ trên $\mathcal{X}$ và $0 \le \rho \le 1$, đặt
$$ E_0(\rho, p) = - \log \sum_{y \in \mathcal{Y}} \Big( \sum_{x \in \mathcal{X}} p(x) \, W(y \mid x)^{\frac1{1 + \rho}} \Big)^{1 + \rho} . $$ {#eq:ccth-e0}
Ở đây $0^u = 0$ với $u > 0$. Nếu tổng bên trong bằng 0 với một $y$ nào đó thì chữ cái $y$ có $q(y) = 0$ và đóng góp 0.

::: theorem thm:ccth-gallager (Cận Gallager) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh rời rạc không nhớ, $p$ là một phân phối trên $\mathcal{X}$, và $n \ge 1$, $M \ge 2$. Với mỗi $\rho$ mà $0 \le \rho \le 1$, tồn tại một mã $(n, M)$ có sai số trung bình không vượt quá
$$ (M - 1)^\rho \, 2^{-n E_0(\rho, p)} . $$ {#eq:ccth-gallager}
:::

::: proof
Với $\rho = 0$, tổng trong @eq:ccth-e0 là $\sum_y q(y) = 1$. Vậy cận bằng 1, và mỗi mã đều thỏa mãn cận này. Cho $0 < \rho \le 1$ và đặt $s = \frac1{1 + \rho}$.

*Một mã.* Cho các từ $x^n(1), \ldots, x^n(M)$. Bộ giải mã lấy một thông điệp có $W^n(y^n \mid x^n(m))$ lớn nhất, và lấy thông điệp nhỏ nhất nếu có nhiều thông điệp như vậy. Giả sử thông điệp $m$ được gửi, và cho $y^n$ là một đầu ra với $W^n(y^n \mid x^n(m)) > 0$. Nếu bộ giải mã sai thì một $m' \ne m$ nào đó có $W^n(y^n \mid x^n(m')) \ge W^n(y^n \mid x^n(m))$. Khi đó
$$ \sum_{m' \ne m} \Big( \frac{W^n(y^n \mid x^n(m'))}{W^n(y^n \mid x^n(m))} \Big)^s \ge 1 , $$
và lũy thừa bậc $\rho$ của tổng cũng ít nhất là 1. Ta nhân với $W^n(y^n \mid x^n(m))$ và cộng theo các đầu ra. Vì $1 - s \rho = s$, ta được
$$ \lambda_m \le \sum_{y^n} W^n(y^n \mid x^n(m))^s \, \Big( \sum_{m' \ne m} W^n(y^n \mid x^n(m'))^s \Big)^\rho . $$ {#eq:ccth-lambda-rho}
Các đầu ra với $W^n(y^n \mid x^n(m)) = 0$ đóng góp 0 vào vế phải.

*Trung bình trên các mã.* Lấy ngẫu nhiên mọi chữ cái của mọi từ một cách độc lập với phân phối $p$. Cố định $y^n$ và từ $x^n(m)$. Hàm $u \mapsto u^\rho$ lõm trên $[0, \infty)$, nên theo @prop:jensen-finite, trung bình của lũy thừa bậc $\rho$ không vượt quá lũy thừa bậc $\rho$ của trung bình. Trung bình của mỗi số hạng trong $M - 1$ số hạng là $B(y^n) = \sum_{x^n} p(x^n) W^n(y^n \mid x^n)^s$. Sau đó ta lấy trung bình theo $x^n(m)$, và phép này cho thêm một thừa số $B(y^n)$. Vậy trung bình của $\lambda_m$ không vượt quá
$$ (M - 1)^\rho \sum_{y^n} B(y^n)^{1 + \rho} . $$ {#eq:ccth-gallager-block}
Mỗi thừa số của một từ thuộc về một chữ cái, nên $B(y^n) = \prod_i \sum_x p(x) W(y_i \mid x)^s$. Tổng theo $y^n$ của tích này là tích của $n$ tổng bằng nhau, mỗi tổng lấy theo một chữ cái. Mỗi tổng đó là $2^{-E_0(\rho, p)}$. Cách này chặn trung bình của $\lambda_m$ với mỗi $m$, nên cũng chặn trung bình của sai số trung bình. Ít nhất một mã không tệ hơn trung bình.
:::

Với $M = \lceil 2^{nR} \rceil$ ta có $M - 1 \le 2^{nR}$, và cận trở thành $2^{-n (E_0(\rho, p) - \rho R)}$. Ta có thể chọn $\rho$ và $p$. Hàm
$$ E_r(R) = \max_{0 \le \rho \le 1} \, \max_p \, \big( E_0(\rho, p) - \rho R \big) $$ {#eq:ccth-er}
là **số mũ của mã hóa ngẫu nhiên** (random coding exponent). Giá trị lớn nhất tồn tại, vì $E_0$ liên tục trên một tập đóng và bị chặn gồm các cặp $(\rho, p)$. Vậy với mỗi tốc độ $R > 0$ và mỗi $n$, tồn tại một mã với $\lceil 2^{nR} \rceil$ thông điệp và sai số trung bình không vượt quá $2^{-n E_r(R)}$.

::: proposition prop:ccth-exponent-positive (Số mũ dương khi tốc độ nhỏ hơn dung lượng) {lean="none: chưa có trong Mathlib"}
Với mỗi phân phối $p$ ta có $E_0(0, p) = 0$, và đạo hàm phải của $\rho \mapsto E_0(\rho, p)$ tại $\rho = 0$ là $I(p, W)$. Vậy $E_r(R) > 0$ với mỗi $R < C$.
:::

::: proof
Đặt $A_y(\rho) = \sum_x p(x) W(y \mid x)^{1/(1 + \rho)}$, trong đó ta chỉ giữ các số hạng với $p(x) W(y \mid x) > 0$, và chỉ giữ các chữ cái $y$ với $q(y) > 0$. Khi đó $A_y(0) = q(y)$ và $A_y'(0) = - \sum_x p(x) W(y \mid x) \ln W(y \mid x)$. Đặt $F(\rho) = \sum_y A_y(\rho)^{1 + \rho}$. Vậy $F(0) = 1$ và
$$ F'(0) = \sum_y q(y) \Big( \ln q(y) + \frac{A_y'(0)}{q(y)} \Big) = - \sum_{x, y} p(x) W(y \mid x) \ln \frac{W(y \mid x)}{q(y)} = - I(p, W) \ln 2 . $$
Vì $E_0 = - \log F$, đạo hàm của $E_0$ tại 0 là $- \frac{F'(0)}{F(0) \ln 2} = I(p, W)$. Với $R < C$, lấy một phân phối tốt nhất $p$. Khi đó hàm $E_0(\rho, p) - \rho R$ bằng 0 tại $\rho = 0$ và có đạo hàm $C - R > 0$ tại điểm đó. Vậy hàm này dương khi $\rho > 0$ nhỏ.
:::

Đây là chứng minh thứ ba của định lý mã hóa, kèm theo tốc độ hội tụ. Khi độ dài của mã tăng gấp đôi, cận được bình phương.

## Kênh đối xứng

Với nhiễu $p$ mà $0 < p < \frac12$ và các bit đầu vào cân đối, @eq:ccth-e0 trở thành
$$ E_0(\rho) = \rho - (1 + \rho) \log \big( p^{\frac1{1 + \rho}} + (1 - p)^{\frac1{1 + \rho}} \big) . $$ {#eq:ccth-e0-bsc}
Bit cân đối là phân phối tốt nhất với mỗi $\rho$. Đặt $s = \frac1{1 + \rho}$. Với mỗi phân phối đầu vào, hai tổng bên trong $A_0$ và $A_1$ trong @eq:ccth-e0 có tổng là $p^s + (1 - p)^s$. Hàm $u \mapsto u^{1 + \rho}$ lồi, nên $A_0^{1 + \rho} + A_1^{1 + \rho}$ nhỏ nhất khi $A_0 = A_1$, và bit cân đối cho trường hợp này. Vậy hàm $E(R)$ trong mệnh đề tiếp theo chính là $E_r(R)$.

::: proposition prop:ccth-bsc-exponent (Ý nghĩa của số mũ) {lean="none: chưa có trong Mathlib"}
Đặt $E(R) = \max_{0 \le \rho \le 1} (E_0(\rho) - \rho R)$ với @eq:ccth-e0-bsc, và đặt $\delta_1 = \frac{\sqrt p}{\sqrt p + \sqrt{1 - p}}$ và $R_1 = 1 - h(\delta_1)$.

1. Nếu $R_1 \le R \le 1 - h(p)$ thì $E(R) = d(\delta \,\Vert\, p)$, trong đó $p \le \delta \le \delta_1$ và $h(\delta) = 1 - R$.
2. Nếu $0 \le R \le R_1$ thì $E(R) = E_0(1) - R$.
:::

::: proof
Đặt $s = \frac1{1 + \rho}$, đặt $a = p^s + (1 - p)^s$ và $\delta(\rho) = \frac{p^s}a$. Khi $\rho$ đi từ 0 đến 1, số chênh $(\frac{p}{1 - p})^s$ tăng, nên $\delta(\rho)$ tăng từ $p$ đến $\delta_1 < \frac12$. Lấy đạo hàm của @eq:ccth-e0-bsc. Đạo hàm của $s$ là $-s^2$, nên
$$ E_0'(\rho) = 1 - \log a + s \big( \delta \log p + (1 - \delta) \log (1 - p) \big) = 1 - h(\delta) . $$
Bước cuối cùng dùng $\log \delta = s \log p - \log a$ và $\log (1 - \delta) = s \log (1 - p) - \log a$. Vậy $E_0'$ giảm từ $1 - h(p)$ đến $R_1$.

Nếu $R$ nằm giữa hai giá trị này thì giá trị lớn nhất đạt được tại điểm có $1 - h(\delta) = R$. Tại điểm đó, $\log a = h(\delta) + s \, (\delta \log p + (1 - \delta) \log (1 - p))$. Với $(1 + \rho) s = 1$ ta được
$$ E_0(\rho) - \rho R = \rho \, h(\delta) - (1 + \rho) \log a = - h(\delta) - \delta \log p - (1 - \delta) \log (1 - p) = d(\delta \,\Vert\, p) . $$
Nếu $R \le R_1$ thì $E_0(\rho) - \rho R$ là hàm không giảm trên $[0, 1]$, và giá trị lớn nhất đạt được tại $\rho = 1$.
:::

Phần 1 có một hình ảnh trực quan. Một đám mây bán kính $\delta n$ quanh một từ mã có khoảng $2^{n h(\delta)}$ từ, và $2^{nR}$ đám mây như vậy lấp đầy không gian khi $h(\delta) = 1 - R$. Theo phép đếm các kiểu trong Chương 4, $d(\delta \,\Vert\, p)$ là số mũ của xác suất để nhiễu lật $\delta n$ bit. Vậy với các tốc độ này, một mã ngẫu nhiên thất bại với tần suất gần bằng tần suất mà nhiễu ra khỏi đám mây, và không mã nào có thể hy vọng tốt hơn nhiều.

Tốc độ mà tại đó điểm đạt giá trị lớn nhất trong @eq:ccth-er rời khỏi $\rho = 1$ được gọi là *tốc độ tới hạn* (critical rate). Ở đây tốc độ đó là $R_1$. Khi tốc độ nhỏ hơn tốc độ tới hạn, số mũ là một đường thẳng. Ở vùng đó, một mã ngẫu nhiên thất bại vì không may có hai từ mã quá gần nhau.

::: example ex:ccth-exponent (Nhiễu 0.1)
Ở đây $C = 0.531$, $\delta_1 = \frac14$ và $R_1 = 1 - h(\frac14) = 0.189$. Số mũ tại tốc độ 0 là $E_0(1) = 0.322$.

| tốc độ $R$ | 0.1 | 0.25 | 0.4 | 0.5 |
| --- | --- | --- | --- | --- |
| $\rho$ tốt nhất | 1 | 0.693 | 0.245 | 0.051 |
| $E_r(R)$ | 0.222 | 0.0820 | 0.0151 | 0.00078 |

Tại $R = 0.4$ và $n = 1000$, cận $2^{-n E_r}$ là 0.000028, còn tổng @eq:ccth-bsc-sum là 0.000018. Tại $R = 0.5$, hai cận là 0.58 và 0.156. Gần dung lượng, số mũ nhỏ đến mức cận cũ hơn nói lên rất ít, và công thức với $\sqrt n$ là chỉ dẫn tốt hơn.
:::

@fig:ccth-exponent cho thấy đường cong.

::: figure fig:ccth-exponent {fig=p5-ccth-exponent width=1.0}
Số mũ của mã hóa ngẫu nhiên với nhiễu 0.1. Đường thẳng có hệ số góc $-1$ kết thúc tại tốc độ tới hạn 0.189. Từ đó đường biểu diễn cong đi và chạm trục hoành tại dung lượng 0.531.
:::

## Đây có phải là số mũ tốt nhất không?

Bây giờ gọi $E(R)$ là số mũ tốt nhất có thể, tức là giới hạn của $- \frac1n \log$ của sai số trung bình nhỏ nhất trong tất cả các mã $(n, \lceil 2^{nR} \rceil)$, nếu giới hạn này tồn tại. Chúng tôi phát biểu những gì đã biết.

- *Cận xếp cầu* (sphere packing bound) nói rằng $E(R)$ không vượt quá cận trên đúng của $E_0(\rho, p) - \rho R$ trên mọi $\rho \ge 0$ và mọi $p$. Giữa tốc độ tới hạn và dung lượng, $\rho$ tốt nhất không vượt quá 1, nên ở đó $E_r$ là số mũ thật [@polyanskiywu2025].
- Tại tốc độ 0, một mã ngẫu nhiên không phải là tốt nhất. Đối với kênh nhị phân đối xứng, số mũ tốt nhất khi $R \to 0$ là $- \frac14 \log (4 p (1 - p))$, theo một kết quả của Shannon, Gallager và Berlekamp [@shannongallagerberlekamp1967]. Với $p = 0.1$, số mũ này là 0.368, trong khi $E_r(0) = 0.322$.
- Đối với kênh nhị phân đối xứng với $0.046 \le p < \frac12$, Alexander Barg và Andrew McGregor chứng minh vào năm 2005 rằng $E_r$ cũng là số mũ thật trong một khoảng nào đó nằm ngay dưới tốc độ tới hạn [@bargmcgregor2005].

Đối với các tốc độ giữa 0 và khoảng này, số mũ tốt nhất của kênh này chưa được biết vào ngày 27 tháng 12 năm 2026. Với $p$ nhỏ hơn, điều đó đúng cho các tốc độ giữa 0 và tốc độ tới hạn. Yury Polyanskiy và Yihong Wu gọi giá trị tốt nhất với mỗi tốc độ là “có lẽ là câu hỏi mở nổi tiếng nhất trong toàn bộ lý thuyết mã hóa kênh” [@polyanskiywu2025].

::: check chk:ccth-exponent
1. Tính $E_0(1)$ cho kênh xóa với $\alpha = \frac12$ và các bit đầu vào cân đối.
2. Chứng minh của @thm:ccth-gallager cần $\rho \le 1$ ở bước nào?
3. Một mã cho nhiễu 0.1 và tốc độ 0.25 phải có sai số không vượt quá $10^{-6}$. Theo cận Gallager, độ dài $n$ nào là đủ?
4. Cận này nói gì về một kênh có $C = 0$?
:::
