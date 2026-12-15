---
title: Tìm số bị giấu
source: content/S3-multiplying-and-dividing/11-stories-in-two-steps/03-find-the-hidden-number.md
source_hash: "ed6dc188"
translator: agent
reviewed_by: ""
---

Mẹ của Lan mua 3 hộp trứng, mỗi hộp 6 quả. Mẹ dùng 7 quả để làm một cái bánh. Còn lại bao nhiêu quả trứng? Câu hỏi cần số trứng mẹ đã mua, nhưng câu chuyện không cho số đó. Số đó được giấu trong câu chuyện. Hãy tìm nó trước, rồi mới trả lời câu hỏi. @fig:tws-steps cho thấy hai bước.

::: figure fig:tws-steps {fig=s3-tws-steps width=1}
Số trứng của mẹ Lan. Bước 1: một đoạn gồm 3 phần bằng nhau, mỗi phần 6, cho số trứng mẹ mua. Bước 2: cùng đoạn đó, chia thành 7 quả trứng mẹ dùng và số trứng còn lại.
:::

- Bước 1. Mẹ mua 3 hộp, mỗi hộp 6 quả trứng, nên có $3 \times 6 = 18$ quả trứng.
- Bước 2. Mẹ dùng 7 trong số 18 quả trứng, nên còn lại $18 - 7 = 11$ quả trứng.

::: proposition prop:tws-hidden (Tìm số bị giấu trước tiên)
Trong một câu chuyện có hai bước, bước thứ nhất tìm một số mà câu chuyện không cho. Bước thứ hai dùng số đó để trả lời câu hỏi.
:::

::: proof (Vì sao lại như vậy)
Mỗi bước dùng hai số mà bạn đã biết và tìm ra một số mới. Câu hỏi cần một số mà câu chuyện không cho. Vậy bước thứ nhất tìm số đó từ hai số của câu chuyện. Sau đó, câu hỏi có đủ mọi số nó cần, và bước thứ hai trả lời câu hỏi.
:::

::: example ex:tws-share-after (Gộp lại, rồi chia đều)
Ben có 14 tấm thẻ và Kim có 10 tấm thẻ. Hai bạn gộp thẻ lại và chia đều cho 4 người bạn. Mỗi người bạn được bao nhiêu tấm thẻ? Số bị giấu là số thẻ của cả hai bạn. Bước 1: $14 + 10 = 24$ tấm thẻ. Bước 2: $24 \div 4 = 6$ tấm thẻ cho mỗi người bạn.
:::

::: pitfall pit:tws-extra (Một số mà bạn không cần)
Một xe buýt có 4 hàng ghế, mỗi hàng 10 ghế. Xe buýt đi 50 km ra biển. Có 8 ghế trống. Có bao nhiêu bạn nhỏ ngồi trên xe buýt? Kim cộng cả 50 km. Nhưng quãng đường không làm thay đổi số ghế. Bước 1: $4 \times 10 = 40$ ghế. Bước 2: $40 - 8 = 32$ bạn nhỏ. Trước khi bắt đầu, hãy hỏi xem câu hỏi cần những số nào.
:::

::: check chk:tws-hidden
1. Một cửa hàng có 5 cái kệ, mỗi kệ có 9 món đồ chơi. Cửa hàng bán 12 món đồ chơi. Còn lại bao nhiêu món đồ chơi?
2. Kim đọc 8 trang mỗi ngày trong 4 ngày. Sau đó bạn ấy đọc thêm 5 trang nữa. Tất cả bạn ấy đọc bao nhiêu trang?
3. 3 bạn nhỏ, mỗi bạn có 7 cái kẹo. Các bạn gộp kẹo lại và chia đều cho 7 người bạn. Mỗi người bạn được bao nhiêu cái kẹo?
:::
