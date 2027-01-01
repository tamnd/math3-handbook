---
title: "Không gian phân loại"
source: content/G11-characteristic-classes/01-classifying-spaces/08-clsp-classifying-spaces.md
source_hash: "46b3adc3"
translator: agent
reviewed_by: ""
---

Đa tạp Grassmann $\operatorname{Gr}_k(\mathbb{F}^\infty)$ phân loại các phân thớ hạng $k$. Mục này tính các nhóm đồng luân của nó từ các nhóm đồng luân của $\mathrm{O}(k)$ và $\mathrm{U}(k)$, và đặt cho các không gian này tên gọi chuẩn của chúng.

Gọi $V_k(\mathbb{F}^\infty) \subseteq (\mathbb{F}^\infty)^k$ là tập các danh sách trực chuẩn gồm $k$ vectơ, tức là hợp của các $V_k(\mathbb{F}^N)$. Theo @lem:clsp-union-products, $(\mathbb{F}^\infty)^k$ mang tôpô cuối của các không gian $(\mathbb{F}^N)^k$. Mỗi $V_k(\mathbb{F}^N)$ đóng trong $(\mathbb{F}^N)^k$, nên $V_k(\mathbb{F}^\infty)$ là tập đóng và mang tôpô cuối của các $V_k(\mathbb{F}^N)$. Đặt $q(x) = \operatorname{span}(x_1, \dots, x_k)$, và gọi $G(k)$ là $\mathrm{O}(k)$ hoặc $\mathrm{U}(k)$. Gọi $\Gamma$ là quá trình Gram-Schmidt trên không gian $W_k$ của Mục 1.5. Ánh xạ này liên tục trên mỗi $W_k \cap (\mathbb{F}^N)^k$, nên nó liên tục.

::: proposition prop:clsp-frames (Phân thớ các khung) {lean="none: Mathlib có HomotopyGroup và Matrix.unitaryGroup, nhưng không có đa tạp Grassmann như một không gian tôpô"}

1. Không gian $V_k(\mathbb{F}^\infty)$ co rút được, và mọi nhóm đồng luân của nó bằng $0$.
2. Ánh xạ $q \colon V_k(\mathbb{F}^\infty) \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ là một phân thớ với thớ $G(k)$.
3. Không gian $\operatorname{Gr}_k(\mathbb{F}^\infty)$ liên thông đường. Ánh xạ $\partial \colon \pi_1(\operatorname{Gr}_k) \to \pi_0(G(k))$ là một song ánh, và $\partial \colon \pi_i(\operatorname{Gr}_k) \to \pi_{i-1}(G(k))$ là một đẳng cấu khi $i \geq 2$.
:::

::: proof
*Phần 1.* Với $A_t$ của @lem:clsp-odd-even, các ánh xạ $\Gamma(A_t x_1, \dots, A_t x_k)$ nối $x$ với $\mathrm{od}(x)$. Đặt $y = (\mathbf{e}_2, \mathbf{e}_4, \dots, \mathbf{e}_{2k})$. Danh sách $(1 - t) \mathrm{od}(x) + t y$ độc lập tuyến tính, vì $\mathrm{od}(x)$ chỉ dùng các tọa độ lẻ và $y$ chỉ dùng các tọa độ chẵn. Vậy các ánh xạ $\Gamma((1 - t) \mathrm{od}(x) + t y)$ nối $\mathrm{od}(x)$ với $y$. Cả hai phép đồng luân liên tục trên mỗi $V_k(\mathbb{F}^N) \times I$, nên chúng liên tục theo @lem:clsp-union-products.

Bây giờ cho $H$ co rút một không gian $X$, với $H_0 = \mathrm{id}$ và $H_1$ hằng, và cho $g$ đại diện cho một phần tử của $\pi_i(X, x_0)$, $i \geq 1$. Đặt $\Psi(s, t) = H(g(s), t)$ và $p(t) = H(x_0, t)$. Gọi $c$ là tâm của $I^i$ và đặt $r(s) = 2 \lVert s - c \rVert_\infty$. Đặt $\gamma(s) = (c + 2 (s - c), 1)$ khi $r(s) \leq \tfrac12$ và $\gamma(s) = (c + (s - c) / r(s), 2 - 2 r(s))$ khi $r(s) \geq \tfrac12$. Hai công thức trùng nhau tại những nơi $r = \tfrac12$, và $\gamma(s) = (s, 0)$ trên $\partial I^i$. Các ánh xạ $\Psi((1 - u)(s, 0) + u \gamma(s))$ tạo thành một phép đồng luân xuất phát từ $g$ và giữ $\partial I^i$ tại $x_0$. Tại $u = 1$, ánh xạ là $p(\tau(s))$ với $\tau = \min(1, 2 - 2r)$, và $p((1 - v) \tau(s))$ nối nó với $x_0$. Khi $i = 0$, phép đồng luân $H$ nối mỗi điểm với điểm $H_1(X)$.

