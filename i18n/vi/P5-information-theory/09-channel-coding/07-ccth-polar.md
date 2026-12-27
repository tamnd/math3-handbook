---
title: "Một mã có thể xây dựng được"
source: content/P5-information-theory/09-channel-coding/07-ccth-polar.md
source_hash: "0c5e0fcb"
translator: agent
reviewed_by: ""
---

Năm 2009, Erdal Arıkan công bố các mã kèm theo chứng minh rằng chúng đạt tới dung lượng, với bộ mã hóa nhanh và bộ giải mã nhanh [@arikan2009]. Ta chứng minh điều này cho kênh xóa nhị phân, nơi mỗi bước là một phép tính ngắn. Kênh làm mất một bit với xác suất $\alpha$, và bên nhận nhìn thấy những bit nào bị mất.

## Một bước

Lấy hai lần dùng một kênh xóa làm mất mỗi bit với xác suất $z$. Đừng gửi trực tiếp hai bit $u_1, u_2$. Hãy gửi
$$ x_1 = u_1 + u_2 , \qquad x_2 = u_2 \qquad (\text{modulo } 2) . $$ {#eq:ccth-polar-step}
Bên nhận tìm $u_1$ trước, rồi tìm $u_2$.

- Để biết $u_1 = x_1 + x_2$, cả hai bit phải đến nơi. Vậy $u_1$ bị mất với xác suất $1 - (1 - z)^2 = 2z - z^2$. Xác suất này tệ hơn $z$.
- Giả sử đã biết $u_1$. Khi đó $u_2 = x_2 = x_1 + u_1$, nên chỉ cần một trong hai bit là đủ. Vậy $u_2$ bị mất với xác suất $z^2$. Xác suất này tốt hơn $z$.

Trung bình của hai xác suất là $\frac12 (2z - z^2 + z^2) = z$. Tính trung bình, ta không được lợi cũng không bị thiệt, nhưng hai kênh mới khác nhau, như @fig:ccth-polar-step cho thấy. Nếu ta lặp lại bước này, các số tách xa nhau cho đến khi gần như tất cả đều gần 0 hoặc gần 1. Đó là **sự phân cực kênh** (channel polarization). Khi đó ta gửi dữ liệu qua các kênh tốt và gửi bit cố định 0 qua các kênh xấu.

::: figure fig:ccth-polar-step {fig=p5-ccth-polar-step width=1.0 panels=2}
Hình bên trái: hai bit được kết hợp trước khi đi vào hai bản sao của kênh. Hình bên phải: hai kênh mới với $z = 0.5$. Bit thứ nhất bị mất với xác suất 0.75, và bit thứ hai bị mất với xác suất 0.25 nếu đã biết bit thứ nhất.
:::

## Toàn bộ phép biến đổi

Đặt $N = 2^n$. Phép biến đổi $T_n$ biến một từ $u$ gồm $N$ bit thành một từ $x$ gồm $N$ bit. Phép $T_0$ không thay đổi gì. Với $n \ge 1$, lập hai từ gồm $\frac N2$ bit,
$$ a_j = u_{2j - 1} + u_{2j} , \qquad b_j = u_{2j} , \qquad 1 \le j \le \tfrac N2 , $$ {#eq:ccth-polar-halves}
và đặt $T_n(u)$ là từ $T_{n-1}(a)$ rồi tiếp theo là từ $T_{n-1}(b)$. Ta có thể đi ngược từ $(a, b)$ về $u$, nên $T_n$ là một song ánh. Các số $Z_n(i)$ gắn với phép biến đổi này. Đặt $Z_0(1) = \alpha$ và
$$ Z_n(2j - 1) = 2z - z^2 , \qquad Z_n(2j) = z^2 , \qquad \text{với } z = Z_{n-1}(j) . $$ {#eq:ccth-polar-z}

::: lemma lem:ccth-polar-channels (Mỗi vị trí là một kênh xóa) {lean="none: chưa có trong Mathlib"}
Cho $U$ là một từ gồm $N = 2^n$ bit có phân phối đều, và gọi $Y$ là đầu ra khi $T_n(U)$ đi qua kênh xóa. Cố định tập $E$ các vị trí bị mất và một số $i$. Khi đó một trong hai trường hợp sau xảy ra, và $E$ cùng với $i$ quyết định đó là trường hợp nào.

- *Biết được.* Bit $U_i$ là một hàm của $Y$ và $U_1, \ldots, U_{i-1}$.
- *Bị mất.* Khi biết $Y$ và $U_1, \ldots, U_{i-1}$, bit $U_i$ là một bit cân đối.

Với một tập ngẫu nhiên $E$ do kênh tạo ra, trường hợp thứ hai có xác suất $Z_n(i)$.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, bit $U_1$ biết được nếu bit này đến nơi, và là bit cân đối nếu bị mất. Cho $n \ge 1$, và gọi $A, B$ là hai từ của @eq:ccth-polar-halves ứng với $U$. Hai từ này độc lập và có phân phối đều. Nửa thứ nhất $Y'$ của đầu ra đến từ $T_{n-1}(A)$ và nửa thứ hai $Y''$ đến từ $T_{n-1}(B)$. Vậy $(A, Y')$ và $(B, Y'')$ độc lập. Biết $U_1, \ldots, U_{2j - 2}$ cũng chính là biết $A_1, \ldots, A_{j-1}$ và $B_1, \ldots, B_{j-1}$. Gọi các bit này, cùng với $Y$, là quá khứ. Theo giả thiết quy nạp, $A_j$ biết được hoặc bị mất, $B_j$ cũng vậy, và khi biết quá khứ thì hai bit này độc lập.

*Vị trí $2j - 1$.* Ở đây $U_{2j - 1} = A_j + B_j$. Nếu cả hai bit biết được thì $U_{2j - 1}$ biết được. Nếu ít nhất một trong hai bit bị mất thì tổng của một bit cân đối và một bit độc lập là bit cân đối, nên $U_{2j - 1}$ bị mất. Việc mất bit ở nửa này độc lập với việc mất bit ở nửa kia, nên trường hợp này có xác suất $1 - (1 - z)^2$ với $z = Z_{n-1}(j)$.

*Vị trí $2j$.* Ở đây $U_{2j} = B_j$, và bây giờ $A_j + B_j$ thuộc về quá khứ. Nếu $B_j$ hoặc $A_j$ biết được thì $U_{2j}$ biết được. Nếu cả hai bị mất thì cặp $(A_j, B_j)$ có phân phối đều trên bốn giá trị. Khi biết tổng của cặp, $B_j$ vẫn là bit cân đối. Trường hợp này có xác suất $z^2$.
:::

## Mã

Chọn một tập $S$ gồm $K$ vị trí. Toàn bộ $K$ bit của thông điệp đi vào các vị trí trong $S$. Mọi vị trí khác nhận bit 0, và bên nhận biết điều này. Phép biến đổi cho từ mã có độ dài $N$.

Bộ giải mã tìm $u_1, u_2, \ldots, u_N$ theo thứ tự này. Với $i$ nằm ngoài $S$, bộ giải mã lấy $u_i = 0$. Với $i$ trong $S$, bộ giải mã tính $u_i$ nếu vị trí này biết được; trong trường hợp ngược lại, bộ giải mã dừng và trả lời “tôi không quyết định được”.

::: proposition prop:ccth-polar-code (Sai số của mã) {lean="none: chưa có trong Mathlib"}
Mã với tập $S$ có $2^K$ thông điệp, và sai số lớn nhất của mã không vượt quá $\sum_{i \in S} Z_n(i)$. Bộ mã hóa cần $\frac n2 N$ phép cộng các bit, và bộ giải mã cần không quá $\frac32 n N$ bước có kích thước cố định.
:::

::: proof
*Sai số.* Quy tắc cho một vị trí biết được là một hàm cho bit đúng với mỗi từ $u$, nên cũng cho bit đúng với các từ có mọi bit ở ngoài $S$ bằng 0. Vậy bộ giải mã tìm được cả từ nếu mọi vị trí trong $S$ đều biết được. Một vị trí có biết được hay không chỉ phụ thuộc vào các vị trí bị mất, không phụ thuộc vào thông điệp. Theo cận hợp, mỗi thông điệp có sai số không vượt quá $\sum_{i \in S} Z_n(i)$.

*Bộ mã hóa.* Gọi $c_n$ là số phép cộng. Bước @eq:ccth-polar-halves cần $\frac N2$ phép cộng, nên $c_n = 2 c_{n-1} + \frac N2$ và $c_0 = 0$. Nghiệm là $c_n = \frac n2 N$.

*Bộ giải mã.* Bộ giải mã chạy hai bộ giải mã có độ dài bằng một nửa, một cho $a$ và một cho $b$. Với mỗi $j$, hai bộ này báo $a_j$ và $b_j$, mỗi kết quả là một bit hoặc là “bị mất”. Bộ giải mã tính $u_{2j - 1}$, rồi tính $u_{2j}$, và báo cho hai bộ giải mã nhỏ các giá trị thật $a_j = u_{2j - 1} + u_{2j}$ và $b_j = u_{2j}$. Đó là 3 bước cho mỗi $j$. Vậy số bước $d_n$ thỏa mãn $d_n = 2 d_{n-1} + \frac32 N$ và $d_0 = 0$, từ đó $d_n = \frac32 n N$.
:::

::: example ex:ccth-polar-eight (Tám kênh)
Cho $\alpha = \frac12$. Một bước cho 0.75 và 0.25. Hai bước cho 0.9375, 0.5625, 0.4375 và 0.0625. Ba bước cho

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $Z_3(i)$ | 0.9961 | 0.8789 | 0.8086 | 0.3164 | 0.6836 | 0.1914 | 0.1211 | 0.0039 |

Bốn vị trí tốt nhất là 8, 7, 6 và 4. Với các vị trí này, mã gửi 4 bit trong 8 lần dùng kênh, và sai số của mã không vượt quá 0.633. Đây là một mã kém. Với $N = 1024$, bức tranh tốt hơn: 309 vị trí tốt nhất có tổng 0.00092. Vậy 309 bit đi qua kênh với sai số nhỏ hơn 0.001. Bộ mã hóa cần 5120 phép cộng, và bộ giải mã cần không quá 15360 bước.
:::

@fig:ccth-polar cho thấy các số di chuyển về phía 0 và 1 như thế nào.

::: figure fig:ccth-polar {fig=p5-ccth-polar width=1.0 panels=3}
Các số $Z_n(i)$ với $\alpha = \frac12$, xếp theo độ lớn, với $n = 4$, $n = 8$ và $n = 12$. Trục hoành là tỉ lệ các vị trí. Phần giữa, nằm giữa 0 và 1, trở nên hẹp hơn. Đường nét đứt ở tỉ lệ $1 - \alpha$.
:::

## Chứng minh rằng mã đạt tới dung lượng

::: theorem thm:ccth-polar-bec (Mã phân cực cho kênh xóa) {lean="none: chưa có trong Mathlib"}
Cho $0 < \alpha < 1$ và $0 \le R < 1 - \alpha$. Với mỗi $n \ge 1$, cho $S_n$ là một tập gồm $\lceil RN \rceil$ vị trí có các số $Z_n(i)$ nhỏ nhất, trong đó $N = 2^n$. Khi đó $\sum_{i \in S_n} Z_n(i) \to 0$ khi $n \to \infty$. Vậy các mã này có độ dài $N$, có tốc độ ít nhất là $R$, và có các sai số lớn nhất dần tới 0.
:::

Với $\alpha = 0$, mọi số đều bằng 0, và với $\alpha = 1$, dung lượng bằng 0.

::: proof
Chọn ngẫu nhiên một vị trí $i$, với cùng xác suất cho mỗi vị trí trong $N$ vị trí, và gọi $Z_n$ là số của vị trí này. Theo @eq:ccth-polar-z, ta cũng có thể nhận được $Z_n$ như sau: bắt đầu với $Z_0 = \alpha$ và tung một đồng xu cân đối $n$ lần. Mỗi lần tung biến $z$ thành $2z - z^2$ hoặc thành $z^2$. Vậy một phát biểu về tỉ lệ các vị trí là một phát biểu về một xác suất.

*Bước 1: trung bình giữ nguyên.* Trung bình của $2z - z^2$ và $z^2$ là $z$. Vậy $\mathbb{E}(Z_n) = \alpha$ với mỗi $n$.

*Bước 2: phần giữa mất dần.* Đặt $f(z) = \sqrt{z (1 - z)}$. Hàm này lớn ở giữa và bằng 0 ở hai đầu. Ta có
$$ f(z^2) = f(z) \sqrt{z + z^2} , \qquad f(2z - z^2) = f(z) \sqrt{(1 - z) + (1 - z)^2} . $$ {#eq:ccth-polar-f}
Đặt $g(u) = \sqrt{u + u^2}$. Với $u > 0$, đạo hàm cấp hai của hàm này là $- \frac1{4 g(u)^3} < 0$, nên $g$ lõm trên $[0, 1]$. Do đó $\frac12 (g(z) + g(1 - z)) \le g(\frac12) = \frac{\sqrt3}2$. Vậy tính trung bình, một lần tung đồng xu nhân $f$ với một số không vượt quá $\frac{\sqrt3}2$, và với $f(\alpha) \le \frac12$ ta có
$$ \mathbb{E} f(Z_n) \le \tfrac12 \Big( \frac{\sqrt3}2 \Big)^n . $$ {#eq:ccth-polar-mean}

*Bước 3: hầu hết các số ở gần hai đầu.* Cho $n \ge 11$, đặt $m = \lfloor \frac n{11} \rfloor$ và $n_0 = n - m$. Khi đó $n_0 \ge 10 m$ và $n_0 \ge 10$. Theo @thm:markov-inequality,
$$ \mathbb{P}\big( f(Z_{n_0}) \ge 0.9^{n_0} \big) \le \tfrac12 \Big( \frac{\sqrt3}{1.8} \Big)^{n_0} \le \tfrac12 \cdot 0.9623^{n_0} . $$
Trong trường hợp ngược lại, $Z_{n_0} (1 - Z_{n_0}) < 0.81^{n_0}$. Một trong hai thừa số ít nhất là $\frac12$, nên thừa số kia nhỏ hơn $\eta = 2 \cdot 0.81^{n_0}$. Vậy $Z_{n_0}$ thuộc *nhóm dưới*, tức là nhỏ hơn $\eta$, hoặc thuộc *nhóm trên*, tức là lớn hơn $1 - \eta$. Ở đây $\eta < 0.25$. Theo bước 1, $\alpha \ge (1 - \eta) \, \mathbb{P}(\text{nhóm trên})$. Vì vậy
$$ \mathbb{P}(\text{nhóm dưới}) \ge 1 - \frac\alpha{1 - \eta} - \tfrac12 \cdot 0.9623^{n_0} , $$ {#eq:ccth-polar-lower}
và vế phải dần tới $1 - \alpha$.

*Bước 4: $m$ bước cuối cùng.* Giả sử $Z_{n_0}$ thuộc nhóm dưới. Đặt $L = - \log Z$. Một bước đến $z^2$ nhân đôi $L$. Một bước đến $2z - z^2 \le 2z$ làm giảm $L$ không quá 1. Gọi $L_0$ là giá trị sau $n_0$ bước. Sau các bước tiếp theo với $\ell$ lần giảm và $d$ lần nhân đôi, ta có $L \ge (L_0 - \ell) \, 2^d$. Điều này suy ra bằng quy nạp: trường hợp một lần nhân đôi là rõ ràng, và đối với một lần giảm, $(L_0 - \ell) 2^d - 1 \ge (L_0 - \ell - 1) 2^d$. Vậy trường hợp xấu nhất là mọi lần giảm đến trước. Bây giờ
$$ L_0 > - \log \eta = n_0 \log \tfrac1{0.81} - 1 \ge 10 m \cdot 0.304 - 1 = 3.04 m - 1 . $$
Vậy sau $m$ bước với $d$ lần nhân đôi, $L \ge (L_0 - m) \, 2^d \ge (2.04 m - 1) \, 2^d \ge m \, 2^d$, vì $m \ge 1$.

Số $d$ đếm các mặt ngửa trong $m$ lần tung độc lập với $Z_{n_0}$. Theo @thm:hoeffding, $\mathbb{P}(d < \frac m3) \le e^{-2 m / 36} = e^{-m/18}$. Vậy
$$ \mathbb{P}\big( Z_n \le 2^{-m \, 2^{m/3}} \big) \ge \mathbb{P}(\text{nhóm dưới}) - e^{-m/18} . $$ {#eq:ccth-polar-good}

*Kết thúc.* Vế phải của @eq:ccth-polar-good dần tới $1 - \alpha > R$. Vậy khi $n$ lớn, ít nhất $\lceil RN \rceil$ vị trí có $Z_n(i) \le 2^{-m \, 2^{m/3}}$, và các vị trí trong $S_n$ cũng có tính chất này. Từ $n \le 11 m + 10$ ta được
$$ \sum_{i \in S_n} Z_n(i) \le N \cdot 2^{-m \, 2^{m/3}} \le 2^{11 m + 10 - m \, 2^{m/3}} \to 0 . $$
Phần còn lại là @prop:ccth-polar-code.
:::

Chứng minh dùng các hằng số rộng rãi. Với $n = 121$, số hạng $e^{-m/18}$ vẫn là 0.54, nên cận không nói gì về các độ dài được dùng trong thực tế. Thay vào đó, các số chính xác thì dễ tính, và chúng tốt hơn nhiều.

::: example ex:ccth-polar-speed (Nhanh đến mức nào?)
Cho $\alpha = \frac12$ và cho phép tổng $\sum Z \le 0.001$. Bảng cho thấy tỉ lệ lớn nhất của các vị trí, và đó là tốc độ.

| $n$ | 10 | 12 | 14 | 16 | 18 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| $N$ | 1024 | 4096 | 16384 | 65536 | 262144 | 1048576 |
| tốc độ | 0.302 | 0.352 | 0.390 | 0.420 | 0.442 | 0.458 |

Dung lượng là 0.5. Tại $N = 1024$, cận của @thm:ccth-one-shot bảo đảm một mã với 461 bit, tức là tốc độ 0.450, cho cùng sai số. Vậy bộ giải mã đơn giản có cái giá của nó: các mã này cần độ dài lớn hơn so với các mã tốt nhất. @exr:ccth-polar-gap chứng minh một giới hạn cho tốc độ hội tụ này.
:::

## Những điều khác đã biết

Chúng tôi phát biểu một vài kết quả mà không chứng minh. Arıkan chứng minh sự phân cực cho mỗi kênh rời rạc không nhớ có hai chữ cái đầu vào. Sau đây ta chỉ xét các kênh đối xứng trong số đó. Đối với các kênh này, các mã với bộ giải mã đơn giản có sai số khối dần tới 0 với mỗi tốc độ nhỏ hơn dung lượng [@arikan2009]. Arıkan và Emre Telatar chỉ ra rằng với mỗi $\beta < \frac12$ và mỗi tốc độ như vậy, sai số không vượt quá $2^{-N^\beta}$ khi $N$ lớn [@arikantelatar2009]. Năm 2023, Emmanuel Abbe và Colin Sandon chứng minh rằng các mã Reed-Muller, một họ mã cũ với một ma trận tương tự, cũng đạt tới dung lượng của các kênh này [@abbesandon2023]. Các mã phân cực đang được sử dụng: tiêu chuẩn của thế hệ điện thoại di động thứ năm dùng chúng cho các thông điệp điều khiển [@etsi2018]. P19 (Lý thuyết mã hiện đại) tiếp tục từ đây.

::: check chk:ccth-polar
1. Tính từ $T_2(u)$ với $u = (u_1, u_2, u_3, u_4)$.
2. Với $z$ nào thì $2z - z^2 = z$? Điều này nói gì về các số không di chuyển?
3. Vì sao bộ giải mã phải tìm $u_1$ trước $u_2$?
4. Trong bước 4, bắt đầu với $L_0 = 10$. So sánh một lần giảm rồi hai lần nhân đôi với hai lần nhân đôi rồi một lần giảm.
:::
