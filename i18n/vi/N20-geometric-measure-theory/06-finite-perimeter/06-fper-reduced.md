---
title: "Biên rút gọn"
source: content/N20-geometric-measure-theory/06-finite-perimeter/06-fper-reduced.md
source_hash: "430911a3"
translator: agent
reviewed_by: ""
---

Độ đo $D1_E$ biết biên của $E$ nằm ở đâu. Tại những điểm nào thì biên có một hướng? @fig:fper-reduced cho thấy ba điểm trên biên của một tập và một hình tròn nhỏ quanh mỗi điểm. Ta lấy trung bình của pháp tuyến ngoài trên phần biên nằm trong hình tròn. Nếu các pháp tuyến gần như trùng nhau thì trung bình có độ dài gần bằng $1$. Nếu chúng không trùng nhau thì một phần của chúng triệt tiêu lẫn nhau.

::: figure fig:fper-reduced {fig=n20-fper-reduced width=0.95}
Các hình tròn nhỏ tại một điểm trơn, tại một đỉnh có góc $90°$ và tại điểm lùi của $\{ |y| < x^2, \ x > 0 \}$. Mũi tên là trung bình của các pháp tuyến ngoài trên phần biên nằm trong hình tròn. Với các hình tròn nhỏ dần, độ dài của nó tiến tới $1$, tới $\frac{\sqrt2}{2}$ và tới $0$.
:::

Trong mục này $E$ có chu vi hữu hạn địa phương trong tập mở $U$.

