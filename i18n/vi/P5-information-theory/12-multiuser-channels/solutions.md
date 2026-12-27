---
title: "Lời giải"
source: content/P5-information-theory/12-multiuser-channels/solutions.md
source_hash: "42c5314a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mbch-opening
1. Bên nhận thấy 12. Tổng thứ nhất là 1 và tổng thứ hai là 2. Số 2 có nghĩa là cả hai đã gửi 1 ở bước thứ hai. Vậy từ của Anna không phải là 00 mà là 11. Trừ từ này đi thì còn lại từ 01 của Ben.
2. “Không”. Hai cặp (00, 11) và (11, 00) đều cho tổng 11.
3. Một bit. Tổng là 1 hoặc 2, và tổng cho thấy bit của Anna.
:::

::: answer chk:mbch-mac
1. Ta có $R_2 = 0$. Bên nhận biết từ của Ben, trừ từ này đi và đọc được bit của Anna. Vậy $R_1$ có thể bằng 1, và không thể lớn hơn, vì Anna chỉ có $2^n$ từ có độ dài $n$.
2. Đó là cận $c \le a + b$. Cận này dùng $I(X_2; Y) \le I(X_2; Y \mid X_1)$. Hai cận còn lại đúng với mọi phân phối, theo @eq:mbch-corner-chain.
3. Các đỉnh là $(0, 0)$, $(0.6, 0)$, $(0.6, 0.1)$, $(0.3, 0.4)$ và $(0, 0.4)$.
4. Ta có $a = b = 0$ và $c = 1$. Vậy $c > a + b$. Các đầu vào không độc lập. Hai bên gửi không biết thông điệp của nhau thì không thể dùng phân phối này.
:::

::: answer chk:mbch-mac-coding
1. Một từ sai $X_1^n(m_1)$ độc lập với cặp $\big( X_2^n(1), Y^n \big)$ chỉ vì hai bảng mã độc lập. Bước $I(X_1; X_2, Y) = I(X_1; Y \mid X_2)$ dùng cùng điều này cho một chữ cái.
2. Tại $(1, \frac12)$, các số mũ là $1 - 1 = 0$, $1 - \frac12 = \frac12$ và $1.5 - 1.5 = 0$. Vậy số mũ thứ nhất và số mũ thứ ba bằng 0.
3. Có $\lfloor \frac{100}3 \rfloor = 33$ và $\lfloor \frac{200}3 \rfloor = 66$ vị trí. Còn thừa một vị trí.
4. Xác suất này không vượt quá $2^{-n (H(X) - 4 \varepsilon)}$. Đây là xác suất để một từ độc lập bằng một từ điển hình cho trước $y^n$, nếu bỏ qua số $\varepsilon$.
:::

::: answer chk:mbch-mac-converse
1. Tại $H(Y_i \mid Y^{i-1}, m_1, m_2) = H(Y_i \mid X_{1i}, X_{2i})$. Khi biết hai chữ cái đầu vào của mình, một đầu ra không phụ thuộc vào các đầu ra trước đó.
2. Ta có $0.99 \cdot 2 \cdot 100 \, R_1 - 1 \le 100$, nên $R_1 \le \frac{101}{198} < 0.511$.
3. Câu “Chúng lần lượt là các hàm của $m_1$ và của $m_2$.” Khi có phản hồi, cả hai chữ cái phụ thuộc vào $Y^{i-1}$, và do đó phụ thuộc vào cả hai thông điệp. Chúng không nhất thiết độc lập.
4. Các tổng 0, 1, 2 có các xác suất 0.81, 0.18, 0.01, và $H(Y) = 0.758$. Ở đây $r = 0.1$ và $s = 0.18$, nên $2 h(r) - s = 0.938 - 0.18 = 0.758$. Khi $\alpha = \beta$, hai phân phối trong bất đẳng thức Gibbs là như nhau, và dấu bằng xảy ra.
:::

