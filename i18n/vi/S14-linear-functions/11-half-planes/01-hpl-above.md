---
title: "Phía trên và phía dưới một đường thẳng"
source: content/S14-linear-functions/11-half-planes/01-hpl-above.md
source_hash: "96c1e6d6"
translator: agent
reviewed_by: ""
---

Lấy đường thẳng $y = x + 1$, và ba điểm $(2, 5)$, $(2, 3)$ và $(2, 1)$, điểm này nằm trên điểm kia. Tại $x = 2$, đường thẳng có $y = 3$, nên điểm ở giữa nằm trên đường thẳng. Điểm $(2, 5)$ ở phía trên đường thẳng, và $5 > 2 + 1$. Điểm $(2, 1)$ ở phía dưới đường thẳng, và $1 < 2 + 1$. Vậy có vẻ bất phương trình $y > x + 1$ chọn ra các điểm ở phía trên đường thẳng. Trong mục này, ta chứng minh điều đó.

## Nửa mặt phẳng

Một đường thẳng cắt mặt phẳng thành hai phần, mỗi phần ở một phía của đường thẳng.

::: definition def:hpl-half-plane (Nửa mặt phẳng và đường biên) {lean="none: the school names for the set of points on one side of a line in the plane, with or without the line, and for that line"}
Các điểm của mặt phẳng nằm về một phía của một đường thẳng tạo thành một **nửa mặt phẳng**. Đường thẳng đó là **đường biên** của nửa mặt phẳng. Một nửa mặt phẳng là đóng khi nó chứa đường biên của nó, và là mở khi nó không chứa đường biên.
:::

Với một đường thẳng $y = mx + b$ không thẳng đứng, một điểm $(x_0, y_0)$ ở phía trên đường thẳng khi nó ở phía trên điểm của đường thẳng có cùng tọa độ thứ nhất, tức là điểm $(x_0, mx_0 + b)$. Nó ở phía dưới đường thẳng khi nó ở phía dưới điểm đó. Hai nửa mặt phẳng của đường thẳng là các điểm ở phía trên nó và các điểm ở phía dưới nó.

::: theorem thm:hpl-above (Các nghiệm của y > mx + b)
Các nghiệm của $y > mx + b$ là các điểm ở phía trên đường thẳng $y = mx + b$. Các nghiệm của $y < mx + b$ là các điểm ở phía dưới đường thẳng đó. Các nghiệm của $y \geq mx + b$ và của $y \leq mx + b$ là các nửa mặt phẳng đó cùng với đường thẳng.
:::

::: proof
Lấy một điểm $(x_0, y_0)$. Điểm $(x_0, mx_0 + b)$ nằm trên đường thẳng, và nó nằm trên cùng một đường thẳng đứng với $(x_0, y_0)$. Vậy $(x_0, y_0)$ ở phía trên đường thẳng khi và chỉ khi $y_0 > mx_0 + b$, tức là khi và chỉ khi $(x_0, y_0)$ là một nghiệm của $y > mx + b$. Tương tự, nó ở phía dưới đường thẳng khi và chỉ khi $y_0 < mx_0 + b$, và nó nằm trên đường thẳng khi và chỉ khi $y_0 = mx_0 + b$. Bất phương trình $y \geq mx + b$ có nghĩa là $y > mx + b$ hoặc $y = mx + b$, nên các nghiệm của nó là các điểm ở phía trên đường thẳng và các điểm nằm trên đường thẳng. Điều tương tự đúng với $\leq$.
:::

Vậy [[solution-set|tập nghiệm]] của một bất phương trình ngặt, với $<$ hoặc $>$, là một nửa mặt phẳng mở. Ta vẽ đường biên của nó bằng nét đứt, để cho thấy các điểm của đường thẳng không phải là nghiệm. Tập nghiệm của một bất phương trình với $\leq$ hoặc $\geq$ là một nửa mặt phẳng đóng, và ta vẽ đường biên của nó bằng nét liền. @fig:hpl-two cho thấy cả hai loại.

