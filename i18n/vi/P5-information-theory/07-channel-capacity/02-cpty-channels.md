---
title: "Kênh"
source: content/P5-information-theory/07-channel-capacity/02-cpty-channels.md
source_hash: "1c4609e1"
translator: agent
reviewed_by: ""
---

Một kênh $W$ từ $\mathcal{X}$ đến $\mathcal{Y}$ là một ma trận. Ma trận có một hàng cho mỗi đầu vào $x$ và một cột cho mỗi đầu ra $y$, và phần tử tương ứng là $W(y \mid x)$. Mỗi hàng là một phân phối, nên các phần tử của hàng ít nhất bằng 0 và có tổng bằng 1. Các cột không nhất thiết có tổng bằng 1.

::: definition def:cpty-dmc (Kênh rời rạc không nhớ) {lean="none: chưa có trong Mathlib"}
Cho $W$ là một kênh từ $\mathcal{X}$ đến $\mathcal{Y}$, trong đó cả hai bảng chữ cái đều hữu hạn. **Kênh rời rạc không nhớ** $W$ biến một từ đầu vào $x^n$ thành một từ đầu ra $y^n$ với xác suất
$$ W^n(y^n \mid x^n) = \prod_{i=1}^n W(y_i \mid x_i) , \qquad n \ge 1 . $$ {#eq:cpty-memoryless}
:::

Từ “rời rạc” nói rằng các bảng chữ cái là hữu hạn, và từ “không nhớ” nói rằng nhiễu xử lý riêng từng chữ cái. Với một từ $x^n$ cố định, các tích trong @eq:cpty-memoryless có tổng theo mọi $y^n$ bằng 1, vì tổng này tách thành tích của $n$ tổng, mỗi tổng theo một chữ cái. Vậy $W^n$ lại là một kênh, từ $\mathcal{X}^n$ đến $\mathcal{Y}^n$.

::: example ex:cpty-four (Bốn kênh)
1. *Kênh nhị phân đối xứng* với nhiễu $\varepsilon$ đảo một bit với xác suất $\varepsilon$.
2. *Kênh xóa nhị phân* với xác suất $\alpha$ biến một bit thành ký hiệu ? với xác suất $\alpha$, và trong trường hợp ngược lại thì bit đến nơi. Bên đọc thấy được một bit bị mất ở vị trí nào.
3. *Kênh thứ ba*, **kênh Z**, với sai số $\alpha$, luôn gửi 0 thành 0, và gửi 1 thành 0 với xác suất $\alpha$.
4. *Máy chữ* có bảng chữ cái $\{0, 1, \ldots, 25\}$, và hàng của $x$ có phần tử $\frac12$ tại $x$ và tại $x + 1$ modulo 26.

Ba kênh đầu tiên có các ma trận
$$ \begin{pmatrix} 1 - \varepsilon & \varepsilon \\ \varepsilon & 1 - \varepsilon \end{pmatrix} , \qquad \begin{pmatrix} 1 - \alpha & \alpha & 0 \\ 0 & \alpha & 1 - \alpha \end{pmatrix} , \qquad \begin{pmatrix} 1 & 0 \\ \alpha & 1 - \alpha \end{pmatrix} , $$
trong đó các cột của ma trận thứ hai ứng với các đầu ra 0, ? và 1.
:::

@fig:cpty-channels cho thấy ba kênh đầu tiên. Một ô nhớ có thể mất điện tích nhưng không bao giờ nhận thêm điện tích thì hoạt động như kênh Z. Ma trận cũng cho phân phối đầu ra: $pW$ là vectơ hàng $p$ nhân với ma trận.

::: figure fig:cpty-channels {fig=p5-cpty-channels width=1.0 panels=3}
Ba kênh có hai đầu vào. Các đầu vào ở bên trái và các đầu ra ở bên phải, và mỗi mũi tên mang xác suất của nó. Bên trái: kênh nhị phân đối xứng. Ở giữa: kênh xóa. Bên phải: kênh Z, có ba mũi tên tạo thành chữ Z.
:::

## Những gì định nghĩa loại trừ

Một kênh có nhớ có thể trông giống như một kênh không nhớ nếu bạn chỉ thử một chữ cái.

::: example ex:cpty-one-noise (Một nhiễu chung cho mọi chữ cái)
Tự nhiên tung một đồng xu cân đối $Z$ với các giá trị 0 và 1, rồi giữ nguyên kết quả. Sau đó mỗi bit $x_i$ đến nơi thành $y_i = x_i + Z$ modulo 2. Với một chữ cái, đây là kênh nhị phân đối xứng với nhiễu $\frac12$, và đầu ra không nói gì về đầu vào.

Với $n$ chữ cái, kênh này khác xa $W^n$. Bên gửi đặt $x_1 = 0$. Khi đó $y_1 = Z$ cho bên đọc biết nhiễu, và $n - 1$ bit còn lại đến nơi không có sai số.
:::

Vậy ma trận của một lần dùng không cho biết kênh xử lý các từ như thế nào. Trong cuốn sách này, cụm từ “$n$ lần dùng $W$” luôn có nghĩa là @eq:cpty-memoryless.

Điểm thứ hai nói về bên gửi. Trong @eq:cpty-memoryless, cả từ $x^n$ được chọn trước, và nhiễu tác động sau đó. Nếu $X^n$ là một từ ngẫu nhiên và đầu ra có phân phối $W^n(\cdot \mid x^n)$ khi biết $X^n = x^n$, thì ta nói rằng kênh được dùng *không có phản hồi*. Khi đó phân phối đồng thời là
$$ \mathbb{P}(X^n = x^n, Y^n = y^n) = \mathbb{P}(X^n = x^n) \prod_{i=1}^n W(y_i \mid x_i) . $$ {#eq:cpty-no-feedback}

Với phản hồi, bên gửi thấy $Y_1$ trước khi chọn $X_2$. Khi đó @eq:cpty-no-feedback có thể không đúng, mặc dù chiếc máy vẫn như cũ.

::: example ex:cpty-feedback (Một bản sao của đầu ra)
Dùng kênh nhị phân đối xứng với nhiễu $\varepsilon = 0.1$ hai lần. Đầu vào thứ nhất $X_1$ là một bit cân đối, và đầu vào thứ hai là $X_2 = Y_1$. Xét từ đầu vào $(0, 1)$. Từ này chỉ xuất hiện nếu $Y_1 = 1$. Vậy
$$ \mathbb{P}(Y_1 = 0 \mid X_1 = 0, X_2 = 1) = 0 , \qquad \text{nhưng} \qquad W(0 \mid 0) = 0.9 . $$
Đầu vào thứ hai $X_2$ chứa tin tức về nhiễu trước đó.
:::

Mỗi lần dùng riêng lẻ vẫn tuân theo ma trận, khi biết mọi điều đã xảy ra trước đó. Chương 8 trở lại với phản hồi và chỉ ra rằng phản hồi không làm tăng dung lượng của một kênh không nhớ. Trong chương này mọi kênh đều được dùng không có phản hồi.

::: check chk:cpty-channels
1. Viết ma trận của kênh gửi một bit qua một kênh Z với sai số $\frac12$ rồi qua một kênh nhị phân đối xứng với nhiễu 0.1.
2. Phân phối đầu vào của kênh xóa là $(\frac14, \frac34)$. Tìm phân phối đầu ra.
3. Trong @ex:cpty-one-noise, cho $n = 2$. Tìm xác suất của đầu ra $(0, 1)$ với đầu vào $(0, 0)$, và so sánh với $W^2$.
:::
