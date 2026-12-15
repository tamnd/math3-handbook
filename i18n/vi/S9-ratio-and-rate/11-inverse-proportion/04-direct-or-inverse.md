---
title: "Tỉ lệ thuận hay tỉ lệ nghịch?"
source: content/S9-ratio-and-rate/11-inverse-proportion/04-direct-or-inverse.md
source_hash: "c6d021af"
translator: agent
reviewed_by: ""
---

Một người thợ làm bánh bán bánh mì nhỏ. Mười cái bánh giá 30, và 20 cái bánh giá 60. Một giáo viên chia 30 học sinh thành các đội. Mười đội thì mỗi đội có 3 học sinh, và 15 đội thì mỗi đội có 2 học sinh. Trong cả hai câu chuyện một đại lượng đi từ 10 lên một số lớn hơn. Trong câu chuyện thứ nhất đại lượng kia cũng tăng. Trong câu chuyện thứ hai nó nhỏ đi. Làm sao bạn quyết định được mình có loại câu chuyện nào? Hãy nhìn vào một bảng, và thử xem cái gì không đổi.

## Hai phép thử

Từ Chương 9 bạn biết phép thử cho [[proportion|tỉ lệ thuận]]: [[ratio|tỉ số]] $y \div x$ như nhau với mọi cặp. Từ @sec:constant-product bạn biết phép thử cho tỉ lệ nghịch: tích $x \times y$ như nhau với mọi cặp. @fig:ivp-tests cho thấy hai phép thử trên ba bảng.

::: figure fig:ivp-tests {fig=s9-ivp-tests width=1}
Hai phép thử trên ba bảng. (a) $y \div x$ bằng 3 với mỗi cặp: các đại lượng tỉ lệ thuận. (b) $x \times y$ bằng 36 với mỗi cặp: các đại lượng tỉ lệ nghịch. (c) $x \times y$ bằng 9, 14 và 12, và $y \div x$ cũng thay đổi: các đại lượng không phải cả hai.
:::

::: example ex:ivp-test-steps (Thử một bảng)
Hãy quyết định $x$ và $y$ tỉ lệ thuận, tỉ lệ nghịch hay không phải cả hai.

| $x$ | 3 | 5 | 6 | 10 |
| --- | --- | --- | --- | --- |
| $y$ | 20 | 12 | 10 | 6 |

Bước 1. Nhìn hướng thay đổi. Khi $x$ tăng, $y$ nhỏ đi. Vậy các đại lượng không thể tỉ lệ thuận.

Bước 2. Tính tích ở mỗi cột: $3 \times 20 = 60$, $5 \times 12 = 60$, $6 \times 10 = 60$ và $10 \times 6 = 60$.

Bước 3. Mọi tích đều bằng 60. Vậy $x$ và $y$ tỉ lệ nghịch với tích không đổi 60.
:::

Bước 1 là một cái nhìn đầu tiên nhanh. Nó có thể loại trừ một loại, nhưng nó không thể chứng minh loại kia. Bước 2 là phép thử quyết định.

::: proposition prop:ivp-not-both (Không bao giờ là cả hai)
Hai đại lượng có giá trị thay đổi không thể vừa tỉ lệ thuận vừa tỉ lệ nghịch.
:::

::: proof
Lấy hai cặp giá trị, $(x, y)$ và $(x', y')$, với $x'$ lớn hơn $x$. Nếu các đại lượng tỉ lệ thuận, thì $x' = n \times x$ với một số $n$ lớn hơn 1, và khi đó $y' = n \times y$, nên $y'$ lớn hơn $y$. Nếu chúng tỉ lệ nghịch, thì theo @prop:ivp-double-half $y' = y \div n$, nên $y'$ nhỏ hơn $y$. Một số không thể vừa lớn hơn vừa nhỏ hơn $y$. Vậy hai loại không thể cùng đúng một lúc.
:::

## Vận tốc và thời gian

Với một chuyến đi có quãng đường cố định, vận tốc và thời gian tỉ lệ nghịch. Quãng đường là tích: quãng đường = vận tốc × thời gian. Đây là [[speed|vận tốc]] của Chương 4, được đọc theo một cách mới.

