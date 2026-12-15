---
title: Tỉ suất cho một đơn vị
source: content/S9-ratio-and-rate/03-unit-rates/02-unit-rate.md
source_hash: "653cc57d"
translator: agent
reviewed_by: ""
---

Một khu chợ bán 3 kg cam giá 12. Leo muốn mua 5 kg. Bạn ấy trả bao nhiêu? Tỉ suất “giá 12 trên 3 kg” không cho Leo biết ngay. Nhưng nếu bạn ấy biết giá của 1 kg, câu hỏi trở nên dễ. @fig:urt-unit-bars cho thấy cách tìm giá đó.

::: figure fig:urt-unit-bars {fig=s9-urt-unit-bars width=1}
Cam giá 12 cho 3 kg. (a) Cắt giá 12 thành 3 ô bằng nhau, mỗi ô cho một ki-lô-gam: $12 \div 3 = 4$ cho 1 kg. (b) Khi đó 5 kg là 5 ô, mỗi ô 4: $5 \times 4 = 20$ cho 5 kg.
:::

Trong hình (a), thanh của giá tiền được cắt thành 3 ô bằng nhau, mỗi ô cho một ki-lô-gam. Mỗi ô là $12 \div 3 = 4$. Vậy 1 kg giá 4. Trong hình (b), 5 kg là 5 ô như thế, và $5 \times 4 = 20$. Leo trả 20.

## Tỉ suất đơn vị

::: definition def:urt-unit-rate (Tỉ suất đơn vị) {lean="none: school language for the first quantity of a rate when the second quantity is 1 unit"}
Một **tỉ suất đơn vị** là một tỉ suất trong đó đại lượng thứ hai là 1 đơn vị. Nó cho biết bao nhiêu của đại lượng thứ nhất đi cùng 1 đơn vị của đại lượng thứ hai.
:::

Để tìm một tỉ suất đơn vị, hãy chia số thứ nhất của tỉ suất cho số thứ hai. Với cam, $12 \div 3 = 4$, và tỉ suất đơn vị là 4 mỗi kg. Với vòi nước của @sec:rates, lại có $12 \div 3 = 4$, và tỉ suất đơn vị là 4 lít mỗi phút.

::: example ex:urt-find-unit-rates (Tỉ suất đơn vị từ các tỉ suất)
- 150 km trong 2 giờ: $150 \div 2 = 75$, vậy 75 km mỗi giờ.
- 180 chữ trong 4 phút: $180 \div 4 = 45$, vậy 45 chữ mỗi phút.
- 18 nhịp tim trong 15 giây: $18 \div 15 = 1.2$, vậy 1.2 nhịp mỗi giây.
- 6 L xăng trên 100 km: $6 \div 100 = 0.06$, vậy 0.06 L mỗi km.
:::

Một tỉ suất đơn vị có thể là một số thập phân, như ở hai dòng cuối. Một trái tim không đập 1.2 lần, nhưng tỉ suất vẫn đúng: trong 5 giây có $5 \times 1.2 = 6$ nhịp.

## Hai tỉ suất đơn vị cho mỗi tỉ suất

Một tỉ suất so sánh hai đại lượng, nên bạn có thể tạo một tỉ suất đơn vị theo hai cách. Cam giá 12 cho 3 kg. Bạn có thể tìm giá của 1 kg. Bạn cũng có thể tìm khối lượng mà bạn nhận được với 1 đơn vị tiền. @fig:urt-two-unit-rates cho thấy cả hai trong một bảng tỉ số.

::: figure fig:urt-two-unit-rates {fig=s9-urt-two-unit-rates width=1}
Hai tỉ suất đơn vị từ một tỉ suất. Chia cả hai hàng cho 3 thì bạn được 4 cho 1 kg. Chia cả hai hàng cho 12 thì bạn được $\tfrac{1}{4}$ kg cho 1.
:::

- Chia cả hai số cho 3: 1 kg giá 4. Đây là giá mỗi kg.
- Chia cả hai số cho 12: $\tfrac{1}{4}$ kg cho 1. Đây là khối lượng cho mỗi đơn vị tiền. Tính theo gam, $\tfrac{1}{4}$ kg là 250 g.

Cả hai tỉ suất đơn vị đến từ cùng một tỉ suất, nên cả hai đều đúng. Bạn dùng tỉ suất nào là tùy vào câu hỏi. Để tìm giá của 5 kg, hãy dùng giá mỗi kg. Để tìm khối lượng mà bạn nhận được với 10, hãy dùng khối lượng cho mỗi đơn vị tiền: $10 \times \tfrac{1}{4} = 2.5$ kg.

