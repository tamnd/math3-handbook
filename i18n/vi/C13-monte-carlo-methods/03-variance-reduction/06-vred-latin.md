---
title: "Lấy mẫu siêu lập phương Latin"
source: content/C13-monte-carlo-methods/03-variance-reduction/06-vred-latin.md
source_hash: "d8ea69bd"
translator: agent
reviewed_by: ""
---

Một điểm trong mỗi hình lập phương nhỏ cần $k^d$ điểm, quá nhiều khi $d$ lớn. Lấy mẫu siêu lập phương Latin giữ lại một phần của phần lợi đó với mọi $n$. Nó phân tầng riêng từng tọa độ: theo mỗi tọa độ, $n$ điểm rơi vào $n$ khoảng có độ dài $1/n$, mỗi khoảng đúng một điểm.

::: definition def:vred-latin-hypercube (Mẫu siêu lập phương Latin) {lean="none: a definition of this chapter with no counterpart in Mathlib"}
Cho $n \ge 1$. Cho $\tau_1, \dots, \tau_d$ là các song ánh ngẫu nhiên đều, độc lập, từ $\{1, \dots, n\}$ lên $\{0, \dots, n - 1\}$, và cho các $V_{ij}$, $1 \le i \le n$, $1 \le j \le d$, độc lập, đều trên $[0, 1)$ và độc lập với các $\tau_j$. Các điểm

$$ X_i = (X_{i1}, \dots, X_{id}) , \qquad X_{ij} = \frac{\tau_j(i) + V_{ij}}{n} , $$

tạo thành một mẫu siêu lập phương Latin. Ước lượng $\hat{\theta}_{\mathrm{LHS}} = \frac{1}{n} \sum_{i=1}^{n} f(X_i)$ là **lấy mẫu siêu lập phương Latin**.
:::

Với một $i$ cố định, số $\tau_j(i)$ đều trên $\{0, \dots, n - 1\}$ và độc lập với $V_{ij}$, nên $X_{ij}$ đều trên $[0, 1)$. Các tọa độ của $X_i$ dùng các $\tau_j$ khác nhau và các $V_{ij}$ khác nhau, nên chúng độc lập. Vậy mỗi $X_i$ đều trên hình lập phương, và $\hat{\theta}_{\mathrm{LHS}}$ không chệch. Các điểm không độc lập với nhau. Trong hình vuông, mẫu trông giống $n$ quân xe không ăn nhau trên một bàn cờ $n \times n$, như trong @fig:vred-latin.

::: figure fig:vred-latin {fig=c13-vred-latin width=0.42}
Một mẫu siêu lập phương Latin với $n = 8$ điểm trong hình vuông, lấy bằng bộ sinh của NumPy với hạt giống 3700. Mỗi cột trong 8 cột và mỗi hàng trong 8 hàng chứa đúng một điểm. Cột và hàng của điểm thấp nhất được tô đậm.
:::

## Các hàm cộng tính

::: proposition prop:vred-latin-additive (Siêu lập phương Latin cho các hàm cộng tính) {lean="none: not in Mathlib"}
Cho $f(x) = \sum_{j=1}^{d} f_j(x_j)$ với $f_j \in L^2[0, 1]$. Đặt $T_j = \frac{1}{n} \sum_{m=0}^{n-1} f_j((m + W_m)/n)$ với các $W_m$ đều và độc lập; đây là ước lượng của $\int_0^1 f_j$ với một điểm trong mỗi khoảng $[m/n, (m + 1)/n)$. Khi đó

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} = \sum_{j=1}^{d} \operatorname{Var} T_j . $$

Nếu mỗi $f_j$ có hằng số Lipschitz $L_j$, thì $\operatorname{Var} \hat{\theta}_{\mathrm{LHS}} \le \sum_j L_j^2/(12 n^3)$.
:::

::: proof
Cố định $j$, và đặt $W_{mj} = V_{\tau_j^{-1}(m), j}$ với $m = 0, \dots, n - 1$. Vì $i \mapsto \tau_j(i)$ là một song ánh,

$$ \sum_{i=1}^{n} f_j(X_{ij}) = \sum_{m=0}^{n-1} f_j\Big( \frac{m + W_{mj}}{n} \Big) . $$

*Các $W_{mj}$ độc lập và đều.* Cho $B_0, \dots, B_{n-1}$ là các tập Borel và $s$ là một song ánh. Trên biến cố $\{\tau_j = s\}$, ta có $W_{mj} = V_{s^{-1}(m), j}$, và các $V$ độc lập với $\tau_j$. Vậy

$$ \mathbb{P}(W_{mj} \in B_m \text{ với mọi } m, \ \tau_j = s) = \prod_{m} \lambda(B_m) \, \mathbb{P}(\tau_j = s) . $$

Lấy tổng theo $s$. Các $W_{mj}$, $m < n$, độc lập và đều, nên tổng ở trên chia cho $n$ có cùng phân phối với $T_j$.

*Các tọa độ khác nhau thì độc lập.* Tổng thứ $j$ là một hàm của $\tau_j$ và $V_{1j}, \dots, V_{nj}$. Với các $j$ khác nhau, các họ này rời nhau và độc lập, nên $d$ tổng là độc lập. Bây giờ $\hat{\theta}_{\mathrm{LHS}}$ là tổng theo $j$ của các số hạng này chia cho $n$, và @thm:variance-of-sum cho công thức.

