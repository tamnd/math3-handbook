---
title: "Định lý KKT"
source: content/C4-optimization/03-optimality-kkt/04-kkt-theorem.md
source_hash: "cc818bd8"
translator: agent
reviewed_by: ""
---

Bây giờ tập chấp nhận được được cho bởi các hàm, như trong @eq:kkt-problem, và điều kiện của @thm:kkt-variational cần được viết theo gradient của chúng. Công cụ là bổ đề Farkas của Chương 1. Trong suốt mục này, $f$, $g_i$ và $h_j$ thuộc lớp $C^1$ trên $\mathbb{R}^n$, và $S$ là tập chấp nhận được.

## Ràng buộc tích cực và nón tuyến tính hóa

::: definition def:kkt-active (Ràng buộc tích cực)
Cho $x \in S$. Ràng buộc $g_i(x) \le 0$ là một **ràng buộc tích cực** tại $x$ nếu $g_i(x) = 0$, và **tập tích cực** là $\mathcal{A}(x) = \{ i : g_i(x) = 0 \}$. *Nón tuyến tính hóa* tại $x$ là
$$ \mathcal{F}(x) = \{ d : \langle \nabla g_i(x), d \rangle \le 0 \text{ với } i \in \mathcal{A}(x) , \ \langle \nabla h_j(x), d \rangle = 0 \text{ với mọi } j \} . $$
:::

::: lean def:kkt-active
:::

Một ràng buộc không tích cực có $g_i(x) < 0$, và theo tính liên tục nó vẫn đúng gần $x$, nên nó không ảnh hưởng đến hình dạng địa phương của $S$. Nón tuyến tính hóa thay mỗi ràng buộc tích cực bằng nửa không gian tiếp xúc của nó. Đây là một nón đa diện, và khác với $T_S(x)$, nó được tính chỉ từ các gradient. Tại góc $(2, 1)$ của bài toán mở đầu, cả hai ràng buộc đều tích cực, và $\mathcal{F}(2, 1) = \{ d : 4d_1 + 2d_2 \le 0 , \ d_2 \le 0 \}$, là nón của @fig:kkt-tangent-cone.

::: proposition prop:kkt-tangent-linearized (Hướng tiếp tuyến là hướng tuyến tính hóa) {lean="none: đẳng thức dưới LICQ cần định lý hàm ẩn ở một dạng mà Mathlib không cho trực tiếp"}
Cho $x \in S$. Khi đó $T_S(x) \subseteq \mathcal{F}(x)$. Nếu các gradient $\nabla g_i(x)$ với $i \in \mathcal{A}(x)$ và $\nabla h_j(x)$ với mọi $j$ độc lập tuyến tính, thì $T_S(x) = \mathcal{F}(x)$.
:::

::: proof
Cho $d \in T_S(x)$, với $x_k = x + t_k d_k \in S$ và $d_k \to d$. Với $i \in \mathcal{A}(x)$,
$$ 0 \ge g_i(x_k) = g_i(x) + t_k \langle \nabla g_i(x), d_k \rangle + o(t_k) = t_k \langle \nabla g_i(x), d_k \rangle + o(t_k) . $$
Chia cho $t_k$ và cho $k \to \infty$ để được $\langle \nabla g_i(x), d \rangle \le 0$. Cùng lập luận với $h_j(x_k) = 0$ cho $\langle \nabla h_j(x), d \rangle = 0$. Vậy $d \in \mathcal{F}(x)$. Khẳng định thứ hai là @exr:kkt-licq-proof. Với $d \in \mathcal{F}(x)$ cho trước, bài tập đó dựng các đường cong trong $S$ với các vận tốc $d + \varepsilon u$ theo @lem:lag-tangent-curves, rồi cho $\varepsilon \to 0$.
:::

Bao hàm thức có thể là thực sự. Lấy các ràng buộc $-y \le 0$ và $y - x^3 \le 0$, sao cho $S$ là miền $0 \le y \le x^3$ của @fig:kkt-cusp, và lấy điểm $(0, 0)$. Cả hai ràng buộc đều tích cực, với các gradient $(0, -1)$ và $(0, 1)$. Vậy $\mathcal{F}(0, 0)$ là toàn bộ trục $x$. Nhưng $S$ nằm trong nửa mặt phẳng $x \ge 0$, và $T_S(0, 0)$ chỉ là tia $\{ (s, 0) : s \ge 0 \}$. Phép tuyến tính hóa đã làm mất điểm lùi.