::: definition def:fper-reduced-boundary (Biên rút gọn)
**Biên rút gọn** $\partial^*E$ của $E$ trong $U$ là tập mọi điểm $x \in U$ có $|D1_E|(\overline{B}(x, r)) > 0$ với mọi $r > 0$ đủ nhỏ, mà tại đó giới hạn
$$ \nu_E(x) = \lim_{r \to 0} \frac{-D1_E(\overline{B}(x, r))}{|D1_E|(\overline{B}(x, r))} $$ {#eq:fper-normal-limit}
tồn tại và có độ dài $1$. Vectơ $\nu_E(x)$ là *pháp tuyến ngoài* của $E$ tại $x$.
:::

Ta đã có một hàm $\nu_E$ từ dạng cực, nhưng nó chỉ được xác định hầu khắp nơi đối với $|D1_E|$. Kết quả tiếp theo nói rằng hai hàm này trùng nhau ở đó. Từ đây trở đi, @eq:fper-normal-limit cố định các giá trị của $\nu_E$ trên $\partial^*E$.

::: proposition prop:fper-reduced-full (Hầu hết mọi điểm)
Tập $\partial^*E$ là một tập Borel, và $\nu_E \colon \partial^*E \to S^{n-1}$ là một hàm Borel. Ta có $|D1_E|(U \setminus \partial^*E) = 0$, và @eq:fper-normal-limit cho hàm của dạng cực tại $|D1_E|$-hầu hết mọi điểm. Với mỗi $x \in \partial^*E$, ta có
$$ \lim_{r \to 0} \frac{1}{|D1_E|(\overline{B}(x, r))} \int_{\overline{B}(x, r)} |\nu_E(y) - \nu_E(x)|^2 \, d|D1_E|(y) = 0 . $$ {#eq:fper-excess}
:::

::: proof
Gọi $\nu$ là hàm của dạng cực. Theo @cor:hcov-lebesgue-points, $|D1_E|$-hầu hết mọi $x$ là một điểm Lebesgue của $\nu$. Tại một điểm như vậy, thương trong @eq:fper-normal-limit là trung bình của $\nu$ trên $\overline{B}(x, r)$, và nó tiến tới $\nu(x)$, một vectơ có độ dài $1$. Điều này chứng minh khẳng định thứ hai.

*Các tập Borel.* Cho $\mu$ là một độ đo Radon trên $U$. Với $r$ cố định, hàm $x \mapsto \mu(\overline{B}(x, r))$ nửa liên tục trên ở nơi $\overline{B}(x, r) \subset U$: nếu $x_j \to x$ thì các điểm nằm trong vô hạn hình cầu $\overline{B}(x_j, r)$ đều nằm trong $\overline{B}(x, r)$. Các thành phần của $D1_E$ là hiệu của hai độ đo Radon. Vậy thương trong @eq:fper-normal-limit là một hàm Borel của $x$ với mỗi $r$. Là một hàm của $r$, nó liên tục phải. Vậy giới hạn khi $r \to 0$ tồn tại khi và chỉ khi nó tồn tại với $r$ hữu tỉ, và hai giới hạn đó bằng nhau. Do đó tập các điểm mà tại đó giới hạn tồn tại là một tập Borel, và giới hạn là một hàm Borel.

*Công thức cuối.* Ta có $|\nu(y) - \nu_E(x)|^2 = 2 - 2 \nu(y) \cdot \nu_E(x)$. Lấy trung bình trên $\overline{B}(x, r)$. Vế phải tiến tới $2 - 2|\nu_E(x)|^2 = 0$.
:::

::: example ex:fper-corner (Đỉnh và điểm lùi)
*Một hình vuông.* Cho $Q = (0, 1)^2$. Ở bên trong một cạnh, pháp tuyến không đổi, nên các điểm này thuộc $\partial^*Q$. Trong một hình tròn nhỏ tại đỉnh $0$ có hai mảnh của biên với cùng độ dài, có pháp tuyến $(-1, 0)$ và $(0, -1)$. Trung bình là $(-\frac12, -\frac12)$. Độ dài của nó là $\frac{\sqrt2}{2} = 0.7071$ với mỗi $r$ nhỏ, nên $0 \notin \partial^*Q$. Biên rút gọn là biên bỏ đi bốn đỉnh.

*Một điểm lùi.* Cho $E = \{ (x, y) : 0 < x < 1, \ |y| < x^2 \}$. Tại các điểm $(x, \pm x^2)$, pháp tuyến ngoài là $\frac{(-2x, \pm 1)}{\sqrt{1 + 4x^2}}$ và phần tử độ dài là $\sqrt{1 + 4x^2} \, dx$. Phần biên trong $\overline{B}(0, r)$ được cho bởi $0 \le x \le \rho$ với một số $\rho \le r$. Vậy trung bình của các pháp tuyến là
$$ \frac{\int_0^\rho (-4x, 0) \, dx}{2 \int_0^\rho \sqrt{1 + 4x^2} \, dx} , \qquad \text{có độ dài không quá } \frac{2\rho^2}{2\rho} = \rho \to 0 . $$
Hai cạnh có pháp tuyến gần như ngược nhau. Cả đỉnh và điểm lùi đều là các điểm của biên tôpô mà biên rút gọn bỏ ra ngoài.
:::

## Cắt bằng một hình cầu

Ta muốn so sánh chu vi của $E$ trong một hình cầu nhỏ với độ đo của $E$ ở đó. Để làm việc này, ta cắt $E$ bằng hình cầu. Tập mới có biên cũ ở trong hình cầu và một phần của mặt cầu.

::: lemma lem:fper-cut (Chu vi của $E \cap B(x, r)$)
Cho $n \ge 2$, $\overline{B}(x, R) \subset U$, và cho $E$ là một tập Borel. Với hầu hết mọi $r \in (0, R)$, công thức sau đúng với mọi $X \in C^1(U; \mathbb{R}^n)$, trong đó $B_r = B(x, r)$:
$$ \int_{E \cap B_r} \operatorname{div} X \, dy = \int_{B_r} X \cdot \nu_E \, d|D1_E| + \int_{E \cap \partial B_r} X \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1}(y) . $$ {#eq:fper-cut}
Với các $r$ này, ta có $P(E \cap B_r) = P(E; B_r) + \mathcal{H}^{n-1}(E \cap \partial B_r)$.
:::

::: proof
Cho $x = 0$. Với một trường liên tục $X$ trên $\overline{B}(0, R)$ và $0 < \rho < R$, đặt $G_X(\rho) = \int_{E \cap \partial B_\rho} X \cdot \frac y\rho \, d\mathcal{H}^{n-1}$. Theo @cor:arco-coarea-change với hàm $|y|$, đây là một hàm đo được và bị chặn của $\rho$.

*Tập có độ đo không gồm các bán kính.* Gọi $\mathcal{P}$ là tập đếm được các trường có các thành phần là đa thức với hệ số hữu tỉ. Ta dùng các bán kính $r$ có
$$ \lim_{\delta \to 0} \frac1\delta \int_{r - \delta}^r G_X(\rho) \, d\rho = G_X(r) $$ {#eq:fper-good-radius}
với mọi $X \in \mathcal{P}$. Theo @thm:ldiff-lebesgue-differentiation, hầu hết mọi $r$ có tính chất này. Theo định lý Stone-Weierstrass (@thm:sw-stone-weierstrass), mỗi trường liên tục trên $\overline{B}(0, R)$ là một giới hạn đều của các trường thuộc $\mathcal{P}$. Vì $|G_X - G_Y| \le n \omega_n R^{n-1} \sup |X - Y|$, tại các $r$ này @eq:fper-good-radius đúng với mọi trường liên tục $X$.

*Công thức.* Cho $\eta_\delta(y) = 1$ với $|y| \le r - \delta$, $\eta_\delta(y) = 0$ với $|y| \ge r$, và tuyến tính theo $|y|$ ở khoảng giữa. Trường $\eta_\delta X$ là Lipschitz và có giá compact trong $U$. Vậy @eq:fper-normal và tọa độ cực cho
$$ \int_E \eta_\delta \operatorname{div} X \, dy - \frac1\delta \int_{r - \delta}^r G_X(\rho) \, d\rho = \int \eta_\delta \, X \cdot \nu_E \, d|D1_E| . $$
Cho $\delta \to 0$. Khi đó $\eta_\delta \to 1_{B_r}$ tại mọi điểm, và @eq:fper-cut suy ra từ định lý hội tụ bị trội.

Vậy $-D1_{E \cap B_r}$ là tổng của các độ đo $\nu_E |D1_E| \llcorner B_r$ và $\frac yr \mathcal{H}^{n-1} \llcorner (E \cap \partial B_r)$. Chúng tập trung trên các tập rời nhau, nên các biến phân toàn phần cộng lại với nhau.
:::

Nếu ta thay đổi $E$ trên một tập có độ đo không thì $\mathcal{H}^{n-1}(E \cap \partial B_r)$ không đổi với hầu hết mọi $r$, theo tọa độ cực.

::: lemma lem:fper-density (Các cận mật độ)
Cho $n \ge 2$. Có một hằng số $c > 0$ chỉ phụ thuộc vào $n$ với tính chất sau. Với mỗi $x \in \partial^*E$ có một $r_0 > 0$ sao cho với mọi $r \in (0, r_0)$, ta có
$$ |E \cap B(x, r)| \ge c \, r^n , \qquad |B(x, r) \setminus E| \ge c \, r^n , $$ {#eq:fper-volume-density}
$$ c \, r^{n-1} \le P(E; B(x, r)) \le 2 n \omega_n \, r^{n-1} . $$ {#eq:fper-area-density}
:::

::: proof
Đặt $B_r = B(x, r)$, $\nu = \nu_E(x)$ và $m(r) = |E \cap B_r|$. Theo @eq:fper-normal-limit, có một $r_0$ với $B_{r_0} \Subset U$ và
$$ -\nu \cdot D1_E(\overline{B_r}) \ge \tfrac12 |D1_E|(\overline{B_r}) \qquad \text{với } 0 < r < r_0 . $$ {#eq:fper-half}

*Cận trên.* Độ đo $|D1_E|(\partial B_r)$ bằng $0$ với mọi $r$, trừ một số đếm được. Cho $r < r_0$ là một bán kính như vậy mà @lem:fper-cut cũng đúng với nó. Dùng @eq:fper-cut với trường hằng $X = \nu$, có divergence bằng $0$. Theo @eq:fper-half, ta có
$$ \tfrac12 P(E; B_r) \le \int_{B_r} \nu \cdot \nu_E \, d|D1_E| = - \int_{E \cap \partial B_r} \nu \cdot \frac{y - x}{r} \, d\mathcal{H}^{n-1} \le \mathcal{H}^{n-1}(E \cap \partial B_r) . $$ {#eq:fper-sphere-bound}
Vế phải không quá $n \omega_n r^{n-1}$. Điều này cho cận trên trong @eq:fper-area-density với hầu hết mọi $r$. Cả hai vế liên tục trái theo $r$, nên cận này đúng với mọi $r < r_0$.

*Thể tích.* Theo tọa độ cực, $m$ liên tục tuyệt đối với $m'(r) = \mathcal{H}^{n-1}(E \cap \partial B_r)$ với hầu hết mọi $r$. Theo @lem:fper-cut và @eq:fper-sphere-bound, $P(E \cap B_r) \le 3 m'(r)$. Áp dụng cho $E \cap B_r$, bất đẳng thức @eq:fper-isoperimetric cho
$$ m(r)^{(n-1)/n} \le \frac{3}{2 \sqrt n} \, m'(r) \qquad \text{với hầu hết mọi } r \in (0, r_0) . $$ {#eq:fper-ode}
Hơn nữa $m(r) > 0$ với mỗi $r > 0$, vì nếu không thì $D1_E = 0$ trong $B_r$. Vậy $m^{1/n}$ liên tục tuyệt đối trên các đoạn con compact của $(0, r_0)$, với đạo hàm $\frac1n m^{1/n - 1} m' \ge \frac{2}{3 \sqrt n}$. Ta lấy tích phân từ $0$ và được $m(r) \ge \big( \frac{2r}{3 \sqrt n} \big)^n$.

Tập $U \setminus E$ có pháp tuyến $-\nu$ tại $x$, và $x \in \partial^*(U \setminus E)$. Vậy cùng một cận đúng với $|B_r \setminus E|$.

*Cận dưới.* Theo @thm:fper-relative, $C(n) P(E; B_r) \ge \big( \frac{2r}{3 \sqrt n} \big)^{n-1}$.
:::

Bán kính $r_0$ phụ thuộc vào điểm. Lấy tập $E$ có điểm lùi trong @ex:fper-corner và điểm biên $x = (d, d^2)$ của nó với $d > 0$ nhỏ. Với $r \le d$, ta có $|E \cap B(x, r)| \le 2r \cdot 2 (d + r)^2 \le 16 d^2 r$. Số này nhỏ hơn $c \, r^2$ khi $r > \frac{16 d^2}{c}$. Vậy $r_0$ không quá $\frac{16 d^2}{c}$, nhỏ hơn nhiều so với khoảng cách $d$ đến điểm lùi. Tại chính điểm lùi $0$, ta có $|E \cap B(0, r)| \le \frac23 r^3$, và không $r_0 > 0$ nào dùng được.

Theo @prop:fper-line, với $n = 1$ một điểm của $\partial^*E$ là một đầu mút của một khoảng của $E$. Ở đó $|E \cap B(x, r)| = r$ và $P(E; B(x, r)) = 1$ khi $r$ nhỏ.

::: check chk:fper-reduced
1. Tìm độ dài của pháp tuyến trung bình tại một đỉnh của một đa giác có góc trong $\beta$.
2. Một điểm $x$ với $|E \Delta B(x, 1)| = 0$ có thuộc biên rút gọn không?
3. Chứng minh của @lem:fper-density dùng ở đâu việc $x$ thuộc biên rút gọn, chứ không chỉ thuộc giá của $|D1_E|$?
:::
