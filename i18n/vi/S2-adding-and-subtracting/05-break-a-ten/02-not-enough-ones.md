---
title: Khi không đủ đơn vị
source: content/S2-adding-and-subtracting/05-break-a-ten/02-not-enough-ones.md
source_hash: "75339426"
translator: agent
reviewed_by: ""
---

Bây giờ hãy tìm $52 - 17$, như Lan đã làm với các que tính. Xếp 52 bằng 5 thanh và 2 khối nhỏ, như trong @fig:break-ten-steps (a). Bạn phải lấy đi 1 thanh và 7 khối nhỏ. Lấy một thanh thì dễ. Nhưng chỉ có 2 khối nhỏ, mà bạn cần 7.

::: figure fig:break-ten-steps {fig=s2-break-ten-steps width=1}
$52 - 17$ bằng các khối. (a) 52 là 5 thanh và 2 khối nhỏ. (b) Một thanh bây giờ là mười khối nhỏ (màu trắng): 4 thanh và 12 khối nhỏ. (c) Lấy đi 1 thanh và 7 khối nhỏ.
:::

Vậy hãy đổi một thanh lấy mười khối nhỏ. Trong @fig:break-ten-steps (b), mười khối mới có màu trắng. Bây giờ có 4 thanh và 12 khối nhỏ. Đó vẫn là 52, vì một thanh là mười khối nhỏ (@prop:break-a-hundred). Ta nói rằng ta tách một chục.

Bây giờ đã đủ đơn vị. Lấy đi 7 khối nhỏ và 1 thanh, như trong @fig:break-ten-steps (c). Còn lại 3 thanh và 5 khối nhỏ. Vậy $52 - 17 = 35$.

Khi bạn tách một chục của số ở trên thành mười đơn vị để có thể trừ, ta nói bạn **mượn** một chục. Từ này có từ lâu, và nhiều người lớn dùng nó. Ở trường, phép trừ như thế này được gọi là phép trừ có nhớ. Nhưng hãy cẩn thận: sau đó không có gì được trả lại cả. Mượn nghĩa là tách một chục. Chục đó vẫn ở trong số, dưới dạng mười đơn vị, nên số không thay đổi.

::: proposition prop:brk-break-ten-to-subtract (Tách một chục để trừ)
Nếu số ở trên có ít đơn vị hơn số mà bạn lấy đi, hãy tách một chục của số ở trên thành mười đơn vị. Số ở trên vẫn giữ nguyên. Nó có ít hơn một chục và nhiều hơn mười đơn vị, và bây giờ nó có đủ đơn vị.
:::

::: proof (Vì sao lại như vậy)
Một chục là mười đơn vị, nên việc đổi không làm thay đổi số ở trên (@prop:break-a-hundred). Và sau khi đổi, lúc nào cũng đủ đơn vị. Số ở trên bây giờ có ít nhất 10 đơn vị. Số mà bạn lấy đi có nhiều nhất 9 đơn vị, vì một chữ số không bao giờ lớn hơn 9.
:::

## Viết lần tách

Bạn không cần lần nào cũng vẽ các khối. @fig:break-written (a) cho thấy 52 sau khi tách, trong một bảng giá trị theo hàng: 4 chục và 12 đơn vị. Trong @fig:break-written (b), ta viết cùng lần tách đó theo cột. Gạch số 5 ở hàng chục và viết 4 ở trên nó. Gạch số 2 ở hàng đơn vị và viết 12 ở trên nó. Sau đó trừ: đơn vị $12 - 7 = 5$, chục $4 - 1 = 3$.

::: figure fig:break-written {fig=s2-break-written width=0.9}
52 sau khi tách. (a) Trong bảng giá trị theo hàng: 4 chục và 12 đơn vị. (b) Theo cột: số 5 bị gạch thành 4, số 2 bị gạch thành 12, và kết quả là 35.
:::

Các số nhỏ ở trên cho thấy số ở trên sau khi tách. Luôn nhìn hàng đơn vị trước. Nếu đủ đơn vị, bạn không cần tách. Nếu không đủ đơn vị, hãy tách một chục.

::: example ex:brk-ninety-one (Chín mươi mốt trừ bốn mươi sáu)
$91 - 46$ bằng bao nhiêu? Có 1 đơn vị, mà bạn cần 6 đơn vị. Vậy hãy tách một chục: 91 là 8 chục và 11 đơn vị. Đơn vị: $11 - 6 = 5$. Chục: $8 - 4 = 4$. Vậy $91 - 46 = 45$. Kiểm tra: $45 + 46 = 91$.
:::

::: example ex:brk-seventy (Chữ số 0 ở hàng đơn vị)
$70 - 28$ bằng bao nhiêu? Có 0 đơn vị, mà bạn cần 8. Tách một chục: 70 là 6 chục và 10 đơn vị. Đơn vị: $10 - 8 = 2$. Chục: $6 - 2 = 4$. Vậy $70 - 28 = 42$.
:::

::: pitfall pit:brk-smaller-from-larger (Đừng lấy chữ số lớn trừ chữ số bé)
Ben viết $52 - 17 = 45$, như trong @fig:break-pitfall (a). Ở cột đơn vị, bạn ấy thấy 2 và 7. Bạn ấy không lấy 2 trừ 7 được, nên bạn ấy lấy 7 trừ 2 và viết 5. Nhưng 52 có 2 đơn vị, và bạn phải lấy đi 7 đơn vị từ chúng, chứ không phải lấy 2 đơn vị từ 7. Kiểm tra kết quả của Ben bằng một phép cộng, như trong @fig:break-pitfall (b): $45 + 17 = 62$, không phải 52. Vậy 45 là sai. Luôn lấy chữ số ở trên trừ chữ số ở dưới. Nếu chữ số ở trên quá bé, hãy tách một chục.
:::

::: figure fig:break-pitfall {fig=s2-break-pitfall width=0.8}
(a) Kết quả sai của Ben: ở hàng đơn vị, bạn ấy đã lấy 7 trừ 2. (b) Phép kiểm tra: $45 + 17 = 62$, mà 62 không phải là 52.
:::

::: check chk:brk-not-enough
1. Tính $43 - 18$.
2. Tính $80 - 34$.
3. Bạn có cần tách một chục cho $65 - 32$ không? Cho $65 - 38$ thì sao? Tìm cả hai kết quả.
:::
