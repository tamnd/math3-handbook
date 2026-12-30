---
title: "Các phương pháp giảm và độ dài hữu hạn"
source: content/C17-convex-analysis/06-variational-analysis/08-vrnl-descent.md
source_hash: "21049e8f"
translator: agent
reviewed_by: ""
---

Một phương pháp giảm làm giảm $f$ ở mỗi bước, và các bước của nó dần tới $0$. Tuy vậy, các điểm lặp vẫn có thể chạy vòng quanh mãi mãi. @sec:ncvx-stationary nhắc lại chiếc mũ của Absil, Mahony và Andrews, một hàm trơn. Một số đường gradient của nó xoắn ốc về phía đường tròn đơn vị, và mọi điểm của đường tròn đều là điểm giới hạn của chúng [@absil2005]. Bất đẳng thức Kurdyka-Łojasiewicz loại trừ điều này: nó chặn độ dài của đường đi bằng lượng giảm của giá trị hàm. Mục này chứng minh cận đó cho các hàm không trơn, với dưới vi phân giới hạn thay cho gradient.

Ta làm việc trong $\mathbb{R}^n$, và $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ là hàm chính thường và nửa liên tục dưới. Một điểm $x$ là điểm tới hạn của $f$ nếu $0 \in \partial_L f(x)$.

## Bất đẳng thức

[[kurdyka-lojasiewicz-inequality|Bất đẳng thức KL]] của @sec:ncvx-pl đòi hỏi một hàm lõm $\psi$ với $\psi(0) = 0$ và $\psi' > 0$ sao cho $\lVert \nabla (\psi \circ (f - f(\bar x)))(x) \rVert \ge 1$ ở gần $\bar x$, tại những điểm mà $f(x) > f(\bar x)$. Với $f$ không trơn, ta thay $\lVert \nabla f(x) \rVert$ bằng khoảng cách từ $0$ tới $\partial_L f(x)$, như Attouch, Bolte và Svaiter làm trong Definition 2.4 của họ [@attouchboltesvaiter2013]. Cho $\bar x \in \operatorname{dom} \partial_L f$. Một hàm khử kỳ dị trên $[0, \eta)$ là một hàm lõm liên tục $\varphi \colon [0, \eta) \to [0, \infty)$ với $\varphi(0) = 0$, thuộc lớp $C^1$ trên $(0, \eta)$ với $\varphi' > 0$. Hàm $f$ có tính chất KL tại $\bar x$ nếu có $\eta \in (0, \infty]$, một lân cận $U$ của $\bar x$ và một hàm khử kỳ dị $\varphi$ trên $[0, \eta)$ sao cho
$$ \varphi'(f(x) - f(\bar x)) \operatorname{dist}(0, \partial_L f(x)) \ge 1 \qquad \text{với } x \in U , \ f(\bar x) < f(x) < f(\bar x) + \eta . $$ {#eq:vrnl-kl}
Nếu $f$ thuộc lớp $C^1$, thì $\partial_L f(x) = \{ \nabla f(x) \}$ theo @lem:vrnl-smooth-sum với $h = 0$, và @eq:vrnl-kl là bất đẳng thức của @sec:ncvx-pl với $\psi = \varphi$. Tại một điểm $\bar x$ không là điểm tới hạn, tính chất này đúng với một $\varphi$ tuyến tính [@attouchbolteredontsoubeyran2010]. Thật vậy, giả sử với mỗi $k$ có một $x_k$ với $\lVert x_k - \bar x \rVert < 1/k$ và $f(\bar x) < f(x_k) < f(\bar x) + 1/k$, và có một $v_k \in \partial_L f(x_k)$ với $\lVert v_k \rVert < 1/k$. Khi đó phần 2 của @prop:vrnl-limiting-subgradients cho $0 \in \partial_L f(\bar x)$. Vậy với một $k$ nào đó, khoảng cách không nhỏ hơn $1/k$ trên tập của @eq:vrnl-kl với $\eta = 1/k$ và $U = B(\bar x, 1/k)$, và $\varphi(s) = k s$ dùng được.

