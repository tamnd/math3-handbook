---
title: Hàng rào, cọc và khung
source: content/S7-shapes-area-and-volume/05-perimeter/04-perim-stories.md
source_hash: "b49c4170"
translator: agent
reviewed_by: ""
---

Người ta cần chu vi khi đặt một thứ gì đó quanh một hình: hàng rào quanh một thửa ruộng, khung quanh một bức tranh, dải ruy băng quanh một chiếc bánh, viền gạch quanh một bể bơi. Hãy đọc mỗi bài toán hai lần. Trước hết tìm hình và các cạnh của nó, rồi tìm thứ đi quanh nó.

## Trước hết, một đơn vị

Các cạnh của một hình không phải lúc nào cũng cùng một đơn vị. Trước khi cộng, hãy viết mọi độ dài theo một đơn vị, như ở S6, Chương 8.

::: example ex:perim-desk (Một cái bàn học)
Mặt bàn học của Ben dài 1.2 m và rộng 60 cm. Bạn ấy muốn dán một dải băng dính dọc theo mép bàn, đi hết một vòng. Bạn ấy cần bao nhiêu băng dính? Viết cả hai cạnh theo xăng-ti-mét: 1.2 m là 120 cm. Chu vi là $2 \times (120 + 60) = 2 \times 180 = 360$ cm, tức là 3.6 m.
:::

::: pitfall pit:perim-mixed (Lẫn đơn vị)
Lan tìm chu vi của cái bàn là $2 \times (1.2 + 60) = 122.4$. Nhưng 1.2 đếm mét còn 60 đếm xăng-ti-mét, nên tổng này không có nghĩa gì. Hãy đổi một độ dài trước, rồi mới cộng.
:::

## Cọc hàng rào

Một hàng rào cần cọc. Khi các cọc đứng cách đều nhau dọc theo hàng rào, chu vi cho bạn biết cần bao nhiêu cọc. Hãy nhìn @fig:perim-posts.

::: figure fig:perim-posts {fig=s7-perim-posts width=0.75}
(a) Một khu vườn 10 m nhân 6 m, cứ 2 m dọc hàng rào lại có một cọc: 16 cọc. (b) Một hàng rào thẳng dài 10 m, cứ 2 m có một cọc: 6 cọc.
:::

::: example ex:perim-posts-ring (Cọc quanh một khu vườn)
Khu vườn trong @fig:perim-posts (a) là 10 m nhân 6 m, nên hàng rào của nó dài $2 \times (10 + 6) = 32$ m. Cứ 2 m có một cọc, nên hàng rào có $32 \div 2 = 16$ khoảng 2 m. Hãy đi một vòng: sau mỗi khoảng bạn gặp một cọc, và sau khoảng cuối cùng bạn quay về cọc đầu tiên. Vậy số cọc bằng số khoảng: 16 cọc.
:::

::: pitfall pit:perim-posts-line (Hàng rào thẳng cần thêm một cọc)
Ben dựng một hàng rào thẳng dài 10 m dọc theo một bức tường, cứ 2 m có một cọc. Bạn ấy nói: “$10 \div 2 = 5$ cọc.” Hãy đếm chúng trong @fig:perim-posts (b). Có 5 khoảng, nhưng mỗi khoảng cần một cọc ở cả hai đầu, nên có 6 cọc. Một hàng rào thẳng không khép kín, nên nó cần nhiều hơn số khoảng một cọc. Một hàng rào quanh một hình thì khép kín, nên số cọc bằng số khoảng.
:::

## Khung và viền

Một cái khung bao quanh một bức tranh. Mép trong của khung chạm vào mép bức tranh. Mép ngoài của khung lớn hơn, vì khung có bề rộng. Hãy nhìn @fig:perim-frame.

::: figure fig:perim-frame {fig=s7-perim-frame width=0.45}
Một tấm ảnh dài 20 cm và cao 15 cm trong một cái khung rộng 2 cm. Mép ngoài của khung dài 24 cm và cao 19 cm.
:::

::: example ex:perim-frame (Khung ảnh)
Kim đặt một tấm ảnh dài 20 cm và cao 15 cm vào một cái khung rộng 2 cm. Khung thêm 2 cm ở bên trái và 2 cm ở bên phải. Vậy mép ngoài của khung dài $20 + 2 + 2 = 24$ cm. Tương tự, nó cao $15 + 2 + 2 = 19$ cm. Chu vi của mép ngoài là $2 \times (24 + 19) = 86$ cm. Mép của tấm ảnh chỉ dài $2 \times (20 + 15) = 70$ cm.
:::

## Hết bao nhiêu tiền?

Khi mỗi mét hàng rào, băng dính hay viền có cùng một giá, hãy tìm chu vi trước, rồi nhân.

::: example ex:perim-cost (Hàng rào chắn vịt)
Hàng rào cho luống vườn ở phần mở đầu dài 20 m. Mỗi mét hàng rào giá 5. Vậy hàng rào giá $20 \times 5 = 100$. 10 m của Ben chỉ giá 50, nhưng như thế sẽ để hở hai cạnh, và đàn vịt sẽ đi vào.
:::

::: check chk:perim-stories
1. Một tấm thảm dài 2.5 m và rộng 1.5 m. Đường viền quanh nó dài bao nhiêu?
2. Một thửa ruộng hình vuông có cạnh 40 m. Có một cọc ở mỗi góc, và sau đó cứ 5 m dọc hàng rào lại có một cọc. Có tất cả bao nhiêu cọc?
3. Một bức tranh 30 cm nhân 20 cm có khung rộng 3 cm. Chu vi mép ngoài của khung là bao nhiêu?
4. Băng dính giá 2 cho mỗi mét. Băng dính quanh cái bàn của @ex:perim-desk giá bao nhiêu? Hãy làm tròn lên thành số mét nguyên trước, vì cửa hàng chỉ bán theo mét nguyên.
:::
