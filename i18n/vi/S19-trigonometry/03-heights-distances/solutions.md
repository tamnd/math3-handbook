---
title: Lời giải
source: content/S19-trigonometry/03-heights-distances/solutions.md
source_hash: "88b24192"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hgt-elevation
1. Cột cờ cao $40 \tan 27^\circ + 1.5 \approx 20.38 + 1.5 = 21.88$ m.
2. Góc nâng của máy bay từ sân bay cũng là $8^\circ$ (@prop:hgt-equal). Vậy khoảng cách là $\frac{1200}{\tan 8^\circ} \approx 8538$ m.
3. Bóng dài $\frac{3}{\tan 45^\circ} = 3$ m, bằng chiều cao của cây cột.
:::

::: answer chk:hgt-two-angles
1. Theo @eq:hgt-two-angles, $h = \frac{50 \tan 20^\circ \tan 35^\circ}{\tan 35^\circ - \tan 20^\circ} \approx 37.90$ m.
2. Trong tam giác $AFP$, $AF = \frac{h}{\tan \alpha}$. Với @eq:hgt-two-angles, ta được $AF = \frac{d \tan \beta}{\tan \beta - \tan \alpha}$.
3. Gọi $x$ là khoảng cách và $c$ là chiều cao của cây cột. Khi đó $c = x \tan 45^\circ = x$ và $c + 3 = x \tan 50^\circ$. Trừ hai đẳng thức: $3 = x(\tan 50^\circ - \tan 45^\circ)$, nên $x = \frac{3}{\tan 50^\circ - 1} \approx 15.65$ m.
:::

::: answer chk:hgt-bearings
1. Hướng đông bắc là $045^\circ$, hướng đông nam là $135^\circ$ và hướng tây nam là $225^\circ$.
2. Theo @prop:hgt-back, phương vị đó là $215^\circ - 180^\circ = 035^\circ$.
3. Góc nhọn với đường chỉ hướng nam là $250^\circ - 180^\circ = 70^\circ$. Máy bay ở về phía tây của điểm xuất phát $300 \sin 70^\circ \approx 281.9$ km và về phía nam $300 \cos 70^\circ \approx 102.6$ km.
:::

::: answer chk:hgt-space
1. Tam giác $AFB$ có góc vuông tại $F$, nên trung điểm $N$ của $AB$ cách đều $A$, $B$ và $F$. Vậy $FN = \frac{AB}{2} \approx 47.21$ m. Góc nâng $\gamma$ có $\tan \gamma = \frac{39.06}{47.21}$, nên $\gamma \approx 39.61^\circ$.
2. Đường chéo đi từ một đỉnh của đáy tới đỉnh đối diện của mặt trên. Chân của nó trên đáy là đỉnh đối diện của đáy, ở khoảng cách $\sqrt2$. Vậy $\tan \theta = \frac{1}{\sqrt2}$, và $\theta \approx 35.26^\circ$.
3. Với $h = 0.1$ km, khoảng cách là khoảng $\sqrt{2 \cdot 6371 \cdot 0.1} \approx 35.70$ km.
:::

## Bài tập

::: solution exr:hgt-lighthouse
Góc nâng của đỉnh hải đăng từ con tàu là $7^\circ$ (@prop:hgt-equal). Khoảng cách là $\frac{45}{\tan 7^\circ} \approx 366.5$ m.
:::

::: solution exr:hgt-shadow
$\tan \alpha = \frac{4}{6.5}$, nên $\alpha \approx 31.61^\circ$.
:::

::: solution exr:hgt-building
Phần ở trên mắt là $60 \tan 35^\circ \approx 42.01$ m. Tòa nhà cao khoảng $42.01 + 1.5 = 43.51$ m.
:::

::: solution exr:hgt-exact
Chiều cao là $30 \tan 60^\circ = 30\sqrt3 \approx 51.96$ m. Góc nâng bằng $30^\circ$ ở khoảng cách $\frac{30\sqrt3}{\tan 30^\circ} = \frac{30\sqrt3}{\sqrt3 / 3} = 90$ m.
:::

