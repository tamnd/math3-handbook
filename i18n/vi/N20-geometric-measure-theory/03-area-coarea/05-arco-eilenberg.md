---
title: "Bất đẳng thức Eilenberg"
source: content/N20-geometric-measure-theory/03-area-coarea/05-arco-eilenberg.md
source_hash: "a43ed3aa"
translator: agent
reviewed_by: ""
---

Một tập có diện tích $1$ trong mặt phẳng có thể có một vài lát cắt dài, nhưng không thể có nhiều. Diện tích của một tập chặn tích phân của độ dài các lát cắt của nó. Bất đẳng thức Eilenberg nói điều này cho các tập có số chiều $s$ bất kỳ, nguyên hay không, và cho các lát cắt bởi các tập mức của một ánh xạ Lipschitz bất kỳ. Tập được xét là tùy ý, nên ta cần một tích phân cho các hàm có thể không đo được. Với $g \colon \mathbb{R}^k \to [0, \infty]$, *tích phân trên* là
$$ \int^* g(y) \, dy = \inf \Big\{ \int h(y) \, dy : h \ge g , \ h \text{ đo được} \Big\} . $$ {#eq:arco-upper-integral}
Với $g$ đo được, nó là tích phân thông thường.

::: theorem thm:arco-eilenberg (Bất đẳng thức Eilenberg)
Cho $k \ge 1$ là một số nguyên và $s \ge k$ là một số thực. Cho $A \subset \mathbb{R}^n$ là một tập bất kỳ, và cho $f \colon A \to \mathbb{R}^k$ Lipschitz. Khi đó
$$ \int^*_{\mathbb{R}^k} \mathcal{H}^{s-k} \big( A \cap f^{-1}(y) \big) \, dy \le \frac{\omega_{s-k} \, \omega_k}{\omega_s} \operatorname{Lip}(f)^k \, \mathcal{H}^s(A) . $$ {#eq:arco-eilenberg}
:::

Đây là **bất đẳng thức Eilenberg**. Với $s = k$, độ đo $\mathcal{H}^0$ đếm số điểm, và $\omega_0 = 1$, nên hằng số là $1$. Ở vế phải, ta dùng quy ước $0 \cdot \infty = 0$.

::: proof
Đặt $L = \operatorname{Lip}(f)$. Nếu $L = 0$ thì $f$ là hằng, và lát cắt là rỗng với mọi $y$ trừ một giá trị. Cả hai vế bằng $0$. Nếu $L > 0$ và $\mathcal{H}^s(A) = \infty$ thì không có gì phải chứng minh. Vậy giả sử $L > 0$ và $\mathcal{H}^s(A) < \infty$.

Với $j \in \mathbb{N}$, phủ $A$ bằng một số đếm được các tập $U_1, U_2, \dots$ có đường kính không quá $\frac1j$ và thỏa mãn
$$ \frac{\omega_s}{2^s} \sum_i (\operatorname{diam} U_i)^s \le \mathcal{H}^s(A) + \frac1j . $$ {#eq:arco-eilenberg-cover}
Ta có thể bỏ đi các tập không có điểm chung với $A$. Gọi $V_i$ là bao đóng của $f(A \cap U_i)$ trong $\mathbb{R}^k$ (@fig:arco-eilenberg). Nó compact, và $\operatorname{diam} V_i \le L \operatorname{diam} U_i$. Đặt
$$ g_j(y) = \frac{\omega_{s-k}}{2^{s-k}} \sum_i (\operatorname{diam} U_i)^{s-k} \, 1_{V_i}(y) , $$ {#eq:arco-eilenberg-function}
một hàm Borel trên $\mathbb{R}^k$. Với $y$ cố định, lát cắt $A \cap f^{-1}(y)$ được phủ bởi các tập $U_i$ có $y \in V_i$. Vậy $\mathcal{H}^{s-k}_{1/j}(A \cap f^{-1}(y)) \le g_j(y)$, và khi $j \to \infty$ ta có
$$ \mathcal{H}^{s-k}(A \cap f^{-1}(y)) \le \liminf_{j \to \infty} g_j(y) . $$
Vế phải là một hàm Borel của $y$. Theo bổ đề Fatou (@thm:mct-fatou), tích phân trên không quá $\liminf_j \int g_j$.

Tập $V_i$ nằm trong $\mathbb{R}^k$. Bất đẳng thức đẳng kính (@thm:hcov-isodiametric) cho $|V_i| \le \omega_k 2^{-k} (L \operatorname{diam} U_i)^k$. Vậy
$$ \int g_j \, dy \le \frac{\omega_{s-k} \, \omega_k}{2^s} L^k \sum_i (\operatorname{diam} U_i)^s \le \frac{\omega_{s-k} \, \omega_k}{\omega_s} L^k \Big( \mathcal{H}^s(A) + \frac1j \Big) . $$
Cho $j \to \infty$, ta được @eq:arco-eilenberg.
:::

::: figure fig:arco-eilenberg {fig=n20-arco-eilenberg width=0.8}
Ý tưởng của chứng minh với $f(x, y) = x$. Các tập $U_i$ phủ đường cong $A$, và các thanh là bóng $V_i$ của các mảnh $A \cap U_i$. Đường nét đứt nằm trên một điểm $y$ chỉ gặp $A$ trong các tập $U_i$ có $y \in V_i$. Vậy các tập này phủ lát cắt, và số các tập này là số các bóng nằm trên $y$.
:::

Trong tích phân, chứng minh đếm mỗi tập của phép phủ theo kích thước của bóng của nó. Ta dùng hai hệ quả sau.

- Nếu $\mathcal{H}^s(A) = 0$, thì $\mathcal{H}^{s-k}(A \cap f^{-1}(y)) = 0$ với hầu hết mọi $y$.
- Nếu $\mathcal{H}^s(A) < \infty$, thì $\mathcal{H}^{s-k}(A \cap f^{-1}(y)) < \infty$ với hầu hết mọi $y$.

Vậy một tập có số chiều $s$ có các lát cắt với số chiều không quá $s - k$ trên hầu hết mọi $y$. Với một $y$ riêng lẻ, điều này có thể sai. Một đoạn thẳng có số chiều $1$, và một trong các lát cắt của nó bởi các đường thẳng song song có thể là toàn bộ đoạn thẳng.

::: example ex:arco-circle-slices (Các điểm của một đường tròn trên một đường thẳng)
Cho $A$ là đường tròn đơn vị và $f(x, y) = x$, với $s = k = 1$. Với $|x| < 1$, lát cắt có hai điểm. Vế trái của @eq:arco-eilenberg là $2 \cdot 2 = 4$, và vế phải là $2\pi$. Bất đẳng thức là ngặt, vì $f$ làm ngắn lại các phần không nằm ngang của đường tròn. Nói chung, xét một đường cong có độ dài $\ell$ và các đường thẳng đứng trên một khoảng có độ dài $w$. Tính trung bình, đường cong gặp mỗi đường thẳng này tại không quá $\frac{\ell}{w}$ điểm.
:::

::: example ex:arco-nonmeasurable (Vì sao cần tích phân trên)
Cho $E \subset [0, 1]$ là một tập không đo được Lebesgue, và $A = E \times \{0\} \subset \mathbb{R}^2$. Với $f(x, y) = x$ và $s = k = 1$, hàm lát cắt là $1_E$, và hàm này không đo được. Tích phân trên là độ đo ngoài của $E$. Vế phải có cùng giá trị. Vậy @eq:arco-eilenberg là một đẳng thức.
:::

Với một tập đo được $A \subset \mathbb{R}^n$ và $s = n$, công thức đối diện tích của mục sau cho một hằng số tốt hơn, $1$ thay cho $\frac{\omega_{n-k} \omega_k}{\omega_n}$. Chứng minh của công thức đó cần bất đẳng thức Eilenberg, nhưng không cần hằng số chính xác của nó.

::: check chk:arco-eilenberg
1. Ở chỗ nào chứng minh dùng việc không gian đích là $\mathbb{R}^k$ chứ không phải một không gian lớn hơn?
2. Cho $A \subset \mathbb{R}^2$ có $\mathcal{H}^{3/2}(A) < \infty$. Bạn biết gì về giao của $A$ với các đường thẳng $x_1 = c$?
3. Định lý nói gì về $f(A)$ với $s = k$?
:::
