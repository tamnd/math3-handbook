---
title: "Lời giải"
source: content/F8-model-theory/13-o-minimality/solutions.md
source_hash: "d371c10f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:omin-opening
1. Ta có $x^4 - 5x^2 + 4 = (x^2 - 1)(x^2 - 4)$. Biểu thức này $\leq 0$ khi và chỉ khi $1 \leq x^2 \leq 4$. Tập ấy là $[-2, -1] \cup [1, 2]$, tức là hợp của các điểm $-2, -1, 1, 2$ và các khoảng $(-2, -1)$ và $(1, 2)$.
2. Mọi mảnh trừ miền nằm giữa hai cung. Đó là $12$ mảnh.
3. Không. Dấu của $\sin(1/x)$ thay đổi tại mỗi điểm $1/(k\pi)$ với $k = 1, 2, 3, \dots$. Vậy ở gần $0$, tập ấy và phần bù của nó xen kẽ nhau vô hạn lần. Một hợp hữu hạn của các điểm và các khoảng chỉ thay đổi tại hữu hạn chỗ.
:::

::: answer chk:omin-definition
1. Với $c \in M$, tập $\{c\}$ được định nghĩa bởi $x = c$. Tập này không phải là một hợp của các khoảng, vì mỗi khoảng đều vô hạn.
2. Tập $\{x : f(x) = 0\}$ định nghĩa được, nên nó là một hợp hữu hạn của các điểm và các khoảng. Một không điểm không thuộc khoảng nào gồm toàn không điểm thì là một trong hữu hạn điểm ấy.
3. Không. Phần tử $\sqrt{2}$ là dương trong trường này. Giả sử nó có một căn bậc hai $a + b \sqrt{2}$ với $a$, $b$ hữu tỉ. Khi đó $a^2 + 2b^2 = 0$, nên $a = b = 0$, mâu thuẫn. Vậy trường này không đóng thực (@thm:rcfm-equivalents), và theo @thm:omin-groups-fields, nó không o-cực tiểu.
:::

::: answer chk:omin-choice
1. Hình chiếu xuống tọa độ thứ nhất là $(-1, 1)$. Tập này không có phần tử nhỏ nhất, nên quy tắc lấy trung điểm $0$. Thớ trên $0$ là $(-1, 1)$, và trung điểm lại là $0$. Điểm được chọn là $(0, 0)$.
2. Nếu $D$ có phần tử nhỏ nhất $a$, có thể xảy ra việc không khoảng $(a, q)$ nào là tập con của $D$. Một ví dụ là $D = \{0\} \cup (1, 2)$ với $a = 0$. Khi đó không có $q > a$ nào thỏa mãn $(a, q) \subseteq D$, và $b$ không xác định.
3. Không. Tập $X$ được cho bởi $xy = 1$ và $x \geq 0$, vì $xy = 1$ loại trừ $x = 0$. Cả hai điều kiện đều xác định các tập đóng, nên $X$ đóng. Đường cong tới gần đường thẳng $x = 0$, nhưng ở đó tọa độ thứ hai của nó tiến tới $\infty$.
:::

::: answer chk:omin-monotonicity
1. Các chỗ cắt là $-1$, $0$ và $1$. Hàm giảm trên $(-\infty, -1)$, tăng trên $(-1, 0)$, giảm trên $(0, 1)$ và tăng trên $(1, \infty)$.
2. Ở phần đầu: với $y \neq x$, tính đơn ánh loại trừ $f(y) = f(x)$, nên chỉ có bốn trường hợp. Trong Trường hợp 3, tính đơn ánh được dùng lại, để có $f(d) \neq f(x)$ và $f(\beta(x)) \neq f(x)$.
3. Theo @cor:omin-limits, giới hạn $s$ tồn tại trong $M_\infty$. Nếu $s > 1$, thì $f(x) > 1$ với mọi $x$ gần $0$, và điều này sai. Nếu $s < 0$, thì $f(x) < 0$ ở gần $0$, và điều này cũng sai. Vậy $0 \leq s \leq 1$, và $s \in M$.
:::

::: answer chk:omin-cells
1. Tam giác này là dải $(0, 1 - x)$ trên khoảng $(0, 1)$, tức là tập tất cả các $(x, y)$ thỏa mãn $0 < x < 1$ và $0 < y < 1 - x$.
2. Có $5$ ô. Điểm $a$ phải là một ô của $M^1$, và trên điểm ấy, $(a, b)$ phải là một ô. Vậy các cột trên $(-\infty, a)$, $\{a\}$ và $(a, \infty)$ có $1$, $3$ và $1$ ô.
3. Bổ đề này cho một cận của $\lvert Y_x \rvert$, nên chỉ có hữu hạn tập $E_k$. Không có cận ấy thì có thể có vô hạn tập $E_k$ khác rỗng, và ta sẽ được vô hạn ô.
:::