::: solution exr:hgt-bearing-names
(a) Hướng tây là $270^\circ$, và hướng tây bắc là $315^\circ$.

(b) $047^\circ + 180^\circ = 227^\circ$.

(c) $312^\circ - 180^\circ = 132^\circ$.
:::

::: solution exr:hgt-components
Góc nhọn với đường chỉ hướng nam là $180^\circ - 125^\circ = 55^\circ$. Chiếc thuyền ở về phía đông của điểm xuất phát $20 \sin 55^\circ \approx 16.38$ km và về phía nam $20 \cos 55^\circ \approx 11.47$ km.
:::

::: solution exr:hgt-two-buildings
Góc hạ của chân tòa nhà là $35^\circ$, và đỉnh của tòa nhà thứ nhất cao 40 m so với mặt đất. Vậy khoảng cách là $d = \frac{40}{\tan 35^\circ} \approx 57.13$ m. Đỉnh của tòa nhà cao hơn cao hơn đỉnh thứ nhất $d \tan 25^\circ \approx 26.64$ m. Vậy chiều cao của nó khoảng $40 + 26.64 = 66.64$ m.
:::

::: solution exr:hgt-approach
Theo @eq:hgt-two-angles với $d = 400$, $\alpha = 12^\circ$ và $\beta = 18^\circ$,
$$ h = \frac{400 \tan 12^\circ \tan 18^\circ}{\tan 18^\circ - \tan 12^\circ} \approx 245.9 \text{ m} . $$
:::

::: solution exr:hgt-balloon
Gọi $h$ là độ cao và $F$ là điểm của $AB$ ở ngay dưới khí cầu. Khi đó $AF = \frac{h}{\tan 40^\circ}$ và $FB = \frac{h}{\tan 55^\circ}$. Tổng của chúng bằng 1000 m, nên
$$ h = \frac{1000}{\frac{1}{\tan 40^\circ} + \frac{1}{\tan 55^\circ}} \approx 528.6 \text{ m} . $$
:::

::: solution exr:hgt-ship-two
Khoảng cách thứ nhất từ chân vách đá là $\frac{60}{\tan 10^\circ} \approx 340.28$ m, và khoảng cách thứ hai là $\frac{60}{\tan 20^\circ} \approx 164.85$ m. Chiếc thuyền đã đi khoảng $340.28 - 164.85 = 175.4$ m.
:::

::: solution exr:hgt-return
Hai phương vị chênh nhau $90^\circ$, nên hướng bay rẽ một góc vuông. Khoảng cách là $\sqrt{250^2 + 180^2} \approx 308.1$ km. Góc tại điểm xuất phát giữa hướng bay thứ nhất và đường thẳng tới điểm cuối có $\tan \varphi = \frac{180}{250}$, nên $\varphi \approx 35.75^\circ$. Phương vị của điểm cuối từ điểm xuất phát là khoảng $040^\circ + 35.75^\circ = 075.75^\circ$. Để quay về, máy bay bay theo phương vị $255.75^\circ$, khoảng $256^\circ$.
:::

::: solution exr:hgt-walk
Phần thứ nhất đi $5 \sin 70^\circ \approx 4.698$ km về phía đông và $5 \cos 70^\circ \approx 1.710$ km về phía bắc. Phần thứ hai tạo với đường chỉ hướng nam góc nhọn $20^\circ$. Nó đi $3 \sin 20^\circ \approx 1.026$ km về phía tây và $3 \cos 20^\circ \approx 2.819$ km về phía nam. Tổng cộng, người đi bộ ở về phía đông của điểm xuất phát $4.698 - 1.026 = 3.672$ km và về phía nam $2.819 - 1.710 = 1.109$ km. Khoảng cách là $\sqrt{3.672^2 + 1.109^2} \approx 3.84$ km. Góc với đường chỉ hướng nam có $\tan \varphi = \frac{3.672}{1.109}$, nên $\varphi \approx 73.20^\circ$, và phương vị là $180^\circ - 73.20^\circ \approx 106.8^\circ$.
:::

