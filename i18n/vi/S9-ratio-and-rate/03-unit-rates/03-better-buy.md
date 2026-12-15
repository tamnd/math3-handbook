---
title: Mua loại nào lợi hơn?
source: content/S9-ratio-and-rate/03-unit-rates/03-better-buy.md
source_hash: "b42fbd6f"
translator: agent
reviewed_by: ""
---

Hãy quay lại cửa hàng ở đầu chương. Một lốc 6 hộp sữa chua giá 54, và một lốc 8 hộp giá 64. Leo muốn trả ít hơn cho mỗi hộp. Lốc nhỏ tốn ít tiền hơn, nhưng nó cũng cho ít hộp hơn. Để so sánh hai lốc một cách công bằng, Leo phải so sánh cùng một số hộp. @fig:urt-common-amount đưa cả hai lốc lên 24 hộp.

::: figure fig:urt-common-amount {fig=s9-urt-common-amount width=1}
Hai lốc được đưa lên cùng một số hộp. Bốn lốc 6 hộp làm thành 24 hộp và giá 216. Ba lốc 8 hộp làm thành 24 hộp và giá 192.
:::

Với 24 hộp, các lốc nhỏ giá 216 và các lốc lớn giá 192. Lốc lớn là lựa chọn lợi hơn. Cách này dùng được, nhưng trước hết bạn phải tìm một số hộp chung. Có một cách ngắn hơn: so sánh giá của 1 hộp.

## Đơn giá

::: definition def:urt-unit-price (Đơn giá) {lean="none: school language for the price of one unit of a thing that is sold"}
**Đơn giá** của một món hàng là giá của 1 đơn vị của món hàng đó: giá của 1 hộp, 1 kg, 1 lít hay 1 mét.
:::

Một đơn giá là một tỉ suất đơn vị: nó là giá trên 1 đơn vị của lượng hàng. Vậy bạn tìm nó bằng phép chia, giá tiền chia cho lượng hàng. Với hai lốc, $54 \div 6 = 9$ cho mỗi hộp và $64 \div 8 = 8$ cho mỗi hộp. Lốc lớn có đơn giá thấp hơn, nên mua nó lợi hơn. Điều này khớp với @fig:urt-common-amount.

Các cửa hàng thường ghi đơn giá trên nhãn ở kệ hàng, dưới giá của gói hàng. Với hàng bán theo khối lượng, nhãn thường ghi giá mỗi kg hay mỗi 100 g. Với đồ uống, nhãn ghi giá mỗi lít.

## Vì sao đơn giá quyết định

So sánh hai gói hàng có cùng đơn giá và cùng lượng hàng thì giá của chúng như nhau. Nếu các đơn giá khác nhau, gói có đơn giá thấp hơn cho giá thấp hơn với mỗi lượng hàng.

::: proposition prop:urt-lower-unit-price (Đơn giá thấp hơn thì mua lợi hơn)
Gói A có đơn giá $a$ và gói B có đơn giá $b$, với $a < b$. Khi đó với mỗi lượng hàng $n$, $n$ đơn vị theo tỉ suất của gói A rẻ hơn theo tỉ suất của gói B.
:::

::: proof
Theo @prop:urt-times-amount, $n$ đơn vị theo tỉ suất của gói A giá $n \times a$, và $n$ đơn vị theo tỉ suất của gói B giá $n \times b$. Mỗi đơn vị trong $n$ đơn vị giá $a$ trong trường hợp thứ nhất và $b$ trong trường hợp thứ hai, và $a$ nhỏ hơn $b$. Vậy $n$ nhóm $a$ cho ít hơn $n$ nhóm $b$, và $n \times a < n \times b$.
:::

Ở đầu chương, $n = 24$ cho $24 \times 9 = 216$ và $24 \times 8 = 192$. Đây là các số của @fig:urt-common-amount.

::: example ex:urt-cheap-not-best (Một lốc rẻ hơn nhưng không lợi hơn)
Lốc 6 hộp giá 54 và lốc 8 hộp giá 64. Lốc 6 hộp tốn ít tiền hơn: 54 nhỏ hơn 64. Nhưng mua nó không lợi hơn, vì mỗi hộp trong lốc đó giá 9, còn trong lốc kia chỉ giá 8. Một giá thấp hơn cho cả lốc không có nghĩa là một giá thấp hơn cho mỗi hộp. Để tìm lựa chọn lợi hơn, hãy luôn so sánh các đơn giá, chứ không so sánh giá của các lốc.
:::

## Số thập phân từ khối lượng

Trong cuốn sách này, giá tiền là số tự nhiên. Nhưng khối lượng thường là một số thập phân, như 2.5 kg, và khi đó đơn giá cũng có thể là một số thập phân. @fig:urt-rice cho thấy ba túi gạo.

::: figure fig:urt-rice {fig=s9-urt-rice width=1}
Ba túi gạo: 1 kg giá 18, 2.5 kg giá 40 và 4 kg giá 60. Chiều cao của mỗi cột là giá của 1 kg: 18, 16 và 15.
:::

::: example ex:urt-rice (Ba túi gạo)
Tìm đơn giá của mỗi túi gạo trong @fig:urt-rice.

Bước 1. Túi 1 kg giá 18, nên đơn giá là 18 mỗi kg.

Bước 2. Túi 2.5 kg giá 40. Chia: $40 \div 2.5$. Nhân cả hai số với 10, điều này không làm thay đổi thương: $400 \div 25 = 16$. Đơn giá là 16 mỗi kg.

