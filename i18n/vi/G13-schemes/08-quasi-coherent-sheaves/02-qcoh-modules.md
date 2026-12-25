---
title: "Các bó môđun"
source: content/G13-schemes/08-quasi-coherent-sheaves/02-qcoh-modules.md
source_hash: "2ffa86e8"
translator: agent
reviewed_by: ""
---

## Các môđun trên bó cấu trúc

::: definition def:qcoh-module (Bó môđun)
Cho $X$ là một không gian vành. Một **bó môđun** trên $X$, hay một $\mathcal{O}_X$-*môđun*, là một bó $\mathcal{F}$ các nhóm abel cùng với cấu trúc của một $\mathcal{O}_X(U)$-môđun trên $\mathcal{F}(U)$ với mỗi tập mở $U$, sao cho
$$ (as)|_V = a|_V \, s|_V \qquad \text{với } V \subseteq U,\ a \in \mathcal{O}_X(U),\ s \in \mathcal{F}(U) . $$
Một *cấu xạ* $\varphi : \mathcal{F} \to \mathcal{G}$ của các $\mathcal{O}_X$-môđun là một cấu xạ của các bó sao cho mỗi $\varphi_U$ là $\mathcal{O}_X(U)$-tuyến tính. Một $\mathcal{O}_X$-*môđun con* của $\mathcal{F}$ là một bó con $\mathcal{F}'$ sao cho mỗi $\mathcal{F}'(U)$ là một môđun con của $\mathcal{F}(U)$.
:::

::: lean def:qcoh-module
:::

Bó cấu trúc $\mathcal{O}_X$ là một $\mathcal{O}_X$-môđun. Thớ $\mathcal{F}_x$ của bó là một môđun trên $\mathcal{O}_{X, x}$, với $a_x s_x = (as)_x$. Ta viết $\mathcal{F}|_U$ cho phép thu hẹp lên một tập mở $U$. Đó là một môđun trên $\mathcal{O}_U = \mathcal{O}_X|_U$.

Những phép dựng nào với các bó nhóm abel cho ta các $\mathcal{O}_X$-môđun? Hạt nhân của một cấu xạ $\varphi$ là $U \mapsto \ker \varphi_U$, và đây là một môđun con. Với đối hạt nhân và ảnh, ta cần phép bó hóa của một tiền bó $\mathcal{P}$ các $\mathcal{O}_X$-môđun. Một lát cắt của bó hóa trên $U$ là một họ các mầm $(p_x)_{x \in U}$ mà một cách địa phương đến từ các lát cắt của $\mathcal{P}$ (@thm:shv-sheafification). Nếu $a \in \mathcal{O}_X(U)$ thì $(a_x p_x)_x$ cũng là một họ như vậy. Vậy bó hóa là một $\mathcal{O}_X$-môđun, và mỗi cấu xạ từ $\mathcal{P}$ đến một $\mathcal{O}_X$-môđun phân tích qua nó bởi một ánh xạ tuyến tính.

::: proposition prop:qcoh-abelian (Hạt nhân, đối hạt nhân, dãy khớp)
Cho $X$ là một không gian vành. Hạt nhân, ảnh và đối hạt nhân của một cấu xạ các $\mathcal{O}_X$-môđun, lấy theo nghĩa các bó nhóm abel, là các $\mathcal{O}_X$-môđun. Các $\mathcal{O}_X$-môđun tạo thành một phạm trù abel. Một dãy các $\mathcal{O}_X$-môđun là khớp đúng khi các dãy thớ của bó tại mọi điểm đều khớp.
:::

::: proof
Ta đã thấy khẳng định thứ nhất. Các tính chất phổ dụng của hạt nhân và đối hạt nhân đúng với các ánh xạ tuyến tính, vì các ánh xạ mà chúng cho là tuyến tính. Một cấu xạ là đẳng cấu của các bó nhóm abel thì có nghịch đảo tuyến tính. Vậy các tiên đề của một [[abelian-category|phạm trù abel]] suy ra từ các tiên đề ấy cho các bó nhóm abel, và phép thử trên các thớ của bó cũng vậy (@thm:shv-abelian).
:::

::: lean prop:qcoh-abelian
:::

