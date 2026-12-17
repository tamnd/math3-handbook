---
title: Tiền thắng trung bình mỗi ván
source: content/S13-data-and-chance/10-fair-games/02-fair-expected.md
source_hash: "f18295ec"
translator: agent
reviewed_by: ""
---

Cả lớp mở một gian hàng ở hội chợ của trường với vòng quay của @fig:fair-mean. Vòng quay có bốn phần bằng nhau. Người chơi thắng 6 ở một phần, 2 ở một phần khác, và không được gì ở hai phần còn lại. Trước khi cả lớp có thể chọn giá cho một ván, cả lớp phải biết về lâu dài gian hàng trả bao nhiêu cho mỗi ván.

## Nhiều ván

Hãy nghĩ về 400 ván. Mỗi phần xuất hiện trong khoảng $\tfrac{1}{4}$ số ván, tức là khoảng 100 lần. Vậy gian hàng trả tổng cộng khoảng $100 \times 6 + 100 \times 2 + 200 \times 0 = 800$. Tiền thắng trung bình mỗi ván là tổng tiền thắng chia cho số ván, khoảng $800 \div 400 = 2$. Cũng con số đó đến từ các xác suất: $\tfrac{1}{4} \times 6 + \tfrac{1}{4} \times 2 + \tfrac{1}{2} \times 0 = 2$.

::: definition def:fair-expected (Giá trị kỳ vọng) {lean="none: the school form of the expectation of a random variable with finitely many values, as a sum of values times probabilities"}
Giả sử một trò chơi cho các khoản thắng khác nhau $w_1, w_2, \ldots, w_k$ với các xác suất $p_1, p_2, \ldots, p_k$, trong đó $p_1 + p_2 + \ldots + p_k = 1$. **Giá trị kỳ vọng** của tiền thắng là
$$E = p_1 \times w_1 + p_2 \times w_2 + \ldots + p_k \times w_k.$$
:::

Mỗi khoản thắng được nhân với xác suất của nó, và các tích được cộng lại. Với gian hàng, các khoản thắng 6, 2 và 0 có các xác suất $\tfrac{1}{4}$, $\tfrac{1}{4}$ và $\tfrac{1}{2}$, nên $E = 2$. Mệnh đề tiếp theo liên hệ giá trị kỳ vọng với tiền thắng trung bình của các ván thật.

::: proposition prop:fair-mean (Tiền thắng trung bình và các tần số tương đối)
Chơi một trò chơi $n$ lần. Giả sử khoản thắng $w_1$ xuất hiện $f_1$ lần, khoản thắng $w_2$ xuất hiện $f_2$ lần, và cứ thế cho đến khoản thắng $w_k$, xuất hiện $f_k$ lần. Khi đó tiền thắng trung bình mỗi ván là
$$\tfrac{f_1}{n} \times w_1 + \tfrac{f_2}{n} \times w_2 + \ldots + \tfrac{f_k}{n} \times w_k.$$
:::

::: proof
$f_1$ ván có khoản thắng $w_1$ trả tổng cộng $f_1 \times w_1$. Tương tự, các ván có khoản thắng $w_2$ trả $f_2 \times w_2$, và cứ thế. Vậy tổng của mọi khoản thắng là $f_1 \times w_1 + f_2 \times w_2 + \ldots + f_k \times w_k$. Tiền thắng trung bình là tổng này chia cho $n$. Chia mỗi số hạng cho $n$ ta được công thức.
:::

Các số $\tfrac{f_1}{n}, \ldots, \tfrac{f_k}{n}$ là các tần số tương đối của các khoản thắng. Sau nhiều ván, mỗi tần số tương đối ổn định dần gần xác suất của khoản thắng tương ứng (@sec:frq-settle). Vậy tiền thắng trung bình mỗi ván ổn định dần gần giá trị kỳ vọng. @fig:fair-mean cho thấy một mô phỏng của 400 ván ở gian hàng.

::: figure fig:fair-mean {fig=s13-fair-mean width=0.95}
Vòng quay của gian hàng, và tiền thắng trung bình mỗi ván sau mỗi ván trong 400 ván. Một đường nét đứt đánh dấu giá trị kỳ vọng 2.
:::

