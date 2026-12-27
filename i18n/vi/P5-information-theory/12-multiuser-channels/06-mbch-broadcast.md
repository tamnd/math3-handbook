---
title: "Một bên gửi và hai bên nhận"
source: content/P5-information-theory/12-multiuser-channels/06-mbch-broadcast.md
source_hash: "f135109c"
translator: agent
reviewed_by: ""
---

Bây giờ ta đảo chiều các mũi tên. Một máy phát gửi, và hai bên nhận nghe cùng một tín hiệu. Bên nhận ở gần nghe rõ, bên nhận ở xa nghe kém. Mỗi bên đợi thông điệp của riêng mình. Bên gửi có thể nói được bao nhiêu với cả hai cùng một lúc?

::: definition def:mbch-broadcast (Kênh quảng bá) {lean="none: chưa có trong Mathlib"}
Một **kênh quảng bá** rời rạc không nhớ là một bảng $W(y, z \mid x) \ge 0$ sao cho $\sum_{y, z} W(y, z \mid x) = 1$ với mỗi $x \in \mathcal{X}$. Khi biết một từ đầu vào $x^n$, các cặp $(Y_i, Z_i)$ là độc lập, và $(Y_i, Z_i)$ có phân phối $W(\cdot \mid x_i)$. Bên nhận 1 thấy $Y^n$, và bên nhận 2 thấy $Z^n$.

Một mã $(n, M_1, M_2)$ có một từ $x^n(m_1, m_2)$ cho mỗi cặp thông điệp, một bộ giải mã tạo ra $\hat m_1$ từ $Y^n$, và một bộ giải mã tạo ra $\hat m_2$ từ $Z^n$. Một bộ giải mã có thể bỏ cuộc với giá trị 0. Các thông điệp độc lập và có phân phối đều, và sai số trung bình là $e = \mathbb{P}(\hat m_1 \ne m_1 \text{ hoặc } \hat m_2 \ne m_2)$. Các cặp đạt được và *miền dung lượng* được định nghĩa như trong @def:mbch-mac.
:::

Ở đây bên gửi biết cả hai thông điệp, nên từ được gửi có thể phụ thuộc vào cả hai. Các bên nhận không nói chuyện với nhau. Như trước, ta luôn có thể chia sẻ thời gian giữa các mã: nếu hai cặp đạt được thì mỗi trung bình của chúng thuộc miền. Vậy miền này lồi.

::: example ex:mbch-same-receiver (Hai bên nhận như nhau)
Cho $Z = Y$, và gọi $C$ là dung lượng của kênh đến $Y$. Mỗi bên nhận có thể dùng bộ giải mã của bên kia. Vậy có thể đọc cả hai thông điệp từ $Y^n$ với sai số $e$, và ta được một mã cho một bên nhận, trong đó các cặp là $M_1 M_2$ thông điệp. Thêm một bên gửi thứ hai chỉ có một chữ cái. Khi đó @thm:mbch-mac-converse cho $R_1 + R_2 \le C$ với mỗi cặp đạt được. Việc thay phiên nhau đạt tới mỗi cặp có $R_1 + R_2 < C$, và miền là một tam giác.
:::

Trong trường hợp tổng quát, gọi $C_1$ và $C_2$ là các dung lượng của hai kênh đến $Y$ và đến $Z$. Khi thay phiên nhau, ta được mọi cặp nằm dưới đoạn thẳng từ $(C_1, 0)$ đến $(0, C_2)$. Ta sẽ thấy rằng với hai kênh nhị phân đối xứng có nhiễu khác nhau, có thể làm được nhiều hơn. Với hai kênh xóa thì không thể (@exr:mbch-erasure-receivers).

## Chỉ hai kênh biên là quan trọng

::: proposition prop:mbch-marginals (Phân phối đồng thời của nhiễu không quan trọng) {lean="none: chưa có trong Mathlib"}
Cho $W$ và $W'$ là hai kênh quảng bá có cùng các kênh biên, tức là $\sum_z W(y, z \mid x) = \sum_z W'(y, z \mid x)$ và $\sum_y W(y, z \mid x) = \sum_y W'(y, z \mid x)$ với mọi $x, y, z$. Khi đó hai kênh này có cùng một miền dung lượng.
:::