::: figure fig:kkt-cusp {fig=c4-kkt-cusp width=0.7}
Tập chấp nhận được $0 \le y \le x^3$, được tô màu, với điểm lùi tại gốc tọa độ. Các gradient $(0, -1)$ và $(0, 1)$ của hai ràng buộc tích cực hướng xuống và hướng lên, nên mọi tổ hợp của chúng nằm trên trục $y$. Vectơ $-\nabla f = (-1, 0)$ của hàm mục tiêu $f(x, y) = x$ hướng sang trái, nằm ngoài bao tuyến tính của chúng.
:::

## Điều kiện chính quy của ràng buộc

Một **điều kiện chính quy của ràng buộc** là một điều kiện trên các ràng buộc tại một điểm, làm cho phép tuyến tính hóa đủ trung thực để các nhân tử tồn tại. Nó không liên quan đến $f$. Hai điều kiện được dùng nhiều nhất như sau.

::: definition def:kkt-licq (LICQ)
**Điều kiện chính quy độc lập tuyến tính**, hay **LICQ**, đúng tại $x \in S$ nếu các gradient $\nabla g_i(x)$ với $i \in \mathcal{A}(x)$ và $\nabla h_j(x)$ với $j = 1, \dots, p$ độc lập tuyến tính.
:::

::: lean def:kkt-licq
:::

::: definition def:kkt-mfcq (MFCQ)
**Điều kiện chính quy Mangasarian-Fromovitz**, hay **MFCQ**, đúng tại $x \in S$ nếu các gradient $\nabla h_j(x)$ độc lập tuyến tính và có một $d$ với
$$ \langle \nabla g_i(x), d \rangle < 0 \text{ với } i \in \mathcal{A}(x) , \qquad \langle \nabla h_j(x), d \rangle = 0 \text{ với mọi } j . $$
:::

::: lean def:kkt-mfcq
:::

Hướng $d$ của MFCQ hướng thực sự vào bên trong mỗi bất đẳng thức tích cực và dọc theo các phương trình. Khi chỉ có bất đẳng thức, theo định lý Gordan (@cor:cvxs-gordan), MFCQ đòi hỏi các gradient tích cực không có tổ hợp $\sum \lambda_i \nabla g_i(x) = 0$ nào với $\lambda \ge 0$ và $\lambda \ne 0$. Tại điểm lùi, $(0, -1) + (0, 1) = 0$, nên cả hai điều kiện đều không thỏa. Tại góc $(2, 1)$ của bài toán mở đầu, các gradient $(4, 2)$ và $(0, 1)$ độc lập, nên LICQ đúng.

## Định lý