::: answer chk:omin-consequences
1. Hai: hình tròn mở và tập $x^2 + y^2 > 1$.
2. Ta có $y^4 - 2y^2 = (y^2 - 1)^2 - 1$. Vậy $Z_c$ rỗng với $c < -1$, và có $2$ điểm với $c = -1$, $4$ điểm với $-1 < c < 0$, $3$ điểm với $c = 0$ và $2$ điểm với $c > 0$. Số lớn nhất là $4$, và các số $0, 2, 3, 4$ xuất hiện.
3. Chứng minh viết ra một câu với các biến $z_1, \dots, z_{2K}$. Một câu có một số biến cố định, nên một số $K$ phải đủ cho mọi $a$ cùng một lúc.
:::

::: answer chk:omin-dimension
1. Tập $X$ gồm điểm $(0, 0)$ và bốn nửa đường thẳng mở. Vậy $\dim X = 1$ và $E(X) = 1 - 4 = -3$.
2. Cả hai tập đều có số chiều $1$ và đặc trưng Euler $0$, nên không số nào trong hai số này loại trừ điều đó. Có một song ánh định nghĩa được (@exr:omin-circle-bijection).
3. Tập $X$ là hợp rời nhau của $X \setminus \{a\}$ và $\{a\}$, và $E(\{a\}) = 1$. Vậy phần 2 của @thm:omin-euler cho ta $E(X) = E(X \setminus \{a\}) + 1$. Mặt phẳng có $E = 1$, nên khi bỏ đi hai điểm, nó có $-1$.
:::

::: answer chk:omin-exponential
1. Trong $\mathbb{R}_{\mathrm{an}}$, hàm này định nghĩa được. Hàm bằng $\sin(100u)$ với $u \in [-1, 1]$ và bằng $0$ ở các chỗ khác là một hàm giải tích hạn chế, và ta đặt $x = 100u$. Trong trường sắp thứ tự $\mathbb{R}$, hàm này không định nghĩa được. Giả sử nó định nghĩa được. Như trong chứng minh của @prop:rcfm-growth, đồ thị của nó là tập con của hợp các tập không điểm của hữu hạn đa thức khác không. Vậy có một đa thức $P \neq 0$ thỏa mãn $P(x, \sin x) = 0$ với vô hạn $x \in [0, 100]$. Hàm này của $x$ giải tích trên $\mathbb{R}$, nên nó bằng $0$ ở mọi nơi. Nếu $y$ là một ước của $P$, ta chia $P$ cho $y$: phương trình vẫn đúng ở những nơi mà $\sin x \neq 0$, và do tính liên tục, nó đúng ở mọi nơi. Vậy ta có thể giả sử $y$ không phải là ước của $P$. Tại $x = k\pi$, ta được $P(k\pi, 0) = 0$ với mọi số nguyên $k$. Do đó đa thức $P(x, 0)$ bằng $0$, và $y$ là một ước của $P$, mâu thuẫn.
2. Đó là các điểm $(n, 2^n)$ với $n \in \mathbb{Z}$. Độ cao là $\max(\lvert n \rvert, 2^{\lvert n \rvert}) = 2^{\lvert n \rvert}$. Độ cao này không quá $T$ khi và chỉ khi $\lvert n \rvert \leq \log_2 T$. Vậy có $2 \lfloor \log_2 T \rfloor + 1$ điểm như vậy, ít hơn mỗi lũy thừa $T^{\varepsilon}$ khi $T$ đủ lớn.
3. Số chiều VC bằng $2$. Hai điểm bị phá vỡ hoàn toàn: bốn tập con được cắt ra bởi các khoảng không chứa điểm nào, chứa một điểm hoặc chứa cả hai điểm. Theo @prop:omin-vc-dimension với $k = 1$, không tập nào gồm ba điểm bị phá vỡ hoàn toàn.
:::