::: solution exr:hgt-room
Đường chéo của sàn là $\sqrt{5^2 + 4^2} = \sqrt{41} \approx 6.403$ m. Sợi dây, đường chéo này và một cạnh thẳng đứng của căn phòng tạo thành một tam giác vuông. Vậy sợi dây dài $\sqrt{41 + 9} = \sqrt{50} \approx 7.07$ m. Góc $\theta$ với sàn có $\tan \theta = \frac{3}{\sqrt{41}}$, nên $\theta \approx 25.10^\circ$.
:::

::: solution exr:hgt-window
Gọi $d$ là khoảng cách từ cửa sổ tới ngọn tháp. Chân tháp thấp hơn cửa sổ $a$, nên $\tan \beta = \frac{a}{d}$, và $d = \frac{a}{\tan \beta}$. Đỉnh tháp cao hơn cửa sổ $d \tan \alpha$. Vậy chiều cao là
$$ a + d \tan \alpha = a + \frac{a \tan \alpha}{\tan \beta} = a \, \frac{\tan \beta + \tan \alpha}{\tan \beta} . $$
:::

::: hint exr:hgt-slope
Tìm khoảng cách theo phương nằm ngang từ người đó tới chân cây, và chân cây cao hơn người đó bao nhiêu. Sau đó dùng khoảng cách theo phương nằm ngang và góc $35^\circ$.
:::

::: solution exr:hgt-slope
Chân cây cách người đó $30 \cos 10^\circ \approx 29.54$ m theo phương nằm ngang, và cao hơn $30 \sin 10^\circ \approx 5.21$ m. Ngọn cây cao hơn người đó $29.54 \tan 35^\circ \approx 20.69$ m. Vậy cái cây cao khoảng $20.69 - 5.21 = 15.48$ m.
:::

::: hint exr:hgt-south-west
Gọi $F$ là chân tháp. Tìm $FA$ và $FB$ theo $h$, và dùng góc vuông tại $F$ giữa hướng nam và hướng tây.
:::

::: solution exr:hgt-south-west
(a) Như trong @ex:hgt-tower-space, $FA = \frac{h}{\tan \alpha}$ và $FB = \frac{h}{\tan \beta}$. Hướng nam và hướng tây tạo thành một góc vuông tại $F$, nên
$$ d^2 = FA^2 + FB^2 = h^2 \left( \frac{1}{\tan^2 \alpha} + \frac{1}{\tan^2 \beta} \right) . $$
Chia cho biểu thức trong ngoặc rồi lấy căn bậc hai.

(b) $\frac{1}{\tan^2 30^\circ} = 3$ và $\frac{1}{\tan^2 45^\circ} = 1$. Vậy $h = \frac{100}{\sqrt4} = 50$ m.
:::

::: hint exr:hgt-pass
Tìm các góc của tam giác $STL$, trong đó $L$ là ngọn hải đăng. Hãy dùng góc ngoài tại $T$.
:::

::: solution exr:hgt-pass
Gọi $L$ là ngọn hải đăng. Góc $TSL$ bằng $30^\circ$. Góc ngoài của tam giác $STL$ tại $T$ bằng $60^\circ$, nên theo @cor:pll-exterior-angle, $\angle SLT = 60^\circ - 30^\circ = 30^\circ$. Vậy tam giác cân, và $TL = TS = 10$ km. Khi con tàu tới gần nhất, đường thẳng tới ngọn hải đăng vuông góc với hướng đi. Khoảng cách này là $TL \sin 60^\circ = 10 \cdot \frac{\sqrt3}{2} = 5\sqrt3 \approx 8.66$ km.
:::