Sau 10 ván, tiền thắng trung bình là 3, và sau 50 ván là 1.36. Trong 400 ván, khoản thắng 6 xuất hiện 104 lần, khoản thắng 2 xuất hiện 92 lần và khoản thắng 0 xuất hiện 204 lần. Tổng là $104 \times 6 + 92 \times 2 = 808$, nên tiền thắng trung bình là $808 \div 400 = 2.02$, gần với $E = 2$.

::: example ex:fair-die (Một ví dụ: số trên con xúc xắc)
Một trò chơi trả số ra trên một con xúc xắc. Mỗi khoản thắng từ 1 đến 6 có xác suất $\tfrac{1}{6}$, nên
$$E = \tfrac{1}{6} \times 1 + \tfrac{1}{6} \times 2 + \ldots + \tfrac{1}{6} \times 6 = \tfrac{21}{6} = 3.5.$$
Sau nhiều ván, người chơi thắng khoảng 3.5 mỗi ván. Khi các khoản thắng đồng khả năng, như ở đây, giá trị kỳ vọng là trung bình cộng của các khoản thắng có thể có.
:::

::: example ex:fair-not-weighted (Một phản ví dụ: trung bình cộng của các khoản thắng có thể có)
Với gian hàng, Leo lấy trung bình cộng của các khoản thắng có thể có: $(6 + 2 + 0) \div 3 = \tfrac{8}{3}$. Đây không phải là giá trị kỳ vọng, vì ba khoản thắng không đồng khả năng. Khoản thắng 0 xuất hiện thường gấp đôi khoản thắng 6, nên mỗi khoản thắng phải được nhân với xác suất của nó.
:::

## Tìm một giá trị kỳ vọng

::: example ex:fair-raffle (Một cuộc xổ số)
Trường bán 100 vé của một cuộc xổ số. Một vé thắng 50, bốn vé mỗi vé thắng 10, và các vé còn lại không thắng gì. Tìm giá trị kỳ vọng của tiền thắng của một vé.

Bước 1. Liệt kê các khoản thắng và xác suất của chúng: 50 với $\tfrac{1}{100}$, 10 với $\tfrac{4}{100}$ và 0 với $\tfrac{95}{100}$. Kiểm tra: $1 + 4 + 95 = 100$.

Bước 2. Nhân mỗi khoản thắng với xác suất của nó: $\tfrac{1}{100} \times 50 = 0.5$, $\tfrac{4}{100} \times 10 = 0.4$ và $\tfrac{95}{100} \times 0 = 0$.

Bước 3. Cộng các tích: $E = 0.5 + 0.4 + 0 = 0.9$.

Các giải thưởng có tổng giá trị $50 + 40 = 90$, và $90 \div 100 = 0.9$. Giá trị kỳ vọng chia đều các giải thưởng cho các vé.
:::

::: pitfall pit:fair-one-game (Giá trị kỳ vọng không phải là tiền thắng của một ván)
Mai nói rằng với con xúc xắc của @ex:fair-die, bạn ấy chờ đợi thắng 3.5 trong ván tiếp theo. Nhưng không ván nào trả 3.5. Một vé xổ số thắng 0, 10 hoặc 50, không bao giờ thắng 0.9. Giá trị kỳ vọng cho ta biết về tiền thắng trung bình của nhiều ván, không phải về tiền thắng của một ván.
:::

::: check chk:fair-expected
1. Một trò chơi trả 10 với xác suất $\tfrac{1}{5}$, và không trả gì trong các trường hợp khác. Tìm giá trị kỳ vọng của tiền thắng.
2. Tung một đồng xu. Mặt ngửa trả 4 và mặt sấp trả 1. Tìm giá trị kỳ vọng của tiền thắng.
3. Một vòng quay có ba phần bằng nhau trả 3, 6 và 0. Tìm giá trị kỳ vọng của tiền thắng.
4. Leo chơi một trò chơi 50 lần và thắng tổng cộng 120. Ước lượng giá trị kỳ vọng của tiền thắng.
:::