::: theorem thm:kkt-licq (Định lý Karush, Kuhn và Tucker) {lean="none: Mathlib chỉ có nhân tử Lagrange cho ràng buộc đẳng thức, không có kết quả về dấu cho ràng buộc bất đẳng thức"}
Cho $x^*$ là một điểm cực tiểu địa phương của @eq:kkt-problem tại đó LICQ đúng. Khi đó có duy nhất $\lambda \in \mathbb{R}^m$ và $\nu \in \mathbb{R}^p$ với
$$ \begin{aligned} & \nabla f(x^*) + \textstyle\sum_{i=1}^m \lambda_i \nabla g_i(x^*) + \sum_{j=1}^p \nu_j \nabla h_j(x^*) = 0 , \\ & g_i(x^*) \le 0 , \quad h_j(x^*) = 0 , \quad \lambda_i \ge 0 , \quad \lambda_i \, g_i(x^*) = 0 \quad \text{với mọi } i, j . \end{aligned} $$ {#eq:kkt-conditions}
:::

::: proof
Chứng minh có bốn bước.

1. *Không có hướng tiếp tuyến nào đi xuống dốc.* Theo phần 1 của @thm:kkt-variational, $\langle \nabla f(x^*), d \rangle \ge 0$ với mọi $d \in T_S(x^*)$.
2. *Các hướng tiếp tuyến là các hướng tuyến tính hóa.* Theo LICQ và @prop:kkt-tangent-linearized, $T_S(x^*) = \mathcal{F}(x^*)$. Vậy không có $d$ nào thỏa $\langle \nabla g_i(x^*), d \rangle \le 0$ với $i \in \mathcal{A}(x^*)$, $\langle \nabla h_j(x^*), d \rangle = 0$ với mọi $j$, và $\langle \nabla f(x^*), d \rangle < 0$.
3. *Bổ đề Farkas.* Cho $A$ là ma trận với các cột $-\nabla g_i(x^*)$ với $i \in \mathcal{A}(x^*)$, $-\nabla h_j(x^*)$ và $\nabla h_j(x^*)$ với mọi $j$, và cho $b = \nabla f(x^*)$. Hệ $A^{\mathsf T} d \ge 0$, $b^{\mathsf T} d < 0$ là hệ của bước 2, hệ này vô nghiệm. Theo @thm:cvxs-farkas, hệ còn lại có nghiệm: có các số $\lambda_i \ge 0$ với $i \in \mathcal{A}(x^*)$ và $\alpha_j, \beta_j \ge 0$ với
$$ \nabla f(x^*) = - \textstyle\sum_{i \in \mathcal{A}(x^*)} \lambda_i \nabla g_i(x^*) - \sum_j (\alpha_j - \beta_j) \nabla h_j(x^*) . $$
4. *Các ràng buộc không tích cực.* Đặt $\nu_j = \alpha_j - \beta_j$ và $\lambda_i = 0$ với $i \notin \mathcal{A}(x^*)$. Khi đó dòng đầu của @eq:kkt-conditions đúng. Tính chấp nhận được đúng vì $x^* \in S$, và $\lambda_i g_i(x^*) = 0$ vì $g_i(x^*) = 0$ hoặc $\lambda_i = 0$. Nếu hai cách chọn $(\lambda, \nu)$ đều thỏa, hiệu của chúng cho một tổ hợp bằng không của các gradient trong LICQ, nên hiệu đó bằng không.
:::

::: definition def:kkt-point (Điểm KKT)
Các điều kiện @eq:kkt-conditions là các [[karush-kuhn-tucker-conditions|điều kiện KKT]], và một điểm $x^*$ mà có $(\lambda, \nu)$ nào đó thỏa mãn chúng là một **điểm KKT**. Các số $\lambda_i$ và $\nu_j$ là các nhân tử của nó. Điều kiện cuối, $\lambda_i g_i(x^*) = 0$, là **điều kiện bù**: với mỗi $i$, hoặc ràng buộc là tích cực, hoặc nhân tử của nó bằng không.
:::

::: lean def:kkt-point
:::

Với hàm Lagrange
$$ \mathcal{L}(x, \lambda, \nu) = f(x) + \sum_{i=1}^m \lambda_i g_i(x) + \sum_{j=1}^p \nu_j h_j(x) , $$ {#eq:kkt-lagrange-function}
dòng đầu của @eq:kkt-conditions nói rằng $\nabla_x \mathcal{L}(x^*, \lambda, \nu) = 0$. Khi chỉ có ràng buộc đẳng thức, đây là định lý Lagrange của N2 (@thm:lagrange-several-constraints), với dấu của các nhân tử được đổi. Các phần mới là dấu $\lambda_i \ge 0$ và điều kiện bù. Định lý giữ lời hứa của N2, Mục 9.5 (@rem:lag-kkt), và nó chỉ cần LICQ tại $x^*$.

Dấu có một hình ảnh. Khi chỉ có bất đẳng thức, điều kiện nói rằng $-\nabla f(x^*) = \sum_{i \in \mathcal{A}} \lambda_i \nabla g_i(x^*)$ với $\lambda_i \ge 0$. Vậy $-\nabla f(x^*)$ nằm trong nón sinh bởi các pháp tuyến hướng ra ngoài của các ràng buộc tích cực, như trong @fig:kkt-gradient-cone. Nón này là nón pháp tuyến của tập tuyến tính hóa. Nếu $-\nabla f(x^*)$ nằm ngoài nón, bổ đề Farkas sẽ cho một hướng trong $\mathcal{F}(x^*)$ đi xuống dốc. Dưới một điều kiện chính quy, một hướng như vậy là tiếp tuyến của $S$.

::: figure fig:kkt-gradient-cone {fig=c4-kkt-gradient-cone width=0.7}
Góc $(2, 1)$ của miền mở đầu. Các gradient $(4, 2)$ và $(0, 1)$ của hai ràng buộc tích cực sinh ra nón được tô màu, và $-\nabla f = (1, 2)$ nằm bên trong nón, bằng $\frac14 (4, 2) + \frac32 (0, 1)$.
:::

Các nhân tử cũng đo giá cả. Nới ràng buộc $g_i(x) \le 0$ thành $g_i(x) \le \varepsilon$. Nếu điểm cực tiểu thay đổi khả vi theo $\varepsilon$ và tập tích cực không đổi, lập luận của @prop:lag-multiplier-rate trong N2 cho thấy giá trị tối ưu thay đổi với tốc độ $-\lambda_i$. Trong bài toán mở đầu, $\lambda = (\frac14, \frac32)$. Nới nhát cắt thành $y \le 1 + \varepsilon$ có giá trị gấp sáu lần nới hình tròn thành $x^2 + y^2 \le 5 + \varepsilon$, và @exr:kkt-price kiểm tra chính xác tốc độ thứ nhất. Một ràng buộc không tích cực có giá $0$, đây lại là điều kiện bù.

## Khi không có điều kiện chính quy

Tại điểm lùi, cực tiểu hóa $f(x, y) = x$. Điểm cực tiểu là $(0, 0)$, và @eq:kkt-conditions sẽ cần $(1, 0) + \lambda_1 (0, -1) + \lambda_2 (0, 1) = 0$, điều này không thể. Vẫn còn một điều đúng, với một nhân tử cho $f$ có thể bằng không.

::: theorem thm:kkt-fritz-john (Điều kiện Fritz John) {lean="none: Mathlib chỉ có nhân tử Lagrange cho ràng buộc đẳng thức, không có kết quả về dấu cho ràng buộc bất đẳng thức"}
Cho $x^*$ là một điểm cực tiểu địa phương của @eq:kkt-problem. Khi đó có $\lambda_0 \ge 0$, $\lambda \in \mathbb{R}^m$ và $\nu \in \mathbb{R}^p$, không đồng thời bằng không, với $\lambda \ge 0$, $\lambda_i g_i(x^*) = 0$ với mọi $i$, và
$$ \lambda_0 \nabla f(x^*) + \textstyle\sum_{i=1}^m \lambda_i \nabla g_i(x^*) + \sum_{j=1}^p \nu_j \nabla h_j(x^*) = 0 . $$
:::

::: proof
Nếu các $\nabla h_j(x^*)$ phụ thuộc tuyến tính, một $\nu$ khác không với $\sum_j \nu_j \nabla h_j(x^*) = 0$ cùng $\lambda_0 = 0$, $\lambda = 0$ thỏa mãn. Giả sử chúng độc lập. Trước hết, không có $d$ nào thỏa
$$ \langle \nabla f(x^*), d \rangle < 0 , \qquad \langle \nabla g_i(x^*), d \rangle < 0 \text{ với } i \in \mathcal{A}(x^*) , \qquad \langle \nabla h_j(x^*), d \rangle = 0 \text{ với mọi } j . $$
Thật vậy, với một $d \ne 0$ như vậy ta có $p < n$, và @lem:lag-tangent-curves cho một đường cong $\gamma$ lớp $C^1$ trong $\{ h = 0 \}$ với $\gamma(0) = x^*$ và $\gamma'(0) = d$. Với $p = 0$, lấy $\gamma(t) = x^* + t d$. Với $t > 0$ nhỏ, các ràng buộc tích cực có $g_i(\gamma(t)) = t \langle \nabla g_i(x^*), d \rangle + o(t)$ âm, các ràng buộc không tích cực vẫn âm, và $f(\gamma(t)) < f(x^*)$. Điều này mâu thuẫn với tính cực tiểu của $x^*$.

Cho $V = \{ d : \langle \nabla h_j(x^*), d \rangle = 0 \text{ với mọi } j \}$, và cho $P$ là phép chiếu trực giao lên $V$. Nó đối xứng, nên $\langle a, P d \rangle = \langle P a, d \rangle$, và $P d \in V$ với mọi $d$. Vậy không có $d \in \mathbb{R}^n$ nào có $\langle P a, d \rangle < 0$ với mọi vectơ $a = \nabla f(x^*)$ và $a = \nabla g_i(x^*)$ với $i \in \mathcal{A}(x^*)$. Theo định lý Gordan (@cor:cvxs-gordan), có $\lambda_0 \ge 0$ và $\lambda_i \ge 0$ với $i \in \mathcal{A}(x^*)$, không đồng thời bằng không, với $P w = 0$ cho $w = \lambda_0 \nabla f(x^*) + \sum_{i \in \mathcal{A}} \lambda_i \nabla g_i(x^*)$. Khi đó $w$ trực giao với $V$, nên nó là một tổ hợp $-\sum_j \nu_j \nabla h_j(x^*)$. Đặt $\lambda_i = 0$ với các $i$ không tích cực.
:::

Các điều kiện của @thm:kkt-fritz-john là các **điều kiện Fritz John**. Nếu $\lambda_0 > 0$, chia cho nó để được các điều kiện KKT. Nếu $\lambda_0 = 0$, các điều kiện không nói gì về $f$. Tại điểm lùi, $\lambda_0 = 0$ và $\lambda_1 = \lambda_2 = 1$ là cách chọn duy nhất, sai khác một thừa số. Một điều kiện chính quy chính là cái loại trừ $\lambda_0 = 0$.

::: proposition prop:kkt-mfcq (MFCQ cho các nhân tử) {lean="none: phần chính cần định lý KKT dưới một điều kiện chính quy ràng buộc, mà Mathlib không có"}
1. LICQ tại $x \in S$ kéo theo MFCQ tại $x$.
2. Nếu MFCQ đúng tại một điểm cực tiểu địa phương $x^*$, thì $x^*$ là một điểm KKT.
:::

::: proof
1. Theo LICQ, ma trận với các hàng $\nabla g_i(x)$ với $i \in \mathcal{A}(x)$ và $\nabla h_j(x)$ có hạng hàng đầy đủ. Vậy hệ đòi hỏi $\langle \nabla g_i(x), d \rangle = -1$ và $\langle \nabla h_j(x), d \rangle = 0$ có một nghiệm $d$, và $d$ này thỏa MFCQ.
2. Lấy các nhân tử của @thm:kkt-fritz-john, và giả sử $\lambda_0 = 0$. Lấy tích trong của phương trình với $d$ của MFCQ. Các số hạng của $\nu$ triệt tiêu, và các $\lambda_i$ không tích cực bằng không, nên $\sum_{i \in \mathcal{A}} \lambda_i \langle \nabla g_i(x^*), d \rangle = 0$. Mỗi số hạng là $\le 0$, nên mỗi $\lambda_i = 0$. Khi đó $\sum_j \nu_j \nabla h_j(x^*) = 0$, và $\nu = 0$ theo tính độc lập. Mọi nhân tử đều bằng không, mâu thuẫn. Vậy $\lambda_0 > 0$.
:::

Dưới MFCQ, các nhân tử không nhất thiết duy nhất. Với các ràng buộc $-x \le 0$, $-y \le 0$ và $-x - y \le 0$ tại gốc tọa độ, ba gradient phụ thuộc, nên LICQ không thỏa, nhưng $d = (1, 1)$ thỏa MFCQ (@exr:kkt-mfcq-not-licq).

::: check chk:kkt-theorem
Giải bài toán "cực tiểu hóa $x^2 + y^2$ với ràng buộc $x + y \ge 2$" bằng các điều kiện KKT. Trước hết viết ràng buộc dưới dạng $g(x, y) \le 0$. Sau đó thử trường hợp $\lambda = 0$ và trường hợp ràng buộc tích cực.
:::