::: example ex:urt-two-ways (Một máy in theo hai cách)
Một máy in in 90 trang trong 3 phút. Tỉ suất đơn vị tính theo trang mỗi phút là $90 \div 3 = 30$ trang mỗi phút. Tỉ suất đơn vị tính theo phút mỗi trang là $3 \div 90 = \tfrac{1}{30}$ phút mỗi trang. Một phút có 60 giây, nên đó là $60 \div 30 = 2$ giây mỗi trang.
:::

Hai tỉ suất đơn vị của một tỉ suất là nghịch đảo của nhau: $4$ và $\tfrac{1}{4}$, hay $30$ và $\tfrac{1}{30}$. Khi một số lớn thì số kia nhỏ.

## Vì sao tỉ suất đơn vị cho ra tổng

Tỉ suất đơn vị có ích vì một phép nhân cho ra tổng với một lượng bất kỳ. Đây là một sự thật về các nhóm lặp lại.

::: proposition prop:urt-times-amount (Tỉ suất đơn vị nhân với lượng)
Một tỉ suất đều có tỉ suất đơn vị là $r$ đơn vị của đại lượng thứ nhất trên 1 đơn vị của đại lượng thứ hai. Khi đó $n$ đơn vị của đại lượng thứ hai đi cùng $n \times r$ đơn vị của đại lượng thứ nhất.
:::

::: proof
Cắt $n$ đơn vị của đại lượng thứ hai thành $n$ nhóm, mỗi nhóm 1 đơn vị. Tỉ suất là đều, nên mỗi nhóm 1 đơn vị đi cùng cùng một lượng của đại lượng thứ nhất, đó là tỉ suất đơn vị $r$. Có $n$ nhóm như thế, nên tổng là $n$ nhóm $r$. Theo nghĩa của phép nhân, $n$ nhóm $r$ là $n \times r$.
:::

Chứng minh này đúng khi $n$ là một số tự nhiên. Ở S6 bạn đã học rằng một tích như $2.5 \times 4$ có nghĩa là 2 nhóm 4 và một nửa nhóm 4. Với nghĩa này quy tắc cũng đúng với một lượng là số thập phân: 2.5 kg cam giá $2.5 \times 4 = 10$.

::: example ex:urt-typing (Gõ một lá thư)
Mai gõ 45 chữ mỗi phút. Lá thư của bạn ấy có 360 chữ. Bạn ấy cần bao lâu?

Bước 1. Viết tỉ suất đơn vị: 45 chữ trên 1 phút.

Bước 2. Theo @prop:urt-times-amount, $n$ phút cho $n \times 45$ chữ. Ta muốn $n \times 45 = 360$.

Bước 3. Tìm $n$ bằng phép chia: $360 \div 45 = 8$.

Bước 4. Kiểm tra: $8 \times 45 = 360$. Mai cần 8 phút.
:::

::: pitfall pit:urt-wrong-order (Chia theo sai thứ tự)
Một cửa hàng bán 4 kg gạo giá 60. Leo chia $4 \div 60$ và được khoảng 0.07. Bạn ấy nói giá của 1 kg là 0.07. Điều này không thể đúng: 1 kg là một phần tư của 4 kg, nên giá của nó là một phần tư của 60, lớn hơn 0.07 rất nhiều. Số $4 \div 60$ là một tỉ suất đơn vị, nhưng đó là khối lượng cho mỗi đơn vị tiền, khoảng 0.07 kg cho 1. Giá mỗi kg là $60 \div 4 = 15$. Trước khi chia, hãy nói tỉ suất đơn vị bằng lời: “giá mỗi kg” nghĩa là “giá tiền chia cho khối lượng”.
:::

::: check chk:urt-unit-rate
1. Một xe buýt dùng 30 L xăng cho 120 km. Tìm lượng xăng mỗi km và quãng đường mỗi lít.
2. Một vòi nước cho 45 L trong 9 phút. Vòi cho bao nhiêu lít trong 7 phút?
3. Leo đọc 24 trang trong 40 phút. Tỉ suất đơn vị “trang mỗi phút” lớn hơn 1 hay nhỏ hơn 1?
4. 2 kg đậu giá 20. Tìm giá của 3.5 kg.
:::
