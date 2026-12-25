---
title: "Phân thớ và dãy khớp"
source: content/G12-lie-groups/03-closed-subgroups/06-gsub-bundles.md
source_hash: "bf8c8927"
translator: agent
reviewed_by: ""
---

Ánh xạ $\Psi$ của @eq:gsub-tube không chỉ nói rằng $G/H$ là một đa tạp. Trên một tập nhỏ các lớp kề, nhóm $G$ là tích của tập này với $H$.

::: definition def:gsub-principal-bundle (Phân thớ chính) {lean="none: Mathlib có phân thớ, nhưng không có phân thớ chính"}
Cho $H$ là một nhóm Lie. Một **phân thớ chính** với nhóm $H$ là một ánh xạ trơn $p \colon P \to M$ cùng một tác động phải trơn của $H$ lên $P$, sao cho $M$ được phủ bởi các tập mở $N$ với các vi phôi
$$ \Psi \colon N \times H \to p^{-1}(N) , \qquad p(\Psi(m, h)) = m , \quad \Psi(m, h)h' = \Psi(m, hh') . $$ {#eq:gsub-local-trivial}
:::

Vậy mỗi thớ $p^{-1}(m)$ là một quỹ đạo của $H$, và chỉ $e \in H$ có một điểm bất động trên $P$. Một ánh xạ $\Psi$ như trong định nghĩa là một [[local-trivialization|tầm thường hóa địa phương]].

::: theorem thm:gsub-bundle (Nhóm là một phân thớ trên thương) {lean="none: phát biểu dùng phân thớ chính, mà Mathlib không có"}
Cho $H$ là một nhóm con đóng của một nhóm Lie $G$. Khi đó $\pi \colon G \to G/H$ là một phân thớ chính với nhóm $H$, tác động lên $G$ bởi $(g, h) \mapsto gh$.
:::

::: proof
Với $g \in G$, cho $N_g$ và $\sigma_g$ như trong chứng minh của @thm:gsub-quotient, và đồng nhất $N_g$ với $V$ qua bản đồ $\varphi_g$. Ánh xạ $(Y, h) \mapsto g\Psi(Y, h) = g(\exp Y)h$ là một vi phôi từ $V \times H$ lên $\pi^{-1}(N_g)$. Giá trị của nó nằm trong lớp kề $\varphi_g(Y)$, và phép nhân phải với $h'$ đổi $h$ thành $hh'$.
:::

::: example ex:gsub-frames (Các khung của mặt cầu)
Cho $\pi \colon SO(3) \to S^2$, $\pi(A) = Ae_3$. Thớ trên $p$ là tập các ma trận $(v, w, p)$ với $v, w$ là một cơ sở trực chuẩn có hướng của mặt phẳng tiếp xúc tại $p$, và nó là một đường tròn. Trên một đường vĩ tuyến, các khung tạo thành một mặt xuyến (@fig:gsub-bundle). Nhưng $SO(3)$ không phải là tích $S^2 \times SO(2)$ (@exr:gsub-frames).
:::

::: figure fig:gsub-bundle {fig=g12-gsub-bundle width=1.0}
Phân thớ $SO(3) \to S^2$ trên một đường vĩ tuyến. (a) Tại mỗi điểm $p$ của đường tròn, một khung $(v, w)$ của mặt phẳng tiếp xúc, với $v$ dọc theo đường tròn. (b) Mọi khung trên đường tròn tạo thành một mặt xuyến. Các tọa độ của nó là vị trí của $p$ và góc mà khung được xoay. Đường cong nằm ngang là cách chọn trong (a), và đường tròn thẳng đứng là một thớ.
:::

## Phép nâng

Cho $I = [0, 1]$, và cho $\Pi_n = (I^n \times \{0\}) \cup (\partial I^n \times I)$, đáy và các mặt bên của khối lập phương $I^{n+1}$. Với $n = 0$, đó là điểm $0$ của $I$.

::: lemma lem:gsub-homotopy-lifting (Phép nâng các đồng luân) {lean="none: Mathlib chỉ có phép nâng các đồng luân cho các ánh xạ phủ"}
Cho $p \colon P \to M$ là một phân thớ chính. Cho $F \colon I^n \times I \to M$ liên tục, và cho $f \colon \Pi_n \to P$ liên tục với $p \circ f = F$ trên $\Pi_n$. Khi đó có một ánh xạ liên tục $\tilde F \colon I^n \times I \to P$ với $p \circ \tilde F = F$ và $\tilde F = f$ trên $\Pi_n$.
:::

::: proof
Trước hết cho $P = N \times H$. Khi đó $f = (F, f_2)$ với $f_2 \colon \Pi_n \to H$. Phép chiếu khối lập phương từ một điểm nằm phía trên tâm của mặt trên của nó là một phép co rút $r \colon I^n \times I \to \Pi_n$. Ánh xạ $\tilde F = (F, f_2 \circ r)$ là một phép nâng.

Trong trường hợp tổng quát, theo @thm:cpt-lebesgue-number có một $m$ sao cho $F$ đưa mỗi khối lập phương cạnh $1/m$ của lưới trong $I^n \times I$ vào một tập mở $N$ có một tầm thường hóa địa phương. Ta dựng $\tilde F$ trên các lớp $I^n \times [i/m, (i+1)/m]$ lần lượt từng lớp, bắt đầu từ đáy. Trong một lớp, ta xét các mặt $D$ của lưới của $I^n$ theo thứ tự số chiều của chúng, từ các điểm đi lên. Nếu $D$ nằm trong $\partial I^n$ thì $f$ cho $\tilde F$ trên $D \times [i/m, (i+1)/m]$. Nếu không, $\tilde F$ đã biết trên đáy của hộp này và trên các mặt bên của nó, vì chúng nằm trên các mặt có số chiều nhỏ hơn. Trường hợp thứ nhất mở rộng nó ra cả hộp. Các phần khớp nhau ở nơi chúng gặp nhau, nên chúng tạo thành một ánh xạ liên tục.
:::

Với $n = 0$, bổ đề nâng các đường đi. Phép nâng không duy nhất nếu $\dim H > 0$.

## Dãy khớp

Cố định các điểm gốc $e \in G$ và $e \in H$, và $o = eH \in G/H$. Cho $i \colon H \to G$ là phép bao hàm. Với một nhóm Lie $G$, cho $\pi_0(G)$ là tập các thành phần của nó. Nó là nhóm $G/G_0$. Tập $\pi_0(G/H)$ nói chung không có tích, mà chỉ có điểm gốc, tức là thành phần của $o$. Dãy dưới đây là *khớp* tại một chỗ nếu ảnh của ánh xạ đi vào là hạt nhân của ánh xạ tiếp theo. Hạt nhân là tập các phần tử đi đến phần tử đơn vị hoặc đến điểm gốc. Giữa các nhóm, đó là nghĩa thông thường của một [[exact-sequence|dãy khớp]].

Cho $\gamma$ là một vòng trong $G/H$ tại $o$. Theo @lem:gsub-homotopy-lifting với $n = 0$, có một đường đi $g$ trong $G$ với $g(0) = e$ và $\pi \circ g = \gamma$. Khi đó $g(1) \in H$, và ta định nghĩa
$$ \partial \colon \pi_1(G/H, o) \to \pi_0(H) , \qquad \partial[\gamma] = \text{thành phần của } g(1)^{-1} . $$ {#eq:gsub-boundary}

::: theorem thm:gsub-exact-sequence (Dãy khớp của một thương) {lean="none: Mathlib có các nhóm đồng luân, nhưng không có dãy khớp dài của một phân thớ"}
Cho $H$ là một nhóm con đóng của một nhóm Lie $G$. Ta không đòi hỏi $G$ hoặc $H$ liên thông. Dãy
$$ \pi_1(H) \xrightarrow{i_*} \pi_1(G) \xrightarrow{\pi_*} \pi_1(G/H) \xrightarrow{\partial} \pi_0(H) \xrightarrow{i_*} \pi_0(G) \xrightarrow{\pi_*} \pi_0(G/H) $$ {#eq:gsub-sequence}
là khớp, và ánh xạ cuối cùng là toàn ánh. Bốn ánh xạ đầu là các đồng cấu nhóm. Nếu mỗi ánh xạ liên tục $S^2 \to G/H$ đồng luân với một ánh xạ hằng thì $i_* \colon \pi_1(H) \to \pi_1(G)$ là đơn ánh.
:::

::: proof
*Ánh xạ $\partial$.* Cho $F$ là một đồng luân của các vòng tại $o$ từ $\gamma$ đến $\gamma'$, và cho $g, g'$ là các phép nâng từ $e$. Viết $F(s, t)$ với $t$ dọc theo các vòng. Ta nâng $F$ bằng bổ đề với $n = 1$, ở đó các vai trò là: đáy $t = 0$ với phép nâng hằng $e$, và các cạnh bên $s = 0$ và $s = 1$ với $g$ và $g'$. Trên cạnh trên $t = 1$, phép nâng là một đường đi trong $H$ từ $g(1)$ đến $g'(1)$. Vậy $\partial$ được định nghĩa tốt. Cho $g_1, g_2$ là các phép nâng của $\gamma_1, \gamma_2$, và $h_1 = g_1(1)$. Đường đi $t \mapsto g_2(t)h_1$ nâng $\gamma_2$ và bắt đầu tại $h_1$. Vậy $g_1$ rồi đến đường đi này nâng $\gamma_1 \cdot \gamma_2$. Điểm cuối là $g_2(1)g_1(1)$, với nghịch đảo $g_1(1)^{-1}g_2(1)^{-1}$. Do đó $\partial$ là một đồng cấu.

*Tại $\pi_1(G)$.* Một vòng trong $H$ đi đến một vòng hằng. Cho $g$ là một vòng trong $G$ tại $e$ sao cho $\pi \circ g$ đồng luân với vòng hằng bằng một đồng luân của các vòng $F(t, s)$. Nâng $F$ với $g$ trên đáy $s = 0$ và $e$ trên các cạnh bên. Trên cạnh trên $s = 1$, phép nâng là một vòng trong $H$. Vậy $[g] \in i_*\pi_1(H)$.

*Tại $\pi_1(G/H)$.* Nếu $g$ là một vòng trong $G$ thì nó nâng $\pi \circ g$, và $\partial[\pi \circ g]$ là thành phần của $e$. Đảo lại, cho $g$ là một phép nâng của $\gamma$ với $g(1) \in H_0$. Cho $c$ là một đường đi trong $H_0$ từ $g(1)$ đến $e$. Khi đó $g \cdot c$ là một vòng trong $G$, và $\pi \circ (g \cdot c)$ là $\gamma$ rồi đến một đường đi hằng. Vậy $[\gamma] = \pi_*[g \cdot c]$.

*Tại $\pi_0(H)$.* Trong $G$, phép nâng $g$ của $\gamma$ nối $e$ với $g(1)$, nên $g(1)^{-1} \in G_0$. Đảo lại, cho $h \in H \cap G_0$, và cho $g$ là một đường đi trong $G$ từ $e$ đến $h^{-1}$. Khi đó $\pi \circ g$ là một vòng tại $o$, và $\partial$ đưa lớp của nó đến thành phần của $h$.

*Tại $\pi_0(G)$.* Nếu $g \in G$ nằm trong một thành phần chứa một $h \in H$ thì $gH$ nằm trong thành phần của $hH = o$. Đảo lại, cho $\gamma$ là một đường đi trong $G/H$ từ $gH$ đến $o$. Một phép nâng bắt đầu tại $g$ kết thúc trong $H$. Vậy thành phần của $g$ chứa một phần tử của $H$. Ánh xạ cuối cùng là toàn ánh vì $\pi$ là toàn ánh.

*Tính đơn ánh.* Cho $c$ là một vòng trong $H$ đồng luân với vòng hằng trong $G$. Đồng luân là một ánh xạ $F \colon I^2 \to G$ với $c$ trên đáy và $e$ trên ba cạnh kia. Vậy $\pi \circ F$ là hằng trên $\partial I^2$, và nó là $\hat f \circ q$ với ánh xạ thương $q \colon I^2 \to I^2/\partial I^2 = S^2$ và một ánh xạ liên tục $\hat f \colon S^2 \to G/H$. Nếu $\hat f$ đồng luân với một ánh xạ hằng thì nó mở rộng được thành một ánh xạ liên tục $\hat F$ của quả cầu $D^3$: trên mặt cầu bán kính $r$, ta dùng đồng luân tại thời điểm $1 - r$. Cho $b = q(\partial I^2)$. Ánh xạ
$$ I^2 \times I \to G/H , \qquad (x, s) \mapsto \hat F((1 - s)q(x) + sb) $$
là $\pi \circ F$ với $s = 0$. Nó là $o$ với $s = 1$ và với $x \in \partial I^2$. Nâng nó bằng bổ đề với $n = 2$, ở đó phép nâng là $F(x)$ với $s = 0$ và, trên các mặt bên, là $F(x)$ với mọi $s$. Với $s = 1$, phép nâng là một ánh xạ $I^2 \to H$ có cùng các giá trị như $F$ trên $\partial I^2$. Vậy $c$ đồng luân với vòng hằng trong $H$.
:::

::: example ex:gsub-sequence-so3 (Vì sao $S^2$ quan trọng)
Với $SO(3) \to S^2$ và $H = SO(2)$, dãy bắt đầu bằng $\mathbb{Z} \to \pi_1(SO(3)) \to 1$. Vậy vòng xoay đầy đủ quanh $e_3$ sinh ra $\pi_1(SO(3))$, một nhóm có hai phần tử, và $i_*$ không phải là đơn ánh. Ánh xạ đồng nhất của $S^2$ không đồng luân với một ánh xạ hằng (@cor:pou-sphere-identity, cũng dùng một ánh xạ trơn ở gần một ánh xạ liên tục).
:::

::: check chk:gsub-bundles
1. Cho $H = \{\pm I\}$ trong $G = SU(2)$. Viết dãy khớp và tìm $\pi_1(SO(3))$ từ nó.
2. Cho $G/H$ đơn liên và $G$ liên thông. Chứng minh rằng $H$ liên thông.
3. Một phân thớ chính $\pi \colon G \to G/H$ có một lát cắt trơn $s$, tức là một ánh xạ với $\pi \circ s = \mathrm{id}$. Chứng minh rằng $G$ vi phôi với $G/H \times H$.
:::
