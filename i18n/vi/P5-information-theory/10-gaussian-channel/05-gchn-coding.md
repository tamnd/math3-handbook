---
title: "Định lý mã hóa với giới hạn công suất"
source: content/P5-information-theory/10-gaussian-channel/05-gchn-coding.md
source_hash: "57405810"
translator: agent
reviewed_by: ""
---

Vì sao $C$ lại là ranh giới? Một bức tranh về các hình cầu cho câu trả lời đầu tiên. Gửi một từ $x^n$. Nhiễu có trung bình bình phương gần $N$, nên đầu ra nằm gần một mặt cầu bán kính $\sqrt{nN}$ quanh $x^n$. Các từ có công suất $P$, nên mọi đầu ra nằm trong hoặc gần một hình cầu bán kính $\sqrt{n(P + N)}$. Để bên nhận không nhầm lẫn các từ, các hình cầu nhỏ phải hầu như không chồng lên nhau. Một hình cầu trong $\mathbb{R}^n$ với bán kính $r$ có thể tích $c_n r^n$. Vậy số hình cầu nhỏ vào khoảng
$$ \Big( \frac{\sqrt{n (P + N)}}{\sqrt{nN}} \Big)^n = \Big( 1 + \frac PN \Big)^{n/2} = 2^{nC} . $$ {#eq:gchn-spheres}

@fig:gchn-spheres vẽ điều này với $n = 2$. Bức tranh không phải là một chứng minh. Bức tranh gợi ý rằng không thể đặt vừa nhiều hơn $2^{nC}$ từ, nhưng không cho thấy rằng có thể tìm được nhiều từ đến thế. Bây giờ ta chứng minh điều đó.

::: figure fig:gchn-spheres {fig=p5-gchn-spheres width=0.7}
Ý tưởng của phép đếm với $n = 2$. Đĩa lớn chứa các đầu ra, các đĩa nhỏ là những đầu ra dễ xảy ra của từng từ. Tỉ số của các diện tích giới hạn số đĩa nhỏ. Khi số chiều lớn, phần lớn nhiễu nằm gần biên hình cầu của nhiễu.
:::

::: theorem thm:gchn-coding (Định lý mã hóa cho kênh Gauss) {lean="none: chưa có trong Mathlib"}
Cho $N > 0$, $P > 0$ và $0 \le R < C = \frac12 \log(1 + \frac PN)$. Với mỗi $n \ge 1$, tồn tại một mã $(n, M_n)$ với $M_n \ge 2^{nR}$, trong đó mỗi từ thỏa mãn ràng buộc công suất $P$, sao cho các sai số lớn nhất của các mã này dần tới 0 khi $n \to \infty$.
:::

Kế hoạch gồm bốn ý. Ta thay đầu vào chuẩn bằng một tập mức hữu hạn, vì khi đó các bảng mã tạo thành một tập hữu hạn. Định lý giới hạn trung tâm cho ta những mức hầu như không làm mất gì. Sau đó, từ cận cho một lần dùng trong Chương 9, ta được một mã ngẫu nhiên. Cuối cùng, ta loại bỏ các từ xấu và các từ có công suất quá lớn.

## Các mức từ các dấu cân đối

Cho $B_1, B_2, \ldots$ là các dấu cân đối độc lập, có các giá trị $1$ và $-1$. Với $0 < \delta < P$, đặt
$$ X_k = \sqrt{P - \delta} \cdot \frac{B_1 + \cdots + B_k}{\sqrt k} . $$ {#eq:gchn-sign-sum}
Biến này có $k + 1$ giá trị, có trung bình 0 và trung bình bình phương $P - \delta$.

::: lemma lem:gchn-levels (Các tập mức hữu hạn gần như tốt nhất) {lean="none: chưa có trong Mathlib"}
Gọi $q_k$ là mật độ của $X_k + Z$, và gọi $q$ là mật độ của $\mathcal{N}(0, P - \delta + N)$. Khi đó $q_k \to q$ đều trên $\mathbb{R}$, và
$$ I(X_k; X_k + Z) \to \frac12 \log \Big( 1 + \frac{P - \delta}N \Big) \qquad \text{khi } k \to \infty . $$ {#eq:gchn-levels-limit}
:::

::: proof
*Các mật độ.* Cho $X$ có phân phối $\mathcal{N}(0, P - \delta)$, và gọi $F_k$ và $F$ là các hàm phân phối của $X_k$ và $X$. Theo @thm:clt-mgf, khoảng cách lớn nhất $\varepsilon_k = \sup_t |F_k(t) - F(t)|$ dần tới 0.

Cố định $y$ và đặt $g(x) = \varphi_N(y - x)$. Với mỗi $x$ ta có $g(x) = -\int_x^\infty g'(t) \, dt$. Thay $x$ bằng $X_k$ và lấy trung bình trên $k + 1$ giá trị của biến này. Điểm $t$ được tính nếu $X_k \le t$. Vậy $\mathbb{E} g(X_k) = -\int g'(t) F_k(t) \, dt$. Công thức này cũng đúng cho $X$, theo tích phân từng phần, vì $F'$ là mật độ của $X$. Theo @lem:gchn-output và @ex:jd-normal-sum, các trung bình này là $q_k(y)$ và $q(y)$. Do đó
$$ |q_k(y) - q(y)| \le \varepsilon_k \int |g'(t)| \, dt = 2 \varepsilon_k \, \varphi_N(0) , $$ {#eq:gchn-uniform}
vì $g$ tăng đến giá trị lớn nhất $\varphi_N(0)$ rồi giảm trở lại về 0. Cận này không phụ thuộc vào $y$.

*Các entropy.* Đặt $K = \varphi_N(0)$. Theo @lem:gchn-output, ta có $0 < q_k \le K$ và $0 < q \le K$. Vậy $q_k \log \frac K{q_k} \ge 0$, và tích phân của hàm này là $h(q_k) + \log K$. Với mỗi $L > 0$, tích phân này ít nhất là tích phân trên $[-L, L]$. Hàm $t \log \frac Kt$ liên tục trên $[0, K]$, nên liên tục đều. Vì $q_k \to q$ đều, ta được
$$ \int_{-L}^L q_k \log \frac K{q_k} \, dy \to \int_{-L}^L q \log \frac Kq \, dy \qquad \text{khi } k \to \infty . $$
Với $L$ lớn, vế phải gần $h(q) + \log K$ tùy ý. Vậy với mỗi $\varepsilon > 0$, ta có $h(q_k) \ge h(q) - \varepsilon$ với mọi $k$ đủ lớn. Ta trừ $h(Z)$. Theo chiều kia, @thm:gchn-capacity-formula, trong đó $P$ được thay bằng $P - \delta$, cho ta $h(q_k) \le h(q)$.
:::

Ở đây $h(q)$ là entropy của một biến có mật độ $q$. @fig:gchn-constellation cho thấy sự hội tụ này nhanh đến mức nào. Với $P - \delta = 4$ và $N = 1$, giới hạn là 1.1610. Với $k = 1$, $4$ và $16$ dấu, thông tin là 0.9128, 1.1558 và 1.1608.

::: figure fig:gchn-constellation {fig=p5-gchn-constellation width=1.0 panels=3}
Mật độ của $X_k + Z$ với $k = 1$, $4$ và $16$ dấu, trong đó trung bình bình phương của các mức là 4 và công suất nhiễu là 1. Đường cong nét đứt là mật độ chuẩn có phương sai 5. Các vạch ngắn ở phía dưới là các mức.
:::

## Chứng minh

::: proof (Định lý mã hóa)
*Các lựa chọn.* Lấy $\delta$ trong $(0, P)$ đủ nhỏ sao cho $\frac12 \log(1 + \frac{P - \delta}N) > R$. Theo @lem:gchn-levels, tồn tại một $k$ với $J = I(X_k; X_k + Z) > R$. Đặt $\varepsilon = \frac13 (J - R)$. Các số $\delta$, $k$ và $\varepsilon$ không phụ thuộc vào $n$. Gọi $p$ là phân phối của $X_k$ và đặt $i(x; y) = \log \frac{\varphi_N(y - x)}{q_k(y)}$.

*Mã ngẫu nhiên.* Đặt $M = 2 \lceil 2^{nR} \rceil$. Lấy ngẫu nhiên $M$ từ độc lập, mỗi từ gồm $n$ chữ cái độc lập có phân phối $p$. Bảng chữ cái đầu vào là tập mức hữu hạn, và đầu ra có mật độ dương liên tục $\varphi_N(y - x)$. Vậy @cor:ccth-real-output áp dụng được, và ta lấy $\gamma = n \varepsilon$. Với mỗi bảng các từ, hệ quả này cho một bộ giải mã, sao cho với mỗi thông điệp $m$, trung bình của sai số $\lambda_m$ trên các bảng không vượt quá
$$ a_n = \mathbb{P}\Big( \sum_{j=1}^n i(X_j; Y_j) \le \log M + n \varepsilon \Big) + 2^{-n \varepsilon} . $$ {#eq:gchn-random-code}
Ở đây các cặp $(X_j, Y_j)$ độc lập, và mỗi cặp có phân phối của $(X_k, X_k + Z)$.

*Số hạng thứ nhất.* Biến $i(X_j; Y_j)$ có trung bình $J$ theo @eq:gchn-mean-divergence. Phương sai $v$ của biến này hữu hạn. Thật vậy, $p(x) \varphi_N(y - x) \le q_k(y) \le \varphi_N(0)$, nên $|i(x; y)|$ không vượt quá một đa thức bậc 2 theo $y$. Ngoài ra $\log M \le nR + 2$. Với $n \ge \frac2\varepsilon$, ta có $\log M + n \varepsilon \le nR + 2n\varepsilon = nJ - n\varepsilon$. Vậy theo @thm:chebyshev-inequality, số hạng thứ nhất không vượt quá $\frac v{n \varepsilon^2}$, và $a_n \to 0$.

*Công suất.* Nếu từ của một thông điệp có công suất lớn hơn $P$ thì ta tính sai số của thông điệp này là 1. Các bình phương của các chữ cái trong từ này độc lập với nhau, có trung bình $P - \delta$ và có phương sai $s$ hữu hạn. Vậy theo @thm:chebyshev-inequality, tổng các bình phương lớn hơn $nP$ với xác suất không vượt quá $\frac s{n \delta^2}$. Với cách tính mới này, trung bình của sai số của mỗi thông điệp không vượt quá $b_n = a_n + \frac s{n \delta^2}$, và $b_n \to 0$. Vậy trung bình của sai số trung bình trên các bảng cũng không vượt quá $b_n$. Ít nhất một bảng không tệ hơn trung bình này. Ta giữ bảng đó.

*Nửa tốt hơn.* Không thể có hơn một nửa số thông điệp có sai số mới lớn hơn $2 b_n$, vì khi đó sai số trung bình sẽ lớn hơn $b_n$. Giữ $\lceil 2^{nR} \rceil$ thông điệp có sai số mới không vượt quá $2 b_n$, cùng với các tập $D_m$ của chúng. Khi $2 b_n < 1$, các từ của những thông điệp này thỏa mãn ràng buộc công suất, và sai số lớn nhất không vượt quá $2 b_n$. Với hữu hạn số $n$ còn lại, lấy một mã bất kỳ thỏa mãn ràng buộc công suất, chẳng hạn mã có mọi từ bằng 0.
:::

Thừa số 2 trong $M$ và việc làm tròn số thông điệp thêm vào $\log M$ không quá 2. Với các từ dài, phần thêm này nhỏ hơn $n\varepsilon$, nên không làm mất gì về tốc độ. Như trong Chương 9, chứng minh cho thấy các mã tốt tồn tại, nhưng không cho một bộ giải mã nhanh.

::: example ex:gchn-thousand (Một nghìn lần dùng)
Cho $N = 1$, $P = 1$ và $n = 1000$, nên $C = \frac12$. Với các từ gồm 1000 chữ cái là các mức $1$ và $-1$, mỗi từ có công suất đúng bằng 1, và giới hạn công suất không làm mất gì. Thông tin là $J = 0.486$ (@ex:gchn-levels). Vậy với các từ dài, hai mức này đạt được mỗi tốc độ nhỏ hơn 0.486, tức là 97 phần trăm của $C$.
:::

::: check chk:gchn-coding
1. Với $n = 100$ và $\frac PN = 3$, @eq:gchn-spheres cho phép bao nhiêu hình cầu nhỏ?
2. Vì sao chứng minh lấy ngẫu nhiên các chữ cái với trung bình bình phương $P - \delta$ mà không phải $P$?
3. Bước nào sẽ không còn đúng nếu các chữ cái được lấy ngẫu nhiên từ phân phối chuẩn $\mathcal{N}(0, P - \delta)$?
4. Chứng minh dùng ở đâu việc các mức $X_k$ không phụ thuộc vào $n$?
:::
