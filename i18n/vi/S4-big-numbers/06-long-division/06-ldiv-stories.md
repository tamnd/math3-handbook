---
title: Số dư trong các bài toán
source: content/S4-big-numbers/06-long-division/06-ldiv-stories.md
source_hash: "3d88c180"
translator: agent
reviewed_by: ""
---

Ở S3, Chương 7, bạn đã học rằng bài toán quyết định ta làm gì với số dư. Điều này cũng đúng với các số lớn. Một phép chia nhiều chữ số cho ta thương và số dư. Rồi hãy đọc lại câu hỏi.

## Thêm một nhóm, hay chỉ các nhóm đủ

150 bạn nhỏ đi dã ngoại, và mỗi xe buýt có 32 chỗ ngồi. Các bạn cần bao nhiêu xe buýt? $150 \div 32 = 4 \text{ r } 22$. Bốn xe buýt đã đầy, và 22 bạn vẫn còn đang chờ, như trong @fig:s4-ldiv-buses. Các bạn ấy cũng cần một xe buýt, nên trường cần 5 xe buýt.

::: figure fig:s4-ldiv-buses {fig=s4-ldiv-buses width=1}
150 bạn nhỏ đi các xe buýt 32 chỗ. Bốn xe buýt đã đầy. Xe buýt thứ năm chở 22 bạn cuối cùng và còn 10 chỗ trống.
:::

::: example ex:ldiv-pencils (Chỉ các gói đủ)
Một cửa hàng có 500 chiếc bút chì và xếp 12 chiếc bút chì vào mỗi gói. Cửa hàng có thể bán bao nhiêu gói đủ? $500 \div 12$: 5 trăm thì quá ít cho 12, nên bắt đầu với 50 chục. $4 \times 12 = 48$, nên viết 4, và còn lại 2 chục. Hạ 0: 20 đơn vị. $1 \times 12 = 12$, nên viết 1, và còn lại 8. Vậy $500 \div 12 = 41 \text{ r } 8$. Cửa hàng bán được 41 gói đủ, và còn lại 8 chiếc bút chì.
:::

::: example ex:ldiv-coins (Số dư là đáp số)
Kim có 100 đồng xu loại 1 và chia đều cho 8 người bạn, mỗi bạn cùng một số đồng xu. Kim còn lại bao nhiêu đồng xu? $100 \div 8 = 12 \text{ r } 4$. Mỗi bạn nhận được 12 đồng xu, và Kim giữ lại 4 đồng xu còn lại.
:::

::: pitfall pit:ldiv-half-bus (Không có một phần của xe buýt)
Ben viết: “Chúng ta cần 4 r 22 xe buýt.” Nhưng không ai có thể thuê “4 r 22” xe buýt. Câu hỏi hỏi về số xe buýt, và 22 bạn còn lại cần cả một xe buýt. Hãy viết đáp số bằng lời của bài toán: 5 xe buýt.
:::

## Trò chơi: Số dư lớn

Một trò chơi cho hai người chơi, với các tấm thẻ ghi các chữ số từ 1 đến 9.

1. Mỗi người chơi lấy 4 tấm thẻ. Một tấm thẻ là số chia, và ba tấm thẻ còn lại tạo thành số bị chia.
2. Mỗi người chơi làm phép chia nhiều chữ số và được số điểm bằng số dư.
3. Người chơi kia thử lại phép chia bằng phép nhân. Một phép chia sai được 0 điểm.
4. Người chơi đầu tiên được 20 điểm sẽ thắng.

@fig:s4-ldiv-game cho thấy hai lần thử với các tấm thẻ 3, 5, 9 và 8, với 8 là số chia.

::: figure fig:s4-ldiv-game {fig=s4-ldiv-game width=1}
Các tấm thẻ 3, 5, 9 và 8, với 8 là số chia. $593 \div 8 = 74 \text{ r } 1$ được 1 điểm. $935 \div 8 = 116 \text{ r } 7$ được 7 điểm.
:::

Số dư luôn nhỏ hơn số chia. Vì vậy với số chia 8, số điểm cao nhất là 7. Tấm thẻ nào làm số chia thì tốt? Một số chia nhỏ có bao giờ cho số điểm cao không?

::: check chk:ldiv-stories
1. Một trang trại xếp 200 quả trứng vào các hộp 12 quả. Trang trại xếp đầy được bao nhiêu hộp?
2. Một năm có 365 ngày. Một năm có bao nhiêu tuần trọn vẹn, và còn lại bao nhiêu ngày?
3. 130 bạn nhỏ ngồi theo các hàng 15 ghế. Các bạn cần bao nhiêu hàng ghế?
:::
