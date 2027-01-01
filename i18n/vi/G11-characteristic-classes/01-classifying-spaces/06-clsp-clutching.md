---
title: "Phân thớ trên các mặt cầu"
source: content/G11-characteristic-classes/01-classifying-spaces/06-clsp-clutching.md
source_hash: "f53feecb"
translator: agent
reviewed_by: ""
---

Một mặt cầu là hai đĩa gặp nhau dọc theo đường xích đạo. Một phân thớ trên một đĩa thì tầm thường, nên một phân thớ trên $S^n$ được xác định bởi một ánh xạ trên đường xích đạo, tức là ánh xạ dùng để dán hai mảnh tầm thường với nhau. Mục này làm cho ý tưởng đó trở nên chính xác, và đếm các phân thớ trên $S^2$.

Cho $n \geq 1$. Gọi $D_+$ và $D_-$ là hai nửa đóng của $S^n$ nơi $x_{n+1} \geq 0$ và nơi $x_{n+1} \leq 0$, và gọi $S^{n-1} = D_+ \cap D_-$ là đường xích đạo. Ta viết $\mathrm{GL}_k$ thay cho $\mathrm{GL}_k(\mathbb{F})$. Với một không gian $T$ và một ánh xạ $f \colon S^{n-1} \times T \to \mathrm{GL}_k$, gọi $E_f$ là thương của $D_+ \times T \times \mathbb{F}^k \sqcup D_- \times T \times \mathbb{F}^k$ theo quan hệ
$$ (x, t, v)_- \sim (x, t, f(x, t) v)_+ \qquad \text{với } x \in S^{n-1} , $$
cùng với phép chiếu xuống $S^n \times T$. Ta dùng $T$ bằng một điểm hoặc bằng $I$, và khi $T$ là một điểm, ta bỏ $t$ đi.

*$E_f$ là một phân thớ.* Đặt $s = -\mathbf{e}_{n+1}$, và đặt $r(y) = (y_1, \dots, y_n, 0) / |(y_1, \dots, y_n)|$ với $y \in D_- \setminus \{ s \}$. Trên $(S^n \setminus \{ s \}) \times T$, cho $\Phi$ biến $(x, t, v)_+$ thành $(x, t, v)$ và biến $(y, t, w)_-$ thành $(y, t, f(r(y), t) w)$. Hai công thức trùng nhau trên đường xích đạo, nơi $r(y) = y$. Nghịch ảnh của tập mở này trong hợp rời là mở và bão hòa, nên thu hẹp của ánh xạ thương lên nghịch ảnh đó là một ánh xạ thương. Vậy $\Phi$ liên tục theo @thm:spq-quotient-universal. Nghịch đảo của nó liên tục trên hai mảnh đóng, nên nó liên tục. Trên $(S^n \setminus \{ -s \}) \times T$, ta đổi vai trò của $D_+$ và $D_-$ và dùng $f^{-1}$. Vậy $E_f$ là một phân thớ hạng $k$. Khi $T = I$, ánh xạ $(x, v)_\pm \mapsto (x, t, v)_\pm$ từ $E_{f_t}$ vào thu hẹp của $E_f$ lên $S^n \times \{ t \}$ là ánh xạ đồng nhất trong các tầm thường hóa này, nên nó là một đẳng cấu.

*Hàm dán.* Cho $T$ là một điểm, và đặt $h_\pm(x, v) = (x, v)_\pm$. Đây là các tầm thường hóa của $E_f$ trên $D_\pm$, và trên đường xích đạo ta có $h_+^{-1} h_-(x, v) = (x, f(x) v)$. Ngược lại, cho $E$ là một phân thớ trên $S^n$ với các tầm thường hóa $h_\pm$ trên $D_\pm$, và gọi $f(x) v$ là thành phần thứ hai của $h_+^{-1} h_-(x, v)$ với $x \in S^{n-1}$. Khi đó ánh xạ $(x, v)_\pm \mapsto h_\pm(x, v)$ được định nghĩa tốt, và nó liên tục theo @thm:spq-quotient-universal. Nó tuyến tính và song ánh trên các thớ, và nghịch đảo của nó là $h_\pm^{-1}$ trên các tập đóng $E|_{D_\pm}$. Vậy nó là một đẳng cấu $E_f \to E$. Ta gọi $f$ là một *hàm dán* của $E$.

