---
title: "Những gì vẫn tựa mạch lạc"
source: content/G13-schemes/08-quasi-coherent-sheaves/05-qcoh-operations.md
source_hash: "c07282bf"
translator: agent
reviewed_by: ""
---

## Các phép toán trên một lược đồ

::: proposition prop:qcoh-operations (Các phép toán với các bó tựa mạch lạc) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ.

1. Hạt nhân, ảnh và đối hạt nhân của một cấu xạ các bó tựa mạch lạc là tựa mạch lạc. Các tổng trực tiếp và tích tensor của hai bó tựa mạch lạc cũng vậy.
2. Tổng của hai môđun con tựa mạch lạc của một bó tựa mạch lạc $\mathcal{F}$, và giao của chúng, là các môđun con tựa mạch lạc.
3. Nếu $f : X \to Y$ là một cấu xạ của các lược đồ và $\mathcal{G}$ là tựa mạch lạc trên $Y$ thì $f^\ast\mathcal{G}$ là tựa mạch lạc.
:::

::: proof
Với phần 3, $f^\ast$ bảo toàn các đối hạt nhân, các tổng trực tiếp và bó cấu trúc (@prop:qcoh-pullback-rules). Vậy nó biến @eq:qcoh-presentation thành một dãy cùng loại trên $f^{-1}(U)$. Với phần 1, ta có thể thu hẹp lên một tập mở afin $U = \operatorname{Spec} A$. Ở đó các bó liên kết với các $A$-môđun, và một cấu xạ đến từ một ánh xạ tuyến tính $u : M \to N$ (@prop:qcoh-tilde-functor). Theo @prop:qcoh-tilde-rules, hạt nhân là bó của $\ker u$, và tương tự với các phép dựng khác. Với phần 2, $\mathcal{F}' + \mathcal{F}''$ là ảnh của $\mathcal{F}' \oplus \mathcal{F}'' \to \mathcal{F}$, và $\mathcal{F}' \cap \mathcal{F}''$ là hạt nhân của $\mathcal{F}' \to \mathcal{F}/\mathcal{F}''$.
:::

Bó $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ cần một điều kiện trên $\mathcal{F}$ (@exr:qcoh-hom).

## Ảnh trực tiếp

Với ảnh trực tiếp, ta phải tính các lát cắt trên các tập mở không afin.

