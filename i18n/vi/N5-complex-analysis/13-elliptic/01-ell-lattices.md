---
title: Dàn và chu kỳ
source: content/N5-complex-analysis/13-elliptic/01-ell-lattices.md
source_hash: "66c14edd"
translator: agent
reviewed_by: ""
---

Một hàm $f$ trên $\mathbb{C}$ có chu kỳ $\omega$ nếu $f(z + \omega) = f(z)$ với mọi $z$. Hàm mũ có chu kỳ $2\pi i$, và mọi chu kỳ của nó là các bội $2\pi i n$. Mục này mô tả các tập chu kỳ mà một hàm có thể có khi các chu kỳ chỉ theo hai hướng, và mặt mà trên đó một hàm như vậy sống.

## Dàn

::: definition def:ell-lattice (Dàn)
Cho $\omega_1, \omega_2 \in \mathbb{C}$ độc lập tuyến tính trên $\mathbb{R}$, tức là $\omega_1 \ne 0$ và $\omega_2 / \omega_1 \notin \mathbb{R}$. **Dàn** sinh bởi $\omega_1$ và $\omega_2$ là tập
$$ \Lambda = \mathbb{Z} \omega_1 + \mathbb{Z} \omega_2 = \{ m \omega_1 + n \omega_2 : m, n \in \mathbb{Z} \} . $$ {#eq:ell-lattice}
Cặp $(\omega_1, \omega_2)$ là một cơ sở của $\Lambda$.
:::

Một dàn là một nhóm con của nhóm cộng $\mathbb{C}$. Điều kiện về $\omega_2 / \omega_1$ loại bỏ các tập như $\mathbb{Z} + \mathbb{Z} \sqrt2$, mà các điểm nằm trên đường thẳng thực và đến gần $0$ tùy ý. Các điểm của một dàn giữ khoảng cách với nhau, và bổ đề tiếp theo làm điều này trở nên chính xác. Ta viết
$$ A = |\operatorname{Im}(\bar\omega_1 \omega_2)| , \qquad h = \frac{A}{\max(|\omega_1|, |\omega_2|)} . $$ {#eq:ell-height}
Số $A$ là diện tích của hình bình hành có các cạnh $\omega_1$ và $\omega_2$, và $A > 0$ nhờ tính độc lập.

::: lemma lem:ell-lattice-bound (Các điểm dàn cách xa nhau)
Với mọi số nguyên $m, n$,
$$ |m \omega_1 + n \omega_2| \ge h \max(|m|, |n|) . $$ {#eq:ell-lattice-bound}
Nói riêng, một tập bị chặn chỉ chứa hữu hạn điểm của $\Lambda$, và $|\omega| \ge h$ với $\omega \in \Lambda \setminus \{ 0 \}$.
:::

::: proof
Khoảng cách từ $m \omega_1 + n \omega_2$ tới đường thẳng $\mathbb{R} \omega_1$ là chiều cao của một hình bình hành có đáy $|\omega_1|$ và diện tích $|n| A$, nên nó bằng $|n| A / |\omega_1|$. Tương tự, khoảng cách tới đường thẳng $\mathbb{R} \omega_2$ là $|m| A / |\omega_2|$. Môđun của một điểm ít nhất bằng khoảng cách từ nó tới bất kỳ đường thẳng nào qua $0$, nên $|m \omega_1 + n \omega_2| \ge \max(|n| A / |\omega_1|, |m| A / |\omega_2|) \ge h \max(|m|, |n|)$. Một đĩa bán kính $R$ chỉ có thể chứa $m \omega_1 + n \omega_2$ nếu $\max(|m|, |n|) \le R / h$, và điều này chỉ cho phép hữu hạn cặp.
:::

Các cơ sở khác nhau có thể sinh ra cùng một dàn. Cặp $(\omega_1 + \omega_2, \omega_2)$ sinh ra cùng dàn với $(\omega_1, \omega_2)$, nhưng $(2\omega_1, \omega_2)$ sinh ra một dàn nhỏ hơn. @sec:ell-modular mô tả mọi cơ sở của một dàn.

Dàn là các tập chu kỳ duy nhất theo hai hướng. Cho $f$ là một hàm phân hình khác hằng trên $\mathbb{C}$. Các chu kỳ của nó tạo thành một nhóm con của $\mathbb{C}$, và nhóm con này rời rạc. Nếu các chu kỳ $\omega_k \ne 0$ dần tới $0$, thì $f(z_0 + \omega_k) = f(z_0)$ tại một điểm $z_0$ mà $f$ chỉnh hình, và $f$ sẽ là hằng theo định lý đồng nhất (@thm:cif-identity). Một nhóm con rời rạc của $\mathbb{C}$ là $\{ 0 \}$, một nhóm $\mathbb{Z} \omega$, hoặc một dàn. @exr:ell-period-group yêu cầu chứng minh điều này.

## Hàm eliptic

::: definition def:ell-elliptic-function (Hàm eliptic)
Cho $\Lambda$ là một dàn. Một **hàm eliptic** đối với $\Lambda$ là một hàm phân hình $f$ trên $\mathbb{C}$ với $f(z + \omega) = f(z)$ với mọi $z \in \mathbb{C}$ và mọi $\omega \in \Lambda$.
:::

Chỉ cần kiểm tra hai chu kỳ $\omega_1$ và $\omega_2$ của một cơ sở, vì mọi điểm dàn là tổng của các chu kỳ này và các số đối của chúng. Tổng, tích và thương của các hàm eliptic đối với $\Lambda$ là hàm eliptic đối với $\Lambda$, miễn là mẫu số không phải hàm không. Vậy các hàm eliptic đối với $\Lambda$ tạo thành một trường, chứa các hằng số. Đạo hàm của một hàm eliptic là hàm eliptic: lấy đạo hàm $f(z + \omega) = f(z)$. Tên gọi hàm eliptic cũng được dùng cho [hàm tuần hoàn kép]{.idx} theo cùng nghĩa.

Một phép đổi tỉ lệ chuyển các hàm eliptic từ một dàn sang một dàn khác. Nếu $f$ là hàm eliptic đối với $\Lambda$ và $c \ne 0$, thì $g(z) = f(z / c)$ là hàm eliptic đối với dàn $c \Lambda$, vì $g(z + c \omega) = f(z/c + \omega) = g(z)$.

Cho tới giờ ta chưa biết một hàm eliptic khác hằng nào. @sec:ell-liouville chứng tỏ rằng một hàm như vậy cần có cực điểm, và @sec:ell-weierstrass-p dựng một hàm có cực điểm kép tại mỗi điểm dàn.

## Hình bình hành cơ bản

::: definition def:ell-fundamental-parallelogram (Hình bình hành cơ bản)
Cho $(\omega_1, \omega_2)$ là một cơ sở của $\Lambda$ và $a \in \mathbb{C}$. **Hình bình hành cơ bản** với đỉnh $a$ là
$$ P_a = \{ a + s \omega_1 + t \omega_2 : 0 \le s < 1 , \ 0 \le t < 1 \} . $$ {#eq:ell-parallelogram}
:::

@fig:ell-opening cho thấy $P_0$ của một dàn có cơ sở xiên. Mỗi điểm $z$ của mặt phẳng viết được thành $z = a + s \omega_1 + t \omega_2$ với $s, t$ thực, vì $\omega_1$ và $\omega_2$ tạo thành một cơ sở của $\mathbb{C}$ trên $\mathbb{R}$. Với $m = \lfloor s \rfloor$ và $n = \lfloor t \rfloor$, điểm $z - m \omega_1 - n \omega_2$ nằm trong $P_a$. Nó là điểm duy nhất của $P_a$ sai khác $z$ một điểm dàn, vì hai điểm của $P_a$ sai khác nhau $s \omega_1 + t \omega_2$ với $|s|, |t| < 1$. Vậy các ảnh tịnh tiến $P_a + \omega$, $\omega \in \Lambda$, phủ mặt phẳng mà không chồng lên nhau.

Vậy một hàm eliptic được xác định bởi các giá trị của nó trên một hình bình hành cơ bản. Các giá trị của nó trên bao đóng $\bar P_a$ chính là các giá trị trên $P_a$, vì một điểm trên biên của $\bar P_a$ không thuộc $P_a$ thì sai khác một điểm của $P_a$ một chu kỳ.

## Xuyến

Hai điểm $z, w \in \mathbb{C}$ đồng dư modulo $\Lambda$, viết là $z \equiv w$, nếu $z - w \in \Lambda$. Đây là một quan hệ tương đương, vì $\Lambda$ là một nhóm.

::: definition def:ell-torus (Xuyến phức)
**Xuyến phức** của dàn $\Lambda$ là tập $\mathbb{C} / \Lambda$ các lớp đồng dư $[z] = z + \Lambda$. Ta trang bị cho nó mêtric $d([z], [w]) = \min_{\omega \in \Lambda} |z - w - \omega|$.
:::

Giá trị nhỏ nhất tồn tại, vì theo @lem:ell-lattice-bound chỉ có hữu hạn $\omega$ đến gần $z - w$. Mỗi lớp gặp $P_a$ tại đúng một điểm, nên xuyến là hình bình hành đóng $\bar P_a$ với các cạnh đối diện được đồng nhất. Cạnh dưới được dán vào cạnh trên bằng phép tịnh tiến theo $\omega_2$, và cạnh trái được dán vào cạnh phải bằng phép tịnh tiến theo $\omega_1$. @fig:ell-torus cho thấy phép dán và mặt mà nó tạo ra.

::: figure fig:ell-torus {fig=n5-ell-torus width=1}
Trái: một hình bình hành cơ bản mà các cạnh có cùng mũi tên được đồng nhất. Phải: mặt mà phép dán tạo ra. Cạnh dưới trở thành đường tròn ngoài, cạnh trái trở thành một đường tròn nhỏ quanh ống, và bốn đỉnh trở thành một điểm.
:::

Phép chiếu $z \mapsto [z]$ liên tục, và nó ánh xạ tập compact $\bar P_a$ lên xuyến, nên xuyến compact. Một hàm eliptic $f$ đối với $\Lambda$ xác định một hàm $[z] \mapsto f(z)$ trên xuyến, với giá trị trong $\mathbb{C} \cup \{ \infty \}$. Gần mỗi điểm, phép chiếu là một song ánh từ một đĩa nhỏ lên một lân cận trong xuyến. Qua các đĩa này, xuyến trở thành một mặt Riemann, và các hàm eliptic đối với $\Lambda$ là các hàm phân hình trên nó. Ta không cần ngôn ngữ này. Ta cần hệ quả của nó: một hàm eliptic hoạt động như một hàm trên một tập compact.

Số học của xuyến đến từ $\mathbb{C}$. Tổng $[z] + [w] = [z + w]$ không phụ thuộc vào cách chọn các điểm trong các lớp, nên $\mathbb{C} / \Lambda$ là một nhóm abel. @sec:ell-curves tìm lại luật nhóm này trên một đường cong bậc ba.

::: check chk:ell-lattices
(a) $\mathbb{Z} (1 + i) + \mathbb{Z} (1 - i)$ có bằng dàn $\mathbb{Z} + \mathbb{Z} i$ không? (b) Tìm diện tích $A$ và số $h$ của @eq:ell-height cho cơ sở $\omega_1 = 2$, $\omega_2 = 1 + 3i$. (c) Điểm nào của $P_0$ đối với cơ sở $1, i$ đồng dư với $\frac52 - \frac{7}{3} i$?
:::