Khi $n = 2$ và $\mathbb{F} = \mathbb{R}$, điều này khớp với @def:vbd-clutching. Ở đó $h_+$ đến từ bản đồ trên $S^2 \setminus \{ S \}$, là tập chứa $D_+$, và $h_-$ đến từ bản đồ trên $S^2 \setminus \{ N \}$, là tập chứa $D_-$. Trên đường xích đạo ta có $\varphi_N(p) = p$, nên $f = g_{SN} = c$.

## Nhóm unita và nhóm quay

Gọi $K_k$ là $\mathrm{U}(k)$ khi $\mathbb{F} = \mathbb{C}$ và là $SO(k)$ khi $\mathbb{F} = \mathbb{R}$, và gọi $S_k$ là mặt cầu đơn vị của $\mathbb{F}^k$. Với các vectơ đơn vị $u, v$ thỏa mãn $\operatorname{Re} \langle u, v \rangle > 0$, đặt $\mu = \langle u, v \rangle / |\langle u, v \rangle|$, và đặt
$$ T(u, v) = D(v, \bar{\mu}) \, R(u, \mu v) , \qquad D(v, \lambda) x = x + (\lambda - 1) \langle x, v \rangle v , $$
với $R$ lấy từ @lem:clsp-rotation. Ánh xạ này được định nghĩa vì $\langle u, \mu v \rangle = |\langle u, v \rangle|$ là số thực dương. Ánh xạ $D(v, \lambda)$ bằng phép nhân với $\lambda$ trên $v$ và bằng ánh xạ đồng nhất trên $v^\perp$, nên nó là unita khi $|\lambda| = 1$. Vậy $T(u, v)$ là unita, biến $u$ thành $v$, liên tục theo $(u, v)$, và $T(u, u) = I$. Trong trường hợp thực, $\mu = 1$ và $T(u, v) = R(u, v)$.

::: lemma lem:clsp-columns (Di chuyển cột thứ nhất) {lean="none: Mathlib có Matrix.unitaryGroup và Matrix.specialOrthogonalGroup, nhưng không có bổ đề này"}
Cho $Y$ là một không gian mêtric compact, cho $c \colon Y \times I \to S_k$ là một ánh xạ liên tục, và cho $\gamma_0 \colon Y \to K_k$ là một ánh xạ liên tục với $\gamma_0(y) \mathbf{e}_1 = c(y, 0)$. Khi đó có một ánh xạ liên tục $\gamma \colon Y \times I \to K_k$ với $\gamma(y, 0) = \gamma_0(y)$ và $\gamma(y, t) \mathbf{e}_1 = c(y, t)$.
:::

