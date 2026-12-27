---
title: "Hai bên gửi với nhiễu chuẩn"
source: content/P5-information-theory/12-multiuser-channels/05-mbch-gaussian-mac.md
source_hash: "e506fce1"
translator: agent
reviewed_by: ""
---

Hai chiếc điện thoại cùng lúc gửi đến một ăng ten trong cùng một dải tần. Ăng ten nhận tổng của hai tín hiệu cộng với nhiễu. Trong @exr:gchn-time-slots, các điện thoại thay phiên nhau. Bây giờ cả hai được phép nói suốt thời gian.

Cho $N, P_1, P_2 > 0$. Trong mục này, các đầu vào và đầu ra là các số thực, và
$$ Y_i = x_{1i}(m_1) + x_{2i}(m_2) + Z_i , \qquad i = 1, \ldots, n , $$ {#eq:mbch-gaussian-channel}
trong đó các $Z_i$ độc lập và có phân phối $\mathcal{N}(0, N)$, và cũng độc lập với các thông điệp. Mã, sai số trung bình và miền dung lượng được định nghĩa như trong @def:mbch-mac. Các tập đầu ra mà trên đó bộ giải mã chọn một cặp thuộc loại đã nêu trong @sec:gchn-channel. Ngoài ra, mỗi từ phải thỏa mãn giới hạn công suất của bên gửi tương ứng,
$$ \sum_{i=1}^n x_{1i}(m_1)^2 \le n P_1 , \qquad \sum_{i=1}^n x_{2i}(m_2)^2 \le n P_2 $$ {#eq:mbch-gaussian-power}
với mọi $m_1$ và $m_2$. Giới hạn này là cho cả từ, không phải cho từng vị trí.

Đặt $C(t) = \frac12 \log(1 + t)$. Đây là dung lượng cho một bên gửi có công suất bằng $t$ lần công suất nhiễu.

::: theorem thm:mbch-gaussian-mac (Hai bên gửi với nhiễu chuẩn) {lean="none: chưa có trong Mathlib"}
Miền dung lượng là ngũ giác $\mathcal{P}(a, b, c)$ với
$$ a = C\Big( \frac{P_1}N \Big) , \qquad b = C\Big( \frac{P_2}N \Big) , \qquad c = C\Big( \frac{P_1 + P_2}N \Big) . $$ {#eq:mbch-gaussian-region}
:::

Ở đây $\max(a, b) \le c \le a + b$, vì $1 + s + t \le (1 + s)(1 + t)$ với $s, t \ge 0$. Một ngũ giác là toàn bộ miền, và không cần chia sẻ thời gian. Chứng minh cần một kết quả về các tổng của những dấu cân đối. Đó là @lem:gchn-levels ở một dạng rộng hơn một chút.

::: lemma lem:mbch-normal-sums (Tổng của nhiều bước nhỏ) {lean="none: chưa có trong Mathlib"}
Cho $D_1, D_2, \ldots$ độc lập và có cùng một phân phối với hữu hạn giá trị, trung bình 0 và phương sai $v > 0$. Đặt $T_k = \frac1{\sqrt k} (D_1 + \cdots + D_k)$, và cho $Z$ độc lập với $T_k$ và có phân phối $\mathcal{N}(0, N)$. Khi đó
$$ h(T_k + Z) - h(Z) \to C\Big( \frac vN \Big) \qquad \text{khi } k \to \infty . $$ {#eq:mbch-normal-sums}
:::

::: proof
Trong @lem:gchn-levels, các bước là $\pm \sqrt v$. Chứng minh của bổ đề đó chỉ dùng ba điều: biến $T_k$ có hữu hạn giá trị, có trung bình bình phương $v$, và có hàm phân phối hội tụ đều tới hàm phân phối của $\mathcal{N}(0, v)$. Ở đây cả ba điều này đều đúng, theo @thm:clt-mgf. Vậy các mật độ của $T_k + Z$ hội tụ đều tới mật độ của $\mathcal{N}(0, v + N)$, và các entropy của chúng dần tới entropy của phân phối này.
:::

::: proof (Miền của hai bên gửi chuẩn)
*Mã hóa, các lựa chọn.* Cho $R_1, R_2 > 0$ với $R_1 < a$, $R_2 < b$ và $R_1 + R_2 < c$. Với $0 < \delta < \min(P_1, P_2)$, cho $X_1$ và $X_2$ độc lập, mỗi biến được tạo ra từ $k$ dấu cân đối như trong @eq:gchn-sign-sum, với các trung bình bình phương $P_1 - \delta$ và $P_2 - \delta$. Tổng $X_1 + X_2$ có dạng $T_k$ của bổ đề: một bước là tổng của một bước của $X_1$ và một bước của $X_2$, với phương sai $P_1 + P_2 - 2 \delta$. Vậy với $\delta$ nhỏ và $k$ lớn, ba số
$$ J_1 = h(X_1 + Z) - h(Z) , \quad J_2 = h(X_2 + Z) - h(Z) , \quad J_3 = h(X_1 + X_2 + Z) - h(Z) $$
thỏa mãn $J_1 > R_1$, $J_2 > R_2$ và $J_3 > R_1 + R_2$. Cố định $\delta$ và $k$ như vậy. Hai số này không phụ thuộc vào $n$.

*Ba phép thử.* Gọi $q_1$, $q_2$ và $q$ là các mật độ của $X_1 + Z$, $X_2 + Z$ và $X_1 + X_2 + Z$ (@lem:gchn-output). Với $j = 1, 2$, lấy ngẫu nhiên $M_j = \lceil 2^{n R_j} \rceil$ từ với các chữ cái độc lập có phân phối của $X_j$. Bên nhận lấy cặp từ đầu tiên, theo một thứ tự cố định của các cặp, vượt qua cả ba phép thử
$$ \begin{aligned} \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q_1(y_i - x_{2i})} &> \log M_1 + n \varepsilon , \\ \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q_2(y_i - x_{1i})} &> \log M_2 + n \varepsilon , \\ \sum_i \log \frac{\varphi_N(y_i - x_{1i} - x_{2i})}{q(y_i)} &> \log (M_1 M_2) + n \varepsilon . \end{aligned} $$ {#eq:mbch-three-tests}
Nếu không có cặp nào vượt qua, bên nhận bỏ cuộc.

*Cặp đúng.* Với cặp đúng, các số hạng của ba tổng là độc lập, có các trung bình $J_1$, $J_2$ và $J_3$ và có phương sai hữu hạn, như trong chứng minh của @thm:gchn-coding. Với $\varepsilon$ nhỏ và $n$ lớn, các vế phải không vượt quá $n (J_l - \varepsilon)$ với $l = 1, 2, 3$. Vậy theo @thm:chebyshev-inequality, xác suất để cặp đúng không vượt qua một phép thử nào đó dần tới 0.

*Chỉ $m_1$ sai.* Từ sai $X_1'^n$ độc lập với $(X_2^n, Y^n)$. Khi biết $X_{2i} = x_2$, đầu ra $Y_i$ có mật độ $q_1(y - x_2)$. Vậy trung bình của $\varphi_N(Y_i - X_{1i}' - x_2) / q_1(Y_i - x_2)$ là
$$ \sum_x \mathbb{P}(X_1 = x) \int \varphi_N(y - x - x_2) \, dy = 1 . $$ {#eq:mbch-mean-one}
Có $n$ thừa số, và chúng độc lập. Theo @thm:markov-inequality, một từ sai vượt qua phép thử thứ nhất với xác suất không quá $2^{-n \varepsilon} / M_1$, và tất cả các từ sai cộng lại có xác suất không quá $2^{-n \varepsilon}$. Tương tự, phép thử thứ hai chặn các $m_2$ sai. Nếu cả hai đều sai thì cặp từ độc lập với $Y^n$, và trung bình của $\varphi_N(Y_i - X_{1i}' - X_{2i}') / q(Y_i)$ là 1. Vậy phép thử thứ ba chặn các cặp này. Sai số trung bình trên mọi bảng dần tới 0.

*Công suất.* Một từ với $\sum_i x_{ji}^2 > n P_j$ vi phạm giới hạn. Với mọi cặp thông điệp có một từ như vậy, ta tính sai số là 1. Các bình phương có trung bình $P_j - \delta$ và phương sai hữu hạn. Vậy theo @thm:chebyshev-inequality, việc này thêm vào một xác suất cũng dần tới 0. Chọn một cặp bảng có sai số trung bình mới không lớn hơn trung bình của sai số này trên mọi bảng. Thay mỗi từ vi phạm giới hạn bằng từ gồm toàn số 0. Bên nhận vẫn thử với các từ cũ, nên quy tắc của bên nhận không đổi. Các cặp có từ bị thay đã được tính sai số là 1, và đối với các cặp khác không có gì thay đổi. Vậy sai số trung bình không tăng, và mọi từ đều thỏa mãn @eq:mbch-gaussian-power. Do đó $(R_1, R_2)$ đạt được. Các cặp như vậy đến gần mỗi điểm của ngũ giác một cách tùy ý.

*Phần đảo.* Cho một mã có sai số trung bình $e$ và thỏa mãn các giới hạn công suất. Cho $m_1$ và $m_2$ có phân phối đều, và gọi $v_{1i}$ và $v_{2i}$ là các phương sai của $x_{1i}(m_1)$ và $x_{2i}(m_2)$. Khi đó $\sum_i v_{1i} \le n P_1$ và $\sum_i v_{2i} \le n P_2$.

*Cận cho $R_1$.* Cho $M_1 \ge 2$. Cố định $m_2$, và gọi $e(m_2)$ là sai số trung bình đối với $m_1$ trong trường hợp này. Dùng @lem:gchn-product-bound cho $M_1$ từ $x_1^n(m_1) + x_2^n(m_2)$. Gọi $Q_i$ là phân phối chuẩn có cùng trung bình và phương sai với $Y_i$, nên phương sai là $v_{1i} + N$. Một phép tịnh tiến cả hai phân phối không làm thay đổi độ phân kỳ. Theo @eq:gchn-normal-divergence, trung bình theo $m_1$ của $D( \mathcal{N}(x_{1i} + x_{2i}, N) \,\Vert\, Q_i )$ là
$$ \frac12 \log \frac{v_{1i} + N}N = C\Big( \frac{v_{1i}}N \Big) , $$ {#eq:mbch-divergence-mean}
vì số hạng thứ hai của công thức đó có trung bình 0. Vậy $(1 - e(m_2)) \log M_1 - 1 \le \sum_i C(v_{1i} / N)$. Vì $C$ lõm và tăng, nên @prop:jensen-finite cho $\sum_i C(v_{1i} / N) \le n \, C(P_1 / N)$. Bây giờ lấy trung bình theo $m_2$. Trung bình của $e(m_2)$ không vượt quá $e$, do đó $(1 - e) \log M_1 - 1 \le n a$. Cận cho $R_2$ cũng như vậy.

*Tổng.* Nếu $M_1 M_2 = 1$ thì không có gì phải chứng minh. Trong trường hợp ngược lại, dùng bổ đề một lần nữa, cho $M_1 M_2$ từ $x_1^n(m_1) + x_2^n(m_2)$. Các thông điệp độc lập, nên phương sai của $x_{1i}(m_1) + x_{2i}(m_2)$ là $v_{1i} + v_{2i}$. Với các $Q_i$ chuẩn có cùng trung bình và phương sai với $Y_i$, ta được
$$ (1 - e) \log (M_1 M_2) - 1 \le \sum_{i=1}^n C\Big( \frac{v_{1i} + v_{2i}}N \Big) \le n \, C\Big( \frac{P_1 + P_2}N \Big) . $$ {#eq:mbch-gaussian-sum}
Với các sai số dần tới 0, mỗi cặp đạt được thỏa mãn cả ba cận.
:::

Phần đảo chỉ dùng $\sum_i v_{ji} \le n P_j$. Vậy phần đảo cũng đúng nếu mỗi bên gửi chỉ giới hạn trung bình của công suất trên các thông điệp của mình. Trong nửa mã hóa, mọi từ đều thỏa mãn giới hạn nghiêm ngặt. Do đó hai dạng của giới hạn có cùng một miền.

## Lần lượt từng thông điệp

Tại một đỉnh của ngũ giác, một bên nhận đơn giản hơn là đủ. Đỉnh $(c - b, b)$ có tọa độ thứ nhất
$$ c - b = C\Big( \frac{P_1 + P_2}N \Big) - C\Big( \frac{P_2}N \Big) = C\Big( \frac{P_1}{P_2 + N} \Big) . $$ {#eq:mbch-successive}
Đây là dung lượng cho bên gửi 1 khi tín hiệu của bên gửi 2 chỉ là nhiễu thêm vào. Vậy trước hết bên nhận tìm $m_1$ và coi $x_2^n$ là nhiễu. Khi đó bên nhận biết $x_1^n(m_1)$, trừ từ này đi, rồi tìm $m_2$ như thể không có bên gửi 1. Đây là **giải mã lần lượt** (successive decoding).

Với các mã ngẫu nhiên của chứng minh, cách này dùng được cho mọi tốc độ với $R_1 < c - b$ và $R_2 < b$. Bước thứ nhất so sánh $q_2(y_i - x_{1i})$ với $q(y_i)$. Với từ đúng, tổng của $\log \frac{q_2(y_i - x_{1i})}{q(y_i)}$ có trung bình $n (J_3 - J_2)$, và với một từ sai thì @eq:mbch-mean-one đúng khi dùng hai mật độ này. Bước thứ hai là phép thử thứ hai của chứng minh. Các điểm nằm giữa hai đỉnh cần bộ giải mã chung của chứng minh, hoặc chia sẻ thời gian giữa hai đỉnh.

::: example ex:mbch-two-phones (Hai chiếc điện thoại)
Cho $P_1 = P_2 = 10$ và $N = 1$, như trong @fig:mbch-gaussian. Khi đó $a = b = C(10) = 1.730$ và $c = C(20) = 2.196$. Các đỉnh là $(1.730, 0.466)$ và $(0.466, 1.730)$, vì $C(\frac{10}{11}) = 0.466$.

Nếu hai điện thoại thay phiên nhau, mỗi máy một nửa thời gian, thì một máy được dùng công suất 20 trong lượt của mình, vì giới hạn là cho cả từ. Mỗi máy được $\frac12 C(20) = 1.098$, và tổng là 2.196. Đây là tổng lớn nhất của ngũ giác. Nếu phần cứng chỉ cho phép công suất 10 ở mỗi bước thì mỗi máy được $\frac12 C(10) = 0.865$.
:::

::: figure fig:mbch-gaussian {fig=p5-mbch-gaussian width=0.8}
Miền với $P_1 = P_2 = 10$ và $N = 1$. Đường cong cho thấy các cặp có được khi thay phiên nhau, với phần thời gian $\lambda$ cho bên gửi 1. Đường cong này chạm cạnh phía trên tại một điểm. Đường nét đứt cho thấy trường hợp thay phiên nhau với công suất 10 ở mỗi bước.
:::

Khi nào việc thay phiên nhau không làm mất gì? Với phần thời gian $\lambda \in (0, 1)$, bên gửi 1 có công suất $\frac{P_1}\lambda$ trong lượt của mình, và tổng tốc độ là
$$ \lambda \, C\Big( \frac{P_1}{\lambda N} \Big) + (1 - \lambda) \, C\Big( \frac{P_2}{(1 - \lambda) N} \Big) \le C\Big( \frac{P_1 + P_2}N \Big) $$ {#eq:mbch-turns}
theo @prop:jensen-finite. Hàm $C$ lõm ngặt, nên để có dấu bằng thì cần $\frac{P_1}\lambda = \frac{P_2}{1 - \lambda}$, tức là $\lambda = \frac{P_1}{P_1 + P_2}$. Vậy việc thay phiên nhau đạt tổng lớn nhất tại đúng một điểm. Tại điểm này, máy yếu hơn được phần nhỏ hơn của thời gian và của các bit. Còn tại đỉnh ứng với việc thông điệp của máy này được tìm sau cùng, máy này được toàn bộ tốc độ của mình, với cùng tổng đó.

::: check chk:mbch-gaussian-mac
1. Cho $N = 1$, $P_1 = 3$ và $P_2 = 12$. Tìm ba cận và hai đỉnh.
2. Trong @ex:mbch-two-phones, vì sao một điện thoại được dùng gấp đôi công suất của mình trong lượt của mình?
3. Phần đảo dùng tính độc lập của các thông điệp ở đâu?
4. Với các giá trị của câu 1, phần thời gian $\lambda$ nào làm cho việc thay phiên nhau đạt tổng lớn nhất? Khi đó các bên gửi được những tốc độ nào?
:::
