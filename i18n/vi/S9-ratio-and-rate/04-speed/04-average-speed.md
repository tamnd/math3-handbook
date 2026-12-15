---
title: Vận tốc trung bình
source: content/S9-ratio-and-rate/04-speed/04-average-speed.md
source_hash: "f9bf1d76"
translator: agent
reviewed_by: ""
---

Gia đình Leo lái xe 120 km đến một cái hồ. Trên đường đi, đường vắng, và cả nhà đi đều với vận tốc 60 km/h. Trên đường về, xe cộ đông, và cả nhà đi đều với vận tốc 40 km/h. Vận tốc của cả chuyến đi và về là bao nhiêu? Hầu hết mọi người nói 50 km/h, số nằm giữa 60 và 40. Mục này cho thấy đáp số là 48 km/h, và vì sao.

## Tổng quãng đường chia cho tổng thời gian

Chuyến đi không có vận tốc đều, nên “quãng đường trong một giờ” không có một đáp số duy nhất, như với xe buýt của @fig:spd-not-steady. Nhưng ta có thể hỏi một câu hỏi khác. Vận tốc đều nào sẽ đưa gia đình đi cùng tổng quãng đường trong cùng tổng thời gian?

::: definition def:spd-average-speed (Vận tốc trung bình) {lean="none: school language for total distance over total time; the hidden layer states the facts about the numbers"}
**Vận tốc trung bình** của một chuyến đi là tổng quãng đường của nó chia cho tổng thời gian của nó:

$$\text{vận tốc trung bình} = \text{tổng quãng đường} \div \text{tổng thời gian}.$$

Đó là vận tốc đều đi được cùng tổng quãng đường trong cùng tổng thời gian.
:::

Tổng thời gian tính cả mọi lần dừng và mọi đoạn đi chậm. Với một chuyến đi có vận tốc đều, vận tốc trung bình chính là vận tốc đều đó, vì quãng đường chia cho thời gian là vận tốc (@prop:spd-three-facts).

::: example ex:spd-averages (Các vận tốc trung bình)
- Xe buýt của @fig:spd-not-steady đi 2.4 km trong 5 phút. Vận tốc trung bình của nó là $2.4 \div 5 = 0.48$ km/phút, tức là $0.48 \times 60 = 28.8$ km/h. Một ô tô đi đều với vận tốc 28.8 km/h sẽ theo kịp xe buýt sau 5 phút, nhưng không phải từng phút một.
- Mai đi bộ 1.2 km đến một cửa hàng trong 15 phút, ở trong cửa hàng 10 phút, và đi bộ 1.2 km về trong 15 phút. Tổng quãng đường là 2.4 km và tổng thời gian là 40 phút, tức là $\tfrac{2}{3}$ h. Vận tốc trung bình của bạn ấy là $2.4 \div \tfrac{2}{3} = 3.6$ km/h. Nếu không dừng, nó là 4.8 km/h.
:::

## Thời gian bằng nhau và quãng đường bằng nhau

Bây giờ quay lại cái hồ. @fig:spd-there-back (a) cho thấy chuyến đi dưới dạng một thanh các giờ, với quãng đường của mỗi giờ trong ô của nó. 120 km lượt đi mất $120 \div 60 = 2$ giờ, và 120 km lượt về mất $120 \div 40 = 3$ giờ.

::: figure fig:spd-there-back {fig=s9-spd-there-back width=1}
Các chuyến đi với vận tốc 60 km/h và 40 km/h dưới dạng các thanh giờ. Mỗi ô là một giờ, với số ki-lô-mét của nó ở trong. (a) Quãng đường bằng nhau, mỗi lượt 120 km: 240 km trong 5 giờ, trung bình 48 km/h. (b) Thời gian bằng nhau, 1 giờ với mỗi vận tốc: 100 km trong 2 giờ, trung bình 50 km/h.
:::

Cả chuyến đi là 240 km trong 5 giờ, nên vận tốc trung bình là $240 \div 5 = 48$ km/h, không phải 50 km/h. Các ô cho thấy vì sao. Gia đình đi 3 giờ với vận tốc 40 km/h và chỉ 2 giờ với vận tốc 60 km/h, nên vận tốc trung bình bị kéo về phía vận tốc chậm.

Ở @fig:spd-there-back (b) các thời gian bằng nhau: 1 giờ với vận tốc 60 km/h và 1 giờ với vận tốc 40 km/h. Khi đó vận tốc trung bình là $100 \div 2 = 50$ km/h, nằm giữa hai vận tốc. Hai mệnh đề sau cho biết khi nào trung bình cộng của hai vận tốc, tức là tổng của chúng chia cho 2, là vận tốc trung bình.

::: proposition prop:spd-equal-times (Thời gian bằng nhau)
Một chuyến đi có hai chặng. Chặng thứ nhất có vận tốc đều $u$ và chặng thứ hai có vận tốc đều $v$, và hai chặng mất thời gian bằng nhau. Khi đó vận tốc trung bình của chuyến đi là trung bình cộng của hai vận tốc, $(u + v) \div 2$.
:::

