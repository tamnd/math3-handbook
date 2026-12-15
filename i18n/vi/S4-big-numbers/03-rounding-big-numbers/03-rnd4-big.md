---
title: Các hàng lớn hơn
source: content/S4-big-numbers/03-rounding-big-numbers/03-rnd4-big.md
source_hash: "a8836f12"
translator: agent
reviewed_by: ""
---

Quy tắc chữ số tiếp theo dùng được cho mọi hàng. Để làm tròn đến số tròn chục nghìn gần nhất, hãy nhìn chữ số hàng nghìn. Để làm tròn đến số tròn trăm nghìn gần nhất, hãy nhìn chữ số hàng chục nghìn. Để làm tròn đến số tròn triệu gần nhất, hãy nhìn chữ số hàng trăm nghìn.

## Một số, nhiều đáp án

Đáp án phụ thuộc vào hàng mà bạn làm tròn đến. @fig:s4-rnd4-places làm tròn $24\,873$ đến bốn hàng. Ở mỗi dòng, chữ số được tô màu là chữ số cần nhìn.

::: figure fig:s4-rnd4-places {fig=s4-rnd4-places width=1}
$24\,873$ được làm tròn đến số tròn chục, tròn trăm, tròn nghìn và tròn chục nghìn gần nhất. Chữ số được tô màu là chữ số ngay sau hàng làm tròn.
:::

Đến số tròn chục gần nhất, hãy nhìn chữ số hàng đơn vị, 3: làm tròn xuống thành $24\,870$. Đến số tròn trăm gần nhất, hãy nhìn chữ số hàng chục, 7: làm tròn lên thành $24\,900$. Đến số tròn nghìn gần nhất, hãy nhìn chữ số hàng trăm, 8: làm tròn lên thành $25\,000$. Đến số tròn chục nghìn gần nhất, hãy nhìn chữ số hàng nghìn, 4: làm tròn xuống thành $20\,000$.

Hàng càng lớn thì số đã làm tròn càng đơn giản, và nó có thể càng xa số chính xác. $24\,870$ chỉ cách $24\,873$ có 3, nhưng $20\,000$ cách nó tới 4873.

## Trên tia số

@fig:s4-rnd4-big cho thấy ba số trên các tia số có bước lớn hơn. Chỉ có các số ở hai đầu là lớn hơn trước.

::: figure fig:s4-rnd4-big {fig=s4-rnd4-big width=1}
(a) $24\,873$ nằm giữa $20\,000$ và $30\,000$, gần $20\,000$ hơn. (b) $658\,300$ nằm giữa $600\,000$ và $700\,000$, gần $700\,000$ hơn. (c) $3\,040\,500$ nằm giữa $3\,000\,000$ và $4\,000\,000$, gần $3\,000\,000$ hơn.
:::

Ở (a), $24\,873$ ở trước điểm giữa $25\,000$, nên làm tròn đến số tròn chục nghìn gần nhất thì được $20\,000$. Ở (b), $658\,300$ đã vượt qua điểm giữa $650\,000$. Chữ số hàng chục nghìn của nó là 5, nên làm tròn đến số tròn trăm nghìn gần nhất thì được làm tròn lên thành $700\,000$. Ở (c), chữ số hàng trăm nghìn của $3\,040\,500$ là 0, nên làm tròn đến số tròn triệu gần nhất thì được làm tròn xuống thành $3\,000\,000$.

::: example ex:rnd4-city (Một thành phố)
Một thành phố có $3\,040\,500$ người. Hãy làm tròn số này đến số tròn trăm nghìn gần nhất và đến số tròn chục nghìn gần nhất.

*Đáp án.* Đến số tròn trăm nghìn gần nhất, hãy nhìn chữ số hàng chục nghìn. Đó là 4, nên làm tròn xuống: $3\,000\,000$. Đến số tròn chục nghìn gần nhất, hãy nhìn chữ số hàng nghìn. Đó là 0, nên làm tròn xuống: $3\,040\,000$.
:::

Khi số đã làm tròn có nhiều chữ số 0, chúng ta thường dùng chữ cho lớp cuối của nó: $3\,000\,000$ là 3 triệu, và $25\,000$ là 25 nghìn.

::: pitfall pit:rnd4-wrong-digit (Tìm đúng chữ số)
Kim làm tròn $648\,300$ đến số tròn trăm nghìn gần nhất. Bạn ấy thấy chữ số lớn 8 và làm tròn lên thành $700\,000$. Nhưng chữ số cần nhìn là chữ số ngay sau hàng làm tròn: chữ số 4 ở hàng chục nghìn. Vậy phải làm tròn xuống: $600\,000$.
:::

::: check chk:rnd4-big
1. Làm tròn $46\,512$ đến số tròn chục nghìn gần nhất.
2. Làm tròn $350\,000$ và $349\,999$ đến số tròn trăm nghìn gần nhất.
3. Làm tròn $5\,505\,000$ đến số tròn triệu gần nhất.
:::
