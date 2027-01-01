---
title: "Định lý của Leray và Hirsch"
source: content/G11-characteristic-classes/02-stiefel-whitney/02-swhc-leray-hirsch.md
source_hash: "fd9e2bb1"
translator: agent
reviewed_by: ""
---

Đối đồng điều của một tích $B \times F$ thường là tích tensor của đối đồng điều của các nhân tử. Một phân thớ chỉ là một tích trên các tập mở nhỏ. Định lý của Leray và Hirsch nói rằng đối đồng điều vẫn tách ra theo cùng một cách. Định lý cần các lớp toàn cục của không gian toàn phần mà thu hẹp của chúng trên mỗi thớ là một cơ sở. Trong mục này, $R$ là một vành giao hoán có đơn vị $1$, và đối đồng điều có hệ số trong $R$.

Mục 1.7 định nghĩa một *phân thớ* với thớ $F$: đó là một ánh xạ $p \colon E \to B$ sao cho mỗi điểm của $B$ có một lân cận mở $U$ và một phép đồng phôi $p^{-1}(U) \to U \times F$ trên $U$. Ta cần cùng khái niệm này cho các cặp.

::: definition def:swhc-pair (Cặp phân thớ) {lean="none: Mathlib có FiberBundle, nhưng không có đối đồng điều kỳ dị cho các cặp mà mục này dùng"}
Cho $F' \subseteq F$ là một tập con mở, có thể rỗng. Một *cặp phân thớ* với thớ $(F, F')$ trên $B$ là một ánh xạ $p \colon E \to B$ cùng với một tập con mở $E' \subseteq E$ có tính chất sau. Mỗi điểm của $B$ có một lân cận mở $U$ và một phép đồng phôi $p^{-1}(U) \to U \times F$ trên $U$ biến $E' \cap p^{-1}(U)$ lên $U \times F'$. Với $S \subseteq B$, ta viết $E_S = p^{-1}(S)$, $E'_S = E' \cap E_S$, và viết $E_b$ và $E'_b$ khi $S$ là một điểm $b$.
:::