::: figure fig:hpl-two {fig=s14-hpl-two width=0.95}
Bên trái: các nghiệm của $y > x + 1$, nửa mặt phẳng mở ở phía trên đường thẳng nét đứt $y = x + 1$. Bên phải: các nghiệm của $y \leq -\frac{1}{2}x + 2$, nửa mặt phẳng đóng ở phía dưới đường thẳng nét liền $y = -\frac{1}{2}x + 2$.
:::

::: example ex:hpl-points (Ba điểm và y ≥ 2x − 1)
Những điểm nào trong các điểm $(1, 1)$, $(3, 4)$ và $(0, 0)$ là nghiệm của $y \geq 2x - 1$?

Với $(1, 1)$: $2 \times 1 - 1 = 1$, và $1 \geq 1$ là đúng. Điểm này nằm trên đường biên, và nó là một nghiệm. Với $(3, 4)$: $2 \times 3 - 1 = 5$, và $4 \geq 5$ là sai. Điểm này ở phía dưới đường thẳng. Với $(0, 0)$: $2 \times 0 - 1 = -1$, và $0 \geq -1$ là đúng. Điểm này ở phía trên đường thẳng.
:::

::: example ex:hpl-quarters (Một phản ví dụ: hai góc phần tư)
Các nghiệm của $x \times y > 0$ là các điểm có hai tọa độ cùng dấu. Chúng lấp đầy [[quadrant|góc phần tư]] thứ nhất và thứ ba của S10, không kể các trục. Tập này không phải là một nửa mặt phẳng. Các điểm $(1, 1)$ và $(-1, -1)$ là nghiệm, nhưng $(0, 0)$, nằm chính giữa hai điểm đó, thì không. Trong @sec:hpl-systems, ta chứng minh rằng một nửa mặt phẳng luôn chứa điểm nằm chính giữa hai điểm bất kỳ của nó. Bất phương trình $x \times y > 0$ không phải là bất phương trình bậc nhất, vì nó nhân hai ẩn với nhau.
:::

## Vẽ một nửa mặt phẳng

::: example ex:hpl-draw (Các nghiệm của y < −2x + 4)
Hãy vẽ các nghiệm của $y < -2x + 4$.

Bước 1. Vẽ đường biên $y = -2x + 4$. Nó đi qua $(0, 4)$ và $(2, 0)$.

Bước 2. Bất phương trình là ngặt, nên vẽ đường thẳng bằng nét đứt.

Bước 3. Theo @thm:hpl-above, các nghiệm của $y < -2x + 4$ ở phía dưới đường thẳng. Tô màu phía đó.

Bước 4. Kiểm tra bằng một điểm: $(0, 0)$ cho $0 < 4$, là đúng, và $(0, 0)$ ở phía dưới đường thẳng, trong phần được tô màu.
:::

::: pitfall pit:hpl-dashed (Một đường nét liền cho một bất phương trình ngặt)
Minh vẽ $y > x + 1$ bằng một đường nét liền. Khi đó hình vẽ của bạn ấy nói rằng $(0, 1)$ là một nghiệm. Nhưng $1 > 0 + 1$ là sai. Với $<$ và $>$, đường biên không thuộc về các nghiệm, nên hãy vẽ nó bằng nét đứt. Với $\leq$ và $\geq$, hãy vẽ nó bằng nét liền.
:::

::: check chk:hpl-above
1. Những điểm nào trong các điểm $(0, 0)$, $(1, 5)$ và $(2, 3)$ là nghiệm của $y > 2x - 1$?
2. Hãy mô tả các nghiệm của $y \leq 3$.
3. Hãy viết một bất phương trình cho các điểm nằm hẳn ở phía trên đường thẳng đi qua $(0, 1)$ với hệ số góc 2.
4. Đường biên là nét liền hay nét đứt với $y \geq x - 4$, và với $y < 5x$?
:::
