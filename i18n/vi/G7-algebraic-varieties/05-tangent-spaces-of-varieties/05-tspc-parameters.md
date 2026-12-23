---
title: "Các tham số địa phương và chuỗi lũy thừa"
source: content/G7-algebraic-varieties/05-tangent-spaces-of-varieties/05-tspc-parameters.md
source_hash: "e5cd3268"
translator: agent
reviewed_by: ""
---


## Tọa độ gần một điểm trơn

Tại một điểm trơn một đa tạp phải có số tọa độ bằng số chiều của nó. Trên đường tròn $x^2 + y^2 = 1$ chỉ hàm $x$ là đủ gần $(0, 1)$, vì có thể tìm $y$ từ $x$. Nếu $\operatorname{char} k \ne 2$ thì không đa thức nào theo $x$ cho $y$, nhưng một chuỗi lũy thừa thì cho được.

::: definition def:tspc-parameters (Các tham số địa phương)
Cho $p$ là một điểm trơn của $X$ và $r = \dim_p X$. Các hàm $u_1, \dots, u_r \in \mathfrak{m}_p$ là **các tham số địa phương tại một điểm** $p$ nếu các lớp của chúng lập thành một cơ sở của $\mathfrak{m}_p/\mathfrak{m}_p^2$.
:::

::: lean def:tspc-parameters
:::

Đó là một [[regular-system-of-parameters|hệ tham số chính quy]] của vành $\mathcal{O}_{X,p}$ (A7, @def:rlr-regular-parameters). Theo @thm:tspc-cotangent điều này cũng có nghĩa là các vi phân $d_pu_1, \dots, d_pu_r$ là một cơ sở của $(T_pX)^*$. Vậy với $X \subseteq \mathbb{A}^n$ ta luôn có thể chọn $r$ trong số các hàm $x_i - p_i$. Theo bổ đề Nakayama các tham số địa phương sinh ra iđêan $\mathfrak{m}_p$.

Trên đường tròn, cho $\operatorname{char} k \ne 2$. Tại $p = (0, 1)$ tiếp tuyến là $2v_2 = 0$, vậy $x$ là một tham số địa phương còn $y - 1$ thì không. Thật vậy $(y - 1)(y + 1) = -x^2$ và $y + 1$ là một phần tử khả nghịch trong $\mathcal{O}_{X,p}$, vậy $y - 1 \in \mathfrak{m}_p^2$.

Bây giờ cho $f \in \mathcal{O}_{X,p}$. Hiệu $f - f(p)$ nằm trong $\mathfrak{m}_p$, vậy nó là $\sum_i c_iu_i$ sai khác một phần tử của $\mathfrak{m}_p^2$, với $c_i \in k$. Phần tử đó là một dạng toàn phương theo các $u_i$ với hệ số hằng, sai khác một phần tử của $\mathfrak{m}_p^3$. Ta tiếp tục theo cách này.

