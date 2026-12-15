---
title: Những số nào được làm tròn thành nó?
source: content/S4-big-numbers/03-rounding-big-numbers/05-rnd4-range.md
source_hash: "eb23d822"
translator: agent
reviewed_by: ""
---

Tờ báo viết “khoảng $25\,000$ người”. Có thể đã có bao nhiêu người đến xem? Có nhiều số được làm tròn thành $25\,000$.

## Các số được làm tròn thành 4400

Những số tự nhiên nào được làm tròn thành 4400 khi làm tròn đến số tròn trăm gần nhất? Hãy nhìn @fig:s4-rnd4-range.

::: figure fig:s4-rnd4-range {fig=s4-rnd4-range width=1}
Các số từ 4350 đến 4449, nằm trong dải, được làm tròn thành 4400. 4349 được làm tròn xuống thành 4300, và 4450 được làm tròn lên thành 4500.
:::

Số nhỏ nhất là điểm giữa bên trái, 4350, vì số ở giữa được làm tròn lên. 4349 ở trước điểm giữa đó, nên nó được làm tròn thành 4300. Số lớn nhất là 4449. Số tiếp theo, 4450, là điểm giữa bên phải, và nó được làm tròn lên thành 4500. Vậy các số được làm tròn thành 4400 là 4350, 4351, và cứ thế cho đến 4449. Tất cả có 100 số.

::: proposition prop:rnd4-range (Các số được làm tròn thành một số)
Làm tròn đến số tròn chục, tròn trăm, tròn nghìn gần nhất, v.v., và gọi một nửa của hàng đó là nửa bước. Một số tự nhiên được làm tròn thành số $R$ nếu nó bằng hoặc lớn hơn $R$ trừ nửa bước, và nhỏ hơn $R$ cộng nửa bước.
:::

Với số tròn trăm gần nhất, nửa bước là 50. Vậy các số được làm tròn thành 4400 đi từ $4400 - 50 = 4350$ đến số liền trước $4400 + 50 = 4450$, như trong @fig:s4-rnd4-range.

::: proof (Vì sao lại như vậy)
Điểm giữa bên trái của $R$ là $R$ trừ nửa bước, và nó được làm tròn lên thành $R$, vì số ở giữa được làm tròn lên. Các số từ đó cho đến $R$ đều gần $R$ hơn. Điểm giữa bên phải của $R$ là $R$ cộng nửa bước, và nó được làm tròn lên vượt quá $R$. Vậy các số được làm tròn thành $R$ bắt đầu từ $R$ trừ nửa bước, và dừng ở số liền trước $R$ cộng nửa bước.
:::

::: example ex:rnd4-match (Có bao nhiêu người đã đến xem?)
Làm tròn đến số tròn nghìn gần nhất, có $25\,000$ người đến xem một trận đấu. Số người đến xem nhỏ nhất là bao nhiêu? Lớn nhất là bao nhiêu?

*Đáp án.* Với số tròn nghìn gần nhất, nửa bước là 500. Số nhỏ nhất là $25\,000 - 500 = 24\,500$. Số lớn nhất kém $25\,000 + 500 = 25\,500$ một đơn vị, nên đó là $25\,499$. $24\,873$ người trên tấm bảng nằm trong khoảng này.
:::

## Các số đã làm tròn trên báo chí

Báo chí và sách thường đưa ra các số đã làm tròn. @fig:s4-rnd4-news cho thấy ba số như vậy cùng với các số chính xác.

::: figure fig:s4-rnd4-news {fig=s4-rnd4-news width=1}
Ba số đã làm tròn và các số chính xác: khoảng $25\,000$ người thay cho $24\,873$, khoảng 3 triệu người thay cho $3\,040\,500$, và khoảng 1200 m thay cho 1187 m.
:::

Khi bạn đọc một số đã làm tròn, hãy hỏi: số này được làm tròn đến hàng nào? “Khoảng 3 triệu” là làm tròn đến số tròn triệu gần nhất. Vậy thành phố có từ $2\,500\,000$ người đến $3\,499\,999$ người. “Khoảng 1200 m” là làm tròn đến số tròn trăm gần nhất, nên cây cầu dài từ 1150 m đến 1249 m.

::: pitfall pit:rnd4-exact (Một số đã làm tròn không phải là số chính xác)
Lan đọc “khoảng $25\,000$ người” và nói rằng có $25\,000$ người đã đến xem. Nhưng chữ “khoảng” cho bạn biết số đó đã được làm tròn. Theo tấm bảng, có $24\,873$ người đã đến xem. Một số đã làm tròn cho bạn biết số chính xác có thể là những số nào, chứ không cho biết số chính xác.
:::

## Trò chơi: Làm tròn trúng đích

Trò chơi cho hai người. Bạn cần mười tấm thẻ ghi các chữ số từ 0 đến 9, và giấy.

1. Cùng nhau chọn một số đích, chẳng hạn 5000 khi làm tròn đến số tròn nghìn gần nhất.
2. Trộn các tấm thẻ. Mỗi người lấy bốn tấm thẻ và ghép thành một số có bốn chữ số, như trong @fig:s4-rnd4-game.
3. Nếu số của bạn được làm tròn thành số đích, bạn được một điểm. Nếu số của bạn còn gần số đích hơn số của người kia, bạn được thêm một điểm nữa.
4. Đặt các tấm thẻ trở lại và chơi tiếp. Người đầu tiên được 10 điểm thì thắng.

::: figure fig:s4-rnd4-game {fig=s4-rnd4-game width=1}
(a) Các tấm thẻ 4, 9, 5 và 1, và số đích 5000 khi làm tròn đến số tròn nghìn gần nhất. (b) Các số từ 4500 đến 5499 được làm tròn thành 5000. Số tốt nhất ghép được từ các tấm thẻ là 4951, chỉ cách số đích 49.
:::

Với các tấm thẻ trong @fig:s4-rnd4-game, 4951, 5149 và 5194 đều được làm tròn thành 5000, nhưng 4951 là số gần nhất.

::: check chk:rnd4-range
1. Số tự nhiên nhỏ nhất được làm tròn thành 7000 khi làm tròn đến số tròn nghìn gần nhất là số nào? Số lớn nhất là số nào?
2. Làm tròn đến số tròn chục gần nhất, một số được làm tròn thành 80. Số đó có thể là 84 không? Có thể là 85 không?
3. Một tấm biển ghi rằng một con đường mòn dài khoảng 300 m, khi làm tròn đến số tròn trăm gần nhất. Con đường có thể dài 349 m không? Có thể dài 350 m không?
:::
