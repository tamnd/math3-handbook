---
title: Các định lý Liouville
source: content/N5-complex-analysis/13-elliptic/02-ell-liouville.md
source_hash: "7359ce5f"
translator: agent
reviewed_by: ""
---

Liouville tìm ra các sự kiện tổng quát đầu tiên về hàm eliptic năm 1847. Tất cả đều đến từ hai công cụ của các chương trước: định lý Liouville cho hàm nguyên, và định lý thặng dư trên biên của một hình bình hành cơ bản. Trong suốt mục này, $\Lambda$ là một dàn với cơ sở $(\omega_1, \omega_2)$, và $P_a$ là hình bình hành cơ bản của @def:ell-fundamental-parallelogram.

## Không có cực điểm thì không thay đổi

::: theorem thm:ell-liouville-constant (Định lý Liouville thứ nhất)
Một hàm eliptic không có cực điểm là hằng.
:::

::: proof
Cho $f$ là hàm eliptic không có cực điểm. Khi đó $f$ là hàm nguyên, và nói riêng liên tục trên tập compact $\bar P_0$, nên $|f| \le C$ ở đó. Mọi giá trị của $f$ là một giá trị trên $P_0$, nên $|f| \le C$ trên $\mathbb{C}$. Theo định lý Liouville (@thm:cif-liouville), $f$ là hằng.
:::

::: corollary cor:ell-same-poles (Các phần chính bằng nhau)
Nếu hai hàm eliptic đối với $\Lambda$ có cùng các cực điểm với cùng các phần chính, thì chúng sai khác nhau một hằng số.
:::

::: proof
Hiệu của chúng là hàm eliptic, và tại mỗi cực điểm các phần chính triệt tiêu nhau, nên hiệu chỉ có các kỳ dị khử được (@thm:laur-riemann-removable). Theo @thm:ell-liouville-constant, nó là hằng.
:::

Vậy một hàm eliptic được xác định, sai khác một hằng số cộng, bởi các cực điểm và các phần chính của nó. Các định lý tiếp theo cho biết những cực điểm nào là có thể.

## Tổng các thặng dư bằng không

Cho $f$ là hàm eliptic. Các cực điểm của nó cô lập (@def:laur-meromorphic), nên hình bình hành đóng $\bar P_a$ chỉ chứa hữu hạn cực điểm. Ta có thể chọn $a$ sao cho không có cực điểm nào nằm trên biên của $P_a$. Thật vậy, các cực điểm trong $\bar P_0$ nằm trên hữu hạn đường thẳng song song với $\omega_1$ và hữu hạn đường thẳng song song với $\omega_2$, và một dịch chuyển nhỏ của $a$ đưa biên ra xa tất cả các đường thẳng đó. Khi đó $\partial P_a$ là đường gấp khúc đóng qua $a$, $a + \omega_1$, $a + \omega_1 + \omega_2$, $a + \omega_2$, đi ngược chiều kim đồng hồ khi $\operatorname{Im}(\omega_2 / \omega_1) > 0$. Từ giờ ta giả sử hướng này; nếu không thì đổi chỗ $\omega_1$ và $\omega_2$. @fig:ell-parallelogram-contour cho thấy chu tuyến.

::: figure fig:ell-parallelogram-contour {fig=n5-ell-parallelogram-contour width=0.55}
Biên của $P_a$, đi ngược chiều kim đồng hồ, với ba cực điểm bên trong. Phép tịnh tiến theo $\omega_2$ đưa cạnh dưới thành cạnh trên, mà biên đi theo chiều ngược lại. Phép tịnh tiến theo $\omega_1$ làm điều tương tự cho cạnh trái và cạnh phải.
:::

::: lemma lem:ell-opposite-sides (Các cạnh đối diện triệt tiêu nhau)
Cho $g$ liên tục trên $\partial P_a$ và tuần hoàn đối với $\Lambda$ ở nơi nó xác định gần $\partial P_a$. Khi đó $\int_{\partial P_a} g(z) \, dz = 0$.
:::

