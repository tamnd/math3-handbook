---
title: "Các đường cong kỳ dị"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/05-rrcv-singular.md
source_hash: "635456cf"
translator: agent
reviewed_by: ""
---

Trong mục này $k$ là đóng đại số, và $C$ là một đường cong rút gọn trên $k$ với các thành phần $C_1, \dots, C_s$.

## Cái giá của một điểm kỳ dị

Gọi $\pi : \widetilde{C} \to C$ là hợp rời của các [[normalization-of-scheme|chuẩn hóa]] của các $C_i$. Đường cong $\widetilde{C}$ là trơn, và $\pi$ là hữu hạn (@thm:mph-normalization). Với một điểm $P$ của $C$, gọi $\widetilde{\mathcal{O}}_P$ là thớ của $\pi_\ast\mathcal{O}_{\widetilde{C}}$ tại $P$. Đó là bao đóng nguyên của $\mathcal{O}_{C, P}$ trong tích của các trường hàm của những thành phần đi qua $P$. Vì $C$ là rút gọn, ta có một dãy khớp
$$ 0 \to \mathcal{O}_C \to \pi_\ast\mathcal{O}_{\widetilde{C}} \to \mathcal{S} \to 0 , $$ {#eq:rrcv-normalization}
trong đó $\mathcal{S}$ có giá hữu hạn. Đặt $\delta_P = \dim_k\mathcal{S}_P = \dim_k\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$. Với các đường cong bất khả quy, đây là số trong @def:blw-delta. Số này bằng $0$ khi và chỉ khi $P$ là một điểm trơn.

::: proposition prop:rrcv-singular-genus (Giống của một đường cong kỳ dị) {lean="none: Mathlib không có giống số học của một đường cong"}
Cho $k$ là đóng đại số và $C$ là một đường cong rút gọn liên thông trên $k$. Gọi $g_1, \dots, g_s$ là các giống của các chuẩn hóa của các thành phần của $C$. Khi đó
$$ h^1(\mathcal{O}_C) = p_a(C) = \sum_{i=1}^s (g_i - 1) + 1 + \sum_{P \in C}\delta_P . $$ {#eq:rrcv-singular-genus}
:::

::: proof
Đặc trưng Euler của @eq:rrcv-normalization cho ta $\chi(\mathcal{O}_C) = \sum_i (1 - g_i) - \sum_P\delta_P$. Hơn nữa $p_a = 1 - \chi(\mathcal{O}_C)$, với $h^0(\mathcal{O}_C) = 1$ theo @prop:vlc-constants.
:::

Kết quả này mở rộng @thm:blw-genus từ các đường cong phẳng sang mọi đường cong rút gọn. @fig:rrcv-delta cho thấy các điểm kỳ dị đơn giản nhất.

::: figure fig:rrcv-delta {fig=g14-rrcv-delta width=0.98}
Một điểm nút, một điểm lùi, một điểm tự tiếp xúc (tacnode) và một điểm bội ba trong mặt phẳng, kèm theo số $\delta$ các điều kiện mà một hàm trên chuẩn hóa phải thỏa mãn để là một hàm trên đường cong.
:::

::: example ex:rrcv-three-lines (Một đường bậc bốn, và ba đường thẳng)
Một đường bậc bốn phẳng có $p_a = 3$ (@eq:sfin-plane-genus). Nếu nó bất khả quy và có đúng một điểm kỳ dị, với $\delta_P = 1$ tại điểm đó, thì chuẩn hóa của nó có giống $2$.

Ba đường thẳng đi qua một điểm trong một mặt phẳng lập thành một đường bậc ba, nên $p_a = 1$. Công thức nói rằng $1 = -3 + 1 + \delta$, nên $\delta = 3$. Ba trục tọa độ của không gian cũng gặp nhau tại một điểm $P$. Ở đây $\mathcal{O}_{C, P}$ gồm mọi bộ ba trong $\widetilde{\mathcal{O}}_P$ có cùng giá trị tại ba điểm nằm trên $P$. Thật vậy, một bộ ba $(a, b, c)$ với giá trị chung $e$ là thu hẹp của $a(x) + b(y) + c(z) - 2e$. Vậy $\delta = 2$ và $p_a = 0$.
:::

::: lemma lem:rrcv-delta-one (Các điểm có một điều kiện) {lean="none: được để lại cho một lượt sau"}
Cho $k$ là đóng đại số, $C$ là một đường cong rút gọn và $P$ là một điểm với $\delta_P = 1$. Khi đó iđêan tối đại $\mathfrak{m}_P$ của $\mathcal{O}_{C, P}$ là một iđêan của $\widetilde{\mathcal{O}}_P$, và một trong hai khẳng định sau đúng.

1. Có đúng hai điểm $P_1, P_2$ nằm trên $P$, và $\mathcal{O}_{C, P} = \{a \in \widetilde{\mathcal{O}}_P : a(P_1) = a(P_2)\}$.
2. Có đúng một điểm $P'$ nằm trên $P$. Nếu $t$ sinh ra iđêan tối đại của điểm này thì $\mathcal{O}_{C, P} = k + t^2\widetilde{\mathcal{O}}_P$.
:::

::: proof
Môđun $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$ trên $\mathcal{O}_{C, P}$ có độ dài $1$, nên $\mathfrak{m}_P$ triệt tiêu môđun này. Do đó $\mathfrak{m}_P\widetilde{\mathcal{O}}_P \subseteq \mathcal{O}_{C, P}$. Iđêan $\mathfrak{m}_P\widetilde{\mathcal{O}}_P$ không chứa $1$, vì mọi điểm nằm trên $P$ đều là không điểm của $\mathfrak{m}_P$. Vậy iđêan đó là $\mathfrak{m}_P$, và $\dim_k\widetilde{\mathcal{O}}_P/\mathfrak{m}_P = 2$. Các iđêan của $\widetilde{\mathcal{O}}_P$ có đối chiều $2$ ứng với các ước $P_1 + P_2$ và $2P'$ nằm trên $P$. Cuối cùng $\mathcal{O}_{C, P} = k + \mathfrak{m}_P$.
:::

Một điểm như trong phần 1 là một *điểm nút*, và một điểm như trong phần 2 là một *điểm lùi*. Một **đường cong có điểm nút** là một đường cong rút gọn không có điểm kỳ dị nào khác ngoài các điểm nút. Tại một điểm nút, hai nhánh có thể thuộc cùng một thành phần hoặc thuộc hai thành phần.

## Các phân thớ đường

::: theorem thm:rrcv-singular-picard (Nhóm Picard của một đường cong kỳ dị) {lean="none: Mathlib có nhóm Picard của một vành, nhưng không có nhóm Picard của một đường cong xạ ảnh"}
Cho $k$ là đóng đại số và $C$ là một đường cong rút gọn trên $k$ với chuẩn hóa $\pi : \widetilde{C} \to C$ như trên.

1. Có một dãy khớp
$$ 1 \to H^0(C, \mathcal{O}_C^\times) \to H^0(\widetilde{C}, \mathcal{O}_{\widetilde{C}}^\times) \to \bigoplus_{P}\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times \to \operatorname{Pic} C \xrightarrow{\ \pi^\ast\ } \operatorname{Pic}\widetilde{C} \to 1 , $$ {#eq:rrcv-picard}
   trong đó $P$ chạy qua các điểm kỳ dị.
2. Nhóm $\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times$ là $k^\times$ tại một điểm nút, qua $a \mapsto a(P_1)/a(P_2)$. Nhóm này là nhóm cộng $k$ tại một điểm lùi, qua $a_0 + a_1t + \cdots \mapsto a_1/a_0$.
:::

::: proof

1. Bó $\pi_\ast\mathcal{O}_{\widetilde{C}}^\times/\mathcal{O}_C^\times$ tập trung tại hữu hạn điểm kỳ dị, với các thớ $\widetilde{\mathcal{O}}_P^\times/\mathcal{O}_{C, P}^\times$. Vậy $H^0$ của bó này là tổng của các thớ đó, và $H^1$ của nó bằng $0$. Theo @cor:shfc-picard, $H^1(C, \mathcal{O}_C^\times) = \operatorname{Pic} C$. Vậy dãy khớp dài chính là @eq:rrcv-picard với $H^1(C, \pi_\ast\mathcal{O}_{\widetilde{C}}^\times)$ ở vị trí của $\operatorname{Pic}\widetilde{C}$. Theo phần 2 của @cor:shfc-leray, hai nhóm này bằng nhau nếu $R^1\pi_\ast\mathcal{O}_{\widetilde{C}}^\times = 0$. Khi đó ánh xạ cuối cùng là $\pi^\ast$, vì cả hai ánh xạ đều kéo lùi các hàm chuyển của một phân thớ đường. Cho $V$ là một lân cận afin của một điểm $P$ sao cho mọi thành phần của $V$ đều chứa $P$. Theo @prop:shfc-direct-image, ta phải chỉ ra rằng mỗi phân thớ đường $\mathcal{M}$ trên $\pi^{-1}(V)$ đều tầm thường trên $\pi^{-1}(V')$ với một lân cận $V'$ nhỏ hơn. Lược đồ $\pi^{-1}(V)$ là afin, nên $\mathcal{M}$ có một lát cắt có giá trị khác không tại hữu hạn điểm nằm trên $P$. Các không điểm của lát cắt này lập thành một tập hữu hạn. Hãy bỏ ảnh của tập này khỏi $V$.
2. Tại một điểm nút, ánh xạ $a \mapsto a(P_1)/a(P_2)$ là một đồng cấu toàn ánh lên $k^\times$, và hạt nhân của nó là $\mathcal{O}_{C, P}^\times$ theo @lem:rrcv-delta-one. Tại một điểm lùi, $(a_0 + a_1t)(b_0 + b_1t) \equiv a_0b_0 + (a_0b_1 + a_1b_0)t$ modulo $t^2$. Vậy $a \mapsto a_1/a_0$ là một đồng cấu toàn ánh lên $k$, và hạt nhân của nó gồm các phần tử có $a_1 = 0$.
:::

Vậy một phân thớ đường trên một đường cong có điểm nút là một phân thớ đường trên chuẩn hóa cùng với một phép dán: ứng với mỗi điểm nút, đó là một đẳng cấu giữa các thớ của phân thớ này tại $P_1$ và $P_2$.

::: example ex:rrcv-nodal-cubic (Các đường bậc ba kỳ dị)
Cho $C$ là một đường bậc ba phẳng bất khả quy có một điểm nút. Chuẩn hóa của nó là $\mathbb{P}^1$. Các phần tử khả nghịch toàn cục trên cả hai đường cong đều là các hằng số. Vậy $1 \to k^\times \to \operatorname{Pic} C \to \mathbb{Z} \to 0$ là khớp. Dãy này chẻ ra, vì $\mathbb{Z}$ là tự do, và $\operatorname{Pic} C \cong k^\times \times \mathbb{Z}$. Với một điểm lùi, ta được $k \times \mathbb{Z}$. Vậy các lớp bậc $0$ lập thành nhóm $k^\times$ hoặc $k$. Với một đường bậc ba trơn, chúng lập thành nhóm các điểm của đường cong (@prop:rrcv-genus-one).
:::

## Các dạng vi phân tại một điểm kỳ dị

Bó $\omega^\circ$ cũng có một mô tả trên chuẩn hóa (@fig:rrcv-node). Gọi $\Omega_K$ là không gian các dạng hữu tỉ trên $\widetilde{C}$, tức là các họ gồm một dạng hữu tỉ cho mỗi thành phần.

::: proposition prop:rrcv-nodal-dualizing (Bó đối ngẫu hóa của một đường cong rút gọn) {lean="none: Mathlib không có các bó đối ngẫu hóa"}
Cho $k$ là đóng đại số và $C$ là một đường cong rút gọn trên $k$ với chuẩn hóa $\pi : \widetilde{C} \to C$.

1. Bó đối ngẫu hóa $\omega^\circ_C$ là bó các dạng hữu tỉ $\omega$ trên $\widetilde{C}$ sao cho tại mỗi điểm $P$ của tập mở đang xét ta có
$$ \sum_{\pi(P') = P}\operatorname{Res}_{P'}(a\omega) = 0 \qquad \text{với mọi } a \in \mathcal{O}_{C, P} . $$ {#eq:rrcv-rosenlicht}

2. Tại một điểm nút, đó là các dạng có nhiều nhất là các cực điểm đơn tại $P_1$ và $P_2$ và có $\operatorname{Res}_{P_1}\omega + \operatorname{Res}_{P_2}\omega = 0$. Bó $\omega^\circ_C$ là khả nghịch tại đó. Vậy một đường cong có điểm nút là Gorenstein, và $\deg\omega^\circ_C = 2p_a - 2$.
:::

::: figure fig:rrcv-node {fig=g14-rrcv-node width=0.9}
Một điểm nút và hai nhánh của nó. Một lát cắt của bó đối ngẫu hóa là một dạng vi phân trên chuẩn hóa với các cực điểm đơn tại hai điểm nằm trên điểm nút. Hai thặng dư đối nhau.
:::

::: proof

1. Chứng minh đặt $\omega^\circ_C$ vào giữa $\pi_\ast\Omega_{\widetilde{C}}$ và bó của @eq:rrcv-rosenlicht, rồi so sánh các độ dài.

   *Bó này gồm các dạng hữu tỉ.* Ta có $\operatorname{Hom}(\kappa(P), \omega^\circ_C) = H^1(\kappa(P))^\vee = 0$ với mỗi điểm $P$. Vậy $\omega^\circ_C$ không có lát cắt khác không nào có giá hữu hạn. Theo @thm:sdua-residues, trên mỗi thành phần của $\widetilde{C}$, bó các vi phân cùng với tổng các thặng dư là bó đối ngẫu hóa. Vậy $\Omega_{\widetilde{C}}$ cùng với tổng của mọi thặng dư là bó đối ngẫu hóa của hợp rời $\widetilde{C}$, và @prop:sdua-finite cho ta
$$ \pi_\ast\Omega_{\widetilde{C}} \cong \mathcal{H}om(\pi_\ast\mathcal{O}_{\widetilde{C}}, \omega^\circ_C) , \qquad e(\varphi) = \varphi(1) , \qquad \operatorname{res} = \operatorname{tr}_C \circ\, e_\ast . $$
   Tại các điểm tổng quát, $\pi$ là một đẳng cấu, nên ở đó $e : \pi_\ast\Omega_{\widetilde{C}} \to \omega^\circ_C$ là một đẳng cấu. Cả hai bó đều không có lát cắt khác không nào có giá hữu hạn. Vậy $e$ là đơn ánh, và $\pi_\ast\Omega_{\widetilde{C}} \subseteq \omega^\circ_C \subseteq \Omega_K$.

   *Độ dài.* Thương $\mathcal{T} = \omega^\circ_C/\pi_\ast\Omega_{\widetilde{C}}$ có giá hữu hạn. Theo phần 3 của @thm:rrcv-riemann-roch, áp dụng trên $C$ và trên các thành phần của $\widetilde{C}$, ta có
$$ \dim_k H^0(\mathcal{T}) = \chi(\omega^\circ_C) - \chi(\Omega_{\widetilde{C}}) = \chi(\mathcal{O}_{\widetilde{C}}) - \chi(\mathcal{O}_C) = \sum_P\delta_P . $$ {#eq:rrcv-dualizing-length}

   *Các tổng thặng dư bằng $0$.* Cho $\omega$ thuộc thớ của $\omega^\circ_C$ tại $P$. Dạng này xác định một phần tử của $\mathcal{T}_P \subseteq H^0(\mathcal{T})$. Ảnh của phần tử đó trong $H^1(C, \pi_\ast\Omega_{\widetilde{C}}) = H^1(\widetilde{C}, \Omega_{\widetilde{C}})$, sai khác dấu, là lớp của các phần chính của $\omega$ tại các điểm nằm trên $P$ (@prop:sdua-repartitions). Lớp này có ảnh là $0$ trong $H^1(C, \omega^\circ_C)$. Vì $\operatorname{res} = \operatorname{tr}_C \circ\, e_\ast$, ta được $\sum_{P'}\operatorname{Res}_{P'}\omega = 0$. Với $a \in \mathcal{O}_{C, P}$, dạng $a\omega$ cũng thuộc thớ đó. Đây chính là @eq:rrcv-rosenlicht.

   *Không thiếu gì cả.* Gọi $W_P$ là không gian các dạng thỏa mãn @eq:rrcv-rosenlicht và $\widetilde{\Omega}_P$ là thớ của $\pi_\ast\Omega_{\widetilde{C}}$ tại $P$. Phép ghép cặp
$$ W_P/\widetilde{\Omega}_P \times \widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P} \to k , \qquad (\omega, a) \mapsto \sum_{\pi(P') = P}\operatorname{Res}_{P'}(a\omega) $$
   được xác định tốt. Giả sử $\omega$ có một cực điểm cấp $m \geq 1$ tại một điểm $P'$ nằm trên $P$. Có một $a \in \widetilde{\mathcal{O}}_P$ có một không điểm cấp $m - 1$ tại $P'$ và có các không điểm cấp cao tại những điểm khác nằm trên $P$. Khi đó tổng này khác $0$. Vậy $\dim_k W_P/\widetilde{\Omega}_P \leq \delta_P$. Theo @eq:rrcv-dualizing-length, đẳng thức xảy ra với mọi $P$, và $W_P$ là thớ của $\omega^\circ_C$ tại $P$.
2. Theo @lem:rrcv-delta-one, $\mathcal{O}_{C, P} = k + \mathfrak{m}_P$, trong đó $\mathfrak{m}_P$ gồm các hàm triệt tiêu tại cả $P_1$ lẫn $P_2$. Điều kiện đối với mọi $a \in \mathfrak{m}_P$ nói rằng các cực điểm nhiều nhất là đơn. Điều kiện đối với $a = 1$ là điều kiện về các thặng dư. Cho $\omega_0$ là một dạng với các cực điểm đơn và với các thặng dư $1$ và $-1$. Mỗi dạng khác trong thớ này là $b\omega_0$ với $b \in \widetilde{\mathcal{O}}_P$ và $b(P_1) - b(P_2) = 0$. Vậy $\omega_0$ là một cơ sở. Khẳng định về bậc là phần 2 của @thm:rrcv-riemann-roch.
:::

Hãy so sánh @fig:rrcv-node với dạng $dt/(t(t + 1))$ của @ex:sdua-node-cusp. Đường cong gồm ba trục trong không gian không là Gorenstein. Ở đó @eq:rrcv-rosenlicht cho phép các cực điểm đơn với ba thặng dư có tổng bằng $0$. Modulo $\mathfrak{m}_P\omega^\circ_C$, đây là một không gian có số chiều $2$, nên một phần tử sinh là không đủ.

::: check chk:rrcv-singular

1. Một đường cong phẳng bất khả quy bậc $5$ có bốn điểm nút và một điểm lùi, và không có điểm kỳ dị nào khác. Tìm giống của chuẩn hóa của nó.
2. Hai bản sao của $\mathbb{P}^1$ gặp nhau tại $n$ điểm nút, và đường cong này không có điểm kỳ dị nào khác. Tìm $p_a$ và tìm $\deg\omega^\circ$ trên mỗi thành phần.
3. Chứng minh của @thm:rrcv-singular-picard dùng ở đâu giả thiết rằng $C$ là rút gọn?
:::
