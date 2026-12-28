---
title: "Biến dạng cấp một"
source: content/G14-cohomology-of-schemes/08-base-change/06-cohb-deformations.md
source_hash: "bdea0cd4"
translator: agent
reviewed_by: ""
---

## Họ trên một điểm có một vectơ tiếp xúc

Cho $k$ là một trường và $k[\varepsilon] = k[t]/(t^2)$. Lược đồ $\operatorname{Spec} k[\varepsilon]$ là một điểm có một phương tiếp xúc. Một họ trên lược đồ này là bước đầu tiên ra khỏi thớ. Ta hỏi có bao nhiêu bước như vậy đối với một phân thớ đường, một lược đồ và một lược đồ con đóng. Trong mỗi trường hợp, câu trả lời là một nhóm đối đồng điều.

Với một lược đồ $X$ trên $k$, đặt $X[\varepsilon] = X \times_k \operatorname{Spec} k[\varepsilon]$. Nó có cùng các điểm với $X$, và $\mathcal{O}_{X[\varepsilon]} = \mathcal{O}_X \oplus \varepsilon\mathcal{O}_X$. Nó chứa $X$ như lược đồ con đóng $\varepsilon = 0$, và ta có phép chiếu $q : X[\varepsilon] \to X$. Ta bắt đầu với các phân thớ đường.

