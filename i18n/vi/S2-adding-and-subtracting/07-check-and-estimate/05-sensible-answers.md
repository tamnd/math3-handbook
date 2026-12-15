---
title: Kết quả có hợp lí không?
source: content/S2-adding-and-subtracting/07-check-and-estimate/05-sensible-answers.md
source_hash: "aff74462"
translator: agent
reviewed_by: ""
---

Có những phép kiểm tra nhanh đến mức bạn có thể làm mỗi lần. Bạn nhìn kết quả và hỏi: nó có hợp lí không? Đây là ba phép kiểm tra nhanh.

## Kiểm tra chữ số cuối cùng

Kim tìm $47 + 26$, và bạn ấy được 63. Hãy nhìn hàng đơn vị: $7 + 6 = 13$. Vậy tổng phải có tận cùng là 3. Kết quả của bạn ấy có tận cùng là 3, nên nó qua được phép kiểm tra này. Nhưng chữ số cuối cùng chưa nói lên tất cả, nên ta thử thêm một phép kiểm tra thứ hai ở dưới.

::: proposition prop:est-last-digit (Chữ số cuối cùng)
Chữ số hàng đơn vị của một tổng chỉ đến từ các chữ số hàng đơn vị của các số. Hãy cộng hai chữ số hàng đơn vị. Chữ số hàng đơn vị của tổng nhỏ đó là chữ số hàng đơn vị của tổng lớn.
:::

::: proof (Vì sao lại như vậy)
Khi bạn cộng theo cột, bạn cộng hàng đơn vị trước, và bạn viết chữ số hàng đơn vị của tổng đó. Số nhớ đi sang hàng chục, không bao giờ quay lại hàng đơn vị. Hàng chục và hàng trăm của các số không làm thay đổi cột đơn vị.
:::

Phép kiểm tra này cũng dùng được cho phép trừ. Trong $52 - 17$, chữ số hàng đơn vị của kết quả phải là chữ số hàng đơn vị của $12 - 7 = 5$. Vậy $52 - 17$ có tận cùng là 5. Kết quả 45 của Ben có tận cùng là 5 và qua được. Nhưng 45 là sai (@ex:est-find-mistake). Phép kiểm tra chữ số cuối cùng có thể phát hiện một số lỗi, chứ không phải tất cả.

## Kiểm tra độ lớn

Bây giờ hãy ước lượng $47 + 26$: $50 + 30 = 80$. Kết quả của Kim, 63, ở xa 80. Đó là dấu hiệu của một lỗi. Kim nhìn lại: bạn ấy quên nhớ. Đơn vị: $7 + 6 = 13$, viết 3, nhớ 1. Chục: $1 + 4 + 2 = 7$. Tổng là 73. Nó có tận cùng là 3, và nó gần 80. Bây giờ cả hai phép kiểm tra đều qua.

Bạn cũng có thể kiểm tra độ lớn mà không cần ước lượng. Khi bạn cộng hai số, tổng lớn hơn mỗi số. Khi bạn bớt đi một số, kết quả nhỏ hơn số mà bạn bắt đầu. Kết quả 5911 của Ben cho $286 + 315$ (trong câu chuyện ở đầu chương này) lớn hơn 1000. Nhưng cả hai số đều bé hơn 400, nên tổng bé hơn 800. Kết quả của bạn ấy không thể đúng.

::: example ex:est-catch (Những kết quả nào hợp lí?)
Ba bạn nhỏ tìm các phép tính. Ann viết $58 + 34 = 72$. Kiểm tra chữ số cuối cùng: $8 + 4 = 12$, nên tổng có tận cùng là 2. Qua được. Ước lượng: $60 + 30 = 90$. 72 cách 90 là 18. Nhưng một phép ước lượng từ các số tròn chục gần nhất cách tổng nhiều nhất là 10 (@prop:est-near). Vậy 72 không thể đúng. Tổng là 92. Tom viết $305 + 190 = 495$. Số đó có tận cùng là 5, và $300 + 200 = 500$ ở gần. Cả hai phép kiểm tra đều qua, và 495 là đúng. Mai viết $640 - 270 = 470$. Bớt đi cho ra một số nhỏ hơn, và 470 nhỏ hơn 640. Nhưng $640 - 270$ khoảng $600 - 300 = 300$, và 470 ở xa số đó. Kết quả là 370.
:::

::: pitfall pit:est-checks-pass (Qua được phép kiểm tra chưa chứng tỏ kết quả đúng)
Khi một phép kiểm tra nhanh không qua, là có một lỗi. Khi nó qua, kết quả vẫn có thể sai, như số 45 của Ben. Để chắc chắn, hãy làm ngược lại bước tính (@sec:undo-to-check). Các phép kiểm tra nhanh giúp bạn tìm ra những lỗi dễ thấy.
:::

## Trò chơi: Ước lượng nhanh

Đây là trò chơi cho hai người chơi trở lên. Dùng các thẻ có chữ số từ 1 đến 9. Lật bốn thẻ, và tạo ra hai số, mỗi số có hai chữ số. Mỗi người chơi nói một phép ước lượng của tổng, và thời gian rất ngắn: đếm đến năm. Sau đó tất cả người chơi cùng tính tổng. Người có phép ước lượng gần nhất được một điểm.

Trong @fig:est-game, các thẻ tạo ra $46 + 38$. Lan nói 80, và Ben nói 90. Tổng là 84. Lan cách 4, và Ben cách 6, nên Lan được điểm. Hãy chơi lại, và lần sau hãy trừ các số.

::: figure fig:est-game {fig=s2-est-game width=0.9}
Trò chơi Ước lượng nhanh. (a) Các thẻ tạo ra $46 + 38$. (b) Lan nói 80, và Ben nói 90. Tổng là 84, nên Lan gần hơn.
:::

::: check chk:est-sense
1. Chữ số cuối cùng của $268 + 357$ là gì? Đừng tính cả tổng.
2. Ben nói rằng $72 + 19 = 101$. Phép kiểm tra chữ số cuối cùng qua được. Hãy dùng một phép ước lượng từ các số tròn chục gần nhất để nói xem 101 có hợp lí không.
3. Kim nói rằng $500 - 123 = 623$. Không cần tính, làm sao bạn biết kết quả này sai?
:::
