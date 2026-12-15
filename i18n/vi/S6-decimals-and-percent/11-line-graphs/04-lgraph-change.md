---
title: "Đi lên, đi xuống và độ dốc"
source: content/S6-decimals-and-percent/11-line-graphs/04-lgraph-change.md
source_hash: "ab3a9779"
translator: agent
reviewed_by: ""
---

Một biểu đồ đoạn thẳng cho thấy một số đo, và nó cũng cho thấy số đo đó thay đổi như thế nào. Hãy nhìn các đoạn thẳng của một biểu đồ, từ trái sang phải:

- Một đoạn đi lên cho thấy số đo tăng lên.
- Một đoạn nằm ngang cho thấy số đo giữ nguyên.
- Một đoạn đi xuống cho thấy số đo giảm đi.

## Sự thay đổi giữa hai thời điểm

Sự thay đổi giữa hai thời điểm là số đo sau trừ đi số đo trước. Cây đậu của Minh cao 4 cm ở tuần 2 và cao 8.5 cm ở tuần 3. Vậy trong tuần 3, cây cao thêm $8.5 - 4 = 4.5$ cm.

@fig:lgraph-steep cho thấy mức tăng chiều cao của mỗi tuần trên biểu đồ của Minh. Dưới mỗi đoạn có một bậc nét đứt đi ngang một tuần rồi đi lên bằng mức tăng của tuần đó.

::: figure fig:lgraph-steep {fig=s6-lgraph-steep width=0.9}
Biểu đồ đoạn thẳng của cây đậu. Dưới mỗi đoạn, một bậc nét đứt cho thấy mức tăng của tuần đó: 1.5, 2.5, 4.5, 3.5, 1.5 và 0.5 cm. Đoạn từ tuần 2 đến tuần 3 là dốc nhất, và bậc của nó là cao nhất.
:::

Đoạn từ tuần 2 đến tuần 3 là dốc nhất, và mức tăng của nó, 4.5 cm, là lớn nhất. Đó không phải là tình cờ.

::: proposition prop:lgraph-steep (Dốc hơn nghĩa là thay đổi nhiều hơn)
Trên một biểu đồ đoạn thẳng có các khoảng thời gian bằng nhau và một thang đo đều, mỗi đoạn đi lên bằng sự thay đổi của số đo trong khoảng thời gian của nó. Vậy đoạn đi lên dốc nhất cho thấy mức tăng lớn nhất, và một đoạn nằm ngang cho thấy không có thay đổi.
:::

::: proof (Vì sao lại như vậy)
Mỗi đoạn đi ngang qua một khoảng của trục thời gian. Các khoảng bằng nhau, nên mọi đoạn đều đi ngang cùng một độ dài. Một đoạn bắt đầu ở độ cao của số đo trước và kết thúc ở độ cao của số đo sau. Trên một thang đo đều, mỗi bước của số đo có cùng một độ cao. Vậy đoạn đó đi lên (số đo sau trừ số đo trước) bước, tức là đúng bằng sự thay đổi. Trong hai đoạn đi ngang cùng một độ dài, đoạn nào đi lên nhiều hơn thì dốc hơn. Trong @fig:lgraph-steep, các bậc nét đứt đều có cùng chiều rộng, và chiều cao của chúng là các thay đổi 1.5, 2.5, 4.5, 3.5, 1.5 và 0.5. Bậc cao nhất, 4.5, nằm dưới đoạn dốc nhất.
:::

::: example ex:lgraph-temp-change (Một buổi sáng ấm lên)
Trên biểu đồ nhiệt độ của Lan, số đo là 12 °C lúc 6 giờ và 26 °C lúc 14 giờ. Vậy nhiệt độ đã tăng $26 - 12 = 14$ độ. Từ 14 giờ đến 18 giờ, nhiệt độ giảm từ 26 °C xuống 18 °C, tức là giảm $26 - 18 = 8$ độ.
:::

::: example ex:lgraph-fever-change (Cơn sốt giảm)
Nhiệt độ của Kim là 38.8 °C lúc 12 giờ và 37.0 °C lúc 18 giờ. Nó đã giảm $38.8 - 37.0 = 1.8$ độ. Phép trừ này là phép trừ ở Chương 4: đặt các dấu thập phân thẳng cột.
:::

::: example ex:lgraph-fastest (Lúc giảm nhanh nhất)
Trên biểu đồ của Lan, có hai đoạn đi xuống: từ 14 giờ đến 16 giờ và từ 16 giờ đến 18 giờ. Đoạn thứ nhất giảm $26 - 21 = 5$ độ, và đoạn thứ hai giảm $21 - 18 = 3$ độ. Đoạn thứ nhất dốc hơn, và nhiệt độ giảm nhanh nhất từ 14 giờ đến 16 giờ.
:::

::: pitfall pit:lgraph-high-steep (Cao nhất không phải là dốc nhất)
Ben nói rằng cây của Minh lớn nhiều nhất trong tuần 6, vì điểm ứng với tuần 6 là cao nhất. Cây cao nhất ở tuần 6. Nhưng trong tuần đó, nó chỉ cao thêm $14 - 13.5 = 0.5$ cm. Mức tăng được thể hiện bằng độ dốc của một đoạn, chứ không phải bằng độ cao của một điểm.
:::

::: pitfall pit:lgraph-unequal-times (So sánh với các khoảng thời gian bằng nhau)
Quy tắc của @prop:lgraph-steep cần các khoảng thời gian bằng nhau. Nếu một đoạn ứng với một tuần và một đoạn khác ứng với hai tuần, đừng so sánh chúng bằng mắt. Hãy tính sự thay đổi của mỗi đoạn, và so sánh các thay đổi trong những khoảng thời gian bằng nhau.
:::

::: check chk:lgraph-change
1. Cây của Minh đã cao thêm bao nhiêu xăng-ti-mét từ tuần 0 đến tuần 6?
2. Trong tuần nào cây lớn ít nhất?
3. Từ 8 giờ đến 10 giờ, nhiệt độ của Kim tăng hay giảm? Thay đổi bao nhiêu?
:::