Với một ánh xạ $g \colon X \to B$, *phân thớ kéo lùi* $g^* E = \{ (x, e) \in X \times E : g(x) = p(e) \}$ cùng với tập con mở $g^* E' = g^* E \cap (X \times E')$ là một cặp phân thớ có cùng thớ. Một tầm thường hóa $h$ trên $U$ cho tầm thường hóa $(x, e) \mapsto (x, \mathrm{pr}_F h(e))$ trên $g^{-1}(U)$. Ánh xạ $\tilde{g}(x, e) = e$ biến thớ trên $x$ đồng phôi lên thớ trên $g(x)$. Với các ánh xạ $Y \xrightarrow{g'} X \xrightarrow{g} B$, phân thớ $g'^* g^* E$ là $(g g')^* E$, sai khác phép đồng phôi $(y, (x, e)) \mapsto (y, e)$ trên $Y$, và phép đồng phôi này giao hoán với các ánh xạ vào $E$. Với một cặp $(P, Q)$, ta viết $(P, Q) \times (F, F') = (P \times F, \, Q \times F \cup P \times F')$.

## Tính bất biến đồng luân

Chứng minh của @thm:clsp-homotopy chỉ dùng các ánh xạ tuyến tính ở một vài chỗ. Khi thay chúng bằng các phép đồng phôi theo từng thớ, chứng minh đó cho cùng kết quả với các phân thớ.

::: lemma lem:swhc-fibre-homotopy (Tính bất biến đồng luân của phân thớ) {lean="none: Mathlib có FiberBundle và ContinuousMap.Homotopy, nhưng không có định lý này"}
Cho $(E, E')$ là một cặp phân thớ với thớ $(F, F')$.

1. Nếu $E$ nằm trên $X \times I$ với $X$ paracompact và Hausdorff, thì có một phép đồng phôi $E \to \pi^* E_{X \times 0}$ trên $X \times I$ biến $E'$ lên $\pi^* E'_{X \times 0}$ và là ánh xạ đồng nhất trên $X \times \{ 0 \}$. Ở đây $\pi(x, t) = (x, 0)$.
2. Nếu $g_0, g_1 \colon X \to B$ đồng luân với nhau, với $X$ paracompact và Hausdorff, thì $g_0^* E$ và $g_1^* E$ đồng phôi với nhau trên $X$, bằng một ánh xạ tôn trọng các tập con mở.
3. Nếu $X$ paracompact và Hausdorff, $E$ nằm trên $X$, và $f \colon X \to X$ đồng luân với $\mathrm{id}_X$, thì $\tilde{f} \colon (f^* E, f^* E') \to (E, E')$ là một tương đương đồng luân của các cặp.
4. Nếu $g \colon X \to Y$ là một tương đương đồng luân giữa các không gian Hausdorff paracompact và $E$ nằm trên $Y$, thì $\tilde{g} \colon (g^* E, g^* E') \to (E, E')$ cảm sinh các đẳng cấu trên đồng điều và trên đối đồng điều, với mọi hệ số.
5. Nếu $E$ nằm trên một không gian Hausdorff paracompact co rút được $X$, thì $(E, E') \cong X \times (F, F')$ trên $X$.
:::

::: proof
*Phần 1.* Ta đi theo chứng minh của @thm:clsp-homotopy, với các tầm thường hóa là các phép đồng phôi $(E_U, E'_U) \to U \times (F, F')$ trên $U$. Ở bước 1, hai tầm thường hóa thỏa mãn $h_1 h_2^{-1}(x, c, y) = (x, c, g(x, y))$, trong đó $g \colon X \times F \to F$ liên tục và mỗi $g(x, \cdot)$ là một phép đồng phôi từ $F$ lên $F$ biến $F'$ lên $F'$. Đặt $h_2'(e) = (x, t, g(x, y))$ nếu $h_2(e) = (x, t, y)$. Nghịch đảo của nó là $(x, t, y) \mapsto h_2^{-1}(x, t, g'(x, y))$, trong đó $g'$ là phần $F$ của $h_2 h_1^{-1}$ trên $X \times \{ c \}$. Vậy $h_2'$ là một phép đồng phôi, và phần còn lại của bước 1 vẫn đúng. Các bước 2 và 3 chỉ dùng các tầm thường hóa. Ở bước 4, ta định nghĩa $u_i$ bằng cùng công thức. Cùng công thức đó, sau khi đổi chỗ $f_i$ và $f_{i-1}$, cho một nghịch đảo liên tục, nên $u_i$ là một phép đồng phôi. Nó biến các tập con mở lên nhau, vì $\Psi$ cũng vậy. Bước 5 không cần thay đổi, và bước 6 không được dùng.

*Phần 2.* Cho $H \colon X \times I \to B$ là một phép đồng luân. Phần 1 cho một phép đồng phôi của các cặp $H^* E \cong \pi^* (g_0^* E)$ trên $X \times I$. Trên $X \times \{ 1 \}$, nó là một phép đồng phôi $g_1^* E \cong g_0^* E$.

*Phần 3.* Cho $H \colon X \times I \to X$ là một phép đồng luân từ $f$ đến $\mathrm{id}_X$. Phần 1 cho một phép đồng phôi của các cặp $\Theta \colon \pi^* (f^* E) \to H^* E$ trên $X \times I$, là ánh xạ đồng nhất trên $X \times \{ 0 \}$. Ở đây $\pi^* (f^* E) = f^* E \times I$. Gọi $\tilde{H} \colon H^* E \to E$ là ánh xạ của phân thớ kéo lùi. Khi đó $\tilde{H} \Theta \colon f^* E \times I \to E$ là một phép đồng luân của các ánh xạ giữa các cặp. Tại $t = 0$, nó là $\tilde{f}$. Tại $t = 1$, nó là $\Theta_1 \colon f^* E \to H_1^* E = E$, một phép đồng phôi của các cặp. Vậy $\tilde{f}$ đồng luân với một phép đồng phôi của các cặp, và nó là một tương đương đồng luân của các cặp.

*Phần 4.* Cho $g' \colon Y \to X$ là một nghịch đảo đồng luân. Đặt $E_0 = E$, $E_1 = g^* E_0$, $E_2 = g'^* E_1$ và $E_3 = g^* E_2$, cùng với các ánh xạ $E_3 \xrightarrow{\alpha} E_2 \xrightarrow{\beta} E_1 \xrightarrow{\kappa} E_0$ của các phân thớ kéo lùi. Hợp thành $\kappa \beta$ là ánh xạ $(g g')^* E \to E$, và $g g' \simeq \mathrm{id}_Y$. Vậy theo phần 3, $\kappa \beta$ cảm sinh các đẳng cấu, và $\beta \alpha$ cũng vậy theo cùng cách. Khi đó $\beta_*$ là toàn ánh và đơn ánh, nên $\beta_*$ là một đẳng cấu, và $\kappa_* = (\kappa \beta)_* \beta_*^{-1}$ cũng là một đẳng cấu. Điều tương tự đúng cho đối đồng điều. Ánh xạ $\kappa$ là $\tilde{g}$.

*Phần 5.* Cho $c$ là một ánh xạ hằng với giá trị $x_0$, đồng luân với $\mathrm{id}_X$. Theo phần 2, $E = \mathrm{id}^* E$ đồng phôi với $c^* E = X \times E_{x_0}$ như các cặp trên $X$. Một tầm thường hóa gần $x_0$ cho $(E_{x_0}, E'_{x_0}) \cong (F, F')$.
:::

## Hai bổ đề về đồng điều

::: lemma lem:swhc-compact-support (Đồng điều của một hợp tăng dần) {lean="none: phát biểu dùng đồng điều kỳ dị, mà Mathlib không có"}
Cho $Y_1 \subseteq Y_2 \subseteq \cdots$ là các không gian con của $Y$ sao cho mỗi tập con compact của $Y$ nằm trong một $Y_m$ nào đó, và cho $A \subseteq Y$ với $A_m = A \cap Y_m$. Cho $G$ là một nhóm abel. Mỗi lớp trong $H_i(Y, A; G)$ đến từ một nhóm $H_i(Y_m, A_m; G)$ nào đó. Một lớp của $H_i(Y_m, A_m; G)$ đi tới $0$ trong $H_i(Y, A; G)$ thì đi tới $0$ trong một nhóm $H_i(Y_{m'}, A_{m'}; G)$ nào đó. Vậy nếu các ánh xạ $H_i(Y_m, A_m; G) \to H_i(Y_{m+1}, A_{m+1}; G)$ là các đẳng cấu với $m \geq m_0$, thì $H_i(Y_{m_0}, A_{m_0}; G) \to H_i(Y, A; G)$ là một đẳng cấu.
:::

::: proof
Một xích là một tổng hữu hạn của các đơn hình kỳ dị, và hợp các ảnh của chúng là compact. Vậy mỗi xích của $Y$ là một xích của một $Y_m$ nào đó. Một đơn hình nằm trong $A$ và trong $Y_m$ thì nằm trong $A_m$. Cho $z$ là một chu trình tương đối của $(Y, A)$. Nó là một xích của một $Y_m$ nào đó, và $\partial z$ là một xích của $A_m$, nên $z$ là một chu trình tương đối của $(Y_m, A_m)$. Tiếp theo, cho $z$ là một chu trình tương đối của $(Y_m, A_m)$ với $z = \partial c + a$, trong đó $c$ là một xích của $Y$ và $a$ là một xích của $A$. Khi đó $c$ và $a$ là các xích của một $Y_{m'}$ nào đó với $m' \geq m$, và $z$ là một biên trong $(Y_{m'}, A_{m'})$.
:::

::: lemma lem:swhc-suspension (Phép treo của một cặp) {lean="none: phát biểu dùng đồng điều kỳ dị, mà Mathlib không có"}
Cho $(Y, Y')$ là một cặp không gian và $G$ là một nhóm abel. Khi đó $H_i((I, \partial I) \times (Y, Y'); G) \cong H_{i-1}(Y, Y'; G)$ với mọi $i$. Vậy $H_i((D^n, S^{n-1}) \times (Y, Y'); G) \cong H_{i-n}(Y, Y'; G)$, và nhóm này bằng $0$ với $i < n$.
:::

::: proof
Ta bỏ $G$ khỏi ký hiệu. Đặt $X = I \times Y$, $A = \partial I \times Y \cup I \times Y'$ và $C = I \times Y'$. Bộ ba $(X, A, C)$ có dãy khớp $H_i(A, C) \to H_i(X, C) \to H_i(X, A) \to H_{i-1}(A, C) \to H_{i-1}(X, C)$ của @prop:exc-pair-sequence. Phép chiếu cho $H_i(X, C) \cong H_i(Y, Y')$, vì $I$ co rút được.

Đặt $Z = [\tfrac13, \tfrac23] \times Y'$. Các điểm của $A$ có $0 < t < 1$ tạo thành tập $(0, 1) \times Y'$, tập này mở trong $A$ và nằm trong $C$. Vậy $Z$ đóng trong $A$ và nằm trong phần trong của $C$. Theo @thm:exc-excision, $H_i(A, C) \cong H_i(A \setminus Z, C \setminus Z)$. Cặp $(A \setminus Z, C \setminus Z)$ là hợp rời của hai mảnh mở, một mảnh có $t < \tfrac13$ và một mảnh có $t > \tfrac23$. Ánh xạ $(t, y) \mapsto ((1 - s) t, y)$ biến dạng mảnh thứ nhất lên $(\{ 0 \} \times Y, \{ 0 \} \times Y')$ bên trong chính nó, và mảnh thứ hai biến dạng lên $t = 1$ theo cùng cách. Vậy $H_i(A, C) \cong H_i(Y, Y') \oplus H_i(Y, Y')$. Ánh xạ vào $H_i(X, C) \cong H_i(Y, Y')$ là $(u, v) \mapsto u + v$, vì cả hai phép bao hàm $y \mapsto (0, y)$ và $y \mapsto (1, y)$, theo sau bởi phép chiếu, đều là ánh xạ đồng nhất. Ánh xạ này là toàn ánh, và hạt nhân của nó là $\{ (u, -u) \} \cong H_i(Y, Y')$. Bây giờ tính khớp cho $H_i(X, A) \cong H_{i-1}(Y, Y')$.

Cặp $(D^n, S^{n-1})$ đồng phôi với $(I^n, \partial I^n)$, và $(I^n, \partial I^n) \times (Y, Y') = (I, \partial I) \times \big( (I^{n-1}, \partial I^{n-1}) \times (Y, Y') \big)$, vì cả hai vế có cùng không gian con $\partial I^n \times Y \cup I^n \times Y'$. Quy nạp theo $n$ cho phần còn lại.
:::

## Định lý

::: theorem thm:swhc-leray-hirsch (Định lý Leray-Hirsch) {lean="none: Mathlib có FiberBundle, nhưng không có đối đồng điều kỳ dị hay tích cup"}
Cho $p \colon E \to B$ là một phân thớ với thớ $F$ trên một đáy tốt $B$. Cho $H^*(F; R)$ là một $R$-môđun tự do có một cơ sở hữu hạn gồm các phần tử thuần nhất. Cho $c_1, \dots, c_r \in H^*(E; R)$ là các lớp thuần nhất có bậc $d_1, \dots, d_r$, và giả sử rằng với mỗi $b \in B$, các thu hẹp của chúng tạo thành một cơ sở của $H^*(E_b; R)$. Khi đó với mỗi $i$, ánh xạ
$$ \Phi \colon \bigoplus_{j=1}^r H^{i - d_j}(B; R) \to H^i(E; R) , \qquad (b_j) \mapsto \sum_j p^* b_j \cup c_j $$ {#eq:swhc-leray-hirsch}
là một đẳng cấu. Vậy $H^*(E; R)$ là một môđun tự do trên $H^*(B; R)$ với cơ sở $c_1, \dots, c_r$.
:::

Phát biểu này là **định lý Leray-Hirsch**. Ở đây $H^m(B; R) = 0$ với $m < 0$, và $B$ không cần liên thông. Đáy rỗng được cho phép, và khi đó cả hai vế đều bằng $0$. Một đáy tốt là một không gian như trong @def:clsp-base. Chứng minh dùng cấu trúc CW ở các bước 5 và 6, và dùng tương đương đồng luân ở bước 7. Chương 3 cần một dạng cho các cặp, với tích cup $H^p(E) \times H^q(E, E') \to H^{p+q}(E, E')$ của G5.

::: proposition prop:swhc-relative (Định lý Leray-Hirsch cho các cặp) {lean="none: Mathlib có FiberBundle, nhưng không có đối đồng điều kỳ dị tương đối"}
Cho $(E, E')$ là một cặp phân thớ với thớ $(F, F')$ trên một đáy tốt $B$. Cho $H^*(F, F'; R)$ là tự do với một cơ sở thuần nhất hữu hạn. Cho $c_1, \dots, c_r \in H^*(E, E'; R)$ là các lớp thuần nhất có bậc $d_j$, với các thu hẹp tạo thành một cơ sở của $H^*(E_b, E'_b; R)$ với mỗi $b$. Khi đó $(b_j) \mapsto \sum_j p^* b_j \cup c_j$ là một đẳng cấu $\bigoplus_j H^{i - d_j}(B; R) \to H^i(E, E'; R)$ với mỗi $i$.
:::

@thm:swhc-leray-hirsch là trường hợp $E' = \emptyset$. Chương 3 áp dụng mệnh đề này cho phân thớ đĩa $D(E)$ với tập con mở là $D(E)$ bỏ đi lát cắt không. Tập con này biến dạng lên phân thớ mặt cầu $S(E)$ dọc theo các tia, nên kết quả cũng đúng cho $(D(E), S(E))$.

::: proof
*Kế hoạch.* Với một không gian con $S \subseteq B$, cùng với phân thớ $(E_S, E'_S)$ và các lớp $c_j$ được thu hẹp, ta gọi phát biểu của mệnh đề là phát biểu $\mathrm{LH}(S)$. Ta chứng minh nó cho các điểm, rồi cho các hợp rời, rồi từng ô một bằng các dãy khớp và bổ đề năm. Các phức vô hạn được suy ra bằng các giá compact, và một đáy tốt bằng một tương đương đồng luân. @fig:swhc-leray vẽ hai mảnh của bước 5.

*Ký hiệu.* Với $S \subseteq B$, ta viết $\Phi_S$ cho ánh xạ của phát biểu trên $S$. Cho $S \subseteq T \subseteq B$ với $S$ mở trong $T$. Khi đó $E_S$ và $E'_T$ mở trong $E_T$. Tích cup tương đối của G5 (@eq:cup-relative) cho $\Phi_{T, S} \colon \bigoplus_j H^{i - d_j}(T, S) \to H^i(E_T, E_S \cup E'_T)$, $(b_j) \mapsto \sum_j p^* b_j \cup c_j$. Ta viết $\mathrm{LH}(T, S)$ nếu $\Phi_{T, S}$ là một đẳng cấu với mọi $i$. Mọi ánh xạ giữa các nhóm này ở dưới đây là các phép thu hẹp hoặc các phép cắt bỏ, và $\Phi$ giao hoán với chúng nhờ tính tự nhiên của tích cup.

*Bước 1: các mảnh co rút được.* Cho $S$ co rút được, paracompact và Hausdorff, và cho $s_0 \in S$. Theo phần 5 của @lem:swhc-fibre-homotopy, $(E_S, E'_S) \cong S \times (F, F')$, nên phép bao hàm $(E_{s_0}, E'_{s_0}) \to (E_S, E'_S)$ cảm sinh các đẳng cấu. Ngoài ra $H^*(S) = R$ ở bậc $0$, với phần tử sinh $1$. Ở bậc $i$, nguồn của $\Phi_S$ là môđun tự do trên các chỉ số $j$ có $d_j = i$, và $\Phi_S$ biến $(\lambda_j)$ thành $\sum \lambda_j c_j$. Sau khi thu hẹp lên $E_{s_0}$, đây là cơ sở của thớ. Vậy $\mathrm{LH}(S)$ đúng.

*Bước 2: các hợp rời.* Cho $S$ là hợp của các tập con mở rời nhau $S_\lambda$. Mỗi đơn hình kỳ dị nằm trong một $S_\lambda$, nên $C^*(S) = \prod_\lambda C^*(S_\lambda)$ và $H^*(S) = \prod_\lambda H^*(S_\lambda)$. Điều tương tự đúng cho $E_S$, với các tập con mở $E_{S_\lambda}$, và cho các cặp. Một tích các môđun giao hoán với tổng hữu hạn theo $j$. Vậy $\mathrm{LH}(S)$ đúng nếu $\mathrm{LH}(S_\lambda)$ đúng với mỗi $\lambda$, và điều tương tự đúng cho $\mathrm{LH}(T, S)$ với $T = \bigsqcup T_\lambda$ và $S \cap T_\lambda$ mở trong $T_\lambda$.

*Bước 3: các dãy khớp.* Cho $S$ mở trong $T$. Nếu hai trong ba phát biểu $\mathrm{LH}(T, S)$, $\mathrm{LH}(T)$ và $\mathrm{LH}(S)$ đúng, thì phát biểu thứ ba đúng. Đáy cho dãy khớp của cặp $(T, S)$, lấy tổng theo $j$ với các độ dịch $d_j$. Không gian toàn phần cho dãy khớp của bộ ba $(E_T, E_S \cup E'_T, E'_T)$. Số hạng thứ ba của nó là $H^i(E_S \cup E'_T, E'_T)$. Tập $Z = E'_T \setminus E_S$ đóng trong $E_S \cup E'_T$ và nằm trong tập mở $E'_T$. Vậy phép cắt bỏ (phần 3 của @thm:coh-cohomology-axioms) cho $H^i(E_S \cup E'_T, E'_T) \cong H^i(E_S, E'_S)$. Các ánh xạ $\Phi_{T, S}$, $\Phi_T$ và $\Phi_S$ nối hai dãy với nhau. Các hình vuông có các phép thu hẹp thì giao hoán. Với hình vuông có $\delta$, lấy một đối chu trình $\beta$ của $S$ và mở rộng nó bằng $0$ thành một đối xích $\tilde\beta$ của $T$. Lấy thêm một đối chu trình $\gamma$ của $E_T$ bằng $0$ trên $E'_T$ và biểu diễn $c_j$. Trên các xích là tổng của các đơn hình nằm trong $E_S$ hoặc trong $E'_T$, đối xích $p^\# \tilde\beta \cup \gamma$ là một đối chu trình bằng $0$ trên $E'_T$. Theo @prop:exc-small-chains, các xích này tính được $H^*(E_S \cup E'_T, E'_T)$, và đối chu trình đó biểu diễn $\Phi_S [\beta]$. Vậy $\delta \Phi_S [\beta]$ là lớp của $\delta(p^\# \tilde\beta \cup \gamma) = p^\# \delta \tilde\beta \cup \gamma$, theo @prop:cup-leibniz và $\delta \gamma = 0$. Lớp này là $\Phi_{T, S}(\delta [\beta])$. Bây giờ @prop:exc-five-lemma cho khẳng định.

*Bước 4: các tương đương đồng luân.* Cho $g \colon X \to S$ là một tương đương đồng luân giữa các không gian Hausdorff paracompact. Các lớp $\tilde{g}^* c_j$ thu hẹp thành các cơ sở trên các thớ của $g^* E$. Các ánh xạ $g^*$ và $\tilde{g}^*$ là các đẳng cấu, theo phần 1 của @thm:coh-cohomology-axioms và phần 4 của @lem:swhc-fibre-homotopy, và chúng giao hoán với $\Phi$. Vậy phát biểu đúng trên $X$ cho $g^* E$ khi và chỉ khi $\mathrm{LH}(S)$ đúng.

*Bước 5: số chiều hữu hạn.* Ta chứng minh bằng quy nạp theo $n \geq -1$ rằng phát biểu đúng trên mỗi phức CW $X$ có số chiều không quá $n$. Điều này được chứng minh cho mọi phân thớ và mọi họ lớp như trong giả thiết. Với $n = -1$ phức là rỗng, và với $n = 0$ nó là rời rạc, nên các bước 1 và 2 áp dụng được. Cho $n \geq 1$, và cho $\Phi_\alpha \colon D^n \to X$ là các ánh xạ đặc trưng của các ô $n$ chiều. Đặt
$$ U = X^{n-1} \cup \textstyle\bigcup_\alpha \Phi_\alpha(\{ \tfrac12 < |z| \leq 1 \}) , \qquad V = X \setminus X^{n-1} . $$
Cả hai tập đều mở, vì các nghịch ảnh của chúng qua mọi ánh xạ đặc trưng đều mở. Tập $V$ là hợp rời của các ô mở $n$ chiều, và $W = U \cap V$ là hợp rời của các hình vành khăn mở $A_\alpha = \Phi_\alpha(\{ \tfrac12 < |z| < 1 \})$.

Mỗi ô mở đồng phôi với một hình cầu mở, một không gian mêtric co rút được. Vậy $\mathrm{LH}(V)$ đúng theo các bước 1 và 2. Ánh xạ $z \mapsto \Phi_\alpha(\tfrac34 z)$ là một tương đương đồng luân từ $S^{n-1}$ vào $A_\alpha$, và $S^{n-1}$ là một phức CW có số chiều $n - 1$. Vậy $\mathrm{LH}(A_\alpha)$ đúng theo giả thiết quy nạp và bước 4, và $\mathrm{LH}(W)$ đúng theo bước 2. Bước 3 cho $\mathrm{LH}(V, W)$. Tập đóng $X^{n-1}$ nằm trong tập mở $U$, và tập đóng $E_{X^{n-1}}$ nằm trong tập mở $E_U$. Phép cắt bỏ các tập này biến $(X, U)$ thành $(V, W)$, và biến $(E_X, E_U \cup E')$ thành $(E_V, E_W \cup E'_V)$. Vậy $\mathrm{LH}(X, U)$ đúng.

Theo bước 3, chỉ còn phải chứng minh $\mathrm{LH}(U)$. Với $m \geq 3$, đặt $N_m = X^{n-1} \cup \bigcup_\alpha \Phi_\alpha(\{ \tfrac12 + \tfrac1m \leq |z| \leq 1 \})$. Tập này đóng trong $X$, và $X$ paracompact theo @prop:clsp-cw-paracompact, nên $N_m$ paracompact. Thật vậy, với một phủ mở của $N_m$, mở rộng mỗi tập thành một tập mở của $X$, thêm $X \setminus N_m$, lấy một phủ mở mịn hơn hữu hạn địa phương, và lấy giao của nó với $N_m$. Ngoài ra $N_m$ có tôpô thương của $X^{n-1}$ và các hình vành khăn đóng. Lý do là một tập con của $N_m$ đóng trong $X$ khi và chỉ khi các nghịch ảnh của nó qua mọi ánh xạ đặc trưng đều đóng. Các ánh xạ $\Phi_\alpha(z) \mapsto \Phi_\alpha(((1 - s) + s / |z|) z)$, cùng với ánh xạ đồng nhất trên $X^{n-1}$, tạo thành một phép biến dạng của $N_m$ lên $X^{n-1}$. Chúng liên tục theo @lem:htpy-quotient-product. Vậy phép bao hàm $X^{n-1} \to N_m$ là một tương đương đồng luân, và theo phần 4 của @lem:swhc-fibre-homotopy, phép bao hàm $(E_{X^{n-1}}, E'_{X^{n-1}}) \to (E_{N_m}, E'_{N_m})$ cảm sinh các đẳng cấu trên đồng điều với hệ số trong $\mathbb{Z}$.

Cho $K$ là một tập con compact của $E_U$. Khi đó $p(K)$ compact và đóng trong $X$, và theo @thm:cw-compact-finite nó chỉ gặp hữu hạn ô. Với mỗi ô $n$ chiều như thế, tập compact $\Phi_\alpha^{-1}(p(K))$ nằm trong $\{ |z| > \tfrac12 \}$, nên nó nằm trong $\{ |z| \geq \tfrac12 + \tfrac1m \}$ với một $m$ nào đó. Vậy $K$ nằm trong một $E_{N_m}$ nào đó. Theo @lem:swhc-compact-support, phép bao hàm $(E_{X^{n-1}}, E'_{X^{n-1}}) \to (E_U, E'_U)$ cảm sinh các đẳng cấu trên đồng điều. Các nhóm xích kỳ dị là tự do, nên theo @cor:coh-quasi-iso nó cảm sinh các đẳng cấu trên đối đồng điều với hệ số trong $R$. Điều tương tự đúng cho chính phép bao hàm $X^{n-1} \to U$. Giả thiết quy nạp cho $\mathrm{LH}(X^{n-1})$, nên $\mathrm{LH}(U)$ đúng, và bước 3 cho $\mathrm{LH}(X)$.

*Bước 6: số chiều vô hạn.* Cho $X$ là một phức CW, và cho $X^m$ là các khung của nó. Lấy $U$ như ở bước 5 bên trong $X^{m+1}$, với $m + 1$ thay cho $n$. Bước 5 đã chứng tỏ rằng $(E_{X^m}, E') \to (E_U, E')$ cảm sinh các đẳng cấu trên đồng điều, trong đó $E'$ chỉ phần của $E'$ nằm trên cùng tập đó. Theo phép cắt bỏ, $H_i(E_{X^{m+1}}, E_U \cup E') \cong H_i(E_V, E_W \cup E'_V)$. Theo phần 5 của @lem:swhc-fibre-homotopy và bước 2, nhóm này là một tổng của các nhóm $H_i((B^{m+1}, A) \times (F, F'))$, trong đó $B^{m+1}$ là hình cầu mở và $A$ là hình vành khăn mở. Phép cắt bỏ $S^m \times F$ biến nhóm này thành $H_i((D^{m+1}, D') \times (F, F'))$ với $D' = \{ \tfrac12 < |z| \leq 1 \}$. Phép bao hàm $(D^{m+1}, S^m) \to (D^{m+1}, D')$ là một tương đương đồng luân của các cặp, với nghịch đảo $\rho(z) = 2z$ khi $|z| \leq \tfrac12$ và $\rho(z) = z / |z|$ trong trường hợp còn lại, và với các phép đồng luân $(1 - s) z + s \rho(z)$. Vậy nhóm đó là $H_i((D^{m+1}, S^m) \times (F, F'))$. Theo @lem:swhc-suspension, nó bằng $0$ với $i < m + 1$. Phép cắt bỏ $E' \setminus E_U$, tập đóng trong $E_U \cup E'$ và nằm trong tập mở $E'$, cho $H_i(E_U \cup E', E') \cong H_i(E_U, E')$ như ở bước 3. Bây giờ dãy của bộ ba $(E_{X^{m+1}}, E_U \cup E', E')$ chứng tỏ rằng $H_i(E_{X^m}, E') \to H_i(E_{X^{m+1}}, E')$ là một đẳng cấu với $i < m$.

Mỗi tập con compact của $E_X$ nằm trên một tập compact của $X$, và theo @thm:cw-compact-finite tập này nằm trong một $X^{m'}$ nào đó. Vậy theo @lem:swhc-compact-support, $H_i(E_{X^m}, E') \to H_i(E_X, E')$ là một đẳng cấu với $i < m$. Dãy của @thm:coh-uct là tự nhiên, nên bổ đề năm cho các đẳng cấu $H^i(E_X, E'; R) \to H^i(E_{X^m}, E'; R)$ với $i \leq m - 1$. Đáy cho điều tương tự, theo phần 3 của @lem:cell-skeleta, @thm:coh-uct và bổ đề năm. Cố định $i$ và lấy $m \geq i + 1$. Khi đó, sau các đẳng cấu này, $\Phi_X$ ở bậc $i$ là $\Phi_{X^m}$ ở bậc $i$, và $\Phi_{X^m}$ là một đẳng cấu theo bước 5.

*Bước 7: một đáy tốt.* Có một tương đương đồng luân $h \colon X \to B$ từ một phức CW $X$. Theo @prop:clsp-cw-paracompact, $X$ paracompact và Hausdorff. Bước 6 cho phát biểu trên $X$ với $h^* E$, và bước 4 cho $\mathrm{LH}(B)$.
:::

::: figure fig:swhc-leray {fig=g11-swhc-leray width=0.97}
(a) Một phân thớ trên đĩa $X = D^2$, với một ô ở mỗi số chiều $0$, $1$ và $2$. Các thớ được vẽ thành các đoạn thẳng. (b) Hai mảnh mở của bước 5. Tập $U$ là đường tròn biên $X^1$ cùng với một vành cổ mở, và nó biến dạng lên $X^1$. Tập $V$ là đĩa mở. Chúng gặp nhau ở hình vành khăn $W$.
:::

Trường hợp đơn giản nhất là một tích. Lấy $E = X \times F$ và $c_j = \mathrm{pr}_F^* e_j$ với một cơ sở $e_j$ của $H^*(F; R)$. Thu hẹp của $c_j$ lên mỗi thớ là $e_j$. Điều này cho một định lý Künneth.

::: corollary cor:swhc-kunneth (Tích) {lean="none: Mathlib không có đối đồng điều kỳ dị hay tích chéo"}
Cho $X$ là một đáy tốt, và cho $H^*(F; R)$ là tự do với một cơ sở thuần nhất hữu hạn $e_1, \dots, e_r$. Khi đó mỗi lớp của $H^*(X \times F; R)$ có dạng $\sum_j \mathrm{pr}_X^* b_j \cup \mathrm{pr}_F^* e_j$ với các $b_j \in H^*(X; R)$ duy nhất. Giả thiết này thỏa mãn nếu $R$ là một trường và $F$ là một phức CW hữu hạn.
:::

::: proof
@thm:swhc-leray-hirsch áp dụng được cho phân thớ tầm thường $X \times F$. Với một trường, môđun $H^*(F; R)$ là tự do. Nó có hạng hữu hạn, vì theo @thm:cell-cellular-singular và @thm:coh-uct, mỗi nhóm có số chiều hữu hạn, và nó bằng $0$ ở trên số chiều của $F$.
:::

::: check chk:swhc-leray-hirsch

1. Cho $E = S^1 \times S^1 \to S^1$ là phép chiếu, và $R = \mathbb{Z}$. Những lớp $c_j$ nào thỏa mãn giả thiết? Định lý cho gì với $H^1(E; \mathbb{Z})$?
2. Cho $E \to S^1$ là dải Möbius bỏ đi lát cắt không, nên thớ là $\mathbb{R} \setminus 0$. Hãy chứng tỏ rằng không lớp nào của $H^0(E; \mathbb{Z}/2)$ thu hẹp thành lớp của thớ bằng $1$ trên một nửa và bằng $0$ trên nửa kia. Vì sao điều này không mâu thuẫn với định lý?
3. Chứng minh dùng ở đâu giả thiết cơ sở của $H^*(F; R)$ là hữu hạn?
:::
