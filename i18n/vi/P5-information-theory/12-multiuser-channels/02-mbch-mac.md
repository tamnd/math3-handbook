---
title: "Kênh đa truy nhập"
source: content/P5-information-theory/12-multiuser-channels/02-mbch-mac.md
source_hash: "34bc5afd"
translator: agent
reviewed_by: ""
---

Trong chương này mọi bảng chữ cái đều hữu hạn và khác rỗng, trừ khi một mục nói khác đi. Một kênh có hai bên gửi có một hàng xác suất cho mỗi *cặp* chữ cái.

::: definition def:mbch-mac (Kênh đa truy nhập, miền dung lượng) {lean="none: chưa có trong Mathlib"}
Một **kênh đa truy nhập** rời rạc không nhớ là một bảng $W(y \mid x_1, x_2) \ge 0$ sao cho $\sum_y W(y \mid x_1, x_2) = 1$ với mọi $x_1 \in \mathcal{X}_1$ và $x_2 \in \mathcal{X}_2$. Khi biết hai từ đầu vào có độ dài $n$, thì $n$ đầu ra là độc lập, và $Y_i$ có phân phối $W(\cdot \mid x_{1i}, x_{2i})$.

Một mã $(n, M_1, M_2)$ có một từ $x_1^n(m_1)$ cho mỗi $m_1 \in \{1, \ldots, M_1\}$, một từ $x_2^n(m_2)$ cho mỗi $m_2 \in \{1, \ldots, M_2\}$, và một bộ giải mã gán cho mỗi $y^n$ một cặp số $(\hat m_1, \hat m_2)$. Bộ giải mã cũng có thể bỏ cuộc, và ta viết điều đó bằng cặp $(0, 0)$. Các thông điệp $m_1$ và $m_2$ độc lập và có phân phối đều. *Sai số trung bình* của mã là
$$ e = \mathbb{P}\big( (\hat m_1, \hat m_2) \ne (m_1, m_2) \big) . $$ {#eq:mbch-average-error}

Một cặp $(R_1, R_2)$ với $R_1, R_2 \ge 0$ là *đạt được* nếu với mỗi $n \ge 1$ có một mã $(n, M_1, M_2)$ với $M_1 \ge 2^{n R_1}$ và $M_2 \ge 2^{n R_2}$, sao cho các sai số trung bình dần tới 0 khi $n \to \infty$. **Miền dung lượng** là bao đóng của tập các cặp đạt được.
:::

Các số $M_1$, $M_2$ và các mã phụ thuộc vào $n$. Chỉ cần có các mã cho mọi $n$ đủ lớn, vì với hữu hạn số $n$ thì mã nào cũng được. Bên gửi 1 không biết $m_2$, và bên gửi 2 không biết $m_1$. Vì vậy mỗi danh sách trong hai danh sách từ chỉ có một số làm chỉ số. Do đó hai đầu vào $x_1^n(m_1)$ và $x_2^n(m_2)$ là hai từ ngẫu nhiên độc lập. Cả chương xoay quanh điều này.

Nếu $(R_1, R_2)$ đạt được thì mỗi cặp $(R_1', R_2')$ với $0 \le R_1' \le R_1$ và $0 \le R_2' \le R_2$ cũng đạt được, với cùng các mã đó. Vậy cùng với mỗi điểm, miền chứa toàn bộ hình chữ nhật giữa điểm này và các trục.

## Ngũ giác

Cho $X_1$ và $X_2$ độc lập với các phân phối $p_1$ và $p_2$ nào đó, và gọi $Y$ là đầu ra. Có ba số ứng với chúng:
$$ a = I(X_1; Y \mid X_2) , \qquad b = I(X_2; Y \mid X_1) , \qquad c = I(X_1, X_2; Y) . $$ {#eq:mbch-three-bounds}
Số $a$ là những gì đầu ra cho biết về $X_1$ khi đã biết $X_2$. Vậy nếu có một người tốt bụng hét $X_2$ vào tai bên nhận, thì còn lại $a$ bit cho bên gửi 1. Số $c$ là những gì đầu ra cho biết về cả hai chữ cái cùng nhau. Điều này gợi ý ba cận cho các tốc độ, và ba cận đó cắt ra một ngũ giác trong mặt phẳng.

::: lemma lem:mbch-pentagon (Ngũ giác) {lean="none: Mathlib có khái niệm bao lồi, nhưng không có phát biểu này"}
1. Với $X_1$ và $X_2$ độc lập, các số trong @eq:mbch-three-bounds thỏa mãn
$$ \max(a, b) \le c \le a + b . $$ {#eq:mbch-three-order}
2. Cho $a, b, c \ge 0$ là các số bất kỳ thỏa mãn @eq:mbch-three-order, và gọi $\mathcal{P}(a, b, c)$ là tập mọi điểm $(r_1, r_2)$ với
$$ 0 \le r_1 \le a , \qquad 0 \le r_2 \le b , \qquad r_1 + r_2 \le c . $$ {#eq:mbch-pentagon}
Khi đó $\mathcal{P}(a, b, c)$ là bao lồi của năm điểm $(0, 0)$, $(a, 0)$, $(a, c - a)$, $(c - b, b)$ và $(0, b)$.
3. Với $i = 1, \ldots, k$, giả sử $a_i, b_i, c_i \ge 0$ thỏa mãn @eq:mbch-three-order, và giả sử các số $\lambda_i \ge 0$ có tổng bằng 1. Khi đó mỗi điểm của $\mathcal{P}\big( \sum_i \lambda_i a_i, \sum_i \lambda_i b_i, \sum_i \lambda_i c_i \big)$ có dạng $\sum_i \lambda_i q_i$ với các điểm $q_i \in \mathcal{P}(a_i, b_i, c_i)$.
:::

::: proof
*Phần 1.* Theo @thm:mutu-chain-rule với cả hai thứ tự,
$$ c = I(X_2; Y) + a = I(X_1; Y) + b . $$ {#eq:mbch-corner-chain}
Vậy $c \ge a$ và $c \ge b$. Vì $X_1$ và $X_2$ độc lập, nên @eq:mutu-independent-condition cho $I(X_2; Y) \le I(X_2; Y \mid X_1) = b$. Do đó $c \le a + b$.

*Phần 2.* Năm điểm này thỏa mãn @eq:mbch-pentagon: ta dùng $0 \le c - a \le b$ và $0 \le c - b \le a$. Tập này lồi, nên chứa bao lồi của năm điểm. Bây giờ lấy một điểm $(r_1, r_2)$ của tập. Nếu $r_1 \le c - b$ thì điểm này nằm trong hình chữ nhật có các đỉnh $(0, 0)$, $(c - b, 0)$, $(c - b, b)$ và $(0, b)$. Đỉnh thứ hai nằm giữa $(0, 0)$ và $(a, 0)$. Nếu $r_1 > c - b$ thì $0 \le r_2 \le c - r_1$, nên điểm này nằm giữa $(r_1, 0)$ và $(r_1, c - r_1)$. Điểm thứ nhất trong hai điểm này nằm giữa $(0, 0)$ và $(a, 0)$. Điểm thứ hai có tổng $c$ và nằm giữa $(c - b, b)$ và $(a, c - a)$.

*Phần 3.* Đặt $a = \sum_i \lambda_i a_i$, và định nghĩa $b$ và $c$ theo cùng cách đó. Theo phần 2, một điểm $r$ của $\mathcal{P}(a, b, c)$ là một trung bình $\sum_{j=1}^5 t_j v_j$ của năm đỉnh $v_j$, với các trọng số $t_j \ge 0$ có tổng bằng 1. Mỗi đỉnh phụ thuộc tuyến tính vào $(a, b, c)$. Vậy $v_j = \sum_i \lambda_i v_{ij}$, trong đó $v_{ij}$ là đỉnh tương ứng của $\mathcal{P}(a_i, b_i, c_i)$. Đặt $q_i = \sum_j t_j v_{ij}$. Khi đó $q_i \in \mathcal{P}(a_i, b_i, c_i)$ và $\sum_i \lambda_i q_i = r$.
:::

Theo @eq:mbch-corner-chain, hai đỉnh phía trên là
$$ \big( I(X_1; Y \mid X_2), \; I(X_2; Y) \big) \qquad \text{và} \qquad \big( I(X_1; Y), \; I(X_2; Y \mid X_1) \big) . $$ {#eq:mbch-corners}
Tại đỉnh thứ nhất, bên gửi 2 chỉ có tốc độ mà bên này sẽ có nếu $X_1$ hoàn toàn là nhiễu. Bên gửi 1 có toàn bộ tốc độ, như thể đã biết $X_2$. @fig:mbch-pentagon cho thấy hai đỉnh này.

::: figure fig:mbch-pentagon {fig=p5-mbch-pentagon width=0.8}
Ngũ giác của tổng của hai bit, với các đầu vào độc lập và cân đối. Ba cận là 1, 1 và 1.5. Hai đỉnh được đánh dấu là $(1, \frac12)$ và $(\frac12, 1)$. Đường nét đứt nối hai đầu ứng với hai kế hoạch trong đó chỉ có một bên gửi nói.
:::

::: example ex:mbch-adder (Kênh cộng)
Với $Y = X_1 + X_2$ và các bit độc lập, cân đối, ta có $a = H(Y \mid X_2) = H(X_1) = 1$, và tương tự $b = 1$. Ngoài ra $c = H(Y) = 1.5$ theo @ex:mutu-two-bits. Các đỉnh là $(1, \frac12)$ và $(\frac12, 1)$.

Đỉnh $(1, \frac12)$ có một ý nghĩa đơn giản. Đối với các bit của Ben, các bit cân đối của Anna là nhiễu. Các tổng 0 và 2 cho thấy bit của Ben, còn tổng 1 che giấu bit này. Vậy Ben có một kênh xóa với nhiễu $\frac12$ và dung lượng $\frac12$. Khi đã biết từ của Ben, bên nhận trừ từ đó đi và đọc các bit của Anna mà không có sai số nào.
:::

::: example ex:mbch-two-erasures (Hai bên gửi không gặp nhau)
Cho đầu ra là một cặp $Y = (Y_1, Y_2)$, trong đó $Y_1$ được tạo ra từ $x_1$ qua một kênh xóa với nhiễu 0.3, và $Y_2$ được tạo ra từ $x_2$ qua một kênh xóa khác với nhiễu 0.5. Hai nhiễu là độc lập. Với các bit cân đối, các cận là $a = 0.7$, $b = 0.5$ và $c = 1.2$. Vậy $c = a + b$, hai đỉnh phía trên là cùng một điểm $(0.7, 0.5)$, và ngũ giác là một hình chữ nhật.
:::

## Miền

Mỗi cặp phân phối đầu vào cho một ngũ giác. Các phân phối khác cho các ngũ giác khác, và không nhất thiết có một ngũ giác chứa tất cả các ngũ giác còn lại. Nếu có thể đạt tới hai điểm thì cũng có thể đạt tới một trung bình của hai điểm đó: dùng mã thứ nhất trên một phần các vị trí và mã thứ hai trên phần còn lại. Đây là **chia sẻ thời gian** (time sharing). Vậy tập sau đây là một ứng viên tự nhiên cho miền dung lượng.

Gọi $\mathcal{R}$ là bao lồi của hợp của mọi ngũ giác $\mathcal{P}(a, b, c)$ ứng với các cặp phân phối $(p_1, p_2)$ theo @eq:mbch-three-bounds. @fig:mbch-hull cho thấy bao lồi thêm vào những gì.

::: figure fig:mbch-hull {fig=p5-mbch-hull width=0.75}
Hai ngũ giác cho kênh của @ex:mbch-clash, với các xác suất đầu vào $(0.5, 0.1)$ và $(0.1, 0.5)$ của chữ cái 1. Phần nhạt màu thuộc bao lồi của hai ngũ giác và không thuộc ngũ giác nào trong hai ngũ giác đó. Đường nét đứt là $R_1 + R_2 = 1$.
:::

::: proposition prop:mbch-region-compact (Tập này compact) {lean="none: Mathlib có kết quả này cho bao lồi của một tập hữu hạn"}
Tập $\mathcal{R}$ là compact, và mỗi điểm của tập là trung bình của nhiều nhất ba điểm của các ngũ giác.
:::

::: proof
*Ba điểm là đủ.* Cho $r = \sum_{i=1}^k t_i q_i$ với $k \ge 4$, trong đó mọi trọng số $t_i > 0$, các trọng số có tổng bằng 1, và các $q_i$ là các điểm của mặt phẳng. Ba phương trình tuyến tính $\sum_i s_i = 0$ và $\sum_i s_i q_i = 0$ có $k$ ẩn, nên có một nghiệm khác 0. Có một $s_i$ nào đó dương. Gọi $\theta$ là thương $\frac{t_i}{s_i}$ nhỏ nhất với $s_i > 0$. Khi đó các trọng số $t_i - \theta s_i$ không âm, có tổng bằng 1 và cho cùng điểm $r$, và một trong các trọng số này bằng 0. Lặp lại việc này cho đến khi còn lại ba điểm.

*Hợp $K$ của các ngũ giác là compact.* Theo phần 2 của @lem:mbch-pentagon, một điểm của $K$ là một trung bình của năm đỉnh. Vậy $K$ là ảnh của tập mọi bộ ba $(p_1, p_2, t)$, trong đó $t$ là một phân phối trên năm chữ cái. Tập này đóng và bị chặn trong một không gian $\mathbb{R}^m$ nào đó, nên compact theo @thm:cpt-heine-borel. Các số $a$, $b$ và $c$ là các tổng và hiệu của các entropy của những phân phối phụ thuộc liên tục vào $(p_1, p_2)$. Vậy chúng liên tục, như trong chứng minh của @prop:mutu-continuous, và ánh xạ này liên tục. Do đó $K$ compact theo @thm:mcont-compact-image.

*Bao lồi.* Bao lồi là ảnh của tập compact gồm mọi bộ $(t, q_1, q_2, q_3)$, với $t$ là một phân phối trên ba chữ cái và $q_i \in K$, qua ánh xạ liên tục $\sum_i t_i q_i$.
:::

Hai mục tiếp theo chứng minh rằng $\mathcal{R}$ là miền dung lượng. Trước hết ta chỉ ra rằng có thể đạt tới mỗi điểm của $\mathcal{R}$.

::: example ex:mbch-clash (Một va chạm)
Hai bit đi vào. Đầu ra là $\max(x_1, x_2)$, trừ trường hợp $x_1 = x_2 = 1$: khi đó hai tín hiệu va chạm, và đầu ra là một đồng xu cân đối. Gọi $\alpha$ và $\beta$ là các xác suất của chữ cái 1. Khi đó $c = H(Y) - \alpha \beta$. Vậy luôn có $c \le 1$, và để $c = 1$ thì cần $\alpha \beta = 0$. Khi đó một bên gửi im lặng, và tốc độ của bên này bằng 0.

Vậy không ngũ giác nào có một điểm với $r_1 + r_2 = 1$ và hai tốc độ dương. Các điểm $(1, 0)$ và $(0, 1)$ thì thuộc các ngũ giác, ứng với $(\alpha, \beta) = (\frac12, 0)$ và $(0, \frac12)$. Do đó $\mathcal{R}$ là toàn bộ tam giác $r_1 + r_2 \le 1$, và mỗi điểm trên cạnh phía trên của tam giác, nằm giữa hai đầu mút, đều cần chia sẻ thời gian.
:::

::: check chk:mbch-mac
1. Trong một mã cho kênh cộng, bên gửi 2 có $M_2 = 1$. Tốc độ $R_2$ bằng bao nhiêu, và $R_1$ có thể lớn đến đâu?
2. Cận nào trong ba cận của @eq:mbch-three-order cần giả thiết $X_1$ và $X_2$ độc lập? Tìm chỗ dùng giả thiết này trong chứng minh.
3. Cho $a = 0.6$, $b = 0.4$ và $c = 0.7$. Viết ra năm đỉnh.
4. Cho $X_1 = X_2$ là cùng một bit cân đối, và $Y = X_1$. Tính $a$, $b$ và $c$. Điều gì không ổn?
:::