::: answer chk:mbch-gaussian-mac
1. Ta có $a = C(3) = 1$, $b = C(12) = 1.850$ và $c = C(15) = 2$. Hai đỉnh là $(1, 1)$ và $(0.150, 1.850)$.
2. Giới hạn là cho tổng trên cả từ. Điện thoại gửi số 0 trong nửa còn lại của các bước, nên đã tiết kiệm được công suất này.
3. Với $m_2$ cố định, thông điệp $m_1$ vẫn có phân phối đều, nên @lem:gchn-product-bound áp dụng được với sai số trung bình $e(m_2)$. Ngoài ra, phương sai của tổng hai tín hiệu là tổng của các phương sai.
4. Ta có $\lambda = \frac3{15} = 0.2$. Các tốc độ là $0.2 \cdot C(15) = 0.4$ và $0.8 \cdot C(15) = 1.6$.
:::

::: answer chk:mbch-broadcast
1. Do cận hợp. Ngoài ra $e \ge \max(e_1, e_2) \ge \frac12 (e_1 + e_2)$, nên $e$ ít nhất bằng nửa tổng này. Số $e$ bằng đúng nửa tổng này nếu hai bên nhận luôn cùng sai một lúc.
2. “Có”. Kênh $V$ là kênh chép lại chữ cái đầu vào.
3. Ta có $q = \frac{0.26 - 0.1}{0.8} = 0.2$.
4. Xác suất $W_1(y \mid x)$ chỉ phụ thuộc vào $x'$. Vậy vế phải của @eq:mbch-degraded cũng thế. Nhưng $z = x''$ phụ thuộc vào $x''$.
:::

::: answer chk:mbch-superposition
1. Không biết gì. Bên nhận yếu chỉ tìm được đám mây.
2. Ta có $\beta * p_1 = 0.32$ và $\beta * p_2 = 0.38$. Các tốc độ là $h(0.32) - h(0.05) = 0.618$ và $1 - h(0.38) = 0.042$.
3. Bất đẳng thức $I(U; Y) \ge I(U; Z)$ trong @eq:mbch-cloud-exponent. Nhờ đó bên nhận mạnh tìm được đúng đám mây.
4. Bên nhận mạnh được $h(0.11) - 0 = 0.500$, và bên nhận yếu được $1 - h(0.1958) = 0.287$.
:::

::: answer chk:mbch-degraded-converse
1. Tại $\log M_1 = H(m_1 \mid m_2)$.
2. Thêm biến vào trước dấu chấm phẩy không làm giảm thông tin. Vậy $I(m_2; Z_i \mid Z^{i-1}) \le I(m_2, Z^{i-1}; Z_i) \le I(m_2, Z^{i-1}, Y^{i-1}; Z_i)$, và số cuối cùng là $I(U_i; Z_i)$.
3. Giá trị này là $f_{0.2}(0.469) = h(0.1 * 0.2) = h(0.26) = 0.827$.
4. Hai cận có tổng $1 - h(p_1)$ với mỗi $\beta$. Vậy tập này là tam giác của @ex:mbch-same-receiver.
:::

::: answer chk:mbch-open
1. Bên nhận ở gần được $C(5) = 1.292$, và bên nhận ở xa được $C(\frac5{10}) = 0.292$.
2. Biến $V$ chỉ có hữu hạn giá trị. Vậy $V + B$ có một mật độ là trung bình của hữu hạn mật độ chuẩn được tịnh tiến.
3. Bên nhận biết cả hai bit tại mỗi vị trí có tổng 0 hoặc 2. Tại các vị trí có tổng 1, bên nhận biết rằng hai bit khác nhau. Với mỗi vị trí này còn thiếu một bit.
4. “Không”. Phần đảo được phát biểu cùng với nguồn.
:::

## Bài tập

::: solution exr:mbch-loud-adder
Ta có $a = H(Y \mid X_2) = h(0.9) = 0.469$, và $b$ cũng như vậy. Các tổng 0, 1, 2 có các xác suất 0.01, 0.18, 0.81, nên $c = 0.758$. Hai đỉnh là $(0.469, 0.289)$ và $(0.289, 0.469)$. Tất cả nằm trong ngũ giác của các bit cân đối, nên ngũ giác này không thêm gì.
:::

::: solution exr:mbch-both-letters
Đầu ra cho thấy cả hai chữ cái. Vậy $a = H(X_1)$, $b = H(X_2)$ và $c = H(X_1) + H(X_2)$. Hai đỉnh phía trên đều là $(H(X_1), H(X_2))$. Các giá trị lớn nhất là 2 và 1, đạt được khi các chữ cái có phân phối đều. Miền là hình chữ nhật $0 \le R_1 \le 2$, $0 \le R_2 \le 1$.
:::