::: answer chk:omin-computing
1. Ở đây $P = xy - 1$, $\ell = x$ và $\rho = 1$, còn nhân tử $c_1$ là $1$. Vậy $s = x$, và chỗ cắt duy nhất là $0$. Chỗ cắt này đến từ hệ số cao nhất $\ell$: ở đó nghiệm $1/x$ đi ra vô hạn. Các cột có $3$, $1$ và $3$ ô, tổng cộng là $7$.
2. Với $p_1 = x(y - 1)$, ta có $c_1 = x$ và $P = y - 1$, với $\ell = \rho = 1$. Nếu không có $c_1$ thì sẽ không có chỗ cắt nào. Nhưng $p_1$ bằng $0$ trên cả đường thẳng $x = 0$, và trên dải $y > 1$, đa thức này có dấu khác nhau với $x < 0$ và với $x > 0$.
3. Chương trình chạy thuật toán cho $p_1, \dots, p_m$. Trên mỗi ô, mỗi $p_i$ có một dấu duy nhất, nên với mỗi tập trong hai tập, ô ấy là tập con của tập đó hoặc không gặp tập đó. Hai tập rời nhau khi và chỉ khi không ô nào thỏa mãn cả hai điều kiện.
:::

## Bài tập

::: solution exr:omin-square
Trên các điểm $0$ và $1$ của trục thứ nhất, thớ của hình vuông là $[0, 1]$, và ở ngoài $[0, 1]$ thì thớ rỗng. Vậy $0$ và $1$ phải là các chỗ cắt. Trong mỗi cột trên $\{0\}$, $(0, 1)$ và $\{1\}$, lấy các đồ thị của các hằng $0$ và $1$. Các cột có $1, 5, 5, 5, 1$ ô, tổng cộng là $17$. Không thể có ít ô hơn, vì tập $[0, 1]$ trong một thớ cần hai đầu mút của nó làm các điểm của phép phân tích.

Trong hình vuông có ba ô của mỗi cột trong ba cột ở giữa, nên có $9$ ô: $4$ điểm, $4$ cạnh không có đầu mút và hình vuông mở. Vậy $E([0, 1]^2) = 4 - 4 + 1 = 1$.
:::

::: solution exr:omin-which
Cấu trúc $(\mathbb{Q}, <)$ là o-cực tiểu, theo @ex:omin-examples. Cấu trúc $(\mathbb{Z}, <)$ thì không, vì thứ tự của nó không trù mật, còn định nghĩa đòi hỏi một thứ tự trù mật. Cấu trúc $(\mathbb{R}, <, \mathbb{Q})$ cũng không: tập định nghĩa được $\mathbb{Q}$ là vô hạn và không chứa khoảng nào, trái với @lem:omin-germs.
:::

::: solution exr:omin-segment
Tập $S$ gồm điểm $(0, 0)$ và đồ thị của $x \mapsto x$ trên $(0, 1)$. Vậy $\dim S = 1$ và $E(S) = 1 - 1 = 0$. Tập $S \cup \{(1, 1)\}$ có thêm một điểm, nên đặc trưng Euler của nó là $1$. Theo phần 4 của @thm:omin-euler, không có song ánh định nghĩa được nào.
:::

::: solution exr:omin-two-cuts
Đặt $f(x) = 0$ với $x \leq 0$, $f(x) = x$ với $0 < x < 1$ và $f(x) = 1$ với $x \geq 1$. Hàm này liên tục. Đồ thị của nó được định nghĩa bởi ba trường hợp này với các tham số $0$ và $1$ và thứ tự. Với các chỗ cắt $0$ và $1$, hàm lần lượt là hằng, tăng ngặt và hằng. Cả hai chỗ cắt đều cần thiết, vì không có khoảng nào quanh $0$ hoặc quanh $1$ mà trên đó $f$ là hằng hoặc đơn điệu ngặt.
:::

::: solution exr:omin-subgroup
1. Cho $H$ là một nhóm con định nghĩa được có một phần tử $h \neq 0$. Nhóm con này chứa mọi $nh$ với $n \in \mathbb{Z}$, nên nó vô hạn, và theo @lem:omin-germs, nó chứa một khoảng $(u, v)$. Ta có thể lấy $u, v \in \mathbb{R}$. Đặt $\varepsilon = v - u$. Nếu $\lvert z \rvert < \varepsilon$, thì $z$ là hiệu của hai phần tử của $(u, v)$, nên $z \in H$. Với $r \in \mathbb{R}$, có một số nguyên $n \geq 1$ thỏa mãn $\lvert r / n \rvert < \varepsilon$. Vậy $r / n \in H$, và $r = n \cdot (r / n) \in H$.
2. Đặt $H = \{x \in \mathbb{R} : f(x) = f(1) x\}$. Tập này định nghĩa được, vì $f$ và phép nhân định nghĩa được. Nó là một nhóm con, vì cả hai vế đều cộng tính theo $x$. Nó chứa $1$. Theo phần 1, nó là $\mathbb{R}$.
:::

