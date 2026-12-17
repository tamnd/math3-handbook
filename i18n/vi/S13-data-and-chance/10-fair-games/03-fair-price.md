---
title: Làm cho trò chơi trở nên công bằng
source: content/S13-data-and-chance/10-fair-games/03-fair-price.md
source_hash: "b4ea8efd"
translator: agent
reviewed_by: ""
---

Cả lớp muốn lấy giá 3 cho một ván ở gian hàng vòng quay. Leo nói rằng giá đó là công bằng, vì người chơi có thể thắng 6, gấp đôi giá. Về lâu dài ai được lợi, người chơi hay cả lớp?

## Giá công bằng

::: definition def:fair-price (Giá công bằng) {lean="none: the school name for the price of a game equal to the expectation of its win"}
**Giá công bằng** của một trò chơi là giá trị kỳ vọng của tiền thắng của nó. Một trò chơi có giá là công bằng khi giá của nó là giá công bằng.
:::

Trong mỗi ván, người chơi trả giá và nhận tiền thắng. Khi tiền thắng lớn hơn giá, người chơi được lời phần chênh lệch, và khi tiền thắng nhỏ hơn giá, người chơi bị lỗ phần chênh lệch. @fig:fair-level cho thấy tiền lời và tiền lỗ của bốn phần của vòng quay ở hai mức giá.

::: figure fig:fair-level {fig=s13-fair-level width=0.95}
Bốn phần bằng nhau của vòng quay thắng 6, 2, 0 và 0, và một đường thẳng đánh dấu giá. Phía trên đường thẳng, một cột cho thấy người chơi được lời bao nhiêu so với giá. Phía dưới đường thẳng, một khoảng trống cho thấy người chơi bị lỗ bao nhiêu. (a) Ở giá 3, tiền lời cộng lại được 3 và tiền lỗ cộng lại được 7. (b) Ở giá 2, cả hai đều cộng lại được 4.
:::

::: proposition prop:fair-balance (Tiền lời và tiền lỗ cân bằng ở giá công bằng)
Một trò chơi cho các khoản thắng $w_1, \ldots, w_k$ với các xác suất $p_1, \ldots, p_k$, và có giá $c$. Gọi $G$ là tổng của $p_i \times (w_i - c)$ trên các khoản thắng lớn hơn $c$, và $L$ là tổng của $p_i \times (c - w_i)$ trên các khoản thắng nhỏ hơn $c$. Khi đó $E = c + G - L$. Vậy $G = L$ khi và chỉ khi $c$ là giá công bằng.
:::

::: proof
Viết mỗi khoản thắng theo giá. Một khoản thắng lớn hơn $c$ là $w_i = c + (w_i - c)$, một khoản thắng nhỏ hơn $c$ là $w_i = c - (c - w_i)$, và một khoản thắng bằng $c$ là $c$. Nhân mỗi biểu thức với xác suất $p_i$ của nó, và cộng tất cả lại. Các phần chứa $c$ cho $c \times (p_1 + \ldots + p_k) = c \times 1 = c$. Các phần còn lại cho $G$ với các khoản thắng lớn hơn $c$ và trừ đi $L$ với các khoản thắng nhỏ hơn $c$. Vậy $E = c + G - L$. Số này bằng $c$ khi và chỉ khi $G = L$.
:::

$G$ và $L$ là tiền lời kỳ vọng và tiền lỗ kỳ vọng của người chơi. Mỗi phần của vòng quay có xác suất $\tfrac{1}{4}$. Ở giá 3, $G = \tfrac{1}{4} \times 3$ và $L = \tfrac{1}{4} \times 7$, nên trung bình người chơi lỗ $\tfrac{1}{4} \times 4 = 1$ mỗi ván. Trong 400 ván, cả lớp thu 1200 và trả ra khoảng 800. Ở giá 2, tiền lời và tiền lỗ cân bằng, và trò chơi là công bằng.

::: example ex:fair-raffle-price (Một ví dụ: giá của cuộc xổ số)
Cuộc xổ số của @ex:fair-raffle có giá công bằng 0.9. Trường bán mỗi vé giá 2. 100 vé mang về 200, các giải thưởng tốn 90, và trường giữ lại 110. Cuộc xổ số không công bằng với người mua, và đó là mục đích của nó: số tiền này trả cho một chuyến đi của trường.
:::