::: solution exr:mbch-star
1. Số thứ nhất là $0.1 \cdot 0.9 + 0.9 \cdot 0.1 = 0.18$. Số thứ hai là $0.05 \cdot 0.8 + 0.95 \cdot 0.2 = 0.23$. Số thứ ba là $0.25 \cdot 0.7 + 0.75 \cdot 0.3 = 0.4$.
2. Theo @eq:mutu-star, $0.8 \, (1 - 2q) = 0.32$, nên $q = 0.3$.
:::

::: solution exr:mbch-erasure-degraded
“Có”. Kênh $V$ giữ nguyên ký hiệu bị xóa, và xóa mỗi chữ cái khác với xác suất $v$. Khi đó một chữ cái đến được $Z$ với xác suất $0.7 \, (1 - v)$. Số này bằng 0.5 khi $v = \frac27$.
:::

::: solution exr:mbch-xor
Đầu ra là một bit, nên $c \le H(Y) \le 1$, và $r_1 + r_2 \le 1$ trong mỗi ngũ giác. Với các bit cân đối, $a = H(X_1) = 1$, $b = 1$ và $c = H(Y) = 1$. Riêng ngũ giác này đã là toàn bộ tam giác. Vậy miền là $R_1 + R_2 \le 1$, và các mã ngẫu nhiên đạt tới miền này mà không cần chia sẻ thời gian.
:::

::: solution exr:mbch-equal-rates
Các dung lượng là $C_1 = 0.7136$ và $C_2 = 0.2781$. Với phần thời gian $\lambda$ cho bên nhận mạnh, các tốc độ là $\lambda C_1$ và $(1 - \lambda) C_2$. Hai tốc độ bằng nhau khi $\lambda = \frac{C_2}{C_1 + C_2} = 0.280$, và tốc độ chung là $\frac{C_1 C_2}{C_1 + C_2} = 0.200$.

Với $\beta = 0.064$, ta được $\beta * 0.05 = 0.1076$ và $\beta * 0.2 = 0.2384$. Các tốc độ là $h(0.1076) - h(0.05) = 0.206$ và $1 - h(0.2384) = 0.208$. Vậy cả hai bên nhận được ít nhất 0.206, nhiều hơn khoảng 3 phần trăm so với khi thay phiên nhau.
:::

::: solution exr:mbch-three-senders
1. Thông điệp thứ nhất được tìm trong khi hai tín hiệu kia là nhiễu, thông điệp thứ hai được tìm trong khi tín hiệu thứ ba là nhiễu:
$$ C\Big( \frac{P_1}{P_2 + P_3 + N} \Big) , \qquad C\Big( \frac{P_2}{P_3 + N} \Big) , \qquad C\Big( \frac{P_3}N \Big) . $$
Vì $1 + \frac s t = \frac{s + t}t$, ba thừa số dưới dấu lôgarit là $\frac{P_1 + P_2 + P_3 + N}{P_2 + P_3 + N}$, $\frac{P_2 + P_3 + N}{P_3 + N}$ và $\frac{P_3 + N}N$. Tích của chúng là $1 + \frac{P_1 + P_2 + P_3}N$.
2. Các tốc độ là $C(\frac{10}{21}) = 0.281$, $C(\frac{10}{11}) = 0.466$ và $C(10) = 1.730$. Tổng là $C(30) = 2.477$.
:::

::: solution exr:mbch-many-senders
1. Gọi $m_1, \ldots, m_k$ là các thông điệp độc lập, và gọi $v_{ji}$ là phương sai của chữ cái của bên gửi $j$ tại vị trí $i$. Dùng @lem:gchn-product-bound cho tất cả $M_1 \cdots M_k$ tổng của các từ, và gọi $Q_i$ là phân phối chuẩn có cùng trung bình và phương sai với $Y_i$. Phương sai này là $N + \sum_j v_{ji}$, vì các thông điệp độc lập. Như trong @eq:mbch-gaussian-sum,
$$ (1 - e) \log(M_1 \cdots M_k) - 1 \le \sum_{i=1}^n C\Big( \frac1N \sum_{j=1}^k v_{ji} \Big) \le n \, C\Big( \frac{kP}N \Big) , $$
vì $\sum_i \sum_j v_{ji} \le nkP$. Khi thay phiên nhau, mỗi bên gửi có phần $\frac1k$ của thời gian và có công suất $kP$ trong phần này. Vậy mỗi bên có thể đến gần tốc độ $\frac1k C(\frac{kP}N)$, và tổng là $C(\frac{kP}N)$.
2. Với $k = 10$, tổng là $C(100) = 3.329$, và một bên gửi có 0.333. Với $k = 100$, tổng là $C(1000) = 4.984$, và một bên gửi có 0.050. Tổng không bị chặn, nhưng chỉ tăng như $\frac12 \log k$. Tốc độ của một bên gửi dần tới 0.
:::