::: proof
Cho mỗi chặng mất thời gian $t$. Chặng thứ nhất đi được $u \times t$ và chặng thứ hai đi được $v \times t$ (@prop:spd-three-facts). Hai chặng cùng nhau đi được $u \times t + v \times t = (u + v) \times t$. Tổng thời gian là $2 \times t$. Vậy vận tốc trung bình là $(u + v) \times t \div (2 \times t)$. Thời gian $t$ có ở cả quãng đường và thời gian, nên nó bị giản ước, và vận tốc trung bình là $(u + v) \div 2$.
:::

::: proposition prop:spd-equal-distances (Quãng đường bằng nhau)
Một chuyến đi có hai chặng với quãng đường bằng nhau. Chặng thứ nhất có vận tốc đều $u$ và chặng thứ hai có vận tốc đều $v$, và $v$ nhỏ hơn $u$. Khi đó vận tốc trung bình của chuyến đi nhỏ hơn trung bình cộng của hai vận tốc.
:::

::: proof
Hai chặng có cùng quãng đường, và chặng thứ hai chậm hơn, nên nó mất nhiều thời gian hơn (@prop:spd-faster). Hãy tách chặng chậm thành hai phần. Phần thứ nhất mất cùng thời gian với chặng nhanh. Phần thứ hai là thời gian thêm.

Chặng nhanh và phần thứ nhất của chặng chậm có thời gian bằng nhau. Vậy theo @prop:spd-equal-times, vận tốc trung bình của chúng là trung bình cộng $m = (u + v) \div 2$. Nếu trong thời gian thêm chuyến đi cũng tiếp tục với vận tốc $m$, vận tốc trung bình của nó sẽ vẫn là $m$. Nhưng trong thời gian thêm nó đi với vận tốc $v$, nhỏ hơn $m$, nên trong thời gian thêm nó đi một quãng đường ngắn hơn so với khi đi với vận tốc $m$. Vậy cả chuyến đi đi được một quãng đường ngắn hơn một chuyến đi đều với vận tốc $m$ trong cùng tổng thời gian. Tổng quãng đường chia cho tổng thời gian nhỏ hơn $m$.
:::

Vậy trung bình cộng của hai vận tốc là vận tốc trung bình khi các thời gian bằng nhau, và nó quá lớn khi các quãng đường bằng nhau, như trong một chuyến đi và về.

::: example ex:spd-there-back (Đi và về)
Mai đạp xe 12 km lên một ngọn đồi với vận tốc 8 km/h và xuống lại theo cùng con đường với vận tốc 24 km/h. Tìm vận tốc trung bình của bạn ấy.

Bước 1. Tìm thời gian của mỗi chặng. Lên đồi: $12 \div 8 = 1.5$ h. Xuống đồi: $12 \div 24 = 0.5$ h.

Bước 2. Tìm tổng quãng đường và tổng thời gian. Quãng đường là $12 + 12 = 24$ km. Thời gian là $1.5 + 0.5 = 2$ h.

Bước 3. Chia. Vận tốc trung bình là $24 \div 2 = 12$ km/h.

Bước 4. So sánh với trung bình cộng để kiểm tra. Trung bình cộng của 8 và 24 là 16. Vận tốc trung bình, 12 km/h, nhỏ hơn, đúng như @prop:spd-equal-distances nói. Mai đi 1.5 h với vận tốc chậm và chỉ 0.5 h với vận tốc nhanh.
:::

::: pitfall pit:spd-mean-of-speeds (Lấy trung bình cộng của các vận tốc)
Mẹ của Leo lái xe 60 km với vận tốc 30 km/h và sau đó 60 km với vận tốc 90 km/h. Leo nói vận tốc trung bình của mẹ là $(30 + 90) \div 2 = 60$ km/h. Nhưng chặng thứ nhất mất 2 giờ và chặng thứ hai chỉ mất $\tfrac{2}{3}$ h. Chuyến đi là 120 km trong $2\tfrac{2}{3}$ h, và $120 \div 2\tfrac{2}{3} = 45$ km/h. Đừng lấy trung bình cộng của các vận tốc trừ khi các thời gian bằng nhau. Hãy tìm tổng quãng đường và tổng thời gian, tính cả các lần dừng, rồi chia.
:::

::: check chk:spd-average
1. Một ô tô đi 150 km trong 2 giờ, dừng 30 phút, rồi đi 50 km trong 30 phút. Tìm vận tốc trung bình của nó cho cả chuyến đi.
2. Một chiếc thuyền đi 1 giờ với vận tốc 10 km/h rồi 1 giờ với vận tốc 20 km/h. Tìm vận tốc trung bình của nó.
3. Một chiếc thuyền đi 20 km với vận tốc 10 km/h rồi 20 km với vận tốc 20 km/h. Tìm vận tốc trung bình của nó.
4. Vì sao đáp số của câu 2 và câu 3 khác nhau?
:::
