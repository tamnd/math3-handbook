---
title: "Nhân tử và σ-đại số bất biến"
source: content/N16-ergodic-theory/10-ergodic-decomposition/02-edc-factors.md
source_hash: "35cd5a8f"
translator: agent
reviewed_by: ""
---

Trong chương này $\mathcal{Y}$ là một σ-đại số với $\mathcal{Y} \subseteq \mathcal{B}$. Với hai σ-đại số như vậy, $\mathcal{Y} = \mathcal{Z}$ *sai khác các tập có độ đo không* có nghĩa như sau. Với mỗi tập của một trong hai σ-đại số có một tập của σ-đại số kia sao cho hiệu đối xứng có độ đo $0$. Khi đó $\mathbb{E}[f \mid \mathcal{Y}] = \mathbb{E}[f \mid \mathcal{Z}]$ hầu khắp nơi với mỗi hàm khả tích $f$.

Đặt $T^{-1}\mathcal{Y} = \{ T^{-1}A : A \in \mathcal{Y} \}$. Ta gọi $\mathcal{Y}$ là *bất biến* nếu $T^{-1}\mathcal{Y} = \mathcal{Y}$, sai khác các tập có độ đo không. Đây là một tính chất của cả họ chứ không phải của từng tập trong họ: $\mathcal{B}$ là bất biến với mỗi hệ khả nghịch.

Cho $\pi : X \to Y$ là một [[factor-of-system|ánh xạ nhân tử]] tới một hệ $(Y, \mathcal{C}, \nu, S)$. Trong cả chương $\pi$, $Y$, $\mathcal{C}$, $\nu$ và $S$ có ý nghĩa này. Nhân tử cho σ-đại số $\pi^{-1}\mathcal{C} = \{ \pi^{-1}C : C \in \mathcal{C} \}$. Với tọa độ thứ nhất của xuyến, $\pi^{-1}\mathcal{C}$ gồm các tập $C \times \mathbb{T}$. Với một hệ chuẩn khả nghịch, các nhân tử khả nghịch và các σ-đại số bất biến là như nhau, sai khác các tập có độ đo không.

::: theorem thm:edc-factors (Nhân tử và σ-đại số bất biến)
Cho hệ $(X, \mathcal{B}, \mu, T)$ khả nghịch.

1. Nếu $\pi$ là một ánh xạ nhân tử tới một hệ khả nghịch, thì $\pi^{-1}\mathcal{C}$ là bất biến.
2. Cho hệ này là chuẩn, và cho $\mathcal{Y}$ là bất biến. Khi đó có một không gian mêtric compact $Y$, một phép đồng phôi $S$ của $Y$, một độ đo $\nu$ mà $S$ bảo toàn, và một ánh xạ nhân tử $\pi$ tới $(Y, \nu, S)$. Với ánh xạ này, $\pi^{-1}\mathcal{C} = \mathcal{Y}$, sai khác các tập có độ đo không.
:::

::: proof
*Phần 1.* Cho $\pi$ là hằng ở ngoài tập xác định $X_0$ của nó. Ta có $T^{-1}\pi^{-1}C = \pi^{-1}S^{-1}C$, sai khác một tập có độ đo không, nên $T^{-1}\pi^{-1}\mathcal{C} \subseteq \pi^{-1}\mathcal{C}$, sai khác các tập có độ đo không. Vì $S$ khả nghịch, mỗi $C \in \mathcal{C}$ là $S^{-1}C'$, sai khác một tập có độ đo không, với một $C' \in \mathcal{C}$ nào đó. Vậy $\pi^{-1}C = T^{-1}\pi^{-1}C'$, sai khác một tập có độ đo không.

