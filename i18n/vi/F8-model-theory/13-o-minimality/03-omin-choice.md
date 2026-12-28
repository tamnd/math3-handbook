---
title: "Phép chọn"
source: content/F8-model-theory/13-o-minimality/03-omin-choice.md
source_hash: "8a7ad029"
translator: agent
reviewed_by: ""
---

Trong một nhóm có thứ tự, ta có thể chỉ ra một điểm của một tập bằng một quy tắc cố định, chẳng hạn trung điểm của một khoảng. Tính o-cực tiểu cho phép làm điều này đồng thời cho mọi tập định nghĩa được.

Với $Z \subseteq M^{m+n}$ và $x \in M^m$, ta viết $Z_x = \{y \in M^n : (x, y) \in Z\}$ cho *thớ* của $Z$ trên $x$. Các tập $Z_x$ tạo thành một *họ định nghĩa được* nếu $Z$ định nghĩa được.

::: definition def:omin-definable-choice (Phép chọn định nghĩa được)
Cấu trúc $\mathfrak{M}$ có **phép chọn định nghĩa được** nếu với mỗi tập định nghĩa được $Z \subseteq M^{m+n}$, có một hàm định nghĩa được $f$ từ $A = \{x \in M^m : Z_x \neq \emptyset\}$ tới $M^n$ sao cho $f(x) \in Z_x$ với mọi $x \in A$, và $f(x) = f(x')$ khi $Z_x = Z_{x'}$.
:::

Một *mở rộng ngôn ngữ của một nhóm có thứ tự* là một cấu trúc $\mathfrak{M}$ có một phép toán định nghĩa được làm cho $(M, <)$ trở thành một nhóm có thứ tự. Trong trường hợp o-cực tiểu, nhóm này là abel và chia được, theo @thm:omin-groups-fields. Ta viết phép toán của nhóm là phép cộng. Cố định một phần tử $1 > 0$. Trong một trường sắp thứ tự, ta lấy phần tử đơn vị.

::: theorem thm:omin-choice (Phép chọn định nghĩa được)
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của một nhóm có thứ tự. Khi đó $\mathfrak{M}$ có phép chọn định nghĩa được. Hàm $f$ ứng với $Z$ có một định nghĩa chỉ dùng các tham số của $Z$, các tham số của phép toán nhóm và phần tử $1$. Nói riêng, mỗi [[equivalence-relation|quan hệ tương đương]] định nghĩa được trên một tập định nghĩa được $X \subseteq M^n$ có một tập đại diện định nghĩa được.
:::

::: proof
Với mỗi tập định nghĩa được khác rỗng $D \subseteq M$, ta chọn một điểm $e(D) \in D$ như sau.

1. Nếu $D$ có phần tử nhỏ nhất, gọi $e(D)$ là phần tử ấy.
2. Nếu $D$ không có phần tử nhỏ nhất, gọi $a \in M \cup \{-\infty\}$ là cận dưới lớn nhất của $D$, trong đó $a = -\infty$ nếu $D$ không có cận dưới. Theo @lem:omin-germs, có một khoảng $(a, q)$ là tập con của $D$ hoặc không gặp $D$, và khoảng này không thể không gặp $D$. Gọi $b \in M_\infty$ là cận trên nhỏ nhất của tất cả các $q > a$ thỏa mãn $(a, q) \subseteq D$. Khi đó $(a, b) \subseteq D$. Đặt
$$ e(D) = \begin{cases} \frac{a + b}{2} & \text{nếu } a, b \in M , \\ a + 1 & \text{nếu } a \in M \text{ và } b = \infty , \\ b - 1 & \text{nếu } a = -\infty \text{ và } b \in M , \\ 0 & \text{nếu } a = -\infty \text{ và } b = \infty . \end{cases} $$

Điểm $e(D)$ chỉ phụ thuộc vào tập $D$. Với $n = 1$, đặt $f(x) = e(Z_x)$. Các trường hợp và các phần tử $a$, $b$ được mô tả bằng các công thức theo $x$, nên $f$ định nghĩa được, và không có tham số mới nào ngoài $1$ và các tham số của phép toán nhóm.

