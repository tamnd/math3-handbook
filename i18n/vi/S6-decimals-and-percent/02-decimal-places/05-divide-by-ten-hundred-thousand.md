---
title: "Chia cho 10, 100 và 1000"
source: content/S6-decimals-and-percent/02-decimal-places/05-divide-by-ten-hundred-thousand.md
source_hash: "f8c05791"
translator: agent
reviewed_by: ""
---

Phép chia cho 10 làm ngược lại phép nhân với 10. Vậy nếu các chữ số chuyển sang trái khi ta nhân, thì chúng chuyển sang phải khi ta chia.

## Các chữ số chuyển sang phải

Hãy nhìn @fig:dpl-divide-chart. Mỗi dòng bằng dòng ở trên chia cho 10. Mỗi chữ số chuyển sang phải một hàng. Khi các chữ số đi qua dấu chấm, ta viết chữ số 0 vào các hàng trống giữa dấu chấm và chữ số đầu tiên.

::: figure fig:dpl-divide-chart {fig=s6-dpl-divide-chart width=1}
Một bảng giá trị theo vị trí với các dòng 45, 4.5, 0.45 và 0.045. Mỗi dòng bằng dòng ở trên chia cho 10. Các mũi tên nối mỗi chữ số với cùng chữ số đó ở hàng bên phải. Các chữ số 0 lấp đầy các hàng trống đứng trước các chữ số.
:::

::: proposition prop:dpl-divide-power (Chia cho 10, 100 và 1000)
Để chia một số thập phân cho 10, hãy chuyển mỗi chữ số sang phải một hàng. Để chia cho 100, hãy chuyển mỗi chữ số sang phải hai hàng. Để chia cho 1000, hãy chuyển mỗi chữ số sang phải ba hàng. Hãy viết chữ số 0 vào các hàng trống giữa dấu chấm và các chữ số.
:::

::: proof (Vì sao lại như vậy)
Một phép chia hỏi số mà ta nhân lên để được lại số ban đầu. Nếu ta chuyển các chữ số của 45 sang phải một hàng, ta được 4.5. Theo @prop:dpl-times-power, $10 \times 4.5 = 45$, vì các chữ số chuyển ngược lại sang trái một hàng. Vậy $45 \div 10 = 4.5$. Lí do đó cũng đúng với 100 và 1000, với hai hàng và ba hàng. Ta cũng có thể thấy điều này bằng phân số: chia cho 10 là tìm $\frac{1}{10}$ của số đó, và $\frac{1}{10}$ của 4 chục là 4 đơn vị.
:::

::: example ex:dpl-one-sheet (Một tờ giấy dày bao nhiêu?)
Một xấp 1000 tờ của một loại giấy dày hơn cao 96 mm. Một tờ dày bao nhiêu? Hãy tính $96 \div 1000$. Chữ số 9 ở hàng chục và chuyển sang phải ba hàng, đến hàng phần trăm. Chữ số 6 chuyển từ hàng đơn vị đến hàng phần nghìn. Hàng đơn vị và hàng phần mười trống, nên ta viết chữ số 0 ở đó: $96 \div 1000 = 0.096$. Một tờ dày 0.096 mm, mỏng hơn 0.1 mm một chút.
:::

::: example ex:dpl-whole-divided (Một số tự nhiên chia cho 100)
Hãy tính $3 \div 100$. Hãy nghĩ 3 là 3.00. Chữ số 3 chuyển sang phải hai hàng, từ hàng đơn vị đến hàng phần trăm. Vậy $3 \div 100 = 0.03$. Kiểm tra: $100 \times 0.03 = 3$.
:::

::: pitfall pit:dpl-missing-zeros (Các chữ số 0 giữ chỗ)
Ben viết $3 \div 100 = 0.3$. Nhưng $100 \times 0.3 = 30$, không phải 3. Bạn ấy chỉ chuyển chữ số 3 đi một hàng. Hãy đếm số hàng khi bạn chuyển các chữ số, và viết chữ số 0 vào mỗi hàng trống. Một phép nhân để kiểm tra sẽ tìm ra lỗi.
:::

## Trò chơi: Tấm thẻ nào?

Một trò chơi cho hai người chơi. Hãy làm sáu tấm thẻ phép tính: $\times 10$, $\times 100$, $\times 1000$, $\div 10$, $\div 100$ và $\div 1000$. Hãy làm các tấm thẻ số ghi các số thập phân như 4.8, 0.36, 25, 7.05 và 0.009. @fig:dpl-game-cards cho thấy một vài tấm thẻ.

::: figure fig:dpl-game-cards {fig=s6-dpl-game-cards width=0.85}
Sáu tấm thẻ phép tính, được tô màu. Bên dưới là tấm thẻ số 4.8, một tấm thẻ úp mặt xuống và đáp số 0.048.
:::

1. Hãy xếp các tấm thẻ số thành một chồng, úp mặt xuống. Người chơi A lấy tấm thẻ số trên cùng và cho mọi người xem.
2. Người chơi A chọn một tấm thẻ phép tính và giữ bí mật. Người chơi A tính đáp số và viết nó ra giấy. Rồi người chơi A đặt tấm thẻ đó úp mặt xuống, như trong hình.
3. Người chơi B phải nói tên tấm thẻ bị úp. Với 4.8 và 0.048, tấm thẻ đó là $\div 100$, vì mỗi chữ số đã chuyển sang phải hai hàng.
4. Nếu người chơi B nói đúng, người chơi B được 1 điểm. Nếu người chơi A viết sai đáp số, người chơi B được 2 điểm.
5. Hai người đổi vai. Ai đạt 10 điểm trước thì thắng.

Hãy chơi lại với ba tấm thẻ phép tính xếp thành một hàng, chẳng hạn $\times 100$ rồi $\div 1000$. Bạn có tìm được một tấm thẻ làm được việc của cả hai tấm không?

::: check chk:dpl-divide
1. Hãy tính $72 \div 10$, $72 \div 100$ và $72 \div 1000$.
2. Hãy tính $5.6 \div 100$.
3. 1000 hạt gạo có khối lượng 25 g. Một hạt gạo có khối lượng bao nhiêu?
:::