::: hint exr:hgt-two-lights
Đường thẳng tiếp xúc với Trái Đất tại một điểm $H$ nằm giữa hai ngọn hải đăng. Mỗi phần của đường thẳng là khoảng cách tới đường chân trời từ một đỉnh.
:::

::: solution exr:hgt-two-lights
Đường thẳng nối hai đỉnh tiếp xúc với Trái Đất tại $H$. Từ đỉnh thứ nhất, $H$ là đường chân trời, ở khoảng cách $\sqrt{2 \cdot 6371 \cdot 0.04} \approx 22.58$ km. Từ đỉnh thứ hai, nó ở khoảng cách $\sqrt{2 \cdot 6371 \cdot 0.06} \approx 27.65$ km. Vậy ánh sáng đi xa được khoảng $22.58 + 27.65 = 50.23$ km. Các cung trên Trái Đất gần như bằng các độ dài này, nên đây cũng là khoảng cách giữa hai ngọn hải đăng.
:::

::: hint exr:hgt-best-angle
So sánh mỗi thay đổi với giá trị ở giữa của nhóm đó.
:::

::: solution exr:hgt-best-angle
(a) Với $9^\circ$, $10^\circ$ và $11^\circ$: 7,92 m; 8,82 m và 9,72 m. Với $44^\circ$, $45^\circ$ và $46^\circ$: 48,28 m; 50,00 m và 51,78 m. Với $79^\circ$, $80^\circ$ và $81^\circ$: 257,2 m; 283,6 m và 315,7 m.

(b) Gần $10^\circ$, chiều cao thay đổi khoảng 10 % cho mỗi độ. Gần $45^\circ$, nó thay đổi khoảng 3,5 %. Gần $80^\circ$, nó lại thay đổi khoảng 10 %, và thay đổi khi tăng góc lớn hơn thay đổi khi giảm góc. Vậy chỗ đứng tốt nhất là nơi góc nâng gần $45^\circ$, tức là ở khoảng cách xấp xỉ bằng chiều cao.
:::

::: hint exr:hgt-statue
Cho đường tròn đi qua đỉnh $T$ và chân $B$ của bức tượng tiếp xúc với mặt đất tại $X_0$. Tìm $FX_0$, trong đó $F$ là chân cột, bằng @prop:cir-tangent-secant. Với mọi điểm $X$ khác của mặt đất, hãy so sánh $\angle BXT$ với một góc nội tiếp.
:::

::: solution exr:hgt-statue
Gọi $F$ là chân cột, $B$ là chân bức tượng và $T$ là đỉnh của nó, nên $FB = 6$ và $FT = 9$. Cho một đường tròn đi qua $B$ và $T$ tiếp xúc với mặt đất tại $X_0$, ở phía của người quan sát. Theo @prop:cir-tangent-secant, $FX_0^2 = FB \cdot FT = 54$. Vậy $FX_0 = \sqrt{54} = 3\sqrt6 \approx 7.35$ m.

Gọi $X \ne X_0$ là một điểm khác của mặt đất ở phía này. Mặt đất chỉ tiếp xúc với đường tròn tại $X_0$, nên $X$ nằm ngoài đường tròn. Đoạn thẳng $XT$ đi qua phần bên trong đường tròn, nên nó cắt đường tròn lần nữa tại một điểm $Y$ nằm giữa $X$ và $T$. Theo @cor:cir-same-arc, $\angle BYT = \angle BX_0T$. Góc $BYT$ là một góc ngoài của tam giác $BXY$, nên nó lớn hơn $\angle BXY = \angle BXT$ (@thm:pll-exterior-inequality). Vậy $\angle BXT < \angle BX_0T$, và bức tượng trông lớn nhất từ khoảng cách $3\sqrt6 \approx 7.35$ m. Ở đó, các góc nâng của $T$ và $B$ có tang bằng $\frac{9}{\sqrt{54}}$ và $\frac{6}{\sqrt{54}}$. Chúng khoảng $50.77^\circ$ và $39.23^\circ$, nên bức tượng chiếm góc $11.54^\circ$.
:::
