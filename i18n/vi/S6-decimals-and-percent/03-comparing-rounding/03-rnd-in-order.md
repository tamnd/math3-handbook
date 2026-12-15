---
title: "Sắp xếp số thập phân theo thứ tự"
source: content/S6-decimals-and-percent/03-comparing-rounding/03-rnd-in-order.md
source_hash: "72591571"
translator: agent
reviewed_by: ""
---

Trên một trục số, các số lớn dần từ trái sang phải. Vậy trục số sắp xếp các số thập phân theo thứ tự.

## Thứ tự trên trục số

Hãy nhìn @fig:rnd-order-line. Trục số đi từ 2 đến 2.5, có một vạch ở mỗi phần trăm. Ba quả bí ngô nằm trên trục số: quả của Kim tại 2.08, quả của Ben tại 2.25 và quả của Lan tại 2.3. Chấm của Kim là chấm đầu tiên tính từ bên trái, nên quả bí ngô của bạn ấy nhẹ nhất. Ta viết thứ tự bằng dấu $<$:
$$2.08 < 2.25 < 2.3.$$

::: figure fig:rnd-order-line {fig=s6-rnd-order-line width=1}
Một trục số từ 2 đến 2.5, có một vạch ở mỗi phần trăm. Các chấm nằm tại 2.08 (Kim), 2.25 (Ben) và 2.3 (Lan), theo thứ tự này từ trái sang phải.
:::

Để sắp xếp nhiều số hơn theo thứ tự, bạn không cần vẽ trục số. Hãy viết tất cả các số với cùng số chữ số thập phân. Khi đó tất cả các số đều đếm cùng một loại phần, và bạn có thể sắp xếp các số đếm theo thứ tự.

::: example ex:rnd-order-five (Năm số thập phân theo thứ tự)
Hãy sắp xếp 0.5, 0.45, 0.405, 0.054 và 0.54 theo thứ tự, từ số nhỏ nhất. Các số thập phân dài nhất có ba chữ số thập phân, nên hãy viết mỗi số với ba chữ số thập phân: 0.500, 0.450, 0.405, 0.054 và 0.540. Đó là 500, 450, 405, 54 và 540 phần nghìn. Theo thứ tự, các số đếm là 54, 405, 450, 500 và 540. Vậy
$$0.054 < 0.405 < 0.45 < 0.5 < 0.54.$$
:::

## Một số thập phân nằm giữa hai số thập phân

Không có số tự nhiên nào nằm giữa 2 và 3. Có số thập phân nào nằm giữa 0.3 và 0.4 không? Hãy nhìn trục số ở trên của @fig:rnd-between. Đoạn từ 0.3 đến 0.4 được chia theo phần trăm: 0.31, 0.32 và cho đến 0.39 đều nằm giữa 0.3 và 0.4. Điểm chính giữa là 0.35.

::: figure fig:rnd-between {fig=s6-rnd-between width=1}
Hai trục số. Trục ở trên đi từ 0.3 đến 0.4 theo phần trăm, có một chấm tại 0.35. Trục ở dưới kéo dài đoạn từ 0.35 đến 0.36 và chia nó theo phần nghìn, có một chấm tại 0.355.
:::

Bây giờ hãy lấy 0.35 và 0.36. Trên trục ở trên, chúng nằm cạnh nhau. Nhưng trục ở dưới kéo dài đoạn từ 0.35 đến 0.36 và chia nó theo phần nghìn. Giữa 0.35 và 0.36 có 0.351, 0.352 và cho đến 0.359. Điểm chính giữa là 0.355.

::: proposition prop:rnd-always-between (Luôn có một số thập phân ở giữa)
Giữa hai số thập phân không bằng nhau, luôn có một số thập phân khác.
:::