::: proof
Không gian $Y \times I$ là compact và mêtric, nên $c$ liên tục đều. Chọn $0 = t_0 < t_1 < \dots < t_m = 1$ sao cho $|c(y, t) - c(y, t')| < 1$ khi $t, t'$ nằm trong cùng một đoạn $[t_j, t_{j+1}]$. Với các vectơ đơn vị, $|u - v|^2 = 2 - 2 \operatorname{Re} \langle u, v \rangle$, nên $|u - v| < 1$ kéo theo $\operatorname{Re} \langle u, v \rangle > \tfrac12$. Với $t \in [t_j, t_{j+1}]$, đặt $\gamma(y, t) = T(c(y, t_j), c(y, t)) \, \gamma(y, t_j)$, bằng quy nạp theo $j$. Tại $t = t_j$ hai định nghĩa trùng nhau, vì $T(u, u) = I$. Vậy $\gamma$ liên tục trên hữu hạn tập đóng $Y \times [t_j, t_{j+1}]$, do đó liên tục trên $Y \times I$. Nó biến $\mathbf{e}_1$ thành $T(c(y, t_j), c(y, t)) c(y, t_j) = c(y, t)$. Trong trường hợp thực, $\det \gamma(y, t)$ bằng $\pm 1$ và liên tục theo $t$, và nó bằng $1$ tại $t_j$, nên nó bằng $1$.
:::

::: lemma lem:clsp-groups (Tính liên thông và các vòng của các ma trận unita) {lean="none: Mathlib có Matrix.unitaryGroup và ContinuousMap.Homotopic, nhưng không có bổ đề này"}

1. Nhóm $K_k$ liên thông đường.
2. Có một ánh xạ liên tục $\varrho \colon \mathrm{GL}_k \to \mathrm{GL}_k$ có ảnh nằm trong $\mathrm{U}(k)$ hoặc $\mathrm{O}(k)$, bằng ánh xạ đồng nhất trên đó, và đồng luân với ánh xạ đồng nhất qua các ánh xạ khả nghịch. Trong trường hợp thực, $\det \varrho(A)$ cùng dấu với $\det A$. Vậy $\mathrm{GL}_k(\mathbb{C})$ và nhóm $\mathrm{GL}_k^+(\mathbb{R})$ gồm các ma trận thực có $\det > 0$ là liên thông đường.
3. Ánh xạ $\gamma \mapsto \deg(\det \circ \gamma)$ là một song ánh từ tập các lớp đồng luân tự do $[S^1, \mathrm{U}(k)]$ lên $\mathbb{Z}$.
:::

::: proof
*Phần 1.* Ta dùng quy nạp theo $k$. Nhóm $K_1$ là $S^1$ hoặc một điểm. Cho $k \geq 2$ và $A \in K_k$. Mặt cầu $S_k$ liên thông đường, nên có một đường đi $c$ từ $A \mathbf{e}_1$ đến $\mathbf{e}_1$. @lem:clsp-columns, với $Y$ là một điểm, cho một đường đi từ $A$ đến một ma trận $B \in K_k$ với $B \mathbf{e}_1 = \mathbf{e}_1$. Khi đó $B$ biến $\mathbf{e}_1^\perp$ vào chính nó, nên $B = 1 \oplus B'$ với $B' \in K_{k-1}$, và theo giả thiết quy nạp, $B'$ được nối với $I$.

*Phần 2.* Quá trình Gram-Schmidt trên các cột của $A$ cho $A = Q R$, với $Q$ unita hoặc trực giao và $R$ tam giác trên với đường chéo dương. Cả hai phụ thuộc liên tục vào $A$. Đặt $\varrho(A) = Q$. Nếu $A$ là unita, thì $Q = A$. Vì $\det R > 0$, định thức $\det Q$ cùng dấu với $\det A$. Các ma trận $Q((1 - t) R + t I)$ khả nghịch và nối $A$ với $Q$. Cùng với phần 1, điều này nối mỗi ma trận của $\mathrm{GL}_k(\mathbb{C})$ hoặc của $\mathrm{GL}_k^+(\mathbb{R})$ với $I$.

*Phần 3.* Các vòng đồng luân có các định thức đồng luân, nên chúng có cùng bậc theo phần 2 của @thm:oint-hopf-degree với $n = 1$. Đặt $\delta_m(z) = \operatorname{diag}(z^m, 1, \dots, 1)$. Ánh xạ $z \mapsto z^m$ có bậc $m$: khi $m \neq 0$, giá trị $1$ có $|m|$ nghịch ảnh, tất cả đều mang dấu của $m$. Vậy ánh xạ trên là toàn ánh. Ta chứng minh bằng quy nạp theo $k$ rằng mỗi vòng $\gamma$ đồng luân với $\delta_m$, với $m = \deg \det \gamma$. Khi $k = 1$, đây là phần 2 của @thm:oint-hopf-degree. Cho $k \geq 2$. Theo @cor:cell-spheres-homotopy, ánh xạ $\gamma \mathbf{e}_1 \colon S^1 \to S^{2k - 1}$ đồng luân với một ánh xạ hằng, và do đó đồng luân với $\mathbf{e}_1$. @lem:clsp-columns, với $Y = S^1$, cho một phép đồng luân từ $\gamma$ đến một vòng $1 \oplus \beta$, và $\deg \det \beta = m$. Theo giả thiết quy nạp, $\beta \simeq \delta_m$, nên $\gamma \simeq \operatorname{diag}(1, z^m, 1, \dots, 1)$. Gọi $P_s$ là phép quay một góc $s \pi / 2$ trong mặt phẳng của $\mathbf{e}_1, \mathbf{e}_2$. Khi đó $P_s \operatorname{diag}(1, z^m, 1, \dots) P_s^{-1}$ là một phép đồng luân đến $\delta_m$.
:::

Trong một nhóm liên thông đường $G$, các lớp tự do $[S^1, G]$ là các phần tử của $\pi_1(G, e)$. Một vòng $\gamma$ đồng luân tự do với vòng $\gamma \cdot \gamma(1)^{-1}$ tại $e$, qua các vòng $\gamma \cdot p(t)^{-1}$ với một đường đi $p$ từ $e$ đến $\gamma(1)$. Một phép đồng luân tự do $F_t$ giữa các vòng tại $e$ cho phép đồng luân $F_t \cdot F_t(1)^{-1}$ tại $e$. Vậy phần 3 cho $\pi_1(\mathrm{U}(k)) \cong \mathbb{Z}$ như các tập hợp, và @lem:cobd-rotations mô tả $[S^1, SO(k)]$.

## Phân loại trên các mặt cầu

::: theorem thm:clsp-clutching (Phân thớ trên các mặt cầu) {lean="none: Mathlib có ContinuousMap.Homotopic và Bundle.Trivialization, nhưng không có phép dựng bằng hàm dán"}
Cho $n \geq 1$ và $k \geq 1$, và cho $[\cdot, \cdot]$ là tập các lớp đồng luân tự do.

1. Ánh xạ $[f] \mapsto E_f$ là một song ánh từ $[S^{n-1}, \mathrm{U}(k)]$ lên tập các phân thớ phức hạng $k$ trên $S^n$ sai khác đẳng cấu.
2. Định hướng $E_f$ bằng các khung $h_\pm$. Khi đó $[f] \mapsto E_f$ là một song ánh từ $[S^{n-1}, SO(k)]$ lên tập các phân thớ thực có định hướng hạng $k$ trên $S^n$, sai khác các đẳng cấu bảo toàn định hướng.
:::

::: proof
*Kế hoạch.* Các đĩa là co rút được và $K_k$ liên thông đường. Ánh xạ $\varrho$ của @lem:clsp-groups đưa các phép đồng luân trong $\mathrm{GL}_k$ trở về $K_k$.

*Định hướng.* Với $f$ lấy giá trị trong $SO(k)$, hai khung $h_\pm$ cùng định hướng trên đường xích đạo, vì $\det f > 0$. Các ánh xạ $\Phi$ ở trên có $\det f(r(y)) > 0$, nên chúng bảo toàn các định hướng này.

*Được định nghĩa tốt.* Một phép đồng luân $F \colon S^{n-1} \times I \to K_k$ cho một phân thớ $E_F$ trên $S^n \times I$, được định hướng theo cùng cách, với hai đầu $E_{f_0}$ và $E_{f_1}$. Không gian $S^n$ là Hausdorff compact, nên nó là paracompact. Vậy $E_{f_0} \cong E_{f_1}$ theo phần 2 và phần 3 của @thm:clsp-homotopy.

*Toàn ánh.* Cho $E$ là một phân thớ hạng $k$ trên $S^n$. Theo @prop:clsp-metric, nó có một mêtric. Ánh xạ $H_\pm(x, s) = ((1 - s) x \pm s \mathbf{e}_{n+1}) / |(1 - s) x \pm s \mathbf{e}_{n+1}|$ co rút $D_\pm$, nên $E|_{D_\pm}$ tầm thường theo phần 2 của @cor:clsp-homotopy-equivalence. Quá trình Gram-Schmidt làm cho các khung trở thành trực chuẩn, nên $f$ là unita hoặc trực giao. Nếu $E$ có định hướng, thì một khung trên tập liên thông $D_\pm$ hoặc dương tại mọi điểm, hoặc không dương tại điểm nào. Ở nơi nó không dương tại điểm nào, ta đổi dấu vectơ thứ nhất của nó. Khi đó $f$ nằm trong $K_k$, và đẳng cấu $E_f \to E$ ở trên bảo toàn định hướng.

*Đơn ánh.* Cho $u \colon E_f \to E_g$ là một đẳng cấu, và gọi $h^f_\pm$, $h^g_\pm$ là các khung. Đặt $a_\pm(x) = (h^g_\pm)^{-1} u \, h^f_\pm$ trên thớ nằm trên $x \in D_\pm$. Đây là các ánh xạ $D_\pm \to \mathrm{GL}_k$, với $\det > 0$ nếu $u$ bảo toàn định hướng. Trên đường xích đạo ta có $g = a_+ f a_-^{-1}$. Các ánh xạ $a_\pm(H_\pm(x, s))$ nối $a_\pm$ với các ánh xạ hằng, và @lem:clsp-groups nối các hằng này với $I$. Ta được một phép đồng luân từ $g$ đến $f$ qua các ánh xạ vào $\mathrm{GL}_k$, hoặc vào $\mathrm{GL}_k^+(\mathbb{R})$. Ảnh của nó qua $\varrho$ là một phép đồng luân trong $K_k$, với cùng hai đầu.
:::

@fig:clsp-clutching vẽ hai đĩa và phép dán. Ánh xạ $\varrho$ là một phép co rút biến dạng, nên định lý vẫn đúng nếu thay $K_k$ bằng $\mathrm{GL}_k(\mathbb{C})$ và $\mathrm{GL}_k^+(\mathbb{R})$. Khi $n = 1$, đường xích đạo $S^0$ là hai điểm, và $[S^0, K_k]$ có một phần tử theo @lem:clsp-groups. Vậy mỗi phân thớ phức và mỗi phân thớ thực có định hướng trên $S^1$ đều tầm thường. Mục 1.7 xét $S^3$.

Với các phân thớ thực hạng $k$ trên $S^1$, ta bỏ các định hướng. Hai nửa $D_\pm$ là các cung, và $S^0 = \{ \pm \mathbf{e}_1 \}$. Như trong chứng minh, mỗi phân thớ là $E_f$ với một ánh xạ $f \colon S^0 \to \mathrm{O}(k)$. Gọi $\epsilon(f)$ là tích của dấu của $\det f(\mathbf{e}_1)$ và dấu của $\det f(-\mathbf{e}_1)$. Một đẳng cấu biến $f$ thành $a_+ f a_-^{-1}$, và $\det a_\pm$ có một dấu không đổi trên cung liên thông $D_\pm$. Vậy $\epsilon(f)$ chỉ phụ thuộc vào phân thớ. Nếu $\epsilon(f) = 1$, thì việc đổi dấu vectơ thứ nhất của $h_-$, nếu cần, đưa $f$ vào $SO(k)$, nên phân thớ là tầm thường. Nếu $\epsilon(f) = -1$, thì cùng phép đổi dấu đó, nếu cần, cho $\det f(\mathbf{e}_1) < 0 < \det f(-\mathbf{e}_1)$. Các tập $\mathrm{GL}_k^+(\mathbb{R})$ và $\rho \, \mathrm{GL}_k^+(\mathbb{R})$, với $\rho = \operatorname{diag}(-1, 1, \dots, 1)$, là liên thông đường theo @lem:clsp-groups. Vậy hai ánh xạ như vậy đồng luân với nhau qua các ánh xạ cùng loại. Như trong bước *Được định nghĩa tốt*, phép đồng luân cho một phân thớ trên $S^1 \times I$, và phần 2 của @thm:clsp-homotopy làm cho hai phân thớ đẳng cấu. Với dải Möbius của Mục 1.1, lấy khung $u(t)$ trên cả hai cung. Khi đó $f(-\mathbf{e}_1) = 1$, và $f(\mathbf{e}_1) = -1$ vì $u(2\pi) = -u(0)$. Vậy có đúng hai phân thớ thực hạng $k$ trên $S^1$: phân thớ tầm thường và tổng của dải Möbius với $\varepsilon^{k-1}$. Khi $k = 1$, đó là mặt trụ và dải Möbius, như trong trường hợp trơn của @thm:vbd-line-bundles-circle.

::: figure fig:clsp-clutching {fig=g11-clsp-clutching width=0.97}
Phép dán. Đĩa trên $D_+$ và đĩa dưới $D_-$, mỗi đĩa mang một phân thớ tầm thường, được vẽ như một tích. Trên một điểm $x$ của đường xích đạo, thớ của mảnh dưới được dán vào thớ của mảnh trên bởi ma trận $f(x)$. Ở đây $k = 1$ và $f(x) = -1$, nên các mũi tên bắt chéo nhau.
:::

::: proposition prop:clsp-over-s2 (Phân thớ trên mặt cầu $S^2$) {lean="none: Mathlib có FundamentalGroup, nhưng không có nhóm cơ bản của các nhóm unita và các nhóm quay"}

1. Ánh xạ $E_f \mapsto \deg \det f$ là một song ánh từ tập các phân thớ phức hạng $k \geq 1$ trên $S^2$ lên $\mathbb{Z}$.
2. Mỗi phân thớ thực trên $S^2$ là định hướng được. Có một phân thớ có định hướng hạng $1$. Các phân thớ có định hướng hạng $2$ tương ứng với $\mathbb{Z}$, qua bậc của $f \colon S^1 \to SO(2) = S^1$. Với mỗi hạng $k \geq 3$ có hai phân thớ như vậy, vì $\pi_1(SO(k)) = \mathbb{Z}/2$.
3. Khi bỏ định hướng, các phân thớ hạng $2$ với các số $m$ và $-m$ là đẳng cấu, và không có cặp nào khác đẳng cấu. Với $k \geq 3$ vẫn có hai phân thớ.
4. Với một trong hai định hướng của nó, $TS^2$ có số $2$, nên nó không tầm thường. Phân thớ $TS^2 \oplus \varepsilon^1$ là tầm thường.
:::

::: proof
*Phần 1* suy ra từ @thm:clsp-clutching và phần 3 của @lem:clsp-groups.

*Phần 2.* Như trong chứng minh của @thm:clsp-clutching, có các tầm thường hóa $h_\pm$ trên $D_\pm$. Khi đó $\det f$ có một dấu không đổi trên đường xích đạo liên thông. Nếu dấu đó âm, ta đổi dấu vectơ thứ nhất của $h_-$. Khi đó hai khung $h_\pm$ cùng định hướng trên đường xích đạo, và chúng định hướng $E$. Phần còn lại suy ra từ @thm:clsp-clutching, vì $SO(1)$ là một điểm, và từ nhận xét sau @lem:clsp-groups cùng với @lem:cobd-rotations.

*Phần 3.* Một đẳng cấu trên không gian liên thông $S^2$ hoặc bảo toàn định hướng tại mọi điểm, hoặc không bảo toàn tại điểm nào. Đảo định hướng của $E_f$ nghĩa là dùng các khung $h_\pm \rho$ với $\rho = \operatorname{diag}(-1, 1, \dots, 1)$. Hàm dán trở thành $\rho f \rho$. Khi $k = 2$, ma trận $\rho$ biến phép quay một góc $a$ thành phép quay một góc $-a$, nên $m$ trở thành $-m$. Khi $k \geq 3$, phép liên hợp bởi $\rho$ cảm sinh một tự đẳng cấu của $\mathbb{Z}/2$, và tự đẳng cấu này là ánh xạ đồng nhất.

*Phần 4.* Theo phép so sánh với @def:vbd-clutching, các khung bản đồ của $TS^2$ thu hẹp thành các khung $h_\pm$ với hàm dán $c_{TS^2}$ của @eq:vbd-ts2-clutching, có $\det = -1$ theo @prop:vbd-clutching-degree. Thay $h_-$ bằng $h_- \operatorname{diag}(1, -1)$. Hàm dán mới là
$$ c_{TS^2}(\theta) \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = \begin{pmatrix} -\cos 2\theta & \sin 2\theta \\ -\sin 2\theta & -\cos 2\theta \end{pmatrix} , $$
tức là phép quay một góc $2 \theta + \pi$. Như một ánh xạ vào $S^1$, nó là $z \mapsto -z^2$, có bậc $2$, và cột thứ nhất của nó quay hai vòng, như trong @prop:vbd-clutching-degree. Phân thớ tầm thường có $f = I$ và số $0$. Các khung $h_\pm$ thêm vectơ thứ ba $\mathbf{e}_3$ cho hàm dán $f \oplus 1$ của $TS^2 \oplus \varepsilon^1$. Theo @lem:cobd-rotations, ánh xạ $\pi_1(SO(2)) = \mathbb{Z} \to \pi_1(SO(3)) = \mathbb{Z}/2$ là toàn ánh, nên nó biến $2$ thành $0$. Vậy $f \oplus 1$ đồng luân với một ánh xạ hằng, và $TS^2 \oplus \varepsilon^1$ là tầm thường, như @prop:vbd-ts2-sum nói cho các phân thớ trơn.
:::

::: example ex:clsp-spheres-stable (Phân thớ tiếp xúc của một mặt cầu là tầm thường ổn định)
Đặt $TS^n = \{ (x, v) \in S^n \times \mathbb{R}^{n+1} : \langle x, v \rangle = 0 \}$. Ánh xạ $((x, v), (x, t)) \mapsto (x, v + t x)$ từ $TS^n \oplus \varepsilon^1$ vào $\varepsilon^{n+1}$ là tuyến tính và song ánh trên mỗi thớ. Nghịch đảo $(x, w) \mapsto ((x, w - \langle w, x \rangle x), (x, \langle w, x \rangle))$ của nó là liên tục. Vậy $TS^n \oplus \varepsilon^1 \cong \varepsilon^{n+1}$, mặc dù $TS^2$ không tầm thường. Như vậy, hai phân thớ hạng $2$ có các số khác nhau có thể trở thành đẳng cấu sau khi ta cộng thêm $\varepsilon^1$.
:::

::: check chk:clsp-clutching

1. Phân thớ đường phức nào trên $S^2$ có hàm dán $z \mapsto \bar{z}^3$?
2. Vì sao $\rho f \rho$ nằm trong $SO(k)$ khi $f$ nằm trong đó? Tính nó khi $k = 2$ và $f$ là phép quay một góc $a$.
3. Trong chứng minh của @thm:clsp-clutching, ta dùng tính liên thông đường của $K_k$ ở đâu, và dùng tính co rút được của $D_\pm$ ở đâu?
:::
