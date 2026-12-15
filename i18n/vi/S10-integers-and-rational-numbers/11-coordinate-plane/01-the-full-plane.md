---
title: "Toàn bộ mặt phẳng"
source: content/S10-integers-and-rational-numbers/11-coordinate-plane/01-the-full-plane.md
source_hash: "cf5c98e9"
translator: agent
reviewed_by: ""
---

Một trục số cho mỗi số một điểm, và mỗi điểm một số. Như vậy là đủ cho một nhiệt kế hay một con đường, nơi mọi thứ chuyển động theo một hướng rồi quay lại. Một tấm bản đồ, một màn hình hay một bàn cờ vua cần hai hướng. Để tìm một chỗ trên một tờ giấy, ta cần hai số: một số cho “ngang” và một số cho “lên”. Vì vậy ta lấy hai trục số và cho chúng cắt nhau.

::: definition def:quad-plane (Mặt phẳng tọa độ) {lean="none: the school picture of the plane as two crossed number lines; Mathlib models the plane as the product type ℚ × ℚ or ℝ × ℝ of pairs"}
Vẽ một trục số nằm ngang, với các số dương ở bên phải 0. Vẽ một trục số thẳng đứng đi qua điểm 0 của nó, với các số dương ở phía trên 0, và dùng cùng một đơn vị trên cả hai trục. Hai đường thẳng này, cùng với tất cả các điểm của tờ giấy phẳng xung quanh chúng, tạo thành **mặt phẳng tọa độ**. Đường nằm ngang là trục $x$, đường thẳng đứng là trục $y$, và điểm chúng cắt nhau là gốc tọa độ.
:::

Hai trục là các trục số theo nghĩa của Chương 1. Mỗi trục có nửa dương và nửa âm. Trên trục $x$, các số âm ở bên trái gốc tọa độ. Trên trục $y$, các số âm ở phía dưới gốc tọa độ. Ở đây $x$ và $y$ chỉ là tên của hai trục. S11 dùng chữ cái thay cho số.

## Tọa độ của một điểm

Lấy một điểm $A$ của mặt phẳng. Vẽ một đường thẳng đứng đi qua $A$. Nó gặp trục $x$ tại một số, chẳng hạn $a$. Vẽ một đường nằm ngang đi qua $A$. Nó gặp trục $y$ tại một số, chẳng hạn $b$. Ta viết $A(a, b)$, hoặc $A = (a, b)$. Số $a$ là tọa độ thứ nhất của $A$, và $b$ là tọa độ thứ hai. Gốc tọa độ là điểm $(0, 0)$.

@fig:quad-plot cho thấy điểm $A(-2, 3)$. Đường thẳng đứng qua $A$ gặp trục $x$ tại $-2$, và đường nằm ngang qua $A$ gặp trục $y$ tại 3. Tọa độ thứ nhất cho biết điểm nằm cách bao xa theo chiều ngang, về bên phải hay bên trái. Tọa độ thứ hai cho biết điểm nằm cao hay thấp bao nhiêu.

::: figure fig:quad-plot {fig=s10-quad-plot width=0.62}
Điểm $A(-2, 3)$: bắt đầu từ gốc tọa độ, đi 2 đơn vị sang trái, rồi 3 đơn vị lên trên. Điểm $B(3, -1)$: đi 3 đơn vị sang phải, rồi 1 đơn vị xuống dưới.
:::

::: proposition prop:quad-one-pair (Một điểm, một cặp)
Mỗi điểm của mặt phẳng tọa độ có đúng một cặp tọa độ $(a, b)$. Mỗi cặp số hữu tỉ $(a, b)$ cho đúng một điểm.
:::

::: proof
Lấy một điểm $A$. Có đúng một đường thẳng đứng đi qua $A$, và nó gặp trục $x$ tại đúng một điểm. Điểm đó là vị trí của đúng một số $a$ trên trục $x$, vì một trục số cho mỗi điểm một số. Tương tự, đường nằm ngang duy nhất đi qua $A$ cho đúng một số $b$ trên trục $y$. Vậy $A$ có đúng một cặp $(a, b)$. Bây giờ lấy một cặp $(a, b)$. Số $a$ có một vị trí trên trục $x$, và có một đường thẳng đứng đi qua vị trí đó. Số $b$ có một vị trí trên trục $y$, và có một đường nằm ngang đi qua vị trí đó. Một đường thẳng đứng và một đường nằm ngang cắt nhau tại đúng một điểm. Điểm đó là điểm có tọa độ $(a, b)$.
:::

