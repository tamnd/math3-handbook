---
title: Số pi
source: content/S7-shapes-area-and-volume/08-around-a-circle/03-circum-pi.md
source_hash: "153a675f"
translator: agent
reviewed_by: ""
---

Bảng ở mục trước cho khoảng 3.14 với mọi vật tròn. Trong mục này, bạn thấy vì sao con số này như nhau với mọi hình tròn, và vì sao nó phải nằm giữa 3 và 4.

## Cùng một số cho mọi hình tròn

Hãy nhìn @fig:circum-double. Hình tròn nhỏ có đường kính 2 cm. Hình tròn lớn có đường kính 4 cm. Hình tròn lớn là hình tròn nhỏ được vẽ to gấp đôi. Mọi độ dài trong nó đều dài gấp hai lần, nên chu vi của nó cũng dài gấp hai lần. Chu vi và đường kính đều gấp đôi, nên chu vi chia cho đường kính không thay đổi.

::: figure fig:circum-double {fig=s7-circum-double width=0.8}
Một hình tròn có bề ngang 2 cm có chu vi khoảng 6.28 cm. Một hình tròn có bề ngang 4 cm có chu vi khoảng 12.56 cm. Cả hai độ dài đều gấp đôi, và $C \div d$ vẫn giữ nguyên.
:::

Điều tương tự đúng khi hình to gấp mười lần hay nhỏ bằng một nửa. Vậy mọi hình tròn đều cho cùng một số khi bạn chia chu vi cho đường kính của nó. Số này có một cái tên. Nó được gọi là **số pi**, và ta viết nó bằng chữ cái Hy Lạp $\pi$:
$$\pi = C \div d.$$
Ở S12, bạn sẽ thấy một chứng minh đầy đủ rằng cùng một số đúng cho mọi hình tròn.

## Giữa 3 và 4

Bạn có thể thấy $\pi$ lớn hơn 3 và nhỏ hơn 4 nhờ hai hình có các cạnh thẳng. Hãy nhìn @fig:circum-between.

::: figure fig:circum-between {fig=s7-circum-between width=0.9}
(a) Một [[regular-polygon|đa giác đều]] có 6 cạnh nằm trong một hình tròn. Các cạnh của nó dài bằng bán kính, và chu vi của nó là $6 \times r = 3 \times d$. (b) Một hình vuông bao quanh cùng hình tròn đó. Cạnh của nó là $d$, và chu vi của nó là $4 \times d$.
:::

::: proposition prop:circum-between (Pi nằm giữa 3 và 4)
Chu vi của mọi hình tròn đều lớn hơn 3 lần đường kính và nhỏ hơn 4 lần đường kính:
$$3 \times d < C < 4 \times d, \qquad \text{nên} \qquad 3 < \pi < 4.$$
:::

::: proof (Vì sao lại như vậy)
Ở (a), một [[hexagon|hình lục giác]] có sáu đỉnh nằm trên đường tròn. Kẻ một bán kính tới mỗi đỉnh. Chúng cắt hình lục giác thành sáu hình tam giác. Mỗi hình tam giác có hai cạnh là bán kính, và góc của nó ở tâm bằng một phần sáu của [[full-turn|một vòng]] quay. Vậy mỗi hình tam giác là một [[equilateral-triangle|tam giác đều]], và mỗi cạnh của hình lục giác dài $r$. Chu vi của hình lục giác là $6 \times r = 3 \times d$. Giữa hai đỉnh, đường tròn cong ra ngoài, và một cạnh thẳng là đường ngắn nhất giữa hai đỉnh. Vậy đường tròn dài hơn hình lục giác: $C > 3 \times d$. Ở (b), một hình vuông vừa khít bao quanh hình tròn, và mỗi cạnh của hình vuông dài $d$. Chu vi của nó là $4 \times d$. Ở mỗi góc của hình vuông, đường tròn đi tắt qua góc, còn hình vuông đi đường vòng xa. Vậy đường tròn ngắn hơn hình vuông: $C < 4 \times d$.
:::

## Ngày càng gần hơn

Hình lục giác cho 3. Để tiến gần hơn tới $\pi$, hãy dùng nhiều cạnh hơn. Hãy nhìn @fig:circum-polygons. Mỗi hình có mọi đỉnh nằm trên một hình tròn có bề ngang 1 m. Hình càng có nhiều cạnh, nó càng ôm sát hình tròn, và chu vi của nó càng gần chu vi hình tròn.

::: figure fig:circum-polygons {fig=s7-circum-polygons width=0.8}
Các đa giác đều có 6, 12 và 24 cạnh nằm trong một hình tròn có bề ngang 1 m. Chu vi của chúng khoảng 3.00 m, 3.11 m và 3.13 m.
:::

Các chu vi ngày càng gần 3.14 m. Bạn đã gặp ý tưởng này ở S6. Hơn hai nghìn năm trước, Archimedes đã dùng những hình có 96 cạnh ở bên trong và bên ngoài một hình tròn. Ông chứng tỏ rằng $\pi$ nằm giữa $3\frac{10}{71}$ và $3\frac{1}{7}$. Viết dưới dạng số thập phân, cả hai số này đều bắt đầu bằng 3.14.

## Các chữ số của pi

Các chữ số của $\pi$ không bao giờ kết thúc, và chúng không bao giờ lặp lại theo một khuôn mẫu. Số này bắt đầu là
$$\pi = 3.14159265\ldots$$
Không có phân số nào và không có số thập phân hữu hạn nào bằng đúng $\pi$. Trong cuốn sách này, ta dùng hai số gần với nó:

- $\pi \approx 3.14$, làm tròn tới 2 chữ số thập phân;
- $\pi \approx \frac{22}{7}$, tức là $3\frac{1}{7}$, hay khoảng 3.1429. Số này dễ dùng khi đường kính là một bội của 7.

Dấu $\approx$ có nghĩa là “xấp xỉ bằng”. Một đáp số dùng 3.14 hay $\frac{22}{7}$ là gần đúng, nhưng không chính xác. Với các công việc đo đạc, nó đủ gần.

::: pitfall pit:circum-pi-exact (3.14 không phải là pi)
Pi không phải là 3.14. Nó lớn hơn một chút: 3.14159... Khi bạn viết $C = 3.14 \times 10 = 31.4$ cm, chu vi thật lớn hơn 31.4 cm một chút. Vậy hãy nói “khoảng 31.4 cm”.
:::

::: check chk:circum-pi
1. Một hình tròn có đường kính 10 cm. Không dùng quy tắc, chu vi của nó nằm giữa hai độ dài nào?
2. Số nào gần $\pi$ hơn: 3.14 hay $\frac{22}{7}$? Hãy dùng các chữ số 3.14159.
3. Một hình có 12 cạnh bằng nhau có các đỉnh nằm trên một hình tròn có bề ngang 2 m. Chu vi của nó khoảng 6.21 m. Chu vi hình tròn lớn hơn hay nhỏ hơn 6.21 m? Vì sao?
:::
