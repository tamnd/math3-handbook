---
title: Đọc và dùng hệ số góc
source: content/S14-linear-functions/02-how-steep/04-slp-reading.md
source_hash: "fa3158e6"
translator: agent
reviewed_by: ""
---

Một người đi xe đạp chạy trên một con đường thẳng qua vùng đồi. Trên bản đồ đường đi, một biển ở mỗi đoạn đường cho biết hệ số góc của đoạn đó: $\tfrac{1}{10}$ ở đoạn leo dốc đầu tiên, 0 ở một đoạn bằng phẳng, $-\tfrac{1}{20}$ ở một đoạn xuống dốc thoai thoải. Người đi xe đạp không cần một hình vẽ. Từ các con số, cô ấy biết đoạn nào đi lên, đoạn nào đi xuống, và đoạn nào khó nhất. Trong mục này, ta học cách đọc hệ số góc theo cùng cách đó, và dùng nó để vẽ đường thẳng và mô tả các tỉ suất.

## Bốn loại đường thẳng

@fig:slp-four-kinds cho thấy bốn loại đường thẳng. Một đường thẳng có thể đi lên về bên phải, đi xuống về bên phải, nằm ngang, hoặc thẳng đứng.

::: figure fig:slp-four-kinds {fig=s14-slp-four-kinds width=0.95}
Bốn đường thẳng. Từ trái sang phải: hệ số góc 2 đi lên về bên phải; hệ số góc $-\tfrac{1}{2}$ đi xuống về bên phải; hệ số góc 0 nằm ngang; một đường thẳng đứng không có hệ số góc.
:::

::: proposition prop:slp-sign (Dấu của hệ số góc)
Cho $L$ là một đường thẳng có hệ số góc $m$. Nếu $m > 0$, thì $L$ đi lên từ trái sang phải. Nếu $m < 0$, thì $L$ đi xuống từ trái sang phải. Nếu $m = 0$, thì $L$ nằm ngang.
:::

::: proof
Lấy hai điểm $P$ và $Q$ của $L$ với $Q$ ở bên phải $P$. Khi đó độ dời ngang từ $P$ đến $Q$ là dương. Độ dời dọc bằng hệ số góc nhân với độ dời ngang, theo định nghĩa của hệ số góc. Một số dương nhân với một độ dời ngang dương thì dương, nên với $m > 0$, độ dời dọc là dương, và $Q$ cao hơn $P$. Với $m < 0$, độ dời dọc là âm, và $Q$ thấp hơn $P$. Với $m = 0$, độ dời dọc bằng 0, và $Q$ ở cùng độ cao với $P$. Theo @thm:slp-same, điều này đúng với mọi cặp điểm của $L$.
:::

Điều này chứng minh quy tắc của Chương 1, nơi ta mới chỉ thấy nó qua hình vẽ: đồ thị của $y = mx + b$ đi lên khi $m > 0$ và đi xuống khi $m < 0$.

Đường thẳng đứng là trường hợp đặc biệt. Mọi điểm của nó có cùng tọa độ thứ nhất, chẳng hạn $x = 3$. Nó không phải là đồ thị của một hàm số bậc nhất, vì một đầu vào 3 có nhiều đầu ra. Mọi độ dời ngang trên nó đều bằng 0, nên nó không có hệ số góc. Đường thẳng nằm ngang $y = 3$ là đồ thị của hàm số bậc nhất với $m = 0$ và $b = 3$, và hệ số góc của nó là 0.

## Dốc hơn và ít dốc hơn

@fig:slp-steeper cho thấy các đường thẳng đi qua gốc tọa độ với các hệ số góc khác nhau.

::: figure fig:slp-steeper {fig=s14-slp-steeper width=0.6}
Các đường thẳng $y = \tfrac{1}{3}x$, $y = x$ và $y = 3x$, nét liền, và đường thẳng $y = -x$, nét đứt. Hệ số góc càng lớn, đường thẳng lên càng dốc. Các đường thẳng $y = x$ và $y = -x$ dốc như nhau, theo hai hướng ngược nhau.
:::

::: proposition prop:slp-steeper (Hệ số góc lớn hơn thì lên nhanh hơn)
Cho $0 < m_1 < m_2$. Ở bên phải gốc tọa độ, đường thẳng $y = m_2 x$ nằm trên đường thẳng $y = m_1 x$.
:::

::: proof
Lấy một đầu vào bất kỳ $x > 0$. Các đầu ra là $m_1 x$ và $m_2 x$. Hiệu của chúng là $m_2 x - m_1 x = (m_2 - m_1) \times x$. Cả hai thừa số đều dương, nên hiệu là dương, và $m_2 x > m_1 x$. Vậy tại mọi điểm ở bên phải gốc tọa độ, đường thẳng thứ hai cao hơn.
:::

Với các hệ số góc âm, ta so sánh độ lớn khi bỏ dấu. Đường thẳng có hệ số góc $-3$ xuống thấp 3 đơn vị với mỗi đơn vị theo chiều ngang, và đường thẳng có hệ số góc $-1$ xuống thấp 1 đơn vị. Vậy hệ số góc $-3$ dốc hơn, dù $-3$ là số nhỏ hơn. [[absolute-value-as-distance|Giá trị tuyệt đối]] từ S10 đo độ dốc: $|-3| = 3$ lớn hơn $|-1| = 1$. Dấu cho biết hướng, và giá trị tuyệt đối cho biết độ dốc.

