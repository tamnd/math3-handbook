---
title: "Một phức cho mọi thớ"
source: content/G14-cohomology-of-schemes/08-base-change/02-cohb-complex.md
source_hash: "ffa83e23"
translator: agent
reviewed_by: ""
---

## Phức Čech của một họ

Cho $f : X \to Y$ là một cấu xạ riêng vào một lược đồ Noether địa phương, và cho $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $Y$ (@def:flm-flat). Với một điểm $y \in Y$, gọi $\kappa(y)$ là trường thặng dư của nó. Thớ là $X_y = X \times_Y \operatorname{Spec}\kappa(y)$, và $\mathcal{F}_y$ là kéo lùi của $\mathcal{F}$ lên $X_y$. Ta viết
$$ h^i(y) = h^i(y, \mathcal{F}) = \dim_{\kappa(y)} H^i(X_y, \mathcal{F}_y) . $$ {#eq:cohb-numbers}
Các số này là hữu hạn, vì $X_y$ là riêng trên $\kappa(y)$ (@thm:sfin-proper). Mọi câu hỏi của chương này về các số đó đều là địa phương trên $Y$. Vậy cho $Y = \operatorname{Spec} A$ với một vành Noether $A$. Với một đồng cấu $A \to B$, đặt $X_B = X \times_Y \operatorname{Spec} B$, và gọi $\mathcal{F}_B$ là kéo lùi của $\mathcal{F}$ lên $X_B$.

Chọn một phủ $\mathfrak{U}$ của $X$ gồm $n + 1$ tập mở afin $U_0, \dots, U_n$. Vì $X$ là tách trên $\operatorname{Spec} A$ nên mọi giao $U_{i_0 \dots i_p}$ đều afin (@prop:vlc-affine-intersection). Gọi $C^\bullet = \check{C}^\bullet(\mathfrak{U}, \mathcal{F})$ là phức Čech có thứ tự. Phức này có các số hạng $C^p = \prod\mathcal{F}(U_{i_0 \dots i_p})$ với $i_0 < \dots < i_p$. Vậy $C^p = 0$ trừ khi $0 \leq p \leq n$. Mỗi $C^p$ là một $A$-môđun phẳng theo @prop:flm-affine.

Nghịch ảnh của các tập $U_i$ trong $X_B$ lập thành một phủ afin $\mathfrak{U}_B$ của $X_B$. Trên một tập afin $U = U_{i_0 \dots i_p}$, các lát cắt của $\mathcal{F}_B$ là $\mathcal{F}(U) \otimes_A B$ (@prop:qcoh-tilde-rules). Vậy phức Čech của $\mathcal{F}_B$ là $C^\bullet \otimes_A B$. Lược đồ $X_B$ là tách trên $\operatorname{Spec} B$, và @thm:cech-compare cho ta
$$ H^i(X_B, \mathcal{F}_B) \cong H^i(C^\bullet \otimes_A B) \quad\text{với mọi } i \text{ và mọi } A \to B . $$ {#eq:cohb-cech}
Ở đây vành $B$ không nhất thiết là Noether. Với $B = \kappa(y)$, đây là đối đồng điều của thớ. Vậy chỉ cần một phức trên $A$ là biết được đối đồng điều của mọi thớ. Nhưng các số hạng của phức này rất lớn: với $X = \mathbb{P}^1_A$ và $\mathcal{F} = \mathcal{O}_X$, ta đã có $C^0 = A[t] \oplus A[t^{-1}]$. Đối đồng điều của chính $C^\bullet$ thì nhỏ, vì $H^i(X, \mathcal{F})$ là một $A$-môđun hữu hạn sinh theo @thm:sfin-proper. Ta muốn có một phức với các số hạng nhỏ, như trong @fig:cohb-complex.

::: figure fig:cohb-complex {fig=g14-cohb-complex width=0.95}
Phức Čech của một họ và một phức nhỏ có cùng đối đồng điều. Ánh xạ $g$ cho ta các đẳng cấu trên đối đồng điều, và điều này vẫn đúng sau mọi phép đổi cơ sở $A \to B$.
:::

## Thay thế phức

::: lemma lem:cohb-perfect (Một phức nhỏ) {lean="none: phát biểu nói về các phức gồm các môđun phẳng có đối đồng điều hữu hạn sinh, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether và $C^\bullet$ là một phức gồm các $A$-môđun phẳng với $C^i = 0$ trừ khi $0 \leq i \leq n$. Giả sử mọi $H^i(C^\bullet)$ đều hữu hạn sinh. Khi đó có một phức $K^\bullet$ gồm các $A$-môđun xạ ảnh hữu hạn sinh và một cấu xạ phức $g : K^\bullet \to C^\bullet$ với các tính chất sau.

1. Ta có $K^i = 0$ trừ khi $0 \leq i \leq n$, và $K^i$ là tự do với $i \geq 1$.
2. Với mỗi $A$-môđun $M$ và mọi $i$, ánh xạ $H^i(K^\bullet \otimes_A M) \to H^i(C^\bullet \otimes_A M)$ là một đẳng cấu.
:::

Chứng minh dựng $K^\bullet$ từ phải sang trái. Ở mỗi bậc, ta thêm các phần tử sinh cho những lớp còn thiếu, và thêm các phần tử sinh mà vi phân của chúng làm triệt tiêu những lớp thừa. Tính phẳng chỉ được dùng ở bước cuối cùng.

::: proof
*Các môđun tự do ở các bậc $\geq p$.* Với $p = n + 1, n, \dots, 0$, ta dựng các môđun tự do hữu hạn sinh $K^i$ với $i \geq p$, các vi phân $d : K^i \to K^{i+1}$ với $d^2 = 0$, và các ánh xạ $g : K^i \to C^i$ với $gd = dg$. Gọi $Z^i(K)$ là hạt nhân của $d$ trên $K^i$. Phép dựng có hai tính chất sau.

- Các ánh xạ $g$ cho ta các đẳng cấu $H^i(K^\bullet) \to H^i(C^\bullet)$ với mọi $i > p$.
- Ánh xạ $Z^p(K) \to H^p(C^\bullet)$, $z \mapsto [g(z)]$, là toàn ánh.

Với $p = n + 1$, ta lấy $K^i = 0$ với mọi $i \geq n + 1$. Giả sử đã có các môđun ứng với $p + 1$, trong đó $0 \leq p \leq n$. Gọi $B$ là hạt nhân của ánh xạ $Z^{p+1}(K) \to H^{p+1}(C^\bullet)$. Môđun này hữu hạn sinh, vì $A$ là Noether. Chọn một môđun tự do hữu hạn sinh $F$ cùng với một toàn ánh $d$ từ môđun này lên $B$. Với mỗi vectơ cơ sở $e$ của $F$, lớp của $g(de)$ bằng $0$, nên $g(de) = dc$ với một $c \in C^p$ nào đó. Ta đặt $g(e) = c$. Cũng chọn các đối chu trình $c_1, \dots, c_s \in C^p$ có các lớp sinh ra $H^p(C^\bullet)$. Gọi $F'$ là môđun tự do với cơ sở $e_1, \dots, e_s$, và đặt $de_j = 0$ và $g(e_j) = c_j$. Đặt $K^p = F \oplus F'$. Khi đó $d^2 = 0$ và $gd = dg$. Ảnh của $d$ trong $K^{p+1}$ là $B$. Vậy $H^{p+1}(K^\bullet) = Z^{p+1}(K)/B$, và bây giờ ánh xạ từ môđun này đến $H^{p+1}(C^\bullet)$ là đơn ánh. Từ trước nó đã là toàn ánh. Tính chất thứ hai đúng, vì $F' \subseteq Z^p(K)$.

*Bậc $0$.* Sau bước $p = 0$, ánh xạ $Z^0(K) \to H^0(C^\bullet) \subseteq C^0$ là toàn ánh, nhưng có thể không là đơn ánh. Hạt nhân của nó là $N = \ker d \cap \ker g$ trong $K^0$. Ta thay $K^0$ bằng $K^0/N$. Các ánh xạ $d$ và $g$ vẫn xác định, và ảnh của $d$ trong $K^1$ vẫn như cũ. Vậy bây giờ $g$ cho ta các đẳng cấu $H^i(K^\bullet) \to H^i(C^\bullet)$ với mọi $i$. Môđun $K^0$ là hữu hạn sinh.

*Tính phẳng.* Gọi $L^\bullet$ là nón của $g$, với $L^i = K^{i+1} \oplus C^i$ (@def:lexh-cone). Phức này là khớp theo @cor:lexh-cone-qis, và $L^i = 0$ trừ khi $-1 \leq i \leq n$. Mọi $L^i$ với $i \geq 0$ đều phẳng. Gọi $Z^i$ là hạt nhân của $d : L^i \to L^{i+1}$. Ta có các dãy khớp
$$ 0 \to Z^i \to L^i \to Z^{i+1} \to 0 . $$ {#eq:cohb-cone-cocycles}
Ta có $Z^{n+1} = 0$. Nếu $Z^{i+1}$ và $L^i$ là phẳng thì dãy khớp dài của $\operatorname{Tor}$ và @thm:exto-flat cho thấy $Z^i$ là phẳng. Vậy $Z^n, \dots, Z^0$ là phẳng. Vì $L^{-1} = K^0$ và $Z^{-1} = 0$, ta được $K^0 \cong Z^0$. Vậy $K^0$ là phẳng và hữu hạn sinh trên một vành Noether. Môđun này là xạ ảnh theo @prop:flt-projective.

*Tích tensor.* Cho $M$ là một $A$-môđun. Vì $\operatorname{Tor}_1^A(Z^{i+1}, M) = 0$ nên các dãy @eq:cohb-cone-cocycles vẫn khớp sau khi lấy tích tensor với $M$. Vậy $L^\bullet \otimes_A M$ là khớp. Đây là nón của $g \otimes 1 : K^\bullet \otimes_A M \to C^\bullet \otimes_A M$, và tính chất thứ hai suy ra từ @cor:lexh-cone-qis.
:::

::: theorem thm:cohb-complex (Một phức cho mọi thớ) {lean="none: phát biểu dùng đối đồng điều mạch lạc của các cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $X$ là một lược đồ riêng trên $A$ và $\mathcal{F}$ là một bó mạch lạc trên $X$ phẳng trên $A$. Giả sử $X$ có một phủ gồm $n + 1$ tập mở afin. Khi đó có một phức
$$ K^\bullet : \quad 0 \to K^0 \xrightarrow{\ d^0\ } K^1 \xrightarrow{\ d^1\ } \cdots \to K^n \to 0 $$ {#eq:cohb-complex}
gồm các $A$-môđun xạ ảnh hữu hạn sinh, với $K^i$ tự do khi $i \geq 1$, và có các đẳng cấu
$$ H^i(X_B, \mathcal{F}_B) \cong H^i(K^\bullet \otimes_A B) $$ {#eq:cohb-universal}
với mọi $i$ và mọi đồng cấu $A \to B$. Các đẳng cấu này là tự nhiên theo $B$. Nói riêng, $H^i(X, \mathcal{F}) \cong H^i(K^\bullet)$, và $H^i(X_y, \mathcal{F}_y) \cong H^i(K^\bullet \otimes_A \kappa(y))$ với mỗi $y \in \operatorname{Spec} A$.
:::

::: proof
Phức Čech $C^\bullet$ thỏa mãn các giả thiết của @lem:cohb-perfect: các số hạng của nó là phẳng, và đối đồng điều $H^i(X, \mathcal{F})$ của nó là hữu hạn sinh theo @thm:sfin-proper. Ta lấy $K^\bullet$ và $g$ từ bổ đề này. Với $M = B$ và @eq:cohb-cech, ta được @eq:cohb-universal. Cho $B \to B'$ là một đồng cấu các $A$-đại số. Ánh xạ $C^\bullet \otimes_A B \to C^\bullet \otimes_A B'$ là phép kéo lùi các đối xích Čech, và phép so sánh các lớp Čech với các lớp đối đồng điều giao hoán với các phép kéo lùi. Vậy các đẳng cấu là tự nhiên theo $B$.
:::

Phức $K^\bullet$ không là duy nhất, nhưng các nhóm trong @eq:cohb-universal không phụ thuộc vào cách chọn. Với một điểm $y$ cho trước, có một $a \in A$ với $a(y) \neq 0$ sao cho $K^0_a$ là tự do trên $A_a$ (@prop:flt-projective). Vậy sau khi chuyển sang một lân cận afin nhỏ hơn của $y$, mọi $K^i$ đều tự do, và các ánh xạ $d^i$ là các ma trận với các phần tử thuộc $A$. Phức của thớ tại $y$ có cùng các ma trận đó, với giá trị tại $y$ của các phần tử. Hãy ghi nhớ hình ảnh này: *một họ cho ta hữu hạn ma trận các hàm trên cơ sở, và đối đồng điều của một thớ được tính bằng đại số tuyến tính từ các giá trị của chúng.*

Không thể bỏ tính phẳng của $\mathcal{F}$. @exr:cohb-complex-flat cho ta một bó mà đối với nó không có phức nào như thế.

## Hai phức có ma trận một phần tử

Tình huống sau đây thường xuất hiện. Cho $0 \to \mathcal{G} \to \mathcal{F} \to \mathcal{H} \to 0$ là một dãy khớp các bó mạch lạc trên $X$ phẳng trên $A$. Giả sử với mỗi $A \to B$, bó $\mathcal{G}_B$ chỉ có đối đồng điều ở bậc $1$, đó là $H^1(X_B, \mathcal{G}_B) = Bz$, tự do với cơ sở $z$. Giả sử bó $\mathcal{H}_B$ chỉ có đối đồng điều ở bậc $0$, đó là $H^0(X_B, \mathcal{H}_B) = Bs$, tự do với cơ sở $s$. Cấu xạ nối $H^0(X, \mathcal{H}) \to H^1(X, \mathcal{G})$ gửi $s$ đến $uz$ với một $u \in A$ nào đó.

Ta khẳng định rằng có thể lấy $K^\bullet$ là phức $A \xrightarrow{u} A$ ở các bậc $0$ và $1$. Nâng $s$ lên một đối xích Čech $\tilde{s}$ của $\mathcal{F}$ ở bậc $0$, và gọi $\tilde{z}$ là một đối chu trình của $\mathcal{G}$ ứng với $z$. Khi đó $d\tilde{s} = u\tilde{z} + dw$ với một đối xích $w$ của $\mathcal{G}$, và ta thay $\tilde{s}$ bằng $\tilde{s} - w$. Bây giờ ánh xạ $g$ với $g(1) = \tilde{s}$ ở bậc $0$ và $g(1) = \tilde{z}$ ở bậc $1$ là một cấu xạ phức. Sau mọi phép đổi cơ sở, $g$ cho ta các đẳng cấu trên đối đồng điều. Điều này suy ra từ bổ đề năm (@thm:chcx-five) đối với dãy $0 \to A[-1] \to K^\bullet \to A \to 0$ và dãy các phức Čech của $\mathcal{G}$, $\mathcal{F}$ và $\mathcal{H}$.

::: example ex:cohb-line-complex (Sự suy biến của một phân thớ trên đường thẳng)
Cho $A = k[t]$ và $X = \mathbb{P}^1_A$. Lớp $t \cdot [x_0^{-1}x_1^{-1}] \in H^1(X, \mathcal{O}(-2))$ ứng với một mở rộng $0 \to \mathcal{O}(-2) \to \mathcal{E} \to \mathcal{O} \to 0$ theo @prop:shfc-ext-one. Ở đây $z = [x_0^{-1}x_1^{-1}]$ và $s = 1$ thỏa mãn các giả thiết theo @thm:cpsp-cohomology, và $u = t$. Vậy $K^\bullet$ là
$$ k[t] \xrightarrow{\ t\ } k[t] . $$ {#eq:cohb-line-complex}
Do đó $H^0(X, \mathcal{E}) = 0$ và $H^1(X, \mathcal{E}) = k[t]/(t)$. Thớ trên một điểm $c \in k$ có phức $k \xrightarrow{c} k$. Vậy $h^0(c) = h^1(c) = 0$ với $c \neq 0$, và $h^0(0) = h^1(0) = 1$. Lát cắt trên điểm $t = 0$ không đến từ một lát cắt nào trên $\mathbb{A}^1$, và cũng không đến từ một lân cận nào của $0$.
:::

::: example ex:cohb-elliptic-complex (Các phân thớ đường bậc không trên một đường bậc ba)
Cho $k$ là đóng đại số, cho $E \subset \mathbb{P}^2_k$ là một đường bậc ba trơn và $O \in E$ là một điểm. Ta lấy $X = E \times E$, với phép chiếu thứ hai $p$ xuống $Y = E$. Gọi $\Delta$ là đường chéo, và đặt $D = \{O\} \times E$ và $\mathcal{L} = \mathcal{O}_X(\Delta - D)$. Thớ của $\mathcal{L}$ trên $P \in Y$ là $\mathcal{O}_E(P - O)$. Dãy
$$ 0 \to \mathcal{O}_X(-D) \to \mathcal{L} \to \mathcal{L}|_\Delta \to 0 $$ {#eq:cohb-diagonal}
có dạng ở trên, trên mỗi tập mở afin của $Y$ mà ở đó các phân thớ đường sau đây là tầm thường. Bó $\mathcal{O}_X(-D)$ là kéo lùi của $\mathcal{O}_E(-O)$ từ nhân tử thứ nhất. Từ $0 \to \mathcal{O}_E(-O) \to \mathcal{O}_E \to \kappa(O) \to 0$ và $h^0(\mathcal{O}_E) = h^1(\mathcal{O}_E) = 1$ (@prop:cpsp-hypersurface), ta được $h^0(\mathcal{O}_E(-O)) = 0$ và $h^1(\mathcal{O}_E(-O)) = 1$. Vậy $R^1p_\ast\mathcal{O}_X(-D) \cong \mathcal{O}_Y$ theo @thm:cech-flat-base-change.

Đường chéo đẳng cấu với $Y$ qua $p$. Trên đường chéo, $\mathcal{O}_X(\Delta)|_\Delta$ là đối ngẫu của bó đối pháp $\Omega_E$, và bó này là tầm thường theo @cor:smo-hypersurface. Vậy $p_\ast(\mathcal{L}|_\Delta) \cong \mathcal{O}_Y(-O)$. Cấu xạ nối $\delta : \mathcal{O}_Y(-O) \to \mathcal{O}_Y$ là một lát cắt của $\mathcal{O}_Y(O)$.

Tại điểm $P$, hạt nhân của $\delta \otimes \kappa(P)$ là $H^0(E, \mathcal{O}_E(P - O))$. Với $P = O$, không gian này có số chiều $1$. Với $P \neq O$, nó bằng $0$. Thật vậy, một phần tử khác không sẽ là một hàm khác hằng trên $E$ chỉ có một cực điểm, và đó là cực điểm đơn. Theo @cor:cdiv-one-pole, khi đó $E \cong \mathbb{P}^1$, nhưng $h^1(\mathcal{O}_E) = 1$. Vậy $\delta \neq 0$. Không gian $H^0(E, \mathcal{O}_E(O))$ chỉ có các hằng số, cũng vì lý do đó. Do đó $\delta$ là một bội khác không của phép bao hàm $\mathcal{O}_Y(-O) \subset \mathcal{O}_Y$. Ở gần $O$, phức $K^\bullet$ là $A \xrightarrow{u} A$, trong đó $u$ sinh ra iđêan tối đại của $\mathcal{O}_{E,O}$, và
$$ p_\ast\mathcal{L} = 0 , \qquad R^1p_\ast\mathcal{L} \cong \kappa(O) . $$ {#eq:cohb-elliptic-images}
:::

Hai họ có cùng một phức nhỏ, chỉ khác tên của tọa độ. Trong cả hai họ, số $h^0$ nhảy tại một điểm của một đường thẳng hoặc một đường cong, mặc dù không có lát cắt nào trên một lân cận giải thích bước nhảy này.

::: check chk:cohb-complex

1. Phức $K^\bullet$ nào ứng với $\mathcal{O}(m)$ trên $\mathbb{P}^1_A$, với $m \geq 0$ và với $m \leq -2$? Phức nào ứng với $m = -1$?
2. Chứng minh của @lem:cohb-perfect dùng giả thiết $A$ là Noether ở đâu?
3. Trong @ex:cohb-line-complex, tìm $H^0$ và $H^1$ của $\mathcal{E}_B$ với $B = k[t]/(t^2)$.
:::