::: proof
Như @fig:ell-parallelogram-contour cho thấy, cạnh dưới là $z = a + t \omega_1$, $0 \le t \le 1$, và cạnh trên là cùng đường đó dịch đi $\omega_2$ và đi theo chiều ngược lại. Vậy hai tích phân là $\int_0^1 g(a + t\omega_1) \omega_1 \, dt$ và $-\int_0^1 g(a + \omega_2 + t\omega_1) \omega_1 \, dt$. Chúng triệt tiêu nhau, vì $g(z + \omega_2) = g(z)$. Cạnh trái và cạnh phải triệt tiêu nhau theo cùng cách, với $\omega_1$ thay cho $\omega_2$.
:::

::: theorem thm:ell-residue-sum (Định lý Liouville thứ hai)
Cho $f$ là hàm eliptic, và không có cực điểm nào của $f$ nằm trên $\partial P_a$. Khi đó tổng các thặng dư của $f$ tại các cực điểm của nó trong $P_a$ bằng $0$.
:::

::: proof
Theo định lý thặng dư (@thm:res-residue-theorem), $2\pi i$ nhân với tổng các thặng dư bên trong bằng $\int_{\partial P_a} f(z) \, dz$, và tích phân này bằng $0$ theo @lem:ell-opposite-sides.
:::

::: corollary cor:ell-no-order-one (Không có một cực điểm đơn duy nhất)
Không có hàm eliptic nào có đúng một cực điểm trong $P_a$ mà là cực điểm đơn.
:::

::: proof
Một cực điểm đơn có thặng dư $\ne 0$ (@prop:res-simple-pole), nên tổng các thặng dư sẽ khác $0$.
:::

Tổng trong @thm:ell-residue-sum không phụ thuộc vào $a$. Mỗi cực điểm trong $P_a$ đồng dư với đúng một cực điểm trong $P_b$, và các thặng dư tại các cực điểm đồng dư bằng nhau, vì $f(z + \omega) = f(z)$ cho cùng một chuỗi Laurent quanh $z_0$ và quanh $z_0 + \omega$.

## Cấp

::: definition def:ell-order (Cấp của hàm eliptic)
**Cấp của hàm eliptic** $f$ là số cực điểm của nó trong một hình bình hành cơ bản $P_a$, mỗi cực điểm được đếm theo cấp của nó (@def:laur-order).
:::

Cấp không phụ thuộc vào $a$, theo cùng lập luận như với các thặng dư. Một hằng số có cấp $0$, và theo @thm:ell-liouville-constant đó là loại hàm eliptic duy nhất có cấp $0$. Theo @cor:ell-no-order-one, không có hàm eliptic nào cấp $1$. Vậy một hàm eliptic khác hằng có cấp ít nhất $2$. @sec:ell-weierstrass-p dựng một hàm cấp $2$.

::: theorem thm:ell-zeros-poles (Định lý Liouville thứ ba)
Cho $f$ là một hàm eliptic khác hằng cấp $n$, và $c \in \mathbb{C}$. Khi đó phương trình $f(z) = c$ có đúng $n$ nghiệm trong $P_a$, mỗi nghiệm được đếm theo bội của nó.
:::