*Các phần Lipschitz.* $T_j$ là ước lượng của @thm:vred-stratified-lipschitz trong trường hợp một chiều, với $k = n$. Vậy $\operatorname{Var} T_j \le L_j^2 n^{-3}/12$.
:::

Hãy so với lấy mẫu thô, ở đó phương sai là $\sum_j \operatorname{Var} f_j(U_j)/n$. Với một hàm $f$ cộng tính và Lipschitz, lấy mẫu siêu lập phương Latin biến bậc $n^{-1}$ thành $n^{-3}$, trong số chiều bất kỳ. Phần lớn các hàm không cộng tính, nhưng nhiều hàm gần với một hàm cộng tính.

## Phần cộng tính của một hàm

Cho $f \in L^2[0, 1]^d$ và $U$ đều trên hình lập phương. Với mỗi $j$, đặt $g_j(t) = \mathbb{E}[f(U) \mid U_j = t] - \theta$. Theo định lý Fubini (@thm:fub-fubini), với hầu hết $t$, $g_j(t)$ là tích phân của $f$ theo $d - 1$ tọa độ còn lại với $x_j = t$, trừ đi $\theta$. *Phần cộng tính* của $f$ là $f_{\mathrm{add}}(x) = \theta + \sum_j g_j(x_j)$, và *phần còn lại* là $r = f - f_{\mathrm{add}}$. Khi đó

$$ \operatorname{Var} f(U) = \sum_{j=1}^{d} \operatorname{Var} g_j(U_j) + \operatorname{Var} r(U) . $$ {#eq:vred-anova}

Để chứng minh điều này, ta để ý rằng các $g_j(U_j)$ độc lập với kỳ vọng 0, nên chúng không tương quan. Với $\varphi \in L^2[0, 1]$, định lý Fubini cho $\mathbb{E}[f(U)\varphi(U_j)] = \mathbb{E}[(\theta + g_j(U_j))\varphi(U_j)]$. Điều này cũng đúng với $f_{\mathrm{add}}$, vì $\mathbb{E}[g_l(U_l)\varphi(U_j)] = 0$ khi $l \ne j$. Vậy $r(U)$ không tương quan với mỗi $g_j(U_j)$, và @prop:jd-covariance-rules cho @eq:vred-anova.

Với hàm tích $f$ của @eq:mcin-exp-product trong $d = 5$, mỗi $g_j(t) = e^t/(e - 1) - 1$ có phương sai $0.081977$. Vậy phần cộng tính có phương sai $0.4099$, tức là 84.9% của $\sigma^2 = 0.4828$, và phần còn lại có phương sai $0.0729$. Chương trình chạy $20\,000$ giá trị ước lượng siêu lập phương Latin cho mỗi $n$, với các hạt giống $(11, n)$.

| $n$ | 16 | 64 | 256 | 1024 |
| --- | --- | --- | --- | --- |
| $n \operatorname{Var} \hat{\theta}_{\mathrm{LHS}}$ | $0.0791 \pm 0.0009$ | $0.0742 \pm 0.0008$ | $0.0732 \pm 0.0007$ | $0.0733 \pm 0.0007$ |

Các giá trị dần tới khoảng $0.073$, gần phương sai $0.0729$ của phần còn lại. Vậy trong ví dụ này, lấy mẫu siêu lập phương Latin loại bỏ phần cộng tính và để lại phần còn lại, với hệ số lợi khoảng 6.6 so với lấy mẫu thô. Ta chưa chứng minh giới hạn này, và ta không dùng nó.

## Một cận cho mọi hàm

Lấy mẫu siêu lập phương Latin có thể tệ hơn nhiều so với lấy mẫu thô không? Owen đã chứng minh rằng không thể.

::: theorem thm:vred-latin-owen (Cận của Owen) {lean="none: not in Mathlib"}
Cho $n \ge 2$ và $f \in L^2[0, 1]^d$ với $\sigma^2 = \operatorname{Var} f(U)$. Khi đó

$$ \operatorname{Var} \hat{\theta}_{\mathrm{LHS}} \le \frac{\sigma^2}{n - 1} . $$
:::

Ta phát biểu định lý này theo [@owen1997], trong đó lấy mẫu siêu lập phương Latin xuất hiện như một trường hợp riêng của cầu phương trên lưới xáo trộn (scrambled net). Vậy với $n$ điểm, lấy mẫu siêu lập phương Latin không bao giờ tệ hơn lấy mẫu thô với $n - 1$ điểm. @exr:vred-latin-owen-bound chứng minh cận này theo một con đường riêng của chúng tôi, con đường viết hiệp phương sai của hai điểm thành một tổng theo các tập con của tập tọa độ. @exr:vred-latin-product tính phương sai chính xác cho $f(x) = x_1 x_2$.

::: check chk:vred-latin

1. Trong một mẫu siêu lập phương Latin với $n = 5$ trong $d = 3$, có bao nhiêu điểm có tọa độ thứ nhất nằm trong $[0.2, 0.4)$?
2. Với $f(x) = x_1 + 2x_2$ trên hình vuông, hãy tìm một cận cho phương sai của $\hat{\theta}_{\mathrm{LHS}}$ với $n = 10$.
3. Hai điểm $X_1$ và $X_2$ của một mẫu siêu lập phương Latin với $n = 2$: phân phối của $X_{11} + X_{21}$ là gì? $X_1$ và $X_2$ có độc lập không?
:::