Mệnh đề nói rằng các điểm của mặt phẳng và các cặp số tương ứng một đối một. Vì vậy ta có thể nói về điểm $(-2, 3)$ như thể nó chính là cặp số, và ta có thể tính toán với các cặp số để tìm hiểu về các điểm.

::: example ex:quad-plane (Các điểm và tọa độ của chúng)
1. Gốc tọa độ là $O(0, 0)$.
2. Điểm $C(4, 0)$ nằm trên trục $x$, cách gốc tọa độ 4 đơn vị về bên phải. Mọi điểm trên trục $x$ đều có tọa độ thứ hai bằng 0.
3. Điểm $D(0, -2)$ nằm trên trục $y$, cách gốc tọa độ 2 đơn vị về phía dưới. Mọi điểm trên trục $y$ đều có tọa độ thứ nhất bằng 0.
4. Điểm $E(-1.5, -2.5)$ cách 1.5 đơn vị về bên trái và 2.5 đơn vị xuống dưới. Tọa độ cũng có thể là số thập phân và phân số.
5. Điểm $(\tfrac{1}{2}, -\tfrac{3}{4})$ cách nửa đơn vị về bên phải và ba phần tư đơn vị xuống dưới.
:::

::: example ex:quad-plane-non (Một ví dụ sai)
Mia nói rằng $(2, 3)$ và $(3, 2)$ là cùng một điểm, vì cả hai đều dùng các số 2 và 3. Không phải vậy. Điểm $(2, 3)$ cách 2 đơn vị theo chiều ngang và 3 đơn vị lên trên. Điểm $(3, 2)$ cách 3 đơn vị theo chiều ngang và 2 đơn vị lên trên. Thứ tự của hai số là một phần của cặp. Các cặp $(2, 3)$ và $(3, 2)$ chỉ bằng nhau nếu $2 = 3$ và $3 = 2$, điều này sai.
:::

Hai cặp $(a, b)$ và $(c, d)$ chỉ cùng một điểm chỉ khi $a = c$ và $b = d$. Điều này suy ra từ mệnh đề: một điểm chỉ có một cặp.

## Cách làm: biểu diễn một điểm

::: example ex:quad-method-plot (Biểu diễn một điểm từng bước)
Biểu diễn điểm $A(-2, 3)$.

Bước 1. Bắt đầu từ gốc tọa độ.

Bước 2. Đọc tọa độ thứ nhất, $-2$. Nó là số âm, nên đi 2 đơn vị sang trái dọc theo trục $x$. Bây giờ bạn ở số $-2$ trên trục $x$.

Bước 3. Đọc tọa độ thứ hai, 3. Nó là số dương, nên đi 3 đơn vị lên trên, song song với trục $y$.

Bước 4. Đánh dấu điểm và viết tên của nó: $A(-2, 3)$.

Bước 5. Kiểm tra: vẽ một đường thẳng đứng từ $A$ xuống trục $x$. Nó gặp trục tại $-2$. Vẽ một đường nằm ngang từ $A$ tới trục $y$. Nó gặp trục tại 3.
:::

Để đọc tọa độ của một điểm đã được vẽ, hãy đi theo chiều ngược lại. Từ điểm đó, đi thẳng xuống hoặc lên tới trục $x$ và đọc tọa độ thứ nhất. Rồi đi thẳng ngang tới trục $y$ và đọc tọa độ thứ hai.

::: pitfall pit:quad-order (Ngang trước, rồi mới lên)
Tọa độ thứ nhất luôn là bước đi ngang, dọc theo trục $x$. Tọa độ thứ hai luôn là bước đi lên hoặc xuống. Một cách dễ nhớ: bạn đi dọc hành lang trước rồi mới lên cầu thang. Nếu bạn đi lên trước, $(-2, 3)$ biến thành $(3, -2)$, là một điểm khác.
:::

::: check chk:quad-the-full-plane
1. Cho biết tọa độ của gốc tọa độ, và của điểm nằm cách nó 5 đơn vị về bên trái trên trục $x$.
2. Mô tả cách đi tới điểm $(4, -3)$ từ gốc tọa độ.
3. Những điểm nào sau đây nằm trên trục $y$: $(0, 7)$, $(7, 0)$, $(0, -1)$?
4. $(-1, 4)$ và $(4, -1)$ có phải là cùng một điểm không? Giải thích vì sao.
:::
