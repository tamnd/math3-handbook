---
title: "Lời giải"
source: content/G11-characteristic-classes/01-classifying-spaces/solutions.md
source_hash: "0b66a335"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:clsp-opening

1. Tập các cặp $(z, v)$ với $v \in \mathbb{R} z$ là phân thớ pháp của đường tròn. Ánh xạ $(z, c) \mapsto (z, c z)$ là một đẳng cấu từ $S^1 \times \mathbb{R}$ lên nó, nên nó là một mặt trụ. Khi $t$ đi từ $0$ đến $2\pi$, đường thẳng $\mathbb{R} z$ quay một góc $2\pi$. Vậy vòng của nó đi hai lần quanh $\mathbb{R}P^1$.
2. Ta có $u(t + 2\pi) = -u(t)$, trong khi $t$ và $t + 2\pi$ cho cùng một điểm $z$. Vậy $u(t)$ không phải là một hàm của $z$.
3. Ánh xạ $z \mapsto (z, 1)$ là một lát cắt không triệt tiêu của $S^1 \times \mathbb{R}$. Một lát cắt của dải có dạng $(z, c(t) u(t))$, với $c(t) = \langle s(z), u(t) \rangle$ liên tục trên $[0, 2\pi]$. Các điểm $t = 0$ và $t = 2\pi$ cho cùng một $z$, nên $c(2\pi) u(2\pi) = c(0) u(0)$, và $c(2\pi) = -c(0)$. Theo định lý giá trị trung gian, $c$ bằng $0$ tại một điểm nào đó.
:::

::: answer chk:clsp-bundles

1. Với $E^*$, các hàm chuyển là $(g_{\alpha\beta}^{T})^{-1}$. Với $\Lambda^k E$, chúng là $\det g_{\alpha\beta}$, các ma trận cỡ $1 \times 1$. Với $\operatorname{Hom}(E, E)$, chúng là các ánh xạ $h \mapsto g_{\alpha\beta} h g_{\alpha\beta}^{-1}$ trên không gian các ma trận cỡ $k \times k$.
2. Các tích trong được chọn riêng trên từng thớ không nhất thiết phụ thuộc liên tục vào điểm. Khi đó mêtric không phải là một hàm liên tục trên $E \oplus E$, và phần bù trực giao của một phân thớ con có thể không phải là một phân thớ con.
3. Công thức không cho giá trị tại tâm $r = 0$ của ô, nên tính liên tục không còn đúng ở đó. Tính chất (a) cũng không đúng: khi đó tập $\{ \lambda_j > 0 \}$ chứa trọn các bán kính của ô, và nó có thể ra khỏi $U_{\beta(j)}$.
:::

::: answer chk:clsp-homotopy

1. Các Bước 3 và 4 dùng các phân hoạch đơn vị, và @thm:metz-partition cho các phân hoạch này trên các không gian Hausdorff paracompact. Bước 4 hợp thành các ánh xạ $u_1, u_2, \dots$ theo thứ tự của $\mathbb{N}$. Gần mỗi điểm, chỉ hữu hạn ánh xạ trong số đó khác ánh xạ đồng nhất, nên Bước 5 hợp thành một phần đầu hữu hạn. Với phủ $(U_\alpha)$ của Bước 2, nói chung không có thứ tự như vậy. Bước 3 thay nó bằng họ đếm được $(V_m)$.
2. Phần 2 của @thm:clsp-homotopy cho $F_1 \cong F_0 \cong E$, một dải Möbius. Không: với mỗi $s$, thu hẹp lên $S^1 \times \{ s \}$ đẳng cấu với $F_0$, theo định lý áp dụng cho $[0, s]$. Dải Möbius không tầm thường, nên $F$ không tầm thường trên $S^1 \times \{ \tfrac12 \}$.
3. Không gian $\mathbb{R}^n$ co rút được, và nó là một không gian mêtric, nên nó là paracompact và Hausdorff. Phần 2 của @cor:clsp-homotopy-equivalence áp dụng được.
:::

::: answer chk:clsp-grassmannians

1. Phẳng $P$ gặp $\mathbb{R}^1$ theo $0$ và gặp $\mathbb{R}^2$ theo đường thẳng của $(1, 1, 0, 0)$. Nó gặp $\mathbb{R}^3$ chỉ theo đường thẳng này, và gặp $\mathbb{R}^4$ theo $P$. Vậy ký hiệu là $(2, 4)$. Cơ sở bậc thang rút gọn là $w_1 = (1, 1, 0, 0)$ và $w_2 = (0, 0, 1, 1)$, và đây là dạng của @ex:clsp-gr24 với $s = 1$, $t = 0$ và $w = 1$.
2. Ánh xạ $R(x_1, \mathbf{e}_s)$ của @lem:clsp-rotation chia cho $1 + \langle x_1, \mathbf{e}_s \rangle$. Trên $E(\sigma)$, vectơ $x_1$ nằm trong $H_{\sigma_1}$, nên $\langle x_1, \mathbf{e}_s \rangle = (x_1)_s$ là số thực không âm, với $s = \sigma_1$.
3. Ở đây $d = 2$, nên một ô có số chiều $4$ có $\sum_i (\sigma_i - i) = 2$. Theo @cor:clsp-cell-count, có hai ô như vậy, mỗi ô ứng với một trong hai phân hoạch $2$ và $1 + 1$. Các ký hiệu là $(1, 4)$ và $(2, 3)$.
:::

::: answer chk:clsp-classification