Bước 3. Túi 4 kg giá 60. Chia: $60 \div 4 = 15$. Đơn giá là 15 mỗi kg.

Bước 4. So sánh: $15 < 16 < 18$. Túi 4 kg có đơn giá thấp nhất, nên mua nó lợi hơn.
:::

Thương cũng có thể là một số thập phân. Bột mì giá 25 cho một túi 2 kg và 60 cho một túi 5 kg. Các đơn giá là $25 \div 2 = 12.5$ và $60 \div 5 = 12$ mỗi kg. Không có đồng tiền nào trả được 12.5, nhưng đơn giá là một số để so sánh, chứ không phải số tiền mà bạn trả. Mua túi 5 kg lợi hơn, mỗi ki-lô-gam rẻ hơn 0.5.

## Giá mỗi 100 g

Với các gói nhỏ, đơn giá mỗi kg có thể là một số lớn, còn giá mỗi 1 g là một số thập phân nhỏ có nhiều chữ số 0. Vậy nhãn ở kệ hàng thường ghi giá mỗi 100 g. @fig:urt-per-100g cho thấy hai lọ mật ong được cắt thành những phần 100 g.

::: figure fig:urt-per-100g {fig=s9-urt-per-100g width=1}
Hai lọ mật ong: lọ A có 250 g giá 30 và lọ B có 400 g giá 44. Mỗi 100 g của lọ A giá 12, và 50 g cuối cùng giá 6. Mỗi 100 g của lọ B giá 11.
:::

Lọ A có 250 g, tức là 2.5 phần 100 g. Vậy 100 g giá $30 \div 2.5 = 12$. Lọ B có 400 g, tức là 4 phần 100 g. Vậy 100 g giá $44 \div 4 = 11$. Lọ B có giá mỗi 100 g thấp hơn, nên mua nó lợi hơn. Bạn có thể so sánh giá mỗi 100 g hay giá mỗi kg: cả hai cách cho cùng một đáp số, vì với mỗi lọ, giá mỗi kg bằng 10 lần giá mỗi 100 g.

## Được bao nhiêu với một đơn vị tiền

Trong mỗi giá tiền có một tỉ suất đơn vị thứ hai: lượng hàng mà bạn nhận được với 1 đơn vị tiền. Với sữa chua, 6 hộp giá 54 cho $\tfrac{6}{54} = \tfrac{1}{9}$ hộp với 1, và 8 hộp giá 64 cho $\tfrac{8}{64} = \tfrac{1}{8}$ hộp với 1. Bây giờ số lớn hơn là lựa chọn lợi hơn, vì $\tfrac{1}{8}$ hộp nhiều hơn $\tfrac{1}{9}$ hộp.

::: example ex:urt-juice (Nước ép với một đơn vị tiền)
Một chai nước ép 1.5 L giá 30, và một chai 2 L giá 36. Mua chai nào lợi hơn?

Bước 1. Tìm lượng nước ép với 1 đơn vị tiền. Với chai nhỏ, $1.5 \div 30 = 0.05$ L, tức là 50 mL. Với chai lớn, $2 \div 36 = \tfrac{1}{18}$ L, tức là khoảng 56 mL.

Bước 2. So sánh: khoảng 56 mL nhiều hơn 50 mL. Chai lớn cho nhiều nước ép hơn với mỗi đơn vị tiền.

Bước 3. Kiểm tra bằng đơn giá: $30 \div 1.5 = 20$ mỗi lít và $36 \div 2 = 18$ mỗi lít. Chai lớn có đơn giá thấp hơn. Cả hai cách khớp nhau.
:::

Vậy có hai quy tắc. Với giá mỗi đơn vị, số thấp hơn thắng. Với lượng hàng mỗi đơn vị tiền, số cao hơn thắng. Trước khi so sánh, hãy nói bằng lời bạn có tỉ suất đơn vị nào.

## Không chỉ có đơn giá

Đơn giá cho bạn biết gói nào rẻ hơn cho mỗi đơn vị. Nó không cho bạn biết mọi điều. Một gói lớn không phải là lựa chọn tốt nếu bạn không dùng hết được.

::: pitfall pit:urt-waste (Đơn giá thấp nhưng bị phí)
Một chai sữa 2 L giá 30, và một chai 1 L giá 16. Các đơn giá là 15 và 16 mỗi lít, nên chai lớn có vẻ lợi hơn. Nhưng Mai chỉ dùng 1 L sữa trong những ngày trước khi sữa bị hỏng. Nếu bạn ấy đổ đi 1 L, bạn ấy trả 30 cho 1 L mà bạn ấy dùng. Khi đó chai nhỏ, giá 16 cho cùng lít sữa đó, là lựa chọn lợi hơn với bạn ấy. Đơn giá so sánh những thứ cùng chất lượng mà bạn sẽ dùng hết.
:::

Chất lượng cũng là câu hỏi cùng loại. Hai túi táo có đơn giá khác nhau có thể chứa táo khác cỡ hay khác độ tươi. Toán học so sánh các con số. Bạn quyết định xem các món hàng có như nhau không.

::: check chk:urt-better-buy
1. Gói A có 4 bánh xà phòng giá 20. Gói B có 6 bánh giá 27. Tìm hai đơn giá và lựa chọn lợi hơn.
2. Một túi đường 1.5 kg giá 24. Tìm đơn giá mỗi kg.
3. Một hộp trà 300 g giá 45 và một hộp 500 g giá 70. Tìm giá mỗi 100 g của mỗi hộp.
4. Một gói có giá cao hơn có thể là lựa chọn lợi hơn không? Hãy cho một ví dụ từ mục này.
:::
