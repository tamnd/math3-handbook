---
title: "Một tháp làm bằng các thanh thẳng"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/01-shlt-opening.md
source_hash: "bf526e9e"
translator: agent
reviewed_by: ""
---

Một số tháp làm mát của các nhà máy điện được làm bằng các thanh thép thẳng. Mặt của tháp cong theo hai hướng, nhưng mỗi thanh vẫn thẳng. @fig:shlt-rods cho thấy hình dạng này, một hyperboloid một tầng. Phương trình của mặt này là:
$$ x^2 + y^2 = z^2 + 1. $$ {#eq:shlt-tower}
Các điểm có $z = 0$ của mặt này tạo thành đường tròn đơn vị, và mặt rộng dần lên phía trên và xuống phía dưới. Trong mục này, ta tìm mọi đường thẳng nằm trên mặt này. Sau đó ta bổ sung mặt này trong không gian xạ ảnh. Ở đó ta tìm được một câu về các điểm và các đường thẳng đúng cho mặt này, và phần còn lại của chương lấy câu đó làm một tiên đề.

## Hai đường thẳng qua mỗi điểm

::: example ex:shlt-tower-lines (Các đường thẳng của tháp)
Giả sử $(a, b, c)$ là một điểm của mặt @eq:shlt-tower, và giả sử $(a + t d_1, b + t d_2, c + t d_3)$ với $t \in \mathbb{R}$ là một đường thẳng đi qua điểm đó. Ta thay điểm này vào phương trình và dùng $a^2 + b^2 = c^2 + 1$. Ta được
$$ t^2 (d_1^2 + d_2^2 - d_3^2) + 2 t (a d_1 + b d_2 - c d_3) = 0. $$
Đường thẳng nằm trên mặt khi và chỉ khi đẳng thức này đúng với mọi $t$, tức là khi và chỉ khi cả hai biểu thức trong ngoặc đều bằng $0$. Nếu $d_3 = 0$, thì biểu thức thứ nhất cho $d_1 = d_2 = 0$, và đây không phải là một phương. Vậy không có đường thẳng nào của mặt nằm ngang, và ta có thể lấy $d_3 = 1$. Khi đó các điều kiện là
$$ d_1^2 + d_2^2 = 1, \qquad a d_1 + b d_2 = c. $$
Trong mặt phẳng với các tọa độ $d_1, d_2$, điều kiện thứ nhất là đường tròn đơn vị, và điều kiện thứ hai là một đường thẳng. Khoảng cách từ gốc tọa độ đến đường thẳng này là $|c| / \sqrt{a^2 + b^2} = |c| / \sqrt{1 + c^2}$, và khoảng cách này nhỏ hơn $1$. Vậy đường thẳng cắt đường tròn tại đúng hai điểm. Mỗi điểm của mặt nằm trên đúng hai đường thẳng của mặt.

Tại $(1, 0, 0)$, các điều kiện là $d_1 = 0$ và $d_2 = \pm 1$. Hai đường thẳng là $(1, t, t)$ và $(1, t, -t)$.
:::

Các đường thẳng có phương $(-\sin \theta, \cos \theta, 1)$ đi qua điểm $(\cos \theta, \sin \theta, 0)$ của đường tròn tạo thành một họ. Các đường thẳng có phương $(\sin \theta, -\cos \theta, 1)$ đi qua cùng các điểm đó tạo thành họ kia. @fig:shlt-rods cho thấy một số đường thẳng của mỗi họ.

## Một điểm và một đường thẳng

Bây giờ lấy đường thẳng $L = \{ (1, t, t) \}$ và điểm $p = (-1, 0, 0)$, điểm này không nằm trên $L$. Ta có thể nối những điểm nào của $L$ với $p$ bằng một đường thẳng của mặt? Theo ví dụ trên, các đường thẳng qua $p$ có $d_1 = 0$ và $d_2 = \pm 1$. Đó là $(-1, t, t)$ và $(-1, -t, t)$. Đường thẳng thứ nhất có phương của $L$, nên đường thẳng này song song với $L$. Đường thẳng thứ hai không cắt $L$, vì tọa độ thứ nhất của đường thẳng thứ hai là $-1$. Vậy không có điểm nào của $L$ được nối với $p$.

Trong không gian xạ ảnh, điều này thay đổi. Ta viết các điểm của $\mathbf{P}^3(\mathbb{R})$ là $(x : y : z : w)$, và viết các điểm có $w \ne 0$ là $(x, y, z)$. Bổ sung của mặt là mặt bậc hai
$$ x^2 + y^2 = z^2 + w^2. $$ {#eq:shlt-tower-projective}
Đường thẳng $L$ trở thành tập các điểm $(1 : t : t : 1)$ cùng với điểm $(0 : 1 : 1 : 0)$ ở vô cực. Đường thẳng song song $(-1 : t : t : 1)$ có cùng điểm ở vô cực. Vậy trong bổ sung, điểm $p$ được nối với đúng một điểm của $L$, và bây giờ hai họ đường thẳng có cùng một cách ứng xử. Để thấy tất cả điều này cùng một lúc, ta đổi tọa độ.

## Lưới

Đặt $u_1 = x - z$, $v_1 = x + z$, $u_2 = w - y$ và $v_2 = w + y$. Khi đó $u_1 v_1 = x^2 - z^2$ và $u_2 v_2 = w^2 - y^2$, nên @eq:shlt-tower-projective là phương trình
$$ u_1 v_1 = u_2 v_2. $$ {#eq:shlt-grid}
Phép đổi tọa độ này khả nghịch nếu $2 \ne 0$ trong trường, vì $x = (u_1 + v_1)/2$, và tương tự cho các tọa độ khác. Mặt bậc hai @eq:shlt-grid có nghĩa trên mỗi trường $F$. Ta viết $\mathbf{P}^1(F)$ để chỉ tập các điểm $(a : b)$ của đường thẳng xạ ảnh.

::: example ex:shlt-grid (Mặt bậc hai là một lưới)
Ánh xạ
$$ \big( (a : b), (c : d) \big) \mapsto (u_1 : v_1 : u_2 : v_2) = (a c : b d : a d : b c) $$
là một song ánh từ $\mathbf{P}^1(F) \times \mathbf{P}^1(F)$ lên tập các điểm của @eq:shlt-grid. Thật vậy, cả hai vế của @eq:shlt-grid đều bằng $abcd$, nên ảnh nằm trên mặt bậc hai. Ngược lại, giả sử $(u_1 : v_1 : u_2 : v_2)$ nằm trên mặt bậc hai. Nếu $u_1 \ne 0$, thì một tạo ảnh có $a c \ne 0$, và ta có thể lấy $a = c = 1$. Khi đó $d = u_2 / u_1$ và $b = v_2 / u_1$, nên tạo ảnh duy nhất là $((u_1 : v_2), (u_1 : u_2))$. Ảnh của tạo ảnh này là $u_1 \cdot (u_1 : u_2 v_2 / u_1 : u_2 : v_2)$, và đây là điểm đã cho, vì $u_2 v_2 / u_1 = v_1$. Nếu $u_1 = 0$, thì một trong các tọa độ $v_1, u_2, v_2$ khác $0$, và cùng phép tính đó với tọa độ này ở vị trí của $u_1$ tìm được tạo ảnh duy nhất.

Với một $(a : b)$ cố định, ảnh của $\{(a : b)\} \times \mathbf{P}^1(F)$ là tập các điểm $(ac : bd : ad : bc)$, và các tọa độ này phụ thuộc tuyến tính vào $(c, d)$. Vậy ảnh đó là một đường thẳng của $\mathbf{P}^3(F)$, và điều tương tự đúng cho $\mathbf{P}^1(F) \times \{(c : d)\}$. Ta gọi các đường thẳng này là các hàng và các cột.

Không có đường thẳng nào khác nằm trên mặt bậc hai. Đặt $B(X, X') = u_1 v_1' + u_1' v_1 - u_2 v_2' - u_2' v_2$, sao cho $Q(X + \lambda X') = Q(X) + \lambda B(X, X') + \lambda^2 Q(X')$ với $Q = u_1 v_1 - u_2 v_2$. Giả sử $X$ và $X'$ là ảnh của $((a : b), (c : d))$ và của $((a' : b'), (c' : d'))$. Một phép tính cho
$$ B(X, X') = (a b' - a' b)(c d' - c' d). $$
Nếu hai điểm nằm trên hai hàng khác nhau và trên hai cột khác nhau, thì $B(X, X') \ne 0$. Khi đó $Q(X + \lambda X') = \lambda B(X, X')$ chỉ bằng $0$ với $\lambda = 0$, nên đường thẳng $XX'$ cắt mặt bậc hai chỉ tại $X$ và $X'$. Một đường thẳng nằm trên mặt bậc hai có $|F| + 1 \ge 3$ điểm, nên hai điểm bất kỳ của đường thẳng đó cùng nằm trên một hàng hoặc cùng nằm trên một cột. Vậy đường thẳng đó là hàng hoặc cột này.
:::

Vậy các điểm của mặt bậc hai tạo thành một lưới, như trên một bàn cờ có $|F| + 1$ hàng và $|F| + 1$ cột. Mỗi điểm nằm trên một hàng và trên một cột. Giả sử $p$ là một điểm và $L$ là một đường thẳng với $p \notin L$. Nếu $L$ là một hàng, thì $L$ cắt cột của $p$ tại một điểm, và không có điểm nào khác của $L$ cùng nằm trên một đường thẳng với $p$. Nếu $L$ là một cột, thì điều tương tự đúng với hàng của $p$. Đây là câu mà ta muốn:

> Một điểm $p$ không nằm trên một đường thẳng $L$ được nối bằng một đường thẳng với đúng một điểm của $L$.

Trên các số thực, điều này giải thích ví dụ về điểm $(-1, 0, 0)$. Hàng của điểm này cắt $L$ ở vô cực.

## Trên một trường hữu hạn

Giả sử $F = \mathbb{F}_q$ với $q$ lẻ. Theo @ex:shlt-grid, mặt bậc hai @eq:shlt-tower-projective có $(q + 1)^2$ điểm và $2(q + 1)$ đường thẳng, và mỗi điểm nằm trên hai đường thẳng. Các điểm có $w = 0$ thỏa $x^2 + y^2 = z^2$, một cônic của mặt phẳng ở vô cực. Trong các tọa độ của lưới, $w = 0$ nghĩa là $u_2 = -v_2$, tức là $a d = -b c$. Với mỗi $(c : d)$, phương trình này có đúng một nghiệm $(a : b) = (c : -d)$. Vậy cônic có $q + 1$ điểm, mỗi cột một điểm. Vậy đúng $q(q + 1)$ điểm của mặt bậc hai có $w \ne 0$, và đó là các điểm của mặt @eq:shlt-tower trên $\mathbb{F}_q$.

::: example ex:shlt-grid-three (Trên ba phần tử)
Trên $\mathbb{F}_3$, mặt bậc hai có $16$ điểm và $8$ đường thẳng, và $12$ điểm trong số đó nằm trên mặt $x^2 + y^2 = z^2 + 1$ trong $\mathbb{F}_3^3$. Một trong các điểm đó là $(1, 1, 1)$, vì $1 + 1 = 1 + 1$. Chương trình của chương này cũng tìm được các số này với $q = 5, 7, 9$. Chương trình kiểm tra rằng mỗi điểm nằm trên hai đường thẳng, và rằng một điểm không nằm trên một đường thẳng được nối với đúng một điểm của đường thẳng đó.
:::

Trên bàn cờ, từ "đúng một" có vẻ là riêng của lưới. Với các mặt bậc hai khác, điều kiện này phải được làm yếu đi. Trên mặt bậc hai $x_1 y_1 + x_2 y_2 + x_3 y_3 = 0$ trong $\mathbf{P}^5(F)$ có các mặt phẳng, và một điểm trong một mặt phẳng như vậy được nối với mọi điểm của mỗi đường thẳng trong mặt phẳng đó. Nhưng dạng yếu đúng cho mọi mặt bậc hai: một điểm không nằm trên một đường thẳng được nối với một điểm của đường thẳng đó hoặc với mọi điểm của đường thẳng đó. Đây là tiên đề của mục tiếp theo.

::: check chk:shlt-opening
1. Tìm hai đường thẳng của mặt @eq:shlt-tower đi qua $(0, 1, 0)$.
2. Mặt bậc hai @eq:shlt-tower-projective trên $\mathbb{F}_5$ có bao nhiêu điểm và bao nhiêu đường thẳng? Bao nhiêu điểm của mặt bậc hai đó có $w \ne 0$?
3. Trong lưới, giả sử $p$ là một điểm nằm trên đường thẳng $L$. Những điểm nào của $L$ được nối với $p$ bằng một đường thẳng?
:::