*Phần 2, ánh xạ.* Không gian $L^2(\mu)$ là khả li: $X$ là một tập con của một không gian mêtric compact $K$, không gian $C(K)$ khả li (@cor:sw-separable), và nó trù mật trong $L^2(\mu)$ (@thm:rmk-cc-dense). Một tập con của một không gian mêtric khả li là khả li. Vậy có các tập $A_1, A_2, \dots$ trong $\mathcal{Y}$ sao cho với mỗi $A \in \mathcal{Y}$ và $\varepsilon > 0$ có một $i$ thỏa mãn $\mu(A \mathbin{\triangle} A_i) < \varepsilon$. Cho $T$ là một song ánh của $X_0$ với $\mu(X_0) = 1$ và có ánh xạ ngược đo được. Với $x \in X_0$ đặt
$$ \pi(x) = \big( 1_{A_i}(T^n x) \big)_{i \in \mathbb{N}, \, n \in \mathbb{Z}} \in Y = \{0, 1\}^{\mathbb{N} \times \mathbb{Z}} . $$ {#eq:edc-factor-map}
Không gian $Y$ là một tích đếm được của các không gian mêtric compact, nên nó compact và là không gian mêtric. Ánh xạ $S$ với $(S\omega)_{i,n} = \omega_{i,n+1}$ là một phép đồng phôi của $Y$. Mỗi tọa độ của $\pi$ đo được, nên $\pi$ đo được. Theo định nghĩa ta có $\pi T = S \pi$ trên $X_0$, và $\nu = \pi_* \mu$ bất biến dưới $S$.

*Phần 2, σ-đại số.* Các tập Borel của $Y$ được sinh bởi các tập $\{ \omega : \omega_{i,n} = 1 \}$. Nghịch ảnh của chúng là các tập $T^{-n}A_i$. Ta có $T^{-1}\mathcal{Y} = \mathcal{Y}$, sai khác các tập có độ đo không, và cả $T$ lẫn $T^{-1}$ chuyển các tập có độ đo không thành các tập có độ đo không. Vậy mỗi $T^{-n}A_i$ với $n \in \mathbb{Z}$ bằng một tập của $\mathcal{Y}$, sai khác một tập có độ đo không. Các tập có tính chất này tạo thành một σ-đại số, nên $\pi^{-1}\mathcal{C} \subseteq \mathcal{Y}$, sai khác các tập có độ đo không.

Để có bao hàm thức còn lại, cho $A \in \mathcal{Y}$. Chọn $i_k$ với $\mu(A \mathbin{\triangle} A_{i_k}) < 2^{-k}$. Theo bổ đề Borel-Cantelli, hầu mọi $x$ chỉ nằm trong hữu hạn hiệu đối xứng này. Vậy $A = \limsup_k A_{i_k}$, sai khác một tập có độ đo không, và tập này thuộc $\pi^{-1}\mathcal{C}$.
:::

::: proposition prop:edc-equivariance (Kỳ vọng có điều kiện và ánh xạ)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ, khả nghịch hoặc không, và cho $f$ khả tích. Khi đó
$$ \mathbb{E}[f \mid \mathcal{Y}] \circ T = \mathbb{E}[f \circ T \mid T^{-1}\mathcal{Y}] \quad \text{hầu khắp nơi.} $$ {#eq:edc-pull}
Nếu $\mathcal{Y}$ bất biến, thì $\mathbb{E}[f \mid \mathcal{Y}] \circ T = \mathbb{E}[f \circ T \mid \mathcal{Y}]$ hầu khắp nơi.
:::

::: proof
Đặt $g = \mathbb{E}[f \mid \mathcal{Y}]$. Hàm $g \circ T$ đo được theo $T^{-1}\mathcal{Y}$. Với $A \in \mathcal{Y}$, tích phân của $g \circ T$ trên $T^{-1}A$ là $\int_A g \, d\mu = \int_A f \, d\mu$, và đây là tích phân của $f \circ T$ trên $T^{-1}A$. Vậy $g \circ T$ có hai tính chất của $\mathbb{E}[f \circ T \mid T^{-1}\mathcal{Y}]$.
:::

Với [[koopman-operator|toán tử Koopman]] $U = U_T$, khẳng định thứ hai nói rằng $U$ giao hoán với phép chiếu của $L^2(\mu)$ lên các hàm của $\mathcal{Y}$. @fig:edc-expectation cho thấy một phép chiếu như vậy.

::: figure fig:edc-expectation {fig=n16-edc-expectation width=0.95 panels=2}
Trái: một hàm $f(x, y)$ trên hình vuông đơn vị, dọc theo năm đường thẳng đứng. Phải: kỳ vọng có điều kiện của nó theo σ-đại số $\mathcal{Y}$ của tọa độ thứ nhất. Trên mỗi đường nó chỉ có một giá trị, đó là trung bình của $f$ trên đường đó.
:::

::: example ex:edc-one-side (Chỉ có bao hàm thức thì chưa đủ)
Cho $T$ là phép dịch trên $\{0, 1\}^{\mathbb{Z}}$ với độ đo của đồng xu cân đối, và cho $\mathcal{Y}$ được sinh bởi các ký hiệu $x_0, x_1, x_2, \dots$. Khi đó $T^{-1}\mathcal{Y}$ được sinh bởi $x_1, x_2, \dots$, một σ-đại số nhỏ hơn. Nhân tử của $\mathcal{Y}$ là phép dịch một phía, và nó không khả nghịch. Lấy $f(x) = x_{-1}$. Ký hiệu này độc lập với $\mathcal{Y}$, nên $\mathbb{E}[f \mid \mathcal{Y}] \circ T = \frac12$. Nhưng $f(Tx) = x_0$ đo được theo $\mathcal{Y}$. Vậy $\mathbb{E}[f \circ T \mid \mathcal{Y}] = x_0$, và khẳng định thứ hai của @prop:edc-equivariance sai. Khẳng định thứ nhất đúng: khi cho trước $x_1, x_2, \dots$, trung bình của $x_0$ là $\frac12$.
:::

::: check chk:edc-factors
1. Nhân tử nào của một hệ chuẩn khả nghịch ứng với $\mathcal{Y} = \{\emptyset, X\}$, và nhân tử nào ứng với $\mathcal{Y} = \mathcal{B}$?
2. Với ánh xạ nhân đôi, $\mathcal{B}$ có bất biến theo nghĩa của mục này không?
3. Cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất với $F(x, y) = (x + \alpha, y + x)$. Tính cả hai vế của $\mathbb{E}[f \mid \mathcal{Y}] \circ F = \mathbb{E}[f \circ F \mid \mathcal{Y}]$ với $f(x, y) = \cos^2 2\pi y$.
:::
