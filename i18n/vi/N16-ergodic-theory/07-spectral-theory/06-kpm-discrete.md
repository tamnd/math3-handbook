---
title: "Các hệ có một cơ sở gồm các hàm riêng"
source: content/N16-ergodic-theory/07-spectral-theory/06-kpm-discrete.md
source_hash: "663c9348"
translator: agent
reviewed_by: ""
---

Với một phép quay vô tỉ, các sóng là một cơ sở gồm các hàm riêng. Bây giờ ta tìm mọi hệ ergodic có một cơ sở như vậy.

::: definition def:kpm-discrete (Phổ rời rạc)
Một hệ có **phổ rời rạc** nếu bao tuyến tính của các hàm riêng của nó trù mật trong $L^2(\mu)$.
:::

Các hàm riêng của các trị riêng khác nhau trực giao với nhau, nên khi đó $L^2(\mu)$ có một cơ sở trực chuẩn gồm các hàm riêng. Cho hệ là ergodic. Theo @prop:wmx-eigenvalue-group các trị riêng tạo thành một nhóm $\Lambda$, mỗi không gian riêng có số chiều $1$, và mỗi hàm riêng có môđun là hằng số. Nếu $L^2(\mu)$ khả li, thì $\Lambda$ đếm được.

::: theorem thm:kpm-halmos-von-neumann (Halmos và von Neumann)
Cho hai hệ ergodic trên các không gian chuẩn có phổ rời rạc. Chúng đẳng cấu sai khác các tập không khi và chỉ khi chúng có cùng các trị riêng. Mỗi hệ như vậy đẳng cấu sai khác các tập không với một phép quay $R_a$ của một nhóm mêtric compact abel với độ đo Haar của nó.
:::

Ta không giả sử các hệ là khả nghịch, nhưng định lý nói rằng chúng khả nghịch. Chứng minh dựng nhóm này từ $\Lambda$. Trước hết ta chọn các hàm riêng nhân với nhau giống như các trị riêng.

