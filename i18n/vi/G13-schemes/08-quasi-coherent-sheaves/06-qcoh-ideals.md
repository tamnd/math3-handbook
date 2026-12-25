---
title: "Các iđêan và các đại số"
source: content/G13-schemes/08-quasi-coherent-sheaves/06-qcoh-ideals.md
source_hash: "4cc78811"
translator: agent
reviewed_by: ""
---

## Các lược đồ con đóng là các bó iđêan

::: definition def:qcoh-ideal (Bó iđêan) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một **bó iđêan** trên một lược đồ $X$ là một $\mathcal{O}_X$-môđun con $\mathcal{I}$ của $\mathcal{O}_X$. Vậy $\mathcal{I}(U)$ là một iđêan của $\mathcal{O}_X(U)$ với mỗi tập mở $U$.
:::

Cho $i : Z \to X$ là một phép nhúng đóng. Theo định nghĩa, $i^\flat : \mathcal{O}_X \to i_\ast\mathcal{O}_Z$ là toàn ánh (@def:fpr-immersions). Hạt nhân $\mathcal{I}_Z$ của nó là một bó iđêan, gồm các hàm triệt tiêu trên $Z$. Ta được dãy khớp
$$ 0 \to \mathcal{I}_Z \to \mathcal{O}_X \to i_\ast\mathcal{O}_Z \to 0 . $$ {#eq:qcoh-ideal-sequence}
Dãy này được vẽ trong @fig:qcoh-ideal. Hạt nhân chỉ phụ thuộc vào lược đồ con đóng, tức là vào lớp của phép nhúng đóng.

::: figure fig:qcoh-ideal {fig=g13-qcoh-ideal width=0.95}
Dãy khớp của một lược đồ con đóng $Z$, ở đây là một đường cong trong một mặt phẳng $X$. Tập được tô hay đường cong nét đậm là tập các điểm mà tại đó thớ của bó khác $0$. Với $\mathcal{I}_Z$ và $\mathcal{O}_X$, đó là mặt phẳng. Với $i_\ast\mathcal{O}_Z$, đó là đường cong. Dọc theo đường cong, thớ của bó $\mathcal{I}_Z$ là một iđêan thực sự của $\mathcal{O}_{X,x}$, và ở những nơi khác nó là toàn bộ $\mathcal{O}_{X,x}$.
:::

::: theorem thm:qcoh-closed (Các lược đồ con đóng và các iđêan) {lean="none: thư viện này chỉ có một chiều của song ánh"}
Cho $X$ là một lược đồ. Ánh xạ $Z \mapsto \mathcal{I}_Z$ là một song ánh giữa các lược đồ con đóng của $X$ và các bó iđêan tựa mạch lạc trên $X$. Tập $Z$ gồm các điểm $x$ với $\mathcal{I}_{Z, x} \ne \mathcal{O}_{X, x}$. Hơn nữa, $Z \subseteq Z'$ theo nghĩa các lược đồ con đúng khi $\mathcal{I}_{Z'} \subseteq \mathcal{I}_Z$.
:::

::: proof
*Bó $\mathcal{I}_Z$ là tựa mạch lạc.* Cho $U$ là một tập mở afin. Theo @cor:fpr-closed-pieces, $i^{-1}(U)$ là lược đồ con đóng của $U$ với một iđêan $I_U$ của $\mathcal{O}_X(U)$, và $\Gamma(U, i_\ast\mathcal{O}_Z) = \mathcal{O}_X(U)/I_U$. Vậy $\mathcal{I}_Z(U) = I_U$. Với $f \in \mathcal{O}_X(U)$, iđêan của $i^{-1}(U_f)$ là $I_U \cdot \mathcal{O}_X(U)_f = (I_U)_f$. Đó là điều kiện trong phần 3 của @thm:qcoh-affine.

*Ánh xạ là song ánh.* Cho $\mathcal{I}$ là một bó iđêan tựa mạch lạc, và $I_U = \mathcal{I}(U)$ với các tập mở afin $U$. Theo phần 3 của @thm:qcoh-affine, $I_{U_f} = (I_U)_f$, và đây là iđêan của $\mathcal{O}_X(U)_f$ do $I_U$ sinh ra. Vậy theo @lem:fpr-ideals, có đúng một lược đồ con đóng $Z$ với $Z \cap U = V(I_U)$ với mọi $U$. Khi đó $\mathcal{I}_Z(U) = I_U = \mathcal{I}(U)$ với mọi $U$ afin. Các tập này là một cơ sở, nên $\mathcal{I}_Z = \mathcal{I}$.

*Các điểm và các bao hàm.* Điểm $x$ nằm trong $Z$ đúng khi thớ của bó $i_\ast\mathcal{O}_Z = \mathcal{O}_X/\mathcal{I}_Z$ tại $x$ khác $0$. Trên một tập mở afin, khẳng định cuối cùng là một phần của @thm:fpr-closed-affine, và cả hai bao hàm đều có thể kiểm tra trên các tập mở afin.
:::