::: solution exr:mbch-erasure-receivers
Kênh là suy giảm, như trong @exr:mbch-erasure-degraded. Cho $U \to X \to Y \to Z$. Cho bit $E$ cho biết $Z$ có bị xóa hay không. Bit này độc lập với $(U, X)$ và có thể đọc được từ $Z$. Nếu không có gì bị xóa thì $Z = X$. Vậy
$$ I(U; Z) = I(U; E) + I(U; Z \mid E) = (1 - \alpha_2) \, I(U; X) . $$
Tương tự, $I(X; Y \mid U) = (1 - \alpha_1) \, H(X \mid U)$. Do đó mỗi cặp trong $\mathcal{D}$ thỏa mãn
$$ \frac{r_1}{1 - \alpha_1} + \frac{r_2}{1 - \alpha_2} \le H(X \mid U) + I(U; X) = H(X) \le 1 . $$
Tam giác là tập đóng, nên theo @thm:mbch-degraded-converse, miền nằm trong tam giác này. Việc thay phiên nhau giữa hai dung lượng $1 - \alpha_1$ và $1 - \alpha_2$ đạt tới toàn bộ tam giác.
:::

::: solution exr:mbch-common-message
Giả sử bộ ba đạt được. Lấy $(m_0, m_2)$ làm thông điệp cho bên nhận 2. Bên này tìm được cả hai. Bên nhận 1 tìm được $m_1$. Sai số không lớn hơn, và các tốc độ là $R_1$ và ít nhất $R_0 + R_2$. Vậy $(R_1, R_0 + R_2)$ đạt được. Bước chuyển sang các bao đóng là một phép lấy giới hạn.

Bây giờ giả sử $(R_1, R_0 + R_2)$ thuộc miền. Khi đó cặp này thuộc bao đóng của $\mathcal{D}$. Vậy có các điểm $(r_1, r_2) \in \mathcal{D}$ gần cặp này một cách tùy ý, và ta có thể lấy $r_1, r_2 > 0$. Cho $0 < t < 1$. Tách $t r_2 = \rho_0 + \rho_2$ theo tỉ số của $R_0$ và $R_2$. Dùng mã chồng chất của @thm:mbch-degraded-coding với $\lceil 2^{n \rho_0} \rceil \cdot \lceil 2^{n \rho_2} \rceil$ đám mây, mỗi cặp $(m_0, m_2)$ một đám mây. Số này không vượt quá $4 \cdot 2^{n t r_2}$, và thừa số 4 không làm thay đổi các giới hạn trong chứng minh. Cả hai bên nhận tìm được đám mây, nên cả hai biết $m_0$. Do đó $(\rho_0, t r_1, \rho_2)$ đạt được. Khi $t \to 1$ và $(r_1, r_2) \to (R_1, R_0 + R_2)$, các bộ ba này dần tới $(R_0, R_1, R_2)$.
:::