*Phần 2.* Lấy $U$ và $h \colon U \times Q_1 \to \gamma_k$ như trong chứng minh của @prop:clsp-tautological, với một phẳng $Q_1$ có một khung trực chuẩn $z$. Gọi $w_j(Q)$ là vectơ của $h(Q, z_j)$, và đặt $\sigma = \Gamma(w_1, \dots, w_k)$. Đây là một ánh xạ liên tục $U \to V_k(\mathbb{F}^\infty)$ với $q \sigma = \mathrm{id}$. Ánh xạ $x \mapsto (q(x), (\langle x_j, \sigma_i(q(x)) \rangle)_{i, j})$ từ $q^{-1}(U)$ vào $U \times G(k)$ có nghịch đảo $(Q, a) \mapsto (\sum_i a_{ij} \sigma_i(Q))_j$. Cả hai ánh xạ liên tục theo @lem:clsp-union-products, vì các tổng và các tích vô hướng liên tục trên mỗi tầng. Các ma trận $a$ cho các khung của $Q$ là đúng các phần tử của $G(k)$.

*Phần 3.* Ánh xạ $q$ là toàn ánh, nên $\operatorname{Gr}_k$ liên thông đường theo phần 1. Theo phần 3 của @lem:clsp-lifting-cubes, $q$ là một thớ hóa Serre. Áp dụng @thm:clsp-homotopy-sequence, với một khung $x^0$ làm điểm gốc. Vì các nhóm của $V_k(\mathbb{F}^\infty)$ bằng $0$, tính khớp tại $\pi_{i-1}(G(k))$ làm cho $\partial$ là toàn ánh, và tính khớp tại $\pi_i(\operatorname{Gr}_k)$ cho $\partial^{-1}(0) = 0$. Khi $i \geq 2$, $\partial$ là một đồng cấu, nên nó là đơn ánh. Khi $i = 1$, cho $\partial [f] = \partial [g]$. Các điểm cuối của các phép nâng $\tilde{f}$ và $\tilde{g}$ nằm trong cùng một thành phần liên thông đường của thớ, nên có một đường đi $h$ trong thớ nối chúng. Vòng $\tilde{f} \cdot h \cdot \tilde{g}^{-1}$ đồng luân với ánh xạ hằng, nên ảnh $f \cdot c \cdot g^{-1}$ của nó cũng vậy, trong đó $c$ là hằng. Vậy $[f] = [g]$.
:::

Nhóm $\mathrm{O}(k)$ có hai thành phần liên thông đường $\det = \pm 1$, theo @lem:clsp-groups. Vậy $\pi_1(\operatorname{Gr}_k(\mathbb{R}^\infty))$ có hai phần tử, và nó là $\mathbb{Z}/2$. Nhóm $\pi_1(\operatorname{Gr}_k(\mathbb{C}^\infty))$ bằng $0$. Khi $k = 1$, trường hợp thực là sự kiện của Mục 1.1 rằng $\mathbb{R}P^\infty$ có hai lớp vòng, ở đây cho các vòng có điểm gốc.

Các khung cùng với định hướng của bao tuyến tính của chúng cho một ánh xạ $\tilde{q} \colon V_k(\mathbb{R}^\infty) \to \widetilde{\operatorname{Gr}}_k$. Chứng minh của phần 2, với các khung $\sigma$ và $\sigma'$ trên hai lá như trong Mục 1.4, làm cho $\tilde{q}$ thành một phân thớ với thớ $SO(k)$. Vậy $\pi_1(\widetilde{\operatorname{Gr}}_k) = 0$, và $\pi_i(\widetilde{\operatorname{Gr}}_k) \cong \pi_{i-1}(SO(k))$ khi $i \geq 2$.