::: proof
Hàm $g = f - c$ là hàm eliptic có cùng các cực điểm và cấp như $f$, và nó không phải hàm không. Vậy $g'/g$ là hàm eliptic. Chọn $a$ sao cho không có không điểm hay cực điểm nào của $g$ nằm trên $\partial P_a$; số đếm không phụ thuộc vào $a$, theo lập luận cho các thặng dư. Theo nguyên lý acgumen (@thm:argp-argument-principle),
$$ \frac{1}{2\pi i} \int_{\partial P_a} \frac{g'(z)}{g(z)} \, dz = Z - N , $$
trong đó $Z$ là số không điểm và $N = n$ là số cực điểm trong $P_a$, đếm theo bội. Tích phân bằng $0$ theo @lem:ell-opposite-sides, nên $Z = n$.
:::

Vậy một hàm eliptic cấp $n$ ánh xạ xuyến lên mặt cầu $\mathbb{C} \cup \{ \infty \}$, và nó nhận mỗi giá trị đúng $n$ lần. Với $c = \infty$, đây chính là định nghĩa của cấp.

## Hệ thức Abel

Vị trí của các không điểm và các cực điểm không tự do.

::: theorem thm:ell-abel (Hệ thức Abel)
Cho $f$ là một hàm eliptic khác hằng. Cho $a_1, \dots, a_n$ là các không điểm và $b_1, \dots, b_n$ là các cực điểm của nó trong $P_a$, mỗi điểm được liệt kê số lần bằng bội của nó, và không điểm nào nằm trên $\partial P_a$. Khi đó
$$ a_1 + \dots + a_n - (b_1 + \dots + b_n) \in \Lambda . $$ {#eq:ell-abel}
:::

::: proof
Hàm $z f'(z) / f(z)$ có thặng dư $k z_0$ tại một không điểm hay cực điểm $z_0$ cấp $\pm k$, vì $f'/f$ có thặng dư $\pm k$ ở đó (@prop:argp-log-derivative-residues). Vậy theo định lý thặng dư
$$ \frac{1}{2\pi i} \int_{\partial P_a} z \frac{f'(z)}{f(z)} \, dz = \sum_j a_j - \sum_j b_j . $$
Thừa số $z$ không tuần hoàn, nên các cạnh không còn triệt tiêu nhau. Trên cạnh dưới và cạnh trên, $z$ và $z + \omega_2$ sai khác nhau $\omega_2$, và $f'/f$ nhận cùng các giá trị. Hai tích phân cộng lại thành
$$ -\omega_2 \int_a^{a + \omega_1} \frac{f'(z)}{f(z)} \, dz . $$
Dọc đoạn thẳng từ $a$ đến $a + \omega_1$, tích phân của $f'/f$ là độ thay đổi của một lôgarit liên tục của $f$. Các giá trị $f(a)$ và $f(a + \omega_1)$ bằng nhau, nên độ thay đổi là $2\pi i k$ với một số nguyên $k$. Cạnh trái và cạnh phải cho $2\pi i l \, \omega_1$ với một số nguyên $l$ theo cùng cách. Chia cho $2\pi i$, tổng $\sum a_j - \sum b_j$ bằng $l \omega_1 - k \omega_2 \in \Lambda$.
:::

Điều ngược lại cũng đúng: nếu các điểm $a_j$ và $b_j$ thỏa @eq:ell-abel và không có $a_j$ nào đồng dư với một $b_k$, thì tồn tại một hàm eliptic có đúng các không điểm và cực điểm này. Chứng minh cần hàm $\sigma$ Weierstrass, một hàm nguyên có không điểm đơn tại mỗi điểm dàn, được dựng như trong Chương 11; ta không trình bày nó.

::: example ex:ell-order-two (Cấp hai)
Cho $f$ có cấp $2$ với hai cực điểm đơn $b_1, b_2$ trong $P_a$. Theo @thm:ell-residue-sum, các thặng dư của chúng là $r$ và $-r$. Theo @thm:ell-zeros-poles, với mỗi $c$ phương trình $f = c$ có hai nghiệm $z_1, z_2$, và theo @thm:ell-abel thì $z_1 + z_2 \equiv b_1 + b_2$. Vậy các nghiệm đi theo cặp $z$ và $b_1 + b_2 - z$, và $f(b_1 + b_2 - z) = f(z)$ với mọi $z$.
:::

::: check chk:ell-liouville
Cho $f$ là hàm eliptic cấp $3$. (a) Phương trình $f(z) = 5$ có bao nhiêu nghiệm trong $P_a$? (b) Nếu các cực điểm trong $P_a$ là một cực điểm bội ba tại $b$, bạn có thể nói gì về tổng của ba không điểm? (c) $f$ có thể có một cực điểm kép tại $b_1$ và một cực điểm đơn tại $b_2$, với thặng dư $1$ tại $b_2$ và thặng dư $0$ tại $b_1$ không?
:::