::: solution exr:mbch-feedback-degraded
1. Theo quy tắc dây chuyền, $I(m_1; Y^n, Z^n \mid m_2) = \sum_i I(m_1; Y_i, Z_i \mid U_i)$. Khi biết $X_i$, cặp $(Y_i, Z_i)$ không phụ thuộc vào các thông điệp và các đầu ra trước đó. Vậy mỗi số hạng không vượt quá $I(X_i; Y_i, Z_i \mid U_i)$. Số này là $I(X_i; Y_i \mid U_i) + I(X_i; Z_i \mid U_i, Y_i)$, và số hạng cuối là 0, vì $Z_i$ được tạo ra từ $Y_i$ với một nhiễu riêng.
2. Ta có $I(m_2; Z_i \mid Z^{i-1}) \le I(m_2, Z^{i-1}, Y^{i-1}; Z_i) = I(U_i; Z_i)$. Cộng các bất đẳng thức này theo mọi $i$.
3. Bên nhận 1 chỉ có $Y^n$, và $H(m_1 \mid Y^n, Z^n, m_2) \le H(m_1 \mid Y^n) \le 1 + e \log M_1$. Vậy phần 1 cho $(1 - e) \log M_1 - 1 \le \sum_i I(X_i; Y_i \mid U_i)$, và phần 2 cho $(1 - e) \log M_2 - 1 \le \sum_i I(U_i; Z_i)$. Ngoài ra $U_i \to X_i \to Y_i \to Z_i$. Phần còn lại của chứng minh của @thm:mbch-degraded-converse không thay đổi. Các tốc độ khi có phản hồi thuộc bao đóng của $\mathcal{D}$, và bao đóng này là miền khi không có phản hồi.
:::

::: solution exr:mbch-adder-zero-error
1. Với $n = 1$, một từ là một bit. Khi không có sai số, các từ của một bên gửi phải khác nhau, nên $M_1, M_2 \le 2$. Nếu $M_1 = M_2 = 2$ thì cả hai bên gửi dùng cả hai bit, và hai cặp $(0, 1)$ và $(1, 0)$ có cùng một tổng. Vậy $M_1 M_2 \le 2$.
2. Trong $\frac n2$ lượt, Anna có $2^{n/2}$ thông điệp và Ben có $3^{n/2}$ thông điệp. Vậy cặp tốc độ là $(\frac12, \frac12 \log 3) = (0.5, 0.792)$, với tổng 1.292. Điểm này nằm bên trong ngũ giác, phía dưới cạnh $R_1 + R_2 = 1.5$.
:::

::: solution exr:mbch-power-target
Ta có $C(t) = \frac12$ khi $t = 1$. Vậy $10 (1 - \alpha) = 10 \alpha + 5$, tức là $\alpha = \frac14$. Điện thoại ở gần được $C(2.5) = 0.904$. Khi thay phiên nhau, điện thoại ở xa cần phần $0.5 / C(2) = 0.631$ của thời gian. Điện thoại ở gần được $0.369 \cdot C(10) = 0.638$.
:::

::: solution exr:mbch-slepian-wolf
**1.** Với một cặp điển hình đồng thời,
$$ p(u^n \mid v^n) = \frac{p(u^n, v^n)}{p(v^n)} \ge \frac{2^{-n (H(U, V) + \varepsilon)}}{2^{-n (H(V) - \varepsilon)}} = 2^{-n (H(U \mid V) + 2 \varepsilon)} . $$
Với $v^n$ cố định, tổng của các số này không vượt quá 1. Điều này cho cận cần tìm.

**2.** Bên nhận lấy cặp điển hình đồng thời $(u^n, v^n)$ duy nhất có hai số đã cho. Nếu không có cặp nào như vậy hoặc có nhiều hơn một cặp, bên nhận bỏ cuộc. Cặp đúng là điển hình với một xác suất dần tới 1. Có ba nguyên nhân khác gây ra sai số.

*Chỉ $u^n$ sai.* Một từ $u^n \ne U^n$ nhận cùng một số với $U^n$ với xác suất $\frac1{M_1}$, độc lập với $(U^n, V^n)$. Theo phần 1, tất cả các từ sai cộng lại đóng góp không quá $2^{n (H(U \mid V) + 2 \varepsilon)} / M_1$. *Chỉ $v^n$ sai.* Trường hợp này đóng góp không quá $2^{n (H(V \mid U) + 2 \varepsilon)} / M_2$. *Cả hai sai.* Có nhiều nhất $2^{n (H(U, V) + \varepsilon)}$ cặp điển hình, vì mỗi cặp có xác suất ít nhất là $2^{-n (H(U, V) + \varepsilon)}$. Mỗi cặp trong số đó có đúng hai số đã cho với xác suất $\frac1{M_1 M_2}$.

Với $\varepsilon$ nhỏ, cả ba cận dần tới 0. Vậy với mỗi $n$ có các hàm $f_1$ và $f_2$ có sai số không lớn hơn trung bình, và sai số này dần tới 0.