Với một thời gian cố định, câu chuyện thay đổi. Một chiếc ô tô chạy trong 2 giờ. Với vận tốc 50 km/h nó đi được 100 km, và với vận tốc 80 km/h nó đi được 160 km. Bây giờ vận tốc và quãng đường tỉ lệ thuận, với tỉ số 2, là thời gian. Cùng ba đại lượng cho một quan hệ tỉ lệ nghịch hoặc một quan hệ tỉ lệ thuận. Điều đó phụ thuộc vào đại lượng nào không đổi.

::: example ex:ivp-speed-fixed (Đại lượng nào cố định?)
1. Một bạn chạy 10 km. Vận tốc và thời gian của bạn ấy tỉ lệ nghịch, vì quãng đường cố định.
2. Một bạn chạy trong 1 giờ. Vận tốc của bạn ấy và quãng đường tỉ lệ thuận, vì thời gian cố định.
3. Một bạn chạy với vận tốc 12 km/h. Thời gian và quãng đường tỉ lệ thuận, vì vận tốc cố định.
:::

## Các phần chia và độ lớn của một phần

Một giải thưởng 600 được chia đều. Số người thắng và độ lớn của mỗi phần tỉ lệ nghịch với tích không đổi 600. Hai người thắng mỗi người được 300, 3 người thắng mỗi người được 200, và 5 người thắng mỗi người được 120.

Nếu mỗi người thắng được cùng một số tiền cố định, chẳng hạn 50, thì câu chuyện là tỉ lệ thuận. Số người thắng và tổng số tiền trả ra tỉ lệ thuận: 2 người thắng tốn 100, 3 người thắng tốn 150. Một lần nữa, hãy hỏi cái gì cố định: tổng lượng, hay độ lớn của một phần.

## Những câu chuyện không phải cả hai

Nhiều câu chuyện không tỉ lệ thuận cũng không tỉ lệ nghịch. Đây là ba câu chuyện.

::: example ex:ivp-neither (Không tỉ lệ thuận, không tỉ lệ nghịch)
1. Một chuyến taxi có giá 30 khi bắt đầu và 10 cho mỗi ki-lô-mét. Giá của 1 km là 40 và giá của 2 km là 50. Các tỉ số $40 \div 1$ và $50 \div 2$ khác nhau, và các tích $1 \times 40$ và $2 \times 50$ cũng khác nhau.
2. Tuổi và chiều cao của một đứa trẻ: chúng cùng tăng, nhưng chiều cao không gấp đôi khi tuổi gấp đôi.
3. Lượng nước còn lại trong bể ở @fig:ivp-tank: nó giảm khi thời gian tăng, nhưng tích không như nhau.
:::

::: pitfall pit:ivp-direction-only (Quyết định chỉ bằng hướng thay đổi)
Ravi thấy bảng $x = 1, 2, 4$ và $y = 9, 7, 3$. Bạn ấy nói: “Khi $x$ tăng, $y$ giảm, nên chúng tỉ lệ nghịch.” Nhưng $1 \times 9 = 9$, $2 \times 7 = 14$ và $4 \times 3 = 12$. Các tích không như nhau. “Nhiều hơn thì ít hơn” là một gợi ý, không phải một phép thử. Hãy luôn tính các tích.
:::

::: check chk:ivp-direct-inverse
Với mỗi bảng, hãy quyết định $x$ và $y$ tỉ lệ thuận, tỉ lệ nghịch hay không phải cả hai. Hãy cho biết hằng số nếu có.

1. $x$: 2, 4, 5; $y$: 10, 5, 4.
2. $x$: 2, 4, 5; $y$: 6, 12, 15.
3. $x$: 2, 4, 5; $y$: 12, 8, 6.
4. Một bể bơi được bơm đầy bằng các vòi nước giống hệt nhau. Số vòi nước và thời gian bơm đầy bể tỉ lệ thuận, tỉ lệ nghịch hay không phải cả hai? Bạn giả thiết điều gì?
:::
