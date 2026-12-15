---
title: Chia cho 10, 100 và 1000
source: content/S4-big-numbers/04-multiply-by-ten/03-tens4-dividing.md
source_hash: "de88e1d9"
translator: agent
reviewed_by: ""
---

Phép chia làm ngược lại phép nhân (S3, Chương 6). Nhân với 10 dời các chữ số sang trái, nên chia cho 10 dời chúng trở lại sang phải. Trong mục này bạn chia các số có tận cùng là các chữ số 0.

## Trở lại sang phải

$360 \div 10$ bằng bao nhiêu? Hãy hỏi: số nào nhân với 10 thì được 360? Bạn biết rằng $36 \times 10 = 360$. Vậy $360 \div 10 = 36$.

Trên bảng giá trị theo hàng, các chữ số dời sang phải một hàng, và chữ số 0 ở hàng đơn vị bị bỏ đi. Hãy nhìn @fig:tens4-divide (a).

::: figure fig:tens4-divide {fig=s4-tens4-divide width=0.95}
(a) $360 \div 10$: chữ số 3 và chữ số 6 dời sang phải một hàng, và chữ số 0 bị bỏ đi: 36. (b) $4500 \div 100$: chữ số 4 và chữ số 5 dời sang phải hai hàng, và hai chữ số 0 bị bỏ đi: 45.
:::

Tương tự, chia cho 100 dời các chữ số sang phải hai hàng, và chia cho 1000 dời chúng đi ba hàng.

::: proposition prop:tens4-divide (Chia cho 10, 100 và 1000)
Lấy một số tự nhiên có tận cùng là ít nhất một chữ số 0. Khi chia cho 10, mỗi chữ số dời sang phải một hàng, và chữ số 0 cuối cùng bị bỏ đi. Một số có tận cùng là ít nhất hai chữ số 0, khi chia cho 100, mất đi hai chữ số 0. Một số có tận cùng là ít nhất ba chữ số 0, khi chia cho 1000, mất đi ba chữ số 0.
:::

::: proof (Vì sao lại như vậy)
Lấy 4500. Bỏ hai chữ số 0 cuối cùng của nó, bạn được 45. Nhân với 100 đặt lại hai chữ số 0 đó: $45 \times 100 = 4500$ (@prop:tens4-hundred-thousand). Vậy 45 là số mà nhân với 100 thì được 4500, và đó chính là ý nghĩa của $4500 \div 100$. Cùng lý do đó đúng với 10, với 1000 và với mọi số có đủ chữ số 0 ở tận cùng.
:::

## Các gói 100 chiếc

Bây giờ trường có 4500 chiếc bút chì. Trường đóng chúng thành các gói 100 chiếc. Trường cần bao nhiêu gói? Đó là $4500 \div 100 = 45$ gói. Hãy nhìn @fig:tens4-packs: 4 hàng, mỗi hàng 10 gói, là 4000 chiếc bút chì, và một hàng 5 gói là 500 chiếc bút chì.

::: figure fig:tens4-packs {fig=s4-tens4-packs width=0.7}
4500 chiếc bút chì trong các gói 100 chiếc: bốn hàng 10 gói và một hàng 5 gói. Đó là 45 gói.
:::

::: example ex:tens4-divide (Chia cho 10, 100 và 1000)
Tính (a) $6300 \div 10$, (b) $6300 \div 100$ và (c) $72\,000 \div 1000$.

*Đáp án.* (a) Một chữ số 0 bị bỏ đi: 630. Thử lại: $630 \times 10 = 6300$. (b) Hai chữ số 0 bị bỏ đi: 63. Thử lại: $63 \times 100 = 6300$. (c) Ba chữ số 0 bị bỏ đi: 72. Thử lại: $72 \times 1000 = 72\,000$.
:::

::: pitfall pit:tens4-zero-middle (Chỉ bỏ các chữ số 0 ở tận cùng)
Kim viết $4050 \div 10 = 45$. Bạn ấy đã bỏ cả hai chữ số 0. Nhưng chỉ có chữ số 0 ở hàng đơn vị bị bỏ đi. Chữ số 0 ở giữa giữ chỗ cho hàng chục, và nó cũng dời đi: $4050 \div 10 = 405$. Thử lại: $405 \times 10 = 4050$.
:::

Trong chương này chúng ta chỉ chia những số có tận cùng là đủ chữ số 0. Ví dụ, $4050 \div 100$ không chia hết: 4050 là 40 trăm và thêm 50. Chương 6 chỉ cho bạn cách chia một số bất kỳ.

::: check chk:tens4-dividing
1. Tính $870 \div 10$, $5600 \div 100$ và $9000 \div 1000$.
2. Một hộp đựng 10 quả trứng. 1200 quả trứng xếp đầy bao nhiêu hộp?
3. Ben viết $3080 \div 10 = 38$. Đáp án đúng là gì?
:::