*Tổng trực tiếp* $\bigoplus_i \mathcal{F}_i$ là bó hóa của $U \mapsto \bigoplus_i \mathcal{F}_i(U)$. Với hữu hạn số hạng, tiền bó này đã là một bó. Các thớ của nó là tổng trực tiếp của các thớ, và một cấu xạ từ nó là một họ các cấu xạ $\mathcal{F}_i \to \mathcal{G}$.

Một lát cắt $s \in \Gamma(X, \mathcal{F})$ cũng chính là một cấu xạ $\mathcal{O}_X \to \mathcal{F}$, cho bởi $a \mapsto as$. Vậy một họ $(s_i)_{i \in I}$ các lát cắt cũng chính là một cấu xạ từ $\mathcal{O}_X^{(I)}$, tổng trực tiếp của các bản sao của $\mathcal{O}_X$. Các lát cắt này *sinh ra* $\mathcal{F}$ nếu cấu xạ ấy là toàn ánh, tức là nếu các mầm của các $s_i$ sinh ra mỗi thớ $\mathcal{F}_x$.

## Tích tensor và bó các đồng cấu

::: definition def:qcoh-tensor (Tích tensor và bó các đồng cấu) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun.

1. Tích $\mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{G}$, gọi là **tích tensor của các bó môđun**, là bó hóa của tiền bó $U \mapsto \mathcal{F}(U) \otimes_{\mathcal{O}_X(U)} \mathcal{G}(U)$.
2. Các lát cắt trên $U$ của **bó các đồng cấu** $\mathcal{H}om_{\mathcal{O}_X}(\mathcal{F}, \mathcal{G})$ là các cấu xạ $\mathcal{F}|_U \to \mathcal{G}|_U$ của các $\mathcal{O}_U$-môđun, với phép thu hẹp thông thường.
:::

Quy tắc thứ hai đã là một bó, vì các cấu xạ dán được với nhau (@lem:lrs-glue-maps). Nó không phải là $U \mapsto \operatorname{Hom}(\mathcal{F}(U), \mathcal{G}(U))$: một ánh xạ tuyến tính $\mathcal{F}(U) \to \mathcal{G}(U)$ không nói gì về các tập mở nhỏ hơn, nên quy tắc này không có các ánh xạ thu hẹp.