## Độ dài hữu hạn

::: theorem thm:vrnl-finite-length (Độ dài hữu hạn của các dãy sinh bởi phương pháp giảm) {lean="none: Mathlib không có dưới vi phân giới hạn"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ chính thường và nửa liên tục dưới, và cho $a, b > 0$. Cho $(x_k)$ là một dãy bị chặn với $x_0 \in \operatorname{dom} f$ sao cho với mọi $k$:

1. $f(x_{k+1}) + a \lVert x_{k+1} - x_k \rVert^2 \le f(x_k)$;
2. có $w_{k+1} \in \partial_L f(x_{k+1})$ với $\lVert w_{k+1} \rVert \le b \lVert x_{k+1} - x_k \rVert$.

Giả sử $f$ liên tục dọc theo dãy: $f(x_{k_j}) \to f(\tilde x)$ mỗi khi $x_{k_j} \to \tilde x$. Giả sử $f$ có tính chất KL tại mỗi điểm giới hạn của $(x_k)$. Khi đó $\sum_k \lVert x_{k+1} - x_k \rVert < \infty$, dãy hội tụ, và giới hạn của nó là một điểm tới hạn của $f$.
:::

::: proof
Đặt $\Delta_k = \lVert x_k - x_{k-1} \rVert$. Vì $(x_k)$ bị chặn, một dãy con có $x_{k_j} \to \tilde x$. Theo điều kiện 1, các giá trị $f(x_k)$ giảm, và $f(x_{k_j}) \to f(\tilde x)$, nên $f(x_k) \downarrow \tilde f = f(\tilde x)$, một số hữu hạn. Lấy tổng điều kiện 1, ta được $a \sum_k \Delta_{k+1}^2 \le f(x_0) - \tilde f$, nên $\Delta_k \to 0$. Khi đó $\lVert w_{k_j} \rVert \le b \Delta_{k_j} \to 0$, và phần 2 của @prop:vrnl-limiting-subgradients cho $0 \in \partial_L f(\tilde x)$. Vậy $\tilde x \in \operatorname{dom} \partial_L f$.

Trường hợp A: $f(x_K) = \tilde f$ với một $K$ nào đó. Khi đó $f(x_k) = \tilde f$ với $k \ge K$, và điều kiện 1 cho $\Delta_{k+1} = 0$. Dãy là hằng kể từ $K$, và giới hạn của nó là $\tilde x$.

Trường hợp B: $f(x_k) > \tilde f$ với mọi $k$. Lấy $\eta$, $U$ và $\varphi$ từ @eq:vrnl-kl tại $\tilde x$, và $\rho > 0$ với $B(\tilde x, \rho) \subseteq U$. Đặt $r_k = f(x_k) - \tilde f > 0$, nên $r_k \downarrow 0$. Cho $k \ge 1$ với $x_k \in B(\tilde x, \rho)$ và $r_k < \eta$. Khi đó @eq:vrnl-kl và điều kiện 2 cho $1 \le \varphi'(r_k) \lVert w_k \rVert \le \varphi'(r_k) \, b \Delta_k$, nên $\Delta_k > 0$. Vì $\varphi$ lõm, điều kiện 1 cho
$$ \varphi(r_k) - \varphi(r_{k+1}) \ge \varphi'(r_k)(r_k - r_{k+1}) \ge \varphi'(r_k) \, a \Delta_{k+1}^2 \ge \frac{a \Delta_{k+1}^2}{b \Delta_k} . $$
Đặt $\Phi_k = \varphi(r_k)$. Khi đó $\Delta_{k+1}^2 \le \Delta_k \cdot \frac{b}{a} (\Phi_k - \Phi_{k+1})$, và $2 \sqrt{s t} \le s + t$ cho
$$ 2 \Delta_{k+1} \le \Delta_k + \frac{b}{a} (\Phi_k - \Phi_{k+1}) . $$ {#eq:vrnl-length-step}
Vì $r_k \to 0$, $\Phi_k \to 0$ theo tính liên tục của $\varphi$ tại $0$. Chọn $N = k_j \ge 1$ đủ lớn để $r_N < \eta$ và
$$ \lVert x_N - \tilde x \rVert + \Delta_N + \frac{b}{a} \Phi_N < \rho . $$
Ta chứng minh bằng quy nạp rằng $x_k \in B(\tilde x, \rho)$ với mọi $k \ge N$. Điều này đúng với $k = N$. Giả sử nó đúng với $N, \ldots, k - 1$. Khi đó @eq:vrnl-length-step đúng với các chỉ số này, vì $r_i \le r_N < \eta$. Lấy tổng từ $N$ đến $k - 1$, ta được
$$ 2 \sum_{i = N + 1}^{k} \Delta_i \le \sum_{i = N}^{k - 1} \Delta_i + \frac{b}{a} (\Phi_N - \Phi_k) , \qquad \text{nên} \qquad \sum_{i = N + 1}^{k} \Delta_i \le \Delta_N + \frac{b}{a} \Phi_N . $$
Vậy $\lVert x_k - \tilde x \rVert \le \lVert x_N - \tilde x \rVert + \sum_{i = N + 1}^{k} \Delta_i < \rho$, và phép quy nạp hoàn tất. Cận của các tổng đúng với mọi $k$, nên $\sum \Delta_i < \infty$. Khi đó $(x_k)$ là một dãy Cauchy, và giới hạn của nó là điểm giới hạn $\tilde x$, một điểm tới hạn.
:::

Mỗi giả thiết đều có vai trò của nó. Lấy $f(x) = e^{-x}$ và $x_k = \log(k + 1)$, nên $f(x_k) = 1/(k + 1)$ và $\Delta_{k+1} = \log(1 + u)$ với $u = 1/(k + 1)$. Từ $u/(1 + u) \le \log(1 + u) \le u$, ta được $f(x_k) - f(x_{k+1}) = u^2/(1 + u) \ge \frac12 \Delta_{k+1}^2$ và $\lvert f'(x_{k+1}) \rvert = u/(1 + u) \le \Delta_{k+1}$. Vậy điều kiện 1 và 2 đúng với $a = \frac12$ và $b = 1$, nhưng dãy không bị chặn và $\sum \Delta_k = \infty$. Tính chất KL không đúng với chiếc mũ, nơi các đường gradient có độ dài vô hạn (@exr:vrnl-mexican-hat). Trong chứng minh, tính liên tục dọc theo dãy gắn $\tilde f$ với giá trị tại giới hạn, là giá trị mà @eq:vrnl-kl so sánh với $f(x)$. @fig:vrnl-length đặt một đường đi có độ dài hữu hạn bên cạnh một đường gradient trên chiếc mũ.

::: figure fig:vrnl-length {fig=c17-vrnl-length width=0.8}
Trái: các điểm lặp của phương pháp gradient chiếu thưa ở dưới, trong các tọa độ $x_2$ và $x_3$, từ $0$ tới giới hạn $(0.975470, -1.048294)$. Đường đi có độ dài hữu hạn $1.433667$. Phải: đường cong $r^2 = 1 - 1/\theta$ trên chiếc mũ của Absil, Mahony và Andrews, một đường gradient quấn dần về phía đường tròn đơn vị (nét đứt) với độ dài vô hạn.
:::

## Các hàm nửa đại số

Một hàm $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ là nửa đại số nếu đồ thị của nó là một tập con nửa đại số của $\mathbb{R}^{n+1}$. Các đa thức là nửa đại số, và các hàm chỉ của các tập nửa đại số cũng như các tổng hữu hạn của các hàm nửa đại số cũng vậy [@attouchbolteredontsoubeyran2010].

::: theorem thm:vrnl-semialgebraic-kl (Tính chất KL của các hàm nửa đại số) {lean="none: Mathlib không có dưới vi phân giới hạn và không có hàm nửa đại số"}
Cho $f \colon \mathbb{R}^n \to (-\infty, +\infty]$ chính thường, nửa liên tục dưới và nửa đại số. Khi đó $f$ có tính chất KL tại mỗi điểm của $\operatorname{dom} \partial_L f$, trong đó $\varphi(s) = c s^{1 - \theta}$ với một $c > 0$ và một $\theta \in [0, 1) \cap \mathbb{Q}$ nào đó.
:::

Định lý này chỉ được phát biểu, ta không chứng minh nó ở đây. Attouch, Bolte, Redont và Soubeyran phát biểu nó trong Mục 4.3 của bài báo của họ, và họ dẫn Bolte, Daniilidis và Lewis cùng một số tác giả khác cho định lý này [@attouchbolteredontsoubeyran2010; @boltedaniilidislewis2007]. Với trường hợp trơn, Attouch, Bolte và Svaiter dẫn Łojasiewicz, và dẫn Kurdyka, người có bài báo xét các hàm định nghĩa được trong các cấu trúc o-minimal [@attouchboltesvaiter2013; @kurdyka1998].

## Bình phương tối thiểu thưa

Cho $A$ là một ma trận $m \times n$, $b \in \mathbb{R}^m$, $h(x) = \frac12 \lVert A x - b \rVert^2$ và $S = \{ x : x \text{ có nhiều nhất } s \text{ thành phần khác không} \}$, một tập đóng. Ta tìm cực tiểu của $f = h + \iota_S$ bằng phương pháp gradient chiếu. Phương pháp này xuất phát từ một $x_0 \in S$ và lấy
$$ x_{k+1} \in P_S(x_k - \gamma \nabla h(x_k)) , \qquad 0 < \gamma < 1/L , $$
trong đó $L$ là giá trị riêng lớn nhất của $A^{\mathsf T} A$ và $P_S(z)$ là tập các điểm của $S$ gần $z$ nhất. Một điểm của $P_S(z)$ giữ lại $s$ thành phần của $z$ có giá trị tuyệt đối lớn nhất. Khi có các giá trị bằng nhau thì có nhiều điểm như vậy, và chọn điểm nào cũng được trong lập luận dưới đây. Attouch, Bolte và Svaiter xét phương pháp này trong Theorem 5.3 của họ [@attouchboltesvaiter2013]. Ta kiểm tra các giả thiết của @thm:vrnl-finite-length.

Điều kiện 1. Điểm $x_{k+1}$ là điểm cực tiểu của $\langle \nabla h(x_k), u - x_k \rangle + \frac{1}{2 \gamma} \lVert u - x_k \rVert^2$ trên $u \in S$, và $u = x_k \in S$ cho giá trị $0$. Trên $S$ ta có $f = h$. Với @thm:cvxf-descent-lemma, vì $\nabla h$ là $L$-Lipschitz,
$$ h(x_{k+1}) \le h(x_k) + \langle \nabla h(x_k), x_{k+1} - x_k \rangle + \frac{L}{2} \lVert x_{k+1} - x_k \rVert^2 \le h(x_k) - a \lVert x_{k+1} - x_k \rVert^2 , $$
với $a = \frac12 (1/\gamma - L) > 0$.

Điều kiện 2. Điểm $x_{k+1}$ là điểm cực tiểu của $\iota_S(u) + \frac{1}{2 \gamma} \lVert u - x_k + \gamma \nabla h(x_k) \rVert^2$. Theo phần 4 của @prop:vrnl-limiting-subgradients (quy tắc Fermat), @lem:vrnl-smooth-sum và phần 3, $-(x_{k+1} - x_k)/\gamma - \nabla h(x_k) \in N_S(x_{k+1})$. Vì $h$ thuộc lớp $C^1$, @lem:vrnl-smooth-sum cho $\partial_L f(x_{k+1}) = \nabla h(x_{k+1}) + N_S(x_{k+1})$, nên
$$ w_{k+1} = \nabla h(x_{k+1}) - \nabla h(x_k) - \frac{x_{k+1} - x_k}{\gamma} \in \partial_L f(x_{k+1}) , \qquad \lVert w_{k+1} \rVert \le \Bigl( L + \frac{1}{\gamma} \Bigr) \lVert x_{k+1} - x_k \rVert . $$
Tính liên tục. Các điểm lặp thuộc tập đóng $S$, nơi $f = h$ liên tục.

Tính bị chặn. Giả sử mọi tập gồm $s$ cột của $A$ đều độc lập tuyến tính. Trên các điểm của $S$ có giá $T$ cho trước, $h(x) \ge \frac12 (\sigma_T \lVert x \rVert - \lVert b \rVert)^2$ khi $\sigma_T \lVert x \rVert \ge \lVert b \rVert$, trong đó $\sigma_T > 0$ là giá trị kỳ dị nhỏ nhất của các cột trong $T$. Vì $h(x_k) \le h(x_0)$ và chỉ có hữu hạn giá, $(x_k)$ bị chặn.

KL. Hàm $h$ là một đa thức và $S$ là một hợp hữu hạn các không gian con tọa độ, nên $f$ là nửa đại số. Attouch, Bolte và Svaiter lưu ý điều này cho hàm đếm $\lVert x \rVert_0$ trong Example 5.4 của họ [@attouchboltesvaiter2013]. Các điểm giới hạn là các điểm tới hạn, nên chúng thuộc $\operatorname{dom} \partial_L f$, và @thm:vrnl-semialgebraic-kl áp dụng được.

Vậy các điểm lặp hội tụ tới một điểm tới hạn của $f$, và đường đi có độ dài hữu hạn. Lấy
$$ A = \begin{pmatrix} 1 & 0.2 & 0 & 0.5 \\ 0 & 1 & 0.3 & -0.4 \\ 0.4 & 0 & 1 & 0.6 \end{pmatrix} , \qquad b = (1, 0.5, -1) , \qquad s = 2 . $$
Hai cột bất kỳ đều độc lập tuyến tính. Ở đây $L = 2.1168$, và ta lấy $\gamma = 0.9/L = 0.425170$, nên $a = L/18 = 0.1176$. Từ $x_0 = 0$, hàm `Sparse` chạy phương pháp này, và `ProjectSparse` giữ chỉ số nhỏ hơn khi có các giá trị bằng nhau.

```go file=examples/C17/variational/variational.go region=sparse
xs := [][]float64{x0}
x := x0
for k := 0; k < steps; k++ {
    _, g := Objective(a, b, x)
    z := make([]float64, len(x))
    for j := range x {
        z[j] = x[j] - gamma*g[j]
    }
    x = ProjectSparse(z, s)
    xs = append(xs, x)
}
```

Giá $\{ 2, 3 \}$ được giữ cố định kể từ bước đầu tiên. Các giá trị $h(x_k)$ là $1.125$, $0.694454$, $0.500119$ với $k = 0, 1, 2$. Sau $200$ bước, $x = (0, 0.975470, -1.048294, 0)$ với $h = 0.338061$, và điểm này là một điểm bất động của phương pháp. Nó là điểm tới hạn, nhưng không phải là điểm cực tiểu toàn cục: với giá $\{ 1, 4 \}$, giá trị nhỏ nhất của $h$ là $0.1875$. Điều kiện 1 đúng ở mọi bước. Đường đi có độ dài $1.433667$, trong khi $\lVert x_{200} - x_0 \rVert = 1.431943$, nên đường đi gần như thẳng.

::: check chk:vrnl-descent
1. Chứng tỏ rằng $f(x) = \lvert x \rvert$ có tính chất KL tại $0$, và tìm $\varphi$.
2. Với phương pháp hạ gradient $x_{k+1} = x_k - \gamma \nabla f(x_k)$ trên một hàm $L$-trơn $f$ với $0 < \gamma < 2/L$, tìm $a$ và $b$ của @thm:vrnl-finite-length.
3. Vì sao chứng minh xét riêng trường hợp $f(x_K) = \tilde f$?
:::