1. Cho $A$ là một ánh xạ tuyến tính khả nghịch của $\mathbb{R}^\infty$ biến mỗi $\mathbb{R}^N$ vào một $\mathbb{R}^{N'}$ nào đó, chẳng hạn $A = 2 \, \mathrm{id}$ hoặc $A = \mathrm{od}$. Khi đó $g(L, v) = A v$ là đơn ánh trên các thớ, và ánh xạ phân loại của nó là $L \mapsto A L$.
2. Chỉ số lớn nhất với $x_m \neq 0$ là $m = 2$. Vậy $(A_t x)_3 = t x_2 = -t$, và số này khác $0$ khi $t > 0$. Ta được $A_{1/2} x = \tfrac12 x + \tfrac12 \mathrm{od}(x) = (1, -\tfrac12, -\tfrac12, 0, \dots)$.
3. Sai khác đẳng cấu, trên một điểm có đúng một phân thớ hạng $k$. Vậy $[\mathrm{pt}, \operatorname{Gr}_k]$ có đúng một phần tử: hai điểm bất kỳ của $\operatorname{Gr}_k(\mathbb{F}^\infty)$ được nối bởi một đường đi.
:::

::: answer chk:clsp-clutching

1. Ánh xạ $z \mapsto \bar{z}^3$ có bậc $-3$, nên theo phần 1 của @prop:clsp-over-s2, phân thớ có số $-3$. Nó không tầm thường, và nó không đẳng cấu với $E_{z^3}$, vì phân thớ này có số $3$.
2. Ma trận $\rho$ là trực giao với $\rho^{-1} = \rho$, nên $\rho f \rho$ là trực giao, và $\det(\rho f \rho) = \det f = 1$. Với $k = 2$ và $\rho = \operatorname{diag}(1, -1)$, ta được $\rho R(a) \rho = R(-a)$.
3. Tính liên thông đường của $K_k$ được dùng cho tính đơn ánh: nó nối các ánh xạ $a_\pm$ với $I$. Tính co rút được của $D_\pm$ được dùng hai lần. Cho tính toàn ánh, nó làm cho $E|_{D_\pm}$ tầm thường. Cho tính đơn ánh, các phép đồng luân $H_\pm$ làm cho các ánh xạ $a_\pm$ đồng luân với các ánh xạ hằng.
:::

::: answer chk:clsp-homotopy-groups

1. Toàn bộ $\pi_0(\mathbb{Z}) = \mathbb{Z}$. Vòng $t \mapsto e^{2\pi i m t}$ nâng thành đường đi $t \mapsto m t$ xuất phát từ $0$, và đường đi này kết thúc tại $m$. Vậy $\partial$ chạm tới mỗi số nguyên $m$.
2. Ánh xạ $T(w, v)$ của Mục 1.6 chỉ được định nghĩa khi $\operatorname{Re} \langle w, v \rangle > 0$. Vậy lát cắt $\sigma$ chỉ được định nghĩa trên tập mở $U_w$, và tầm thường hóa địa phương của $q$ nằm ở đó.
3. Trong phần 1, vật cản cho một ô $D^n$ là một ánh xạ từ $S^{n-1}$ vào $S^{2k-1}$, và @cor:cell-spheres-homotopy cần $n - 1 < 2k - 1$, tức là $n < 2k$. Trong phần 2, phân thớ trên $X \times I$ có hạng $k + 1$, với mặt cầu $S^{2k+1}$. Vật cản cho $D^n \times I$ nằm trên biên của nó, một mặt cầu có số chiều $n$. Vậy ta cần $n < 2k + 1$, tức là $n \leq 2k$.
:::

::: answer chk:clsp-classifying-spaces

1. Phần 3 với $i = 2$ và $G(1) = \mathrm{U}(1)$ cho đẳng cấu $\partial \colon \pi_2(BU(1)) \to \pi_1(\mathrm{U}(1))$, và $\mathrm{U}(1) = S^1$.
2. Đoạn thẳng $(1 - t) x + t y$ có thể là một danh sách phụ thuộc tuyến tính. Với $k = 1$, $x = -\mathbf{e}_2$ và $y = \mathbf{e}_2$, nó bằng $0$ tại $t = \tfrac12$. Danh sách $\mathrm{od}(x)$ chỉ dùng các tọa độ lẻ, nên đoạn thẳng từ nó đến $y$ luôn độc lập tuyến tính.
3. Nó là $\mathrm{od}(\mathbb{R} \mathbf{e}_1) \oplus \mathrm{ev}(\mathbb{R} \mathbf{e}_1) = \mathbb{R} \mathbf{e}_1 \oplus \mathbb{R} \mathbf{e}_2$, tức là phẳng $\operatorname{span}(\mathbf{e}_1, \mathbf{e}_2)$.
:::

::: answer chk:clsp-bases

1. Hình lập phương $[1/4, 1/2]$. Các ô nằm trong nó là các điểm $1/4$ và $1/2$ và khoảng mở $(1/4, 1/2)$.
2. Không có điều kiện $s \leq 1$, mỗi hình lập phương nhị phân đều nhỏ, và mỗi hình lập phương nằm trong một hình lập phương lớn hơn. Vậy không có hình lập phương nhỏ cực đại nào, và $\mathcal{Q}$ là tập rỗng.
3. Có $11$ ô:

- chính hình vuông mở đó;
- các cạnh $(0, 1/4) \times \{ 1 \}$, $(1/4, 1/2) \times \{ 1 \}$, $\{ 0 \} \times (1, 3/2)$, $\{ 1/2 \} \times (1, 3/2)$ và $(0, 1/2) \times \{ 3/2 \}$;
- các đỉnh $(0, 1)$, $(1/4, 1)$, $(1/2, 1)$, $(0, 3/2)$ và $(1/2, 3/2)$.

Các hình vuông ở bên trái, bên phải và bên trên có cùng cạnh $1/2$, nên ba cạnh này vẫn nguyên vẹn.
:::

## Bài tập

::: solution exr:clsp-mobius-rp1
Viết $z = (\cos t, \sin t)$ và $u(t) = (\cos(t/2), \sin(t/2))$, nên $g(z) = q(u(t))$. Gần mỗi điểm của $S^1$, góc $t$ là một hàm liên tục của $z$. Khi $t$ thay đổi một lượng $2\pi$, chỉ dấu của $u(t)$ thay đổi, và $q$ bỏ qua dấu này. Vậy $g$ liên tục. Nếu $g(z) = g(z')$, thì $u(t') = \pm u(t)$, nên $t'/2 - t/2$ là một bội của $\pi$, và $z' = z$. Đường thẳng đi qua $(\cos \alpha, \sin \alpha)$ là ảnh qua $g$ của điểm có $t = 2\alpha$. Vậy $g$ là một song ánh liên tục từ một không gian compact lên không gian Hausdorff $\mathbb{R}P^1$, và nó là một phép đồng phôi theo @thm:tcpt-homeomorphism.

Ánh xạ $(z, v) \mapsto (g(z), v)$ từ dải $E$ của @eq:clsp-mobius vào $\gamma_1(\mathbb{R}^2)$ là liên tục và song ánh, và nó là ánh xạ đồng nhất trên mỗi thớ. Nghịch đảo $(Q, v) \mapsto (g^{-1}(Q), v)$ của nó là liên tục. Vậy $\gamma_1(\mathbb{R}^2)$ là dải Möbius $E$, với không gian đáy được đổi tên bằng phép đồng phôi $g$. Theo ngôn ngữ của phân thớ kéo lùi, $\gamma_1(\mathbb{R}^2) \cong (g^{-1})^* E$.
:::

::: solution exr:clsp-hom-line
Các ánh xạ đồng nhất $\mathrm{id}_{L_b}$ tạo thành một lát cắt $s$ của $\operatorname{Hom}(L, L)$. Trong tầm thường hóa địa phương của @prop:clsp-functors được dựng từ một tầm thường hóa $\Phi$ của $L$, lát cắt này là $\Phi_b \, \mathrm{id} \, \Phi_b^{-1} = 1$. Vậy $s$ liên tục và không triệt tiêu. Ánh xạ $(b, c) \mapsto c \, s(b)$ từ $B \times \mathbb{F}$ vào $\operatorname{Hom}(L, L)$ là ánh xạ đồng nhất trong các tầm thường hóa này, nên nó là một đẳng cấu.
:::

::: solution exr:clsp-square-line
Theo phần 2 của @prop:clsp-metric, $L$ có các tầm thường hóa địa phương $\Phi_\alpha$ mà các hàm chuyển lấy giá trị trong $\mathrm{O}(1) = \{ \pm 1 \}$. Đặt $s_\alpha(b) = \Phi_\alpha^{-1}(b, 1)$. Ở chỗ hai tập như vậy giao nhau, $s_\beta = \pm s_\alpha$, nên $s_\beta \otimes s_\beta = s_\alpha \otimes s_\alpha$. Các lát cắt địa phương này của $L \otimes L$ ghép lại thành một lát cắt $\sigma$. Trong tầm thường hóa của $L \otimes L$ được dựng từ $\Phi_\alpha$, lát cắt này là $1 \otimes 1$, nên $\sigma$ liên tục và không triệt tiêu. Như trong @exr:clsp-hom-line, $(b, c) \mapsto c \, \sigma(b)$ là một đẳng cấu $\varepsilon^1 \to L \otimes L$. Nói cách khác, các hàm chuyển của $L \otimes L$ là $g_{\alpha\beta}^2 = 1$.
:::

::: solution exr:clsp-gr24-complex
Với $\mathbb{F} = \mathbb{C}$, ta có $d = 2$ và $n(\sigma) = 2 \sum_i (\sigma_i - i)$. Sáu ký hiệu cho các số chiều $0, 2, 4, 4, 6, 8$, gấp đôi các số của @ex:clsp-gr24. Ô cao nhất $(3, 4)$ có số chiều thực $8 = 2 \cdot 2 \cdot 2$, và đây là số chiều của $\operatorname{Gr}_2(\mathbb{C}^4)$. Mọi ô đều có số chiều chẵn.
:::

::: solution exr:clsp-cone
Gọi $q \colon Y \times I \to CY$ là ánh xạ thương. Không gian $CY$ là compact, vì nó là ảnh của một không gian compact.

*Hausdorff.* Gọi $\theta$ là đỉnh nón, và viết $[y, s] = q(y, s)$. Hai điểm $[y, s]$ và $[y', s']$ với $s < s' \leq 1$ nằm trong các tập mở rời nhau $q(Y \times [0, c))$ và $q(Y \times (c, 1])$, với $s < c < s'$. Cả hai tập đều là ảnh của các tập mở bão hòa. Nếu $s = s' < 1$ và $y \neq y'$, hãy lấy các tập mở rời nhau $V \ni y$ và $V' \ni y'$ trong $Y$ và lấy $c \in (s, 1)$. Khi đó $q(V \times [0, c))$ và $q(V' \times [0, c))$ tách hai điểm này.

*Co rút được.* Đặt $H([y, s], t) = [y, s + t (1 - s)]$. Ánh xạ này được định nghĩa tốt, vì $s = 1$ cho $\theta$ với mọi $t$. Ánh xạ $q \times \mathrm{id} \colon Y \times I \times I \to CY \times I$ là một toàn ánh liên tục từ một không gian compact lên một không gian Hausdorff. Vậy nó là ánh xạ đóng, và do đó là một ánh xạ thương. Ánh xạ $H \circ (q \times \mathrm{id})$ liên tục, nên $H$ liên tục theo @thm:spq-quotient-universal. Nó nối ánh xạ đồng nhất tại $t = 0$ với ánh xạ hằng $\theta$ tại $t = 1$.

Một không gian Hausdorff compact là paracompact. Vậy phần 2 của @cor:clsp-homotopy-equivalence chứng tỏ rằng mỗi phân thớ trên $CY$ là tầm thường.
:::

::: solution exr:clsp-gr37
Theo @cor:clsp-cell-count, $c_r$ là số phân hoạch của $r$ thành nhiều nhất $3$ số hạng, mỗi số hạng nhiều nhất $4$. Ta liệt kê chúng với $r \leq 6$:

- $r = 0, 1$: phân hoạch rỗng và $1$, nên $c_0 = c_1 = 1$;
- $r = 2$: $2$ và $1 + 1$, nên $c_2 = 2$;
- $r = 3$: $3$, $2 + 1$ và $1 + 1 + 1$, nên $c_3 = 3$;
- $r = 4$: $4$, $3 + 1$, $2 + 2$ và $2 + 1 + 1$, nên $c_4 = 4$;
- $r = 5$: $4 + 1$, $3 + 2$, $3 + 1 + 1$ và $2 + 2 + 1$, nên $c_5 = 4$;
- $r = 6$: $4 + 2$, $4 + 1 + 1$, $3 + 3$, $3 + 2 + 1$ và $2 + 2 + 2$, nên $c_6 = 5$.

Lấy phần bù của một phân hoạch trong hình chữ nhật gồm $3$ hàng và $4$ cột, ta được $c_r = c_{12 - r}$. Vậy các số $c_0, \dots, c_{12}$ là
$$ 1, 1, 2, 3, 4, 4, 5, 4, 4, 3, 2, 1, 1 . $$
Tổng của chúng là $35 = \binom{7}{3}$, và số chiều cao nhất là $12 = 3 \cdot 4$, như trong @thm:clsp-schubert. Tổng đan dấu là $P(-1) = 3$. Nó là đặc trưng Euler của phức CW $\operatorname{Gr}_3(\mathbb{R}^7)$. Phép thử `TestGr37` trong `examples/G11/schubert` kiểm tra các số này. Chương 2 chứng tỏ rằng $c_r$ cũng là số chiều của đối đồng điều bậc $r$ với hệ số $\mathbb{Z}/2$.
:::

::: solution exr:clsp-tangent-gr
*Phần (a).* Cho $P(t)$ là một đường cong trơn trong $\mathcal{P}$ với $P(0) = P$ và $P'(0) = X$. Khi đó $X$ đối xứng, và đạo hàm của $P(t)^2 = P(t)$ cho $X P + P X = X$. Nhân phương trình này với $P$ ở cả bên trái lẫn bên phải, ta được $2 P X P = P X P$, nên $P X P = 0$. Nhân nó với $I - P$ ở cả bên trái lẫn bên phải, ta được $0 = (I - P) X (I - P)$. Vậy
$$ X = P X P + P X (I - P) + (I - P) X P + (I - P) X (I - P) = P X (I - P) + (I - P) X P . $$
Gọi $W_P$ là không gian các ma trận đối xứng $X$ có dạng này. Một ma trận $X$ như vậy được xác định bởi $A = (I - P) X P$, vì $P X (I - P) = A^T$. Ở đây $A$ là một ánh xạ tuyến tính bất kỳ từ $Q = P \mathbb{R}^N$ vào $Q^\perp$, được mở rộng bằng $0$ trên $Q^\perp$. Vậy $\dim W_P = k (N - k)$. Theo chứng minh của @prop:clsp-smooth, $\dim \mathcal{P} = k (N - k)$. Do đó không gian con $T_P \mathcal{P}$ của $W_P$ bằng toàn bộ $W_P$.

*Phần (b).* Với $X \in T_P \mathcal{P}$ và $u \in Q$, ta được $X u = (I - P) X P u$, vì $(I - P) u = 0$. Vậy $X|_Q$ biến $Q$ vào $Q^\perp$. Nếu $X|_Q = 0$, thì $A = 0$ và $A^T = 0$, nên $X = 0$. Các số chiều bằng nhau, nên $X \mapsto X|_Q$ là một đẳng cấu trên mỗi thớ. Gần một điểm $P_0$, chọn các khung trực chuẩn liên tục $u_1, \dots, u_k$ của $\gamma_k$ và $w_1, \dots, w_{N-k}$ của $\gamma_k^\perp$. Chúng nhận được từ các tầm thường hóa địa phương bằng quá trình Gram-Schmidt. Ma trận của $X|_Q$ có các phần tử $\langle X u_j, w_i \rangle$, và các phần tử này liên tục theo $(P, X)$. Nghịch đảo biến một ma trận $(a_{ij})$ thành $\sum_{i, j} a_{ij} (w_i u_j^T + u_j w_i^T)$, và ánh xạ này cũng liên tục. Vậy ánh xạ trên là một đẳng cấu phân thớ.
:::

::: solution exr:clsp-clutching-sum
Gọi $h_\pm$ và $h_\pm'$ là các khung của $E_f$ và $E_g$ trên $D_\pm$. Khi đó $h_\pm \oplus h_\pm'$ là các tầm thường hóa của $E_f \oplus E_g$ trên $D_\pm$. Trên đường xích đạo,
$$ (h_+ \oplus h_+')^{-1} (h_- \oplus h_-')(x, v, w) = (x, f(x) v, g(x) w) , $$
nên $f \oplus g$ là một hàm dán của $E_f \oplus E_g$. Theo chiều ngược lại trong đoạn văn về các hàm dán, $E_f \oplus E_g \cong E_{f \oplus g}$.

Đối với phân thớ đối ngẫu, gọi $k_\pm(x, w)$ là dạng tuyến tính trên thớ tại $x$ thỏa mãn $k_\pm(x, w)(h_\pm(x, v)) = w^T v$. Đây là các tầm thường hóa của $E_f^*$ trên $D_\pm$. Trên đường xích đạo, $h_-(x, v) = h_+(x, f(x) v)$, nên
$$ k_-(x, w)(h_+(x, v)) = w^T f(x)^{-1} v = \big( (f(x)^{-1})^T w \big)^T v . $$
Vậy $k_-(x, w) = k_+(x, (f(x)^T)^{-1} w)$, và hàm dán của $E_f^*$ là $(f^T)^{-1}$. Với một ma trận unita, ma trận này là $\bar{f}$, nên $E_f^* \cong E_{\bar{f}}$. Trên $S^2$, ta có $\det \bar{f} = \overline{\det f}$. Nếu $\det f$ đồng luân với $z \mapsto z^m$, thì $\overline{\det f}$ đồng luân với $z \mapsto z^{-m}$, và ánh xạ này có bậc $-m$. Vậy $E_f^*$ có số $-m$.
:::

::: solution exr:clsp-rp2-bundles
*Phần (a).* Tại $x = (\cos \theta, \sin \theta, 0)$, điểm $-x$ có góc $\theta + \pi$, nên $f(-x) = R(m \theta + m \pi) = R(m \theta)$, vì $m$ chẵn. Một phép phản xạ đảo ngược các phép quay: $\rho R(\alpha) = R(-\alpha) \rho$. Vậy $f(-x) \rho f(x) = R(m \theta) R(-m \theta) \rho = \rho$.

*Phần (b).* Ánh xạ $a$ biến $D_+$ thành $D_-$ và biến đường xích đạo thành chính nó. Định nghĩa $\tilde{a}$ trên hai mảnh bằng công thức đã cho. Trên đường xích đạo, điểm $(x, v)_-$ bằng $(x, f(x) v)_+$. Dạng thứ nhất được biến thành $(-x, \rho v)_+$. Dạng thứ hai được biến thành $(-x, \rho f(x) v)_-$, và theo phần (a), điểm này bằng $(-x, f(-x) \rho f(x) v)_+ = (-x, \rho v)_+$. Vậy $\tilde{a}$ được định nghĩa tốt, và nó liên tục theo @thm:spq-quotient-universal. Nó tuyến tính trên các thớ, và $\tilde{a} \tilde{a}(x, v)_\pm = (x, \rho^2 v)_\pm = (x, v)_\pm$.

*Phần (c).* Gọi $\pi \colon S^2 \to \mathbb{R}P^2$ và $\pi_E \colon E_f \to E$ là các ánh xạ thương. Với một tập mở $W$, tập bão hòa $W \cup \tilde{a}(W)$ là mở, nên $\pi_E$ là ánh xạ mở, và $\pi$ cũng vậy. Thớ của $E$ trên $\pi(x)$ là thớ của $E_f$ trên $x$, trong đó các điểm của thớ trên $-x$ được đồng nhất với nó bằng ánh xạ tuyến tính $\tilde{a}$. Vậy nó là một không gian vectơ. Cho $U \subseteq S^2$ là một tập mở với $U \cap (-U) = \emptyset$. Khi đó $\pi$ là đơn ánh, liên tục và mở trên $U$, nên nó là một phép đồng phôi lên $\pi(U)$. Tương tự, $\pi_E$ biến $E_f|_U$ đồng phôi lên $E|_{\pi(U)}$, tuyến tính trên các thớ. Mỗi điểm của $S^2$ có một lân cận $U$ như vậy với $E_f|_U$ tầm thường. Vậy $E$ là một phân thớ hạng $2$. Ánh xạ $e \mapsto (p(e), \pi_E(e))$ từ $E_f$ vào $\pi^* E$ là liên tục và là một đẳng cấu trên mỗi thớ. Trên mỗi tập $U$ như vậy, nghịch đảo của nó liên tục, theo phép đồng phôi ở trên. Vậy $\pi^* E \cong E_f$.

*Phần (d).* Ánh xạ $f$ có bậc $m$, xem như một ánh xạ $S^1 \to SO(2) = S^1$. Theo phần 2 của @prop:clsp-over-s2, $E_f$ có số $m$. Gọi $E^{(m)}$ là phân thớ của phần (c). Nếu $E^{(m)} \cong E^{(m')}$, thì $\pi^* E^{(m)} \cong \pi^* E^{(m')}$, nên các phân thớ $E_f$ ứng với $m$ và với $m'$ là đẳng cấu. Theo phần 3 của @prop:clsp-over-s2, ta được $m' = \pm m$. Với $m, m' \geq 0$, điều này cho $m = m'$.
:::

::: solution exr:clsp-lean
Ánh xạ bỏ đi tọa độ ở giữa, và nghịch đảo đặt $f(x)$ trở lại. Sau đây là một chứng minh.

```lean
theorem pullback_trivial {X B F : Type*} [TopologicalSpace X] [TopologicalSpace B]
    [TopologicalSpace F] (f : X → B) (hf : Continuous f) :
    Nonempty (pullbackSet (F := F) f ≃ₜ X × F) := by
  refine ⟨{ toFun := fun p => (p.1.1, p.1.2.2)
            invFun := fun q => ⟨(q.1, (f q.1, q.2)), show f q.1 = f q.1 from rfl⟩
            left_inv := by
              rintro ⟨⟨x, b, v⟩, h⟩
              change f x = b at h
              subst h
              rfl
            right_inv := fun q => rfl
            continuous_toFun := (continuous_fst.comp continuous_subtype_val).prodMk
              (continuous_snd.comp (continuous_snd.comp continuous_subtype_val))
            continuous_invFun := (continuous_fst.prodMk
              ((hf.comp continuous_fst).prodMk continuous_snd)).subtype_mk _ }⟩
```

Nghịch đảo trái cần điều kiện $f(x) = b$, và `subst` đặt $f(x)$ vào chỗ của $b$. Nghịch đảo phải đúng theo định nghĩa. Nghịch đảo liên tục vì $f$ liên tục, và đây là lần dùng duy nhất của `hf`.
:::

::: solution exr:clsp-sphere-infinity
Theo phần 1 của @prop:clsp-frames với $k = 1$, không gian $S^\infty$ co rút được. Gọi $H$ là một phép đồng luân từ ánh xạ đồng nhất đến ánh xạ hằng $c$. Với mỗi ánh xạ $h \colon X \to S^\infty$, ánh xạ $(x, t) \mapsto H(h(x), t)$ là một phép đồng luân từ $h$ đến $c$. Vậy mọi ánh xạ $X \to S^\infty$ đều đồng luân với nhau, và $[X, S^\infty]$ có một phần tử.

Bây giờ cho $f = q \circ h$. Phép đồng luân ở trên cho $f \simeq q \circ c$, một ánh xạ hằng. Theo @prop:clsp-cw-paracompact, một phức CW là paracompact và Hausdorff. Vậy phần 1 của @cor:clsp-homotopy-equivalence cho $f^* \gamma_1 \cong (q \circ c)^* \gamma_1$. Phân thớ kéo lùi qua một ánh xạ hằng là tích $X \times L_0$ với một đường thẳng $L_0$, nên nó là tầm thường.
:::

::: solution exr:clsp-tangent-sphere
*Phần (a).* Trên $D_+$, ta có $\langle \mathbf{e}, x \rangle = x_{n+1} \geq 0$, nên $R(\mathbf{e}, x)$ được định nghĩa. Nó trực giao và biến $\mathbf{e}$ thành $x$, nên nó biến $\mathbf{e}^\perp$ lên $x^\perp = T_x S^n$. Vậy $h_+$ là một khung trên $D_+$, và nghịch đảo của nó liên tục, vì $R^{-1} = R^T$. Trên $D_-$, ta có $\langle -\mathbf{e}, x \rangle \geq 0$. Ánh xạ $R(-\mathbf{e}, x)$ biến $-\mathbf{e}$ thành $x$, và $r_{\mathbf{e}_1}$ biến $\mathbf{e}^\perp$ lên chính nó. Vậy $h_-$ là một khung trên $D_-$.

Cho $x$ nằm trên đường xích đạo, tức là $\langle x, \mathbf{e} \rangle = 0$. Công thức của @lem:clsp-rotation cho $R(\mathbf{e}, x) \mathbf{e} = x$ và $R(\mathbf{e}, x) x = -\mathbf{e}$. Nó cũng cho $R(-\mathbf{e}, x) x = \mathbf{e}$. Cả hai ánh xạ đều giữ nguyên các vectơ trực giao với $\mathbf{e}$ và $x$. Vì $R(\mathbf{e}, x)(-x) = \mathbf{e}$, ánh xạ $R(\mathbf{e}, x)^{-1} R(-\mathbf{e}, x)$ biến $x$ thành $-x$. Vậy trên $\mathbf{e}^\perp$, nó là $r_x$. Do đó $h_-(x, v) = h_+(x, r_x r_{\mathbf{e}_1} v)$, và hàm dán là $f(x) = r_x r_{\mathbf{e}_1}$. Nó là tích của hai phép phản xạ, nên $\det f(x) = 1$.

*Phần (b).* Ánh xạ $(f \oplus 1)(x)$ là $r_x r_{\mathbf{e}_1}$ trên toàn bộ $\mathbb{R}^{n+1}$, vì cả hai phép phản xạ đều giữ nguyên $\mathbf{e}$. Đặt $x_t = \cos(\pi t/2) \, x + \sin(\pi t/2) \, \mathbf{e}$, một vectơ đơn vị. Các ánh xạ $r_{x_t} r_{\mathbf{e}_1}$ nằm trong $SO(n + 1)$ và phụ thuộc liên tục vào $(x, t)$. Tại $t = 1$, ta được ánh xạ hằng $r_{\mathbf{e}} r_{\mathbf{e}_1}$. Như trong @exr:clsp-clutching-sum, các khung $h_\pm \oplus \mathrm{id}$ chứng tỏ rằng $f \oplus 1$ là một hàm dán của $T S^n \oplus \varepsilon^1$. Theo phần 2 của @thm:clsp-clutching, phân thớ này đẳng cấu với phân thớ của một ánh xạ hằng. Một ánh xạ hằng $A$ đồng luân với $I$ trong nhóm liên thông đường $SO(n + 1)$ (@lem:clsp-groups), và $E_I$ là tầm thường. Vậy $T S^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$.

Với $n = 2$ và $x = (\cos \theta, \sin \theta, 0)$, ánh xạ $r_x r_{\mathbf{e}_1}$ là phép quay một góc $2 \theta$, có bậc $2$. Điều này phù hợp với phần 4 của @prop:clsp-over-s2.
:::

::: solution exr:clsp-hopf-cp
*Phần (a).* Gọi $U_j$ là tập các đường thẳng $L$ không trực giao với $\mathbf{e}_j$, một tập mở. Ta đồng nhất mỗi đường thẳng $L$ với phép chiếu lên nó. Với $L \in U_j$, vectơ $L \mathbf{e}_j$ nằm trong $L$, và $(L \mathbf{e}_j)_j = |L \mathbf{e}_j|^2 > 0$. Vậy $w(L) = L \mathbf{e}_j / |L \mathbf{e}_j|$ là một vectơ đơn vị của $L$ phụ thuộc liên tục vào $L$. Mỗi vectơ đơn vị $z$ của $L$ bằng $\lambda w(L)$ với $\lambda = z_j / |z_j|$. Vậy $z \mapsto (p(z), z_j / |z_j|)$ là một phép đồng phôi $p^{-1}(U_j) \to U_j \times S^1$ trên $U_j$, với nghịch đảo $(L, \lambda) \mapsto \lambda w(L)$.

*Phần (b).* Ánh xạ $\mathbb{R} \to S^1$, $t \mapsto e^{2\pi i t}$, là một phân thớ với thớ rời rạc $\mathbb{Z}$. Theo phần 3 của @lem:clsp-lifting-cubes, nó là một thớ hóa Serre. Với $i \geq 2$, @thm:clsp-homotopy-sequence cho dãy khớp $\pi_i(\mathbb{R}) \to \pi_i(S^1) \to \pi_{i-1}(\mathbb{Z})$. Cả hai đầu đều là $0$: không gian $\mathbb{R}$ co rút được, và một ánh xạ từ một hình lập phương vào $\mathbb{Z}$ là ánh xạ hằng. Vậy $\pi_i(S^1) = 0$.

*Phần (c).* Phân thớ $p$ là một thớ hóa Serre với thớ $S^1$. Với $i \geq 3$, theo phần (b), dãy $\pi_i(S^1) \to \pi_i(S^{2n+1}) \to \pi_i(\mathbb{C}P^n) \to \pi_{i-1}(S^1)$ có $0$ ở cả hai đầu. Vậy $p_*$ là một đẳng cấu. Chứng minh của @prop:clsp-stable-groups cho $\pi_i(S^m) = 0$ với $1 \leq i < m$, và $2n + 1 \geq 3$. Vậy dãy $\pi_2(S^{2n+1}) \to \pi_2(\mathbb{C}P^n) \to \pi_1(S^1) \to \pi_1(S^{2n+1})$ có $0$ ở cả hai đầu. Do đó $\partial$ là một đẳng cấu, và $\pi_2(\mathbb{C}P^n) \cong \pi_1(S^1) \cong \mathbb{Z}$ theo @thm:fgrp-circle.
:::

::: solution exr:clsp-projections
*Phần (a).* Phần 1 của @prop:clsp-tautological đồng nhất $\operatorname{Gr}_k(\mathbb{F}^N)$ với các phép chiếu hạng $k$, và hạng của một phép chiếu là vết của nó. Vậy $P$ là một ánh xạ liên tục $X \to \operatorname{Gr}_k(\mathbb{F}^N)$. Phân thớ kéo lùi $P^* \gamma_k$ là tập các cặp $(x, (Q, v))$ với $Q = P(x)$ và $Q v = v$. Ánh xạ $(x, (Q, v)) \mapsto (x, v)$ là một phép đồng phôi lên $E(P)$, tuyến tính trên các thớ. Vậy $E(P) \cong P^* \gamma_k$ là một phân thớ hạng $k$. Điều tương tự đúng với $I - P$, có hạng $N - k$. Ánh xạ $(v, w) \mapsto v + w$ từ $E(P) \oplus E(I - P)$ vào $X \times \mathbb{F}^N$ là một đẳng cấu trên mỗi thớ, vì $\mathbb{F}^N$ là tổng trực giao của ảnh của $P(x)$ và ảnh của $I - P(x)$. Nghịch đảo $v \mapsto (P(x) v, (I - P(x)) v)$ của nó là liên tục.

*Phần (b).* Cho $E$ có hạng $k$. Theo @prop:clsp-complement, có một đồng cấu $\iota \colon E \to \varepsilon^N$, đơn ánh trên mỗi thớ, và nó là một đẳng cấu lên phân thớ con $\iota(E)$. Gọi $P(x)$ là phép chiếu trực giao lên $\iota(E_x)$. Gần mỗi điểm, $\iota(E)$ có một khung, và quá trình Gram-Schmidt biến nó thành một khung trực chuẩn $u_1, \dots, u_k$. Khi đó $P = \sum_i u_i u_i^*$ ở đó, nên $P$ liên tục, và $\operatorname{tr} P = k$. Ta được $E \cong \iota(E) = E(P)$.
:::

::: solution exr:clsp-dual-grassmannian
*Phần (a).* Ma trận $J$ đối xứng và trực giao, và $J^2 = I$. Nếu $P$ là phép chiếu lên $Q$, thì $I - P$ là phép chiếu lên $Q^\perp$, và $J (I - P) J$ là phép chiếu lên $J(Q^\perp)$, có hạng $N - k$. Ánh xạ này liên tục trên các ma trận. Cùng công thức đó, xem như ánh xạ từ $\operatorname{Gr}_{N-k}(\mathbb{R}^N)$ vào $\operatorname{Gr}_k(\mathbb{R}^N)$, là nghịch đảo của nó, vì $J (I - J (I - P) J) J = P$. Theo phần 1 của @prop:clsp-tautological, nó là một phép đồng phôi.

*Phần (b).* Cho $Q$ có ký hiệu $\sigma$, và đặt $a(j) = \dim (Q \cap \mathbb{R}^j)$. Vậy $a$ tăng thêm $1$ tại đúng các vị trí $j \in \sigma$. Đặt $Q^* = J(Q^\perp)$. Vì $J \mathbb{R}^i$ là bao tuyến tính của $\mathbf{e}_{N+1-i}, \dots, \mathbf{e}_N$, tức là $(\mathbb{R}^{N-i})^\perp$, ta được
$$ b(i) = \dim (Q^* \cap \mathbb{R}^i) = \dim (Q + \mathbb{R}^{N-i})^\perp = N - k - (N - i) + a(N - i) = i - k + a(N - i) . $$
Vậy $b(i) - b(i - 1) = 1 - (a(N + 1 - i) - a(N - i))$. Hiệu này bằng $1$ khi và chỉ khi $m = N + 1 - i$ không nằm trong $\sigma$. Vậy $Q^*$ có ký hiệu $\sigma^*$, và ánh xạ biến $e(\sigma)$ vào $e(\sigma^*)$. Phần bù của $\sigma^*$ là tập các số $N + 1 - m$ với $m \in \sigma$, nên $(\sigma^*)^* = \sigma$. Ánh xạ ngược biến $e(\sigma^*)$ vào $e(\sigma)$, nên ánh xạ biến $e(\sigma)$ lên $e(\sigma^*)$.

Đối với gợi ý: dưới $\sigma_i$ có $\sigma_i - 1$ số, và $i - 1$ số trong đó nằm trong $\sigma$. Vậy $\sigma_i - i$ đếm các số $m < \sigma_i$ với $m \notin \sigma$. Bây giờ lấy một cặp $(m', s')$ cho $\sigma^*$, với $s' \in \sigma^*$, $m' \notin \sigma^*$ và $m' < s'$. Viết $s' = N + 1 - s$ và $m' = N + 1 - m$. Khi đó $s \notin \sigma$, $m \in \sigma$ và $s < m$. Đây là một cặp cho $\sigma$, với hai vai trò đổi chỗ cho nhau, và mỗi cặp xuất hiện một lần. Vậy $n(\sigma^*) = n(\sigma)$.
:::

::: solution exr:clsp-so4
*Phần (a).* Vì $|p x| = |p| |x|$, ánh xạ $L_p$ là trực giao. Định thức của nó liên tục theo $p$, nhận các giá trị $\pm 1$, và bằng $1$ tại $p = 1$. Nhóm $S^3$ liên thông đường, nên $L_p \in SO(4)$. Ánh xạ $1 \oplus B$ giữ nguyên $1$ và tác động bằng $B$ trên các quaternion thuần ảo $\operatorname{Im} \mathbb{H} = 1^\perp$. Vậy $\Phi(p, B) = L_p (1 \oplus B)$ là một ánh xạ liên tục vào $SO(4)$. Cho $A \in SO(4)$ và $p = A(1)$, một quaternion đơn vị. Khi đó $L_p^{-1} A$ nằm trong $SO(4)$ và giữ nguyên $1$, nên nó biến $1^\perp$ lên chính nó. Vậy nó bằng $1 \oplus B$ với $B \in SO(3)$. Ánh xạ $A \mapsto (A(1), L_{A(1)}^{-1} A|_{\operatorname{Im} \mathbb{H}})$ là liên tục, và nó là nghịch đảo của $\Phi$.

*Phần (b).* Ta có $\Phi(1, I) = I$. Một ánh xạ có điểm gốc từ $(I^3, \partial I^3)$ vào một tích là một cặp ánh xạ có điểm gốc, và điều tương tự đúng với các phép đồng luân. Vậy $\pi_3(SO(4)) \cong \pi_3(S^3) \times \pi_3(SO(3))$. Phủ $S^3 \to SO(3)$ của @prop:covr-so3 là một phân thớ với thớ gồm hai điểm. Dãy khớp $\pi_3(F) \to \pi_3(S^3) \to \pi_3(SO(3)) \to \pi_2(F)$ của nó có $0$ ở cả hai đầu, nên $\pi_3(SO(3)) \cong \pi_3(S^3)$.

*Phần (c).* Viết $S^3 = I^3 / \partial I^3$. Nhóm $S^3$ liên thông đường, nên nhận xét sau @lem:clsp-groups, với $S^3$ thay cho $S^1$, đồng nhất $\pi_3(S^3, 1)$ với các lớp tự do $[S^3, S^3]$. Theo phần 2 và phần 3 của @thm:oint-hopf-degree, bậc là một song ánh từ $[S^3, S^3]$ lên $\mathbb{Z}$. Còn phải chứng tỏ $\deg(f + g) = \deg f + \deg g$.

Cho $c \colon I \to I$ là một hàm liên tục, bằng $0$ trên $[0, \tfrac14]$ và bằng $1$ trên $[\tfrac34, 1]$, và đặt $r(s) = (c(s_1), c(s_2), c(s_3))$. Các ánh xạ $f((1 - t) s + t r(s))$ giữ $\partial I^3$ tại $1$, nên $f \simeq f \circ r$. Vậy ta có thể lấy $f$ và $g$ bằng $1$ ở gần $\partial I^3$. Cố định một phép vi phôi $\psi$ từ hình lập phương mở lên $S^3$ bỏ đi một điểm. Khi đó $f \circ \psi^{-1}$ là hằng ở gần điểm bị bỏ đi. @thm:trnv-whitney-approximation, với $A$ là một lân cận đóng của điểm này, biến nó thành một ánh xạ trơn qua một phép đồng luân cố định ở gần $A$. Vậy ta cũng có thể lấy $f \circ \psi^{-1}$ và $g \circ \psi^{-1}$ trơn.

Khi đó $h = (f + g) \circ \psi^{-1}$ là trơn. Trên ảnh của nửa bên trái, nó là hợp thành của $f \circ \psi^{-1}$ với $\alpha = \psi \circ a \circ \psi^{-1}$, trong đó $a(s) = (2 s_1, s_2, s_3)$. Nó bằng $1$ ở gần vách ngăn $s_1 = \tfrac12$. Ánh xạ $\alpha$ là một phép vi phôi lên ảnh của nó, và $\det d\alpha > 0$, vì $\det da > 0$. Nửa bên phải được xử lý tương tự. Lấy một giá trị chính quy $y \neq 1$ của $h$. Các nghịch ảnh của nó trong nửa bên trái tương ứng với các nghịch ảnh của nó qua $f \circ \psi^{-1}$, với cùng dấu, và các nghịch ảnh trong nửa bên phải tương ứng với các nghịch ảnh qua $g \circ \psi^{-1}$. Vậy $\deg h = \deg f + \deg g$, và $\pi_3(S^3) \cong \mathbb{Z}$. Cùng với phần (b), ta được $\pi_3(SO(4)) \cong \mathbb{Z}^2$.
:::

::: solution exr:clsp-rank2-low
Hạng phức là $k = 2$ và $d \leq 3 < 4 = 2k$. Phần 1 của @prop:clsp-stable-range cho $E \cong L \oplus \varepsilon^1$ với một phân thớ đường $L$. Gọi $s$ là lát cắt $1$ của $\varepsilon^1$. Ánh xạ $L \to \Lambda^2 (L \oplus \varepsilon^1)$, $v \mapsto v \wedge s(b)$, là tuyến tính và đơn ánh trên mỗi thớ, giữa hai phân thớ đường. Trong các tầm thường hóa của @prop:clsp-functors, nó là phép nhân với $1$, nên nó là một đẳng cấu. Theo @prop:clsp-functors, $\Lambda^2 E \cong \Lambda^2 (L \oplus \varepsilon^1) \cong L$.

Bây giờ cho $E$ và $E'$ là hai phân thớ như vậy. Nếu $E \cong E'$, thì $\Lambda^2 E \cong \Lambda^2 E'$ theo @prop:clsp-functors. Ngược lại, $\Lambda^2 E \cong \Lambda^2 E'$ cho $L \cong L'$, nên $E \cong L \oplus \varepsilon^1 \cong L' \oplus \varepsilon^1 \cong E'$.
:::

::: solution exr:clsp-stiefel
*Phần (a).* Đặt $q(x_1, \dots, x_k) = x_1$. Thớ trên $\mathbf{e}_1$ là tập các khung $(\mathbf{e}_1, y_2, \dots, y_k)$ với $y_i \in \mathbf{e}_1^\perp = \mathbb{R}^{N-1}$, và tập này là $V_{k-1}(\mathbb{R}^{N-1})$. Trên $U = S^{N-1} \setminus \{ -\mathbf{e}_1 \}$, ánh xạ $R_x = R(\mathbf{e}_1, x)$ là trực giao, biến $\mathbf{e}_1$ thành $x$ và phụ thuộc liên tục vào $x$. Vậy
$$ (x, y_2, \dots, y_k) \mapsto (x, R_x y_2, \dots, R_x y_k) $$
là một song ánh liên tục $U \times V_{k-1}(\mathbb{R}^{N-1}) \to q^{-1}(U)$ trên $U$. Nghịch đảo của nó dùng $R_x^{-1} = R_x^T$, nên nó liên tục. Trên $S^{N-1} \setminus \{ \mathbf{e}_1 \}$, dùng $R(-\mathbf{e}_1, x) \circ (-I)$ theo cùng cách đó. Ánh xạ này cũng biến $\mathbf{e}_1$ thành $x$.

*Phần (b).* Ta dùng quy nạp theo $k$. Vì $k < N$, ta có $N \geq 2$. Khi $k = 1$, không gian này là $S^{N-1}$. Nó liên thông đường, và $\pi_i(S^{N-1}) = 0$ với $1 \leq i \leq N - 2$ theo chứng minh của @prop:clsp-stable-groups. Cho $k \geq 2$, và cố định một điểm gốc $e$ với $q(e) = b_0$. Theo phần (a), thớ trên $b_0$ đồng phôi với $V_{k-1}(\mathbb{R}^{N-1})$. Theo giả thiết quy nạp, các nhóm $\pi_i$ của nó bằng $0$ với $i \leq (N - 1) - (k - 1) - 1 = N - k - 1$. Các nhóm $\pi_i(S^{N-1})$ bằng $0$ với $i \leq N - 2$, và $N - k - 1 < N - 2$. Theo phần 3 của @lem:clsp-lifting-cubes và @thm:clsp-homotopy-sequence, dãy $\pi_i(F) \to \pi_i(V_k(\mathbb{R}^N)) \to \pi_i(S^{N-1})$ là khớp với $i \geq 0$. Cả hai đầu đều bằng $0$ với $i \leq N - k - 1$, nên nhóm ở giữa bằng $0$.

*Phần (c).* Cùng ánh xạ $q$ đi vào $S^{2N-1}$, với thớ $V_{k-1}(\mathbb{C}^{N-1})$. Để có tính tầm thường địa phương, dùng các ánh xạ $\sigma(x) = T(w, x) A_w$ của chứng minh của @prop:clsp-stable-groups, trên các tập $\operatorname{Re} \langle w, x \rangle > 0$, với $A_w \mathbf{e}_1 = w$. Khi $k = 1$, không gian này là $S^{2N-1}$, với $\pi_i = 0$ khi $i \leq 2N - 2$. Khi $k \geq 2$, thớ là $V_{k-1}(\mathbb{C}^{N-1})$ với $1 \leq k - 1 \leq N - 1$. Theo giả thiết quy nạp, các nhóm $\pi_i$ của nó bằng $0$ với $i \leq 2(N - 1) - 2(k - 1) = 2N - 2k$. Không gian đáy có $\pi_i = 0$ với $i \leq 2N - 2$. Vậy dãy khớp cho $\pi_i(V_k(\mathbb{C}^N)) = 0$ với $i \leq 2N - 2k$. Khi $k = N$, điều này nói rằng $\mathrm{U}(N)$ liên thông đường.

Hatcher chứng minh cả hai khẳng định bằng cùng các phân thớ này [@hatcher2002, Ví dụ 4.53 và 4.54, tr. 381 đến 383].
:::