**3.** Đặt $F_1 = f_1(U^n)$ và $F_2 = f_2(V^n)$, và gọi $e$ là sai số. Theo bất đẳng thức Fano, $H(U^n, V^n \mid F_1, F_2) \le n \delta_n$ với $\delta_n = \frac1n + e \log(|\mathcal{U}| |\mathcal{V}|) \to 0$. Mà $F_1$ là một hàm của $U^n$, và $F_2$ là một hàm của $V^n$. Vậy
$$ \log M_1 \ge H(F_1 \mid V^n) = H(U^n \mid V^n) - H(U^n \mid F_1, V^n) \ge n H(U \mid V) - n \delta_n . $$
Cận cho $M_2$ cũng như vậy. Ngoài ra
$$ \log(M_1 M_2) \ge H(F_1, F_2) = H(U^n, V^n) - H(U^n, V^n \mid F_1, F_2) \ge n H(U, V) - n \delta_n . $$
Chia cho $n$. Vì $\log M_j \le n R_j + 1$, ta suy ra ba cận khi $n \to \infty$.

**4.** Nếu $V = 0$ thì $U = 0$. Nếu $V = 1$, điều này có xác suất $\frac23$, thì $U$ là một bit cân đối. Vậy $H(U \mid V) = \frac23$, và tương tự $H(V \mid U) = \frac23$. Các cận là $R_1, R_2 \ge 0.667$ và $R_1 + R_2 \ge \log 3 = 1.585$.
:::

::: solution exr:mbch-source-pair
1. Cả hai gửi nguyên các bit của mình. Tổng là 0 với cặp $(0, 0)$, là 1 với cặp $(0, 1)$ và là 2 với cặp $(1, 1)$. Cặp $(1, 0)$ không xảy ra, nên tổng cho biết cặp.
2. Theo phần 3 của @exr:mbch-slepian-wolf, để gửi được hai số đó, cần có $R_1 + R_2 \ge 1.585$. Trong miền của kênh cộng, $R_1 + R_2 \le 1.5$ theo @ex:mbch-adder-region.
3. Định lý nói về các thông điệp độc lập. Ở đây $U^n$ và $V^n$ phụ thuộc nhau, và hai chữ cái đầu vào cũng vậy. Phân phối của tổng có thể là đều trên 0, 1, 2. Với các đầu vào độc lập, tổng có nhiều nhất 1.5 bit. Ví dụ này là của Cover, El Gamal và Salehi [@covergamalsalehi1980].
:::

::: solution exr:mbch-gerber-words
1. Thêm điều kiện làm giảm entropy, nên $H(Z_i \mid Z^{i-1}, U) \ge H(Z_i \mid Y^{i-1}, Z^{i-1}, U)$. Khi biết $(Y^{i-1}, U)$, từ $Z^{i-1}$ chỉ phụ thuộc vào $B^{i-1}$, và các bit này độc lập với $(U, Y^n, B_i)$. Vậy vế phải là $H(Z_i \mid Y^{i-1}, U)$.
2. Dùng phần 2 của @lem:mbch-gerber cho bit $Y_i$, với $(Y^{i-1}, U)$ thay cho $U$. Nhiễu $B_i$ độc lập với tất cả các biến này. Cùng với phần 1, ta được
$$ H(Z^n \mid U) \ge \sum_{i=1}^n H(Z_i \mid Y^{i-1}, U) \ge \sum_{i=1}^n f_q\big( H(Y_i \mid Y^{i-1}, U) \big) . $$
Hàm $f_q$ lồi. Theo @prop:jensen-finite, tổng này không nhỏ hơn $n$ lần giá trị của $f_q$ tại trung bình của các đối số, và theo quy tắc dây chuyền, trung bình này là $\frac1n H(Y^n \mid U)$.
3. Cho các $Y_i$ độc lập với $\mathbb{P}(Y_i = 1) = w \le \frac12$. Khi đó $\frac1n H(Y^n) = h(w)$, và các $Z_i$ độc lập với $\frac1n H(Z^n) = h(w * q) = f_q(h(w))$. Khi $w$ đi từ 0 đến $\frac12$, giá trị $h(w)$ chạy qua toàn bộ $[0, 1]$.
:::