::: solution exr:omin-circle-bijection
Với $0 \leq t < \frac{1}{2}$, đặt $x = 1 - 4t$ và $h(t) = (x, \sqrt{1 - x^2})$. Với $\frac{1}{2} \leq t < 1$, đặt $x = 4t - 3$ và $h(t) = (x, -\sqrt{1 - x^2})$. Trong trường hợp thứ nhất, $x$ chạy một lần qua $(-1, 1]$, và ta được nửa trên của đường tròn, có $(1, 0)$ và không có $(-1, 0)$. Trong trường hợp thứ hai, $x$ chạy một lần qua $[-1, 1)$, và ta được nửa dưới, có $(-1, 0)$ và không có $(1, 0)$. Vậy $h$ là một song ánh tới đường tròn. Song ánh này định nghĩa được trong trường sắp thứ tự.

Song ánh $h$ liên tục. Tại $t = \frac{1}{2}$, cả hai công thức đều có giới hạn $(-1, 0)$. Ánh xạ ngược không liên tục tại $(1, 0)$: khi $t \to 1$, điểm $h(t)$ hội tụ tới $(1, 0) = h(0)$, nhưng $t$ không hội tụ tới $0$. Cũng không song ánh nào khác vừa liên tục vừa có ánh xạ ngược liên tục. Khi bỏ đi điểm $\frac{1}{2}$, tập $[0, 1)$ không liên thông, còn đường tròn bỏ đi một điểm thì liên thông.
:::

::: solution exr:omin-inverse
1. Đồ thị của $f^{-1}$ là $\{(y, x) : (x, y) \in \Gamma(f)\}$, nên nó định nghĩa được. Cho $f(x) < f(x')$. Khi đó $x < x'$, vì $x \geq x'$ sẽ cho ta $f(x) \geq f(x')$. Vậy $f^{-1}$ tăng ngặt.
2. Đặt $Y = f((a, b))$. Nếu $Y$ là một khoảng, thì $f$ là một song ánh giữa hai khoảng và bảo toàn thứ tự theo cả hai chiều. Song ánh này biến các khoảng trong $(a, b)$ thành đúng các khoảng trong $Y$. Vậy $f$ liên tục.

Bây giờ cho $f$ liên tục. Theo @prop:omin-supremum và @lem:omin-connected, tập $Y$ là liên thông định nghĩa được. Nếu $u < d < v$ với $u, v \in Y$ và $d \notin Y$, thì $\{y \in Y : y < d\}$ và $\{y \in Y : y > d\}$ sẽ chia $Y$ thành hai tập định nghĩa được, mở và khác rỗng. Vậy $Y$ chứa mọi điểm nằm giữa hai điểm của nó. Tập $Y$ không có phần tử lớn nhất, vì với $x \in (a, b)$, có $x' \in (x, b)$ và $f(x') > f(x)$. Tương tự, $Y$ không có phần tử nhỏ nhất. Gọi $u$ là cận dưới lớn nhất của $Y$, hoặc $-\infty$, và gọi $v$ là cận trên nhỏ nhất của $Y$, hoặc $\infty$. Khi đó $Y = (u, v)$.
:::

::: solution exr:omin-isolated
Gọi $A_0$ là tập các điểm cô lập của $A$. Tập này định nghĩa được: $a \in A_0$ có nghĩa là $a \in A$ và có $u < a < v$ sao cho không $y \in A$ nào với $y \neq a$ thỏa mãn $u < y < v$. Giả sử $A_0$ vô hạn. Theo @lem:omin-germs, tập này chứa một khoảng $J$. Cho $a \in J$, và cho $K$ là một khoảng thỏa mãn $K \cap A = \{a\}$. Khi đó $K \cap J$ là một khoảng quanh $a$. Khoảng này vô hạn, vì thứ tự là trù mật, và nó là tập con của $K \cap A$. Đây là một mâu thuẫn.
:::

::: solution exr:omin-closure
Một điểm $x \in M^n$ thuộc bao đóng của $X$ khi và chỉ khi mỗi hộp quanh $x$ gặp $X$. Ta có thể dùng các hộp có đầu mút trong $M$, vì mỗi hộp quanh $x$ chứa một hộp như vậy quanh $x$. Vậy bao đóng được định nghĩa bởi điều kiện sau: với mọi $a_1, b_1, \dots, a_n, b_n$ thỏa mãn $a_i < x_i < b_i$ với mỗi $i$, có $y \in X$ thỏa mãn $a_i < y_i < b_i$ với mỗi $i$. Đây là một công thức.

