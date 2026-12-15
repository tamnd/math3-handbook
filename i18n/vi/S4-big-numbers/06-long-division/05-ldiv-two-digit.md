---
title: Chia cho số có hai chữ số
source: content/S4-big-numbers/06-long-division/05-ldiv-two-digit.md
source_hash: "025fb22e"
translator: agent
reviewed_by: ""
---

Bốn bước vẫn giữ nguyên khi số chia có hai chữ số. Chỉ có bước đầu tiên là khó hơn: bạn không thuộc lòng bảng nhân 12 hay bảng nhân 36. Có hai cách để tìm mỗi chữ số. Bạn có thể viết ra bảng nhân của số chia, hoặc bạn có thể ước lượng rồi thử.

## Viết bảng nhân của số chia

Một trường học có 936 cái ghế và xếp 12 cái ghế vào mỗi hàng. Có bao nhiêu hàng? Ta cần tính $936 \div 12$. Trước tiên, Kim viết bảng nhân 12 trong @fig:s4-ldiv-936x12 (a). Bạn ấy cộng thêm 12 mỗi lần: 12, 24, 36, và cứ thế cho đến 108.

::: figure fig:s4-ldiv-936x12 {fig=s4-ldiv-936x12 width=0.85}
$936 \div 12$. (a) Bảng nhân 12 đến $9 \times 12 = 108$. Hai tích mà phép chia dùng đến được đánh dấu. (b) Phép chia nhiều chữ số: $936 \div 12 = 78$.
:::

Bây giờ bạn ấy chia, như trong @fig:s4-ldiv-936x12 (b).

1. 9 trăm thì quá ít cho 12, nên không có chữ số nào đặt trên chữ số 9. Bắt đầu với 93 chục.
2. Trong bảng, 84 không lớn hơn 93, nhưng 96 lớn hơn 93. Vậy chữ số đó là 7. Viết 7 ở trên chữ số 3. Nhân: $7 \times 12 = 84$. Trừ: $93 - 84 = 9$.
3. Hạ 6: 96 đơn vị. Bảng cho biết $8 \times 12 = 96$. Viết 8 ở trên chữ số 6. Trừ: 0.

Vậy $936 \div 12 = 78$, và trường có 78 hàng ghế. Thử lại: $78 \times 12 = 156 + 780 = 936$.

## Ước lượng rồi thử

Viết một bảng nhân thì tốn thời gian. Một cách khác là ước lượng mỗi chữ số rồi thử lại nó. Với 93 chục chia đều cho 12, hãy coi 12 là khoảng 10: 93 chia đều cho 10 thì được khoảng 9. Rồi thử chữ số đoán đó, như trong @fig:s4-ldiv-tries.

::: figure fig:s4-ldiv-tries {fig=s4-ldiv-tries width=1}
Ba lần thử chữ số đầu tiên của $936 \div 12$. 9 và 8 cho các tích lớn hơn 93. 7 cho 84, và số còn lại 9 nhỏ hơn 12, nên chữ số đó là 7.
:::

Đoán 9 thì được $9 \times 12 = 108$, lớn hơn 93, nên 9 là quá lớn. Đoán 8 thì được 96, vẫn quá lớn. Đoán 7 thì được 84, và $93 - 84 = 9$. Số còn lại 9 nhỏ hơn 12, nên 7 là chữ số phù hợp.

::: proposition prop:ldiv-digit (Chữ số đúng)
Một chữ số của thương là đúng khi hai điều sau đều đúng. Tích của nó với số chia không lớn hơn số bạn đang có. Và số còn lại sau phép trừ nhỏ hơn số chia.
:::

::: proof (Vì sao lại như vậy)
Tích là số khối mà ta chia đi, và ta không thể chia đi nhiều khối hơn số khối ta có. Vì vậy tích không lớn hơn số đó. Số còn lại là phần còn lại. Nếu số còn lại bằng số chia hoặc lớn hơn, mỗi khay còn có thể nhận thêm một nữa, và chữ số đó là quá nhỏ. Vậy chỉ có một chữ số vượt qua cả hai phép thử, như trong @fig:s4-ldiv-tries.
:::

## Số có bốn chữ số chia cho số có hai chữ số

::: example ex:ldiv-9072 (Ba vòng với một bảng nhân)
Tính $9072 \div 36$. Hãy nhìn @fig:s4-ldiv-9072.

- 9 nghìn thì quá ít cho 36. Bắt đầu với 90 trăm. Trong bảng nhân 36, 72 vừa đủ còn 108 thì quá lớn, nên viết 2. $90 - 72 = 18$.
- Hạ 7: 187 chục. 180 vừa đủ còn 216 thì quá lớn, nên viết 5. $187 - 180 = 7$.
- Hạ 2: 72 đơn vị. $72 = 2 \times 36$, nên viết 2. Số còn lại là 0.

Vậy $9072 \div 36 = 252$. Thử lại: $252 \times 36 = 1512 + 7560 = 9072$.
:::

::: figure fig:s4-ldiv-9072 {fig=s4-ldiv-9072 width=0.85}
$9072 \div 36$. (a) Bảng nhân 36 đến $9 \times 36 = 324$, với các tích mà phép chia dùng đến được đánh dấu. (b) Phép chia nhiều chữ số: $9072 \div 36 = 252$.
:::

::: pitfall pit:ldiv-guess-low (Một ước lượng có thể quá nhỏ)
Ben chia 187 chục cho 36. Bạn ấy coi 36 là khoảng 40, và 187 chia đều cho 40 thì được khoảng 4. Bạn ấy viết 4: $4 \times 36 = 144$, và $187 - 144 = 43$. Nhưng 43 lớn hơn 36, nên vẫn còn đủ cho một lần 36 nữa. Chữ số đó là 5, chứ không phải 4. Sau mỗi lần đoán, hãy luôn nhìn số còn lại.
:::

Một ước lượng cho bạn chữ số đoán đầu tiên, và số còn lại cho biết nên tăng hay giảm. Nếu tích quá lớn, hãy thử chữ số nhỏ hơn một. Nếu số còn lại bằng số chia hoặc lớn hơn, hãy thử chữ số lớn hơn một.

::: check chk:ldiv-two-digit
1. Tính $768 \div 12$. Hãy viết bảng nhân 12 trước.
2. Tính $925 \div 25$. Hãy ước lượng mỗi chữ số, rồi thử lại nó.
3. Tính $2604 \div 21$, và thử lại đáp số của bạn bằng phép nhân.
:::
