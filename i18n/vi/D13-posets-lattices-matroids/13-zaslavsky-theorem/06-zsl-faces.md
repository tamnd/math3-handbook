---
title: "Mặt"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/06-zsl-faces.md
source_hash: "64382b5a"
translator: agent
reviewed_by: ""
---

Ba đường thẳng ở vị trí tổng quát cắt mặt phẳng thành $7$ miền, nhưng hình vẽ còn có nhiều phần hơn: $3$ điểm, và $9$ phần mở của các đường thẳng nằm giữa các điểm đó. Mục này đếm các phần theo từng số chiều.

Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ và $x \in L(\mathcal{A})$ có số chiều $d$. Như với sắp xếp hạn chế trong @def:har-deletion-restriction, chọn $p \in x$ và một cơ sở $w_1, \dots, w_d$ của không gian các hướng của $x$, rồi đặt $\varphi_x(y) = p + y_1 w_1 + \dots + y_d w_d$, một song ánh từ $\mathbb{R}^d$ lên $x$. *Sắp xếp hạn chế vào $x$* là sắp xếp
$$ \mathcal{A}^x = \{ \varphi_x^{-1}(K \cap x) : K \in \mathcal{A}, \ K \cap x \neq \emptyset, \ x \not\subseteq K \} $$
trong $\mathbb{R}^d$. Gọi $\mathcal{A}_x$ là tập các siêu phẳng chứa $x$. Khi đó $x = \bigcap \mathcal{A}_x$: nếu $x = \bigcap \mathcal{B}$, thì $\mathcal{B} \subseteq \mathcal{A}_x$ và $x \subseteq \bigcap \mathcal{A}_x \subseteq \bigcap \mathcal{B}$. Bây giờ cho $K \in \mathcal{A}$ thỏa mãn $K \cap x \neq \emptyset$ và $x \not\subseteq K$. Giả sử $a_K$ nằm trong bao tuyến tính của các vectơ pháp tuyến của các siêu phẳng thuộc $\mathcal{A}_x$. Khi đó $f_K$ sẽ là hằng trên $x$, và $K \cap x \neq \emptyset$ sẽ cho $x \subseteq K$. Vậy thêm $K$ vào $\mathcal{A}_x$ làm hạng tăng $1$, và theo @eq:har-dim, $K \cap x$ có số chiều $d - 1$. Khi đó $\varphi_x^{-1}(K \cap x)$ là một siêu phẳng của $\mathbb{R}^d$. Với $x = \mathbb{R}^n$, ta lại được $\mathcal{A}$, và với $x = H \in \mathcal{A}$, ta được sắp xếp hạn chế $\mathcal{A}''$ tại $H$.