Nói chung, bao đóng của một ô không phải là một ô. Bao đóng của ô $(0, 1)$ trong $\mathbb{R}$ là $[0, 1]$, còn các ô trong $\mathbb{R}$ là các điểm và các khoảng.
:::

::: solution exr:omin-boundary
1. Biên $F$ định nghĩa được, nhờ một công thức giống như công thức của @exr:omin-closure. Giả sử $\dim F = 2$. Theo @thm:omin-dimension, tập $F$ chứa một hộp $B$. Hộp này là hợp của $B \cap X$ và $B \setminus X$, nên theo @lem:omin-boxes, một trong hai tập ấy chứa một hộp $B_1$. Cho $x \in B_1$. Hộp $B_1$ quanh $x$ không gặp $M^2 \setminus X$ hoặc không gặp $X$. Vậy $x \notin F$, mâu thuẫn.
2. Tập $\mathbb{R}^2 \setminus \{(0, 0)\}$ là mở. Biên của nó là $\{(0, 0)\}$, và tập này có số chiều $0$.
:::

::: solution exr:omin-two-lines
Một đường thẳng không thẳng đứng có phương trình $y = ax + b$, và một đường thẳng đứng có phương trình $x = c$.

*Hai đường thẳng không thẳng đứng và cắt nhau.* Khi đó $P = (y - ax - b)(y - a'x - b')$ sai khác một thừa số hằng, và $\rho$ chỉ bằng $0$ tại tọa độ thứ nhất của điểm chung. Các cột có $5$, $3$ và $5$ ô, tổng cộng là $13$.

*Hai đường thẳng song song và không thẳng đứng.* Ở đây $\rho$ là một hằng số $\neq 0$. Không có chỗ cắt nào, và cột duy nhất có $5$ ô.

*Đúng một trong hai đường thẳng là thẳng đứng.* Đường thẳng đứng cho ta nhân tử $c_1 = x - c$ của $s$ và không cho nhân tử nào của $P$. Chỗ cắt là $c$, và các cột có $3$, $3$ và $3$ ô, tổng cộng là $9$.

*Hai đường thẳng đứng.* Khi đó $P = 1$, và có hai chỗ cắt. Mỗi cột trong $5$ cột có một ô, tổng cộng là $5$.
:::

::: solution exr:omin-rational-plane
Chia mặt phẳng bằng các đường thẳng $x = 0$, $y = 0$ và $y = x$. Với $x < 0$, ta được năm mảnh $y < x$, $y = x$, $x < y < 0$, $y = 0$ và $y > 0$. Với $x = 0$, ta được $y < 0$, $y = 0$ và $y > 0$. Với $x > 0$, ta được $y < 0$, $y = 0$, $0 < y < x$, $y = x$ và $y > x$. Đó là $5 + 3 + 5 = 13$ mảnh. Mỗi mảnh định nghĩa được với tham số $0$, nên mỗi hợp trong số $2^{13} = 8192$ hợp của chúng cũng định nghĩa được. Các cách chọn mảnh khác nhau cho ta các hợp khác nhau, vì các mảnh rời nhau và khác rỗng.

Cho $(x, y)$ và $(x', y')$ thuộc cùng một mảnh. Khi đó các số $0, x, y$ có cùng thứ tự với $0, x', y'$, với cùng các đẳng thức. Vậy ánh xạ $0 \mapsto 0$, $x \mapsto x'$, $y \mapsto y'$ bảo toàn thứ tự. Mở rộng ánh xạ này thành một song ánh tăng $\mathbb{Q} \to \mathbb{Q}$: tuyến tính với hệ số hữu tỉ giữa hai điểm kề nhau, và là một phép tịnh tiến ở bên trái điểm nhỏ nhất và ở bên phải điểm lớn nhất. Đây là một tự đẳng cấu của $(\mathbb{Q}, <)$ giữ cố định $0$ và biến $(x, y)$ thành $(x', y')$. Theo @thm:dfn-automorphism, một tập định nghĩa được với tham số $0$ chứa cả hai điểm hoặc không chứa điểm nào. Vậy tập ấy là một hợp của các mảnh.
:::

