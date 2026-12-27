---
title: "Các kiểm định tôn trọng một tính đối xứng"
source: content/P7-mathematical-statistics/04-optimal-tests/07-umpt-invariance.md
source_hash: "186b3b65"
translator: agent
reviewed_by: ""
---

Định lý về kiểm định không chệch nói về một số $\theta$. Kiểm định F của P2 hỏi nhiều trung bình có bằng nhau hay không. Bài toán này có một tính đối xứng: bài toán không đổi nếu ta quay, tịnh tiến hoặc đổi tỉ lệ dữ liệu một cách thích hợp.

## Kiểm định bất biến

Cho một nhóm $G$ tác động lên không gian mẫu $\mathcal{X}$ bằng các ánh xạ đo được $x \mapsto g x$. Ta nói rằng *bài toán kiểm định là bất biến* nếu hai điều kiện sau đúng. Với mỗi $g$ và mỗi $\theta$, phân phối của $g X$ dưới $P_\theta$ cũng là một phân phối $P_{\bar g \theta}$ của mô hình. Và $\bar g$ ánh xạ $\Theta_0$ lên $\Theta_0$, ánh xạ $\Theta_1$ lên $\Theta_1$. Khi đó quyết định không nên thay đổi theo đơn vị đo: hai người dùng hai đơn vị khác nhau nên đi đến cùng một quyết định. *Quỹ đạo* của một điểm $x$ là tập mọi điểm $g x$ với $g \in G$.