Quy tắc thứ nhất cần phép bó hóa. Trong @sec:qcoh-proj ta gặp hai bó trên $\mathbb{P}^1$ sao cho một trong hai bó chỉ có lát cắt $0$, nhưng tích tensor là $\mathcal{O}$ (@ex:qcoh-minus-one). Các thớ của bó đúng như ta chờ đợi:
$$ (\mathcal{F} \otimes_{\mathcal{O}_X} \mathcal{G})_x \cong \mathcal{F}_x \otimes_{\mathcal{O}_{X,x}} \mathcal{G}_x . $$ {#eq:qcoh-tensor-stalk}
Thật vậy, phép bó hóa không làm thay đổi các thớ. Quy tắc $s_x \otimes t_x \mapsto (s \otimes t)_x$ trên các mầm cho một ánh xạ từ phải sang trái, và tiền bó cho một ánh xạ từ trái sang phải. Chúng là nghịch đảo của nhau. Tính chất phổ dụng cũng như với các môđun: một cấu xạ $\mathcal{F} \otimes \mathcal{G} \to \mathcal{H}$ cũng chính là một họ các ánh xạ song tuyến tính $\mathcal{F}(U) \times \mathcal{G}(U) \to \mathcal{H}(U)$ giao hoán với phép thu hẹp. Phép thu hẹp lên một tập mở giao hoán với cả hai phép dựng.

## Các bó tự do địa phương

::: definition def:qcoh-locally-free (Bó tự do địa phương) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một $\mathcal{O}_X$-môđun là *tự do* nếu nó đẳng cấu với $\mathcal{O}_X^{(I)}$ với một tập $I$. Nó là một **bó tự do địa phương** nếu $X$ có một phủ mở gồm các tập $U$ sao cho mỗi $\mathcal{F}|_U$ là tự do. Nó là *tự do địa phương hạng* $r$ nếu mỗi $\mathcal{F}|_U$ đẳng cấu với $\mathcal{O}_U^r$ với các tập $U$ của một phủ mở.
:::

Các bó $\mathcal{O}(d)$ trên không gian xạ ảnh là tự do địa phương hạng $1$ (@sec:qcoh-proj). Về các môđun tự do địa phương của A7, xem @prop:qcoh-free-modules.

## Đổi không gian

Cho $f : X \to Y$ là một cấu xạ của các không gian vành, với đồng cấu $f^\flat : \mathcal{O}_Y \to f_\ast \mathcal{O}_X$. Nếu $\mathcal{F}$ là một $\mathcal{O}_X$-môđun thì ảnh trực tiếp $f_\ast \mathcal{F}$ là một $\mathcal{O}_Y$-môđun: một hàm $b \in \mathcal{O}_Y(V)$ tác động lên $\mathcal{F}(f^{-1}(V))$ qua $f^\flat(b)$.

Theo chiều kia, ảnh ngược $f^{-1}\mathcal{G}$ của một $\mathcal{O}_Y$-môđun chỉ là một môđun trên bó vành $f^{-1}\mathcal{O}_Y$. Đồng cấu $f^{-1}\mathcal{O}_Y \to \mathcal{O}_X$ ứng với $f^\flat$ cho phép ta mở rộng các vô hướng.

::: definition def:qcoh-pullback (Kéo lùi)
**Kéo lùi của một bó môđun** $\mathcal{G}$ trên $Y$ theo $f : X \to Y$ là $\mathcal{O}_X$-môđun $f^\ast \mathcal{G} = \mathcal{O}_X \otimes_{f^{-1}\mathcal{O}_Y} f^{-1}\mathcal{G}$.
:::

::: lean def:qcoh-pullback
:::

Theo @eq:lrs-pullback-stalk và @eq:qcoh-tensor-stalk, các thớ của bó này là
$$ (f^\ast \mathcal{G})_x = \mathcal{O}_{X, x} \otimes_{\mathcal{O}_{Y, f(x)}} \mathcal{G}_{f(x)} . $$ {#eq:qcoh-pullback-stalk}
Với phép bao hàm của một tập mở $U$, kéo lùi là phép thu hẹp $\mathcal{G}|_U$. Một lát cắt $t$ của $\mathcal{G}$ trên $V$ cho lát cắt $f^\ast t = 1 \otimes t$ của $f^\ast \mathcal{G}$ trên $f^{-1}(V)$.

::: proposition prop:qcoh-adjunction (Kéo lùi và ảnh trực tiếp)
Cho $f : X \to Y$ là một cấu xạ của các không gian vành, $\mathcal{F}$ là một $\mathcal{O}_X$-môđun và $\mathcal{G}$ là một $\mathcal{O}_Y$-môđun. Có một song ánh, tự nhiên theo $\mathcal{F}$ và $\mathcal{G}$,
$$ \operatorname{Hom}_{\mathcal{O}_X}(f^\ast \mathcal{G}, \mathcal{F}) \cong \operatorname{Hom}_{\mathcal{O}_Y}(\mathcal{G}, f_\ast \mathcal{F}) . $$ {#eq:qcoh-adjunction}
Nó gửi $\varphi$ đến cấu xạ $t \mapsto \varphi(f^\ast t)$.
:::

::: proof
Với các bó nhóm abel, @thm:shv-image-adjunction cho một song ánh tự nhiên giữa các cấu xạ $\psi : \mathcal{G} \to f_\ast \mathcal{F}$ và các cấu xạ $\varphi_0 : f^{-1}\mathcal{G} \to \mathcal{F}$. Trên các mầm nó là $\varphi_0(t_{f(x)}) = \psi(t)_x$ với $x \in X$. Bây giờ $\psi$ là $\mathcal{O}_Y$-tuyến tính khi $\psi(bt) = f^\flat(b)\psi(t)$ với mọi lát cắt $b, t$. Hai lát cắt của $\mathcal{F}$ bằng nhau khi các mầm của chúng bằng nhau. Vậy điều này nói rằng $\varphi_0(b_{f(x)} t_{f(x)}) = f^\flat(b)_x\, \varphi_0(t_{f(x)})$ với mọi $x$, tức là $\varphi_0$ tuyến tính trên $f^{-1}\mathcal{O}_Y$. Theo tính chất phổ dụng của tích tensor, một $\varphi_0$ như vậy cũng chính là một ánh xạ $\mathcal{O}_X$-tuyến tính $\varphi : f^\ast\mathcal{G} \to \mathcal{F}$, với $\varphi(a \otimes t) = a\varphi_0(t)$.
:::

::: lean prop:qcoh-adjunction
:::

::: proposition prop:qcoh-pullback-rules (Các quy tắc cho kéo lùi)
Cho $f : X \to Y$ là một cấu xạ của các không gian vành.

1. Ta có $f^\ast \mathcal{O}_Y = \mathcal{O}_X$. Hàm tử $f^\ast$ bảo toàn các đối hạt nhân và các tổng trực tiếp.
2. Ta có $f^\ast(\mathcal{G} \otimes \mathcal{G}') \cong f^\ast\mathcal{G} \otimes f^\ast\mathcal{G}'$, và $(g \circ f)^\ast \cong f^\ast g^\ast$ với $g : Y \to Z$.
3. Nếu $\mathcal{G}$ là tự do địa phương hạng $r$ thì $f^\ast\mathcal{G}$ cũng vậy.
:::

::: proof
1. Khẳng định thứ nhất là $\mathcal{O}_X \otimes_{f^{-1}\mathcal{O}_Y} f^{-1}\mathcal{O}_Y = \mathcal{O}_X$. Theo @eq:qcoh-adjunction, một cấu xạ từ $f^\ast \mathcal{G}$ là một cấu xạ từ $\mathcal{G}$, và các tính chất phổ dụng của đối hạt nhân và tổng trực tiếp nói về các cấu xạ đi từ chúng.
2. Các ánh xạ song tuyến tính $(t, t') \mapsto f^\ast t \otimes f^\ast t'$ cho một cấu xạ $\mathcal{G} \otimes \mathcal{G}' \to f_\ast(f^\ast\mathcal{G} \otimes f^\ast\mathcal{G}')$, do đó cho một cấu xạ từ $f^\ast(\mathcal{G} \otimes \mathcal{G}')$. Trên các thớ của bó, nó là đẳng cấu $B \otimes_A (M \otimes_A M') \cong (B \otimes_A M) \otimes_B (B \otimes_A M')$. Với khẳng định thứ hai, ta có $(g \circ f)_\ast = g_\ast f_\ast$, và một hàm tử liên hợp là duy nhất sai khác một đẳng cấu (@thm:adj-unique).
3. Nếu $\mathcal{G}|_V \cong \mathcal{O}_V^r$ thì kéo lùi là $\mathcal{O}^r$ trên $f^{-1}(V)$ theo phần 1.
:::

::: lean prop:qcoh-pullback-rules
:::

Kéo lùi không bảo toàn các hạt nhân, vì tích tensor của các môđun không bảo toàn chúng. Ảnh trực tiếp bảo toàn các hạt nhân nhưng không bảo toàn các đối hạt nhân (@prop:lrs-exact, @ex:lrs-not-exact).

::: check chk:qcoh-modules
1. Cho $s$ là một lát cắt của một $\mathcal{O}_X$-môđun $\mathcal{F}$. Chứng tỏ rằng cấu xạ $\mathcal{O}_X \to \mathcal{F}$, $a \mapsto as$, là đơn ánh khi $X$ là nguyên, $\mathcal{F} = \mathcal{O}_X$ và $s \ne 0$.
2. Cho $X$ là một điểm với vành $A$. Một $\mathcal{O}_X$-môđun là gì? Còn $\otimes$ và $\mathcal{H}om$ là gì?
3. Cho $\mathcal{F}$ là tự do địa phương hạng $r$ và $\mathcal{G}$ là tự do địa phương hạng $s$. Chứng tỏ rằng $\mathcal{F} \otimes \mathcal{G}$ và $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ là tự do địa phương, và tìm các hạng.
4. Cho $i : \{\mathfrak{p}\} \to \operatorname{Spec}\mathbb{Z}$ là phép bao hàm của điểm $(5)$, xem như một cấu xạ từ $\operatorname{Spec}\mathbb{F}_5$. Tính $i^\ast$ của ánh xạ $\mathbb{Z}$-tuyến tính $5 : \mathcal{O} \to \mathcal{O}$. Hàm tử $i^\ast$ có khớp không?
:::
