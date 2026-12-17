---
title: Ước lượng tích
source: content/S4-big-numbers/11-estimate-then-compute/02-est4-products.md
source_hash: "c64abb1b"
translator: agent
reviewed_by: ""
---

Bây giờ hãy quay lại hội trường ở @fig:est4-opening, với 38 hàng, mỗi hàng 24 ghế. Bạn có thể ước lượng $38 \times 24$ theo hai cách.

## Một tích nằm giữa hai tích

38 nằm giữa 30 và 40. 24 nằm giữa 20 và 30. Vậy số ghế nằm vừa giữa hai hình chữ nhật. Hãy nhìn @fig:est4-between.

::: figure fig:est4-between {fig=s4-est4-between width=0.7}
Ba hình chữ nhật có chung một góc. Hình chữ nhật 30 nhân 20 (600) nằm gọn trong hình chữ nhật 38 nhân 24 (912), và hình này nằm gọn trong hình chữ nhật 40 nhân 30 (1200).
:::

Hình chữ nhật 30 nhân 20 có $30 \times 20 = 600$ ô vuông. Nó nằm gọn trong hình chữ nhật 38 nhân 24. Hình chữ nhật 38 nhân 24 nằm gọn trong hình chữ nhật 40 nhân 30, là hình có $40 \times 30 = 1200$ ô vuông. Vậy $38 \times 24$ lớn hơn 600 và nhỏ hơn 1200.

::: proposition prop:est4-between (Một tích nằm giữa hai tích)
Nếu bạn làm cả hai thừa số của một tích nhỏ đi, tích sẽ nhỏ đi. Nếu bạn làm cả hai thừa số lớn lên, tích sẽ lớn lên. Vậy $30 \times 20 = 600$ nhỏ hơn $38 \times 24$, và $40 \times 30 = 1200$ lớn hơn $38 \times 24$.
:::

::: proof (Vì sao lại như vậy)
Một tích là số ô vuông trong một hình chữ nhật, như ở S3, Chương 9. Trong @fig:est4-between, hình chữ nhật 30 nhân 20 nằm gọn trong hình chữ nhật 38 nhân 24, nên nó có ít ô vuông hơn. Hình chữ nhật 38 nhân 24 nằm gọn trong hình chữ nhật 40 nhân 30, nên nó có ít ô vuông hơn hình đó. Điều này cũng đúng với hai hình chữ nhật bất kỳ mà một hình hẹp hơn và thấp hơn hình kia.
:::

Hai tích 600 và 1200 là chắc chắn, nhưng chúng cách nhau xa. Đáp án 912 của Ben nằm giữa hai tích đó. Đáp án 9120 của Lan thì không, nên nó sai.

## Làm tròn từng số

Để có một ước lượng gần hơn, hãy làm tròn từng số đến số tròn chục gần nhất: 38 gần 40, và 24 gần 20. Khi đó $40 \times 20 = 800$, như Kim đã tìm ra. Tích chính xác là 912.

Với các số lớn hơn, hãy làm tròn từng số sao cho nó chỉ có một chữ số khác 0. Khi đó bạn có thể nhân nhẩm, như ở Chương 4.

::: example ex:est4-product (Ước lượng một tích lớn)
Một xe tải chở 27 thùng. Mỗi thùng có 4836 cái đinh. Xe tải chở khoảng bao nhiêu cái đinh?

*Đáp án.* 4836 gần 5000, và 27 gần 30. Vậy xe tải chở khoảng $5000 \times 30 = 150\,000$ cái đinh. Tích chính xác là $4836 \times 27 = 130\,572$.
:::

Ước lượng không gần tích chính xác ở các chữ số cuối. Nhưng nó cho thấy đáp án có 6 chữ số và bắt đầu gần $100\,000$. Đáp án không phải là $13\,000$ và cũng không phải là một triệu.

::: pitfall pit:est4-count-zeros (Đếm đủ các chữ số 0)
Ben ước lượng $5000 \times 30$. Bạn ấy tính $5 \times 3 = 15$ và viết $15\,000$. Nhưng 5000 có ba chữ số 0 và 30 có một chữ số 0. Vậy phải viết thêm bốn chữ số 0 vào sau 15: $5000 \times 30 = 150\,000$. Viết sai số chữ số 0 thì ước lượng sẽ lớn gấp mười lần hoặc nhỏ đi mười lần.
:::

::: check chk:est4-products
1. $47 \times 33$ nằm giữa hai tích nào của các số tròn chục?
2. Ước lượng $47 \times 33$ bằng cách làm tròn từng số đến số tròn chục gần nhất.
3. Ước lượng $612 \times 48$.
:::