::: example ex:fair-top-prize (Một phản ví dụ: giá và giải cao nhất)
Leo đã so sánh giá 3 với giải cao nhất 6. Phép so sánh này không cho ta biết gì về tính công bằng. Một trò chơi trả 1000 với xác suất $\tfrac{1}{1000000}$, và không trả gì trong các trường hợp khác, có giải cao nhất lớn hơn rất nhiều so với giá 1. Nhưng giá công bằng của nó chỉ là $\tfrac{1000}{1000000} = 0.001$.
:::

## Điểm cho một trò chơi không công bằng

Ta cũng có thể làm cho một trò chơi của hai người chơi trở nên công bằng bằng điểm. Ta gọi một trò chơi có điểm là công bằng khi giá trị kỳ vọng của số điểm mỗi ván của các người chơi bằng nhau. Khi mỗi lần thắng cho 1 điểm, đây là trò chơi công bằng của @sec:fair-game.

::: proposition prop:fair-points (Số điểm làm cho trò chơi công bằng)
Trong một trò chơi của hai người chơi, Mai thắng với xác suất $p$ và Leo với xác suất $q$. Mai được $a$ điểm cho một lần thắng và Leo được $b$ điểm. Nếu $a : b$ bằng $q : p$, thì trò chơi có điểm là công bằng.
:::

::: proof
Số điểm mỗi ván của Mai là $a$ với xác suất $p$ và 0 trong các trường hợp khác, nên giá trị kỳ vọng của nó là $p \times a$. Tương tự, giá trị kỳ vọng của số điểm của Leo là $q \times b$. Vì các tỉ số $a : b$ và $q : p$ là [[equivalent-ratios|các tỉ số bằng nhau]], có một số $t$ với $a = q \times t$ và $b = p \times t$. Khi đó $p \times a = p \times q \times t = q \times b$.
:::

::: example ex:fair-make-product (Làm cho trò chơi tích trở nên công bằng)
Trong trò chơi tích của @ex:fair-product, mỗi người chơi nên được bao nhiêu điểm cho một lần thắng?

Bước 1. Mai thắng với $p = \tfrac{3}{4}$ và Leo với $q = \tfrac{1}{4}$.

Bước 2. Tỉ số $q : p$ là $\tfrac{1}{4} : \tfrac{3}{4}$, bằng $1 : 3$. Vậy Mai được 1 điểm cho một lần thắng và Leo được 3 điểm.

Bước 3. Kiểm tra với 36 cặp, mỗi cặp một lần. Mai thắng 27 ván và được 27 điểm, còn Leo thắng 9 ván và được $9 \times 3 = 27$ điểm. Cả hai giá trị kỳ vọng đều là $\tfrac{3}{4} \times 1 = \tfrac{1}{4} \times 3 = \tfrac{3}{4}$.
:::

::: pitfall pit:fair-scores (Công bằng không có nghĩa là điểm số bằng nhau)
Trò chơi đồng xu ở đầu @sec:fair-game là công bằng, nhưng sau 20 ván Mai có thể có 13 điểm còn Leo có 7 điểm. Leo không nên kết luận từ vài ván rằng trò chơi không công bằng. Tính công bằng là về các xác suất và các giá trị kỳ vọng, và vài ván không cho thấy được chúng.
:::

::: check chk:fair-price
1. Một trò chơi trả 10 với xác suất $\tfrac{1}{4}$, và không trả gì trong các trường hợp khác. Tìm giá công bằng của nó.
2. Một gian hàng lấy giá 2 cho trò chơi con xúc xắc của @ex:fair-die. Về lâu dài ai được lợi, và trung bình bao nhiêu mỗi ván?
3. Mai thắng một trò chơi với xác suất $\tfrac{2}{3}$ và Leo với xác suất $\tfrac{1}{3}$. Mai được 1 điểm cho một lần thắng. Leo nên được bao nhiêu điểm?
4. Cả lớp lấy giá 3 cho trò chơi vòng quay. Sau 400 ván, cả lớp giữ lại khoảng bao nhiêu?
:::