::: theorem thm:qcoh-direct-image (Ảnh trực tiếp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ tựa compact và tựa tách, và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó $f_\ast\mathcal{F}$ là tựa mạch lạc. Với một tập mở afin $V$ của $Y$, bó $(f_\ast\mathcal{F})|_V$ liên kết với $\mathcal{O}_Y(V)$-môđun $\Gamma(f^{-1}(V), \mathcal{F})$.
:::

::: proof
Theo phần 3 của @thm:qcoh-affine, với mỗi tập mở afin $V = \operatorname{Spec} A$ và mỗi $a \in A$ ta phải chứng minh rằng ánh xạ
$$ \Gamma(f^{-1}(V), \mathcal{F})_a \to \Gamma(f^{-1}(V_a), \mathcal{F}) $$ {#eq:qcoh-direct-image}
là song ánh. Ta thay $Y$ bởi $V$ và $X$ bởi $f^{-1}(V)$. Khi đó $X$ là một lược đồ tựa compact và tựa tách (@def:mph-quasi-compact), và $f^{-1}(V_a) = X_b$ với $b = f^\flat(a)$.

Phủ $X$ bởi hữu hạn tập mở afin $U_i$. Mỗi $U_i \cap U_j$ là một tập mở tựa compact, nên nó là một hợp hữu hạn của các tập mở afin $U_{ijl}$. Một lát cắt của $\mathcal{F}$ trên $X$ là một họ các lát cắt trên các $U_i$ trùng nhau trên mọi $U_{ijl}$. Vậy dãy
$$ 0 \to \Gamma(X, \mathcal{F}) \to \prod_i \Gamma(U_i, \mathcal{F}) \to \prod_{i, j, l} \Gamma(U_{ijl}, \mathcal{F}) $$ {#eq:qcoh-cover-sequence}
là khớp, trong đó ánh xạ cuối cùng lấy các hiệu. Phép địa phương hóa tại $a$ bảo toàn tính khớp của dãy, và nó giao hoán với các tích này vì chúng là hữu hạn. Các tập $X_b$, $X_b \cap U_i = (U_i)_b$ và $X_b \cap U_{ijl} = (U_{ijl})_b$ cho một dãy khớp thứ hai cùng loại. Các ánh xạ chính tắc đi từ dãy thứ nhất đến dãy thứ hai. Trên $U_i$ và trên $U_{ijl}$ chúng là song ánh theo @thm:qcoh-affine, vì các tập này là afin. Vậy ánh xạ trên các hạt nhân, $\Gamma(X, \mathcal{F})_a \to \Gamma(X_b, \mathcal{F})$, là song ánh.
:::

Tính tựa compact cho tích hữu hạn thứ nhất, và tính tựa tách cho tích hữu hạn thứ hai. Một tích vô hạn không giao hoán với phép địa phương hóa, và @exr:qcoh-infinite-union biến điều này thành một phản ví dụ. Với $\mathcal{F} = \mathcal{O}_X$, định lý này chứa @lem:schm-qcqs.

::: example ex:qcoh-gaussian (Một ảnh trực tiếp có hạng 2)
Cho $f : \operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$. Theo phần 3 của @prop:qcoh-tilde-rules, ảnh trực tiếp $f_\ast\mathcal{O}$ là bó của $\mathbb{Z}[i] = \mathbb{Z} \oplus \mathbb{Z}i$. Nó là tự do hạng $2$, mặc dù $\mathcal{O}$ có hạng $1$. Cả hai chiều của thớ thặng dư tại một số nguyên tố $p$ đến từ các điểm nằm trên $p$. Thật vậy, vành $\mathbb{Z}[i] \otimes \mathbb{F}_p$ là $\mathbb{F}_5 \times \mathbb{F}_5$ với $p = 5$, là trường $\mathbb{F}_9$ với $p = 3$, và là $\mathbb{F}_2[\varepsilon]$ với $p = 2$. Trong @fig:qcoh-direct-image có cùng hiện tượng ấy cho một phủ kép của một đường thẳng.

Bây giờ gọi $x$ là điểm của $\operatorname{Spec}\mathbb{Z}[i]$ với iđêan $(2 + i)$. Ảnh trực tiếp của bó chọc trời $\kappa(x)$ là bó chọc trời $\mathbb{F}_5$ tại $(5)$.
:::

::: figure fig:qcoh-direct-image {fig=g13-qcoh-direct-image width=0.95}
Một bó hạng $1$ trên một phủ kép $X$ của một đường thẳng, và ảnh trực tiếp của nó. Các đoạn ngắn là các thớ thặng dư của bó tại hai điểm $x_1$ và $x_2$ trên $y$. Thớ thặng dư của ảnh trực tiếp tại $y$ là tổng trực tiếp của chúng, một mặt phẳng. Tại điểm rẽ nhánh, trên $b$, chỉ có một điểm của $X$, và thớ thặng dư vẫn là một mặt phẳng.
:::

## Các bó mạch lạc

::: definition def:qcoh-finite-type (Bó kiểu hữu hạn) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một $\mathcal{O}_X$-môđun $\mathcal{F}$ là *kiểu hữu hạn* nếu mỗi điểm có một lân cận mở $U$ với một cấu xạ toàn ánh $\mathcal{O}_U^n \to \mathcal{F}|_U$ với một $n$ hữu hạn nào đó. Nó là *trình bày hữu hạn* nếu mỗi điểm có một $U$ với một dãy khớp $\mathcal{O}_U^m \to \mathcal{O}_U^n \to \mathcal{F}|_U \to 0$ với $m$ và $n$ hữu hạn.
:::

::: proposition prop:qcoh-finite-type (Kiểu hữu hạn trên các tập afin) {lean="none: phát biểu dùng các bó kiểu hữu hạn, mà thư viện này chưa phát biểu"}
Một bó tựa mạch lạc $\mathcal{F}$ trên một lược đồ $X$ là kiểu hữu hạn đúng khi $\mathcal{O}_X(U)$-môđun $\Gamma(U, \mathcal{F})$ là hữu hạn sinh với mỗi tập mở afin $U$.
:::

::: proof
Nếu các môđun là hữu hạn sinh thì $\mathcal{F}$ là kiểu hữu hạn theo @prop:qcoh-tilde-rules. Với chiều ngược lại, ta dùng @lem:mph-communication với điều kiện “$\Gamma(U, \mathcal{F})$ là hữu hạn sinh”. *Đi xuống*: nếu $M$ hữu hạn sinh trên $A$ thì $M_f$ hữu hạn sinh trên $A_f$. *Đi lên*: cho $f_1, \dots, f_n$ sinh ra iđêan đơn vị của $A$, và cho các $M_{f_i}$ là hữu hạn sinh. Tử số của hữu hạn phần tử sinh của mọi $M_{f_i}$ sinh ra một môđun con $N$ của $M$ với $(M/N)_{f_i} = 0$ với mọi $i$. Theo @thm:aff-exact, $M/N$ nhúng vào tích của các môđun này, nên $M = N$.

Bây giờ cho $\mathcal{F}$ là kiểu hữu hạn. Mỗi điểm có một lân cận afin $U$ với một cấu xạ toàn ánh $\mathcal{O}_U^n \to \mathcal{F}|_U$. Theo @cor:qcoh-sections-exact, ánh xạ trên các lát cắt trên $U$ là toàn ánh. Vậy các tập $U$ thỏa mãn điều kiện, và chúng phủ $X$.
:::

::: definition def:qcoh-coherent (Bó mạch lạc) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $X$ là một lược đồ Noether địa phương. Một **bó mạch lạc** trên $X$ là một bó tựa mạch lạc kiểu hữu hạn.
:::

Vậy trên một lược đồ Noether địa phương, các bó mạch lạc được cho trên các tập mở afin bởi các môđun hữu hạn sinh. Các môđun con của các môđun hữu hạn sinh trên một vành Noether là hữu hạn sinh. Do đó các môđun con tựa mạch lạc, các thương, các hạt nhân, các đối hạt nhân và các tổng trực tiếp hữu hạn của các bó mạch lạc là mạch lạc. Các tích tensor cũng vậy, và các bó mạch lạc là trình bày hữu hạn. Kéo lùi của một bó mạch lạc lên một lược đồ Noether địa phương là mạch lạc, vì các phần tử sinh đi đến các phần tử sinh.

::: pitfall pit:qcoh-coherent
Ta chỉ dùng từ mạch lạc trên các lược đồ Noether địa phương. Trên các không gian vành khác, một bó được gọi là mạch lạc khi nó là kiểu hữu hạn và mỗi cấu xạ $\mathcal{O}_U^n \to \mathcal{F}|_U$, trên mỗi tập mở $U$, có hạt nhân kiểu hữu hạn. Trên một lược đồ không Noether địa phương, hai điều kiện này khác nhau, và chính $\mathcal{O}_X$ có thể không thỏa mãn điều kiện thứ hai.

Ảnh trực tiếp của một bó mạch lạc không nhất thiết là mạch lạc. Với $\mathbb{A}^1_k \to \operatorname{Spec} k$, ảnh trực tiếp của $\mathcal{O}$ là không gian vectơ $k[t]$. Với một cấu xạ hữu hạn, nó là mạch lạc, theo định nghĩa của tính hữu hạn. Nó là mạch lạc với mỗi cấu xạ riêng của các lược đồ Noether địa phương [@grothendieck1961, Theorem 3.2.1]. Ta không chứng minh điều này.
:::

## Các lát cắt có cực

Với các lược đồ không afin, @lem:qcoh-affine-extension cũng có một dạng. Trên $\mathbb{P}^n$ không có đủ hàm, nên ta lấy một lát cắt của một bó tự do địa phương thay cho hàm $f$.

Cho $\mathcal{L}$ là tự do địa phương hạng $1$ trên một lược đồ $X$, và $f \in \Gamma(X, \mathcal{L})$. Gọi $X_f$ là tập các điểm $x$ mà tại đó mầm $f_x$ sinh ra $\mathcal{L}_x$. Nếu $\mathcal{L}|_U = \mathcal{O}_U e$ và $f = f_0 e$ thì $X_f \cap U = U_{f_0}$. Vậy $X_f$ là mở. Ta viết $\mathcal{L}^n$ cho tích tensor của $n$ bản sao của $\mathcal{L}$, và $f^n \in \Gamma(X, \mathcal{L}^n)$ cho tích của $n$ nhân tử $f$.

::: lemma lem:qcoh-extend (Mở rộng các lát cắt) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $X$ là một lược đồ, $\mathcal{L}$ là tự do địa phương hạng $1$ trên $X$, $f \in \Gamma(X, \mathcal{L})$, và $\mathcal{F}$ là tựa mạch lạc trên $X$.

1. Cho $X$ là tựa compact, và cho $s \in \Gamma(X, \mathcal{F})$ với $s|_{X_f} = 0$. Khi đó $s \otimes f^n = 0$ trong $\Gamma(X, \mathcal{F} \otimes \mathcal{L}^n)$ với một $n$ nào đó.
2. Cho $X$ là tựa compact và tựa tách, và $t \in \Gamma(X_f, \mathcal{F})$. Khi đó với một $n$ nào đó, lát cắt $t \otimes f^n$ là thu hẹp của một lát cắt của $\mathcal{F} \otimes \mathcal{L}^n$ trên $X$.
:::

::: proof
Phủ $X$ bởi hữu hạn tập mở afin $U_i$ sao cho $\mathcal{L}|_{U_i}$ có một cơ sở $e_i$. Viết $f = f_i e_i$ trên $U_i$. Khi đó $X_f \cap U_i = (U_i)_{f_i}$, và mỗi lát cắt của $\mathcal{F} \otimes \mathcal{L}^n$ trên $U_i$ là $m \otimes e_i^n$ với một $m \in \Gamma(U_i, \mathcal{F})$.

1. Theo @lem:qcoh-affine-extension, có một $n$ với $f_i^n s|_{U_i} = 0$ với mọi $i$. Vậy $s \otimes f^n = f_i^n s \otimes e_i^n = 0$ trên mỗi $U_i$.
2. Theo cùng bổ đề ấy, có một $n$ và các $m_i \in \Gamma(U_i, \mathcal{F})$ với $m_i = f_i^n t$ trên $X_f \cap U_i$. Lát cắt $s_i = m_i \otimes e_i^n$ bằng $t \otimes f^n$ trên $X_f \cap U_i$. Vậy $s_i - s_j$ là một lát cắt của $\mathcal{F} \otimes \mathcal{L}^n$ trên $U_i \cap U_j$ và là $0$ trên $X_f \cap U_i \cap U_j$. Tập mở $U_i \cap U_j$ là tựa compact. Theo phần 1 cho lược đồ này, $(s_i - s_j) \otimes f^r = 0$ với một $r$ nào đó, và ta lấy một $r$ chung cho mọi cặp. Vậy các $s_i \otimes f^r$ dán thành một lát cắt của $\mathcal{F} \otimes \mathcal{L}^{n + r}$ mở rộng $t \otimes f^{n + r}$.
:::

## Các bó mạch lạc trên một lược đồ lớn hơn

Trên một lược đồ afin, mỗi môđun là hợp của các môđun con hữu hạn sinh của nó. Với các lược đồ, ta giả thiết điều kiện Noether.

::: proposition prop:qcoh-extend-coherent (Mở rộng các bó mạch lạc) {lean="none: phát biểu dùng các bó nhất quán, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ Noether và $U$ là một lược đồ con mở.

1. Cho $\mathcal{G}$ là tựa mạch lạc trên $X$ và $\mathcal{E} \subseteq \mathcal{G}|_U$ là một môđun con mạch lạc. Khi đó có một môđun con mạch lạc $\mathcal{F} \subseteq \mathcal{G}$ với $\mathcal{F}|_U = \mathcal{E}$.
2. Mỗi bó tựa mạch lạc trên $X$ là hợp của các môđun con mạch lạc của nó.
3. Với mỗi bó mạch lạc $\mathcal{E}$ trên $U$, có một bó mạch lạc $\mathcal{F}$ trên $X$ với $\mathcal{F}|_U \cong \mathcal{E}$.
:::

::: proof
Gọi $j : U \to X$ là phép bao hàm. Mọi tập con mở của $X$ đều tựa compact, nên $j$ là tựa compact và tựa tách. Theo @thm:qcoh-direct-image, $j_\ast$ của một bó tựa mạch lạc là tựa mạch lạc.

1. *Trường hợp $X$ afin.* Gọi $\mathcal{H}$ là hạt nhân của $\mathcal{G} \to j_\ast(\mathcal{G}|_U)/j_\ast\mathcal{E}$. Nó là tựa mạch lạc, và $\mathcal{H}|_U = \mathcal{E}$. Vậy $\mathcal{H}$ là bó của một môđun $H$ trên $A = \mathcal{O}_X(X)$. Phủ $U$ bởi hữu hạn tập $D(g_i)$. Môđun $\Gamma(D(g_i), \mathcal{E}) = H_{g_i}$ là hữu hạn sinh trên $A_{g_i}$. Tử số của hữu hạn phần tử sinh, lấy với mọi $i$ cùng lúc, sinh ra một môđun con $H' \subseteq H$ với $H'_{g_i} = H_{g_i}$ với mọi $i$. Bó $\mathcal{F}$ của $H'$ là mạch lạc, và $\mathcal{F}|_U = \mathcal{E}$.

   *Trường hợp tổng quát.* Cho $X = U_1 \cup \dots \cup U_m$ với các $U_i$ afin. Ta mở rộng $\mathcal{E}$ trong $m$ bước từ $W_0 = U$ đến $W_i = W_{i - 1} \cup U_i$. Giả sử đã tìm được $\mathcal{E}_{i - 1} \subseteq \mathcal{G}|_{W_{i - 1}}$. Theo trường hợp afin, có một môđun con mạch lạc của $\mathcal{G}|_{U_i}$ trùng với $\mathcal{E}_{i - 1}$ trên $U_i \cap W_{i - 1}$. Hai môđun con này dán thành một môđun con mạch lạc $\mathcal{E}_i$ của $\mathcal{G}|_{W_i}$.
2. Cho $s$ là một lát cắt của $\mathcal{G}$ trên một tập mở afin $U$. Môđun con $\mathcal{O}_U s$ của $\mathcal{G}|_U$ là mạch lạc. Theo phần 1, nó là thu hẹp của một môđun con mạch lạc của $\mathcal{G}$. Vậy $s$ là một lát cắt của một môđun con mạch lạc.
3. Áp dụng phần 1 cho $\mathcal{G} = j_\ast\mathcal{E}$, với $\mathcal{G}|_U = \mathcal{E}$.
:::

::: check chk:qcoh-operations
1. Cho $X$ là tựa compact và tựa tách, và $f \in \Gamma(X, \mathcal{O}_X)$. Suy ra $\Gamma(X, \mathcal{F})_f \cong \Gamma(X_f, \mathcal{F})$ từ @thm:qcoh-direct-image và một lần nữa từ @lem:qcoh-extend.
2. Bó của $\mathbb{Q}$ có phải là một bó mạch lạc trên $\operatorname{Spec}\mathbb{Z}$ không? Nó có phải là một bó mạch lạc trên $\operatorname{Spec}\mathbb{Q}$ không?
3. Cho $f : \operatorname{Spec} k \to \mathbb{A}^1_k$ là gốc tọa độ. Mô tả $f_\ast\mathcal{O}$ và $f^\ast$ của bó iđêan của gốc tọa độ.
4. Bó của $\mathbb{Q}$ trên $\operatorname{Spec}\mathbb{Z}$ có những môđun con mạch lạc nào? Chứng tỏ rằng $\mathbb{Q}$ là hợp của chúng.
:::