::: solution exr:mbch-z-search
**1.** Giả sử $V$ cho đầu ra 1 với các xác suất $v_0$ và $v_1$ đối với các chữ cái 0 và 1. Đầu vào 0 luôn cho $Y = 0$, nên $v_0 = 0.1$. Đầu vào 1 phải cho $e \cdot 0.1 + (1 - e) v_1 = 0.9$. Với $e = 1$, điều này không thể xảy ra. Với $e < 1$, điều này có nghĩa là $v_1 = \frac{0.9 - 0.1 e}{1 - e}$. Số này không âm, và không vượt quá 1 khi và chỉ khi $0.9 - 0.1 e \le 1 - e$, tức là $e \le \frac19$.

**2.** Cho chữ cái 1 có xác suất $x$ trong một đám mây. Khi đó $I(X; Y)$ bên trong đám mây này là $h(x (1 - e)) - x h(e)$. Hàm dưới đây cộng các phần của hai đám mây.

```go file=examples/P5/networks/networks.go region=search
// Search returns the hull of the rates of superposition codes with two
// clouds. The strong channel loses a 1 with the chance e, and the weak one is
// binary symmetric with the noise p. In the two clouds the letter 1 has the
// chances s and t, and the second cloud has the weight u/m.
func Search(e, p float64, m int) []Point {
    strong := make([]float64, m+1) // I(X;Y) if 1 has the chance i/m
    for i := range strong {
        x := float64(i) / float64(m)
        strong[i] = H(x*(1-e)) - x*H(e)
    }
    all := []Point{{0, 0}}
    for i := range m + 1 {
        for j := i; j <= m; j++ {
            s, t := float64(i)/float64(m), float64(j)/float64(m)
            for k := range m + 1 {
                u := float64(k) / float64(m)
                r1 := (1-u)*strong[i] + u*strong[j]
                r2 := H(Star((1-u)*s+u*t, p)) - (1-u)*H(Star(s, p)) - u*H(Star(t, p))
                all = append(all, Point{r1, r2}, Point{0, r2})
            }
        }
    }
    return Hull(all)
}
```

**3.** Với $m = 100$, phép tìm kiếm cho các tốc độ sau đây đối với bên nhận mạnh:

| $R_2$ | $R_1$ từ các đám mây | $R_1$ khi thay phiên nhau |
| --- | --- | --- |
| 0.1 | 0.6379 | 0.6192 |
| 0.2 | 0.5102 | 0.4755 |
| 0.3 | 0.3781 | 0.3319 |
| 0.4 | 0.2375 | 0.1882 |

Việc thay phiên nhau dùng các dung lượng 0.7628 và 0.5310. Mọi cặp của phép tìm kiếm đều thuộc miền theo @thm:mbch-degraded-coding, và miền là tập lồi. Vậy bao lồi là một cận dưới cho miền, nếu bỏ qua phép làm tròn của máy tính. Kết quả này không chứng minh rằng không thể có gì hơn. Phép tìm kiếm chỉ có một lưới và chỉ có hai giá trị của $U$, trong khi cận đã nêu cho phép đến ba giá trị.
:::

::: solution exr:mbch-lean-star
Hai vế của khẳng định thứ nhất là các đa thức, và `ring` so sánh chúng. Với khẳng định thứ hai, dùng $a * b - a = b (1 - 2a)$, $a * b - b = a (1 - 2b)$ và $\frac12 - a * b = \frac12 (1 - 2a)(1 - 2b)$. Cả ba là tích của các số không âm.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

def bstar (a b : ℝ) : ℝ := a * (1 - b) + (1 - a) * b

theorem bstar_assoc (a b p : ℝ) : bstar a (bstar b p) = bstar (bstar a b) p := by
  unfold bstar
  ring

theorem bstar_bounds (a b : ℝ) (ha₀ : 0 ≤ a) (ha : a ≤ 1 / 2)
    (hb₀ : 0 ≤ b) (hb : b ≤ 1 / 2) :
    max a b ≤ bstar a b ∧ bstar a b ≤ 1 / 2 := by
  have h₁ : 0 ≤ b * (1 - 2 * a) := mul_nonneg hb₀ (by linarith)
  have h₂ : 0 ≤ a * (1 - 2 * b) := mul_nonneg ha₀ (by linarith)
  have h₃ : 0 ≤ (1 - 2 * a) * (1 - 2 * b) :=
    mul_nonneg (by linarith) (by linarith)
  unfold bstar
  exact ⟨max_le (by nlinarith) (by nlinarith), by nlinarith⟩
```
:::