::: lemma lem:kpm-choice (Các hàm riêng nhân được với nhau)
Cho một hệ ergodic có nhóm các trị riêng $\Lambda$ đếm được. Có các hàm riêng $g_\lambda$ với $\lambda \in \Lambda$, nhận các giá trị có môđun $1$ và thỏa mãn
$$ g_\lambda \circ T = \lambda g_\lambda , \qquad g_\lambda g_\kappa = g_{\lambda\kappa} \qquad \text{hầu khắp nơi, với mọi } \lambda, \kappa \in \Lambda . $$ {#eq:kpm-choice}
:::

::: proof
Chọn một hàm riêng $f_\lambda$ cho mỗi $\lambda$. Ta có thể giả sử $\lvert f_\lambda \rvert = 1$ khắp nơi, sau khi thay đổi hàm trên một tập có độ đo không và chia cho một hằng số. Hàm $f_\lambda f_\kappa$ là một hàm riêng của $\lambda\kappa$. Trị riêng này là đơn, nên $f_\lambda f_\kappa = c(\lambda, \kappa) f_{\lambda\kappa}$ hầu khắp nơi với một hằng số $c(\lambda, \kappa)$. Chỉ có đếm được cặp như vậy, nên có một điểm $x_0$ thỏa mãn mọi phương trình này. Đặt $g_\lambda = f_\lambda / f_\lambda(x_0)$. Chia phương trình cho giá trị của nó tại $x_0$, ta được $g_\lambda g_\kappa = g_{\lambda\kappa}$ hầu khắp nơi.
:::

*Nhóm.* Đặt $\mathbb{S}^1 = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$, và gọi $G_\Lambda$ là tập mọi đồng cấu $y : \Lambda \to \mathbb{S}^1$. Đó là một nhóm với tích $(yz)(\lambda) = y(\lambda)z(\lambda)$. Các phương trình $y(\lambda\kappa) = y(\lambda)y(\kappa)$ xác định một tập con đóng của tích $(\mathbb{S}^1)^\Lambda$ của đếm được đường tròn. Tích này compact (@thm:tych-tychonoff) và mêtric hóa được (@thm:metz-countable-product). Vậy $G_\Lambda$ là một nhóm mêtric compact abel. Ánh xạ bao hàm $\lambda \mapsto \lambda$ là một phần tử của nó, và ta gọi phần tử này là $a$.

::: lemma lem:kpm-map (Ánh xạ tới nhóm)
Trong tình huống của @lem:kpm-choice, ánh xạ $\theta(x) = (g_\lambda(x))_{\lambda \in \Lambda}$ là một ánh xạ nhân tử tới phép quay $R_a$ của $G_\Lambda$ với một độ đo Haar $\nu$. Phép quay $R_a$ là ergodic duy nhất.
:::

::: proof
Gọi $X'$ là tập các điểm $x$ sao cho các phương trình @eq:kpm-choice đúng tại $T^nx$ với mọi $n \ge 0$, mọi $\lambda$ và mọi $\kappa$. Nó có độ đo $1$, và $TX' \subseteq X'$. Với $x \in X'$ danh sách $\theta(x)$ là một đồng cấu, và $\theta(Tx) = (\lambda g_\lambda(x))_\lambda = a \, \theta(x)$. Ánh xạ $\theta$ đo được vì các tọa độ của nó đo được. Đặt $\nu = \theta_*\mu$. Khi đó $\theta$ là một ánh xạ nhân tử từ $T$ tới $R_a$ với độ đo $\nu$.

Với $\lambda \in \Lambda$ đặt $\chi_\lambda(y) = y(\lambda)$, một hàm liên tục trên $G_\Lambda$. Gọi $E$ là bao tuyến tính của các hàm này. Nó chứa $\chi_1 = 1$ và đóng với phép lấy tích và phép lấy liên hợp, vì $\chi_\lambda \chi_\kappa = \chi_{\lambda\kappa}$ và $\overline{\chi_\lambda} = \chi_{\lambda^{-1}}$. Nó tách các điểm của $G_\Lambda$. Theo @thm:sw-complex không gian $E$ trù mật trong $C(G_\Lambda)$.

Với $\lambda \ne 1$ ta có $\int \chi_\lambda \, d\nu = \int g_\lambda \, d\mu = 0$, vì $g_\lambda$ trực giao với các hằng số. Với $b \in G_\Lambda$ ta cũng có $\int \chi_\lambda(by) \, d\nu(y) = b(\lambda) \int \chi_\lambda \, d\nu = 0$. Vậy phép tịnh tiến theo $b$ không làm thay đổi tích phân của hàm nào trong $E$, và theo tính trù mật và @thm:rmk-riesz nó bảo toàn $\nu$. Phép quay $R_a$ là ergodic đối với $\nu$, vì nó là một nhân tử của một hệ ergodic. Vậy ta áp dụng được @thm:uqe-group-rotation: $R_a$ là ergodic duy nhất, và $\nu$ là độ đo Haar.
:::

::: proof (của @thm:kpm-halmos-von-neumann)
Không gian $L^2(\mu)$ khả li, nên $\Lambda$ đếm được và $\theta$ tồn tại.

*Đơn ánh.* Ánh xạ $F \mapsto F \circ \theta$ là một phép đẳng cự từ $L^2(\nu)$ đến $L^2(\mu)$. Ảnh của nó đóng và chứa mỗi $g_\lambda = \chi_\lambda \circ \theta$, nên ảnh đó là $L^2(\mu)$. Cho $B_1, B_2, \dots$ là các tập Borel tách các điểm của $X$. Với mỗi $n$ có một hàm Borel $F_n$ trên $G_\Lambda$ với $F_n \circ \theta = 1_{B_n}$ hầu khắp nơi. Gọi $X_0 \subseteq X'$ là tập mà trên đó mọi phương trình này đúng. Nếu $\theta(x) = \theta(x')$ với $x, x' \in X_0$, thì $x$ và $x'$ nằm trong cùng những tập $B_n$, nên $x = x'$.