::: definition def:umpt-invariant (Kiểm định bất biến và bất biến cực đại)
Một kiểm định là một **kiểm định bất biến** nếu $\phi(g x) = \phi(x)$ với mọi $x$ và mọi $g$. Một ánh xạ đo được $M$ trên $\mathcal{X}$ là một **bất biến cực đại** nếu đẳng thức $M(x) = M(x')$ đúng khi và chỉ khi $x$ và $x'$ thuộc cùng một quỹ đạo của $G$.
:::

::: proposition prop:umpt-maximal-invariant (Các kiểm định từ bất biến cực đại) {lean="none: Mathlib có tác động nhóm và quỹ đạo, nhưng không có kiểm định bất biến"}
Cho $M : \mathcal{X} \to \mathcal{Y}$ là một bất biến cực đại của một bài toán kiểm định bất biến.

1. Một kiểm định $\phi$ là bất biến khi và chỉ khi $\phi = \psi \circ M$ với một hàm $\psi$ nào đó trên $M(\mathcal{X})$.
2. Giả sử có một ánh xạ đo được $s : \mathcal{Y} \to \mathcal{X}$ sao cho $s(M(x))$ thuộc quỹ đạo của $x$ với mọi $x \in \mathcal{X}$. Khi đó có thể chọn $\psi$ là một hàm đo được trên toàn bộ $\mathcal{Y}$.
3. Phân phối của $M(X)$ với $\theta$ và với $\bar g \theta$ là như nhau.
:::

::: proof
*Phần 1.* Hàm $\psi \circ M$ là hằng trên mỗi quỹ đạo. Nếu $\phi$ là hằng trên mỗi quỹ đạo, đặt $\psi(M(x)) = \phi(x)$. Định nghĩa này hợp lý, vì hai giá trị bằng nhau của $M$ ứng với cùng một quỹ đạo. *Phần 2.* Hàm $\psi = \phi \circ s$ đo được, và $\psi(M(x)) = \phi(s(M(x))) = \phi(x)$. *Phần 3.* Ta có $M(gX) = M(X)$, và $gX$ có phân phối $P_{\bar g \theta}$ nếu $X$ có phân phối $P_\theta$.
:::

Ánh xạ $s$ chọn một điểm trên mỗi quỹ đạo. Với các phép tịnh tiến $x \mapsto x + c \mathbf{1}$ của $\mathbb{R}^n$, một bất biến cực đại là $M(x) = (x_2 - x_1, \ldots, x_n - x_1)$, với $s(y) = (0, y_1, \ldots, y_{n - 1})$. Nếu chỉ chọn được ở ngoài một tập không đáng kể mà mọi $g$ đều ánh xạ lên chính nó, trước hết hãy bỏ tập này đi. Đẳng thức $\phi(gx) = \phi(x)$ được đòi hỏi với *mọi* $x$. Nếu đẳng thức chỉ đúng với hầu hết mọi $x$, với một tập không đáng kể phụ thuộc vào $g$, thì ta không dùng được phần 1.

Theo phần 3, phân phối của $M$ chỉ phụ thuộc vào quỹ đạo của tham số. Thường thì chỉ còn lại một số, và một tỉ số hợp lý đơn điệu cho kiểm định tốt nhất.

## Kiểm định F

Cho $Y$ có phân phối $N(\mu, \sigma^2 \mathbf{1}_n)$, trong đó $\mu$ thuộc một không gian con tuyến tính $V$ của $\mathbb{R}^n$ có số chiều $p$, còn $\sigma > 0$ chưa biết (@def:nlm-normal-linear-model). Giả thuyết nói rằng $\mu \in V_0$, với một không gian con tuyến tính $V_0 \subset V$ có số chiều $p - q$. Cho $q \ge 1$ và $p < n$. Gọi $Z_1$, $Z_2$ và $Z_3$ lần lượt là các hình chiếu trực giao của $Y$ lên phần của $V$ trực giao với $V_0$, lên $V_0$, và lên không gian trực giao với $V$. Thống kê F của @thm:nlm-f-test là
$$ F = \frac{\lvert Z_1 \rvert^2 / q}{\lvert Z_3 \rvert^2/(n - p)} . $$ {#eq:umpt-f}

Cho $G$ là nhóm gồm mọi ánh xạ $y \mapsto c K y + b$ với $c > 0$, $b \in V_0$, và một ma trận trực giao $K$ ánh xạ $V$ lên $V$ và $V_0$ lên $V_0$. Ánh xạ này đổi $\mu$ thành $c K \mu + b$ và đổi $\sigma$ thành $c \sigma$, nên bài toán là bất biến. @fig:umpt-orbits vẽ ba quỹ đạo trong trường hợp nhỏ nhất.

::: figure fig:umpt-orbits {fig=p7-umpt-orbits width=0.62}
Các quỹ đạo với $q = 1$ và $n - p = 1$ trong mặt phẳng của $(Z_1, Z_3)$. Nhóm đổi tỉ lệ mặt phẳng và lấy đối xứng qua cả hai trục. Mỗi quỹ đạo trong ba quỹ đạo là một cặp đường thẳng qua $0$, bỏ đi điểm $0$. Các đường nét đứt, đường chấm và đường nét liền ứng với $F = 0.25$, $1$ và $4$. Kiểm định bác bỏ khi $F > 4$ bác bỏ trong miền tô nhạt.
:::

::: lemma lem:umpt-noncentral-mlr (Các phân phối F không trung tâm có tỉ số đơn điệu) {lean="none: Mathlib không có phân phối F"}
Cho $q, m \ge 1$. Các phân phối $F(q, m, \lambda)$, $\lambda \ge 0$, có tỉ số hợp lý đơn điệu: với $\lambda < \lambda'$, tỉ số của hai mật độ tăng ngặt trên $(0, \infty)$.
:::

::: proof
Cho $f$ có phân phối $F(q, m, \lambda)$ của @def:nlm-noncentral-chi-squared. Theo @prop:nlm-noncentral-mean, tử số là một hỗn hợp: nếu $J$ có phân phối Poisson với trung bình $\lambda/2$, thì khi biết $J = j$, tử số có phân phối $\chi^2_{q + 2j}$ chia cho $q$. Vậy khi biết $J = j$, biến $y = \frac{q f}{q f + m}$ có phân phối beta với các tham số $\frac q2 + j$ và $\frac m2$. Mật độ của $y$ là
$$ e^{-\lambda/2} \, y^{q/2 - 1} (1 - y)^{m/2 - 1} \sum_{j = 0}^\infty b_j \lambda^j y^j , \qquad b_j = \frac{\Gamma(\frac{q + m}{2} + j)}{2^j \, j! \; \Gamma(\frac q2 + j) \, \Gamma(\frac m2)} > 0 . $$
Chuỗi này hội tụ với mọi $y$. Vậy tỉ số ứng với $\lambda'$ và $\lambda$ là một hằng số nhân với $r(y) = \sum_j b_j \lambda'^j y^j \big/ \sum_j b_j \lambda^j y^j$. Với $\lambda = 0$, mẫu số là $b_0$, và $r$ tăng ngặt. Cho $\lambda > 0$. Khi đó $r(y) = E_y (\lambda'/\lambda)^J$, trong đó $J$ bây giờ có các xác suất tỉ lệ với $b_j \lambda^j y^j$. Với $y < y'$, gọi $g(j)$ là tỉ số giữa xác suất của $j$ ứng với $y'$ và xác suất của $j$ ứng với $y$. Tỉ số này là một hằng số nhân với $(y'/y)^j$, nên tăng ngặt theo $j$, và $r(y') - r(y)$ là hiệp phương sai của $g(J)$ và $(\lambda'/\lambda)^J$ ứng với $y$. Theo @eq:umpt-two-copies, hiệp phương sai này dương. Cuối cùng, $y$ là một hàm tăng ngặt của $f$, và thừa số của phép đổi biến triệt tiêu trong tỉ số.
:::

::: theorem thm:umpt-f-test (Kiểm định F là kiểm định bất biến tốt nhất) {lean="none: Mathlib không có phân phối F và không có mô hình tuyến tính chuẩn"}
Cho $0 < \alpha < 1$, $q \ge 1$ và $p < n$. Kiểm định bác bỏ $\mu \in V_0$ khi $F > F_{q, n - p, \alpha}$ là UMP với mức $\alpha$ trong mọi kiểm định bất biến dưới $G$.
:::

::: proof
*Bất biến cực đại.* Đặt $M(y) = F$ nếu $Z_3 \ne 0$, $M(y) = \infty$ nếu $Z_3 = 0 \ne Z_1$, và $M(y) = -1$ nếu $Z_1 = Z_3 = 0$. Mỗi phần tử của nhóm nhân $\lvert Z_1 \rvert$ và $\lvert Z_3 \rvert$ với cùng một số $c$, nên $M$ bất biến. Giả sử $M(y) = M(y')$, với các hình chiếu $Z_i$ và $Z_i'$. Khi đó có một $c > 0$ sao cho $\lvert Z_1' \rvert = c \lvert Z_1 \rvert$ và $\lvert Z_3' \rvert = c \lvert Z_3 \rvert$. Có một ma trận trực giao $K$ là ánh xạ đồng nhất trên $V_0$, biến $c Z_1$ thành $Z_1'$ và $c Z_3$ thành $Z_3'$, mỗi phép biến đổi diễn ra trong không gian con tương ứng. Với $b = Z_2' - c Z_2$, ta được $c K y + b = y'$. Vậy $M$ là một bất biến cực đại.

*Chọn một điểm.* Gọi $e_1$ và $e_3$ là hai vectơ đơn vị cố định trong các không gian con của $Z_1$ và $Z_3$. Với $0 \le f < \infty$, đặt $s(f) = \sqrt{q f/(n - p)} \, e_1 + e_3$, và đặt $s(\infty) = e_1$, $s(-1) = 0$. Ánh xạ này đo được và $M(s(f)) = f$. Theo @prop:umpt-maximal-invariant, mọi kiểm định bất biến có dạng $\psi(M)$ với một hàm đo được $\psi$.

*Kiểm định tốt nhất.* Ta có $Z_3 \ne 0$ hầu chắc chắn. Vậy $M = F$ có phân phối $F(q, n - p, \lambda)$ với $\lambda = \lvert \mu - P_0 \mu \rvert^2/\sigma^2$, trong đó $P_0$ là phép chiếu lên $V_0$. Giả thuyết là $\lambda = 0$. Theo @lem:umpt-noncentral-mlr và @thm:hyt-karlin-rubin, kiểm định bác bỏ khi $F$ lớn là UMP trong mọi kiểm định chỉ dùng $F$.
:::

Với $q = 1$, đây là kiểm định t hai phía. Kiểm định này cũng là UMPU, theo một chứng minh giống như của @prop:umpt-t. Với $q \ge 2$, định lý chỉ so sánh kiểm định F với các kiểm định bất biến.

::: example ex:umpt-batches (Các lô có khác nhau không?)
Sáu lô thuốc nhuộm, mỗi lô năm mẫu, cho bình phương trung bình $11271.5$ giữa các lô và $2451.25$ trong các lô. Đây là dữ liệu của @sec:unbi-random-effects [@davies1972]. Trong mô hình $X_{ij} = m + A_i + \varepsilon_{ij}$, mọi $A_i$ có phân phối $N(0, \sigma_A^2)$, mọi $\varepsilon_{ij}$ có phân phối $N(0, \sigma^2)$, và tất cả độc lập. Trung bình của các lô độc lập với nhau, có phương sai $\sigma_A^2 + \sigma^2/5$, và độc lập với biến động bên trong các lô. Vậy kiểm định F với $F = 4.60$ là chính xác: biến $F \big/ (1 + 5 \sigma_A^2/\sigma^2)$ có phân phối $F_{5, 24}$. Với $\sigma_A = 0$, xác suất để được $4.60$ hoặc lớn hơn là $0.0044$. Ngưỡng cho kích thước $0.05$ là $2.621$. Nếu hai phương sai bằng nhau, lực là $P(F_{5, 24} > 2.621/6) = 0.818$. Đây không phải là mô hình của @thm:umpt-f-test, và ta không khẳng định rằng kiểm định này là tốt nhất ở đây.
:::

## Hunt và Stein

Ta có mất gì không khi chỉ dùng các kiểm định bất biến? Với một số nhóm thì ta không mất gì, nếu ta đánh giá một kiểm định theo lực nhỏ nhất của nó. Cho nhóm $G$ là compact địa phương với một metric đầy đủ và tách được. Nhóm này là *amenable* nếu nó có các tập compact $A_1, A_2, \ldots$ có độ đo Haar dương sao cho với mọi $g \in G$, tỉ lệ của phần $A_k$ nằm trong $g A_k$ tiến tới $1$. Các khoảng $[-k, k]$ cho thấy điều này với các phép tịnh tiến của $\mathbb{R}$. Các nhóm compact và các nhóm giao hoán là amenable, nhưng nhóm mọi ma trận $d \times d$ khả nghịch với $d \ge 2$ thì không [@perezortiz2024].

::: theorem thm:umpt-hunt-stein (Hunt và Stein, phát biểu theo [@orbanz2024]) {lean="none: được phát biểu ở đây mà không chứng minh"}
Cho $G$ là một nhóm amenable tác động lên dữ liệu, là một tập Borel trong một không gian Euclid, sao cho $(g, x) \mapsto g x$ đo được. Giả sử $G$ ánh xạ mỗi tập trong hai tập phân phối $\{P_\theta : \theta \in \Theta_0\}$ và $\{P_\theta : \theta \in \Theta_1\}$ lên chính nó. Giả sử mọi phân phối này có mật độ đối với một độ đo σ-hữu hạn $\mu$ mà $G$ không làm thay đổi. Giả sử một kiểm định có giá trị lớn nhất của $\inf_{\theta \in \Theta_1} E_\theta \phi$ trong mọi kiểm định có mức $\alpha$. Khi đó có một kiểm định $\phi'$ có cùng tính chất ấy và thỏa mãn $\phi'(gx) = \phi'(x)$ với $\mu$-hầu hết mọi $x$, với mỗi $g \in G$.
:::

@exr:umpt-hunt-stein chứng minh định lý cho các phép tịnh tiến dọc theo một đường thẳng, bằng các trung bình của $\phi(gx)$ trên các tập $g$ ngày càng lớn. Nhóm của kiểm định F là amenable: nhóm này được dựng từ hai nhóm giao hoán, là các phép tịnh tiến theo $V_0$ và các phép đổi tỉ lệ $c > 0$, và từ một nhóm compact gồm các phép quay và các phép phản xạ. Độ đo $\lvert Z_3 \rvert^{-n} \, dy$ là σ-hữu hạn, không thay đổi dưới nhóm, và mọi phân phối của mô hình có mật độ đối với độ đo này. Vì vậy định lý dẫn tới phát biểu sau [@lehmann2009]: không có kiểm định nào có mức $\alpha$ mà lực nhỏ nhất trên các giả thuyết đối có $\lambda \ge \delta$ lớn hơn lực nhỏ nhất của kiểm định F. Ta không chứng minh điều này. Còn cần hai bước nữa: có một kiểm định tốt nhất, và một kiểm định hầu bất biến trùng hầu khắp nơi với một kiểm định bất biến.

::: check chk:umpt-invariance
1. Cho $G$ là nhóm mọi phép quay của $\mathbb{R}^n$ quanh $0$, với $n \ge 2$. Nêu một bất biến cực đại và một ánh xạ $s$.
2. Cho $n \ge 2$. Thống kê F trở thành gì trong trường hợp $q = 1$, $V_0 = \{0\}$ và $V$ là đường thẳng qua $(1, \ldots, 1)$?
3. Vì sao một kiểm định bác bỏ khi $\lvert Z_1 \rvert$ lớn không bất biến dưới nhóm $G$ của kiểm định F?
:::