::: definition def:clsp-classifying-space (Không gian phân loại) {lean="none: Mathlib có Bundle.Trivialization, và chương này định nghĩa các không gian này là các đa tạp Grassmann"}
Các không gian $BO(k) = \operatorname{Gr}_k(\mathbb{R}^\infty)$, $BSO(k) = \widetilde{\operatorname{Gr}}_k$ và $BU(k) = \operatorname{Gr}_k(\mathbb{C}^\infty)$ là **các không gian phân loại** của các nhóm $\mathrm{O}(k)$, $SO(k)$ và $\mathrm{U}(k)$. Các phân thớ phổ dụng của chúng là $\gamma_k$, $\tilde{\gamma}_k$ và $\gamma_k$.
:::

Theo @thm:clsp-classification, các lớp đồng luân của các ánh xạ từ một không gian Hausdorff paracompact vào các không gian này là các phân thớ hạng $k$ sai khác đẳng cấu, với định hướng trong trường hợp $BSO(k)$. Chẳng hạn $BO(1) = \mathbb{R}P^\infty$ và $BU(1) = \mathbb{C}P^\infty$.

*Tổng.* Với $P \in \operatorname{Gr}_k$ và $Q \in \operatorname{Gr}_l$, đặt $\mu(P, Q) = \mathrm{od}(P) \oplus \mathrm{ev}(Q)$, với $\mathrm{od}$ và $\mathrm{ev}$ lấy từ Mục 1.5. Trên $\operatorname{Gr}_k \times \operatorname{Gr}_l$, đặt $E = \mathrm{pr}_1^* \gamma_k \oplus \mathrm{pr}_2^* \gamma_l$. Ánh xạ $(v, w) \mapsto \mathrm{od}(v) + \mathrm{ev}(w)$ trên $E$ liên tục theo @lem:clsp-odd-even và @lem:clsp-union-products. Nó tuyến tính trên mỗi thớ, và đơn ánh ở đó, vì $\mathrm{od}$ và $\mathrm{ev}$ là đơn ánh với các ảnh trực giao nhau. Theo @lem:clsp-injections, $\mu \colon BO(k) \times BO(l) \to BO(k + l)$ liên tục và $\mu^* \gamma_{k+l} \cong E$. Vậy nếu $f$ và $g$ phân loại $E_1$ và $E_2$ trên $X$, thì $\mu \circ (f, g)$ phân loại $E_1 \oplus E_2$. Điều tương tự đúng với $BU$.

*Phân thớ phức xem như phân thớ thực.* Ánh xạ $\mathbb{C}^\infty \to \mathbb{R}^\infty$ biến $(z_j)$ thành $(\operatorname{Re} z_1, \operatorname{Im} z_1, \operatorname{Re} z_2, \dots)$ là $\mathbb{R}$-tuyến tính và đơn ánh. Theo @lem:clsp-injections, áp dụng với phân thớ thực nền của $\gamma_k$, ánh xạ này cho một ánh xạ $BU(k) \to BO(2k)$, ánh xạ xem một phẳng phức như một phẳng thực có số chiều $2k$. Ánh xạ này phân loại phân thớ thực nền của mỗi phân thớ phức.

Các tên gọi này đến từ một kết quả tổng quát, mà ta chỉ phát biểu, không chứng minh, và không dùng.

::: proposition prop:clsp-milnor (Milnor) {lean="none: Mathlib có IsTopologicalGroup, nhưng không có không gian phân loại của một nhóm tôpô"}
Với mỗi nhóm tôpô $G$, có một phân thớ $G \to EG \to BG$ với $EG$ co rút được.
:::

Hatcher phát biểu kết quả ở dạng này và ghi công cho Milnor [@hatcher2002, Mục 4.3, tr. 409]; bài báo gồm hai phần [@milnor1956a; @milnor1956b]. Ở đây ta không chứng minh nó. Với $G = \mathrm{O}(k)$ và $G = \mathrm{U}(k)$, @prop:clsp-frames cho một phân thớ như vậy, với $EG = V_k(\mathbb{F}^\infty)$ và $BG = \operatorname{Gr}_k(\mathbb{F}^\infty)$.

::: check chk:clsp-classifying-spaces

1. Dùng phần 3 của @prop:clsp-frames để chứng minh rằng $\pi_2(BU(1)) \cong \pi_1(S^1)$.
2. Trong chứng minh của phần 1, vì sao phép đồng luân thứ hai bắt đầu từ $\mathrm{od}(x)$ chứ không từ $x$?
3. Phẳng $\mu(\mathbb{R} \mathbf{e}_1, \mathbb{R} \mathbf{e}_1)$ là phẳng nào?
:::
