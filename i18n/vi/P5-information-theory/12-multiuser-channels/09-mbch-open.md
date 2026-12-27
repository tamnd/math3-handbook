---
title: "Những gì đã biết và những gì còn mở"
source: content/P5-information-theory/12-multiuser-channels/09-mbch-open.md
source_hash: "711b991a"
translator: agent
reviewed_by: ""
---

Với một bên gửi và một bên nhận, lý thuyết cho một con số, đó là dung lượng. Với ba bên tham gia trở lên, người ta mới chỉ biết miền dung lượng trong một ít trường hợp. Mục cuối này thêm một trường hợp đã giải được, một điều bất ngờ và ba câu hỏi mở.

## Hai bên nhận với nhiễu chuẩn

Bên gửi truyền các số thực $x_1, \ldots, x_n$. Bên nhận ở gần thấy $Y_i = x_i + A_i$, và bên nhận ở xa thấy $Z_i = x_i + B_i$. Các $A_i$ độc lập và có phân phối $\mathcal{N}(0, N_1)$, các $B_i$ độc lập và có phân phối $\mathcal{N}(0, N_2)$, và $0 < N_1 < N_2$. Nhiễu không phụ thuộc vào các thông điệp. Mã phải thỏa mãn $\sum_i x_i(m_1, m_2)^2 \le nP$ với mỗi cặp thông điệp. Đây là một giới hạn cho cả từ. Như trước, $C(t) = \frac12 \log(1 + t)$.

Đây là một kênh quảng bá như trong @sec:mbch-broadcast, với các chữ cái là số thực. Ở đây các đám mây của @sec:mbch-superposition là một tổng. Bên gửi cộng một tín hiệu mạnh cho bên nhận ở xa và một tín hiệu yếu cho bên nhận ở gần, với các phần công suất $1 - \alpha$ và $\alpha$.