::: proposition prop:tspc-power-series (Chuỗi Taylor tại một điểm trơn) {lean="none: Mathlib has no local ring of a variety at a smooth point, so the Taylor series in local parameters has no statement there"}
Cho $u_1, \dots, u_r$ là các tham số địa phương tại điểm trơn $p$ của $X$. Với mỗi $f \in \mathcal{O}_{X,p}$ có đúng một chuỗi lũy thừa hình thức $T(f) \in k[[U_1, \dots, U_r]]$ với
$$ f - T_m(f)(u_1, \dots, u_r) \in \mathfrak{m}_p^{m + 1} \qquad \text{với mọi } m \ge 0 , $$ {#eq:tspc-taylor}
trong đó $T_m(f)$ là tổng các số hạng của $T(f)$ có bậc nhiều nhất là $m$. Ánh xạ $f \mapsto T(f)$ là một đồng cấu đơn ánh của các $k$-đại số.
:::

::: proof
*Tồn tại.* Các tích của $m$ hàm trong số các $u_i$ sinh ra iđêan $\mathfrak{m}_p^m$. Một hệ số $a \in \mathcal{O}_{X,p}$ của một tích như thế có thể được thay bằng $a(p)$, vì $a - a(p) \in \mathfrak{m}_p$. Vậy mỗi phần tử của $\mathfrak{m}_p^m$ là một dạng bậc $m$ theo các $u_i$ với hệ số trong $k$, cộng với một phần tử của $\mathfrak{m}_p^{m + 1}$. Ta bắt đầu với $f(p)$ và thêm một dạng cho mỗi bậc.

*Duy nhất.* Giả sử có hai chuỗi khớp, và hiệu của chúng bắt đầu bằng dạng $G \ne 0$ bậc $m$. Khi đó $G(u_1, \dots, u_r) \in \mathfrak{m}_p^{m + 1}$. Điều này không thể xảy ra trong một vành địa phương chính quy: các đơn thức bậc $m$ theo các $u_i$ là một cơ sở của $\mathfrak{m}_p^m/\mathfrak{m}_p^{m + 1}$ (A7, @thm:rlr-graded).

*Đồng cấu.* Chuỗi $T(f) + T(g)$ khớp với $f + g$, và $T(f)T(g)$ khớp với $fg$. Theo tính duy nhất chúng là $T(f + g)$ và $T(fg)$. Nếu $T(f) = 0$ thì $f \in \mathfrak{m}_p^m$ với mọi $m$. Vậy $f = 0$ theo định lý giao Krull (A7, @thm:acmp-krull-intersection).
:::

::: example ex:tspc-circle-series (Đường tròn dưới dạng một chuỗi)
Với đường tròn tại $(0, 1)$, tham số $u = x$ và $\operatorname{char} k \ne 2$, chuỗi $T(y)$ thỏa mãn $T(y)^2 = 1 - u^2$ và bắt đầu bằng $1$. Ta so sánh các hệ số. Trong đặc số $0$ điều này cho (@fig:tspc-power-series)
$$ T(y) = 1 - \frac{u^2}{2} - \frac{u^4}{8} - \frac{u^6}{16} - \dots . $$
Trong mỗi bước ta chỉ chia cho $2$. Vậy công thức đúng trong mọi đặc số trừ $2$. Trong đặc số $2$ phương trình là $(x + y + 1)^2 = 0$, và “đường tròn” là một đường thẳng.
:::

::: figure fig:tspc-power-series {fig=g7-tspc-power-series width=0.62}
Đường tròn $x^2 + y^2 = 1$ gần $(0, 1)$ và các tổng riêng đầu tiên của chuỗi của $y$ theo tham số $x$. Trên $\mathbb{R}$ và $\mathbb{C}$ chúng hội tụ với $\lvert x \rvert < 1$. Các đồng dư @eq:tspc-taylor không cần giới hạn.
:::

Theo A7, @exr:rlr-completion, vành $k[[U_1, \dots, U_r]]$ là bổ sung đầy đủ của $\mathcal{O}_{X,p}$. Vậy mọi điểm trơn của các đa tạp có số chiều $r$ đều có cùng một vành địa phương sau khi bổ sung đầy đủ.

## Giao hoành

::: definition def:tspc-transversal (Giao hoành)
Cho $X$ và $Y$ là các tập con đóng của những tập con mở của $\mathbb{A}^n$ hoặc của $\mathbb{P}^n$, và $p \in X \cap Y$. Các đa tạp $X$ và $Y$ *cắt nhau hoành* tại $p$ nếu $p$ là một điểm trơn của $X$ và của $Y$, và $T_pX + T_pY$ là toàn bộ không gian tiếp xúc $T_p\mathbb{A}^n$ hoặc $T_p\mathbb{P}^n$. Ta gọi một giao là một **giao hoành của các đa tạp** nếu nó hoành tại mỗi điểm chung.
:::

::: lean def:tspc-transversal
:::

::: proposition prop:tspc-transversal (Các giao hoành là trơn) {lean="none: Mathlib has no dimension of a variety at a point that would bound the tangent space of an intersection from below"}
Cho $X$ và $Y$ cắt nhau hoành tại $p$, với $r = \dim_p X$ và $s = \dim_p Y$. Khi đó $p$ là một điểm trơn của $X \cap Y$, $\dim_p(X \cap Y) = r + s - n$, và $T_p(X \cap Y) = T_pX \cap T_pY$.
:::

::: proof
Câu hỏi có tính địa phương, vậy cho $p \in \mathbb{A}^n$. Vì $X \cap Y$ nằm trong $X$ và trong $Y$, ta có $T_p(X \cap Y) \subseteq T_pX \cap T_pY$. Công thức số chiều của đại số tuyến tính cho $\dim(T_pX \cap T_pY) = r + s - n$. Theo @prop:tspc-one-component chỉ có một thành phần của $X$ đi qua $p$, và nó có số chiều $r$. Điều tương tự đúng với $Y$ và $s$. Ta thay $X$ và $Y$ bằng bao đóng của hai thành phần này, việc này không thay đổi chúng gần $p$. Theo @thm:vdim-intersection mỗi thành phần của $X \cap Y$ đi qua $p$ có số chiều ít nhất là $r + s - n$. Cùng với @eq:tspc-dim-bound,
$$ r + s - n \le \dim_p(X \cap Y) \le \dim T_p(X \cap Y) \le \dim(T_pX \cap T_pY) = r + s - n . $$
Vậy tất cả các con số này bằng nhau.
:::

Chứng minh không cần các phần tử sinh của iđêan $I(X \cap Y)$.

Điều kiện này là đủ chứ không cần. Parabol $y = x^2$ và đường thẳng $y = 0$ gặp nhau tại một điểm, và đó là một đa tạp đại số trơn có số chiều $0 = 1 + 1 - 2$. Nhưng hai tiếp tuyến bằng nhau, vậy chúng không cắt nhau hoành. Trong Chương 7 một điểm như thế được đếm hai lần.

::: check chk:tspc-parameters
1. Với những điểm $p$ nào của đường tròn $x^2 + y^2 = 1$ thì $x - p_1$ là một tham số địa phương, nếu $\operatorname{char} k \ne 2$?
2. Đặt $u = x$ trên đường bậc ba $y = x + y^3$ tại gốc tọa độ. Tìm chuỗi của $y$ đến bậc $5$.
3. Hai mặt trơn trong $\mathbb{A}^3$ cắt nhau hoành tại $p$. Số chiều của giao tại $p$ là bao nhiêu, và không gian tiếp xúc của nó là gì?
:::
