---
title: "Hàm hình thức"
source: content/G14-cohomology-of-schemes/08-base-change/07-cohb-formal-functions.md
source_hash: "54d8b860"
translator: agent
reviewed_by: ""
---

## Mọi phép làm dày cùng một lúc

Thớ trên một điểm không cho biết đối đồng điều ở gần điểm đó. Với họ trong @ex:cohb-line-complex, thớ trên $0$ có một lát cắt khác không, còn không lân cận nào có một lát cắt như vậy. Vậy ta xét thớ cùng với mọi phép làm dày của nó.

Cho $A$ là một vành Noether, $I$ là một iđêan, $f : X \to \operatorname{Spec} A$ là một cấu xạ riêng và $\mathcal{F}$ là một bó mạch lạc trên $X$. Với $m \geq 1$, đặt
$$ X_m = X \times_{\operatorname{Spec} A} \operatorname{Spec} A/I^m , \qquad \mathcal{F}_m = \mathcal{F}/I^m\mathcal{F} . $$ {#eq:cohb-thickenings}
Vậy $X_1$ là phần của $X$ nằm trên tập đóng xác định bởi $I$, và $X_1 \subseteq X_2 \subseteq \cdots$ là các phép làm dày của nó trên cùng một không gian (@fig:cohb-formal). Các ánh xạ thu hẹp $H^i(X, \mathcal{F}) \to H^i(X_m, \mathcal{F}_m)$ bằng $0$ trên $I^mH^i(X, \mathcal{F})$. Chúng cho ta các ánh xạ
$$ H^i(X, \mathcal{F})/I^mH^i(X, \mathcal{F}) \to H^i(X_m, \mathcal{F}_m) . $$ {#eq:cohb-formal-map}
Đây là các ánh xạ đổi cơ sở ứng với $A \to A/I^m$, và mỗi ánh xạ riêng lẻ không nhất thiết là đơn ánh hay toàn ánh. Ta chứng minh rằng các sai số biến mất khi qua giới hạn.

::: figure fig:cohb-formal {fig=g14-cohb-formal width=0.8}
Thớ $X_1$ trên một điểm, và các phép làm dày $X_2$ và $X_3$. Số $m$ càng lớn thì $X_m$ càng cho biết nhiều về các phương rời khỏi thớ.
:::

::: example ex:cohb-formal-jump (Các lát cắt biến mất khi qua giới hạn)
Lấy $A = k[t]$, $I = (t)$ và phân thớ $\mathcal{E}$ của @ex:cohb-line-complex. Theo @eq:cohb-universal, phức $k[t] \xrightarrow{t} k[t]$ cho ta
$$ H^0(X_m, \mathcal{E}_m) = t^{m-1}k[t]/(t^m) , \qquad H^1(X_m, \mathcal{E}_m) = k[t]/(t) . $$ {#eq:cohb-formal-jump}
Mỗi phép làm dày có một lát cắt khác $0$. Nhưng ánh xạ thu hẹp từ $X_{m+1}$ lên $X_m$ biến $t^m$ thành $0$. Vậy $\varprojlim H^0(X_m, \mathcal{E}_m) = 0$, và điều này khớp với $H^0(X, \mathcal{E}) = 0$. Với $H^1$, các ánh xạ thu hẹp là ánh xạ đồng nhất của $k$, và giới hạn là $k = H^1(X, \mathcal{E})$.
:::

## Đại số Rees

Đại số chi phối mọi lũy thừa của $I$ cùng một lúc là đại số Rees $A[It] = \bigoplus_{m \geq 0} I^mt^m$. Đại số này là Noether (@prop:acmp-rees-noetherian). Một phần tử $a \in I^j$ cho ta một ánh xạ $a : I^m\mathcal{F} \to I^{m+j}\mathcal{F}$. Vậy $at^j$ tác động lên
$$ M^i = \bigoplus_{m \geq 0} H^i(X, I^m\mathcal{F}) , $$ {#eq:cohb-rees-module}
và $M^i$ là một môđun phân bậc trên $A[It]$.

::: lemma lem:cohb-rees (Tính hữu hạn trên đại số Rees) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên các lược đồ riêng, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $I$ là một iđêan, $X$ là một lược đồ riêng trên $A$ và $\mathcal{F}$ là một bó mạch lạc trên $X$. Khi đó $M^i$ là một $A[It]$-môđun hữu hạn sinh với mỗi $i \geq 0$.
:::

::: proof
Đặt $S = A[It]$ và $X' = X \times_{\operatorname{Spec} A} \operatorname{Spec} S$, và gọi $p : X' \to X$ là phép chiếu. Phép chiếu này là afin với $p_\ast\mathcal{O}_{X'} = \mathcal{O}_X \otimes_A S$. Bó $\mathcal{G} = \bigoplus_m I^m\mathcal{F}$ là một môđun tựa mạch lạc trên đại số này, nên $\mathcal{G} = p_\ast\mathcal{F}'$ với một bó tựa mạch lạc $\mathcal{F}'$ trên $X'$ (@thm:qcoh-affine). Trên một tập mở afin của $X$, môđun của $\mathcal{G}$ được sinh bởi các lát cắt của $\mathcal{F}$ ở bậc $0$, vì $I^m\mathcal{F} = (I^mt^m) \cdot \mathcal{F}$. Vậy $\mathcal{F}'$ là mạch lạc. Cấu xạ $X' \to \operatorname{Spec} S$ là riêng (@prop:vlc-proper-rules). Theo @thm:sfin-proper, $S$-môđun $H^i(X', \mathcal{F}')$ là hữu hạn sinh. Theo @cor:cech-affine-morphism và @thm:shfc-colimit, nó là $H^i(X, \mathcal{G}) = M^i$.
:::

## Định lý

::: theorem thm:cohb-formal-functions (Hàm hình thức) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên các lược đồ riêng, mà thư viện này chưa phát biểu"}
Cho $A$ là một vành Noether, $I$ là một iđêan, $X$ là một lược đồ riêng trên $A$, $\mathcal{F}$ là một bó mạch lạc trên $X$ và $i \geq 0$.

1. Các ánh xạ @eq:cohb-formal-map cho ta một đẳng cấu từ đầy đủ hóa $I$-adic của $H^i(X, \mathcal{F})$ đến giới hạn của các phép làm dày:
$$ \varprojlim_m\, H^i(X, \mathcal{F})/I^mH^i(X, \mathcal{F}) \xrightarrow{\ \sim\ } \varprojlim_m\, H^i(X_m, \mathcal{F}_m) . $$ {#eq:cohb-formal}

2. Có một $c \geq 0$ sao cho với mọi $m \geq 1$ và mọi $j \geq c$, ảnh của $H^i(X_{m+j}, \mathcal{F}_{m+j})$ trong $H^i(X_m, \mathcal{F}_m)$ là ảnh của $H^i(X, \mathcal{F})$. Nói riêng, tháp này thỏa mãn [[mittag-leffler-condition|điều kiện Mittag-Leffler]].
:::

Đây là **định lý về hàm hình thức**. Dàn ý của chứng minh có bốn bước.

1. Một dãy khớp so sánh $H^i(X, \mathcal{F})$ và $H^i(X_m, \mathcal{F}_m)$. Nó có hai số hạng sai số, một bộ lọc $N_m$ và một hạt nhân $Q_m$.
2. Bộ lọc $N_m$ cho ta tôpô $I$-adic, nhờ tính hữu hạn trên đại số Rees.
3. Các ánh xạ $Q_{m+c} \to Q_m$ bằng $0$ với một $c$ cố định, nhờ cùng tính hữu hạn đó.
4. Giới hạn của các dãy khớp cho ta định lý.

::: proof
*Bước 1.* Đặt $H = H^i(X, \mathcal{F})$. Bó $\mathcal{F}_m$ là một bó trên lược đồ con đóng $X_m$, nên $H^i(X, \mathcal{F}_m) = H^i(X_m, \mathcal{F}_m)$. Các dãy $0 \to I^m\mathcal{F} \to \mathcal{F} \to \mathcal{F}_m \to 0$ cho ta các dãy khớp
$$ 0 \to H/N_m \to H^i(X_m, \mathcal{F}_m) \to Q_m \to 0 , $$ {#eq:cohb-formal-errors}
trong đó $N_m$ là ảnh của $H^i(X, I^m\mathcal{F}) \to H$ và $Q_m$ là hạt nhân của $H^{i+1}(X, I^m\mathcal{F}) \to H^{i+1}(X, \mathcal{F})$. Các dãy này tương thích với nhau khi $m$ thay đổi.

*Bước 2.* Ta có $N_0 = H$ và $I^jN_m \subseteq N_{m+j}$. Vậy $(N_m)$ là một bộ lọc theo $I$ của $H$, và $I^mH \subseteq N_m$. Môđun $\bigoplus_m N_m$ trên $A[It]$ là một thương của $M^i$. Theo @lem:cohb-rees, nó là hữu hạn sinh, và theo @lem:acmp-stable-finite, bộ lọc này là ổn định. Theo @prop:acmp-same-topology, có một $c$ sao cho $N_{m+c} \subseteq I^mH$ với mọi $m$. Do đó $\varprojlim H/I^mH \to \varprojlim H/N_m$ là một đẳng cấu (@lem:acmp-compare).

*Bước 3.* Tổng $\bigoplus_m Q_m$ là một môđun con của $M^{i+1}$ trên $A[It]$: nếu $\xi$ trở thành $0$ trong $H^{i+1}(X, \mathcal{F})$ thì $a\xi$ cũng vậy. Vì $A[It]$ là Noether nên môđun con này là hữu hạn sinh. Chọn $c$ lớn hơn hoặc bằng các bậc của một số hữu hạn phần tử sinh thuần nhất. Khi đó $Q_{m+c} = (I^mt^m) \cdot Q_c$ với mọi $m \geq 0$. Cho $\xi \in Q_c$ và $a \in I^m$. Ảnh của $at^m \cdot \xi \in Q_{m+c}$ trong $Q_m$ đến từ ánh xạ
$$ I^c\mathcal{F} \subseteq \mathcal{F} \xrightarrow{\ a\ } I^m\mathcal{F} . $$ {#eq:cohb-formal-factor}
Ảnh này bằng $0$, vì $\xi$ đã trở thành $0$ trong $H^{i+1}(X, \mathcal{F})$. Vậy $Q_{m+c} \to Q_m$ bằng $0$ với mọi $m$.

*Bước 4.* Theo Bước 3, một phần tử của $\varprojlim Q_m$ chỉ có các thành phần bằng $0$. Giới hạn của các đơn ánh trong @eq:cohb-formal-errors là đơn ánh. Một phần tử của $\varprojlim H^i(X_m, \mathcal{F}_m)$ có ảnh bằng $0$ trong mỗi $Q_m$, nên nó nằm trong $\varprojlim H/N_m$. Kết hợp với Bước 2, ta được phần 1. Với phần 2, cho $j \geq c$. Theo Bước 3, ảnh của $H^i(X_{m+j}, \mathcal{F}_{m+j})$ trong $H^i(X_m, \mathcal{F}_m)$ có ảnh bằng $0$ trong $Q_m$. Vậy nó nằm trong ảnh của $H$. Bao hàm thức còn lại đúng vì $H \to H^i(X_m, \mathcal{F}_m)$ phân tích qua $H^i(X_{m+j}, \mathcal{F}_{m+j})$.
:::

::: corollary cor:cohb-formal-local (Tại một điểm của cơ sở) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao qua các cấu xạ riêng, mà thư viện này chưa phát biểu"}
Cho $Y$ là một lược đồ Noether địa phương, $f : X \to Y$ là một cấu xạ riêng, $\mathcal{F}$ là một bó mạch lạc trên $X$ và $y \in Y$ là một điểm với iđêan tối đại $\mathfrak{m}_y \subset \mathcal{O}_{Y,y}$. Đặt $X_m = X \times_Y \operatorname{Spec} \mathcal{O}_{Y,y}/\mathfrak{m}_y^m$, và gọi $\mathcal{F}_m$ là kéo lùi của $\mathcal{F}$ lên $X_m$. Khi đó, với đầy đủ hóa $\mathfrak{m}_y$-adic của thớ của bó tại $y$, ta có
$$ (R^if_\ast\mathcal{F})_y^\wedge \cong \varprojlim_m\, H^i(X_m, \mathcal{F}_m) \qquad \text{với mọi } i \geq 0 . $$ {#eq:cohb-formal-local}
:::

::: proof
Cấu xạ $\operatorname{Spec} \mathcal{O}_{Y,y} \to Y$ là phẳng. Theo @thm:cech-flat-base-change, thớ $(R^if_\ast\mathcal{F})_y$ của bó tại $y$ là $H^i$ của kéo lùi của $\mathcal{F}$ lên $X \times_Y \operatorname{Spec} \mathcal{O}_{Y,y}$. Ta áp dụng định lý cho lược đồ này với $A = \mathcal{O}_{Y,y}$ và $I = \mathfrak{m}_y$.
:::

Ở đây không cần $\mathcal{F}$ là phẳng. Việc đầy đủ hóa làm mất rất ít: một môđun hữu hạn sinh trên một vành địa phương Noether nhúng được vào đầy đủ hóa của nó (@cor:acmp-embeds). Vậy $R^if_\ast\mathcal{F}$ bằng $0$ ở gần $y$ ngay khi giới hạn bằng $0$.

::: example ex:cohb-blow-up (Phép nổ của một điểm trong mặt phẳng)
Cho $b : X \to \mathbb{A}^2_k$ là phép nổ tại gốc tọa độ, với iđêan $\mathfrak{m} = (x, y)$ và đường cong ngoại lệ $E \cong \mathbb{P}^1$. Cấu xạ này không phẳng. Ta tính $R^1b_\ast\mathcal{O}_X$ từ các phép làm dày.

Iđêan $\mathfrak{m}\mathcal{O}_X$ là phân thớ đường $\mathcal{O}(1)$ của $X = \operatorname{Proj} \bigoplus_m \mathfrak{m}^m$ (@prop:prj-blow-up-pieces): trên $D_+(ft)$, iđêan này là tự do với phần tử sinh $f$, và $\mathcal{O}(1)$ là tự do với phần tử sinh $ft$. Trên một phần giao, $f/g = ft/gt$, nên $f \mapsto ft$ dán lại thành một đẳng cấu. Vậy $\mathfrak{m}^m\mathcal{O}_X/\mathfrak{m}^{m+1}\mathcal{O}_X$ là $\mathcal{O}_E(m)$, và có các dãy khớp
$$ 0 \to \mathcal{O}_E(m) \to \mathcal{O}_{X_{m+1}} \to \mathcal{O}_{X_m} \to 0 \qquad (m \geq 1) $$ {#eq:cohb-blow-up}
với $X_1 = E$. Vì $H^1(\mathbb{P}^1, \mathcal{O}(m)) = 0$ với $m \geq 0$ nên mọi $H^1(X_m, \mathcal{O})$ bằng $0$. Theo @cor:cohb-formal-local, thớ của bó $R^1b_\ast\mathcal{O}_X$ tại gốc tọa độ bằng $0$. Bên ngoài gốc tọa độ, $b$ là một đẳng cấu, nên $R^1b_\ast\mathcal{O}_X = 0$.

Ánh xạ tự nhiên $k[x, y]/\mathfrak{m}^m \to H^0(X_m, \mathcal{O})$ là một đẳng cấu. Với $m = 1$, cả hai vế đều là $k$. Ở bước từ $m$ sang $m + 1$, ta so sánh $0 \to \mathfrak{m}^m/\mathfrak{m}^{m+1} \to k[x, y]/\mathfrak{m}^{m+1} \to k[x, y]/\mathfrak{m}^m \to 0$ với các lát cắt của @eq:cohb-blow-up, và dãy các lát cắt này cũng khớp ở bên phải. Ở bên trái, ánh xạ là đẳng cấu từ các dạng bậc $m$ theo $x, y$ đến $H^0(\mathbb{P}^1, \mathcal{O}(m))$. Vậy ánh xạ ở giữa là một đẳng cấu (@thm:chcx-five). Các hàm ở gần $E$ chính là các hàm ở gần gốc tọa độ.
:::

::: check chk:cohb-formal-functions

1. Định lý nói gì với $X = \operatorname{Spec} A$ và $i = 0$?
2. Chứng minh dùng giả thiết $X$ là riêng trên $A$ ở chỗ nào?
3. Thay $\mathbb{A}^2$ bằng $\mathbb{A}^3$ trong @ex:cohb-blow-up. Những phân thớ nào xuất hiện trên $E \cong \mathbb{P}^2$, và các nhóm $H^i(X_m, \mathcal{O})$ với $i > 0$ là gì?
:::
