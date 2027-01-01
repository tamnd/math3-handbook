---
title: "Định lý phân loại"
source: content/G11-characteristic-classes/01-classifying-spaces/05-clsp-classification.md
source_hash: "28a94d0f"
translator: agent
reviewed_by: ""
---

Một phân thớ $E$ hạng $k$ trên $X$ đặt một phẳng $k$ chiều $E_x$ trên mỗi điểm. Nếu ta đặt được các phẳng này vào một không gian lớn $\mathbb{F}^\infty$ một cách liên tục, ta được một ánh xạ từ $X$ vào đa tạp Grassmann. Mục này chứng minh rằng một ánh xạ như vậy tồn tại, và nó duy nhất sai khác một phép đồng luân.

::: definition def:clsp-classifying-map (Ánh xạ phân loại) {lean="none: Mathlib có Bundle.Pullback, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}
Cho $E$ là một phân thớ hạng $k$ trên $X$. Một **ánh xạ phân loại của phân thớ** $E$ là một ánh xạ $f \colon X \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ với $E \cong f^* \gamma_k$. Phân thớ $\gamma_k$ trên $\operatorname{Gr}_k(\mathbb{F}^\infty)$ là **phân thớ vectơ phổ dụng** hạng $k$.
:::

Gọi $W_k \subseteq (\mathbb{F}^\infty)^k$ là tập các danh sách độc lập tuyến tính gồm $k$ vectơ, và gọi $S \colon W_k \to \operatorname{Gr}_k(\mathbb{F}^\infty)$ là ánh xạ biến một danh sách thành bao tuyến tính của nó. Theo @lem:clsp-union-products, áp dụng $k - 1$ lần, không gian $(\mathbb{F}^\infty)^k$ mang tôpô cuối của các không gian $(\mathbb{F}^N)^k$. Tập $W_k \cap (\mathbb{F}^N)^k$ mở trong $(\mathbb{F}^N)^k$, vì nó được cho bởi một định thức con khác $0$. Vậy $W_k$ là tập mở, và nó mang tôpô cuối của các tập này. Trên mỗi tập đó, $S$ là quá trình Gram-Schmidt theo sau bởi $q$, nên $S$ liên tục.

::: lemma lem:clsp-injections (Ánh xạ vào một không gian lớn) {lean="none: Mathlib có ContinuousLinearMap, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}
Cho $E$ là một phân thớ hạng $k$ trên $X$, và cho $g \colon E \to \mathbb{F}^\infty$ là một ánh xạ liên tục, tuyến tính và đơn ánh trên mỗi thớ. Khi đó $f(x) = g(E_x)$ là một ánh xạ liên tục $X \to \operatorname{Gr}_k(\mathbb{F}^\infty)$, và $e \mapsto (p(e), (f(p(e)), g(e)))$ là một đẳng cấu $E \to f^* \gamma_k$. Ngược lại, mỗi đẳng cấu $E \cong f^* \gamma_k$, theo sau bởi ánh xạ $(x, (Q, v)) \mapsto v$, là một ánh xạ $g$ như vậy.
:::

::: proof
Gần một điểm, cho $s_1, \dots, s_k$ là một khung của $E$ trên một tập mở $U$. Trên $U$ ta có $f = S \circ (g s_1, \dots, g s_k)$, nên $f$ liên tục. Ánh xạ $E \to f^* \gamma_k$ liên tục, vì $\gamma_k$ là một không gian con của $\operatorname{Gr}_k(\mathbb{F}^\infty) \times \mathbb{F}^\infty$ theo @prop:clsp-tautological. Nó là một đẳng cấu tuyến tính trên mỗi thớ, nên nó là một đẳng cấu theo @lem:vbd-fibrewise-iso, vì chứng minh của bổ đề đó đúng nguyên văn ở đây. Chiều ngược lại đúng vì ánh xạ $(x, (Q, v)) \mapsto v$ liên tục và là ánh xạ đồng nhất từ thớ $Q$ lên $Q \subseteq \mathbb{F}^\infty$.
:::

Định nghĩa các ánh xạ tuyến tính $\mathrm{od}, \mathrm{ev} \colon \mathbb{F}^\infty \to \mathbb{F}^\infty$ bởi
$$ \mathrm{od}(x) = (x_1, 0, x_2, 0, x_3, \dots) , \qquad \mathrm{ev}(x) = (0, x_1, 0, x_2, 0, \dots) , $$
và với $t \in I$, đặt $A_t = (1 - t) \mathrm{id} + t \, \mathrm{od}$ và $B_t = (1 - t) \mathrm{id} + t \, \mathrm{ev}$.

::: lemma lem:clsp-odd-even (Chuyển sang các tọa độ lẻ và các tọa độ chẵn) {lean="none: Mathlib có LinearMap.ker, nhưng không có các ánh xạ này"}
Với mỗi $t \in I$, các ánh xạ $A_t$ và $B_t$ là tuyến tính và đơn ánh. Các ánh xạ $(x, t) \mapsto A_t x$ và $(x, t) \mapsto B_t x$ từ $\mathbb{F}^\infty \times I$ vào $\mathbb{F}^\infty$ là liên tục, và chúng biến $\mathbb{F}^N \times I$ vào $\mathbb{F}^{2N}$.
:::

::: proof
Các ánh xạ này tuyến tính, vì mỗi tọa độ là tuyến tính. Cho $x \neq 0$, và gọi $m$ là chỉ số lớn nhất với $x_m \neq 0$. Nếu $m = 1$, thì $(A_t x)_1 = (1 - t) x_1 + t x_1 = x_1 \neq 0$. Nếu $m \geq 2$, thì $2m - 1 > m$, nên $x_{2m-1} = 0$ và $(A_t x)_{2m - 1} = t x_m$. Số này khác $0$ khi $t > 0$, và $A_0 = \mathrm{id}$. Tương tự, $(B_t x)_{2m} = t x_m$ khi $t > 0$, vì $2m > m$. Ảnh của $\mathbb{F}^N \times I$ nằm trong $\mathbb{F}^{2N}$, và trên $\mathbb{F}^N \times I$ các ánh xạ này là đa thức. Theo @lem:clsp-union-products, với dãy hằng $I$, không gian $\mathbb{F}^\infty \times I$ mang tôpô cuối của các tập $\mathbb{F}^N \times I$. Vậy các ánh xạ này liên tục.
:::

::: theorem thm:clsp-classification (Phân loại các phân thớ vectơ) {lean="none: Mathlib có Bundle.Pullback và ContinuousMap.Homotopic, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}
Cho $X$ là một không gian paracompact và Hausdorff.

1. Ánh xạ $[f] \mapsto f^* \gamma_k$ là một song ánh từ $[X, \operatorname{Gr}_k(\mathbb{F}^\infty)]$ lên $\operatorname{Vect}_k(X)$.
2. Ánh xạ $[f] \mapsto f^* \tilde{\gamma}_k$ là một song ánh từ $[X, \widetilde{\operatorname{Gr}}_k]$ lên tập các phân thớ thực có định hướng hạng $k$ trên $X$, sai khác các đẳng cấu bảo toàn định hướng.
:::

::: proof
*Kế hoạch.* Theo @lem:clsp-injections, ta chỉ cần dựng các ánh xạ $g$ đơn ánh trên các thớ, và nối hai ánh xạ như vậy qua các ánh xạ cùng loại. Các tọa độ lẻ và chẵn của @lem:clsp-odd-even thực hiện việc nối này.

*Ánh xạ được định nghĩa tốt.* Các ánh xạ đồng luân cho các phân thớ kéo lùi đẳng cấu, theo @cor:clsp-homotopy-equivalence.

*Toàn ánh.* Cho $E$ là một phân thớ hạng $k$ trên $X$. Áp dụng bước 3 của chứng minh của @thm:clsp-homotopy cho phủ của $X$ bởi các tập mở mà trên đó $E$ tầm thường. Ta được các tập mở $V_1, V_2, \dots$ phủ $X$, với các tầm thường hóa $h_i \colon E|_{V_i} \to V_i \times \mathbb{F}^k$. Cho $(\varphi_i)$ là một phân hoạch đơn vị phụ thuộc phủ $(V_i)$ (@thm:metz-partition), và gọi $\bar{h}_i \colon E|_{V_i} \to \mathbb{F}^k$ là thành phần thứ hai của $h_i$. Ánh xạ bằng $\varphi_i \bar{h}_i$ trên $E|_{V_i}$ và bằng $0$ trên phần của $E$ nằm trên $X \setminus \operatorname{supp} \varphi_i$, là liên tục trên $E$. Đặt
$$ g(e) = \big( \varphi_1 \bar{h}_1(e), \ \varphi_2 \bar{h}_2(e), \ \dots \big) \in (\mathbb{F}^k)^\infty = \mathbb{F}^\infty . $$
Mỗi điểm có một lân cận chỉ gặp hữu hạn giá. Trên lân cận đó, $g$ lấy giá trị trong một $\mathbb{F}^{kn}$ nào đó và liên tục ở đó, nên $g$ liên tục. Trên $E_x$, có một $\varphi_i(x)$ dương, và khi đó $\varphi_i \bar{h}_i$ là đơn ánh trên $E_x$. Vậy $g$ là đơn ánh trên mỗi thớ, và @lem:clsp-injections cho một ánh xạ $f$ với $E \cong f^* \gamma_k$.

*Đơn ánh.* Cho $f_0^* \gamma_k \cong f_1^* \gamma_k$, và gọi phân thớ này là $E$. Theo @lem:clsp-injections, ta được $g_0, g_1 \colon E \to \mathbb{F}^\infty$, đơn ánh trên các thớ, với $g_j(E_x) = f_j(x)$. Gọi $\pi \colon E \times I \to E$ là phép chiếu, và xem $E \times I$ là một phân thớ trên $X \times I$. Ba ánh xạ
$$ A_t g_0 , \qquad (1 - t) \, \mathrm{od} \, g_0 + t \, \mathrm{ev} \, g_1 , \qquad B_{1-t} \, g_1 $$
liên tục trên $E \times I$ theo @lem:clsp-odd-even và @lem:clsp-union-products, và đơn ánh trên mỗi thớ $E_x \times \{ t \}$. Với ánh xạ ở giữa, $\mathrm{od}$ và $\mathrm{ev}$ dùng hai tập tọa độ rời nhau, nên một vectơ trong hạt nhân thỏa mãn $(1 - t) \mathrm{od} \, g_0(e) = 0$ và $t \, \mathrm{ev} \, g_1(e) = 0$, và do đó $e = 0$. Theo @lem:clsp-injections, áp dụng với phân thớ $E \times I$, mỗi ánh xạ cho một phép đồng luân $X \times I \to \operatorname{Gr}_k(\mathbb{F}^\infty)$. Các phép đồng luân này nối $f_0$ với $x \mapsto \mathrm{od} f_0(x)$, rồi với $x \mapsto \mathrm{ev} f_1(x)$, rồi với $f_1$.

*Phần 2.* Với một phân thớ có định hướng, ánh xạ $f$ biến $x$ thành $g(E_x)$ với định hướng của $E_x$. Gọi $\widetilde{S}$ là ánh xạ biến một danh sách độc lập tuyến tính thành bao tuyến tính của nó, với định hướng cho bởi danh sách. Ánh xạ này liên tục theo lập luận cho $S$, với $\tilde{q}$ thay cho $q$. Trên một khung có định hướng $s_1, \dots, s_k$, ta có $f = \widetilde{S} \circ (g s_1, \dots, g s_k)$, và đẳng cấu $E \to f^* \tilde{\gamma}_k$ bảo toàn định hướng. Ba phép đồng luân mang theo định hướng của các thớ, và phần 3 của @thm:clsp-homotopy cho thấy các ánh xạ đồng luân cho các phân thớ kéo lùi có một đẳng cấu bảo toàn định hướng.
:::

::: corollary cor:clsp-compact (Không gian đáy compact) {lean="none: Mathlib có CompactSpace, nhưng không có đa tạp Grassmann cùng với phân thớ tự nhiên của nó"}
Cho $X$ là một không gian compact và Hausdorff, và cho $E$ là một phân thớ hạng $k$ trên $X$.

1. Có một số $N$ và một ánh xạ $f \colon X \to \operatorname{Gr}_k(\mathbb{F}^N)$ với $E \cong f^* \gamma_k(\mathbb{F}^N)$.
2. Nếu $f_0, f_1 \colon X \to \operatorname{Gr}_k(\mathbb{F}^N)$ có các phân thớ kéo lùi của $\gamma_k(\mathbb{F}^N)$ đẳng cấu với nhau, thì $f_0$ và $f_1$ đồng luân như các ánh xạ vào $\operatorname{Gr}_k(\mathbb{F}^{2N})$.
:::

::: proof
Để chứng minh phần 1, hữu hạn tập $V_1, \dots, V_n$ có tầm thường hóa phủ $X$, và @thm:metz-partition, áp dụng với phủ hữu hạn này, cho một phân hoạch đơn vị hữu hạn. Ánh xạ $g$ của chứng minh trên lấy giá trị trong $\mathbb{F}^{kn}$, nên $f$ lấy giá trị trong $\operatorname{Gr}_k(\mathbb{F}^{kn})$. Để chứng minh phần 2, các ánh xạ $g_0$ và $g_1$ lấy giá trị trong $\mathbb{F}^N$, và theo @lem:clsp-odd-even, ba phép đồng luân lấy giá trị trong $\mathbb{F}^{2N}$. Thu hẹp của ánh xạ $S$ lên $(\mathbb{F}^{2N})^k$ là một ánh xạ liên tục vào $\operatorname{Gr}_k(\mathbb{F}^{2N})$.
:::

::: example ex:clsp-gauss (Ánh xạ Gauss)
Cho $M \subseteq \mathbb{R}^N$ là một đa tạp con trơn có số chiều $n$. *Ánh xạ Gauss* $x \mapsto T_x M$ từ $M$ vào $\operatorname{Gr}_n(\mathbb{R}^N)$ là một ánh xạ phân loại của $TM$, vì $TM = \{ (x, v) : v \in T_x M \}$ là phân thớ kéo lùi của $\gamma_n(\mathbb{R}^N)$ theo ánh xạ này. @fig:clsp-gauss vẽ hai trường hợp trong $\mathbb{R}^3$. Với mặt cầu $S^2$, ánh xạ Gauss là $x \mapsto x^\perp$. Với mặt xuyến tròn xoay
$$ \big( (2 + \cos v) \cos u , \ (2 + \cos v) \sin u , \ \sin v \big) $$
pháp vectơ đơn vị hướng ra ngoài là $n(u, v) = (\cos v \cos u, \cos v \sin u, \sin v)$, và ánh xạ Gauss là $x \mapsto n(x)^\perp$. Ánh xạ $n$ biến phần ngoài, nơi $\cos v > 0$, song ánh lên $S^2$ bỏ đi hai cực, và biến phần trong, nơi $\cos v < 0$, cũng như vậy. Hai trường $\partial / \partial u$ và $\partial / \partial v$ tạo thành một khung của phân thớ tiếp xúc của mặt xuyến, nên phân thớ này tầm thường theo @thm:vbd-frame-trivial. Theo @cor:clsp-compact, ánh xạ Gauss của nó đồng luân với một ánh xạ hằng trong $\operatorname{Gr}_2(\mathbb{R}^6)$. Mục 1.6 chứng minh rằng $TS^2$ không tầm thường, nên ánh xạ Gauss của $S^2$ không đồng luân với một ánh xạ hằng trong bất kỳ $\operatorname{Gr}_2(\mathbb{R}^N)$ nào.
:::

::: figure fig:clsp-gauss {fig=g11-clsp-gauss width=0.97}
Các ánh xạ Gauss. (a) Mặt cầu $S^2$, với mặt phẳng tiếp xúc tại một điểm $x$ và pháp vectơ $x$. Ánh xạ Gauss biến $x$ thành phẳng $x^\perp$ đi qua $0$. (b) Một lát cắt của mặt xuyến tròn xoay qua trục của nó. Một điểm ngoài và một điểm trong có cùng pháp vectơ $n$, nên có cùng mặt phẳng tiếp xúc $n^\perp$.
:::

Bây giờ các lớp trong đối đồng điều của $\operatorname{Gr}_k$ trở thành các bất biến của mọi phân thớ. Cố định một nhóm abel hệ số $\Lambda$, chẳng hạn $\mathbb{Z}$ hoặc $\mathbb{Z}/2$, một bậc $n$, và đối đồng điều kỳ dị của @def:coh-cohomology. Một lớp đặc trưng $c$ hạng $k$ và bậc $n$ gán cho mỗi phân thớ $E$ hạng $k$ trên một đáy tốt $X$ theo @def:clsp-base một lớp $c(E) \in H^n(X; \Lambda)$. Nó phải thỏa mãn $c(E) = c(E')$ nếu $E \cong E'$, và $c(h^* E) = h^* c(E)$ với mỗi ánh xạ $h \colon X' \to X$ giữa các đáy tốt.

::: proposition prop:clsp-classes-yoneda (Các lớp đặc trưng là các lớp của đa tạp Grassmann) {lean="none: Mathlib có CategoryTheory.yoneda, nhưng không có đối đồng điều kỳ dị của các đa tạp Grassmann"}
Ánh xạ $c \mapsto c(\gamma_k)$ là một song ánh từ tập các lớp đặc trưng hạng $k$ và bậc $n$ với hệ số trong $\Lambda$ lên $H^n(\operatorname{Gr}_k; \Lambda)$. Điều tương tự đúng với các phân thớ có định hướng và $\widetilde{\operatorname{Gr}}_k$.
:::

::: proof
Không gian $\operatorname{Gr}_k$ là một phức CW, nên nó là một đáy tốt theo @thm:clsp-schubert. Điều tương tự đúng với $\widetilde{\operatorname{Gr}}_k$. Nếu $f$ là một ánh xạ phân loại của $E$, thì $c(E) = c(f^* \gamma_k) = f^* c(\gamma_k)$, nên $c$ được xác định bởi $c(\gamma_k)$. Ngược lại, cho $a \in H^*(\operatorname{Gr}_k; \Lambda)$, và đặt $c(E) = f^* a$ với một ánh xạ phân loại $f$ của $E$. Theo @thm:clsp-classification, hai ánh xạ phân loại thì đồng luân, nên chúng cho cùng một lớp theo phần 1 của @thm:coh-cohomology-axioms, và các phân thớ đẳng cấu có cùng các ánh xạ phân loại. Nếu $f$ phân loại $E$, thì $f h$ phân loại $h^* E$, nên $c(h^* E) = h^* f^* a = h^* c(E)$. Ánh xạ đồng nhất phân loại $\gamma_k$, nên $c(\gamma_k) = a$.
:::

::: check chk:clsp-classification

1. Cho một ánh xạ $g \colon \gamma_1(\mathbb{R}^2) \to \mathbb{R}^\infty$, đơn ánh trên các thớ, khác phép bao hàm, và cho ánh xạ phân loại mà nó sinh ra.
2. Vì sao $A_t$ đơn ánh với $t = \tfrac12$ trên vectơ $x = (1, -1, 0, 0, \dots)$? Tính $A_{1/2} x$.
3. Trên một điểm, @thm:clsp-classification nói gì về $\operatorname{Gr}_k(\mathbb{F}^\infty)$?
:::