::: solution exr:omin-sine-integers
Số $\pi$ là không điểm dương nhỏ nhất của hàm sin. Vậy $\{\pi\}$ được định nghĩa bởi “$x > 0$, $\sin x = 0$, và $\sin y \neq 0$ với mọi $y$ thỏa mãn $0 < y < x$”. Các không điểm của hàm sin là các số $n \pi$ với $n \in \mathbb{Z}$. Do đó $\mathbb{Z} = \{x : \sin(\pi x) = 0\}$ định nghĩa được. Một số thực $x$ là hữu tỉ khi và chỉ khi có $m, n \in \mathbb{Z}$ thỏa mãn $n \neq 0$ và $nx = m$. Vậy $\mathbb{Q}$ định nghĩa được.
:::

::: solution exr:omin-same-numbers
*Các khoảng.* Mọi khoảng của $M$ đều có một song ánh định nghĩa được với $(0, 1)$. Với $a, b \in M$, ánh xạ $x \mapsto \frac{x - a}{b - a}$ biến $(a, b)$ thành $(0, 1)$. Ánh xạ $x \mapsto \frac{x - a}{1 + x - a}$ biến $(a, \infty)$ thành $(0, 1)$, với ánh xạ ngược $u \mapsto a + \frac{u}{1 - u}$. Ánh xạ $x \mapsto -x$ đưa $(-\infty, b)$ về trường hợp này. Ánh xạ $x \mapsto \frac{x}{1 + \lvert x \rvert}$ biến $M$ thành $(-1, 1)$.

*Dạng chuẩn.* Phân tích $X$ thành các ô. Vì $\dim X = 1$, có $p$ điểm và $q \geq 1$ ô có số chiều $1$, và $E(X) = p - q$. Theo @lem:omin-open-cell, với một ô $C$ có số chiều $1$, ánh xạ $p_C$ là một song ánh từ $C$ lên một khoảng. Vậy $X$ là hợp rời nhau của $p$ điểm và $q$ tập định nghĩa được, mỗi tập có một song ánh định nghĩa được với $(0, 1)$. Gọi $p'$ và $q'$ là các số như vậy của $Y$.

*Cùng các số.* Khoảng $(0, 1)$ là hợp rời nhau của $(0, \frac{1}{2})$, $\{\frac{1}{2}\}$ và $(\frac{1}{2}, 1)$. Vậy ta có thể thay một tập có số chiều $1$ trong $X$ bằng hai tập như vậy và một điểm. Việc này làm $p$ và $q$ tăng thêm $1$. Ta làm như vậy trong $X$ hoặc trong $Y$ cho đến khi $q = q'$. Vì $p - q = E(X) = E(Y) = p' - q'$, bây giờ ta cũng có $p = p'$.

*Song ánh.* Biến $p$ điểm của $X$ thành $p$ điểm của $Y$ theo một thứ tự tùy ý, và biến mỗi phần trong $q$ phần còn lại của $X$ thành một phần của $Y$ qua trung gian $(0, 1)$. Đồ thị của toàn bộ ánh xạ là một hợp hữu hạn của các tập định nghĩa được. Vậy ánh xạ này là một song ánh định nghĩa được.
:::

::: solution exr:omin-real-power
1. Hàm logarit định nghĩa được trong $\mathbb{R}_{\mathrm{exp}}$, là hàm ngược của $\exp$. Vậy $g(x) = \exp(\sqrt{2} \, \log x)$ định nghĩa được. Mỗi tập định nghĩa được trong cấu trúc với $+$, $\cdot$, $<$ và $g$ đều định nghĩa được trong $\mathbb{R}_{\mathrm{exp}}$. Theo @thm:omin-wilkie, cấu trúc ấy là o-cực tiểu.
2. Giả sử $g$ định nghĩa được trong trường sắp thứ tự. Theo chứng minh của @prop:rcfm-growth, mỗi điểm của đồ thị của $g$ là một không điểm của một trong hữu hạn đa thức khác không. Tích $P = \sum_{i, j} a_{ij} x^i y^j$ của chúng khác $0$, và $P(x, g(x)) = 0$ với mọi $x > 0$. Vậy $\sum_{i, j} a_{ij} x^{i + j \sqrt{2}} = 0$ với mọi $x > 0$. Các số mũ $i + j \sqrt{2}$ ứng với các cặp $(i, j)$ khác nhau là khác nhau, vì $\sqrt{2}$ là số vô tỉ. Gọi $e = i_0 + j_0 \sqrt{2}$ là số mũ lớn nhất có $a_{i_0 j_0} \neq 0$. Chia cho $x^e$ và cho $x \to \infty$. Mọi hạng tử khác tiến tới $0$, và ta được $a_{i_0 j_0} = 0$, mâu thuẫn.
3. Cấu trúc này là một mở rộng ngôn ngữ o-cực tiểu của trường sắp thứ tự $\mathbb{R}$. Vậy theo định lý, mỗi hàm định nghĩa được của nó bị chặn bởi một lũy thừa khi $x$ đủ lớn, hoặc $\exp$ định nghĩa được trong nó. Hàm $g$ không quyết định được điều này, vì $g(x) \leq x^2$ với $x \geq 1$. Trong cả hai trường hợp, một hàm như vậy đều có thể định nghĩa được. Ta sẽ cần một phát biểu về mọi hàm định nghĩa được từ $g$.
:::