::: theorem thm:cohb-deformations (Phân thớ đường trên các số đối ngẫu) {lean="none: phát biểu dùng đối đồng điều của bó cấu trúc của một lược đồ và nhóm Picard của nó, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ trên một trường $k$. Ánh xạ thu hẹp $\operatorname{Pic} X[\varepsilon] \to \operatorname{Pic} X$ là toàn ánh, và hạt nhân của nó đẳng cấu với $H^1(X, \mathcal{O}_X)$. Vậy với mỗi bó khả nghịch $\mathcal{L}_0$ trên $X$, các lớp $[\mathcal{L}] \in \operatorname{Pic} X[\varepsilon]$ với $\mathcal{L}|_X \cong \mathcal{L}_0$ tương ứng song ánh với $H^1(X, \mathcal{O}_X)$, sao cho $q^\ast\mathcal{L}_0$ ứng với $0$.
:::

::: proof
Với một hàm $a$ trên một tập mở, phần tử $1 + \varepsilon a$ là khả nghịch, với nghịch đảo $1 - \varepsilon a$. Ta có $(1 + \varepsilon a)(1 + \varepsilon b) = 1 + \varepsilon(a + b)$. Vậy có một dãy khớp các bó nhóm abel
$$ 0 \to \mathcal{O}_X \xrightarrow{\ a \mapsto 1 + \varepsilon a\ } \mathcal{O}_{X[\varepsilon]}^\times \to \mathcal{O}_X^\times \to 1 , $$ {#eq:cohb-unit-sequence}
và dãy này chẻ ra, vì $\mathcal{O}_X^\times \subset \mathcal{O}_{X[\varepsilon]}^\times$. Do đó $H^1(X, \mathcal{O}_{X[\varepsilon]}^\times) = H^1(X, \mathcal{O}_X) \oplus H^1(X, \mathcal{O}_X^\times)$. Theo @cor:shfc-picard, đây là khẳng định thứ nhất. Các bó $\mathcal{L}$ với $\mathcal{L}|_X \cong \mathcal{L}_0$ là các bó $q^\ast\mathcal{L}_0 \otimes \mathcal{L}'$ với $\mathcal{L}'|_X$ tầm thường.
:::

Với đường bậc ba $E$ của Mục 8.1, nhóm $H^1(E, \mathcal{O}_E)$ có số chiều $1$. Đây là phương mà theo đó điểm $P$ của $\mathcal{O}_E(P - O)$ có thể chuyển động. Với $\mathbb{P}^n$, nhóm này bằng $0$, và một phân thớ đường trên đó là cứng.

## Biến dạng của một lược đồ

Bây giờ chính lược đồ thay đổi. Đặt $R_m = k[t]/(t^{m+1})$ với $m \geq 0$, nên $R_0 = k$ và $R_1 = k[\varepsilon]$. Một *biến dạng* của $X$ trên $R_m$ là một lược đồ phẳng $\mathcal{X}$ trên $R_m$ cùng với một đẳng cấu $X \cong \mathcal{X} \times_{R_m} k$. Một *đẳng cấu* giữa các biến dạng là một đẳng cấu trên $R_m$ có thu hẹp lên $X$ là ánh xạ đồng nhất. Với $m = 1$, ta nói về các *biến dạng cấp một*. Tích $X \times_k \operatorname{Spec} R_m$ là biến dạng *tầm thường*. Vì $t$ là lũy linh nên $\mathcal{X}$ có cùng không gian tôpô với $X$.

Cho $X$ là trơn trên $k$. *Bó tiếp xúc* $\mathcal{T}_X = \mathcal{H}om(\Omega_{X/k}, \mathcal{O}_X)$ là tự do địa phương (@prop:smo-locally-free). Các lát cắt của nó trên một tập mở afin $\operatorname{Spec} B$ là các phép $k$-suy dẫn $B \to B$. Bổ đề tiếp theo nói rằng các lược đồ afin trơn không biến dạng, và rằng các phép suy dẫn chi phối các tự đẳng cấu của các biến dạng.

::: lemma lem:cohb-affine-deformation (Các lược đồ afin trơn là cứng) {lean="none: phát biểu dùng các biến dạng phẳng của các đại số trơn, mà thư viện này chưa phát biểu"}
Cho $B$ là một $k$-đại số trơn, $U = \operatorname{Spec} B$ và $m \geq 0$.

1. Mỗi biến dạng của $U$ trên $R_m$ đẳng cấu với biến dạng tầm thường.
2. Mỗi tự đẳng cấu của biến dạng tầm thường của $U$ trên $R_m$ nâng được lên một tự đẳng cấu trên $R_{m+1}$. Gọi $\varphi$ là một phép nâng, xem như một ánh xạ giữa các vành. Khi đó mọi phép nâng là các ánh xạ $(1 + t^{m+1}D)\varphi$ với $D \in \Gamma(U, \mathcal{T}_U)$, và $(1 + t^{m+1}D)\varphi = \varphi(1 + t^{m+1}D)$.
:::

::: proof
*Nâng các ánh xạ.* Cho $R' \to R'/I$ là một toàn cấu giữa các $k$-đại số với $I^2 = 0$, và cho $u : B \to R'/I$ là một đồng cấu. Ta khẳng định rằng $u$ nâng được lên $B \to R'$. Theo @thm:smo-lifting, điều này đúng một cách địa phương trên $\operatorname{Spec} R'$. Theo @lem:smo-lifts, hai phép nâng địa phương sai khác nhau một lát cắt của bó tựa mạch lạc trên $\operatorname{Spec} R'/I$ ứng với môđun $\operatorname{Hom}_B(\Omega_{B/k}, I)$. Vậy các hiệu của các phép nâng địa phương trên các phần giao là một đối chu trình Čech có giá trị trong bó này. Theo @thm:cech-affine, đó là một đối bờ, với một phủ hữu hạn bởi các tập mở chính. Sau một phép hiệu chỉnh, các phép nâng địa phương trùng nhau trên các phần giao và dán lại được.

*Phần 1.* Cho $\mathcal{U}$ là một biến dạng. Nó là afin theo @cor:cech-reduced, và ta viết $\mathcal{U} = \operatorname{Spec} B'$, trong đó $B'$ là phẳng trên $R_m$ và $B'/tB' = B$. Áp dụng bước thứ nhất cho $B'/t^{j+1}B' \to B'/t^jB'$ với $j = 1, \dots, m$, ta nâng được ánh xạ đồng nhất của $B$ lên một đồng cấu $B \to B'$ giữa các $k$-đại số. Nó cho ta $\psi : B \otimes_k R_m \to B'$, và $\psi$ là ánh xạ đồng nhất modulo $t$. Đối hạt nhân $Q$ của $\psi$ có tính chất $Q = tQ$, nên $Q = t^{m+1}Q = 0$. Gọi $N$ là hạt nhân. Vì $B'$ là phẳng nên $N/tN$ là hạt nhân của $\psi$ modulo $t$, và hạt nhân này bằng $0$. Vậy $N = 0$ như trên.

*Phần 2.* Một tự đẳng cấu trên $R_m$ được xác định bởi một đồng cấu $B \to B \otimes_k R_m$ nâng ánh xạ đồng nhất của $B$. Theo bước thứ nhất, đồng cấu này nâng được lên $B \to B \otimes_k R_{m+1}$, vì $(t^{m+1})$ có bình phương bằng $0$ trong $R_{m+1}$. Ánh xạ mở rộng $\varphi : B \otimes_k R_{m+1} \to B \otimes_k R_{m+1}$ là ánh xạ đồng nhất modulo $t$. Vậy nó là song ánh, như trong Phần 1. Theo @lem:smo-lifts, các phép nâng khác là $b \mapsto \varphi(b) + t^{m+1}D(b)$ với một phép suy dẫn $D : B \to B$. Vì $\varphi(b) \equiv b$ modulo $t$, đó là $(1 + t^{m+1}D)\varphi$ và cũng là $\varphi(1 + t^{m+1}D)$.
:::

Do đó một biến dạng của $X$ được dán từ các mảnh tầm thường. Dữ liệu dán là các trường vectơ trên các phần giao (@fig:cohb-first-order), và chúng lập thành một đối chu trình Čech.

::: figure fig:cohb-first-order {fig=g14-cohb-first-order width=0.75}
Ba tập mở afin của $X$. Trên mỗi tập, biến dạng là một tích. Trên các phần giao, hai tích được so sánh bởi các trường vectơ $D_{12}$, $D_{23}$ và $D_{13}$, và đẳng thức $D_{12} + D_{23} = D_{13}$ đúng ở nơi cả ba tập gặp nhau.
:::

::: theorem thm:cohb-kodaira-spencer (Biến dạng và bó tiếp xúc) {lean="none: phát biểu dùng các biến dạng của các lược đồ trơn và đối đồng điều của bó tiếp xúc, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ trơn và tách trên một trường $k$.

1. Các lớp đẳng cấu của các biến dạng cấp một của $X$ tương ứng song ánh với $H^1(X, \mathcal{T}_X)$. Biến dạng tầm thường ứng với $0$.
2. Nhóm các tự đẳng cấu của mỗi biến dạng cấp một đẳng cấu với $H^0(X, \mathcal{T}_X)$.
3. Cho $m \geq 0$, và cho $\mathcal{X}$ là một biến dạng của $X$ trên $R_m$. Nó có một *cản trở* $\operatorname{ob}(\mathcal{X}) \in H^2(X, \mathcal{T}_X)$. Cản trở này bằng $0$ khi và chỉ khi có một biến dạng trên $R_{m+1}$ có thu hẹp là $\mathcal{X}$ trên $R_m$.
:::

Lớp trong $H^1(X, \mathcal{T}_X)$ của một biến dạng cấp một là **lớp Kodaira-Spencer** của nó. Với $m = 1$, phần 3 nói về bước từ $k[t]/(t^2)$ sang $k[t]/(t^3)$.

::: proof
Cho $\mathfrak{U} = (U_i)$ là một phủ của $X$ bởi các tập mở afin, với tập chỉ số được sắp thứ tự toàn phần. Mọi giao của chúng đều là afin. Vậy $H^p(X, \mathcal{T}_X) = \check{H}^p(\mathfrak{U}, \mathcal{T}_X)$ theo @thm:cech-compare. Ta viết các ánh xạ giữa các lược đồ trên cùng một không gian như các ánh xạ giữa các hàm.

*Phần 1.* Cho $\mathcal{X}$ là một biến dạng cấp một. Theo bổ đề, có các đẳng cấu $\theta_i : \mathcal{O}_{U_i}[\varepsilon] \to \mathcal{O}_\mathcal{X}|_{U_i}$ giữa các biến dạng. Trên $U_{ij}$, tự đẳng cấu $\theta_i^{-1}\theta_j$ là ánh xạ đồng nhất modulo $\varepsilon$. Theo phần 2 của bổ đề, với $m = 0$, nó là $1 + \varepsilon D_{ij}$ với một phép suy dẫn $D_{ij} \in \Gamma(U_{ij}, \mathcal{T}_X)$. Từ $(\theta_i^{-1}\theta_j)(\theta_j^{-1}\theta_l) = \theta_i^{-1}\theta_l$, ta được
$$ D_{ij} + D_{jl} = D_{il} \quad\text{trên } U_{ijl} . $$ {#eq:cohb-ks-cocycle}
Một cách chọn khác của các $\theta_i$ là $\theta_i(1 + \varepsilon E_i)$ với $E_i \in \Gamma(U_i, \mathcal{T}_X)$. Nó đổi $D_{ij}$ thành $D_{ij} + E_j - E_i$. Vậy lớp của $(D_{ij})$ trong $\check{H}^1(\mathfrak{U}, \mathcal{T}_X)$ được xác định tốt, và nó chỉ phụ thuộc vào lớp đẳng cấu của $\mathcal{X}$. Nếu hai biến dạng có cùng một lớp thì ta có thể chọn các $\theta_i$ sao cho các $D_{ij}$ bằng nhau, và các đẳng cấu địa phương dán lại được. Ngược lại, mỗi đối chu trình $(D_{ij})$ dán các lược đồ $U_i[\varepsilon]$ thành một biến dạng, theo @eq:cohb-ks-cocycle. Một phủ afin thứ hai cho ta cùng một lớp trong $H^1(X, \mathcal{T}_X)$, vì hợp của hai phủ cũng là một phủ afin, và ta có thể thu hẹp các đối chu trình từ phủ này.

*Phần 2.* Một tự đẳng cấu là $1 + \varepsilon E_i$ trên $U_i$, đối với $\theta_i$. Trên $U_{ij}$, việc chuyển từ $\theta_i$ sang $\theta_j$ thay nó bằng liên hợp của nó với $1 + \varepsilon D_{ij}$. Các ánh xạ này giao hoán với nhau, nên $E_i = E_j$ trên $U_{ij}$. Do đó các $E_i$ dán lại thành một lát cắt toàn cục của $\mathcal{T}_X$.

*Phần 3.* Chọn các đẳng cấu $\theta_i$ từ các biến dạng tầm thường của $U_i$ trên $R_m$ đến $\mathcal{X}|_{U_i}$, và đặt $\varphi_{ij} = \theta_i^{-1}\theta_j$. Với $i < j$, gọi $\tilde\varphi_{ij}$ là một phép nâng của $\varphi_{ij}$ lên $R_{m+1}$. Với $i < j < l$, các ánh xạ $\tilde\varphi_{ij}\tilde\varphi_{jl}$ và $\tilde\varphi_{il}$ đều là phép nâng của $\varphi_{il}$. Vậy
$$ \tilde\varphi_{ij}\tilde\varphi_{jl} = (1 + t^{m+1}c_{ijl})\,\tilde\varphi_{il} , \qquad c_{ijl} \in \Gamma(U_{ijl}, \mathcal{T}_X) . $$ {#eq:cohb-obstruction}
Các nhân tử $1 + t^{m+1}c$ giao hoán với mọi $\tilde\varphi_{ij}$. Trên $U_{ijlq}$, ta tính $\tilde\varphi_{ij}\tilde\varphi_{jl}\tilde\varphi_{lq}$ theo hai cách và được $c_{ijl} + c_{ilq} = c_{jlq} + c_{ijq}$. Điều này nói rằng $c$ là một đối chu trình Čech. Một phép nâng khác là $(1 + t^{m+1}e_{ij})\tilde\varphi_{ij}$, và nó làm $c_{ijl}$ thay đổi một lượng $e_{ij} + e_{jl} - e_{il}$, tức là một đối bờ. Một cách chọn khác $\theta_i\psi_i$ của các đẳng cấu, với các phép nâng $\tilde\psi_i$, cho phép dùng các phép nâng $\tilde\psi_i^{-1}\tilde\varphi_{ij}\tilde\psi_j$, và các phép nâng này có cùng $c$. Vậy lớp $\operatorname{ob}(\mathcal{X})$ của $c$ trong $H^2(X, \mathcal{T}_X)$ chỉ phụ thuộc vào $\mathcal{X}$. Như trong Phần 1, nó không phụ thuộc vào phủ.

Nếu lớp này bằng $0$ thì ta có thể chọn các phép nâng với $c = 0$. Chúng dán các biến dạng tầm thường của các $U_i$ trên $R_{m+1}$ thành một biến dạng có thu hẹp là $\mathcal{X}$. Ngược lại, cho $\mathcal{X}'$ là một biến dạng như vậy. Theo bổ đề, có các đẳng cấu $\theta'_i$ từ các biến dạng tầm thường đến $\mathcal{X}'|_{U_i}$. Theo phần 2 của bổ đề, ta có thể hiệu chỉnh chúng để chúng là phép nâng của các $\theta_i$. Các phép nâng $\theta_i'^{-1}\theta'_j$ của $\varphi_{ij}$ có $c = 0$.
:::

Trên một đường cong trơn, $H^2(X, \mathcal{T}_X) = 0$ theo @thm:shfc-vanishing. Vậy mỗi biến dạng cấp một của một đường cong mở rộng được lên mọi $R_m$.

::: example ex:cohb-curves-tangent (Đường cong có giống không, giống một và lớn hơn)
Cho $X$ là một đường cong trơn. Khi đó $\mathcal{T}_X$ là đối ngẫu của phân thớ đường $\omega_X$.

| đường cong | $\mathcal{T}_X$ | $h^0(\mathcal{T}_X)$ | $h^1(\mathcal{T}_X)$ |
| --- | --- | --- | --- |
| $\mathbb{P}^1_k$ | $\mathcal{O}(2)$ | $3$ | $0$ |
| đường bậc ba phẳng trơn | $\mathcal{O}_X$ | $1$ | $1$ |
| đường bậc bốn phẳng trơn | $\mathcal{O}_X(-1)$ | $0$ | $6$ |

Các bó đến từ @cor:smo-hypersurface, và các con số đến từ @thm:cpsp-cohomology và @prop:cpsp-hypersurface. Với đường bậc bốn, $\chi(\mathcal{O}_X(-1)) = \binom{1}{2} - \binom{-3}{2} = -6$ theo @thm:cpsp-intersection. Vậy $\mathbb{P}^1$ là cứng, và một đường bậc ba thay đổi theo một phương. Đường bậc bốn có giống $3$, và $6 = 3 \cdot 3 - 3$. Thực ra mỗi đường cong trơn, riêng và liên thông hình học có giống $g \geq 2$ đều có $h^0(\mathcal{T}_X) = 0$ và $h^1(\mathcal{T}_X) = 3g - 3$. Điều này suy ra từ định lý Riemann-Roch (@thm:rrcv-riemann-roch): bậc của $\mathcal{T}_X$ là $2 - 2g < 0$, và $\chi(\mathcal{T}_X) = 2 - 2g + 1 - g$.
:::

## Biến dạng của một lược đồ con đóng

Cuối cùng, cho $X$ cố định, và cho một lược đồ con đóng $Z \subseteq X$ thay đổi trong $X$.

::: definition def:cohb-normal (Bó pháp) {lean="none: định nghĩa dùng bó đối pháp của một lược đồ con đóng, mà thư viện này chưa phát biểu"}
Cho $Z$ là một lược đồ con đóng của một lược đồ $X$ với bó iđêan $\mathcal{I}$. **Bó pháp** của $Z$ trong $X$ là bó $\mathcal{N}_{Z/X} = \mathcal{H}om_{\mathcal{O}_Z}(\mathcal{I}/\mathcal{I}^2, \mathcal{O}_Z)$ trên $Z$.
:::

Bó đối pháp $\mathcal{I}/\mathcal{I}^2$ không nhất thiết là tự do địa phương, và khi đó bó pháp có thể khác thường. Nếu $Z$ được xác định một cách địa phương bởi một dãy chính quy có độ dài $r$ thì cả hai bó là tự do địa phương hạng $r$ (@lem:sdua-conormal).

::: proposition prop:cohb-hilbert-tangent (Không gian tiếp xúc của hàm tử Hilbert) {lean="none: phát biểu dùng các họ phẳng gồm các lược đồ con đóng, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ trên một trường $k$ và $Z \subseteq X$ là một lược đồ con đóng với bó iđêan $\mathcal{I}$. Các lược đồ con đóng $\mathcal{Z} \subseteq X[\varepsilon]$ phẳng trên $k[\varepsilon]$ và có $\mathcal{Z} \cap X = Z$ tương ứng song ánh với $H^0(Z, \mathcal{N}_{Z/X})$. Nói riêng, nếu $X$ là riêng trên $k$ thì $H^0(Z, \mathcal{N}_{Z/X})$ là không gian tiếp xúc tại $Z$ của hàm tử Hilbert của $X$ trên $k$.
:::

::: proof
*Trường hợp afin.* Cho $X = \operatorname{Spec} B$ và cho $Z$ có iđêan $I$. Ta tìm các iđêan $I' \subseteq B[\varepsilon] = B \oplus \varepsilon B$ có ảnh là $I$ trong $B$ sao cho $B[\varepsilon]/I'$ là phẳng trên $k[\varepsilon]$. Iđêan duy nhất của $k[\varepsilon]$ ngoài $0$ và toàn bộ vành là $(\varepsilon) \cong k$. Vậy theo @thm:exto-flat, tính phẳng có nghĩa là ánh xạ $B/I = (B[\varepsilon]/I') \otimes k \to B[\varepsilon]/I'$, $b \mapsto \varepsilon b$, là đơn ánh. Nói cách khác, $\varepsilon b \in I'$ kéo theo $b \in I$. Điều ngược lại luôn đúng: nếu $b \in I$ thì có một phần tử $b + \varepsilon c$ nào đó thuộc $I'$, và $\varepsilon b$ cũng vậy.

Cho $I'$ là một iđêan như vậy. Với $a \in I$ có một $b \in B$ với $a + \varepsilon b \in I'$, và $b$ là duy nhất modulo $I$. Ta đặt $u(a) = b + I$. Đây là một ánh xạ $B$-tuyến tính $I \to B/I$. Nó triệt tiêu trên $I^2$, vì $u(aa') = au(a') = 0$. Vậy $u \in \operatorname{Hom}(I/I^2, B/I)$. Ngược lại, mỗi $u$ như vậy cho ta
$$ I' = \{ a + \varepsilon b : a \in I , \ b + I = u(a) \} . $$ {#eq:cohb-graph-ideal}
Đây là một iđêan, vì $(c + \varepsilon d)(a + \varepsilon b) = ca + \varepsilon(cb + da)$ với $da \in I$. Nó có hai tính chất trên, và hai cách xây dựng là nghịch đảo của nhau.

*Trường hợp tổng quát.* Các cách xây dựng giao hoán với phép thu hẹp lên các tập mở afin nhỏ hơn. Vậy chúng dán lại được, và các họ toàn cục tương ứng với các lát cắt toàn cục của $\mathcal{N}_{Z/X}$.

Nếu $X$ là riêng trên $k$ thì mỗi $\mathcal{Z}$ như vậy là riêng và có biểu diễn hữu hạn trên $k[\varepsilon]$. Vậy ta đã mô tả các phần tử của @def:fop-tangent cho hàm tử trong @def:fop-hilbert.
:::

::: example ex:cohb-twisted-cubic (Đường bậc ba xoắn)
Cho $C \subset \mathbb{P}^3_k$ là ảnh của $(s : t) \mapsto (s^3 : s^2t : st^2 : t^3)$. Bó iđêan của nó được sinh bởi ba dạng bậc hai, đó là các định thức con có dấu $q_0, q_1, q_2$ cỡ $2$ của ma trận
$$ \begin{pmatrix} x_0 & x_1 & x_2 \\ x_1 & x_2 & x_3 \end{pmatrix} . $$ {#eq:cohb-cubic-matrix}
Trên $C \cong \mathbb{P}^1$, ta có $\mathcal{O}_C(1) = \mathcal{O}(3)$. Vậy các $q_i$ cho ta một toàn ánh $\mathcal{O}(-6)^3 \to \mathcal{I}/\mathcal{I}^2$. Các hàng của ma trận là các hệ thức giữa các $q_i$. Trên $C$, chúng là $s$ và $t$ nhân với vectơ $(s^2, st, t^2)$. Do đó ánh xạ này biến vectơ đó thành không, và nó phân tích qua
$$ \mathcal{O}(-6)^3 \to \mathcal{O}(-5)^2 , \qquad (a, b, c) \mapsto (ta - sb,\ tb - sc) . $$ {#eq:cohb-conormal-cubic}
Ánh xạ này là toàn ánh với hạt nhân $\mathcal{O}(-8) \cdot (s^2, st, t^2)$. Ta được một toàn ánh $\mathcal{O}(-5)^2 \to \mathcal{I}/\mathcal{I}^2$. Trong mảnh $x_0 = 1$, đường cong là $x_2 = x_1^2$, $x_3 = x_1^3$, nên $\mathcal{I}/\mathcal{I}^2$ là tự do hạng $2$ ở đó, và cũng vậy với $x_3 = 1$. Một toàn ánh từ một phân thớ hạng $2$ lên một phân thớ hạng $2$ khác là một đẳng cấu. Vậy
$$ \mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}(5) \oplus \mathcal{O}(5) , \qquad h^0(\mathcal{N}_{C/\mathbb{P}^3}) = 12 , \qquad h^1(\mathcal{N}_{C/\mathbb{P}^3}) = 0 , $$ {#eq:cohb-normal-cubic}
trên mọi trường. Điều này khớp với một phép đếm. Mọi đường bậc ba xoắn đều là ảnh của cùng một đường bậc ba xoắn qua các ánh xạ tuyến tính. Nhóm của các ánh xạ này có $15$ tham số, và $3$ trong số đó chỉ làm $C$ chuyển động trong chính nó.
:::

::: example ex:cohb-line-on-cubic (Một đường thẳng trên một mặt bậc ba)
Cho $X \subset \mathbb{P}^3_k$ là một mặt bậc ba trơn chứa một đường thẳng $L$. Khi đó $\omega_X = \mathcal{O}_X(-1)$ theo @cor:smo-hypersurface.

Một cách địa phương, đường thẳng này được xác định bởi một phương trình trong $X$. Để thấy điều đó, cho $l_1 = l_2 = 0$ là các phương trình của $L$ và $F = l_1g_1 + l_2g_2$ là phương trình của $X$. Ta dùng cùng các chữ này cho các phương trình địa phương ở gần một điểm đóng $x \in L$. Gọi $\mathfrak{m}$ là iđêan tối đại của $\mathcal{O}_{\mathbb{P}^3,x}$. Vành $\mathcal{O}_{X,x}$ là chính quy có số chiều $2$ (@thm:smo-regular), nên $F \notin \mathfrak{m}^2$. Vì $l_1, l_2 \in \mathfrak{m}$ nên một $g_i$ là phần tử khả nghịch tại $x$, chẳng hạn $g_1$. Khi đó $l_1 = -g_1^{-1}g_2l_2$ trên $X$ ở gần $x$, và $l_2$ sinh ra iđêan của $L$. Phần tử $l_2$ khác $0$ trong $\mathcal{O}_{X,x}$, vì $\dim L < \dim X$. Vậy nó không phải là ước của không (@thm:rlr-domain).

Do đó $\mathcal{N}_{L/X}$ là một phân thớ đường. Theo @thm:smo-adjunction, $\mathcal{O}_L(-2) = \omega_L \cong \mathcal{O}_L(-1) \otimes \mathcal{N}_{L/X}$. Vậy $\mathcal{N}_{L/X} \cong \mathcal{O}_L(-1)$, và $h^0(\mathcal{N}_{L/X}) = 0$. Đường thẳng này không chuyển động, kể cả ở cấp một.
:::

::: check chk:cohb-deformations

1. Tìm $h^1(X, \mathcal{O}_X)$ của một đường bậc bốn phẳng trơn, và nói con số này có nghĩa gì.
2. Cho $Z$ là $n$ điểm $k$-hữu tỉ khác nhau trong một mặt trơn $X$. Khi đó $h^0(\mathcal{N}_{Z/X})$ bằng bao nhiêu?
3. Cho $X$ là trơn và afin. Khi đó $H^1(X, \mathcal{T}_X)$ và $H^2(X, \mathcal{T}_X)$ là gì?
:::