::: proof
Dùng một mã cho cả hai kênh. Đặt $e_1 = \mathbb{P}(\hat m_1 \ne m_1)$ và $e_2 = \mathbb{P}(\hat m_2 \ne m_2)$. Số $e_1$ chỉ phụ thuộc vào phân phối của $Y^n$ ứng với mỗi từ đầu vào. Phân phối này là tích của các phân phối $\sum_z W(y_i, z \mid x_i)$, nên $e_1$ là như nhau đối với $W$ và $W'$. Với $e_2$ cũng vậy. Và
$$ \max(e_1, e_2) \le e \le e_1 + e_2 $$ {#eq:mbch-two-errors}
theo cận hợp. Vậy $e$ dần tới 0 đối với kênh này khi và chỉ khi điều đó cũng đúng đối với kênh kia.
:::

## Khi một bên nhận là một bản sao có nhiễu của bên kia

::: definition def:mbch-degraded (Kênh quảng bá suy giảm) {lean="none: chưa có trong Mathlib"}
Một kênh quảng bá là *suy giảm vật lý* nếu có một kênh $V(z \mid y)$ với
$$ W(y, z \mid x) = W_1(y \mid x) \, V(z \mid y) \qquad \text{với mọi } x, y, z , $$ {#eq:mbch-physically}
trong đó $W_1$ là kênh biên ứng với $Y$. Kênh này là một **kênh quảng bá suy giảm** (degraded broadcast channel) nếu các kênh biên $W_1$ và $W_2$ của kênh thỏa mãn điều kiện yếu hơn
$$ W_2(z \mid x) = \sum_y W_1(y \mid x) \, V(z \mid y) \qquad \text{với mọi } x, z $$ {#eq:mbch-degraded}
với một kênh $V$ nào đó. Khi đó bên nhận 1 được gọi là bên nhận *mạnh* và bên nhận 2 được gọi là bên nhận *yếu*.
:::

Nhiều sách gọi khái niệm thứ hai là “suy giảm ngẫu nhiên”. Trong một kênh suy giảm vật lý, $X \to Y \to Z$ là một bộ ba Markov với mỗi phân phối của $X$. Bên nhận ở xa nhận được một bản sao của những gì bên nhận ở gần nhận được, với nhiễu thêm vào. Trong một kênh suy giảm, điều này chỉ đúng với các xác suất: các nhiễu thật có thể phụ thuộc vào nhau theo bất kỳ cách nào. Theo @prop:mbch-marginals, miền không phân biệt được hai trường hợp. Vậy với mỗi kênh suy giảm, ta có thể giả sử, và từ nay sẽ giả sử, rằng kênh đó là suy giảm vật lý. @fig:mbch-broadcast cho thấy bước này.

::: figure fig:mbch-broadcast {fig=p5-mbch-broadcast width=1.0 panels=2}
Bên trái: một kênh quảng bá với một bên gửi và hai bên nhận. Bên phải: kênh suy giảm vật lý có cùng các kênh biên. Đầu ra yếu $Z$ được tạo ra từ $Y$ bởi một kênh thứ hai $V$.
:::

::: example ex:mbch-two-bsc (Hai kênh nhị phân đối xứng)
Cho các kênh đến $Y$ và $Z$ là các kênh nhị phân đối xứng với các nhiễu $p_1$ và $p_2$, trong đó $0 \le p_1 < p_2 < \frac12$. Hai kênh nối tiếp nhau thuộc loại này, với các nhiễu $p_1$ và $q$, hoạt động như một kênh với nhiễu $p_1 * q$. Theo @eq:mutu-star, phương trình $p_1 * q = p_2$ có nghĩa là $(1 - 2 p_1)(1 - 2q) = 1 - 2 p_2$. Nghiệm của phương trình này,
$$ q = \frac{p_2 - p_1}{1 - 2 p_1} $$ {#eq:mbch-extra-noise}
nằm trong $(0, \frac12)$. Vậy cặp kênh này là suy giảm. Với $p_1 = 0.05$ và $p_2 = 0.2$, nhiễu thêm vào là $q = \frac16$.

Trong thực tế, hai nhiễu có thể độc lập, hoặc thậm chí trùng nhau tại nhiều vị trí. Miền là như nhau trong mọi trường hợp này.
:::

::: example ex:mbch-not-degraded (Hai bên nhận nghe những điều khác nhau)
Cho đầu vào là một cặp bit $x = (x', x'')$. Bên nhận 1 thấy $x'$ và bên nhận 2 thấy $x''$, không có nhiễu. Không bên nhận nào là một bản sao có nhiễu của bên kia. Miền là toàn bộ hình vuông $0 \le R_1, R_2 \le 1$.
:::

::: check chk:mbch-broadcast
1. Vì sao $e \le e_1 + e_2$? Số $e$ có thể nhỏ hơn tổng này đến mức nào?
2. Cho $Z = Y$. Kênh này có suy giảm vật lý không? Kênh $V$ là gì?
3. Các kênh đến $Y$ và $Z$ là các kênh nhị phân đối xứng với $p_1 = 0.1$ và $p_2 = 0.26$. Tìm $q$.
4. Trong @ex:mbch-not-degraded, vì sao @eq:mbch-degraded sai với mỗi $V$?
:::
