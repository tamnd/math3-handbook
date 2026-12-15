---
title: Bài toán có hai bước
source: content/S2-adding-and-subtracting/08-bar-model/04-two-step-stories.md
source_hash: "e6b9a93d"
translator: agent
reviewed_by: ""
---

Một cửa hàng có 400 quả táo. Cửa hàng bán 125 quả vào buổi sáng và 168 quả vào buổi chiều. Còn lại bao nhiêu quả táo? Câu chuyện này cần hai bước. Vẽ một đoạn cho 400 quả táo, và chia nó thành ba phần: số táo bán vào buổi sáng, số táo bán vào buổi chiều, và số táo còn lại. Hãy nhìn @fig:bar-two-steps.

::: figure fig:bar-two-steps {fig=s2-bar-two-steps width=1}
400 quả táo của cửa hàng. Ba phần là số táo bán vào buổi sáng, số táo bán vào buổi chiều, và số táo còn lại.
:::

Có hai cách để tìm phần còn thiếu.

- Bớt đi từng phần một. Sau buổi sáng, còn lại $400 - 125 = 275$ quả táo. Sau buổi chiều, còn lại $275 - 168 = 107$ quả táo.
- Gộp hai phần đã biết lại trước. Cửa hàng bán $125 + 168 = 293$ quả táo. Khi đó còn lại $400 - 293 = 107$ quả táo.

Cả hai cách đều cho 107 quả táo. Đoạn thẳng cho thấy lý do: hai phần đã bán nằm cạnh nhau, nên bạn có thể bớt chúng đi từng phần một hoặc cả hai cùng lúc.

::: proposition prop:bar-two-away (Bớt đi hai phần)
Để bớt đi hai số, bạn có thể bớt chúng đi từng số một, hoặc cộng chúng lại rồi bớt đi tổng. Kết quả như nhau. Chẳng hạn, $400 - 125 - 168 = 400 - 293$.
:::

::: proof (Vì sao lại như vậy)
Vẽ tổng thể thành một đoạn có ba phần: số thứ nhất mà bạn bớt đi, số thứ hai mà bạn bớt đi, và phần còn lại. Bớt đi phần thứ nhất rồi phần thứ hai thì còn lại phần thứ ba. Bớt đi hai phần cùng lúc cũng còn lại đúng phần thứ ba đó.
:::

::: example ex:bar-more-together (Nhiều hơn, rồi gộp lại)
Lan có 36 vỏ sò. Ben có nhiều hơn Lan 18 vỏ sò. Cả hai bạn có bao nhiêu vỏ sò? Vẽ một đoạn cho Lan, và dưới nó một đoạn cho Ben, như trong @fig:bar-more-together. Đoạn của Ben dài bằng đoạn của Lan và thêm 18. Bước 1: Ben có $36 + 18 = 54$ vỏ sò. Bước 2: cả hai bạn có $36 + 54 = 90$ vỏ sò.
:::

::: figure fig:bar-more-together {fig=s2-bar-more-together width=0.75}
Lan có 36 vỏ sò. Ben có nhiều hơn Lan 18 vỏ sò. Dấu ngoặc ở bên phải cho thấy tất cả vỏ sò của hai bạn.
:::

::: pitfall pit:bar-first-step-only (Trả lời đúng câu hỏi của câu chuyện)
Kim giải câu chuyện về các vỏ sò. Bạn ấy tìm được Ben có 54 vỏ sò, và bạn ấy viết 54 làm kết quả. Nhưng câu chuyện hỏi cả hai bạn có bao nhiêu vỏ sò. Sau mỗi bước, hãy đọc lại câu hỏi. Số bạn vừa tìm được có phải là số mà câu chuyện hỏi không? Ở đây thì không: kết quả là 90.
:::

::: example ex:bar-train (Người lên và người xuống)
Một đoàn tàu có 254 người. Ở một ga, 86 người xuống tàu, và 139 người lên tàu. Bây giờ có bao nhiêu người trên tàu? Bước 1: $254 - 86 = 168$ người ở lại trên tàu. Bước 2: có $168 + 139 = 307$ người trên tàu. Ước lượng để kiểm tra: $250 - 90 + 140 = 300$, gần 307.
:::

::: check chk:bar-two-steps
1. Ben có 500 điểm. Bạn ấy mất 150 điểm rồi 220 điểm. Bây giờ bạn ấy có bao nhiêu điểm? Hãy tìm kết quả theo hai cách.
2. Một trang trại có 128 con gà mái. Trang trại có nhiều hơn số gà mái 45 con vịt. Trang trại có tất cả bao nhiêu con gà mái và vịt?
3. Một giá sách có 63 quyển sách. Lan lấy đi 18 quyển, rồi bạn ấy đặt 27 quyển trở lại. Bây giờ trên giá có bao nhiêu quyển sách?
:::
