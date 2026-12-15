---
title: Số tròn chục nhân số tròn trăm
source: content/S4-big-numbers/04-multiply-by-ten/04-tens4-tens-and-hundreds.md
source_hash: "a6073ef4"
translator: agent
reviewed_by: ""
---

Ở S3 bạn đã tính $3 \times 40$: đó là $3 \times 4 = 12$ chục, tức là 120. Trong mục này cả hai số đều có tận cùng là các chữ số 0, như trong $30 \times 400$.

## Các khối một nghìn

Hãy nhìn @fig:tens4-array. Hình cho thấy một hình chữ nhật dài 400 và cao 30, như ở S3, Chương 9. Hãy cắt 400 thành 4 phần 100, và cắt 30 thành 3 phần 10. Bạn được 3 hàng, mỗi hàng 4 khối.

::: figure fig:tens4-array {fig=s4-tens4-array width=0.85}
Một hình chữ nhật dài 400 và cao 30, được cắt thành 3 hàng và 4 cột khối. Mỗi khối là 10 nhân 100, nên nó là 1000. Có $3 \times 4 = 12$ khối: $12\,000$.
:::

Mỗi khối là 10 nhân 100, nên nó là $10 \times 100 = 1000$. Có $3 \times 4 = 12$ khối. Vậy hình chữ nhật là 12 nghìn: $30 \times 400 = 12\,000$.

::: proposition prop:tens4-multiples (Nhân các chữ số, rồi nhân các số tròn chục)
Muốn nhân hai số có tận cùng là các chữ số 0, như $30 \times 400$, hãy nhân các số đứng trước các chữ số 0: $3 \times 4 = 12$. Rồi nhân với 10 cho mỗi chữ số 0 ở tận cùng của hai số. Ở đây có ba chữ số 0: $12 \times 1000 = 12\,000$.
:::

::: proof (Vì sao lại như vậy)
30 là 3 chục và 400 là 4 trăm. Trong @fig:tens4-array, 3 chục cắt hình chữ nhật thành 3 hàng, và 4 trăm cắt nó thành 4 cột. Vậy có $3 \times 4$ khối, và mỗi khối là $10 \times 100 = 1000$. Ba chữ số 0 của 10 và 100 chính là ba chữ số 0 của 30 và 400.
:::

::: example ex:tens4-multiples (Số tròn chục nhân số tròn trăm)
Tính (a) $20 \times 300$, (b) $60 \times 700$ và (c) $200 \times 3000$.

*Đáp án.* (a) $2 \times 3 = 6$, và ba chữ số 0: 6000. (b) $6 \times 7 = 42$, và ba chữ số 0: $42\,000$. (c) $2 \times 3 = 6$, và năm chữ số 0: $600\,000$.
:::

::: pitfall pit:tens4-table-zero (Một chữ số 0 từ bảng nhân)
Ben viết $50 \times 40 = 200$. Bạn ấy tính $5 \times 4 = 20$ và viết thêm một chữ số 0 vào sau. Nhưng 50 và 40 có hai chữ số 0, nên 20 cần thêm hai chữ số 0 nữa: $50 \times 40 = 2000$. Chữ số 0 của 20 đến từ bảng nhân, và nó không phải là một trong hai chữ số 0 kia.
:::

## Trò chơi: Thẻ số 0

Người chơi: từ 2 người trở lên. Bạn cần các tấm thẻ ghi các chữ số từ 1 đến 9, và mỗi người chơi có một thẻ “0” và một thẻ “00”. Số đích là $10\,000$.

1. Mỗi người chơi lấy ba thẻ chữ số.
2. Chọn hai trong số các thẻ chữ số của bạn. Đặt thẻ 0 của bạn sau một thẻ và thẻ 00 của bạn sau thẻ kia. Bạn được hai số, như 30 và 400.
3. Nhân hai số của bạn và nói tích.
4. Người chơi có tích gần $10\,000$ nhất thắng ván đó.
5. Đặt các thẻ chữ số trở lại, trộn chúng, và chơi tiếp.

@fig:tens4-game cho thấy một ván chơi.

::: figure fig:tens4-game {fig=s4-tens4-game width=0.95}
(a) Ben chọn các thẻ 3 và 4: $30 \times 400 = 12\,000$, nhiều hơn số đích 2000. (b) Kim chọn các thẻ 2 và 5: $20 \times 500 = 10\,000$, đúng bằng số đích.
:::

Trong ván này, Ben có các thẻ 3, 4 và 7. Bạn ấy chọn 3 và 4, vì $3 \times 4 = 12$ gần 10. Kim có 2, 5 và 8, và $2 \times 5 = 10$. Kim thắng ván này.

Hãy cùng trao đổi về trò chơi. Chữ số nào nhận thẻ 00 thì có quan trọng không? Hãy thử $30 \times 400$ và $300 \times 40$. Bạn nên chọn hai chữ số nào để đến gần $10\,000$?

::: check chk:tens4-tens-and-hundreds
1. Tính $40 \times 200$ và $90 \times 300$.
2. Tính $50 \times 60$ và $500 \times 60$.
3. Trong trò chơi, Lan có các thẻ 3, 6 và 9. Bạn ấy nên chọn hai thẻ nào?
:::
