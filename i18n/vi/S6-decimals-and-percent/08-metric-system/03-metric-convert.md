---
title: "Đổi đơn vị"
source: content/S6-decimals-and-percent/08-metric-system/03-metric-convert.md
source_hash: "a1f425ff"
translator: agent
reviewed_by: ""
---

Chiều cao của Ben là 1.32 m, 132 cm hay 1320 mm. Khi ta đổi đơn vị, độ dài vẫn giữ nguyên, nhưng số thay đổi. Trong mục này, bạn học số thay đổi như thế nào, và vì sao.

## Đơn vị nhỏ hơn, cần nhiều hơn

Một mét thì dài, còn một xăng-ti-mét thì ngắn. Vậy một độ dài cần nhiều xăng-ti-mét hơn mét. Một mét là 100 cm, nên mỗi mét cho 100 xăng-ti-mét. Hai mét cho $2 \times 100 = 200$ cm, và 1.32 m cho $1.32 \times 100 = 132$ cm.

@fig:metric-ladder cho thấy các đơn vị đo độ dài như các bậc của một cầu thang. Ki-lô-mét (km) ở trên cùng: 1 km là 1000 m. Để đi xuống một bậc, đến một đơn vị nhỏ hơn, hãy nhân. Để đi lên một bậc, đến một đơn vị lớn hơn, hãy chia.

::: figure fig:metric-ladder {fig=s6-metric-ladder width=0.85}
Một cầu thang gồm các đơn vị km, m, cm và mm. Khi đi xuống một bậc, nhân với 1000, rồi với 100, rồi với 10. Khi đi lên một bậc, chia cho cũng các số đó.
:::

::: proposition prop:metric-change (Đổi đơn vị)
Để đổi một số đo sang một đơn vị nhỏ hơn 10, 100 hoặc 1000 lần, hãy nhân số đó với 10, 100 hoặc 1000. Để đổi nó sang một đơn vị lớn hơn 10, 100 hoặc 1000 lần, hãy chia số đó cho 10, 100 hoặc 1000.
:::

::: proof (Vì sao lại như vậy)
Hãy xét phép đổi từ mét sang xăng-ti-mét. Mỗi mét là 100 cm. Vậy một độ dài $n$ mét là $n$ nhóm 100 cm, tức là $n \times 100$ cm. Điều này cũng đúng khi $n$ là một số thập phân: 0.01 m là 1 cm, nên mỗi phần trăm của một mét cho 1 cm. @fig:metric-move cho thấy 2.45 m trong bảng giá trị theo vị trí. 2 m cho 200 cm, 4 phần mười của một mét cho 40 cm và 5 phần trăm của một mét cho 5 cm. Vậy mỗi chữ số dời hai hàng sang trái: 2.45 m là 245 cm. Để đổi ngược lại, mỗi xăng-ti-mét là $\frac{1}{100}$ m, nên 245 cm là $245 \div 100 = 2.45$ m. Các đơn vị khác cũng làm theo cách đó.
:::

::: figure fig:metric-move {fig=s6-metric-move width=0.9}
Một bảng giá trị theo vị trí. Dòng thứ nhất là 2.45 m. Dòng thứ hai là 245 cm. Mỗi chữ số dời hai hàng sang trái, vì ta nhân với 100.
:::

Dấu thập phân không dời chỗ trong bảng. Các chữ số dời chỗ. Đây là quy tắc của Chương 2 cho phép nhân với 10, 100 hoặc 1000.

::: example ex:metric-km (Đường đến trường)
Lan đi bộ 1.4 km đến trường. Đó là bao nhiêu mét? Một mét nhỏ hơn một ki-lô-mét, nên ta nhân: $1.4 \times 1000 = 1400$. Lan đi bộ 1400 m.
:::

::: example ex:metric-cm-to-m (Một cú nhảy xa)
Ben nhảy xa 285 cm. Hãy viết độ dài theo mét. Một mét lớn hơn một xăng-ti-mét, nên ta chia: $285 \div 100 = 2.85$. Ben nhảy xa 2.85 m.
:::

::: example ex:metric-mm-to-cm (Một con ốc vít)
Một con ốc vít dài 35 mm. Theo xăng-ti-mét, đó là $35 \div 10 = 3.5$ cm.
:::

## Kiểm tra chiều đổi

Trước khi viết đáp số, hãy hỏi một câu: “Đơn vị mới lớn hơn hay nhỏ hơn?” Nếu nó nhỏ hơn, bạn cần nhiều đơn vị hơn, nên số phải lớn lên. Nếu nó lớn hơn, bạn cần ít đơn vị hơn, nên số phải nhỏ đi.

::: pitfall pit:metric-wrong-way (Nhân hay chia?)
Kim đổi 250 cm sang mét và viết 25000 m. Đó là 25 km, chiều dài của một con đường dài. Một dải ruy băng 250 cm không dài như vậy. Kim đã nhân, nhưng một mét lớn hơn một xăng-ti-mét, nên bạn ấy phải chia: $250 \div 100 = 2.5$ m. Một phép ước lượng tìm ra lỗi này: 250 cm là hơn 2 m một chút.
:::

::: pitfall pit:metric-two-steps (Xuống hai bậc)
Để đổi ki-lô-mét sang xăng-ti-mét, hãy đi xuống hai bậc: nhân với 1000 rồi nhân với 100. Vậy 0.3 km là 300 m, tức là $300 \times 100 = 30000$ cm. Đừng chỉ nhân với 100.
:::

::: check chk:metric-convert
1. Hãy viết theo xăng-ti-mét: 3 m, 0.75 m, 4.2 m.
2. Hãy viết theo mét: 600 cm, 2500 mm, 3.6 km.
3. Ben nói rằng 45 mm là 450 cm. Bạn ấy đúng không? Hãy dùng cầu thang để giải thích.
:::
