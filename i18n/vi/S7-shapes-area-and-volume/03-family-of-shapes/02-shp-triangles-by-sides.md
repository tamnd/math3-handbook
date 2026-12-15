---
title: Phân loại hình tam giác theo cạnh
source: content/S7-shapes-area-and-volume/03-family-of-shapes/02-shp-triangles-by-sides.md
source_hash: "d4cef712"
translator: agent
reviewed_by: ""
---

Mọi hình tam giác đều có ba cạnh. Có khi ba cạnh bằng nhau, có khi hai trong ba cạnh bằng nhau, và có khi không có hai cạnh nào bằng nhau. Trong mục này, bạn phân loại các hình tam giác theo cạnh, và bạn xem các cạnh bằng nhau cho biết điều gì về các góc.

## Ba loại hình tam giác

Hãy đo ba cạnh của một hình tam giác bằng thước kẻ. Rồi so sánh ba độ dài.

- Một **tam giác đều** có ba cạnh bằng nhau.
- Một **tam giác cân** có ít nhất hai cạnh bằng nhau.
- Một **tam giác thường** có ba cạnh dài khác nhau: không có hai cạnh nào của nó bằng nhau.

@fig:shp-by-sides cho thấy mỗi loại một hình tam giác. Các dấu bằng nhau cho bạn biết những cạnh nào bằng nhau. Trong tam giác thường, mỗi cạnh có một số gạch khác nhau, nên không có hai cạnh nào bằng nhau.

::: figure fig:shp-by-sides {fig=s7-shp-by-sides width=0.75}
Các hình tam giác được phân loại theo cạnh. Các cạnh có cùng số gạch thì bằng nhau.
:::

Hãy để ý mấy chữ “ít nhất hai” trong nghĩa của tam giác cân. Một tam giác đều có ba cạnh bằng nhau, nên nó có ít nhất hai cạnh bằng nhau. Vậy mọi tam giác đều cũng là tam giác cân. Trong một tam giác cân chỉ có hai cạnh bằng nhau, cạnh thứ ba là cạnh đáy. Đỉnh đối diện với cạnh đáy là đỉnh trên cùng.

Chữ “cân” có nghĩa là hai bên bằng nhau, như hai đĩa của một cái cân thăng bằng: hai cạnh bằng nhau là hai cạnh bên.

::: example ex:shp-sort-sides (Phân loại bằng cách đo)
Kim đo ba hình tam giác. Hình thứ nhất có các cạnh 5 cm, 5 cm và 3 cm. Hai cạnh bằng nhau, nên nó là một tam giác cân có cạnh đáy 3 cm. Hình thứ hai có các cạnh 4 cm, 4 cm và 4 cm. Nó là một tam giác đều, và nó cũng là tam giác cân. Hình thứ ba có các cạnh 3 cm, 4 cm và 5 cm. Không có hai cạnh nào bằng nhau, nên nó là một tam giác thường.
:::

## Gấp một tam giác cân

Hãy vẽ một tam giác cân ABC trên giấy nháp, với AB và AC bằng nhau, rồi cắt nó ra. Gấp nó lại sao cho cạnh AB nằm lên cạnh AC. @fig:shp-iso-fold (a) cho thấy nếp gấp là một đường nét đứt từ A tới điểm M trên BC.

::: figure fig:shp-iso-fold {fig=s7-shp-iso-fold width=0.7}
(a) Nếp gấp từ A tới M đặt một nửa của tam giác cân lên nửa kia. (b) Một tam giác đều gấp được theo ba cách.
:::

::: proposition prop:shp-iso-base (Hai góc ở đáy của một tam giác cân)
Trong một tam giác cân, hai góc ở hai đầu cạnh đáy bằng nhau.
:::

::: proof (Vì sao lại như vậy)
Hãy gấp hình tam giác theo đường thẳng đi qua A chia góc ở A thành hai phần bằng nhau. Khi đó cạnh AB nằm dọc theo cạnh AC. Hai cạnh này bằng nhau, nên điểm B rơi đúng vào điểm C. Cạnh BM rơi lên cạnh CM, nên góc ở B rơi lên góc ở C và khớp với nó. Hai góc khớp lên nhau thì bằng nhau.
:::

Nếp gấp cũng cho thấy M là điểm chính giữa của BC, và nếp gấp gặp BC theo một góc vuông.

::: proposition prop:shp-equi-angles (Các góc của một tam giác đều)
Mỗi góc của một tam giác đều bằng $60^\circ$.
:::

::: proof (Vì sao lại như vậy)
Gọi hình tam giác là ABC. AB và AC bằng nhau, nên theo @prop:shp-iso-base các góc ở B và ở C bằng nhau. BA và BC cũng bằng nhau, nên theo cùng cách đó các góc ở A và ở C bằng nhau. Vậy cả ba góc bằng nhau. Chúng cộng lại được $180^\circ$ (@prop:prot-triangle-sum), nên mỗi góc là $180 \div 3 = 60$ độ.
:::

Vậy một tam giác đều có các cạnh bằng nhau và các góc bằng nhau. Nó là đa giác đều có ba cạnh, và nó là hình tam giác đều trong bảng của Mục 1.

::: pitfall pit:shp-iso-turned (Các cạnh bằng nhau có thể quay về bất kỳ hướng nào)
Lan nghĩ rằng một tam giác cân phải đứng trên cạnh đáy, với đỉnh trên cùng hướng lên. Nhưng bạn có thể xoay hình tam giác trên trang giấy, và các cạnh của nó vẫn giữ nguyên độ dài. Một tam giác cân có thể nằm trên một cạnh bên, hoặc chĩa xuống dưới. Để tìm cạnh đáy, trước hết hãy tìm hai cạnh bằng nhau. Cạnh thứ ba là cạnh đáy, dù nó nằm ở đâu.
:::

::: check chk:shp-sides
1. Một hình tam giác có các cạnh 6 cm, 4 cm và 6 cm. Nó là loại hình tam giác nào? Cạnh nào là cạnh đáy?
2. Có phải mọi tam giác cân đều là tam giác đều không? Có phải mọi tam giác đều đều là tam giác cân không?
3. Trong một tam giác cân, góc ở một đầu cạnh đáy là $70^\circ$. Góc ở đầu kia của cạnh đáy là bao nhiêu? Góc ở đỉnh trên cùng là bao nhiêu?
:::
