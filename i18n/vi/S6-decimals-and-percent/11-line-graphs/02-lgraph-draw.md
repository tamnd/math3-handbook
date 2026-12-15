---
title: "Vẽ một biểu đồ đoạn thẳng"
source: content/S6-decimals-and-percent/11-line-graphs/02-lgraph-draw.md
source_hash: "c67079eb"
translator: agent
reviewed_by: ""
---

Minh trồng một hạt đậu trong một chậu cây. Thứ Bảy nào bạn ấy cũng đo chiều cao của cây bằng một cây thước. Đây là bảng của bạn ấy.

| tuần | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| chiều cao (cm) | 0 | 1.5 | 4 | 8.5 | 12 | 13.5 | 14 |

## Ba bước

@fig:lgraph-draw-steps cho thấy cách Minh vẽ biểu đồ đoạn thẳng.

1. Bạn ấy kẻ hai trục bằng thước. Dọc theo trục thời gian, bạn ấy ghi các tuần, từ 0 đến 6, cách đều nhau. Dưới trục, bạn ấy ghi tên trục: tuần.
2. Bạn ấy chọn một thang đo cho chiều cao. Chiều cao lớn nhất là 14 cm, nên thang đo phải đi đến 14 hoặc hơn một chút. Mỗi xăng-ti-mét một vạch thì có 16 vạch từ 0 đến 16, và chúng vừa với tờ giấy của bạn ấy. Bạn ấy ghi số ở mỗi vạch thứ tư: 0, 4, 8, 12 và 16. Bạn ấy ghi tên trục: chiều cao (cm).
3. Bạn ấy đặt một điểm cho mỗi cột của bảng, và nối các điểm theo thứ tự bằng thước. Cuối cùng, bạn ấy viết một tiêu đề: Cây đậu của Minh.

::: figure fig:lgraph-draw-steps {fig=s6-lgraph-draw-steps width=0.95}
Ba bước vẽ biểu đồ đoạn thẳng của cây đậu. (a) Các trục, với các tuần theo chiều ngang và một thang đo từ 0 đến 16 cm. (b) Một điểm cho mỗi tuần. (c) Các điểm được nối bằng các đoạn thẳng.
:::

Để đặt điểm cho tuần 3, hãy đi ngang đến số 3. Rồi đi lên đến 8.5. Đó là chính giữa vạch 8 và vạch 9. Tương tự, 1.5 nằm chính giữa 1 và 2, và 13.5 nằm chính giữa 13 và 14.

## Chọn một thang đo tốt

Một thang đo tốt có bốn tính chất:

- Nó bắt đầu từ 0, trừ khi có lí do để không làm vậy. @sec:lgraph-scale đưa ra một lí do.
- Các khoảng bằng nhau biểu diễn các bước bằng nhau.
- Nó đi quá giá trị lớn nhất một chút.
- Nó có khoảng 5 đến 20 bước, để vừa với tờ giấy và các điểm không quá gần nhau.

::: example ex:lgraph-choose-scale (Lượng mưa trong một tuần)
Kim đo lượng mưa mỗi ngày trong một tuần, theo mi-li-mét. Lượng lớn nhất là 38 mm. Bước 1 mm cần 38 vạch, quá nhiều. Bước 10 mm chỉ cho 4 vạch, và khó đặt một số đo 38 mm. Bước 5 mm cho 8 vạch, từ 0 đến 40. Đó là một lựa chọn tốt.
:::

::: example ex:lgraph-check-scale (Kiểm tra một thang đo)
Lan ghi các số 0, 2, 4, 6, 8 và 10 cách đều nhau trên thang đo của bạn ấy. Bước từ mỗi số đến số tiếp theo là 2, nên thang đo này tốt.
:::

::: pitfall pit:lgraph-uneven (Khoảng bằng nhau, bước bằng nhau)
Ben có ít chỗ trên tờ giấy. Bạn ấy ghi 0, 1, 2, 4, 8 và 16 cách đều nhau, vì như thế thì 16 vừa đủ chỗ. Hãy nhìn biểu đồ (a) trong @fig:lgraph-bad-scale. Cây có vẻ lớn nhanh lúc đầu rồi ngừng lớn. Điều đó không đúng. Khoảng từ 8 đến 16 dài bằng khoảng từ 0 đến 1, nên các điểm nằm sai độ cao. Trên một thang đo, các khoảng bằng nhau phải luôn biểu diễn các bước bằng nhau. Biểu đồ (b) là đúng.
:::

::: figure fig:lgraph-bad-scale {fig=s6-lgraph-bad-scale width=0.95}
Hai biểu đồ của cùng một cây đậu. (a) Thang đo 0, 1, 2, 4, 8, 16 có các khoảng bằng nhau cho các bước không bằng nhau, và hình dạng bị sai. (b) Một thang đo có các bước bằng nhau, mỗi bước 1 cm, cho thấy hình dạng thật.
:::

::: pitfall pit:lgraph-time-gaps (Trục thời gian cũng là một thang đo)
Kim đo cây của bạn ấy vào tuần 0, 1, 2, 4 và 8. Bạn ấy ghi năm tuần này cách đều nhau. Nhưng từ tuần 4 đến tuần 8 là bốn tuần, còn từ tuần 0 đến tuần 1 là một tuần. Trục thời gian cũng cần các khoảng bằng nhau cho các thời gian bằng nhau. Vậy Kim phải ghi tất cả các tuần từ 0 đến 8, và để các tuần không có số đo thì không có điểm.
:::

::: check chk:lgraph-draw
1. Các chiều cao trong một bảng lên đến 45 cm. Bước nào tốt nhất cho thang đo: 1 cm, 5 cm hay 20 cm? Vì sao?
2. Thang đo của Ben ghi 0, 10, 20, 25, 30 cách đều nhau. Điều gì sai?
3. Điểm ứng với tuần 5 nằm ở đâu trên biểu đồ của Minh?
:::