Với $n > 1$, ta dùng quy nạp. Cho $D \subseteq M^n$ là một tập định nghĩa được khác rỗng. Gọi $D' \subseteq M^{n-1}$ là hình chiếu của $D$ lên $n - 1$ tọa độ đầu, và gọi $c = e(D')$ là điểm mà phép quy nạp cho ta. Tập $D_c = \{y \in M : (c, y) \in D\}$ khác rỗng. Đặt $e(D) = (c, e(D_c))$. Hàm $f(x) = e(Z_x)$ cũng định nghĩa được.

Với một quan hệ tương đương $E$ trên $X$, lấy $Z = \{(x, y) \in X \times X : x E y\}$. Ở đây $Z_x$ là lớp của $x$. Vậy $f(x)$ thuộc lớp của $x$, và $f(x) = f(x')$ khi và chỉ khi $x E x'$. Tập $T = \{x \in X : f(x) = x\}$ định nghĩa được và có đúng một phần tử trong mỗi lớp.
:::

::: example ex:omin-choice-intervals (Các điểm trong mọi khoảng)
Gọi $Z$ là tập tất cả các $(a, b, y) \in \mathbb{R}^3$ thỏa mãn $a < y < b$. Các thớ là các khoảng bị chặn. Không khoảng nào có phần tử nhỏ nhất, nên quy tắc cho ta trung điểm $f(a, b) = \frac{a + b}{2}$. Với họ các tập $\{y : y > a\} \cup \{0\}$ có tham số $a$, quy tắc cho ta $0$ nếu $a \geq 0$, và $a + 1$ nếu $a < 0$.
:::

@fig:omin-choice cho thấy phép chọn cho một họ có cả thớ bị chặn và thớ không bị chặn.

::: figure fig:omin-choice {fig=f8-omin-choice width=0.75}
Một tập định nghĩa được $Z$ trong mặt phẳng, và điểm được tô màu là điểm mà quy tắc chọn trong mỗi thớ $Z_x$. Với $x < 0$, thớ là một khoảng bị chặn và điểm được chọn là trung điểm của khoảng ấy. Với $0 \leq x \leq 2$, thớ có một phần tử nhỏ nhất, và đó là điểm được chọn. Với $x > 2$, thớ là một nửa đường thẳng mở, và điểm được chọn là điểm cách đầu mút một khoảng cách bằng $1$. Hàm này có các bước nhảy tại $0$ và $2$, nhưng vẫn định nghĩa được. Hình vẽ bỏ qua phần còn lại của các nửa đường thẳng.
:::

Giả thiết về nhóm là cần thiết. Trong thứ tự thuần túy $(\mathbb{R}, <)$, không có phép chọn định nghĩa được nào cho các khoảng $(a, b)$. Giả sử $f$ là một phép chọn như vậy, với các tham số $c_1, \dots, c_k$. Lấy $a < b$ sao cho không $c_i$ nào thuộc $(a, b)$, và đặt $y = f(a, b)$. Có một song ánh tăng của $\mathbb{R}$ giữ cố định mọi điểm ở ngoài $(a, b)$ và làm $y$ dịch chuyển. Đây là một tự đẳng cấu giữ cố định các tham số và $a$, $b$. Theo @thm:dfn-automorphism, tự đẳng cấu này đưa điểm $(a, b, y)$ của đồ thị của $f$ vào chính đồ thị ấy, nên $f(a, b)$ có hai giá trị, mâu thuẫn.

::: corollary cor:omin-imaginaries (Khử phần tử ảo)
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của một nhóm có thứ tự. Giả sử ngôn ngữ có một ký hiệu hằng cho một phần tử $1 > 0$ và có một công thức không có tham số cho phép toán nhóm. Khi đó $\mathfrak{M}$ có tính chất [[elimination-of-imaginaries|khử phần tử ảo]].
:::

::: proof
Cho $E$ là một quan hệ tương đương trên $M^n$ định nghĩa được không cần tham số, và cho $a \in M^n$. Chứng minh của định lý trên cho ta một hàm $f \colon M^n \to M^n$, định nghĩa được không cần tham số, sao cho $f(x) = f(x')$ khi và chỉ khi $x E x'$, và sao cho $f(x) E x$. Đặt $d = f(a)$, và gọi $\psi(x, w)$ là công thức nói rằng “$x E w$ và $f(w) = w$”. Vì $f(d) = f(a) = d$, tập $\psi(\mathfrak{M}, d)$ là lớp của $a$. Nếu $\psi(\mathfrak{M}, w)$ là lớp của $a$, thì tập này khác rỗng, nên $w = f(w)$ và $w E a$. Vậy $w = f(a) = d$. Theo @lem:mstr-codes, bộ $d$ là một mã của $a / E$ (@def:mstr-elimination-imaginaries).
:::

## Phép chọn đường cong

Trong $\mathbb{R}^n$, một điểm thuộc bao đóng của một tập $X$ là giới hạn của một dãy trong $X$. Trong một cấu trúc có thứ tự, các dãy có thể trở nên vô dụng, vì có thể xảy ra trường hợp không dãy điểm $\neq a$ nào hội tụ tới $a$. Một hàm định nghĩa được trên một khoảng sẽ thay cho dãy. Với $u \in M$, đặt $\lvert u \rvert = \max(u, -u)$.

::: corollary cor:omin-curve-selection (Phép chọn đường cong)
Cho $\mathfrak{M}$ là một mở rộng ngôn ngữ o-cực tiểu của một nhóm có thứ tự. Cho $X \subseteq M^n$ là một tập định nghĩa được, và cho $a = (a_1, \dots, a_n)$ là một điểm thuộc bao đóng của $X$. Khi đó có một ánh xạ định nghĩa được $\gamma \colon (0, \infty) \to X$ sao cho $\lvert \gamma(t)_i - a_i \rvert < t$ với mọi $t > 0$ và mọi $i$. Vậy $\gamma(t)$ hội tụ tới $a$ khi $t \to 0$.
:::

::: proof
Gọi $Z$ là tập tất cả các $(t, y) \in M^{1 + n}$ thỏa mãn $t > 0$, $y \in X$ và $\lvert y_i - a_i \rvert < t$ với mọi $i$. Với $t > 0$, các điểm $y$ thỏa mãn $\lvert y_i - a_i \rvert < t$ tạo thành một hộp quanh $a$, và hộp này gặp $X$. Vậy $Z_t \neq \emptyset$. Một phép chọn định nghĩa được $\gamma$ cho $Z$ có tính chất cần tìm. Mỗi hộp quanh $a$ chứa một hộp như vậy với một $t > 0$ nào đó, nên $\gamma(t) \to a$.
:::

Nếu $a$ không thuộc $X$, hoặc $a$ thuộc bao đóng của $X \setminus \{a\}$, ta có thể dùng $X \setminus \{a\}$ thay cho $X$ và được $\gamma(t) \neq a$ với mọi $t$. Chứng minh không nói rằng $\gamma$ liên tục. Mục tiếp theo chỉ ra rằng ánh xạ này liên tục trên một khoảng $(0, \varepsilon)$ nào đó (@rem:omin-continuous-curve).

::: check chk:omin-choice

1. Quy tắc trên chọn điểm nào trong tập $\{(x, y) \in \mathbb{R}^2 : x^2 + y^2 < 1\}$?
2. Vì sao quy tắc hỏi về phần tử nhỏ nhất trước? Nêu một tập $D$ mà với tập ấy, phần tử $b$ trong trường hợp thứ hai không tồn tại.
3. Cho $X$ là đồ thị của $1/x$ trên $(0, \infty)$ trong $\mathbb{R}^2$. Có điểm nào thuộc bao đóng của $X$ mà không thuộc $X$ không?
:::
