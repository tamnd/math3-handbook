---
title: "Điều mà w_1 và w_2 cho biết"
source: content/G11-characteristic-classes/02-stiefel-whitney/07-swhc-low.md
source_hash: "76bc7302"
translator: agent
reviewed_by: ""
---

Hai lớp đầu tiên có một ý nghĩa mà ta nhìn thấy được. Như trong Mục 2.1, lớp $w_1$ cho biết các thớ bị lật dọc theo những vòng nào. Nó xác định một phân thớ đường, và nó bằng $0$ khi và chỉ khi phân thớ định hướng được. Lớp $w_2$ của một phân thớ có định hướng cho biết phân thớ có tầm thường trên khung $2$ chiều của một phức CW hay không. Mục này chứng minh ba sự kiện đó.

## Phân thớ đường

Cho $L$ là một phân thớ đường trên $X$ có một mêtric, và gọi $S(L)$ là tập các vectơ đơn vị của nó, với ánh xạ $p \colon S(L) \to X$. Một phép tầm thường hóa đẳng cự $L_U \cong U \times \mathbb{R}$ biến $S(L)_U$ lên $U \times \{ \pm 1 \}$. Vậy $p$ là một ánh xạ phủ hai lá (@def:covr-covering). Cho $\omega$ là một vòng tại $x_0$, và cho $v \in S(L)$ nằm trên $x_0$. Theo @cor:covr-path-lifting, vòng $\omega$ có đúng một phép nâng $\tilde{\omega}$ với $\tilde{\omega}(0) = v$, và $\tilde{\omega}(1) = \pm v$. Đặt $\mu_L(\omega) = 0$ nếu $\tilde{\omega}(1) = v$, và $\mu_L(\omega) = 1$ nếu $\tilde{\omega}(1) = -v$.

::: lemma lem:swhc-monodromy (Sự lật dọc theo các vòng) {lean="none: Mathlib có ánh xạ phủ, nhưng không có phát biểu này về phân thớ đường"}
Cho $X$ liên thông đường, với một điểm gốc $x_0$.

1. Ánh xạ $\mu_L$ là một đồng cấu $\pi_1(X, x_0) \to \mathbb{Z}/2$. Nó không phụ thuộc vào mêtric, và các phân thớ đường đẳng cấu có cùng một đồng cấu.
2. Với một ánh xạ $f \colon (Y, y_0) \to (X, x_0)$ trong đó $Y$ liên thông đường, ta có $\mu_{f^* L} = \mu_L \circ f_*$.
3. Với các phân thớ đường $L$ và $L'$ trên $X$, ta có $\mu_{L \otimes L'} = \mu_{\operatorname{Hom}(L, L')} = \mu_L + \mu_{L'}$.
:::

::: proof

1. Theo tính duy nhất, đường $-\tilde{\omega}$ là phép nâng xuất phát từ $-v$, nên cách chọn $v$ không quan trọng. Theo @cor:covr-path-homotopy, các vòng đồng luân cho cùng một giá trị. Phép nâng của một tích $\omega * \omega'$ là $\tilde{\omega}$ theo sau bởi phép nâng của $\omega'$ xuất phát từ $\pm v$, và các dấu nhân với nhau. Vậy $\mu_L$ là một đồng cấu. Một đẳng cấu $\phi \colon L \to L'$ cho ánh xạ $v \mapsto \phi(v) / |\phi(v)|$ từ $S(L)$ vào $S(L')$ trên $X$. Ánh xạ này giao hoán với $v \mapsto -v$ và biến các phép nâng thành các phép nâng. Trường hợp hai mêtric trên một phân thớ là trường hợp $\phi = \mathrm{id}$.
2. Không gian $S(f^* L)$ gồm các cặp $(y, v)$ với $v \in S(L)$ nằm trên $f(y)$. Với một vòng $\omega$ trong $Y$, đường $t \mapsto (\omega(t), \widetilde{f \omega}(t))$ là phép nâng của $\omega$.
3. Gọi $v(t)$ và $v'(t)$ là các phép nâng của $\omega$ lên $S(L)$ và $S(L')$. Trong các phép tầm thường hóa đẳng cự địa phương, các vectơ là các số $\pm 1$. Vậy $v(t) \otimes v'(t)$ là một đường liên tục gồm các vectơ đơn vị trong $L \otimes L'$, và ánh xạ $A_t$ với $A_t v(t) = v'(t)$ là một đường liên tục gồm các vectơ đơn vị trong $\operatorname{Hom}(L, L')$. Tại $t = 1$, mỗi đường như thế bằng tích của hai dấu nhân với giá trị của nó tại $t = 0$.
:::

