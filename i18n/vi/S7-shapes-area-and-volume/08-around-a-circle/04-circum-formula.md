---
title: Quy tắc tính chu vi hình tròn
source: content/S7-shapes-area-and-volume/08-around-a-circle/04-circum-formula.md
source_hash: "2482371d"
translator: agent
reviewed_by: ""
---

Bạn biết rằng $C \div d = \pi$ với mọi hình tròn. Trong mục này, bạn đảo điều đó lại thành một quy tắc cho ra chu vi hình tròn, không cần sợi dây và không cần lăn.

## Từ đường kính hoặc bán kính

Nếu $C \div d = \pi$, thì $C$ bằng $\pi$ lần đường kính. Đường kính bằng hai bán kính, nên $C$ cũng bằng $2 \times \pi$ lần bán kính.

::: proposition prop:circum-formula (Chu vi của một hình tròn)
Với một hình tròn có đường kính $d$ và bán kính $r$, chu vi hình tròn là
$$C = \pi \times d = 2 \times \pi \times r.$$
:::

::: proof (Vì sao lại như vậy)
Số $\pi$ là chu vi hình tròn chia cho đường kính. Phép chia hoàn tác phép nhân, nên chu vi hình tròn bằng $\pi$ nhân với đường kính: $C = \pi \times d$. Theo @prop:circum-diameter, $d = 2 \times r$, nên $C = \pi \times 2 \times r = 2 \times \pi \times r$.
:::

Để dùng quy tắc, hãy thay $\pi$ bằng 3.14 rồi nhân như bạn đã làm ở S6.

::: example ex:circum-r10 (Một hình tròn có bán kính 10 cm)
Bán kính là 10 cm, nên đường kính là 20 cm. Chu vi hình tròn khoảng $3.14 \times 20 = 62.8$ cm. Với dạng kia của quy tắc: $2 \times 3.14 \times 10 = 62.8$ cm. Cả hai cách cho cùng một đáp số.
:::

::: example ex:circum-plate (Một cái đĩa)
Một cái đĩa có bề ngang 24 cm. Chu vi của nó khoảng $3.14 \times 24 = 75.36$ cm. Lan đo bằng sợi dây được 75.5 cm, khá gần.
:::

::: example ex:circum-22-7 (Dùng 22/7)
Một cái bàn tròn có đường kính 140 cm. Với $\pi \approx \frac{22}{7}$, chu vi của nó khoảng $\frac{22}{7} \times 140 = 22 \times 20 = 440$ cm, tức là 4.4 m. Với 3.14, bạn được $3.14 \times 140 = 439.6$ cm. Hai đáp số gần nhau.
:::

::: pitfall pit:circum-radius-for-d (Dùng bán kính thay cho đường kính)
Một hình tròn có bán kính 5 cm. Ben viết $C = 3.14 \times 5 = 15.7$ cm. Điều này sai: 3.14 nhân với bán kính chỉ bằng một nửa chu vi hình tròn. Quy tắc $C = \pi \times d$ cần đường kính, là 10 cm, và đáp số là 31.4 cm. Nếu bạn bắt đầu từ bán kính, hãy dùng $2 \times \pi \times r$.
:::

## Từ chu vi hình tròn quay lại đường kính

Bạn có thể quấn thước dây quanh một thân cây, nhưng không thể đặt thước kẻ xuyên qua nó. Để tìm đường kính từ chu vi hình tròn, hãy chia. Nếu $C = \pi \times d$, thì $d = C \div \pi$.

::: example ex:circum-tree (Cái cây to bao nhiêu?)
Một thước dây quấn quanh thân cây đo được 157 cm. Đường kính của thân cây khoảng $157 \div 3.14 = 50$ cm. Bán kính của nó khoảng 25 cm.
:::

## Bánh xe và số vòng quay

Khi một bánh xe quay một vòng mà không trượt, mọi điểm trên lốp xe chạm đất đúng một lần. Vậy bánh xe tiến lên một chu vi. Sau hai vòng, nó đi được hai chu vi, và cứ thế. Hãy nhìn @fig:circum-wheel-turns.

::: figure fig:circum-wheel-turns {fig=s7-circum-wheel-turns width=0.85}
Một bánh xe có bề ngang 50 cm đi được 157 cm sau mỗi vòng: 157 cm, 314 cm và 471 cm sau 1, 2 và 3 vòng.
:::

::: proposition prop:circum-turns (Quãng đường và số vòng)
Một bánh xe lăn mà không trượt đi được một chu vi sau mỗi vòng:
$$\text{quãng đường} = \text{số vòng} \times C.$$
:::

::: example ex:circum-bike-100 (100 vòng bánh xe của Ben)
Bánh xe của Ben có bề ngang 50 cm, nên chu vi của nó khoảng $3.14 \times 50 = 157$ cm. Sau 100 vòng, nó đi được $100 \times 157 = 15\,700$ cm, tức là 157 m. Bánh xe quay bao nhiêu vòng trong 1 km? Một ki-lô-mét là 100 000 cm, và $100\,000 \div 157$ khoảng 636.9. Vậy bánh xe quay khoảng 637 vòng.
:::

Bánh xe đo đường dùng ý tưởng này để đo những quãng đường dài. Hãy nhìn @fig:circum-trundle. Bánh xe của nó có bề ngang 31.8 cm, nên chu vi của nó khoảng $3.14 \times 31.8 = 99.852$ cm. Con số này thiếu chưa tới 2 mm so với 1 m. Bánh xe kêu tách một lần sau mỗi vòng, nên mỗi tiếng tách là 1 m. Để đo chiều dài một sân chơi, hãy đẩy bánh xe dọc theo sân và đếm số tiếng tách.

::: figure fig:circum-trundle {fig=s7-circum-trundle width=0.8}
Một bánh xe đo đường có bề ngang 31.8 cm. Nó kêu tách sau 1 m và sau 2 m. Ở đây nó đã quay được hai vòng rưỡi, và vạch đánh dấu của nó nằm ở trên cùng.
:::

::: check chk:circum-formula
1. Tìm chu vi của một hình tròn có đường kính 6 cm, và của một hình tròn có bán kính 6 cm. Dùng 3.14.
2. Dùng $\frac{22}{7}$ để tìm chu vi của một hình tròn có đường kính 21 cm.
3. Một cái ao tròn có chu vi 31.4 m. Bề ngang của nó là bao nhiêu?
4. Một bánh xe có chu vi 2 m. Nó quay bao nhiêu vòng trong 1 km?
:::
