---
title: "Các khoản trả mãi mãi"
source: content/S20-sequences-and-series/11-infinite-geometric-series/05-igs-money.md
source_hash: "a679e206"
translator: agent
reviewed_by: ""
---

Ở Chương 5, ta đã tìm giá trị hiện tại của $n$ khoản trả bằng nhau (@thm:gsm-present). Bây giờ các khoản trả không bao giờ dừng.

## Giá trị hiện tại của một niên kim vĩnh viễn

::: definition def:igs-perpetuity (Niên kim vĩnh viễn)
Một **niên kim vĩnh viễn** là một khoản trả $P$ vào cuối mỗi kỳ, mãi mãi.
:::

::: theorem thm:igs-perpetuity (Giá trị của một niên kim vĩnh viễn)
Với lãi suất $i > 0$ cho một kỳ, một niên kim vĩnh viễn trả $P$ mỗi kỳ có giá trị hiện tại $\frac{P}{i}$.
:::

::: proof
Khoản trả vào cuối kỳ $k$ có giá trị hiện tại $P(1 + i)^{-k}$ (@def:gsm-present-value). Các giá trị hiện tại tạo thành một chuỗi cấp số nhân với số hạng đầu $\frac{P}{1 + i}$ và công bội $\frac{1}{1 + i}$, nằm giữa 0 và 1. Theo @thm:igs-sum, tổng là
$$ \frac{P/(1 + i)}{1 - \frac{1}{1 + i}} = \frac{P/(1 + i)}{i/(1 + i)} = \frac{P}{i}. $$
:::

Giá trị hiện tại của $n$ khoản trả đầu tiên là $\frac{P}{i}\left(1 - (1 + i)^{-n}\right)$ (@thm:gsm-present). Nó nhỏ hơn $\frac{P}{i}$ và tới gần số đó bao nhiêu cũng được. Các khoản trả ở xa gần như không thêm gì, vì giá trị hiện tại của chúng rất nhỏ (@fig:igs-perpetuity).

::: figure fig:igs-perpetuity {fig=s20-igs-perpetuity width=0.95}
Một niên kim vĩnh viễn 100 mỗi năm với lãi suất 5 %. (a) Giá trị hiện tại của các khoản trả từ năm 1 đến năm 40, dưới dạng các cột; chúng giảm theo hệ số $\frac{1}{1.05}$ mỗi năm. (b) Tổng của các cột: sau 40 năm, chúng đạt khoảng 1716, và chúng tiến tới đường nét đứt tại 2000.
:::

Có một cách thứ hai để thấy $\frac{P}{i}$. Đặt $\frac{P}{i}$ vào một quỹ với lãi suất $i$. Sau một kỳ, tiền lãi là $\frac{P}{i} \cdot i = P$. Trả khoản này ra, và quỹ lại chứa $\frac{P}{i}$. Vậy quỹ trả $P$ mỗi kỳ mãi mãi và không bao giờ bị hụt đi.

::: example ex:igs-prize (Một giải thưởng mãi mãi)
Một trường học muốn có một giải thưởng 600 mỗi năm, mãi mãi. Với lãi suất 4 % một năm, trường cần một quỹ $\frac{600}{0.04} = 15\,000$. Một giải thưởng chỉ trong 30 năm sẽ cần $600 \cdot \frac{1 - 1.04^{-30}}{0.04} \approx 10\,375$, khoảng hai phần ba số đó.
:::

Nếu các khoản trả tăng theo hệ số $1 + g$ mỗi kỳ, công bội của chuỗi là $\frac{1 + g}{1 + i}$. Với $g < i$, công bội này nhỏ hơn 1, và @thm:igs-sum cho giá trị hiện tại $\frac{P}{i - g}$ (@exr:igs-growing). Với $g \ge i$, công bội ít nhất bằng 1 và chuỗi không có tổng.

## Trái phiếu không có ngày đáo hạn

Một chính phủ có thể vay tiền bằng một trái phiếu. Người mua trả tiền bây giờ, và chính phủ trả một khoản tiền lãi cố định mỗi năm. Phần lớn trái phiếu có một ngày mà chính phủ trả lại khoản vay, nhưng một số trái phiếu thì không có. Ở Anh, các trái phiếu không kỳ hạn như vậy được gọi là consol. Khoản vay Hợp nhất 4 % (4 % Consolidated Loan) được phát hành lần đầu vào năm 1927, một phần để trả các trái phiếu của Chiến tranh thế giới thứ nhất. Năm 2014, nó là một trong tám trái phiếu chính phủ không kỳ hạn vẫn còn lưu hành, và trái phiếu lâu đời nhất trong số đó có nguồn gốc từ các trái phiếu được phát hành lần đầu vào năm 1752 [@hmtreasury2014]. Chính phủ đã trả lại khoản vay 4 % vào năm 2015 [@hmtreasury2014], và trả các trái phiếu không kỳ hạn cuối cùng vào ngày 5 tháng 7 năm 2015 [@dmo2015].