Mỗi phức CW đều co rút được địa phương [@hatcher2002, Mệnh đề A.4, tr. 522]. Vậy một phức CW liên thông là liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên, và các kết quả về không gian phủ của G5 dùng được cho nó.

::: proposition prop:swhc-line-bundles (Các phân thớ đường được phân loại bởi $w_1$) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $X$ là một đáy tốt. Khi đó $L \mapsto w_1(L)$ là một song ánh từ tập các phân thớ đường trên $X$, sai khác đẳng cấu, lên $H^1(X)$, và $w_1(L \otimes L') = w_1(L) + w_1(L')$. Vậy phép $\otimes$ làm cho các phân thớ đường này thành một nhóm, đẳng cấu với $H^1(X)$. Với một phức CW liên thông đường $X$, đẳng cấu $\Theta$ của @prop:coh-h1-hom biến $w_1(L)$ thành $\mu_L$.
:::

Kế hoạch của chứng minh như sau.

1. Trên một phức CW liên thông, $\mu_L = 0$ kéo theo $L$ tầm thường, nên $\mu$ là đơn ánh.
2. Các không gian phủ hai lá làm cho $\mu$ là toàn ánh.
3. Trên đường tròn, $\mu_L$ và $w_1(L)$ bằng nhau, và các vòng chuyển điều này sang mỗi $X$.
4. Tương đương đồng luân và các thành phần liên thông cho trường hợp một đáy tốt.