::: proposition prop:mbch-gaussian-broadcast (Hai bên nhận với nhiễu chuẩn) {lean="none: chưa có trong Mathlib"}
Với $0 \le \alpha \le 1$, mỗi cặp số $R_1, R_2 \ge 0$ thỏa mãn
$$ R_1 \le C\Big( \frac{\alpha P}{N_1} \Big) , \qquad R_2 \le C\Big( \frac{(1 - \alpha) P}{\alpha P + N_2} \Big) $$ {#eq:mbch-power-split}
thuộc miền dung lượng, đối với sai số trung bình.
:::

::: proof
Miền là tập đóng, và các cận liên tục theo $\alpha$. Vậy cho $0 < \alpha < 1$, và giả sử cả hai bất đẳng thức đều ngặt. Với $\delta > 0$ nhỏ, cho $U$ và $V$ độc lập, mỗi biến được tạo ra từ $k$ dấu cân đối như trong @eq:gchn-sign-sum, với các trung bình bình phương $(1 - \alpha) P - \delta$ và $\alpha P - \delta$. Đặt $X = U + V$. Cho $A$ và $B$ là nhiễu như ở trên, độc lập với $(U, V)$. Theo @lem:mbch-normal-sums, ba số
$$ \begin{aligned} I_1 &= h(V + A) - h(A) , \\ I_2 &= h(X + B) - h(V + B) , \\ I_3 &= h(X + A) - h(A) \end{aligned} $$ {#eq:mbch-three-numbers}
lần lượt gần $C(\frac{\alpha P}{N_1})$, $C(\frac P{N_2}) - C(\frac{\alpha P}{N_2})$ và $C(\frac P{N_1})$ một cách tùy ý, khi $\delta$ nhỏ và $k$ lớn. Giới hạn thứ hai là cận cho $R_2$ trong @eq:mbch-power-split. Giới hạn thứ ba là
$$ C\Big( \frac P{N_1} \Big) = C\Big( \frac{\alpha P}{N_1} \Big) + C\Big( \frac{(1 - \alpha) P}{\alpha P + N_1} \Big) , $$
và số này lớn hơn $R_1 + R_2$, vì $N_1 < N_2$. Vậy ta có thể cố định $\delta$ và $k$ với $I_1 > R_1$, $I_2 > R_2$ và $I_3 > R_1 + R_2$.

*Mã.* Đặt $M_j = \lceil 2^{n R_j} \rceil$. Lấy ngẫu nhiên các từ $u^n(m_2)$ với các chữ cái độc lập có phân phối của $U$, và các từ $v^n(m_1, m_2)$ với các chữ cái độc lập có phân phối của $V$. Các từ mã là $x^n(m_1, m_2) = u^n(m_2) + v^n(m_1, m_2)$.

*Bên nhận ở xa.* Gọi $g_2$ và $q_2$ là các mật độ của $V + B$ và $X + B$. Bên nhận ở xa lấy $m_2$ đầu tiên thỏa mãn
$$ \sum_{i=1}^n \log \frac{g_2(z_i - u_i(m_2))}{q_2(z_i)} > \log M_2 + n \varepsilon . $$ {#eq:mbch-far-test}
Với $m_2$ đúng, các số hạng là độc lập, có trung bình $I_2$ và có phương sai hữu hạn. Một từ sai $u^n(m_2)$ độc lập với $Z^n$. Như trong @eq:mbch-mean-one, trung bình của mỗi thừa số $g_2 / q_2$ là 1, nên tất cả các từ sai cộng lại vượt qua phép thử với xác suất không quá $2^{-n \varepsilon}$.

*Bên nhận ở gần.* Gọi $g_1$ và $q_1$ là các mật độ của $V + A$ và $X + A$. Bên nhận ở gần lấy cặp $(m_1, m_2)$ đầu tiên thỏa mãn
$$ \sum_i \log \frac{\varphi_{N_1}(y_i - x_i)}{g_1(y_i - u_i)} > \log M_1 + n \varepsilon , \qquad \sum_i \log \frac{\varphi_{N_1}(y_i - x_i)}{q_1(y_i)} > \log (M_1 M_2) + n \varepsilon . $$ {#eq:mbch-near-tests}
Cặp đúng vượt qua với một xác suất dần tới 1, vì $I_1 > R_1$ và $I_3 > R_1 + R_2$. Nếu chỉ $m_1$ sai thì từ $v^n$ độc lập với $(u^n, y^n)$, và phép thử thứ nhất chặn từ này. Nếu $m_2$ sai thì từ $x^n$ độc lập với $y^n$, và phép thử thứ hai chặn từ này. Đây là cách đếm của @thm:mbch-gaussian-mac.

*Công suất.* Trung bình bình phương của một chữ cái của $x^n$ là $P - 2 \delta$. Vậy một từ vi phạm giới hạn với một xác suất dần tới 0. Như trong @sec:mbch-gaussian-mac, ta tính sai số của các cặp thông điệp như vậy là 1, chọn một bảng không tệ hơn trung bình, và thay các từ vượt quá giới hạn bằng từ gồm toàn số 0. Các bên nhận vẫn dùng các từ cũ trong các phép thử của mình.
:::

::: example ex:mbch-power-split (Một điện thoại ở gần và một điện thoại ở xa)
Cho $P = 10$, $N_1 = 1$ và $N_2 = 5$. Hai dung lượng là $C(10) = 1.730$ và $C(2) = 0.792$. Với $\alpha = 0.2$, điện thoại ở gần được $C(2) = 0.792$, và điện thoại ở xa được $C(\frac87) = 0.550$. Khi thay phiên nhau với công suất 10 ở mỗi bước, điện thoại ở xa chỉ được 0.429, nếu điện thoại ở gần được 0.792. Nếu trong mỗi lượt ta dùng thêm công suất mà lượt kia tiết kiệm được, như trong @ex:mbch-two-phones, thì điện thoại ở xa được nhiều nhất 0.443.
:::

Các cặp của mệnh đề là toàn bộ miền [@bergmans1974; @elgamalkim2010]. Ta phát biểu điều này mà không chứng minh. Chứng minh của phần đảo dùng bất đẳng thức công suất entropy cho các vectơ, và tập sách này không có bất đẳng thức đó.

## Phản hồi giúp ích cho hai bên gửi

Với một bên gửi, phản hồi không làm tăng dung lượng (@thm:cnvs-feedback). Năm 1975, Gaarder và Wolf phát hiện rằng điều này không còn đúng với hai bên gửi [@gaarderwolf1975]. Sau đây là cách làm của họ cho kênh cộng.

::: example ex:mbch-feedback (Kênh cộng có phản hồi)
Giả sử sau mỗi bước, cả hai bên gửi đều thấy đầu ra. Mỗi bên có $k$ bit cân đối. Trong $k$ bước đầu tiên, họ gửi nguyên các bit của mình. Nếu tổng là 0 hoặc 2, bên nhận biết cả hai bit. Gọi $S$ là số bước có tổng bằng 1. Tại các vị trí này, bên nhận chỉ biết rằng hai bit khác nhau.

Từ phản hồi, mỗi bên gửi tìm được các bit của bên kia. Vậy bây giờ cả hai đều biết các bit của Anna tại $S$ vị trí đó. Họ hành động như một bên gửi duy nhất có thể tạo ra bất kỳ tổng nào trong ba tổng 0, 1 và 2 theo ý mình, và họ gửi $S$ bit này với $\log 3 = 1.585$ bit cho mỗi bước mà không có sai số nào.

Cố định $\varepsilon > 0$ nhỏ và dùng $\lceil (\frac12 + \varepsilon) k / \log 3 \rceil$ bước cho việc này. Trung bình của $S$ là $\frac k2$, nên theo @thm:chebyshev-inequality, xác suất để $S > (\frac12 + \varepsilon) k$ dần tới 0. Khi $k \to \infty$ và $\varepsilon \to 0$, mỗi tốc độ đến gần
$$ \frac1{1 + \frac1{2 \log 3}} = 0.760 . $$ {#eq:mbch-feedback-rate}
Tổng 1.520 lớn hơn 1.5, là tổng lớn nhất khi không có phản hồi (@ex:mbch-adder-region).
:::

Phản hồi không làm cho kênh tốt hơn. Phản hồi cho phép các bên gửi phối hợp với nhau. Với hai bên nhận, phản hồi cũng có thể giúp ích [@elgamalkim2010], nhưng không giúp gì nếu kênh là suy giảm vật lý (@exr:mbch-feedback-degraded).

## Ba câu hỏi mở

Mọi câu ở đây mô tả tình hình vào ngày 27 tháng 12 năm 2026. Các bản thảo được nêu dưới đây chưa qua phản biện, và ta không dùng chúng.

*Hai bên nhận trong trường hợp tổng quát.* Các sách không có công thức nào đã được chứng minh cho miền của một kênh quảng bá bất kỳ. Năm 1979, Katalin Marton đưa ra một tập các cặp đạt được, và tập này chứa các cặp có được từ các đám mây [@marton1979]. Một cuốn sách năm 2011 để ngỏ câu hỏi tập này có phải là toàn bộ miền không [@elgamalkim2011]. Một bản thảo tháng 8 năm 2026 khẳng định rằng với một số kênh, miền lớn hơn hẳn tập này [@huangliu2026]. Một bản thảo tháng 12 năm 2026 khẳng định có một công thức cho miền của một kênh quảng bá bất kỳ [@saleksmith2026].

*Một bên trợ giúp trên đường đi.* Trong kênh chuyển tiếp, một trạm thứ ba nghe bên gửi và giúp bên nhận. Edward van der Meulen đưa ra kênh này vào năm 1971 [@vandermeulen1971]. Năm 1979, Thomas Cover và Abbas El Gamal tìm được dung lượng cho các kênh chuyển tiếp suy giảm và đưa ra các cận tổng quát [@covergamal1979]. Trong trường hợp tổng quát, người ta chưa biết dung lượng. Một bản thảo tháng 9 năm 2026 đưa ra một phản ví dụ cho một công thức đã được đề xuất [@shiu2026].

*Hai cặp gây nhiễu cho nhau.* Trong kênh giao thoa, mỗi bên trong hai bên gửi có một bên nhận riêng, và mỗi bên nhận cũng nghe thấy bên gửi không phải của mình. Phương pháp mã hóa tổng quát tốt nhất đã biết là phương pháp của Te Sun Han và Kingo Kobayashi năm 1981 [@hankobayashi1981; @elgamalkim2010]. Năm 2015, Chandra Nair, Lingxiao Xia và Mehdi Yazdanpanah chỉ ra rằng với một số kênh, phương pháp này không đạt tới toàn bộ miền [@nairxia2015]. Với nhiễu chuẩn, một bản thảo được đăng lần đầu vào tháng 1 năm 2025 và được sửa lần cuối vào tháng 11 năm 2026 khẳng định rằng phương pháp này là tối ưu nếu sự giao thoa yếu [@khandani2025].

::: check chk:mbch-open
1. Cho $P = 10$, $N_1 = 1$, $N_2 = 5$ và $\alpha = 0.5$. @prop:mbch-gaussian-broadcast cho cặp tốc độ nào?
2. Trong @eq:mbch-far-test, vì sao $g_2$ không phải là một mật độ chuẩn?
3. Trong @ex:mbch-feedback, bên nhận biết gì sau $k$ bước đầu tiên, và còn thiếu gì?
4. Phần đảo cho hai bên nhận với nhiễu chuẩn có được chứng minh trong chương này không?
:::