::: example ex:igs-consol (Giá của một trái phiếu không kỳ hạn)
Một trái phiếu trả 4 mỗi năm, mãi mãi, cho mỗi 100 mệnh giá của nó. Nếu người mua có thể nhận được 5 % một năm ở nơi khác, trái phiếu có giá trị $\frac{4}{0.05} = 80$. Nếu lãi suất giảm xuống 3 %, nó có giá trị $\frac{4}{0.03} \approx 133.33$. Khi lãi suất tăng, giá của trái phiếu giảm.
:::

Mô hình coi trái phiếu là một niên kim vĩnh viễn. Một trái phiếu không kỳ hạn thật có thể được trả lại, nên giá của nó cũng phụ thuộc vào khả năng được trả lại.

## Số nhân

Một thị trấn chi 100 000 để làm một con đường, và trả số tiền đó dưới dạng tiền công. Những người lao động chi một phần thu nhập mới của họ ở các cửa hàng địa phương, các chủ cửa hàng chi một phần thu nhập mới của họ, và cứ thế. Giả sử rằng mỗi người chi cùng một phần $c$ của thu nhập mới, với $0 < c < 1$.

::: proposition prop:igs-multiplier (Số nhân)
Một khoản chi đầu tiên $X$ khởi đầu các vòng chi tiêu, và mỗi vòng bằng phần $c$ của vòng trước, với $0 < c < 1$. Khi đó tất cả các vòng cộng lại bằng $\frac{X}{1 - c}$. Số $k = \frac{1}{1 - c}$ là số nhân.
:::

::: proof
Các vòng là $X, cX, c^2X, \dots$, một chuỗi cấp số nhân với công bội $c$. Theo @thm:igs-sum, tổng là $\frac{X}{1 - c}$. @fig:igs-multiplier cho thấy các vòng với $X = 100\,000$ và $c = 0.8$.
:::

::: figure fig:igs-multiplier {fig=s20-igs-multiplier width=0.9}
Các vòng chi tiêu với $X = 100\,000$ và $c = 0.8$, tính theo nghìn. (a) Mỗi vòng là một cột, bằng 0,8 lần cột trước. (b) Các cột được xếp chồng lên nhau. Sau mười vòng, chúng đạt khoảng 446 000, và cả chồng tiến tới 500 000.
:::

Với $c = 0.8$, số nhân là $\frac{1}{0.2} = 5$, và con đường khởi đầu một tổng chi tiêu 500 000. Với $c = 0.5$, số nhân chỉ là 2. Năm 1936, Keynes viết rằng số nhân lần đầu được R. F. Kahn đưa vào lý thuyết kinh tế [@keynes1936, Chapter 10], trong một bài báo năm 1931 [@kahn1931]. Trong ký hiệu của Keynes, $1 - \frac1k$ là phần được chi tiêu, chính là $c$ ở đây [@keynes1936, Chapter 10]. Mô hình này đơn giản: trong một thị trấn thật, người ta còn tiết kiệm, nộp thuế và mua hàng hóa từ bên ngoài, nên mỗi vòng nhỏ hơn và các vòng cần thời gian.

## Nhìn lại và nhìn tới

Đây là chương cuối cùng của cuốn sách. @fig:igs-map cho thấy các chương xây dựng trên nhau như thế nào. Chương 1 đến Chương 3 tìm các quy tắc cho dãy số và tổng, từ các mẫu hình đến tổng của Gauss. Chương 4 và Chương 5 nhân thay vì cộng, cho sự tăng trưởng, tiết kiệm và vay. Chương 6 đến Chương 9 đưa ra các công cụ ký hiệu sigma, truy hồi và quy nạp, và dùng chúng cho tổng các lũy thừa. Chương 10 và Chương 11 cho số các số hạng lớn lên không có giới hạn.

::: figure fig:igs-map {fig=s20-igs-map width=1}
Mười một chương của cuốn sách dưới dạng các ô. Một mũi tên đi từ một chương tới một chương sau có dùng chương đó. Các đường đi gặp nhau ở Chương 11.
:::

Các ý tưởng còn tiếp tục trong các tập sách sau. S21 Đếm và xác suất làm việc với khả năng xảy ra, và chuỗi cấp số nhân đã tìm được một số khả năng như vậy. Hai người chơi lần lượt tung một đồng xu, và người đầu tiên được mặt ngửa thắng. Người chơi thứ nhất thắng ở lần tung thứ 1, 3, 5, ..., nên với khả năng $\frac12 + \frac18 + \frac{1}{32} + \dots = \frac{1/2}{3/4} = \frac23$. S23 Vectơ và số phức nhân một tổng với công bội của nó, như ở Chương 5, để chỉ ra rằng các căn của đơn vị có tổng bằng 0. N1 Giải tích nghiên cứu giới hạn của mọi loại dãy số và chuỗi, tìm diện tích dưới các đường cong như Archimedes đã làm, và coi $1 + x + x^2 + \dots = \frac{1}{1 - x}$ là một hàm số của $x$.

::: check chk:igs-money
1. Tìm giá trị hiện tại của 250 mỗi năm, mãi mãi, với lãi suất 4 % một năm.
2. Một niên kim vĩnh viễn với lãi suất 6 % một năm có giá trị hiện tại 5000. Tìm khoản trả hằng năm.
3. Với $c = 0.75$, tìm số nhân và tổng chi tiêu từ một khoản chi đầu tiên 40 000.
:::