Hệ số góc 1 nghĩa là lên cao 1 với mỗi đơn vị theo chiều ngang. Trên một lưới có các đơn vị bằng nhau, một đường thẳng như vậy tạo các góc bằng nhau với hai trục. Các hệ số góc giữa 0 và 1 ít dốc hơn đường thẳng này, và các hệ số góc lớn hơn 1 thì dốc hơn. Khi các đơn vị trên hai trục khác nhau, hình vẽ thay đổi, nhưng các con số thì không. Đó là thêm một lý do để tin vào hệ số góc chứ không tin vào hình vẽ.

## Vẽ một đường thẳng từ một điểm và hệ số góc

Khi ta biết một điểm của một đường thẳng và hệ số góc của nó, ta có thể vẽ đường thẳng mà không cần công thức. Hệ số góc cho ta biết cách đi từ điểm đó đến một điểm thứ hai.

::: example ex:slp-draw (Vẽ một đường thẳng từ một điểm và hệ số góc)
Vẽ đường thẳng qua $(-3, 4)$ với hệ số góc $-\tfrac{2}{3}$, như trong @fig:slp-draw.

Bước 1. Viết hệ số góc thành một độ dời dọc chia cho một độ dời ngang với các số nguyên: $-\tfrac{2}{3} = \tfrac{-2}{3}$. Vậy độ dời ngang 3 đi cùng độ dời dọc $-2$.

Bước 2. Bắt đầu tại $(-3, 4)$. Đi 3 sang phải và 2 xuống dưới. Bạn đến $(0, 2)$.

Bước 3. Lặp lại bước đi từ $(0, 2)$: bạn đến $(3, 0)$, rồi đến $(6, -2)$.

Bước 4. Vẽ đường thẳng qua các điểm. Để kiểm tra, tìm hệ số góc từ $(-3, 4)$ đến $(6, -2)$: $\frac{(-2) - 4}{6 - (-3)} = \frac{-6}{9} = -\tfrac{2}{3}$.
:::

::: figure fig:slp-draw {fig=s14-slp-draw width=0.6}
Đường thẳng qua $(-3, 4)$ với hệ số góc $-\tfrac{2}{3}$. Mỗi bước đi 3 sang phải và 2 xuống dưới, và đến điểm tiếp theo của đường thẳng.
:::

Ta cũng có thể viết $-\tfrac{2}{3} = \tfrac{2}{-3}$ và đi 3 sang trái và 2 lên trên. Từ $(-3, 4)$, bước đi này đến $(-6, 6)$, một điểm khác của cùng đường thẳng.

## Hệ số góc như một tỉ suất

Khi các trục mang các đại lượng, hệ số góc là một [[rate|tỉ suất]] có đơn vị. Độ dời dọc có đơn vị của đầu ra, và độ dời ngang có đơn vị của đầu vào. Vậy hệ số góc có đơn vị “đơn vị đầu ra cho mỗi đơn vị đầu vào”.

::: example ex:slp-rates (Hệ số góc có đơn vị)
1. Một người đi xe đạp với tốc độ đều. Sau 2 giờ, cô ấy đã đi được 30 km, và sau 5 giờ thì được 75 km. Trên đồ thị quãng đường theo thời gian, hệ số góc là $\frac{75 - 30}{5 - 2} = \frac{45}{3} = 15$. Đơn vị là km cho mỗi giờ. Hệ số góc là tốc độ của cô ấy, 15 km/h.
2. Cây nến của Chương 1 có chiều cao $y = 20 - 2t$ tính bằng cm sau $t$ giờ. Hệ số góc là $-2$ cm cho mỗi giờ. Dấu âm cho biết chiều cao giảm xuống.
3. Việc thuê xe đạp của Chương 1 tốn $c = 4h + 6$. Hệ số góc là 4 cho mỗi giờ, giá của một giờ thêm.
:::

Vậy đồ thị quãng đường theo thời gian càng dốc, chuyển động càng nhanh. Một đoạn nằm ngang của một đồ thị như vậy nghĩa là vật không di chuyển. Một đồ thị quãng đường không thể thẳng đứng, vì một vật không thể ở hai khoảng cách khác nhau tại cùng một thời điểm.

::: pitfall pit:slp-zero-none (Hệ số góc 0 và không có hệ số góc)
Leo nói rằng đường thẳng đứng $x = 2$ có hệ số góc 0, vì “nó không đi sang ngang”. Bạn ấy đã nhầm hai trường hợp đặc biệt. Trên một đường thẳng nằm ngang, độ dời dọc bằng 0, và hệ số góc là $\tfrac{0}{\text{độ dời ngang}} = 0$. Trên một đường thẳng đứng, độ dời ngang bằng 0, và $\tfrac{\text{độ dời dọc}}{0}$ không phải là một số. Một con đường nằm ngang thì dễ đi, với hệ số góc 0. Một bức tường thẳng đứng thì không đi được, và nó không có hệ số góc.
:::

::: check chk:slp-reading
1. Không vẽ hình, hãy nói mỗi đường thẳng đi lên, đi xuống, nằm ngang hay thẳng đứng: $y = 7 - 3x$, $y = \tfrac{1}{4}x - 2$, $y = -5$, $x = -5$.
2. Sắp xếp các đường thẳng $y = 2x$, $y = -4x$, $y = \tfrac{1}{2}x$ và $y = -x$ từ ít dốc nhất đến dốc nhất.
3. Vẽ đường thẳng qua $(1, -2)$ với hệ số góc $\tfrac{3}{2}$. Cho biết thêm hai điểm của nó.
4. Một bể chứa 500 lít. Sau 10 phút, bể chứa 380 lít, và nước chảy ra với một tỉ suất đều. Tìm hệ số góc của đồ thị lượng nước theo thời gian, kèm đơn vị.
:::