*Ánh xạ ngược.* Theo @lem:mps-inverse có một tập Borel $X_1 \subseteq X_0$ có độ đo $1$ sao cho $\theta(X_1)$ là một tập Borel và $\theta^{-1}$ đo được trên nó. Đặt $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$. Tập $Y_2 = \theta(X_2)$ là một tập Borel vì nó là một nghịch ảnh qua $\theta^{-1}$, và $\nu(Y_2) = 1$ vì $\theta^{-1}(Y_2) \supseteq X_2$. Ta cũng có $aY_2 = \theta(TX_2) \subseteq Y_2$. Vậy $\theta : X_2 \to Y_2$ là một đẳng cấu sai khác các tập không theo nghĩa của @eq:kpm-isomorphic.

*Hai hệ.* Các hệ đẳng cấu có cùng các trị riêng theo @prop:kpm-spectral-properties. Ngược lại, cho cả hai hệ có nhóm $\Lambda$. Phép quay $R_a$ của $G_\Lambda$ chỉ phụ thuộc vào $\Lambda$. Theo @lem:kpm-map điều này cũng đúng với $\nu$, vì $\nu$ là độ đo xác suất bất biến duy nhất của phép quay. Gọi $\theta : X_2 \to Y_2$ và $\theta' : X_2' \to Y_2'$ là các ánh xạ của hai hệ. Tập $Y = Y_2 \cap Y_2'$ có độ đo $1$ và $aY \subseteq Y$. Vậy $(\theta')^{-1} \circ \theta$ là một đẳng cấu từ $\theta^{-1}(Y)$ đến $(\theta')^{-1}(Y)$.
:::

Vậy với các hệ chuẩn ergodic có phổ rời rạc, toán tử biết mọi điều. Với các phép dịch trong @pit:kpm-spectral thì không như vậy.

::: example ex:kpm-discrete (Những hệ nào có phổ rời rạc)
1. Một phép quay vô tỉ có $\Lambda = \{ e^{2\pi i n\alpha} : n \in \mathbb{Z} \}$. Một đồng cấu $y$ của $\Lambda$ được cho bởi $y(e^{2\pi i\alpha}) \in \mathbb{S}^1$, và đây có thể là số bất kỳ trong $\mathbb{S}^1$. Vậy $G_\Lambda$ là đường tròn, và $\theta$ là sóng $e_1$.
2. Phép quay của $\mathbb{T}^2$ theo $(\alpha, \beta)$ với $1, \alpha, \beta$ độc lập tuyến tính trên $\mathbb{Q}$ là ergodic (@ex:uqe-torus). Các trị riêng của nó là các số $e^{2\pi i(k\alpha + l\beta)}$ với $k, l \in \mathbb{Z}$. Chúng trù mật trong đường tròn (@fig:kpm-group). Từ “rời rạc” nói về các độ đo $\sigma_f$, vì chúng là các tổng của các khối lượng điểm.
3. Máy đếm cộng một có nhớ trong cơ số $2$ có các trị riêng là các căn của đơn vị có cấp $2^k$ (@exr:kpm-odometer).
4. Ánh xạ nhân đôi, các phép dịch Bernoulli và ánh xạ con mèo đều trộn yếu. Các hàm riêng của chúng là hằng số, nên chúng không có phổ rời rạc.
:::

::: figure fig:kpm-group {fig=n16-kpm-group width=0.95}
Các trị riêng $e^{2\pi i(k\alpha + l\beta)}$ của phép quay của $\mathbb{T}^2$ theo $(\alpha, \beta) = (\sqrt2, \sqrt3)$. Trái: các cặp $(k, l)$ với $\lvert k \rvert, \lvert l \rvert \le 3$. Phải: $49$ trị riêng trên đường tròn. Một điểm được đánh dấu là tích của hai điểm kia: $(2, 1) + (-1, 1) = (1, 2)$.
:::

::: check chk:kpm-discrete
1. Chứng minh rằng $T$ và $T^{-1}$ đẳng cấu sai khác các tập không nếu $T$ là ergodic trên một không gian chuẩn và có phổ rời rạc.
2. Nhóm nào ứng với hệ tuần hoàn trên $q$ điểm với các trọng số bằng nhau?
3. Chứng minh này dùng điều kiện không gian là chuẩn ở đâu?
:::
