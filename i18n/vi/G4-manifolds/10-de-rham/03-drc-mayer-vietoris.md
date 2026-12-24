---
title: Dãy Mayer-Vietoris
source: content/G4-manifolds/10-de-rham/03-drc-mayer-vietoris.md
source_hash: "0768ef3e"
translator: agent
reviewed_by: ""
---

Đường tròn là hợp của hai cung mở $U$ và $V$. Mỗi cung vi phôi với một khoảng, nên nó không có đối đồng điều ở bậc $1$. Phần giao $U \cap V$ có hai thành phần liên thông. Một dạng đóng trên $S^1$ là khớp trên $U$ và trên $V$, và hai nguyên hàm sai khác một hằng số trên mỗi thành phần liên thông của $U \cap V$. Nếu hai hằng số khác nhau, các nguyên hàm không dán được với nhau. Lớp của dạng chính là hiệu này. Mục này biến lập luận đó thành một dãy khớp, tính các nhóm de Rham của một hợp từ các nhóm de Rham của các mảnh.

## Một dãy khớp ngắn của các dạng

Cho $M = U \cup V$ với $U$ và $V$ mở. Phép thu hẹp cho các ánh xạ tuyến tính
$$ 0 \to \Omega^k(M) \xrightarrow{\ \alpha\ } \Omega^k(U) \oplus \Omega^k(V) \xrightarrow{\ \beta\ } \Omega^k(U \cap V) \to 0 , $$ {#eq:drc-short-exact}
$$ \alpha(\omega) = (\omega|_U, \ \omega|_V), \qquad \beta(\mu, \nu) = \nu|_{U \cap V} - \mu|_{U \cap V} . $$

::: lemma lem:drc-short-exact (Tính khớp) {lean="none: phát biểu dùng đạo hàm ngoài trên đa tạp, mà thư viện này chưa định nghĩa"}
Dãy @eq:drc-short-exact là khớp, và $\alpha$ và $\beta$ giao hoán với $d$.
:::

::: proof
Phép thu hẹp giao hoán với $d$, vì $d$ có tính địa phương. Nếu $\alpha(\omega) = 0$, thì $\omega = 0$ trên $U$ và trên $V$, nên $\omega = 0$. Tiếp theo, $\beta \circ \alpha = 0$. Nếu $\beta(\mu, \nu) = 0$, thì $\mu$ và $\nu$ trùng nhau trên $U \cap V$ và dán thành một dạng $\omega$ trên $M$ với $\alpha(\omega) = (\mu, \nu)$. Vậy dãy khớp tại vị trí giữa. Với vị trí cuối, cho $\{\rho_U, \rho_V\}$ là một phân hoạch đơn vị với $\operatorname{supp} \rho_U \subseteq U$ và $\operatorname{supp} \rho_V \subseteq V$ (@thm:pou-partition-exists). Cho $\sigma \in \Omega^k(U \cap V)$. Dạng $\rho_V \sigma$ bằng $0$ gần mỗi điểm của $U \setminus V$, nên mở rộng bằng $0$ của nó là một dạng trơn trên $U$. Tương tự, $\rho_U \sigma$ mở rộng bằng $0$ lên $V$. Khi đó
$$ \beta(-\rho_V \sigma, \ \rho_U \sigma) = \rho_U \sigma + \rho_V \sigma = \sigma , $$
và $\beta$ là toàn ánh.
:::

Hãy chú ý các chỉ số bắt chéo: hàm $\rho_V$, có giá trong $V$, nhân với $\sigma$ để cho một dạng trên $U$.

## Đồng cấu nối

Cho $\sigma$ là một $k$-dạng đóng trên $U \cap V$. Nâng nó như trong chứng minh: $\beta(-\rho_V\sigma, \rho_U\sigma) = \sigma$. Áp dụng $d$. Cặp $\big( -d(\rho_V\sigma), \ d(\rho_U\sigma) \big)$ có ảnh $d\sigma = 0$ qua $\beta$. Vậy theo tính khớp, nó đến từ một dạng $\omega$ duy nhất trên $M$. Trên $U \cap V$, $d\rho_V = -d\rho_U$ vì $\rho_U + \rho_V = 1$, nên
$$ \omega = \begin{cases} d\rho_U \wedge \sigma & \text{trên } U \cap V , \\ 0 & \text{ngoài } U \cap V . \end{cases} $$ {#eq:drc-connecting}
Thật vậy $d(\rho_U\sigma) = d\rho_U \wedge \sigma$, và $d\rho_U$ bằng $0$ bên ngoài $\operatorname{supp}\rho_U \cap \operatorname{supp}\rho_V \subseteq U \cap V$. Dạng $\omega$ là đóng, vì $\alpha(d\omega) = 0$.

::: definition def:drc-connecting-map (Đồng cấu nối) {lean="none: định nghĩa dùng đối đồng điều de Rham, mà Mathlib không có"}
Đồng cấu nối của phủ $\{U, V\}$ là ánh xạ tuyến tính $\delta \colon H^k(U \cap V) \to H^{k+1}(M)$ cho bởi $\delta[\sigma] = [\omega]$, với $\omega$ là dạng @eq:drc-connecting.
:::

Nó là một trường hợp của đồng cấu nối trong đại số đồng điều (@thm:exsq-long-exact). Lớp $[\omega]$ không phụ thuộc vào các lựa chọn. Mọi phần tử nâng của $\sigma$ sai khác $(-\rho_V\sigma, \rho_U\sigma)$ một lượng $\alpha(\tau)$ với một dạng $\tau$ trên $M$, và điều này làm $\omega$ thay đổi một dạng khớp $d\tau$. Nếu $\sigma = d\lambda$ là khớp, cặp $d(-\rho_V\lambda, \rho_U\lambda)$ là một phần tử nâng của $\sigma$ có $d$ bằng $0$. Khi đó $\omega$ là khớp, và $\delta[\sigma] = 0$.

## Dãy khớp dài

::: theorem thm:drc-mayer-vietoris (Dãy Mayer-Vietoris) {lean="none: phát biểu dùng đối đồng điều de Rham, mà Mathlib không có"}
Cho $M = U \cup V$ với $U$ và $V$ mở. Dãy
$$ \cdots \to H^k(M) \xrightarrow{\ \alpha^*\ } H^k(U) \oplus H^k(V) \xrightarrow{\ \beta^*\ } H^k(U \cap V) \xrightarrow{\ \delta\ } H^{k+1}(M) \xrightarrow{\ \alpha^*\ } \cdots $$ {#eq:drc-mayer-vietoris}
là khớp. Nó bắt đầu bằng $0 \to H^0(M)$, và $\alpha^*$, $\beta^*$ là các ánh xạ cảm sinh bởi $\alpha$ và $\beta$.
:::

Đây là **dãy Mayer-Vietoris**. Các dãy khớp là các dãy của @def:quo-exact-sequence: ảnh của mỗi ánh xạ là hạt nhân của ánh xạ tiếp theo. @fig:drc-staircase vẽ dãy này thành một hình bậc thang, với một nấc cho mỗi bậc.

::: proof
1. Tại $H^k(U) \oplus H^k(V)$. Vì $\beta \circ \alpha = 0$, ảnh của $\alpha^*$ nằm trong hạt nhân của $\beta^*$. Cho $(\mu, \nu)$ đóng với $\beta(\mu, \nu) = d\lambda$ trên $U \cap V$. Viết $\lambda = \beta(\lambda_U, \lambda_V)$ theo @lem:drc-short-exact. Khi đó $(\mu - d\lambda_U, \nu - d\lambda_V)$ đóng và có ảnh $0$ qua $\beta$. Vậy nó là $\alpha(\omega)$ với một dạng đóng $\omega$ trên $M$, và $\alpha^*[\omega] = [(\mu, \nu)]$.
2. Tại $H^k(U \cap V)$. Nếu $\sigma = \beta(\mu, \nu)$ với $\mu, \nu$ đóng, hãy chọn phần tử nâng này. Khi đó $d$ của nó bằng $0$, nên $\omega = 0$ và $\delta[\sigma] = 0$. Ngược lại, cho $\delta[\sigma] = 0$, tức là dạng $\omega$ của @eq:drc-connecting là $d\tau$. Khi đó cặp $(-\rho_V\sigma, \rho_U\sigma) - \alpha(\tau)$ là đóng và ảnh của nó qua $\beta$ là $\sigma$.
3. Tại $H^{k+1}(M)$. Với $\omega$ như trong @eq:drc-connecting, $\alpha(\omega) = d(-\rho_V\sigma, \rho_U\sigma)$ là khớp, nên $\alpha^* \circ \delta = 0$. Ngược lại, cho $\omega$ đóng với $\alpha(\omega) = d(\mu, \nu)$. Khi đó $\sigma = \beta(\mu, \nu)$ có $d\sigma = \beta(\alpha(\omega)) = 0$. Với phần tử nâng $(\mu, \nu)$ của $\sigma$, đồng cấu nối cho lại $\omega$, nên $\delta[\sigma] = [\omega]$.
4. Tại $H^0(M)$. Một hàm trên $M$ bằng $0$ trên $U$ và trên $V$ thì bằng $0$.
:::

::: figure fig:drc-staircase {fig=g4-drc-staircase width=1.0}
Dãy Mayer-Vietoris của $S^2 = U \cup V$, trong đó $U$ và $V$ là mặt cầu bỏ đi cực bắc và bỏ đi cực nam. Mỗi hàng là một bậc, với $H^k(S^2)$, $H^k(U) \oplus H^k(V)$ và $H^k(U \cap V)$, và đồng cấu nối $\delta$ bước xuống hàng tiếp theo. Số chiều được ghi trong các ô. Bước từ $H^1(U \cap V) \cong \mathbb{R}$ đến $H^2(S^2)$ là một đẳng cấu.
:::

## Trở lại đường tròn

Cho $U$ và $V$ là đường tròn bỏ đi điểm $(0, -1)$ và bỏ đi $(0, 1)$. Khi đó $U \cap V = A \sqcup B$, với $A$ là nửa phải mở và $B$ là nửa trái mở, như trong @fig:drc-mayer-vietoris. Mỗi tập $U$ và $V$ là một cung, vi phôi với $\mathbb{R}$, nên đối đồng điều của nó là $\mathbb{R}$ ở bậc $0$ và $0$ ở bậc $1$. Dãy có dạng
$$ 0 \to H^0(S^1) \to \mathbb{R}^2 \xrightarrow{\ \beta^*\ } \mathbb{R}^2 \xrightarrow{\ \delta\ } H^1(S^1) \to 0 . $$
Ánh xạ $\beta^*$ biến cặp hằng số $(a, b)$ thành hàm $b - a$ trên $A$ và trên $B$, nên ảnh của nó là đường chéo, có số chiều $1$. Theo tính khớp, $\delta$ là toàn ánh với hạt nhân có số chiều $1$, và $H^1(S^1) \cong \mathbb{R}^2 / \text{đường chéo} \cong \mathbb{R}$. Điều này phù hợp với @prop:drc-circle.

::: figure fig:drc-mayer-vietoris {fig=g4-drc-mayer-vietoris width=1.0}
Đồng cấu nối của đường tròn. (a) Các cung $U$ và $V$ và phần giao của chúng, với hai thành phần liên thông $A$ ở bên phải và $B$ ở bên trái. (b) Hàm $\rho_U$ của một phân hoạch đơn vị, theo góc. Nó bằng $0$ gần điểm dưới cùng, tăng lên $1$ trong $A$, và giảm về $0$ trong $B$. (c) Dạng $\omega = d\rho_U \wedge \sigma$ với hàm $\sigma$ bằng $1$ trên $A$ và $0$ trên $B$. Nó là một cái bướu trong $A$ có tích phân $1$.
:::

Đồng cấu nối có thể tính được. Cho $\sigma$ bằng $1$ trên $A$ và $0$ trên $B$, một $0$-dạng đóng trên $U \cap V$. Theo @eq:drc-connecting, $\delta[\sigma]$ là lớp của $1$-dạng $d\rho_U$ trên $A$, mở rộng bằng $0$. Hàm $\rho_U$ triệt tiêu gần điểm dưới cùng, điểm mà $U$ không chứa. Vì $\rho_U = 1 - \rho_V$, nó bằng $1$ gần điểm trên cùng, điểm mà $V$ không chứa. Đi ngược chiều kim đồng hồ qua $A$, $\rho_U$ tăng từ $0$ gần đáy lên $1$ gần đỉnh. Vậy
$$ \int_{S^1} \delta[\sigma] = \int_A d\rho_U = 1 - 0 = 1 , $$
và $\delta[\sigma] = \frac{1}{2\pi}[d\theta]$ theo @prop:drc-circle. Một dạng bướu có tích phân $1$ sinh ra $H^1(S^1)$, giống như $d\theta$.

::: check chk:drc-mayer-vietoris
1. Trong ví dụ đường tròn, hãy tìm trực tiếp hạt nhân của $\delta$ trong $H^0(U \cap V) \cong \mathbb{R}^2$.
2. Cho $M = U \sqcup V$ là một hợp rời. Dãy Mayer-Vietoris nói gì?
3. Vì sao chứng minh của @lem:drc-short-exact nhân $\sigma$ với $\rho_V$, chứ không phải với $\rho_U$, để được một dạng trên $U$?
:::