Trong @ex:qcoh-dvr, môđun con $(0, K)$ của $\mathcal{O}_X$ là một bó iđêan không tựa mạch lạc. Bó thương $\mathcal{O}_X/(0, K)$ có thớ $A$ tại điểm đóng $s$ và thớ $0$ tại $\eta$. Nhưng một lược đồ con đóng với một điểm duy nhất $s$ có vành là $A/(\pi^n)$ với $n \ge 1$. Vậy $(0, K)$ không cho lược đồ con đóng nào, như trong @exr:fpr-dvr-ideal.

::: example ex:qcoh-ideal-operations (Các phép toán với các lược đồ con đóng)
Cho $Z$ và $Z'$ là các lược đồ con đóng của $X$.

- Giao $Z \cap Z'$ có bó iđêan $\mathcal{I}_Z + \mathcal{I}_{Z'}$ (@def:fpr-intersection).
- Bó $\mathcal{I}_Z \cap \mathcal{I}_{Z'}$ là tựa mạch lạc theo @prop:qcoh-operations. Lược đồ con đóng của nó có các điểm $Z \cup Z'$.
- Với $U$ afin, gọi $N_U$ là iđêan các phần tử lũy linh của $\mathcal{O}_X(U)$. Nếu $a/f^n$ là lũy linh trong $\mathcal{O}_X(U)_f$ thì $f^m a$ là lũy linh trong $\mathcal{O}_X(U)$ với một $m$ nào đó. Vậy các iđêan $N_U$ thỏa mãn điều kiện của @lem:fpr-ideals, và chúng đến từ một lược đồ con đóng. Đó là $X_{\mathrm{red}}$ (@prop:fpr-reduced), và @thm:qcoh-closed cho bó iđêan của nó.
:::

Trên một lược đồ Noether địa phương, mỗi bó iđêan tựa mạch lạc là mạch lạc. Vậy các lược đồ con đóng ứng với các thương mạch lạc $\mathcal{O}_X/\mathcal{I}$ của đại số $\mathcal{O}_X$.

## Các cấu xạ afin là các bó đại số

Một lược đồ afin trên $\operatorname{Spec} A$ là một $A$-đại số. Một cấu xạ afin đến một lược đồ $X$ là gì? Đó là một bó đại số. Một $\mathcal{O}_X$-*đại số tựa mạch lạc* là một bó các vành giao hoán $\mathcal{A}$ với một đồng cấu $\mathcal{O}_X \to \mathcal{A}$ làm cho $\mathcal{A}$ thành một $\mathcal{O}_X$-môđun tựa mạch lạc.

::: theorem thm:qcoh-relative-spec (Phổ tương đối) {lean="none: chứng minh cần phổ tương đối của một bó đại số tựa nhất quán, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ và $\mathcal{A}$ là một $\mathcal{O}_X$-đại số tựa mạch lạc.

1. Có một cấu xạ afin $\pi : \operatorname{Spec}_X \mathcal{A} \to X$ với một đẳng cấu $\pi_\ast\mathcal{O} \cong \mathcal{A}$ của các $\mathcal{O}_X$-đại số. Với tập mở afin $U \subseteq X$, lược đồ $\pi^{-1}(U)$ là $\operatorname{Spec}\mathcal{A}(U)$.
2. Với mỗi cấu xạ $t : T \to X$ có một song ánh, tự nhiên theo $T$, giữa các $X$-cấu xạ $T \to \operatorname{Spec}_X\mathcal{A}$ và các đồng cấu $\mathcal{A} \to t_\ast\mathcal{O}_T$ của các $\mathcal{O}_X$-đại số.
3. Mỗi cấu xạ afin $f : Y \to X$ đẳng cấu với $\operatorname{Spec}_X f_\ast\mathcal{O}_Y \to X$.
:::

::: proof
1. Với một tập mở afin $U$, đặt $Y_U = \operatorname{Spec}\mathcal{A}(U)$, với cấu xạ $\pi_U : Y_U \to U$. Cho $V \subseteq U$ là afin và mở. Phép thu hẹp lên $V$ là kéo lùi theo $V \to U$, nên $\mathcal{A}(V) = \mathcal{O}_X(V) \otimes_{\mathcal{O}_X(U)} \mathcal{A}(U)$ theo phần 3 của @prop:qcoh-tilde-rules. Điều này có nghĩa là $Y_V = V \times_U Y_U$ (@lem:fpr-affine). Vậy $Y_V \to Y_U$ là một phép nhúng mở với ảnh $\pi_U^{-1}(V)$ (@lem:fpr-open).

   Cho $U$ và $U'$ là các tập mở afin. Với mỗi $V \subseteq U \cap U'$ afin, các lược đồ con mở $\pi_U^{-1}(V)$ và $\pi_{U'}^{-1}(V)$ đều được đồng nhất với $Y_V$. Với $V' \subseteq V$, các phép đồng nhất này trùng nhau, vì các ánh xạ thu hẹp của $\mathcal{A}$ tương thích với phép hợp thành. Vậy chúng dán thành một đẳng cấu từ $\pi_U^{-1}(U \cap U')$ đến $\pi_{U'}^{-1}(U \cap U')$ (@prop:lrs-glue-morphisms). Điều kiện đối chu trình đúng, vì trên mỗi $V \subseteq U \cap U' \cap U''$ afin cả ba mảnh đều được đồng nhất với $Y_V$. Theo @thm:schm-glue, các $Y_U$ dán thành một lược đồ $Y$, và các $\pi_U$ dán thành $\pi : Y \to X$ với $\pi^{-1}(U) = Y_U$. Các tập mở afin $U$ phủ $X$, nên $\pi$ là afin (@thm:mph-affine-local). Các lát cắt của $\pi_\ast\mathcal{O}_Y$ trên $U$ là $\mathcal{A}(U)$, tương thích với phép thu hẹp. Vậy $\pi_\ast\mathcal{O}_Y \cong \mathcal{A}$ (@exr:lrs-basis-morphisms), và đẳng cấu này tương thích với các tích vì nó như vậy trên một cơ sở.
2. Một $X$-cấu xạ $h : T \to Y$ là một họ các $U$-cấu xạ $h_U : t^{-1}(U) \to Y_U$ với mọi tập mở afin $U$, trùng nhau trên $V \subseteq U$. Theo @thm:aff-adjunction, $h_U$ là một đồng cấu các $\mathcal{O}_X(U)$-đại số $\mathcal{A}(U) \to \Gamma(t^{-1}(U), \mathcal{O}_T) = (t_\ast\mathcal{O}_T)(U)$. Điều kiện trên $V \subseteq U$ nói rằng các ánh xạ này giao hoán với phép thu hẹp. Theo @exr:lrs-basis-morphisms, một họ như vậy là một cấu xạ của các bó, và nó tương thích với các tích vì nó như vậy trên một cơ sở.
3. Một cấu xạ afin là tựa compact và tựa tách, nên $\mathcal{A} = f_\ast\mathcal{O}_Y$ là tựa mạch lạc (@thm:qcoh-direct-image). Theo phần 2, ánh xạ đồng nhất của $\mathcal{A}$ cho một $X$-cấu xạ $Y \to \operatorname{Spec}_X\mathcal{A}$. Trên một tập mở afin $U$, nó là cấu xạ chính tắc $f^{-1}(U) \to \operatorname{Spec}\Gamma(f^{-1}(U), \mathcal{O}_Y)$. Đó là một đẳng cấu, vì $f^{-1}(U)$ là afin.
:::

Lược đồ $\operatorname{Spec}_X \mathcal{A}$ là **phổ tương đối** của $\mathcal{A}$. Với $X = \operatorname{Spec} A$, nó là $\operatorname{Spec}\Gamma(X, \mathcal{A})$.

::: example ex:qcoh-relative-spec (Bốn bó đại số)
- Các đa thức $\mathcal{A} = \mathcal{O}_X[x_1, \dots, x_n]$ cho không gian afin $\mathbb{A}^n_X$. Theo phần 2, một cấu xạ $T \to \mathbb{A}^n_X$ trên $X$ là một cách chọn $n$ hàm trên $T$.
- Với một bó iđêan tựa mạch lạc $\mathcal{I}$, đại số $\mathcal{O}_X/\mathcal{I}$ cho lược đồ con đóng của @thm:qcoh-closed.
- Cho $X$ là một lược đồ nguyên và $\nu : X' \to X$ là phép chuẩn hóa của nó (@thm:mph-normalization). Cấu xạ $\nu$ là nguyên, nên nó là afin, và $\mathcal{A} = \nu_\ast\mathcal{O}_{X'}$ là tựa mạch lạc theo @thm:qcoh-direct-image. Với $U$ afin khác rỗng, vành $\mathcal{A}(U)$ là bao đóng nguyên của $\mathcal{O}_X(U)$ trong trường hàm.
- Cho $\mathcal{F}$ là một bó tựa mạch lạc. Môđun $\mathcal{O}_X \oplus \mathcal{F}$ trở thành một đại số với $(a, s)(b, t) = (ab, at + bs)$. Phổ của nó có cùng các điểm như $X$, và trong đại số này $\mathcal{F}$ là một bó iđêan có bình phương bằng $0$.
:::

::: check chk:qcoh-ideals
1. Cho $x$ là một điểm đóng của $X = \mathbb{P}^1_k$ với tọa độ $(0 : 1)$. Mô tả $\mathcal{I}_x$ trên hai mảnh afin chuẩn tắc. Những thu hẹp nào là tự do?
2. Với những lược đồ con đóng $Z$ nào của một lược đồ nguyên $X$ thì $\mathcal{I}_Z$ là bó $0$? Với những lược đồ con đóng nào thì nó là $\mathcal{O}_X$?
3. Cho $\mathcal{A} = \mathcal{O}_X \times \mathcal{O}_X$. Khi đó $\operatorname{Spec}_X\mathcal{A}$ là gì? Với $\mathcal{A} = 0$ thì nó là gì?
4. Cho $j : U \to X$ là phép bao hàm của mặt phẳng bỏ đi gốc tọa độ vào mặt phẳng. Tính $\operatorname{Spec}_X j_\ast\mathcal{O}_U$. Vì sao nó không phải là $U$?
:::