::: proof
*Bước 1.* Cho $X$ là một phức CW liên thông, và cho $\mu_L = 0$. Khi đó mỗi vòng $\omega$ tại $x_0$ nâng lên thành một vòng $\tilde{\omega}$ tại $v$, nên $[\omega] = p_* [\tilde{\omega}]$. Theo @thm:covr-lifting-criterion, ánh xạ đồng nhất của $X$ nâng lên thành một ánh xạ $s \colon X \to S(L)$ với $p s = \mathrm{id}$. Ánh xạ $(x, t) \mapsto t s(x)$ từ $X \times \mathbb{R}$ vào $L$ liên tục và tuyến tính trên mỗi thớ. Nghịch đảo $v \mapsto (p(v), \langle v, s(p(v)) \rangle)$ của nó cũng liên tục, nên $L$ tầm thường. Bây giờ cho $\mu_L = \mu_{L'}$. Theo @lem:swhc-monodromy, ta có $\mu_{\operatorname{Hom}(L, L')} = 0$, nên $\operatorname{Hom}(L, L')$ có một lát cắt không triệt tiêu $A$. Khi đó $v \mapsto A(x) v$ là một đẳng cấu $L \to L'$.

*Bước 2.* Cho $\varphi \colon \pi_1(X, x_0) \to \mathbb{Z}/2$ là một đồng cấu khác $0$, với hạt nhân $H$ có chỉ số $2$. Theo @thm:covr-classification, có một không gian phủ hai lá liên thông đường $p \colon \tilde{X} \to X$ với $p_* \pi_1(\tilde{X}, \tilde{x}_0) = H$. Gọi $\tau$ là ánh xạ đổi chỗ hai điểm của mỗi thớ. Trên một tập được phủ đều với các lá $V_1, V_2$, ánh xạ này bằng $(p|_{V_2})^{-1} p$ trên $V_1$, nên nó liên tục. Gọi $L$ là thương của $\tilde{X} \times \mathbb{R}$ theo $(y, t) \sim (\tau y, -t)$. Trên cùng tập đó, $[y, t] \mapsto (p(y), \pm t)$, với dấu $+$ khi $y \in V_1$, là một phép tầm thường hóa địa phương. Hai phép tầm thường hóa như thế sai khác một dấu hằng địa phương, nên $L$ là một phân thớ đường. Ánh xạ $y \mapsto [y, 1]$ là một đồng phôi $\tilde{X} \to S(L)$ trên $X$ biến $\tau$ thành $v \mapsto -v$. Theo @cor:covr-path-homotopy, một vòng $\omega$ nâng lên thành một vòng trong $\tilde{X}$ khi và chỉ khi $[\omega] \in H$. Vậy $\mu_L$ có hạt nhân $H$, và $\mu_L = \varphi$. Phân thớ tầm thường cho $\mu = 0$.

*Bước 3.* Đặt $\sigma(t) = e^{2 \pi i t}$, một vòng tại $1$ trong $S^1$ mà lớp của nó sinh ra $\pi_1(S^1, 1)$. Theo @ex:swhc-mobius, dải Möbius $M$ trên $S^1$ không tầm thường, nên theo Bước 1 ta có $\mu_M \neq 0$. Nếu $L$ trên $S^1$ không tầm thường, thì $\mu_L \neq 0$, nên $\mu_L = \mu_M$ và theo Bước 1 ta có $L \cong M$. Vậy $w_1(L) \neq 0$ khi và chỉ khi $L$ không tầm thường, và điều này xảy ra khi và chỉ khi $\mu_L \neq 0$. Vì $H^1(S^1) = \mathbb{Z}/2$, điều này cho $\Theta(w_1(L)) = \mu_L$ trên $S^1$. Bây giờ cho $X$ là một phức CW liên thông đường, $\omega$ là một vòng tại $x_0$, và $\bar{\omega} \colon S^1 \to X$ là ánh xạ với $\bar{\omega} \sigma = \omega$. Cho một đối chu trình $\phi$ đại diện cho $w_1(L)$. Khi đó $\Theta(w_1(L))[\omega] = \phi(\omega) = (\bar{\omega}^* \phi)(\sigma)$. Theo tính tự nhiên và phần 2 của @lem:swhc-monodromy, giá trị này bằng $\Theta(w_1(\bar{\omega}^* L))[\sigma] = \mu_{\bar{\omega}^* L}[\sigma] = \mu_L[\omega]$.

*Bước 4.* Theo các Bước 1 đến 3 và @prop:coh-h1-hom, $w_1 = \Theta^{-1} \mu$ là một song ánh trên một phức CW liên thông. Một phức CW $X$ liên thông đường địa phương, nên các thành phần liên thông đường $X_j$ của nó vừa mở vừa đóng. Mỗi ô đóng liên thông đường và nằm trong một $X_j$, nên mỗi $X_j$ là một phức con. Một phân thớ đường trên $X$ cũng là một phân thớ đường trên mỗi $X_j$, và ngược lại. Mỗi đơn hình kỳ dị nằm trong một $X_j$, nên phép thu hẹp cho $H^1(X) \cong \prod_j H^1(X_j)$. Vậy $w_1$ là một song ánh trên $X$. Một đáy tốt tương đương đồng luân với một phức CW. Theo @cor:clsp-homotopy-equivalence và tiên đề đồng luân, cả hai vế bất biến dưới các tương đương đồng luân, và $w_1$ tự nhiên. Công thức cho $\otimes$ là @prop:swhc-tensor-lines. Vì $w_1$ là một song ánh biến $\otimes$ thành $+$, các lớp phân thớ đường tạo thành một nhóm với phép $\otimes$.
:::

Nói riêng, một phân thớ đường trên một đáy tốt là tầm thường khi và chỉ khi $w_1(L) = 0$. Mỗi phân thớ đường là nghịch đảo của chính nó, vì $L \otimes L$ có lớp $2 w_1(L) = 0$.

## Định hướng

Mục 1.2 định nghĩa định hướng của một phân thớ: một định hướng của mỗi thớ, sao cho các phép tầm thường hóa địa phương bảo toàn nó. Với một phân thớ $E$ hạng $k \geq 1$, theo @prop:clsp-functors thì phân thớ $\Lambda^k E$ với các thớ $\Lambda^k E_b$ là một phân thớ đường. Ma trận của $\Lambda^k A$ trên $\Lambda^k \mathbb{R}^k$ là $\det A$. Ta gọi một phân thớ hạng $0$ là định hướng được.

::: proposition prop:swhc-orientable (Các phân thớ định hướng được) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Một phân thớ $E$ trên một đáy tốt $X$ định hướng được khi và chỉ khi $w_1(E) = 0$.
:::

::: proof
Với hạng $0$, cả hai điều kiện đều đúng. Cho $k \geq 1$, và trang bị cho $E$ một mêtric. Ta chứng tỏ rằng $E$ định hướng được khi và chỉ khi $\Lambda^k E$ tầm thường, và rằng $w_1(\Lambda^k E) = w_1(E)$. Khi đó @prop:swhc-line-bundles cho kết quả.

Cho $E$ có định hướng. Đặt $\sigma(b) = v_1 \wedge \cdots \wedge v_k$ với một cơ sở trực chuẩn dương của $E_b$. Hai cơ sở như thế sai khác một ma trận $A \in SO(k)$, và $\det A = 1$, nên $\sigma(b)$ được định nghĩa tốt. Gần mỗi điểm, một phép tầm thường hóa bảo toàn định hướng cho một khung, và quá trình Gram-Schmidt biến nó thành một khung trực chuẩn dương. Vậy $\sigma$ liên tục, và nó không triệt tiêu. Ngược lại, cho $\sigma$ là một lát cắt không triệt tiêu của $\Lambda^k E$. Ta gọi một cơ sở của $E_b$ là dương nếu $v_1 \wedge \cdots \wedge v_k$ là một bội dương của $\sigma(b)$. Với một phép tầm thường hóa trên $U$ có khung $e_1, \dots, e_k$, viết $e_1 \wedge \cdots \wedge e_k = c \, \sigma$ với $c \colon U \to \mathbb{R} \setminus 0$ liên tục. Đổi dấu tọa độ thứ nhất ở những nơi $c < 0$. Điều này cho các phép tầm thường hóa bảo toàn định hướng.

Gọi $q \colon \operatorname{Fl}(E) \to X$ là phân thớ cờ. Quy tắc $v_1 \otimes \cdots \otimes v_k \mapsto v_1 \wedge \cdots \wedge v_k$ là một đẳng cấu $\ell_1 \otimes \cdots \otimes \ell_k \to \Lambda^k(\ell_1 \oplus \cdots \oplus \ell_k)$. Trong các phép tầm thường hóa địa phương của các $\ell_i$, nó là ánh xạ đồng nhất của $U \times \mathbb{R}$. Cùng với @eq:swhc-split, điều này cho $q^* \Lambda^k E \cong \ell_1 \otimes \cdots \otimes \ell_k$. Theo @prop:swhc-tensor-lines và @eq:swhc-split-classes, ta có $q^* w_1(\Lambda^k E) = x_1 + \cdots + x_k = q^* w_1(E)$. Theo @thm:swhc-splitting, ánh xạ $q^*$ là đơn ánh.
:::

Một định hướng của một đa tạp trơn $M$ theo nghĩa của G4 là một định hướng của $TM$, vì các bản đồ cho các phép tầm thường hóa địa phương của $TM$. Ngược lại, cho $TM$ có một định hướng. Các bản đồ mà vi phân của chúng bảo toàn định hướng này phủ $M$, vì một bản đồ trên một tập liên thông bảo toàn nó sau nhiều nhất một phép phản xạ. Các bản đồ này tạo thành một tập bản đồ định hướng. Vậy theo @prop:clsp-bases, một đa tạp trơn không có biên định hướng được khi và chỉ khi $w_1(TM) = 0$. Chẳng hạn, theo @prop:swhc-projective ta có $w_1(T\mathbb{R}P^n) = (n + 1) a$.

## Lớp thứ hai

Từ đây trở đi, $k \geq 3$. Theo @lem:cobd-rotations và @prop:coh-h1-hom, ta có $H^1(SO(k)) \cong \operatorname{Hom}(\pi_1(SO(k)), \mathbb{Z}/2) = \mathbb{Z}/2$, vì theo phần 1 của @lem:clsp-groups nhóm $SO(k)$ liên thông đường. Gọi $\theta$ là lớp khác $0$ trong $H^1(SO(k))$. Ta đồng nhất $H^1(S^1)$ với $\mathbb{Z}/2$.

::: lemma lem:swhc-rotation-loops (Các vòng phép quay và lớp theta) {lean="none: Mathlib không có nhóm cơ bản của các nhóm phép quay"}
Cho $\lambda, \lambda' \colon S^1 \to SO(k)$ là các vòng.

1. Vòng $\lambda$ đồng luân không khi và chỉ khi $\lambda^* \theta = 0$.
2. Với tích $(\lambda \lambda')(z) = \lambda(z) \lambda'(z)$, ta có $(\lambda \lambda')^* \theta = \lambda^* \theta + \lambda'^* \theta$.
3. Có một vòng $\lambda$ với $\lambda(1) = 1$ và $\lambda^* \theta = 1$.
:::

::: proof
Một đường từ $\lambda(1)^{-1}$ đến $1$ cho một đồng luân từ $\lambda$ đến vòng $\lambda(1)^{-1} \lambda$ tại $1$. Cả hai khẳng định trong các phần 1 và 2 đều bất biến dưới đồng luân, nên ta có thể lấy $\lambda(1) = \lambda'(1) = 1$. Theo mô tả của $\Theta$ trong @prop:coh-h1-hom, $\lambda^* \theta$ bằng $1$ khi và chỉ khi $\Theta(\theta)$ bằng $1$ trên lớp $[\lambda \sigma] \in \pi_1(SO(k), 1)$. Vì $\Theta(\theta)$ là một đẳng cấu $\mathbb{Z}/2 \to \mathbb{Z}/2$, điều này xảy ra khi và chỉ khi $[\lambda \sigma] \neq 0$.

1. Nếu $[\lambda \sigma] = 0$, thì theo @cor:htpy-quotient-homotopy, một đồng luân tương đối với $\partial I$ từ $\lambda \sigma$ đến một đường hằng chuyển qua $I / \partial I = S^1$. Nó là một đồng luân từ $\lambda$ đến một ánh xạ hằng. Ngược lại, nếu $\lambda$ đồng luân không, thì theo @prop:htpy-nullhomotopic-extends nó mở rộng thành $\Lambda \colon D^2 \to SO(k)$. Khi đó $(t, r) \mapsto \Lambda((1 - r) \sigma(t) + r)$ là một đồng luân tương đối với $\partial I$ từ $\lambda \sigma$ đến một đường hằng.
2. Gọi $c$ là đường hằng tại $1$. Khi đó $\lambda \sigma \simeq (\lambda \sigma) * c$ và $\lambda' \sigma \simeq c * (\lambda' \sigma)$ tương đối với $\partial I$. Tích theo từng điểm của các đồng luân này là một đồng luân tương đối với $\partial I$ từ $(\lambda \lambda') \sigma$ đến $(\lambda \sigma) * (\lambda' \sigma)$. Vậy $[(\lambda \lambda') \sigma] = [\lambda \sigma] + [\lambda' \sigma]$, và $\Theta(\theta)$ là một đồng cấu.
3. Theo @lem:cobd-rotations, một vòng quay trọn trong một mặt phẳng là một vòng tại $1$ có lớp khác $0$.
:::

Bây giờ ta cần một phân thớ thử trên $S^2$. Gọi $\gamma_{\mathbb{R}}$ là phân thớ tự nhiên $\gamma$ trên $\mathbb{C}P^1 = \operatorname{Gr}_1(\mathbb{C}^2)$, với mỗi thớ được xem như một mặt phẳng thực. Ánh xạ $[z_0, z_1] \mapsto (2 z_0 \bar{z}_1, |z_0|^2 - |z_1|^2)$, với $|z_0|^2 + |z_1|^2 = 1$, là một đồng phôi $\mathbb{C}P^1 \to S^2 \subseteq \mathbb{C} \times \mathbb{R}$. Thật vậy, ánh xạ này liên tục, và một điểm $(w, t)$ xác định $|z_0|^2$, $|z_1|^2$ và $z_0 \bar{z}_1$, nên nó là một song ánh từ một không gian compact lên một không gian Hausdorff.

::: lemma lem:swhc-test-bundle (Các phân thớ trên mặt cầu và $w_2$) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $E$ là một phân thớ hạng $k \geq 3$ trên $S^2$. Khi đó $E$ tầm thường khi và chỉ khi $w_2(E) = 0$. Phân thớ $\gamma_{\mathbb{R}} \oplus \varepsilon^{k-2}$ không tầm thường.
:::

::: proof
Không gian $E_0$ các vectơ khác không của $\gamma_{\mathbb{R}}$ gồm các cặp $(\mathbb{C} v, v)$ với $v \neq 0$, nên $v \mapsto (\mathbb{C} v, v)$ là một đồng phôi $\mathbb{C}^2 \setminus 0 \to E_0$. Do đó $P(\gamma_{\mathbb{R}}) = (\mathbb{C}^2 \setminus 0) / \mathbb{R}^\times = \mathbb{R}P^3$, và $\ell_E$ là phân thớ tự nhiên $\gamma^1_3$. Theo @ex:swhc-mobius, lớp $x = w_1(\gamma^1_3)$ là phần tử sinh $\alpha$ của $H^1(\mathbb{R}P^3)$. Hệ thức của @prop:swhc-relation cho hạng $2$ là $x^2 + \pi^* w_1 \, x + \pi^* w_2 = 0$. Ở đây $w_1(\gamma_{\mathbb{R}}) \in H^1(S^2) = 0$, nên theo @thm:cup-projective ta có $\pi^* w_2(\gamma_{\mathbb{R}}) = \alpha^2 \neq 0$. Vậy $w_2(\gamma_{\mathbb{R}} \oplus \varepsilon^{k-2}) = w_2(\gamma_{\mathbb{R}}) \neq 0$, và phân thớ này không tầm thường. Theo phần 3 của @prop:clsp-over-s2, có đúng hai phân thớ hạng $k$ trên $S^2$. Vậy $E$ hoặc tầm thường, hoặc đẳng cấu với phân thớ này.
:::

Bổ đề tiếp theo đọc phân thớ trên một mặt cầu từ một đĩa. Cho $V$ là một phân thớ hạng $k$ trên $B$ có một mêtric. Cho $F \colon D^2 \to B$ biến $S^1$ thành một điểm $b_0$, và gọi $\bar{F} \colon S^2 = D^2 / S^1 \to B$ là ánh xạ mà nó cảm sinh. Cố định một cơ sở trực chuẩn $\beta$ của $V_{b_0}$. Phân thớ $F^* V$ tầm thường, vì $D^2$ co rút được (@thm:clsp-homotopy). Vậy nó có một khung trực chuẩn $u$, và trên $S^1$ ta viết được $\beta = u(z) \, g(z)$ với $g(z) \in O(k)$. Hàm $\det g$ là hằng trên $S^1$. Nếu nó bằng $-1$, ta đổi dấu $u_1$. Vậy ta có thể lấy $g \colon S^1 \to SO(k)$.

::: lemma lem:swhc-disc (Một mặt cầu từ một đĩa) {lean="none: Mathlib không có phép dựng bằng hàm dán"}
Trong tình huống này, $\bar{F}^* V$ tầm thường khi và chỉ khi $g$ đồng luân không.
:::

::: proof
Cho $g$ mở rộng thành $G \colon D^2 \to SO(k)$. Khung $u G$ của $F^* V$ bằng $\beta$ tại mỗi điểm của $S^1$. Vậy nó cảm sinh một khung của $\bar{F}^* V$ trên $D^2 / S^1$, và khung này liên tục vì $D^2 \to S^2$ là một ánh xạ thương. Ngược lại, cho $\bar{F}^* V$ có một khung. Kéo lùi nó về $D^2$ và làm cho nó trực chuẩn. Điều này cho một khung $u h$ của $F^* V$, với $h \colon D^2 \to O(k)$, và trên $S^1$ khung này là một cơ sở hằng $\beta c$. Khi đó $g = h c^{-1}$ trên $S^1$. Ánh xạ $h c^{-1}$ được định nghĩa trên $D^2$, và định thức của nó là hằng và bằng $1$. Vậy $g$ mở rộng được trên $D^2$, và theo @prop:htpy-nullhomotopic-extends nó đồng luân không.
:::

::: theorem thm:swhc-w2 (Lớp $w_2$ và khung 2 chiều) {lean="none: Mathlib không có đối đồng điều kỳ dị và không có các lớp Stiefel-Whitney"}
Cho $X$ là một phức CW, và cho $E$ là một phân thớ có định hướng hạng $k \geq 3$ trên $X$. Khi đó $w_2(E) = 0$ khi và chỉ khi $E$ tầm thường trên khung $2$ chiều $X^2$.
:::

Kế hoạch của chứng minh như sau.

1. Đưa về trường hợp $X = X^2$, và tầm thường hóa $E$ trên $X^1$ bằng một khung $s$.
2. Mỗi ô $2$ chiều $\alpha$ cho một vòng phép quay $g_\alpha$, và $o_\alpha(s) = g_\alpha^* \theta$. @fig:swhc-skeleton vẽ vòng này.
3. Co $X^1$ về một điểm để tính $w_2(E)$ từ các số $o_\alpha(s)$.
4. Một phép đổi khung trên $X^1$ làm các số này thay đổi một đối biên của một lớp bất kỳ trong $H^1(X^1)$.

::: proof
*Bước 1.* Gọi $\Phi_\alpha \colon D^2 \to X$ là các ánh xạ đặc trưng của các ô $2$ chiều, với $\phi_\alpha = \Phi_\alpha|_{S^1}$, và gọi $j \colon (X, \emptyset) \to (X, X^1)$. Như trong chứng minh của @lem:swhc-rp-products, theo phần 3 của @lem:cell-skeleta và @thm:coh-uct, ánh xạ $H^2(X) \to H^2(X^3)$ là một đẳng cấu. Theo phần 1 của @lem:cell-skeleta, nhóm $H_n(X^3, X^2)$ bằng $0$ với $n \neq 3$, nên theo @thm:coh-uct ta có $H^2(X^3, X^2) = 0$. Khi đó dãy của cặp làm cho $H^2(X^3) \to H^2(X^2)$ là đơn ánh. Vậy $H^2(X) \to H^2(X^2)$ là đơn ánh, và $w_2(E) = 0$ khi và chỉ khi $w_2(E|_{X^2}) = 0$. Một phân thớ tầm thường có $w = 1$. Vậy ta có thể lấy $X = X^2$, và ta phải chứng tỏ rằng $w_2(E) = 0$ làm cho $E$ tầm thường. Ta trang bị cho $E$ một mêtric.

Phân thớ $E|_{X^1}$ có một khung trực chuẩn dương $s$. Để dựng nó, ta chọn một cơ sở như thế tại mỗi đỉnh. Với một ô $1$ chiều $e$ có ánh xạ đặc trưng $\Phi_e \colon [0, 1] \to X$, phân thớ $\Phi_e^* E$ tầm thường, với một khung trực chuẩn dương $u$. Tại hai đầu, các cơ sở đã chọn là $u(0) A_0$ và $u(1) A_1$ với $A_0, A_1 \in SO(k)$. Một đường $A(t)$ từ $A_0$ đến $A_1$ trong $SO(k)$ cho khung $u(t) A(t)$ dọc theo $e$. Các khung này khớp với nhau, và theo phần 3 của @lem:cw-topology chúng liên tục.

*Bước 2.* Với mỗi ô $2$ chiều $\alpha$, gọi $u_\alpha$ là một khung trực chuẩn dương của $\Phi_\alpha^* E$ trên $D^2$. Trên $S^1$, viết $s(\phi_\alpha(z)) = u_\alpha(z) \, g_\alpha(z)$ với $g_\alpha \colon S^1 \to SO(k)$, và đặt $o_\alpha(s) = g_\alpha^* \theta \in \mathbb{Z}/2$. Một khung khác $u_\alpha h$, với $h \colon D^2 \to SO(k)$, đổi $g_\alpha$ thành $h^{-1} g_\alpha$ trên $S^1$. Ở đây $h|_{S^1}$ đồng luân không, nên theo @lem:swhc-rotation-loops số $o_\alpha(s)$ không đổi. Nếu $o_\alpha(s) = 0$ với mọi $\alpha$, thì theo phần 1 của bổ đề đó mỗi $g_\alpha$ đồng luân không. Vậy theo @prop:htpy-nullhomotopic-extends nó mở rộng thành $G_\alpha \colon D^2 \to SO(k)$. Theo phần 2 của @lem:cw-topology, khung $s$ trên $X^1$ và các khung $u_\alpha G_\alpha$ trên các ô khớp với nhau. Theo phần 3 của bổ đề đó chúng liên tục, nên $E$ tầm thường.

*Bước 3.* Gọi $N$ là $X$ bỏ đi các tâm $\Phi_\alpha(0)$ của các ô $2$ chiều. Trên $N$ có một khung $t$ với $t = s$ trên $X^1$ và $t(\Phi_\alpha(z)) = u_\alpha(z) \, g_\alpha(z / |z|)$ với $0 < |z| \leq 1$. Theo phần 3 của @lem:cw-topology, khung này liên tục, vì $N$ mở và mỗi $t \Phi_\alpha$ liên tục trên $\Phi_\alpha^{-1}(N)$. Đặt $W = X / X^1$, với ánh xạ thương $q$ và điểm $* = q(X^1)$. Theo phần 3 của @lem:cw-topology và phần 3 của @lem:cw-attach, $W$ là phức CW có một ô $0$ chiều và các ô $2$ chiều $q \Phi_\alpha$. Dán $E$ trên $W \setminus * = X \setminus X^1$ với phân thớ tầm thường $q(N) \times \mathbb{R}^k$ dọc theo $q(N) \setminus *$, nhờ khung $t$. Ta được một phân thớ $\bar{E}$ trên $W$ với $q^* \bar{E} \cong E$. Qua đẳng cấu này, cơ sở chính tắc $\beta$ của $\bar{E}_*$ đi tới $s$.

Gọi $\sigma_\alpha \colon S^2 = D^2 / S^1 \to W$ là ánh xạ cảm sinh bởi $q \Phi_\alpha$. Theo @lem:swhc-disc với $F = q \Phi_\alpha$, khung $u_\alpha$ và vòng $g_\alpha$, phân thớ $\sigma_\alpha^* \bar{E}$ tầm thường khi và chỉ khi $o_\alpha(s) = 0$. Theo @lem:swhc-test-bundle, lớp $\sigma_\alpha^* w_2(\bar{E})$ bằng $0$ khi và chỉ khi $o_\alpha(s) = 0$. Ở đây theo @prop:clsp-cw-paracompact thì $W$ là một đáy tốt, và $\bar{E}$ có mêtric của $E$, vì $t$ trực chuẩn. Gọi $\tilde{w} \in H^2(W, *)$ là lớp đi tới $w_2(\bar{E})$. Đặt $\hat{o} = q^* \tilde{w} \in H^2(X, X^1)$. Khi đó $j^* \hat{o} = q^* w_2(\bar{E}) = w_2(E)$. Gọi $\pi \colon (D^2, S^1) \to (S^2, *)$ là ánh xạ thương, để có $\Phi_\alpha^* \hat{o} = \pi^* \sigma_\alpha^* \tilde{w}$. Theo @prop:exc-good-pair-quotient và @thm:coh-uct, cặp tốt $(D^2, S^1)$ làm cho $\pi^*$ là một đẳng cấu $H^2(S^2, *) \to H^2(D^2, S^1)$. Vì $D^2$ co rút được, dãy của cặp cho một đẳng cấu $\delta_D \colon H^1(S^1) \to H^2(D^2, S^1)$. Mọi nhóm này đều có hai phần tử, nên
$$ \Phi_\alpha^* \hat{o} = \delta_D(o_\alpha(s)) \quad \text{với mỗi } \alpha . $$ {#eq:swhc-obstruction}

*Bước 4.* Cho $w_2(E) = 0$. Khi đó theo dãy của cặp, $\hat{o} = \delta b$ với một $b \in H^1(X^1)$ nào đó. Tính tự nhiên của $\delta$ cho $\Phi_\alpha^* \delta b = \delta_D(\phi_\alpha^* b)$, nên theo @eq:swhc-obstruction ta có $o_\alpha(s) = \phi_\alpha^* b$. Cho $h \colon X^1 \to SO(k)$ là một ánh xạ với $h^* \theta = b$, và đặt $s' = s h$. Khi đó $g'_\alpha = g_\alpha \cdot (h \phi_\alpha)$. Theo @lem:swhc-rotation-loops, ta có $o_\alpha(s') = o_\alpha(s) + \phi_\alpha^* h^* \theta = 2 \phi_\alpha^* b = 0$ với mọi $\alpha$. Vậy theo Bước 2, $E$ tầm thường.

Ta còn phải tìm $h$. Nhóm $H^1(X^0)$ bằng $0$, vì $X^0$ rời rạc. Vậy $b$ đến từ một $\beta \in H^1(X^1, X^0)$ nào đó. Theo phần 1 của @lem:cell-skeleta và @thm:coh-uct, lớp $\beta$ được xác định bởi các lớp $\Phi_e^* \beta \in H^1(I, \partial I) \cong H^1(S^1)$ của các ô $1$ chiều $e$. Với mỗi $e$, theo phần 3 của @lem:swhc-rotation-loops, ta chọn một vòng $\lambda_e$ tại $1$ với $\lambda_e^* \theta = \Phi_e^* \beta$. Đặt $h = 1$ trên $X^0$ và $h(\Phi_e(t)) = \lambda_e(e^{2 \pi i t})$. Khi đó $h \colon (X^1, X^0) \to (SO(k), 1)$ liên tục, và $\Phi_e^* h^* \tilde{\theta} = \Phi_e^* \beta$ với lớp $\tilde{\theta} \in H^1(SO(k), 1)$ đi tới $\theta$. Vậy $h^* \tilde{\theta} = \beta$, và $h^* \theta = b$.
:::

::: figure fig:swhc-skeleton {fig=g11-swhc-skeleton width=0.9}
Một ô $2$ chiều $\alpha$ được gắn vào khung $1$ chiều bởi $\phi_\alpha$. Dọc theo $X^1$, phân thớ có khung $s$, và trên đĩa nó có khung $u_\alpha$. Trên đường tròn biên, hai khung này sai khác vòng phép quay $g_\alpha$. Ta lấp đầy được ô này khi và chỉ khi vòng đó đồng luân không.
:::

Chứng minh không bao giờ dùng một định hướng của các ô, vì các số $o_\alpha(s)$ nằm trong $\mathbb{Z}/2$. Nếu $X$ không có ô $2$ chiều nào, thì $H^2(X^2) = 0$, và chứng minh cho thấy $E$ tầm thường trên $X^1$. Với hạng $2$, định lý sai. Theo phần 4 của @prop:clsp-over-s2, phân thớ $TS^2 \oplus \varepsilon^1$ tầm thường, nên $w(TS^2) = 1$. Nhưng theo @thm:vbd-ts2-nontrivial, phân thớ $TS^2$ không tầm thường. Chứng minh hỏng ở @lem:swhc-rotation-loops, vì $\pi_1(SO(2))$ là $\mathbb{Z}$ chứ không phải $\mathbb{Z}/2$.

Cho $E$ là một phân thớ có định hướng hạng $k \geq 3$ có một mêtric. Một *cấu trúc spin* trên $E$ là một phủ kép của không gian các khung trực chuẩn dương của $E$, liên thông trên mỗi thớ. Ta phát biểu mà không chứng minh rằng $E$ có một cấu trúc spin khi và chỉ khi $w_2(E) = 0$ [@milnor1963b, tr. 199]. Tập N28 nghiên cứu các cấu trúc này.

::: check chk:swhc-low

1. Trên xuyến $T^2$ có bao nhiêu phân thớ đường? Mỗi phân thớ đó bị lật dọc theo những vòng nào?
2. Chai Klein $K$ có $H^1(K) = (\mathbb{Z}/2)^2$. Phân thớ $TK$ có định hướng được không? Phân thớ $TK \oplus TK$ có định hướng được không?
3. Trên $\mathbb{C}P^1$, phân thớ $\gamma_{\mathbb{R}} \oplus \gamma_{\mathbb{R}} \oplus \varepsilon^1$ hạng $5$ có tầm thường không?
:::