::: definition def:zsl-face (Mặt) {lean="none: Mathlib has `AffineSubspace` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$. Một **mặt của một sắp xếp** $\mathcal{A}$ là một tập $\varphi_x(D)$, trong đó $x \in L(\mathcal{A})$ và $D$ là một miền của $\mathcal{A}^x$. *Số chiều* của nó là $\dim x$. Số mặt có số chiều $k$ được ký hiệu là $f_k(\mathcal{A})$.
:::

Các mặt có số chiều $n$ là các miền. Một cách chọn $p$ và cơ sở khác thay đổi $\varphi_x$ bởi một song ánh afin của $\mathbb{R}^d$. Song ánh này biến đoạn thẳng thành đoạn thẳng, nên nó giữ nguyên các mặt.

Mỗi điểm $z \in \mathbb{R}^n$ nằm trong chính xác một mặt. *Vectơ dấu* $\sigma(z) \in \{+, 0, -\}^{\mathcal{A}}$ của nó bây giờ cũng nhận giá trị $0$. Gọi $x(z)$ là giao của các siêu phẳng chứa $z$, với $x(z) = \mathbb{R}^n$ nếu không có siêu phẳng nào như vậy. Khi đó các siêu phẳng chứa $x(z)$ chính là các siêu phẳng chứa $z$. Nếu $K \cap x = \emptyset$, thì $f_K$ có một dấu duy nhất trên tập lồi $x$. Nếu $K \cap x \neq \emptyset$ và $x \not\subseteq K$, thì $K \cap x$ là một siêu phẳng của $x$. Áp dụng @eq:zsl-same-sign cho $\mathcal{A}^x$, với các phương trình $f_K \circ \varphi_x$. Khi đó các mặt nằm trong $x$ là các tập khác rỗng gồm các điểm $z$ có một vectơ dấu cố định mà các số không của nó nằm chính xác tại các siêu phẳng chứa $x$. Mỗi điểm $z$ nằm trong một tập như vậy với $x = x(z)$ và không với $x$ nào khác. Vậy các mặt là các tập khác rỗng $\{ z : \sigma(z) = \tau \}$ với $\tau \in \{+, 0, -\}^{\mathcal{A}}$ (@fig:zsl-faces).

::: figure fig:zsl-faces {fig=d13-zsl-faces width=0.6}
Các mặt của ba đường thẳng $H_1$, $H_2$, $H_3$ ở vị trí tổng quát, với $f_{H_k}(x) = n_k \cdot x - 0.8$ và các vectơ đơn vị $n_1$, $n_2$, $n_3$ lần lượt hướng lên trên, xuống dưới sang trái và xuống dưới sang phải. Mỗi miền và mỗi điểm mang vectơ dấu $(\operatorname{sign} f_{H_1}, \operatorname{sign} f_{H_2}, \operatorname{sign} f_{H_3})$ của nó. Cả ba dấu đều âm trên tam giác. Mỗi phần mở trong $9$ phần mở của các đường thẳng có một số $0$ và không mang nhãn.
:::

Để đếm các mặt nằm trong $x$, ta cần tập sắp thứ tự của $\mathcal{A}^x$. Như ở trên, mỗi $y \in L(\mathcal{A})$ bằng $\bigcap \mathcal{A}_y$. Vậy một tập khác rỗng $\bigcap_{K \in \mathcal{B}} (K \cap x)$ bằng $\bigcap (\mathcal{B} \cup \mathcal{A}_x)$, một phần tử $y \ge x$ của $L(\mathcal{A})$. Ngược lại, mỗi $y \ge x$ là giao của $x$ với các $K \in \mathcal{A}_y \setminus \mathcal{A}_x$, và mỗi $K$ như vậy cắt $x$ và không chứa $x$. Ánh xạ $\varphi_x$ giữ nguyên quan hệ bao hàm và số chiều. Do đó $L(\mathcal{A}^x)$ đẳng cấu với tập $\{ y \in L(\mathcal{A}) : y \ge x \}$, và phép đẳng cấu giữ nguyên số chiều.

::: theorem thm:zsl-faces (Số mặt) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{R}^n$ và $0 \le k \le n$. Khi đó
$$ f_k(\mathcal{A}) = \sum_{x \in L(\mathcal{A}), \ \dim x = k} \ \sum_{y \ge x} \lvert \mu(x, y) \rvert . $$ {#eq:zsl-faces}
:::

::: proof
Một mặt $\varphi_x(D)$ gồm các điểm $z$ có $x(z) = x$, nên nó xác định $x$. Do đó $f_k$ là tổng của các $R(\mathcal{A}^x)$ trên các $x \in L(\mathcal{A})$ có số chiều $k$. Cố định một $x$ như vậy. Theo phép đẳng cấu ở trên, giá trị $\mu$ của $L(\mathcal{A}^x)$ tại phần tử nhỏ nhất và ảnh của $y$ bằng $\mu(x, y)$, nên @eq:zsl-mu-sum cho $\mathcal{A}^x$ cho $R(\mathcal{A}^x) = \sum_{y \ge x} \lvert \mu(x, y) \rvert$.
:::

Khoảng $[x, y]$ của $L(\mathcal{A})$ là một dàn hình học có hạng $\dim x - \dim y$ (@prop:har-geometric). Vậy theo phần 3 của @thm:mfl-sign, ta có $\lvert \mu(x, y) \rvert = (-1)^{\dim x - \dim y} \mu(x, y)$.

::: corollary cor:zsl-euler (Hệ thức Euler) {lean="none: Mathlib has `IncidenceAlgebra.mu` but no faces of an arrangement; planned for Math3/D13/Ch13Zaslavsky.lean, which is not written yet"}
Với mỗi sắp xếp $\mathcal{A}$ trong $\mathbb{R}^n$, ta có
$$ \sum_{k=0}^{n} (-1)^k f_k(\mathcal{A}) = (-1)^n . $$ {#eq:zsl-euler}
:::

::: proof
Theo @eq:zsl-faces và quy tắc dấu ở trên, ta có
$$ \sum_{k} (-1)^k f_k(\mathcal{A}) = \sum_{x \le y} (-1)^{\dim x} (-1)^{\dim x - \dim y} \mu(x, y) = \sum_{y} (-1)^{\dim y} \sum_{x \le y} \mu(x, y) . $$
Theo @eq:mob-recursion, tổng bên trong bằng $1$ với $y = \hat{0}$ và bằng $0$ với $y \neq \hat{0}$. Phần tử nhỏ nhất $\hat{0} = \mathbb{R}^n$ có số chiều $n$.
:::

Sắp xếp rỗng có một mặt duy nhất là $\mathbb{R}^n$, và tổng bằng $(-1)^n$, như hệ quả khẳng định.

::: example ex:zsl-faces (Ba đường thẳng)
Với ba đường thẳng ở vị trí tổng quát, $L(\mathcal{A})$ gồm $\mathbb{R}^2$, ba đường thẳng và ba điểm. Phía trên một điểm $x$ chỉ có $y = x$, nên $f_0(\mathcal{A}) = 3$. Phía trên một đường thẳng $x$ có $y = x$ và hai điểm, tất cả đều có $\lvert \mu(x, y) \rvert = 1$, nên $f_1(\mathcal{A}) = 3 \cdot 3 = 9$. Cuối cùng $f_2(\mathcal{A}) = R(\mathcal{A}) = 7$, và $3 - 9 + 7 = 1 = (-1)^2$. Hàm `FVector` của `examples/D13/regions` liệt kê các mặt theo các vectơ dấu của chúng và tìm được $(3, 9, 7)$.
:::

Các bài giảng của Stanley phát biểu @thm:zsl-faces thành Theorem 2.6 của chúng, với cùng chứng minh [@stanley2007, Theorem 2.6]. Các bài giảng đó dùng nó cho một chứng minh thứ hai của @thm:zsl-zaslavsky bằng đặc trưng Euler của một không gian tôpô. Ở đây lập luận đi theo chiều ngược lại: @cor:zsl-euler suy ra từ @thm:zsl-zaslavsky.

::: check chk:zsl-faces

1. Tìm $f_0(\mathcal{A})$, $f_1(\mathcal{A})$, $f_2(\mathcal{A})$ cho ba đường thẳng đi qua một điểm, và kiểm tra @eq:zsl-euler.
2. Tìm các mặt của sắp xếp gồm $m$ điểm trên đường thẳng $\mathbb{R}$.
:::
