---
title: "Góc nâng và góc hạ"
source: content/S19-trigonometry/03-heights-distances/01-hgt-elevation.md
source_hash: "66b84643"
translator: agent
reviewed_by: ""
---

Để tìm chiều cao của một cái cây, hãy đứng cách nó một khoảng đã biết và đo một góc. Trong mục này, ta đặt tên cho các góc mà ta đo, và ta làm một dụng cụ đơn giản để đo chúng.

## Nhìn lên và nhìn xuống

Đường thẳng từ mắt của người quan sát tới một vật là đường ngắm. Đường nằm ngang đi qua mắt thì song song với mặt đất. Khi vật cao hơn mắt, người quan sát nhìn lên. Khi vật thấp hơn mắt, người quan sát nhìn xuống.

::: definition def:hgt-elevation (Góc nâng và góc hạ)
Gọi $E$ là mắt của một người quan sát và $T$ là một vật. Nếu $T$ ở trên đường nằm ngang đi qua $E$, góc giữa đường nằm ngang này và đường ngắm $ET$ là **góc nâng** của $T$ từ $E$. Nếu $T$ ở dưới đường nằm ngang, góc này là **góc hạ** của $T$ từ $E$.
:::

Cả hai góc đều được đo từ phương nằm ngang, không bao giờ từ phương thẳng đứng. Cả hai đều nằm giữa $0^\circ$ và $90^\circ$. @fig:hgt-elevation cho thấy cả hai góc.

::: figure fig:hgt-elevation {fig=s19-hgt-elevation width=1}
(a) Một con mắt ở độ cao 1,6 m so với mặt đất nhìn thấy ngọn của một cái cây cách 25 m dưới góc nâng $32^\circ$. (b) Từ đỉnh $C$ của một vách đá cao 80 m, góc hạ của một chiếc thuyền $B$ là $12^\circ$. Từ chiếc thuyền, góc nâng của $C$ cũng là $12^\circ$.
:::

::: example ex:hgt-tree (Chiều cao của một cái cây)
Một người đứng cách một cái cây 25 m trên mặt đất bằng phẳng và nhìn thấy ngọn cây dưới góc nâng $32^\circ$. Mắt của người đó ở độ cao 1,6 m so với mặt đất. Cái cây cao bao nhiêu?

Xem @fig:hgt-elevation (a). Đường nằm ngang đi qua mắt gặp cái cây ở độ cao 1,6 m so với mặt đất. Tam giác vuông ở trên đường này có góc $32^\circ$ và cạnh kề 25 m. Cạnh đối của nó là $25 \tan 32^\circ \approx 15.62$ m. Cái cây cao khoảng $15.62 + 1.6 = 17.22$ m.
:::

::: pitfall pit:hgt-eye (Độ cao của mắt)
Góc được đo tại mắt, không phải tại chân. Vì vậy tam giác vuông bắt đầu ở độ cao của mắt, và bạn phải cộng thêm độ cao này ở cuối. Nếu bạn quên nó trong @ex:hgt-tree, đáp số bị thiếu 1,6 m.
:::

## Góc nâng và góc hạ bằng nhau

::: proposition prop:hgt-equal (Góc nâng và góc hạ)
Cho hai điểm $A$ và $B$, với $A$ cao hơn $B$. Góc hạ của $B$ từ $A$ bằng góc nâng của $A$ từ $B$.
:::

::: proof
Các đường nằm ngang đi qua $A$ và đi qua $B$ nằm trong một mặt phẳng thẳng đứng cùng với đường thẳng $AB$, và chúng song song với nhau. Đường thẳng $AB$ cắt cả hai đường đó. Góc hạ tại $A$ và góc nâng tại $B$ là hai góc so le trong tạo bởi hai đường thẳng song song này, như trong @fig:hgt-elevation (b). Vậy chúng bằng nhau (@thm:pll-parallel-alternate).
:::

Vì vậy khi một bài toán cho một góc hạ từ một điểm cao, bạn có thể đặt cùng góc đó tại điểm thấp, bên trong tam giác vuông.

::: example ex:hgt-cliff (Một chiếc thuyền nhìn từ vách đá)
Từ đỉnh của một vách đá cao 80 m so với mặt biển, góc hạ của một chiếc thuyền là $12^\circ$. Chiếc thuyền cách chân vách đá bao xa?

Theo @prop:hgt-equal, góc nâng của đỉnh vách đá từ chiếc thuyền là $12^\circ$. Trong tam giác vuông có cạnh thẳng đứng 80 m, cạnh kề với góc $12^\circ$ là khoảng cách $x$. Vậy $\tan 12^\circ = \frac{80}{x}$, và $x = \frac{80}{\tan 12^\circ} \approx 376.4$ m.
:::

::: example ex:hgt-sun (Góc nâng của mặt trời)
Một tòa nhà cao 30 m đổ bóng dài 45 m trên mặt đất bằng phẳng. Tia nắng đi qua đỉnh tòa nhà kết thúc ở đầu mút của bóng. Vậy góc nâng $\alpha$ của mặt trời có $\tan \alpha = \frac{30}{45} = \frac23$, và $\alpha \approx 33.69^\circ$.
:::

## Thước đo góc và sợi chỉ

Bạn có thể đo một góc nâng bằng một thước đo góc, một sợi chỉ và một vật nặng nhỏ. Buộc sợi chỉ vào tâm của thước đo góc, và treo vật nặng vào sợi chỉ. Nhìn dọc theo cạnh thẳng của thước đo góc tới ngọn cây. Sợi chỉ treo thẳng đứng. Đọc góc giữa sợi chỉ và vạch $90^\circ$ của thước đo góc (@fig:hgt-clinometer). Một dụng cụ loại này là một máy đo góc nghiêng.

::: figure fig:hgt-clinometer {fig=s19-hgt-clinometer width=0.55}
Một thước đo góc nghiêng theo đường ngắm một góc $\alpha$ so với phương nằm ngang. Sợi chỉ treo thẳng đứng từ tâm. Sợi chỉ và vạch $90^\circ$ tạo với nhau cùng góc $\alpha$.
:::

Tại sao cách này đúng? Vạch $90^\circ$ vuông góc với cạnh thẳng, và sợi chỉ vuông góc với phương nằm ngang. Quay cạnh thẳng và vạch $90^\circ$ cùng nhau một góc $\alpha$ so với phương nằm ngang. Khi đó vạch $90^\circ$ tạo với phương thẳng đứng góc $\alpha$. Vậy góc giữa sợi chỉ và vạch đó là góc nâng. Trên phần lớn các thước đo góc, bạn đọc số trên thang chia tại chỗ sợi chỉ cắt nó. Số này là $90^\circ - \alpha$ hoặc $90^\circ + \alpha$, nên hãy trừ đi $90^\circ$ hoặc lấy $90^\circ$ trừ đi nó.

Một máy đo góc nghiêng tự làm đo chính xác tới khoảng một độ. Mục 2 cho thấy một sai số như vậy làm thay đổi kết quả thế nào.

::: check chk:hgt-elevation
1. Từ một điểm cách chân một cột cờ 40 m, góc nâng của đỉnh cột là $27^\circ$. Mắt ở độ cao 1,5 m so với mặt đất. Cột cờ cao bao nhiêu?
2. Một phi công ở độ cao 1200 m nhìn thấy một sân bay dưới góc hạ $8^\circ$. Máy bay cách sân bay bao xa, đo dọc theo mặt đất?
3. Góc nâng của mặt trời là $45^\circ$. Bóng của một cây cột cao 3 m dài bao nhiêu?
:::