::: solution exr:omin-circle-group
1. Với $x, y \in G$, phần tử $x \oplus y$ là phần tử duy nhất của $G$ sai khác $x + y$ một số nguyên. Vậy $(x \oplus y) \oplus z$ và $x \oplus (y \oplus z)$ đều sai khác $x + y + z$ một số nguyên, nên chúng bằng nhau. Phần tử đơn vị là $0$. Phần tử nghịch đảo của $x \neq 0$ là $1 - x$. Hai trường hợp của định nghĩa là các công thức theo $+$, $<$ và tham số $1$.
2. Với $t > 0$ nhỏ, ta có $(\frac{1}{2} - t) \oplus \frac{1}{2} = 1 - t$. Giá trị này không hội tụ tới $\frac{1}{2} \oplus \frac{1}{2} = 0$ khi $t \to 0$.
3. Giả sử $*$ là một phép toán nhóm liên tục trên $G$. Với $c \in G$, ánh xạ $x \mapsto c * x$ liên tục, và ánh xạ ngược $x \mapsto c^{-1} * x$ của nó cũng liên tục. Chọn $c = \frac{1}{2} * 0^{-1}$, trong đó $0^{-1}$ là phần tử nghịch đảo của phần tử $0$ đối với $*$. Khi đó ánh xạ này biến $0$ thành $\frac{1}{2}$. Vậy nó là một phép đồng phôi từ $G \setminus \{0\} = (0, 1)$ tới $G \setminus \{\frac{1}{2}\}$. Tập thứ nhất liên thông, còn tập thứ hai thì không, mâu thuẫn.
4. Đặt $h(t) = (\cos 2\pi t, \sin 2\pi t)$. Đây là một song ánh từ $[0, 1)$ tới đường tròn. Vì $h$ có chu kỳ $1$, điểm $h(x \oplus y)$ là điểm ứng với góc $2\pi x + 2\pi y$. Theo các công thức cộng, phép toán trên đường tròn biến $(u, v)$ và $(u', v')$ thành $(uu' - vv', uv' + vu')$. Phép toán này liên tục.
:::

::: solution exr:omin-patterns
*Phần 1.* Theo @cor:omin-uniform, có $k$ sao cho mỗi $Z_x$ là hợp của nhiều nhất $k$ điểm và khoảng. Nếu một điểm hoặc một khoảng chứa $p_i < p_j$, thì nó cũng chứa mọi $p_l$ ở giữa. Vậy giao của nó với $F$ là một khối hoặc là tập rỗng.

*Phần 2.* Cho $F' \subseteq F$. Các khối tối đại của $F'$ là cách dùng ít khối nhất để có hợp là $F'$, vì mỗi khối trong $F'$ là tập con của một khối tối đại. Có $n + 1$ khe: trước $p_1$, giữa các phần tử kề nhau, và sau $p_n$. Mỗi khối tối đại bắt đầu ở một khe và kết thúc ở một khe khác. Giữa hai khối tối đại có một phần tử của $F \setminus F'$, nên $j$ khối dùng $2j$ khe khác nhau. Ngược lại, cho trước $2j$ khe. Lấy các phần tử nằm giữa khe thứ nhất và khe thứ hai, giữa khe thứ ba và khe thứ tư, và cứ thế tiếp tục. Ta được một tập có $j$ khối tối đại. Vậy có $\binom{n+1}{2j}$ tập.

