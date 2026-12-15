---
title: Đồ thị quãng đường theo thời gian
source: content/S9-ratio-and-rate/04-speed/05-distance-time-graphs.md
source_hash: "f93eb45d"
translator: agent
reviewed_by: ""
---

Leo đạp xe đến nhà một người bạn. Bạn ấy đạp 6 km trong 30 phút, dừng 15 phút ở một cửa hàng, và đạp 4 km cuối trong 20 phút. Một danh sách các con số không cho thấy ngay chuyến đi. Một đồ thị thì có: bạn thấy ngay lúc nào Leo đạp xe và lúc nào bạn ấy dừng.

## Đồ thị của một chuyến đi

::: definition def:spd-distance-time-graph (Đồ thị quãng đường theo thời gian) {lean="none: school language for the graph of a position as a function of time; the hidden layer states the facts about the numbers"}
Một **đồ thị quãng đường theo thời gian** cho thấy một chuyến đi trên hai trục. Thời gian chạy dọc theo trục nằm ngang và khoảng cách từ một nơi cố định đi lên theo trục thẳng đứng. Một điểm $(t, d)$ trên đồ thị cho biết vào thời điểm $t$ người đi ở cách nơi đó một khoảng $d$.
:::

Nơi cố định thường là điểm xuất phát của chuyến đi, và thời gian bắt đầu từ 0 khi chuyến đi bắt đầu. @fig:spd-graph-steady cho thấy ba chuyến đi với vận tốc đều trong 2 giờ: đi bộ với vận tốc 4 km/h, đi xe đạp với vận tốc 12 km/h và đi xe máy với vận tốc 20 km/h.

::: figure fig:spd-graph-steady {fig=s9-spd-graph-steady width=1}
Các đồ thị quãng đường theo thời gian của ba vận tốc đều. Mỗi đồ thị là một đường thẳng đi qua 0, và vận tốc càng nhanh thì đường càng dốc. Trên đường của xe đạp, một bước 1 giờ sang ngang đi lên 12 km.
:::

Hãy đọc đường của xe đạp. Sau 1 giờ xe đạp cách điểm xuất phát 12 km, nên điểm $(1, 12)$ nằm trên đường. Sau 1.5 giờ nó cách điểm xuất phát $12 \times 1.5 = 18$ km, nên $(1.5, 18)$ nằm trên đường. Mỗi điểm là một cặp gồm một thời gian và một quãng đường, như trên trục số kép của @fig:spd-steady.

::: proposition prop:spd-straight-line (Một vận tốc đều là một đường thẳng)
Với một vận tốc đều, đồ thị quãng đường theo thời gian là một đường thẳng đi qua điểm $(0, 0)$. Với mỗi đơn vị thời gian sang phải, đường đi lên một lượng bằng vận tốc. Vậy một vận tốc nhanh hơn cho một đường dốc hơn.
:::

::: proof
Vào thời điểm 0 người đi ở điểm xuất phát, nên $(0, 0)$ nằm trên đồ thị. Hãy bước một đơn vị thời gian sang phải. Trong mỗi đơn vị thời gian người đi đi được cùng một quãng đường, là vận tốc. Vậy mỗi bước một đơn vị sang ngang đi lên một lượng bằng vận tốc, dù bước đó bắt đầu ở đâu trên đồ thị. Tương tự, một bước nửa đơn vị đi lên một nửa vận tốc. Mọi bước cùng độ dài sang ngang đều đi lên cùng một lượng, nên đồ thị không bao giờ bị cong: nó là một đường thẳng. Một người đi nhanh hơn thì đi lên nhiều hơn với mỗi đơn vị sang ngang, nên đường dốc hơn.
:::

Một đường thẳng đi qua 0 là đồ thị của một quan hệ tỉ lệ thuận, và Chương 9 nói về tất cả các đường như vậy.

Để đọc một vận tốc từ một đường thẳng đi qua 0, hãy chọn một điểm trên đường mà bạn đọc rõ được cả hai số, rồi chia quãng đường cho thời gian. Trên đường của xe máy ở @fig:spd-graph-steady, điểm $(2, 40)$ cho $40 \div 2 = 20$ km/h. Bạn cũng có thể dùng một bước bất kỳ dọc theo đường: trên đường của xe đạp, bước từ $(1, 12)$ đến $(2, 24)$ là 1 giờ sang ngang và 12 km đi lên, nên vận tốc là 12 km/h.

::: example ex:spd-not-a-graph (Một đường không thể là một chuyến đi)
Một đường thẳng đứng không thể là một phần của một đồ thị quãng đường theo thời gian. Một đường thẳng đứng từ $(1, 5)$ đến $(1, 8)$ sẽ nói rằng vào thời điểm 1 giờ người đi vừa cách nhà 5 km vừa cách nhà 8 km. Không ai ở hai nơi cùng một lúc. Và một đường đi sang trái sẽ đi ngược thời gian. Một đồ thị quãng đường theo thời gian có thể đi lên, đi xuống, hay nằm ngang, nhưng không bao giờ đi thẳng đứng và không bao giờ đi sang trái.
:::

## Các lần dừng và thay đổi vận tốc

Một chuyến đi có thay đổi vận tốc là một đồ thị gồm các đoạn thẳng, mỗi đoạn cho một phần đi với vận tốc đều. @fig:spd-graph-stop cho thấy chuyến đạp xe của Leo.