::: proof (Vì sao lại như vậy)
Hãy viết hai số thập phân với cùng số chữ số thập phân. Rồi viết thêm một chữ số 0 vào cuối mỗi số. Với 0.35 và 0.36, bạn được 0.350 và 0.360. Bây giờ hai số đếm cùng một loại phần, và các số đếm của chúng, 350 và 360, cách nhau từ 10 trở lên, vì mỗi số đếm đều tận cùng bằng 0. Vậy có một số tự nhiên nằm giữa hai số đếm, chẳng hạn 355. Số thập phân có số đếm này, 0.355, nằm giữa hai số thập phân kia. Bạn có thể làm lại như vậy với 0.35 và 0.355, rồi lại làm với cặp số mới. Bạn không bao giờ đi đến chỗ kết thúc.
:::

::: example ex:rnd-between (Tìm các số thập phân ở giữa)
Hãy tìm một số thập phân nằm giữa 1.9 và 2. Hãy viết $1.9 = 1.90$ và $2 = 2.00$. Các số đếm là 190 và 200 phần trăm, nên 1.95 nằm giữa chúng. Hãy tìm ba số thập phân nằm giữa 0.7 và 0.71. Hãy viết 0.700 và 0.710. Khi đó 0.701, 0.705 và 0.709 nằm giữa chúng.
:::

::: pitfall pit:rnd-neighbours (Số thập phân không có số liền sau)
Ben nói rằng 0.35 và 0.36 nằm cạnh nhau, nên không có gì ở giữa chúng. Với số tự nhiên, 35 và 36 nằm cạnh nhau: 36 là số liền sau 35. Nhưng một số thập phân không có số liền sau. Giữa 0.35 và 0.36 có 0.355, giữa 0.35 và 0.355 có 0.352, và cứ thế.
:::

## Trò chơi: Lớn nhất thắng

Một trò chơi cho hai người chơi trở lên. Hãy làm 20 tấm thẻ chữ số, mỗi chữ số từ 0 đến 9 có hai tấm. Mỗi người chơi vẽ một bảng trên giấy: một ô cho hàng đơn vị, một dấu chấm, và hai ô cho hàng phần mười và hàng phần trăm. @fig:rnd-game-cards cho thấy các bảng sau một ván.

::: figure fig:rnd-game-cards {fig=s6-rnd-game-cards width=0.8}
Một ván của trò chơi. Các tấm thẻ 6, 2 và 9 đã được lật lên. Lan viết 6.92 vào bảng của bạn ấy, và Ben viết 2.69.
:::

1. Hãy trộn các tấm thẻ và xếp chúng thành một chồng, úp mặt xuống.
2. Một người chơi lật tấm thẻ trên cùng. Mỗi người chơi viết chữ số này vào một ô trống trong bảng của mình. Một chữ số đã viết thì giữ nguyên chỗ.
3. Lật thêm hai tấm thẻ theo cùng cách đó, cho đến khi mỗi bảng đều đầy.
4. Hãy so sánh các số trên các bảng. Người chơi có số lớn nhất được 1 điểm. Mỗi người chơi phải nói vì sao số của mình lớn hơn hay nhỏ hơn.
5. Chơi 5 ván. Người chơi có nhiều điểm nhất thắng.

Trong @fig:rnd-game-cards, Ben viết chữ số 6 vào ô hàng phần mười của bạn ấy. Rồi chữ số 2 đến, và bạn ấy đặt nó vào ô hàng đơn vị. Lan đặt chữ số 6 vào ô hàng đơn vị của bạn ấy. Số của Lan lớn hơn: $6.92 > 2.69$. Một chữ số lớn phải đặt ở đâu? Hãy chơi lại trò chơi, và lần này số nhỏ nhất thắng.

::: check chk:rnd-order
1. Hãy sắp xếp theo thứ tự, từ số nhỏ nhất: 4.2, 4.02, 4.12, 4.21.
2. Hãy viết một số thập phân nằm giữa 6.4 và 6.5, và một số thập phân nằm giữa 0.09 và 0.1.
3. Trong trò chơi, các tấm thẻ là 3, 8 và 1. Bảng nào cho số lớn nhất? Bảng nào cho số nhỏ nhất?
:::
