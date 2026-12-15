---
title: Nhớ các chục mới
source: content/S3-multiplying-and-dividing/08-big-times-small/04-carry-new-tens.md
source_hash: "fb0fe3c7"
translator: agent
reviewed_by: ""
---

Bạn cũng có thể viết các bước theo cột. Để tìm $4 \times 26$, hãy viết 26, và viết 4 dưới chữ số hàng đơn vị của nó, như trong @fig:bts-carry. Bắt đầu với hàng đơn vị: $4 \times 6 = 24$, tức là 2 chục và 4 đơn vị. Viết 4 vào cột đơn vị, và nhớ 2 chục lên đầu cột chục. Rồi đến hàng chục: $4 \times 2$ chục là 8 chục, thêm 2 chục đã nhớ là 10 chục. Viết 10. Tích là 104.

::: figure fig:bts-carry {fig=s3-bts-carry width=0.45}
$4 \times 26$ theo cột, có nhớ 2 chục: tích là 104.
:::

::: proposition prop:bts-carry (Đơn vị trước, rồi đến chục)
Để nhân theo cột, hãy nhân hàng đơn vị trước. Viết chữ số hàng đơn vị của tích đó, và nhớ các chục của nó. Rồi nhân hàng chục, và cộng thêm các chục đã nhớ.
:::

::: proof (Vì sao lại như vậy)
Các bước theo cột giống như lưới. $4 \times 6 = 24$ là phần hẹp, và $4 \times 20 = 80$ là phần rộng. Số 2 đã nhớ là 2 chục của 24, nên nó gộp vào 8 chục của 80: $80 + 24 = 104$.
:::

::: example ex:bts-three-times-45 (Ba túi 45)
Tìm $3 \times 45$. Hàng đơn vị: $3 \times 5 = 15$. Viết 5, nhớ 1. Hàng chục: $3 \times 4 = 12$, và $12 + 1 = 13$. Viết 13. Tích là 135.
:::

::: pitfall pit:bts-carry-last (Cộng số nhớ sau khi nhân)
Lan cộng số 2 đã nhớ vào chữ số hàng chục trước: $2 + 2 = 4$, rồi $4 \times 4 = 16$. Bạn ấy được 164. Nhưng số nhớ là các chục đã được nhân rồi. Hãy nhân trước, $4 \times 2 = 8$, rồi cộng số nhớ: $8 + 2 = 10$.
:::

## Trò chơi: Gần 100 nhất

Trò chơi cho hai người chơi trở lên, với các thẻ ghi chữ số từ 1 đến 9. Mỗi người chơi lấy 3 thẻ. Dùng hai thẻ để tạo một số có chục và đơn vị, rồi nhân nó với thẻ thứ ba. Người chơi có tích gần 100 nhất thắng ván đó. @fig:bts-game cho thấy hai cách thử với các thẻ 2, 3 và 6.

::: figure fig:bts-game {fig=s3-bts-game width=0.8}
Gần 100 nhất với các thẻ 2, 3 và 6: (a) $3 \times 26 = 78$ cách 100 là 22; (b) $2 \times 63 = 126$ cách 100 là 26.
:::

::: check chk:bts-carry
1. Tìm $2 \times 37$ theo cột.
2. Tìm $5 \times 24$ và $6 \times 18$ theo cột.
3. Trong trò chơi, Ben có các thẻ 1, 4 và 7. Hãy tìm các tích $7 \times 14$ và $4 \times 17$ của bạn ấy. Tích nào gần 100 hơn?
:::
