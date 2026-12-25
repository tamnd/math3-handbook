---
title: "Các thớ thặng dư và hạng của chúng"
source: content/G13-schemes/08-quasi-coherent-sheaves/07-qcoh-fibres.md
source_hash: "f02c7d19"
translator: agent
reviewed_by: ""
---

## Thớ thặng dư và giá

::: definition def:qcoh-fibre (Thớ thặng dư và hạng) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ là một $\mathcal{O}_X$-môđun trên một lược đồ $X$, và $x \in X$. **Thớ thặng dư của một bó môđun** $\mathcal{F}$ tại $x$ là không gian vectơ
$$ \mathcal{F} \otimes \kappa(x) = \mathcal{F}_x \otimes_{\mathcal{O}_{X, x}} \kappa(x) = \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x $$ {#eq:qcoh-fibre}
trên trường thặng dư $\kappa(x)$. Số chiều của nó là *hạng* của $\mathcal{F}$ tại $x$, viết là $\operatorname{rk}_x\mathcal{F}$.
:::

Trong tiếng Anh, thớ thặng dư của bó được gọi là “fibre”, còn thớ $\mathcal{F}_x$ của bó, tức là môđun các mầm tại $x$, được gọi là “stalk”. Thớ của một cấu xạ trên một điểm vẫn được gọi là “thớ”. Thớ thặng dư là kéo lùi của $\mathcal{F}$ theo cấu xạ $\operatorname{Spec}\kappa(x) \to X$, theo @eq:qcoh-pullback-stalk. Với $\mathcal{F} = \widetilde{M}$, nó là $M \otimes_A \kappa(x)$. Một lát cắt $s$ gần $x$ có một giá trị $s(x)$ trong thớ thặng dư. Với $\mathcal{F} = \mathcal{O}_X$, đó là giá trị của một hàm.

::: definition def:qcoh-support (Giá của một bó)
**Giá của một bó** môđun $\mathcal{F}$ là tập $\operatorname{Supp}\mathcal{F}$ gồm các điểm $x$ với $\mathcal{F}_x \ne 0$.
:::

::: lean def:qcoh-support
:::

Với $\widetilde{M}$, đó là giá của môđun $M$ (@def:lclz-support).

## Các phần tử sinh của thớ thặng dư

::: proposition prop:qcoh-nakayama (Các phần tử sinh trải rộng ra) {lean="none: phát biểu dùng thớ và hạng của một bó môđun, mà thư viện này chưa phát biểu"}
Cho $\mathcal{F}$ là một bó tựa mạch lạc kiểu hữu hạn trên một lược đồ $X$, cho $x \in X$, và cho $s_1, \dots, s_n$ là các lát cắt của $\mathcal{F}$ trên một lân cận mở của $x$. Nếu các giá trị $s_1(x), \dots, s_n(x)$ sinh ra thớ thặng dư $\mathcal{F} \otimes \kappa(x)$ thì $s_1, \dots, s_n$ sinh ra $\mathcal{F}|_V$ với một lân cận mở $V$ của $x$.
:::

::: proof
Ta có thể lấy $X = \operatorname{Spec} A$, $\mathcal{F} = \widetilde{M}$ với $M$ hữu hạn sinh (@prop:qcoh-finite-type), và $s_i \in M$. Gọi $\mathfrak{p}$ là iđêan nguyên tố của $x$. Theo @prop:lclz-generators, các $s_i$ sinh ra $M_{\mathfrak{p}}$. Vậy môđun hữu hạn sinh $Q = M/(As_1 + \dots + As_n)$ có $Q_{\mathfrak{p}} = 0$. Giá của nó là đóng (@thm:lclz-support), nên $Q_f = 0$ với một $f \notin \mathfrak{p}$ nào đó. Khi đó các $s_i$ sinh ra $\mathcal{F}$ trên $V = D(f)$.
:::

Nói riêng, nếu thớ thặng dư của một bó $\mathcal{F}$ như vậy tại $x$ là $0$ thì $\mathcal{F} = 0$ gần $x$.

::: theorem thm:qcoh-semicontinuous (Hạng nhảy lên trên các tập đóng) {lean="none: phát biểu dùng thớ và hạng của một bó môđun, mà thư viện này chưa phát biểu"}
Cho $\mathcal{F}$ là một bó tựa mạch lạc kiểu hữu hạn trên một lược đồ $X$.

1. Với mỗi $n$, tập $\{x \in X : \operatorname{rk}_x\mathcal{F} \ge n\}$ là đóng. Nói cách khác, hạng là nửa liên tục trên.
2. Giá của $\mathcal{F}$ là tập các điểm với $\operatorname{rk}_x\mathcal{F} \ge 1$, và nó là đóng.
:::

::: proof
1. Cho $\operatorname{rk}_x\mathcal{F} = r < n$. Chọn các lát cắt gần $x$ có các giá trị tạo thành một cơ sở của thớ thặng dư. Theo @prop:qcoh-nakayama, $r$ lát cắt này sinh ra $\mathcal{F}$ trên một lân cận mở $V$ của $x$. Vậy $\operatorname{rk}_y\mathcal{F} \le r < n$ với mọi $y \in V$. Tập các điểm với $\operatorname{rk}_x\mathcal{F} < n$ là mở.
2. Thớ $\mathcal{F}_x$ của bó là hữu hạn sinh. Theo bổ đề Nakayama, nó là $0$ đúng khi thớ thặng dư là $0$. Bây giờ dùng phần 1 với $n = 1$.
:::

::: example ex:qcoh-not-finite-type (Khi không có kiểu hữu hạn)
Cả ba khẳng định đều sai với các bó tựa mạch lạc không có kiểu hữu hạn. Trên $\operatorname{Spec}\mathbb{Z}$, thớ thặng dư của $\widetilde{\mathbb{Q}}$ là $0$ tại mỗi số nguyên tố $p$ và là $\mathbb{Q}$ tại điểm tổng quát. Vậy họ rỗng sinh ra thớ thặng dư tại $(2)$, nhưng bó khác $0$ gần $(2)$. Tập các điểm có hạng ít nhất là $1$ không đóng. Giá của $\bigoplus_p \mathbb{Z}/p$ là tập mọi điểm đóng. Tập này vô hạn và thiếu điểm tổng quát, nên nó không đóng.
:::

Giá là một tập đóng. Nó có phải là một lược đồ con đóng không? *Linh hóa tử* $\operatorname{Ann}(\mathcal{F})$ là bó iđêan gồm các hàm $a \in \mathcal{O}_X(U)$ với $a\mathcal{F}|_U = 0$. Với một $A$-môđun hữu hạn sinh $M$ và $f \in A$, ta có $\operatorname{Ann}(M_f) = \operatorname{Ann}(M)_f$: nếu $a$ triệt tiêu mọi phần tử sinh trong $M_f$ thì $f^n a$ triệt tiêu chúng trong $M$ với một $n$ nào đó. Vậy với $\mathcal{F}$ tựa mạch lạc kiểu hữu hạn, $\operatorname{Ann}(\mathcal{F})$ là tựa mạch lạc. Theo @thm:lclz-support, lược đồ con đóng của nó có các điểm $\operatorname{Supp}\mathcal{F}$. Nói chung nó lớn hơn cấu trúc rút gọn trên tập này (@prop:fpr-reduced). Với $\mathbb{Z}/12$, linh hóa tử là $(12)$ và cho $\operatorname{Spec}\mathbb{Z}/12$. Cấu trúc rút gọn trên $\{(2), (3)\}$ là $\operatorname{Spec}\mathbb{Z}/6$.

## Hạng hằng

Một bó tự do địa phương hạng $r$ có hạng $r$ tại mỗi điểm. Khi nào thì điều ngược lại đúng?

::: theorem thm:qcoh-constant-rank (Hạng hằng) {lean="none: phát biểu dùng thớ và hạng của một bó môđun, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ rút gọn, và $\mathcal{F}$ là một bó tựa mạch lạc kiểu hữu hạn trên $X$ với $\operatorname{rk}_x\mathcal{F} = r$ với mọi $x \in X$. Khi đó $\mathcal{F}$ là tự do địa phương hạng $r$.
:::

::: proof
Cho $x \in X$. Chọn các lát cắt $s_1, \dots, s_r$ gần $x$ có các giá trị tạo thành một cơ sở của thớ thặng dư tại $x$. Theo @prop:qcoh-nakayama, chúng sinh ra $\mathcal{F}$ trên một lân cận mở afin $V = \operatorname{Spec} A$ của $x$. Ở đây ta dùng việc $\mathcal{F}$ là kiểu hữu hạn. Vậy với $M = \Gamma(V, \mathcal{F})$, ánh xạ $u : A^r \to M$, $(a_i) \mapsto \sum a_i s_i$, là toàn ánh.

Cho $a = (a_1, \dots, a_r)$ nằm trong hạt nhân của $u$, và cho $\mathfrak{q}$ là một iđêan nguyên tố bất kỳ của $A$. Ánh xạ $\kappa(\mathfrak{q})^r \to M \otimes \kappa(\mathfrak{q})$ là toàn ánh, và cả hai không gian đều có số chiều $r$. Vậy nó là song ánh. Vectơ gồm các giá trị của các $a_i$ tại $\mathfrak{q}$ nằm trong hạt nhân của nó. Vậy $a_i \in \mathfrak{q}$ với mọi $i$. Do đó mỗi $a_i$ nằm trong mọi iđêan nguyên tố của $A$, nên nó là lũy linh (@cor:prsp-radical-primes). Lược đồ là rút gọn, nên $a_i = 0$. Do đó $u$ là một đẳng cấu, và $\mathcal{F}|_V \cong \mathcal{O}_V^r$.
:::

Chứng minh này không dùng vành Noether, cũng không dùng tính trình bày hữu hạn. Trong @fig:qcoh-constant-rank có một họ với hạng hằng và một họ có bước nhảy.

::: figure fig:qcoh-constant-rank {fig=g13-qcoh-constant-rank width=0.95}
Hai họ trên một đường thẳng. Trái: thớ thặng dư là một đường thẳng tại mỗi điểm, và họ là tự do địa phương. Phải: thớ thặng dư là một đường thẳng tại mỗi điểm trừ một điểm. Tại điểm đó nó là một mặt phẳng, và họ không tự do địa phương.
:::

::: example ex:qcoh-constant-rank (Mỗi giả thiết đều cần thiết)
1. *Rút gọn.* Cho $X = \operatorname{Spec} k[\varepsilon]$ và $\mathcal{F}$ là bó của $M = k[\varepsilon]/(\varepsilon) = k$. Lược đồ này có một điểm, và hạng tại đó là $1$. Nhưng $M$ không tự do, vì $\varepsilon M = 0$.
2. *Kiểu hữu hạn.* Cho $A$ là một vành định giá rời rạc với trường thặng dư $k$ và trường các thương $K$, và $M = K \oplus k$. Tại điểm tổng quát, thớ thặng dư là $K$. Tại điểm đóng, nó là $(K \otimes_A k) \oplus k = k$, vì phần tử đơn trị hóa tác động lên $K$ như một song ánh. Vậy hạng là $1$ ở mọi nơi. Nhưng $M$ không tự do, vì $k \subset M$ bị phần tử đơn trị hóa triệt tiêu.
:::

::: corollary cor:qcoh-generic-free (Tự do trên một tập mở) {lean="none: phát biểu dùng thớ và hạng của một bó môđun, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ nguyên với điểm tổng quát $\eta$, và $\mathcal{F}$ là một bó tựa mạch lạc kiểu hữu hạn. Hạng tại mỗi điểm ít nhất là $r = \operatorname{rk}_\eta\mathcal{F}$. Các điểm có hạng $r$ tạo thành một tập mở khác rỗng $U$, và $U$ là tập mở lớn nhất mà trên đó $\mathcal{F}$ là tự do địa phương.
:::

::: proof
Tập các điểm có hạng ít nhất là $r$ là đóng và chứa $\eta$, nên nó là $X$. Vậy $U$ là tập các điểm có hạng nhỏ hơn $r + 1$, tập này mở và chứa $\eta$. Trên $U$ ta dùng @thm:qcoh-constant-rank. Trên một tập mở mà ở đó $\mathcal{F}$ là tự do địa phương, hạng là hằng địa phương, và mỗi tập mở khác rỗng chứa $\eta$. Vậy ở đó hạng là $r$.
:::

Đây là bức tranh của câu hỏi mở đầu. Iđêan $(x, y)$ có hạng $1$ tại điểm tổng quát, nên nó là tự do địa phương hạng $1$ đúng trên mặt phẳng bỏ đi gốc tọa độ.

::: check chk:qcoh-fibres
1. Tìm hạng của bó của $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}$ tại mọi điểm của $\operatorname{Spec}\mathbb{Z}$, và tìm tập mở trong @cor:qcoh-generic-free.
2. Cho $C$ là điểm nút $\operatorname{Spec} k[x, y]/(xy)$ và $\mathcal{F}$ là bó của $k[x, y]/(x)$. Tìm hạng tại mọi điểm. Vì sao đây không phải là phản ví dụ cho @thm:qcoh-constant-rank?
3. Cho $\mathcal{F}$ là tựa mạch lạc và kiểu hữu hạn trên một lược đồ rút gọn liên thông, với hạng hằng địa phương. Bó $\mathcal{F}$ có phải là tự do địa phương với một hạng duy nhất không?
4. Hãy đưa ra một bó kiểu hữu hạn có giá là một điểm của mặt phẳng, mà linh hóa tử của bó định nghĩa một lược đồ con đóng không rút gọn.
:::
