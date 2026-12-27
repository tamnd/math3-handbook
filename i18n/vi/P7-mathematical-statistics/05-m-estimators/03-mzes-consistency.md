---
title: "Tính vững"
source: content/P7-mathematical-statistics/05-m-estimators/03-mzes-consistency.md
source_hash: "7b568972"
translator: agent
reviewed_by: ""
---

Theo luật số lớn, tiêu chuẩn hội tụ tại mỗi điểm. Với điểm cao nhất của tiêu chuẩn, ta cần nhiều hơn thế (@fig:mzes-argmax).

## Hội tụ đều

::: theorem thm:mzes-argmax (Sự hội tụ của điểm cao nhất) {lean="none: Mathlib có hội tụ theo độ đo, nhưng không có định lý nào về ước lượng"}
Cho $M_n$ là các hàm ngẫu nhiên trên một không gian mêtric $(\Theta, d)$, cho $M \colon \Theta \to \mathbb{R}$ là một hàm và $\theta_0 \in \Theta$. Giả sử $\sup_\theta \lvert M_n(\theta) - M(\theta) \rvert \to 0$ theo xác suất, và $\theta_0$ là một *cực đại tách biệt* của $M$: với mỗi $\varepsilon > 0$,
$$ \sup \{ M(\theta) : d(\theta, \theta_0) \ge \varepsilon \} < M(\theta_0) . $$ {#eq:mzes-separated}
Nếu $M_n(\hat\theta_n) \ge M_n(\theta_0) - o_P(1)$ thì $\hat\theta_n \to \theta_0$ theo xác suất.
:::

Nếu cận trên đúng không đo được, chỉ cần có một cận trên đo được của nó tiến tới $0$ theo xác suất.

::: proof
Đặt $\Delta_n = \sup_\theta \lvert M_n - M \rvert$, và gọi $R_n \ge 0$ là sai số trong điều kiện cuối cùng. Khi đó
$$ M(\hat\theta_n) \ge M_n(\hat\theta_n) - \Delta_n \ge M_n(\theta_0) - R_n - \Delta_n \ge M(\theta_0) - R_n - 2 \Delta_n . $$
Cho $\varepsilon > 0$, và gọi $\eta > 0$ là hiệu của hai vế trong @eq:mzes-separated. Nếu $d(\hat\theta_n, \theta_0) \ge \varepsilon$ thì $M(\hat\theta_n) \le M(\theta_0) - \eta$, nên $R_n + 2 \Delta_n \ge \eta$. Xác suất của biến cố cuối cùng này tiến tới $0$.
:::

::: figure fig:mzes-argmax {fig=p7-mzes-argmax width=0.8}
Một hàm giới hạn $M$ (nét đậm) có cực đại tách biệt tại $\theta_0 = 0$, và ba hàm $M_n$ (nét mảnh) nằm trong một dải quanh $M$. Các điểm được đánh dấu là các điểm cao nhất của các hàm $M_n$. Chúng nằm ở những nơi biên trên của dải cao hơn điểm cao nhất của biên dưới (đường nằm ngang).
:::

Một cực đại duy nhất là tách biệt nếu $\Theta$ compact và $M$ nửa liên tục trên, tức là $\limsup_{\theta' \to \theta} M(\theta') \le M(\theta)$. Trên tập compact $\{d(\theta, \theta_0) \ge \varepsilon\}$, một hàm như vậy đạt giá trị lớn nhất, và giá trị đó nhỏ hơn $M(\theta_0)$. Trên một tập không compact, một cực đại duy nhất không nhất thiết là tách biệt, và ước lượng có thể chạy ra vô cùng (@exr:mzes-runaway).

## Định lý Wald

Thật ra, chỉ cần $P_n m_\theta$ không quá lớn ở những nơi xa đích. Abraham Wald đã dùng ý này cho phương pháp hợp lý cực đại [@wald1949].

::: theorem thm:mzes-wald (Tính vững trên một tập compact) {lean="none: Mathlib không có định lý nào về tính vững của ước lượng"}
Cho $\Theta$ là một không gian mêtric compact. Giả sử:

1. với $P$-hầu hết mọi $x$, ánh xạ $\theta \mapsto m_\theta(x) \in [-\infty, \infty)$ là nửa liên tục trên;
2. với mỗi $\theta$ và mỗi $r > 0$ đủ nhỏ, hàm $m_\theta^r = \sup \{ m_{\theta'} : d(\theta', \theta) < r \}$ đo được, và phần dương của nó có kỳ vọng hữu hạn dưới $P$;
3. có một $\theta$ sao cho $P m_\theta > -\infty$.

Khi đó, tập $\Theta_0$ các điểm mà tại đó $\theta \mapsto P m_\theta$ đạt giá trị lớn nhất là compact và khác rỗng. Nếu $P_n m_{\hat\theta_n} \ge P_n m_{\theta_0} - o_P(1)$ với một $\theta_0 \in \Theta_0$ nào đó thì $d(\hat\theta_n, \Theta_0) \to 0$ theo xác suất.
:::

Đây là **định lý vững của Wald**. Cận trên đúng trong điều kiện 2 đo được nếu $\theta \mapsto m_\theta(x)$ liên tục với mọi $x$, vì khi đó một tập điểm đếm được và trù mật cho cùng một cận trên đúng.

::: proof
*Hàm giới hạn.* Đặt $M(\theta) = P m_\theta$. Khi $r \to 0$, các hàm $m_\theta^r$ giảm dần tới $m_\theta$ hầu chắc chắn, theo điều kiện 1. Chúng có một cận trên chung khả tích. Vậy $P m_\theta^r \to M(\theta)$ theo định lý hội tụ đơn điệu, kể cả khi giới hạn là $-\infty$. Với $d(\theta', \theta) < r$, ta có $M(\theta') \le P m_\theta^r$. Vậy $M$ nửa liên tục trên, và đạt một giá trị lớn nhất $M_0$. Giá trị này hữu hạn theo các điều kiện 2 và 3. Tập $\Theta_0 = \{M \ge M_0\}$ là đóng.

*Ở xa đích.* Cho $\varepsilon > 0$ và đặt $B = \{\theta : d(\theta, \Theta_0) \ge \varepsilon\}$. Nếu $B$ rỗng thì không có gì phải chứng minh. Với mỗi $\theta \in B$, ta có $M(\theta) < M_0$, nên có một $r > 0$ sao cho $P m_\theta^r < M_0$. Có hữu hạn hình cầu trong số các hình cầu này phủ tập compact $B$. Gọi $f_1, \ldots, f_J$ là các hàm $m_\theta^r$ của chúng. Khi đó $P_n m_\theta \le \max_j P_n f_j$ với mọi $\theta \in B$. Lại theo định lý hội tụ đơn điệu, có $c$ và $\eta > 0$ sao cho $P \max(f_j, -c) < M_0 - 2 \eta$ với mọi $j$. Các hàm $\max(f_j, -c)$ khả tích. Theo luật số lớn, $\max_j P_n f_j < M_0 - \eta$ với xác suất tiến tới $1$.

*Kết luận.* Hàm $m_{\theta_0}$ khả tích, nên $P_n m_{\theta_0} \to M_0$. Do đó $P_n m_{\hat\theta_n} \ge M_0 - \eta$ với xác suất tiến tới $1$, và vì vậy $P(\hat\theta_n \in B) \to 0$.
:::

Với phương pháp hợp lý cực đại, đặt $P = P_{\theta_0}$. Kỳ vọng của $\ln p_\theta$ có thể không tồn tại. Vì vậy ta lấy $m_\theta = \ln (p_\theta / p_{\theta_0})$, hàm này đạt giá trị lớn nhất theo $\theta$ tại cùng những điểm. Ta dùng bất đẳng thức $\ln t \le t - 1$, với dấu bằng chỉ tại $t = 1$. Phần dương của $m_\theta$ không vượt quá $p_\theta / p_{\theta_0}$, nên nó có kỳ vọng hữu hạn, và $P m_\theta = - D(P_{\theta_0} \Vert P_\theta) \le P \frac{p_\theta}{p_{\theta_0}} - 1 \le 0$. Nếu $P m_\theta = 0$ thì $p_\theta = p_{\theta_0}$ đúng $P$-hầu chắc chắn, nên hai phân phối bằng nhau. Do đó, trong một mô hình khả định, $\theta_0$ là điểm duy nhất đạt giá trị lớn nhất. Vậy các ước lượng hợp lý cực đại hội tụ nếu $\Theta$ compact và các điều kiện 1 và 2 đúng.

::: example ex:mzes-cauchy-consistent (Tâm của một phân phối Cauchy trên toàn đường thẳng)
Cho $p_\theta(x) = \frac{1}{\pi (1 + (x - \theta)^2)}$ và $\theta_0 = 0$. Đường thẳng không compact, nên ta thêm các điểm $\pm\infty$, với khoảng cách $\lvert \arctan \theta - \arctan \theta' \rvert$. Khi đó $m_\theta(x) = \ln \frac{1 + x^2}{1 + (x - \theta)^2}$, với giá trị $-\infty$ khi $\theta = \pm\infty$, là hàm liên tục theo $\theta$. Hàm này không vượt quá $\ln(1 + x^2)$, một hàm có kỳ vọng $2 \ln 2$. Cực đại duy nhất của $P m_\theta$ nằm tại $0$, nên ước lượng hợp lý cực đại là vững. Với một $\theta_0$ khác, ta tịnh tiến dữ liệu.
:::

## Tiêu chuẩn lồi

Với một tổn thất lồi, ta không cần tập compact và không cần cận nào. Một hàm lồi có giá trị trên một mặt cầu cao hơn giá trị tại tâm thì vẫn cao hơn ở bên ngoài mặt cầu.

::: lemma lem:mzes-convexity (Các hàm lồi hội tụ đều) {lean="none: Mathlib có tính liên tục của hàm lồi, nhưng không có bổ đề này cho các hàm lồi ngẫu nhiên"}
Cho $\Omega \subseteq \mathbb{R}^k$ là một tập mở và lồi. Cho $M_n$ là các hàm ngẫu nhiên trên $\Omega$, lồi và có giá trị thực, và giả sử $M_n(\theta) \to M(\theta) \in \mathbb{R}$ theo xác suất với mỗi $\theta \in \Omega$. Khi đó $M$ lồi, và $\sup_C \lvert M_n - M \rvert \to 0$ theo xác suất với mỗi tập compact $C \subset \Omega$.
:::

::: proof
Bất đẳng thức của tính lồi cho ba điểm đúng với $M_n$, nên cũng đúng với các giới hạn.

*Đưa về các hàm cố định.* Chỉ cần chứng minh rằng mỗi dãy con có một dãy con tiếp theo mà dọc theo đó cận trên đúng tiến tới $0$ hầu chắc chắn. Gọi $D$ là tập đếm được gồm các điểm hữu tỉ của $\Omega$. Với một điểm, có một dãy con tiếp theo của $M_n(\theta)$ hội tụ hầu chắc chắn (@prop:lsp-riesz-subsequence). Theo lập luận đường chéo, có một dãy con chung dùng được cho mọi điểm của $D$. Vậy cho $f_n$ là các hàm lồi cố định với $f_n \to M$ trên $D$. Ta chỉ ra rằng $f_n \to M$ đều trên $C$.

*Các cận.* Có hữu hạn hình lập phương $Q_j'$ phủ $C$. Ở đây $Q_j'$ có tâm $c_j \in D$ và nửa cạnh hữu tỉ $r_j$. Hình lập phương $Q_j$ có cùng tâm và có nửa cạnh $2 r_j$ là tập con của $\Omega$. Mỗi điểm của $Q_j$ là một tổ hợp lồi của các đỉnh, và tại các đỉnh thì $f_n$ hội tụ. Vậy $f_n \le b$ trên $Q_j$ với một số $b$ chung cho mọi $n$. Theo tính lồi, $f_n(\theta) \ge 2 f_n(c_j) - f_n(2 c_j - \theta) \ge 2 f_n(c_j) - b$. Vậy $\lvert f_n \rvert \le b'$ trên mọi $Q_j$ với mọi $n$.

*Độ dốc.* Cho $\theta \ne \theta'$ là hai điểm của $Q_j'$. Kéo dài đoạn thẳng từ $\theta$ đến $\theta'$ về phía sau $\theta'$ thêm một độ dài $r_j$. Đoạn kéo dài vẫn nằm trong $Q_j$. Độ dốc của một hàm lồi tăng dọc theo đoạn thẳng, nên $f_n(\theta') - f_n(\theta) \le \frac{2 b'}{r_j} \lvert \theta' - \theta \rvert$. Hai điểm có thể đổi vai trò cho nhau. Vậy mọi $f_n$ có một hằng số Lipschitz chung $L$ trên mọi $Q_j'$. Chứng minh này cũng dùng được cho $M$, với $L$ lớn hơn nếu cần.

*Kết luận.* Với $\varepsilon > 0$, chọn một tập hữu hạn $E \subset D$ sao cho mỗi điểm của $Q_j'$ cách một điểm nào đó của $E$ trong cùng hình lập phương không quá $\varepsilon$. Khi đó $\sup_C \lvert f_n - M \rvert \le 2 L \varepsilon + \max_E \lvert f_n - M \rvert$, và số hạng cuối cùng tiến tới $0$.
:::

::: theorem thm:mzes-convex (Tính vững với một tiêu chuẩn lồi) {lean="none: Mathlib không có định lý nào về tính vững của ước lượng"}
Cho $M_n$, $M$ và $\Omega$ như trong @lem:mzes-convexity, và giả sử $M$ có đúng một điểm thấp nhất $\theta_0 \in \Omega$.

1. Với xác suất tiến tới $1$, hàm $M_n$ có một điểm thấp nhất trong $\Omega$. Có các $\hat\theta_n$ đo được sao cho $M_n(\hat\theta_n) \le \inf M_n + \frac1n$ trên các biến cố này.
2. Nếu các $\hat\theta_n$ đo được thỏa mãn $M_n(\hat\theta_n) \le \inf M_n + o_P(1)$ thì $\hat\theta_n \to \theta_0$ theo xác suất.
:::

::: proof
Cho $\varepsilon > 0$ đủ nhỏ để hình cầu đóng $B$ có tâm $\theta_0$ và bán kính $\varepsilon$ là tập con của $\Omega$. Hàm $M$ liên tục, nên $\eta = \min_{\partial B} M - M(\theta_0) > 0$. Theo @lem:mzes-convexity, biến cố $A_n = \{\sup_B \lvert M_n - M \rvert \le \eta/3\}$ có xác suất tiến tới $1$. Trên $A_n$, mỗi $h \in \partial B$ có $M_n(h) - M_n(\theta_0) \ge \eta/3$. Cho $\theta \in \Omega$ nằm ngoài $B$. Đoạn thẳng từ $\theta_0$ đến $\theta$ cắt $\partial B$ tại một điểm $h = (1 - t) \theta_0 + t \theta$ với $0 < t < 1$. Tính lồi cho $M_n(h) \le (1 - t) M_n(\theta_0) + t M_n(\theta)$, nên trên $A_n$
$$ M_n(\theta) - M_n(\theta_0) \ge \tfrac1t \big( M_n(h) - M_n(\theta_0) \big) \ge \tfrac\eta3 . $$ {#eq:mzes-cone}
Vậy trên $A_n$, hàm liên tục $M_n$ có một điểm thấp nhất trong $B$, và tại mỗi điểm ngoài $B$, giá trị của $M_n$ lớn hơn cận dưới đúng ít nhất $\eta/3$. Ta đã chứng minh phần 2 và nửa đầu của phần 1. Để chọn $\hat\theta_n$ trong phần 1, ta đánh số các điểm hữu tỉ của $\Omega$. Gọi $\hat\theta_n$ là điểm đầu tiên thỏa mãn $M_n(\hat\theta_n) \le \max(\inf M_n, -n) + \frac1n$. Trên $A_n$, cận dưới đúng ít nhất bằng $M(\theta_0) - \frac\eta3$, nên với $n$ đủ lớn, giá trị lớn nhất này là $\inf M_n$.
:::

::: example ex:mzes-median-consistent (Trung vị không cần mômen)
Đặt $\rho_\theta(x) = \lvert x - \theta \rvert - \lvert x \rvert$. Số hạng thứ hai không làm thay đổi các điểm thấp nhất, và bây giờ $\lvert \rho_\theta \rvert \le \lvert \theta \rvert$. Vậy $P \rho_\theta$ hữu hạn với mọi phân phối $P$. Đạo hàm bên phải của $\theta \mapsto P \rho_\theta$ là $2 F(\theta) - 1$, trong đó $F$ là hàm phân phối của $P$. Nếu $P$ có trung vị $\theta_0$ duy nhất thì đó là điểm thấp nhất duy nhất. Theo @thm:mzes-convex, trung vị mẫu hội tụ về $\theta_0$ theo xác suất.
:::

::: check chk:mzes-consistency
1. Cho $M(\theta) = -\theta^2/(1 + \theta^4)$ trên $\mathbb{R}$. Cực đại tại $0$ có tách biệt không?
2. Trong @ex:mzes-cauchy-consistent, điều kiện nào của @thm:mzes-wald không đúng khi $\Theta = \mathbb{R}$?
3. Cho $P$ đặt xác suất $\frac12$ tại mỗi điểm $0$ và $1$. Khi $\Theta = [-1, 2]$, @thm:mzes-wald nói gì về trung vị mẫu?
:::
