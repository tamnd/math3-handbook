---
title: "Làm tròn đến một hoặc hai chữ số thập phân"
source: content/S6-decimals-and-percent/03-comparing-rounding/05-rnd-to-places.md
source_hash: "472b9162"
translator: agent
reviewed_by: ""
---

Ben chạy 60 m, và Kim đo thời gian bằng một đồng hồ bấm giờ. Đồng hồ bấm giờ cho thấy 9.47 giây. Kim ghi thời gian vào một bảng, trong đó mỗi thời gian có một chữ số thập phân. Số giây tròn gần nhất, 9, thì quá xa 9.47. Vậy Kim làm tròn thời gian đến một chữ số thập phân, tức là đến phần mười gần nhất.

## Hãy nhìn hàng tiếp theo

Quy tắc giống như với số tự nhiên. Để làm tròn đến một chữ số thập phân, hãy nhìn chữ số hàng phần trăm, là chữ số ở hàng tiếp theo bên phải. Để làm tròn đến hai chữ số thập phân, hãy nhìn chữ số hàng phần nghìn. Nếu chữ số này là 5 trở lên, hãy làm tròn lên. Nếu nó là 4 trở xuống, hãy làm tròn xuống.

Thời gian 9.47 có 7 phần trăm. 7 là 5 trở lên, nên ta làm tròn lên: $9.47 \approx 9.5$. Thời gian của Ben trong bảng là 9.5 giây.

Hãy nhìn @fig:rnd-to-places (a). Trục số đi từ 2.9 đến 3.0 theo phần trăm. Số 2.97 đã qua điểm chính giữa, 2.95. Vậy khi làm tròn đến một chữ số thập phân, 2.97 được làm tròn lên thành 3.0. 9 phần mười và thêm 1 phần mười là 10 phần mười, tức là một cái nguyên. Ta viết $2.97 \approx 3.0$. Ở (b), trục số đi từ 0.34 đến 0.35 theo phần nghìn. Số 0.348 đã qua điểm chính giữa, 0.345. Vậy khi làm tròn đến hai chữ số thập phân, $0.348 \approx 0.35$.

::: figure fig:rnd-to-places {fig=s6-rnd-to-places width=1}
Hai trục số, mỗi trục có một đường nét đứt ở điểm chính giữa. (a) Từ 2.9 đến 3.0 theo phần trăm: một mũi tên đưa 2.97 tới 3.0. (b) Từ 0.34 đến 0.35 theo phần nghìn: một mũi tên đưa 0.348 tới 0.35.
:::

::: proposition prop:rnd-half-step (Làm tròn làm số thay đổi bao nhiêu)
Khi bạn làm tròn đến số tự nhiên gần nhất, số đã làm tròn cách số ban đầu nhiều nhất là 0.5. Khi bạn làm tròn đến một chữ số thập phân, nó cách số ban đầu nhiều nhất là 0.05. Khi bạn làm tròn đến hai chữ số thập phân, nó cách số ban đầu nhiều nhất là 0.005.
:::

::: proof (Vì sao lại như vậy)
Hãy xét một chữ số thập phân. Số đó nằm giữa hai phần mười liền nhau, chẳng hạn 2.9 và 3.0. Hai phần mười này cách nhau 0.1, và điểm chính giữa cách mỗi phần mười là 0.05. Làm tròn cho ta phần mười gần hơn trong hai phần mười đó, hoặc phần mười lớn hơn khi số đó ở đúng điểm chính giữa. Số đó không bao giờ cách phần mười gần hơn quá 0.05, và nó cách mỗi phần mười đúng 0.05 khi ở điểm chính giữa. Lý do đó cũng đúng với số tự nhiên, là các số cách nhau 1, và với phần trăm, là các số cách nhau 0.01.
:::

::: example ex:rnd-one-place (Làm tròn đến một chữ số thập phân)
Hãy làm tròn đến một chữ số thập phân. 6.042 có 4 phần trăm, nên $6.042 \approx 6.0$. 0.96 có 6 phần trăm, nên hãy làm tròn lên: 9 phần mười và thêm 1 phần mười là 10 phần mười, nên $0.96 \approx 1.0$. 15.35 có 5 phần trăm, nên $15.35 \approx 15.4$.
:::

::: example ex:rnd-two-places (Làm tròn đến hai chữ số thập phân)
Hãy làm tròn đến hai chữ số thập phân. 1.204 có 4 phần nghìn, nên $1.204 \approx 1.20$. 5.995 có 5 phần nghìn, nên hãy làm tròn lên: 99 phần trăm và thêm 1 phần trăm là một cái nguyên, nên $5.995 \approx 6.00$.
:::

::: pitfall pit:rnd-keep-zero (Giữ lại chữ số 0)
Ben làm tròn 2.97 đến một chữ số thập phân và viết 3. Các số 3 và 3.0 bằng nhau. Nhưng câu hỏi yêu cầu một chữ số thập phân, nên đáp số phải có một chữ số sau dấu chấm. Chữ số 0 trong 3.0 cho người đọc biết rằng số đó đúng đến phần mười gần nhất. Hãy viết $2.97 \approx 3.0$.
:::

::: check chk:rnd-places
1. Hãy làm tròn 4.762 đến một chữ số thập phân, và đến hai chữ số thập phân.
2. Hãy làm tròn 0.096 đến hai chữ số thập phân.
3. Một số có hai chữ số thập phân được làm tròn thành 1.4 khi làm tròn đến một chữ số thập phân. Số đó nhỏ nhất có thể là bao nhiêu? Lớn nhất có thể là bao nhiêu?
:::