::: figure fig:spd-graph-stop {fig=s9-spd-graph-stop width=1}
Chuyến đạp xe của Leo dưới dạng một đồ thị quãng đường theo thời gian: 6 km trong 30 phút, một lần dừng 15 phút, và 4 km trong 20 phút. Đoạn nằm ngang là lần dừng. Cả hai đoạn chuyển động đều có vận tốc 12 km/h.
:::

Đoạn nằm ngang từ phút 30 đến phút 45 là lần dừng. Khi Leo dừng, thời gian vẫn trôi nhưng khoảng cách từ nhà không đổi. Vậy đường đi sang ngang nhưng không đi lên, và vận tốc là 0.

::: example ex:spd-read-graph (Đọc chuyến đạp xe của Leo)
Tìm vận tốc của Leo trên mỗi đoạn của @fig:spd-graph-stop, và vận tốc trung bình của bạn ấy cho cả chuyến.

Bước 1. Tìm các điểm gấp khúc của đồ thị. Chúng là $(0, 0)$, $(30, 6)$, $(45, 6)$ và $(65, 10)$, với thời gian tính bằng phút và quãng đường tính bằng km.

Bước 2. Với mỗi đoạn, chia độ cao mà nó đi lên cho độ dài mà nó đi sang ngang, tính bằng giờ. Đoạn thứ nhất đi 6 km trong 30 phút, tức là 0.5 h, và $6 \div 0.5 = 12$ km/h. Đoạn thứ hai nằm ngang: 0 km/h, một lần dừng. Đoạn thứ ba đi 4 km trong 20 phút, tức là $\tfrac{1}{3}$ h, và $4 \div \tfrac{1}{3} = 12$ km/h.

Bước 3. Để tìm vận tốc trung bình, hãy dùng cả chuyến. Leo đi 10 km trong 65 phút, tức là $\tfrac{65}{60} = \tfrac{13}{12}$ h. Vận tốc trung bình của bạn ấy là $10 \div \tfrac{13}{12} = \tfrac{120}{13} \approx 9.2$ km/h. Nó nhỏ hơn 12 km/h vì lần dừng thêm thời gian mà không thêm quãng đường.
:::

## Nơi hai người gặp nhau

Một đồ thị có thể cho thấy hai người đi cùng một lúc. Mai đi bộ từ nhà với vận tốc 5 km/h trên một con đường đến một ngôi làng cách đó 12 km. Cùng lúc đó Leo đạp xe từ ngôi làng về phía nhà Mai với vận tốc 15 km/h, trên cùng con đường. Hai bạn gặp nhau ở đâu? Ở @fig:spd-meet khoảng cách được đo từ nhà Mai. Đường của Mai bắt đầu ở 0 và đi lên. Leo đến gần nhà Mai hơn, nên đường của Leo bắt đầu ở 12 km và đi xuống.

::: figure fig:spd-meet {fig=s9-spd-meet width=1}
Mai đi bộ từ nhà với vận tốc 5 km/h. Cùng lúc đó Leo đạp xe về phía Mai từ chỗ cách 12 km với vận tốc 15 km/h. Khoảng cách được đo từ nhà Mai. Hai đường cắt nhau ở phút 36 và 3 km: ở đó hai bạn gặp nhau.
:::

Hai bạn gặp nhau khi cả hai ở cùng một nơi vào cùng một lúc: ở một điểm nằm trên cả hai đường, chỗ hai đường cắt nhau. Ở @fig:spd-meet đó là sau 36 phút, cách nhà Mai 3 km.

Bạn có thể kiểm tra điều này bằng ba sự thật. Trong 36 phút, tức là 0.6 h, Mai đi bộ $5 \times 0.6 = 3$ km. Leo đạp xe $15 \times 0.6 = 9$ km, nên Leo cách nhà Mai $12 - 9 = 3$ km. Cũng có một cách không cần đồ thị. Mỗi giờ, khoảng cách giữa hai bạn giảm $5 + 15 = 20$ km. Khoảng cách là 12 km, nên nó hết sau $12 \div 20 = 0.6$ h, tức là 36 phút.

::: pitfall pit:spd-not-a-map (Đồ thị không phải là bức tranh con đường)
Leo nhìn đường của @fig:spd-graph-stop và nói: “Mình đạp xe lên một ngọn đồi, rồi trên đất bằng, rồi lên một ngọn đồi khác.” Nhưng đồ thị không cho thấy đồi. Một đường đi lên nghĩa là khoảng cách từ nhà tăng lên. Một đoạn nằm ngang nghĩa là một lần dừng, không phải đất bằng. Một đường đi xuống, như đường của Leo ở @fig:spd-meet, nghĩa là đến gần nơi cố định hơn, không phải đi xuống dốc. Trước khi đọc một đồ thị, hãy đọc tên các trục của nó.
:::

::: check chk:spd-graphs
1. Một đồ thị quãng đường theo thời gian của một chuyến đi đều đi qua $(0, 0)$ và $(3, 45)$, với thời gian tính bằng giờ và quãng đường tính bằng km. Tìm vận tốc.
2. Hai đường thẳng đi qua 0 biểu diễn hai người đi xe đạp. Một đường dốc hơn. Người đi xe đạp nào nhanh hơn?
3. Một đồ thị có một đoạn nằm ngang từ phút 10 đến phút 25. Lúc đó người đi làm gì?
4. Hai người bạn sống cách nhau 10 km và đi bộ về phía nhau với vận tốc 4 km/h và 6 km/h. Sau bao lâu họ gặp nhau?
:::
