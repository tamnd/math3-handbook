---
title: Chỉ làm tròn một lần, và làm tròn qua các chữ số 9
source: content/S4-big-numbers/03-rounding-big-numbers/04-rnd4-once.md
source_hash: "e2288049"
translator: agent
reviewed_by: ""
---

Có hai chỗ có thể sai khi bạn làm tròn: làm tròn hai lần, và các chữ số 9.

## Chỉ làm tròn một lần

Ben phải làm tròn 4349 đến số tròn trăm gần nhất. Bạn ấy nghĩ: “Làm tròn đến số tròn chục gần nhất, 4349 thành 4350. Và 4350 được làm tròn lên thành 4400.” Hãy nhìn @fig:s4-rnd4-twice để thấy chỗ sai.

::: figure fig:s4-rnd4-twice {fig=s4-rnd4-twice width=1}
4349 cách 4300 là 49 và cách 4400 là 51. Nó ở trước điểm giữa, nên được làm tròn thành 4300. Đường nét đứt phía trên tia số làm tròn hai lần, lần đầu thành 4350 rồi thành 4400, và dừng ở số tròn trăm sai.
:::

4349 cách 4300 là 49 và cách 4400 là 51. Vậy 4300 gần hơn, và 4349 được làm tròn thành 4300. Khi Ben làm tròn thành 4350 trước, bạn ấy đã dời số đó đến điểm giữa. Rồi quy tắc cho số ở giữa đẩy nó lên. Bước thứ hai bắt đầu từ 4350, không phải từ 4349.

::: pitfall pit:rnd4-twice (Đừng làm tròn hai lần)
Để làm tròn đến một hàng, hãy làm tròn chính số đó, chỉ một lần. Chỉ nhìn chữ số ngay sau hàng làm tròn. Trong 4349 chữ số đó là chữ số hàng chục, 4, nên làm tròn xuống: 4300. Chữ số 9 ở hàng đơn vị không quan trọng.
:::

::: example ex:rnd4-once (Chỉ nhìn chữ số tiếp theo)
Làm tròn $27\,489$ đến số tròn nghìn gần nhất.

*Đáp án.* Chữ số hàng nghìn là 7, và chữ số tiếp theo là 4. Vậy làm tròn xuống: $27\,000$. Các chữ số 8 và 9 ở bên phải không quan trọng. Nếu bạn làm tròn từng bước từ bên phải, bạn được $27\,490$, rồi $27\,500$, rồi $28\,000$, và như vậy là sai.
:::

## Làm tròn qua các chữ số 9

Làm tròn 9960 đến số tròn trăm gần nhất. Chữ số hàng trăm là 9, và chữ số tiếp theo, chữ số hàng chục, là 6. Vậy làm tròn lên: thêm một trăm. Nhưng chữ số hàng trăm đã là 9 rồi. @fig:s4-rnd4-nine cho thấy điều gì xảy ra.

::: figure fig:s4-rnd4-nine {fig=s4-rnd4-nine width=1}
Phía trên: 9960 cách 9900 là 60 và cách $10\,000$ là 40, nên nó được làm tròn lên thành $10\,000$. Phía dưới: 99 trăm thêm một trăm nữa là 100 trăm, nên các chữ số 9 thành 0, và một chữ số 1 xuất hiện ở một hàng mới bên trái.
:::

9960 là 99 trăm và thêm 60. Thêm một trăm nữa là 100 trăm, và 100 trăm là $10\,000$. Trên tia số, 9960 nằm giữa 9900 và $10\,000$, và nó gần $10\,000$ hơn. Vậy 9960 được làm tròn thành $10\,000$. Số đã làm tròn có năm chữ số, nhiều hơn 9960 một chữ số.

Điều này giống như khi bạn cộng thêm một và các chữ số 9 phải nhớ: $99 + 1 = 100$. Mỗi chữ số 9 thành 0, và chữ số 1 được nhớ sang hàng tiếp theo bên trái.

::: example ex:rnd4-nines (Làm tròn qua các chữ số 9)
Làm tròn $39\,700$ đến số tròn nghìn gần nhất, và $996\,000$ đến số tròn chục nghìn gần nhất.

*Đáp án.* Trong $39\,700$ chữ số hàng nghìn là 9 và chữ số tiếp theo là 7, nên làm tròn lên. 39 nghìn thêm một nghìn nữa là 40 nghìn: $40\,000$. Trong $996\,000$ chữ số hàng chục nghìn là 9 và chữ số tiếp theo là 6, nên làm tròn lên. 99 chục nghìn thêm một chục nghìn nữa là 100 chục nghìn: $1\,000\,000$.
:::

::: check chk:rnd4-once
1. Làm tròn 2449 đến số tròn trăm gần nhất.
2. Làm tròn 6951 đến số tròn trăm gần nhất và đến số tròn chục gần nhất.
3. Làm tròn $199\,800$ đến số tròn nghìn gần nhất.
:::