*Phần 3.* Mỗi mẫu hình có nhiều nhất $k$ khối tối đại. Vậy số mẫu hình không vượt quá
$$ \sum_{j=0}^{k} \binom{n+1}{2j} \leq \sum_{j=0}^{k} \frac{(n+1)^{2j}}{(2j)!} \leq (n+1)^{2k} \sum_{j=0}^{k} \frac{1}{(2j)!} \leq 2 (n+1)^{2k} . $$
Bước cuối dùng $(2j)! \geq 2^j$, nên tổng không vượt quá $1 + \frac{1}{2} + \frac{1}{4} + \dots = 2$.

*Phần 4.* Cho $\varepsilon_1, \dots, \varepsilon_n \in \{0, 1\}$ và đặt $a = \pi (1 + \sum_i \varepsilon_i 10^i)$. Với $x = 10^{-j}$, ta có
$$ \frac{ax}{\pi} = \sum_{i > j} \varepsilon_i 10^{i - j} + \varepsilon_j + r , \qquad r = 10^{-j} + \sum_{i < j} \varepsilon_i 10^{i - j} . $$
Tổng thứ nhất là một số nguyên chẵn. Số $r$ thỏa mãn $0 < r \leq 10^{-1} + \dots + 10^{-j} < 1$. Vậy $\sin(ax) = \sin(\pi (\varepsilon_j + r))$ dương nếu $\varepsilon_j = 0$ và âm nếu $\varepsilon_j = 1$. Do đó $S_a$ chứa $10^{-j}$ khi và chỉ khi $\varepsilon_j = 0$. Tất cả $2^n$ cách chọn các $\varepsilon_i$ cho ta các mẫu hình khác nhau.

*Phần 5.* Với mỗi $k$, ta có $2^n > 2 (n+1)^{2k}$ khi $n$ đủ lớn. Vậy theo phần 3 và phần 4, mọi cấu trúc trên $\mathbb{R}$ mà trong đó họ các tập $S_a$ định nghĩa được đều không o-cực tiểu. Một ví dụ là trường $\mathbb{R}$ cùng với hàm sin.
:::

::: solution exr:omin-two-circles
Hàm `circle(a)` của tệp kiểm thử cho ta đa thức $(x - a)^2 + y^2 - 1$. Kiểm thử `TestTwoCircles` có các số sau đây cho các cột:

```go file=examples/F8/cad/omin_cad_test.go region=circles
for d, want := range map[int64][]int{
    1: {1, 3, 5, 7, 9, 5, 9, 7, 5, 3, 1},
    2: {1, 3, 5, 3, 5, 3, 1},
    3: {1, 3, 5, 3, 1, 1, 1, 3, 5, 3, 1},
} {
    got := Counts(Decompose([]Poly2{circle(0), circle(d)}))
    if !slices.Equal(got, want) {
        t.Errorf("d = %d: %v, want %v", d, got, want)
    }
}
```

Kiểm thử này đạt. Các tổng là $55$ ô với $d = 1$, $21$ ô với $d = 2$ và $27$ ô với $d = 3$.

Tính bằng tay: với $P = (y^2 + x^2 - 1)(y^2 + (x - d)^2 - 1)$, các nghiệm theo $y$ có bình phương là $1 - x^2$ và $1 - (x - d)^2$. Hai nghiệm gặp nhau nếu một trong hai bình phương này bằng $0$, tại $\pm 1$ và $d \pm 1$, hoặc nếu hai bình phương này bằng nhau, tại $\frac{d}{2}$. Đó là các chỗ cắt.

*Cho $0 < d < 2$.* Các chỗ cắt là $-1 < d - 1 < \frac{d}{2} < 1 < d + 1$. Tại $\frac{d}{2}$, hai đường tròn cắt nhau ở hai điểm. Các cột có $1, 3, 5, 7, 9, 5, 9, 7, 5, 3, 1$ ô, tổng cộng là $55$, giống như với $d = 1$.

*Cho $d = 2$.* Các số $d - 1$, $\frac{d}{2}$ và $1$ bằng nhau, và hai đường tròn tiếp xúc nhau tại $(1, 0)$. Các cột có $1, 3, 5, 3, 5, 3, 1$ ô, tổng cộng là $21$.

*Cho $d > 2$.* Các chỗ cắt là $-1 < 1 < \frac{d}{2} < d - 1 < d + 1$. Tại $\frac{d}{2}$, các nghiệm gặp nhau không phải là nghiệm thực, nên không nghiệm thực nào thay đổi ở đó. Các cột có $1, 3, 5, 3, 1, 1, 1, 3, 5, 3, 1$ ô, tổng cộng là $27$. Nếu bỏ chỗ cắt $\frac{d}{2}$, có một phép phân tích với $25$ ô.
:::
