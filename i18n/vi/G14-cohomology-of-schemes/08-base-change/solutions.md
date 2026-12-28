---
title: "Lời giải"
source: content/G14-cohomology-of-schemes/08-base-change/solutions.md
source_hash: "1712f2d3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cohb-opening

1. Vì $H^1(\mathbb{P}^1_k, \mathcal{O}(-1)) = 0$ nên mỗi mở rộng như vậy đều chẻ ra. Phân thớ luôn là $\mathcal{O}(-1) \oplus \mathcal{O}$, và không có gì nhảy.
2. Với $c \neq 0$, phân thớ là $\mathcal{O} \oplus \mathcal{O}$, và với $c = 0$, nó là $\mathcal{O}(-1) \oplus \mathcal{O}(1)$. Trong cả hai trường hợp, $h^0 = 2$ và $h^1 = 0$. Vậy phân thớ thay đổi, mặc dù các số này không thay đổi.
3. Chỉ với $P = Q$. Một lát cắt khác không khi $P \neq Q$ là một hàm có đúng một cực điểm đơn, như trên.
:::

::: answer chk:cohb-complex

1. Với $m \geq 0$, đó là $A^{m+1}$ ở bậc $0$; với $m \leq -2$, đó là $A^{-m-1}$ ở bậc $1$; và với $m = -1$, đó là $0$. Tất cả những điều này suy ra từ @thm:cpsp-cohomology.
2. Trong cách xây dựng, các môđun con của các môđun hữu hạn sinh, chẳng hạn các hạt nhân, lại phải là hữu hạn sinh. Và ở cuối, một môđun phẳng hữu hạn sinh trên một vành Noether là xạ ảnh.
3. Phức này là $B \xrightarrow{t} B$. Vậy $H^0 = tB$ và $H^1 = B/tB$. Cả hai có số chiều $1$ trên $k$.
:::

::: answer chk:cohb-semicontinuity

1. Với các đường cong, $\chi = h^0 - h^1$ là hằng. Vậy $h^1(y_0) - h^1(y) = h^0(y_0) - h^0(y) = 2$.
2. Một môđun hữu hạn sinh có các thớ thặng dư với số chiều hằng là tự do địa phương nếu cơ sở là rút gọn (@thm:qcoh-constant-rank). Khi thiếu giả thiết này, $k[t]/(t)$ trên $k[t]/(t^2)$ là một phản ví dụ.
3. Ở đây $\chi(y) = -h^1(y)$, và $\chi$ là hằng địa phương. Vậy $h^1$ là hằng địa phương, và @thm:cohb-grauert áp dụng được.
:::

::: answer chk:cohb-base-change

1. Ánh xạ $\varphi^2(y)$ là toàn ánh, vì đích của nó bằng $0$. Vậy $R^2f_\ast\mathcal{F}$ giao hoán với phép đổi cơ sở, và nó bằng $0$, vì các thớ thặng dư của nó bằng $0$. Nó là tự do địa phương, do đó $\varphi^1(y)$ là toàn ánh với mọi $y$, và $R^1f_\ast\mathcal{F}$ cũng giao hoán với phép đổi cơ sở. Các bậc cao hơn không nhất thiết triệt tiêu, và khi đó ta không biết gì về chúng.
2. Ánh xạ $\varphi^0(O)$ là $0 \to k$, và nó không là toàn ánh. Ánh xạ $\varphi^1(O)$ là một đẳng cấu $k \to k$.
3. Ánh xạ $d^0$ là $(t, t^2) : k[t]^2 \to k[t]$, và $H^0(K^\bullet)$ là tự do với cơ sở $(-t, 1)$. Với $c \neq 0$, trên thớ ta có hạt nhân của $(c, c^2)$, được sinh bởi $(-c, 1)$. Vậy $\varphi^0(c)$ là một đẳng cấu. Với $c = 0$, hạt nhân là $k^2$, và ảnh của $\varphi^0(0)$ được sinh bởi $(0, 1)$. Vậy $\varphi^0(0)$ không là toàn ánh.
:::

::: answer chk:cohb-seesaw

1. Theo @cor:cohb-projective-bundle-picard, với $T$ khác rỗng và liên thông, $\mathcal{L} = p^\ast\mathcal{M} \otimes \mathcal{O}(d)$. Các thớ của $\mathcal{L}$ là $\mathcal{O}(d)$. Vậy $T_1 = T$ với $d = 0$ và $T_1 = \varnothing$ trong các trường hợp khác.
2. Chứng minh dùng giả thiết này cho tích của hai lát cắt khác không, và tích đó khác không trên một lược đồ nguyên. Cho $X$ là hai đường thẳng $L_1, L_2$ gặp nhau tại một điểm, và cho $\mathcal{L}$ có bậc $1$ trên $L_1$ và bậc $-1$ trên $L_2$. Một lát cắt bằng $0$ trên $L_2$, nên trên $L_1$ nó là một lát cắt của $\mathcal{O}(1)$ triệt tiêu tại điểm chung. Vậy $h^0(\mathcal{L}) = 1$. Tương tự, $h^0(\mathcal{L}^\vee) = 1$. Nhưng $\mathcal{L}$ không tầm thường, và tích của hai lát cắt bằng $0$.
3. Nếu $Y$ là một hợp rời $Y_1 \sqcup Y_2$ thì một phân thớ đường trên $\mathbb{P}(\mathcal{E})$ có thể có hai bậc khác nhau $d_1$ và $d_2$ trên các thớ nằm trên hai phần đó.
:::

::: answer chk:cohb-deformations

1. Ta có $h^1(X, \mathcal{O}_X) = \binom{3}{2} = 3$ theo @prop:cpsp-hypersurface. Mỗi phân thớ đường trên $X$ có một không gian các biến dạng cấp một có số chiều $3$.
2. Bó $\mathcal{N}_{Z/X}$ là $\mathcal{H}om(\mathcal{I}/\mathcal{I}^2, \mathcal{O}_Z)$. Tại mỗi điểm, nó là đối ngẫu của $\mathfrak{m}/\mathfrak{m}^2$, một không gian có số chiều $2$. Vậy $h^0 = 2n$: mỗi điểm chuyển động theo hai phương.
3. Cả hai bằng $0$ theo @thm:cech-affine, vì $\mathcal{T}_X$ là tựa mạch lạc. Điều này khớp với @lem:cohb-affine-deformation.
:::

::: answer chk:cohb-formal-functions

1. Ở đây $\mathcal{F}$ là bó của một môđun hữu hạn sinh $M$, và $H^0(X_m, \mathcal{F}_m) = M/I^mM$. Vậy theo định nghĩa, cả hai vế là đầy đủ hóa của $M$.
2. Trong @lem:cohb-rees, ở đó @thm:sfin-proper cho ta các môđun hữu hạn sinh trên đại số Rees. Mọi điều khác suy ra từ đây.
3. Các phân thớ là $\mathcal{O}_E(m)$ với $m \geq 0$ trên $\mathbb{P}^2$. Chúng có $H^1 = H^2 = 0$. Vậy $H^i(X_m, \mathcal{O}) = 0$ với mọi $i > 0$, và $R^ib_\ast\mathcal{O}_X = 0$ với $i > 0$.
:::

::: answer chk:cohb-connectedness

1. Chỉ $X_0$ là liên thông, và nó liên thông hình học, vì hai đường thẳng và điểm chung của chúng được định nghĩa trên $k$. Điều này không phải là một mâu thuẫn, vì $f_\ast\mathcal{O}_X$ có hạng $2$ và không phải là $\mathcal{O}_Y$.
2. Đó là $f = f \circ \operatorname{id}$ với $Y' = X$. Thật vậy, $\operatorname{Spec}_Y f_\ast\mathcal{O}_X = X$, vì $f$ là afin.
3. Ta có thể lấy $Y' = \mathbb{A}^1_k$, với phép nhúng $j$ và $g = \operatorname{id}$. Lược đồ $Y'$ không duy nhất. Một cách chọn khác là $Y' = \mathbb{A}^1_k \sqcup \operatorname{Spec} k$, với một thành phần thứ hai trên một điểm $k$-hữu tỉ bất kỳ của $\mathbb{A}^1_k$.
:::

## Bài tập

::: solution exr:cohb-sum
Tổng của các phức cho $\mathcal{O}(a)$ và $\mathcal{O}(b)$ là một phức như yêu cầu. Vậy $K^0 = A^r$ với $r = \max(a + 1, 0) + \max(b + 1, 0)$ và $K^1 = A^s$ với $s = \max(-a - 1, 0) + \max(-b - 1, 0)$. Ma trận $d^0$ bằng $0$. Theo @thm:cpsp-cohomology, đối đồng điều là đúng sau mọi phép đổi cơ sở. Cho $A \neq 0$. Cả hai số hạng khác không khi và chỉ khi một trong hai số $a, b$ là $\geq 0$ và số kia là $\leq -2$.
:::

::: solution exr:cohb-constant
Cấu xạ $Y \to \operatorname{Spec} k$ là phẳng. Theo @thm:cech-flat-base-change, $R^if_\ast\mathcal{F} \cong H^i(X_0, \mathcal{F}_0) \otimes_k \mathcal{O}_Y$. Đây là một bó tự do hạng $\dim_k H^i(X_0, \mathcal{F}_0)$. Cũng định lý đó với $\operatorname{Spec}\kappa(y) \to \operatorname{Spec} k$ cho ta $h^i(y) = \dim_k H^i(X_0, \mathcal{F}_0)$ với mọi $y$.
:::

::: solution exr:cohb-plane-normal
Cho $C = V_+(F)$ với $F$ có bậc $d \geq 1$. Bó iđêan là $\mathcal{I} = F \cdot \mathcal{O}(-d) \cong \mathcal{O}(-d)$, nên $\mathcal{I}/\mathcal{I}^2 = \mathcal{I}|_C \cong \mathcal{O}_C(-d)$ và $\mathcal{N}_{C/\mathbb{P}^2} \cong \mathcal{O}_C(d)$. Dãy $0 \to \mathcal{O} \xrightarrow{F} \mathcal{O}(d) \to \mathcal{O}_C(d) \to 0$ và $H^1(\mathbb{P}^2_k, \mathcal{O}) = 0$ cho ta
$$ h^0(\mathcal{N}_{C/\mathbb{P}^2}) = \binom{d+2}{2} - 1 . $$
Các dạng bậc $d$ có $\binom{d+2}{2}$ hệ số, và $F$ và $cF$ cho cùng một đường cong với $c \in k^\times$. Vậy các đường cong này có $\binom{d+2}{2} - 1$ tham số, cùng một số như trên. Với $d = 1, 2, 3$, số đó là $2, 5, 9$.
:::

::: solution exr:cohb-projective-rigid
Đối ngẫu của dãy Euler (@thm:smo-euler) là
$$ 0 \to \mathcal{O} \to \mathcal{O}(1)^{n+1} \to \mathcal{T}_{\mathbb{P}^n} \to 0 . $$
Các nhóm $H^i(\mathcal{O})$ và $H^i(\mathcal{O}(1))$ bằng $0$ với $i > 0$, theo @thm:cpsp-cohomology. Vậy $h^i(\mathcal{T}_{\mathbb{P}^n}) = 0$ với $i > 0$, và $h^0(\mathcal{T}_{\mathbb{P}^n}) = (n + 1)^2 - 1$. Theo @thm:cohb-kodaira-spencer, mỗi biến dạng cấp một của $\mathbb{P}^n$ là tầm thường. Số $(n + 1)^2 - 1$ là số chiều của nhóm các ma trận khả nghịch cỡ $n + 1$ modulo các ma trận vô hướng.
:::

::: solution exr:cohb-stein-finite
Gọi $f$ là hợp thành của hai cấu xạ và $\pi : \mathbb{P}^r_Z \to Z$. Cấu xạ $f$ là riêng, vì là hợp thành của các cấu xạ riêng. Vì $\pi_\ast\mathcal{O} = \mathcal{O}_Z$ (@thm:cpsp-projective-bundle) nên ta có $f_\ast\mathcal{O} = g_\ast\mathcal{O}_Z$. Cấu xạ $g$ là afin, nên $\operatorname{Spec}_Y g_\ast\mathcal{O}_Z = Z$ (@thm:qcoh-relative-spec). Do đó $Y' = Z$, và sự phân tích là $f = g \circ \pi$.
:::

::: solution exr:cohb-double-covers

1. Các hàm không có cực điểm bên ngoài $\infty$ là $k[t] \oplus k[t]w$. Các phần tử $t^i$ và $t^jw$ có cực điểm cấp $2i$ và $2j + 5$ tại $\infty$. Mọi số này đều khác nhau, nên cấp của một tổng là cấp lớn nhất xuất hiện trong đó. Cơ sở là $1$ với $m = 0, 1$. Đó là $1, t$ với $m = 2, 3$. Với $m = 4$, đó là $1, t, t^2$, và với $m = 5$, đó là $1, t, t^2, w$.
2. Với $Q = \infty$, đây là trường hợp $m = 2$. Cho $Q = (a, b)$ là một điểm khác, và cho $s$ là một lát cắt của $\mathcal{O}_C(Q + \infty)$. Hàm $t - a$ có các không điểm $(a, b)$ và $(a, -b)$, và có một không điểm kép tại $Q$ nếu $b = 0$. Vậy $(t - a)s$ không có cực điểm bên ngoài $\infty$ và có một cực điểm cấp không quá $3$ tại $\infty$. Theo phần 1, nó là $\alpha + \beta t$. Nó triệt tiêu tại $(a, -b)$: với $b \neq 0$, hàm $s$ không có cực điểm ở đó, và với $b = 0$, cực điểm của $s$ tại $Q$ có cấp không quá một. Vậy $\alpha + \beta a = 0$, và $s = \beta$ là hằng. Các hằng số là các lát cắt. Do đó $h^0 = 1$.
3. Bó này là $\mathcal{O}(\Delta + \{\infty\} \times C)$ trên $C \times C$, với phép chiếu lên nhân tử thứ hai. Đó là một phân thớ đường, và phép chiếu là phẳng. Ta có $\chi(\mathcal{O}_C) = 1 - 2$ theo @ex:cech-double-cover. Mỗi điểm cộng thêm $1$ vào $\chi$, nên $\chi(\mathcal{O}_C(Q + \infty)) = 1$ với mọi $Q$, như @thm:cohb-semicontinuity nói. Vậy $h^1 = h^0 - 1$ bằng $1$ với $Q = \infty$ và bằng $0$ với mọi điểm đóng khác.
:::

::: solution exr:cohb-not-flat
Bên ngoài gốc tọa độ, $b$ là một đẳng cấu. Vậy thớ là một điểm với trường thặng dư $\kappa(y)$, và $h^0(y) = 1$, $h^1(y) = 0$ với mọi $m$. Thớ trên gốc tọa độ là $E \cong \mathbb{P}^1$ với phân thớ $\mathcal{O}(m)$, vì $E = \operatorname{Proj} \bigoplus_n \mathfrak{m}^n/\mathfrak{m}^{n+1}$ với $\mathfrak{m} = (x, y)$. Vậy tại gốc tọa độ
$$ h^0 = \max(m + 1, 0) , \qquad h^1 = \max(-m - 1, 0) . $$
Với $m \geq 0$, hàm $h^0$ là nửa liên tục trên. Với $m < 0$, nó bằng $0$ tại gốc tọa độ và bằng $1$ tại mọi điểm khác. Tập $\{h^0 \geq 1\}$ là $\mathbb{A}^2_k \setminus \{0\}$, và tập này không đóng. Vậy $h^0$ không nửa liên tục với $m < 0$. Các phân thớ đường này không phẳng trên $\mathbb{A}^2_k$, vì $\chi(y)$ không là hằng địa phương với $m \neq 0$. Với $m = 0$, các giá trị của $\chi$ bằng nhau, nhưng nếu $\mathcal{O}_X$ là phẳng thì mọi $\mathcal{O}(m)$ đều phẳng.
:::

::: solution exr:cohb-plane-family
*Tính phẳng.* Cho $p$ là một điểm của $X$ trên iđêan nguyên tố $\mathfrak{q}$ của $A$, gọi $P$ là vành địa phương của $\mathbb{P}^2_A$ tại $p$, và gọi $g \in P$ là phương trình địa phương của $X$. Vành $P$ là phẳng trên $A_{\mathfrak{q}}$. Các hệ số của $F$ sinh ra $A$, nên không phải mọi hệ số đều bằng $0$ trong $\kappa(\mathfrak{q})$. Do đó $g$ khác $0$ trong vành địa phương $P/\mathfrak{q}P$ của $\mathbb{P}^2_{\kappa(\mathfrak{q})}$, và vành này là một miền nguyên. Theo @lem:flm-slicing, phép nhân với $g$ là đơn ánh trên $P$, và $P/gP$ là phẳng trên $A_{\mathfrak{q}}$.

*Đối đồng điều.* Vậy có một dãy khớp $0 \to \mathcal{O}(-d) \xrightarrow{F} \mathcal{O} \to \mathcal{O}_X \to 0$ trên $\mathbb{P}^2_A$. Vì $\mathcal{O}_X$ là phẳng trên $A$ nên dãy này vẫn khớp sau mọi phép đổi cơ sở $A \to B$. Trên $\mathbb{P}^2_B$, ta có $H^1(\mathcal{O}) = H^2(\mathcal{O}) = 0$. Vậy cấu xạ nối là một đẳng cấu
$$ H^1(X_B, \mathcal{O}_{X_B}) \to H^2(\mathbb{P}^2_B, \mathcal{O}(-d)) . $$
Vế phải là một $B$-môđun tự do với cơ sở $x^{-a}y^{-b}z^{-c}$, trong đó $a, b, c \geq 1$ và $a + b + c = d$. Có $\binom{d-1}{2}$ đơn thức như vậy. Các cấu xạ nối tương thích với phép đổi cơ sở, và cơ sở này cũng vậy. Do đó $H^1(X, \mathcal{O}_X) \otimes_A B \to H^1(X_B, \mathcal{O}_{X_B})$ là một đẳng cấu. Các lớp ứng với các đơn thức này là một cơ sở của $H^1(X, \mathcal{O}_X)$. Với $d \leq 2$, môđun này bằng $0$.
:::

::: solution exr:cohb-projective-fibres
Câu hỏi là địa phương trên $Y$, nên cho $\mathcal{E}$ là tự do. Khi đó $\mathbb{P}(\mathcal{E}) = \mathbb{P}^{r-1}_Y$, và $\mathcal{O}(m)$ là phẳng trên $Y$. Cho $y \in Y$ và $m \geq 0$. Khi đó $H^1(\mathbb{P}^{r-1}_{\kappa(y)}, \mathcal{O}(m)) = 0$. Theo @cor:cohb-vanishing với $i = 0$, bó $\pi_\ast\mathcal{O}(m)$ là tự do địa phương, và nó giao hoán với phép đổi cơ sở. Vậy thớ thặng dư của nó tại $y$ là không gian các dạng bậc $m$ trên $\kappa(y)$ theo $r$ biến. Ánh xạ $\operatorname{Sym}^m\mathcal{E} \to \pi_\ast\mathcal{O}(m)$ là một đẳng cấu trên mỗi thớ thặng dư. Theo @prop:qcoh-nakayama, nó là toàn ánh. Một toàn ánh giữa hai bó tự do địa phương có cùng hạng hữu hạn là một đẳng cấu.
:::

::: solution exr:cohb-curve-line
*Các phân thớ đường.* Ta có $C \times_k \mathbb{P}^1_k = \mathbb{P}(\mathcal{O}_C^2)$ với $\mathcal{O}(1) = q^\ast\mathcal{O}(1)$. Đường cong $C$ là Noether, liên thông và khác rỗng. Vậy khẳng định thứ nhất là @cor:cohb-projective-bundle-picard. Theo công thức Künneth (@thm:cech-kunneth)
$$ h^0(p^\ast\mathcal{M} \otimes q^\ast\mathcal{O}(m)) = h^0(C, \mathcal{M}) \cdot \max(m + 1, 0) . $$

*Đường chéo.* Trên $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ với các tọa độ $(x_0 : x_1)$ và $(y_0 : y_1)$, đường chéo có phương trình $x_0y_1 - x_1y_0 = 0$. Đây là một lát cắt của $p^\ast\mathcal{O}(1) \otimes q^\ast\mathcal{O}(1)$. Vậy $\mathcal{O}(\Delta)$ ứng với $\mathcal{M} = \mathcal{O}(1)$ và $m = 1$.

*Đồ thị.* Đồ thị $\Gamma_\varphi$ là nghịch ảnh của đường chéo qua $\varphi \times \operatorname{id}$. Kéo lùi của phương trình trên là một phương trình địa phương của $\Gamma_\varphi$. Nó không phải là ước của không: ở gần mỗi điểm, nó là $1 \cdot y - a$ hoặc $1 - ay$ với một hàm $a$ trên $C$ và một tọa độ $y$ của $\mathbb{P}^1$, tức là một phần tử khác không của một miền nguyên. Vậy $\mathcal{O}(\Gamma_\varphi) = (\varphi \times \operatorname{id})^\ast\mathcal{O}(\Delta)$, với $\mathcal{M} = \varphi^\ast\mathcal{O}(1)$ và $m = 1$.
:::

::: solution exr:cohb-conic
*Bó pháp.* Phép nhân với $l$ và $q$ cho ta một toàn ánh $\mathcal{O}_C(-1) \oplus \mathcal{O}_C(-2) \to \mathcal{I}/\mathcal{I}^2$. Ta chỉ ra rằng nó là đơn ánh trong vành địa phương $B$ của $\mathbb{P}^3_k$ tại mỗi điểm của $C$. Ta cũng viết $l$ và $q$ cho các phương trình địa phương. Trong $B$, phần tử $l$ không phải là ước của không, và $q$ không phải là ước của không modulo $l$, vì $B/(l)$ là một miền nguyên và $q \neq 0$ trong đó. Giả sử $al + bq \in (l, q)^2$, và viết $al + bq = \alpha l^2 + \beta lq + \gamma q^2$. Khi đó $(b - \gamma q)q$ là một bội của $l$. Vậy $b - \gamma q = el$ với một $e$ nào đó, và $b \in (l, q)$. Ta thay điều này vào và chia cho $l$. Điều này cho ta $a = \alpha l + \beta q - eq \in (l, q)$. Vậy ánh xạ là một đẳng cấu, và đối ngẫu là $\mathcal{N}_{C/\mathbb{P}^3} \cong \mathcal{O}_C(1) \oplus \mathcal{O}_C(2)$.

*Số chiều.* Theo @thm:cpsp-intersection, $H^0(C, \mathcal{O}_C(m))$ là phần bậc $m$ của $k[x_0, \dots, x_3]/(l, q)$. Đây là một vành đa thức ba biến modulo một dạng bậc hai. Các số chiều là $3$ với $m = 1$ và $6 - 1 = 5$ với $m = 2$. Vậy $h^0 = 8$.

*Các tham số.* Một mặt phẳng trong $\mathbb{P}^3$ có $3$ tham số, và một đường conic trong một mặt phẳng cho trước có $5$ tham số. Tổng là $8$. Hạng tử $H^0(\mathcal{O}_C(1))$ làm mặt phẳng chuyển động, và $H^0(\mathcal{O}_C(2))$ làm đường conic chuyển động trong mặt phẳng.
:::

::: solution exr:cohb-quartic-surface
Đặt $P = \mathbb{P}^3_k$. Như trong @exr:cohb-plane-normal, $\mathcal{N}_{X/P} = \mathcal{O}_X(4)$. Dãy $0 \to \mathcal{O}_P \to \mathcal{O}_P(4) \to \mathcal{O}_X(4) \to 0$ cho ta $h^0 = \binom{7}{3} - 1 = 34$.

*Thu hẹp của $\mathcal{T}_P$.* Đối ngẫu của dãy Euler vẫn khớp trên $X$, vì các số hạng của nó là tự do địa phương:
$$ 0 \to \mathcal{O}_X \to \mathcal{O}_X(1)^4 \to \mathcal{T}_P|_X \to 0 . $$
Từ $0 \to \mathcal{O}_P(m - 4) \to \mathcal{O}_P(m) \to \mathcal{O}_X(m) \to 0$, ta được các số sau.

| bó | $h^0$ | $h^1$ | $h^2$ |
| --- | --- | --- | --- |
| $\mathcal{O}_X$ | $1$ | $0$ | $1$ |
| $\mathcal{O}_X(1)$ | $4$ | $0$ | $0$ |
| $\mathcal{T}_P\vert_X$ | $15$ | $1$ | $0$ |

*Ảnh.* Hạt nhân của $H^0(\mathcal{N}_{X/P}) \to H^1(X, \mathcal{T}_X)$ là ảnh của $H^0(\mathcal{T}_P|_X)$, có số chiều $15 - h^0(\mathcal{T}_X)$. Vậy ảnh có số chiều $34 - 15 + h^0(\mathcal{T}_X) = 19 + h^0(\mathcal{T}_X)$. Đối hạt nhân nằm trong $H^1(\mathcal{T}_P|_X)$, nên số chiều của nó không quá $1$.

*Ý nghĩa.* Một lát cắt của $\mathcal{N}_{X/P}$ là một họ trên $k[\varepsilon]$ gồm các mặt trong $P$, theo @prop:cohb-hilbert-tangent. Ánh xạ này quên phép nhúng và chỉ giữ lại họ đó như một biến dạng của $X$. Hạt nhân đến từ các trường vectơ trên $P$, và chúng làm $X$ chuyển động mà không thay đổi lớp đẳng cấu của nó: ánh xạ $H^0(\mathcal{T}_P) \to H^0(\mathcal{T}_P|_X)$ là đơn ánh, vì $H^0(\mathcal{T}_P(-4)) = 0$, và cả hai vế có số chiều $15$. Đối hạt nhân đo các biến dạng cấp một của $X$ không đến từ các mặt trong $P$, và chúng tạo thành nhiều nhất một phương nữa.
:::

::: solution exr:cohb-torsion
Cho $P = (x_P, y_P) \neq O$ và $n \geq 1$. Hàm $x - x_P$ có ước $P + (-P) - 2O$. Cho $f$ là một lát cắt của $\mathcal{O}_E(nP - nO)$. Vậy $f$ có một cực điểm cấp không quá $n$ tại $P$, một không điểm cấp ít nhất $n$ tại $O$, và không có cực điểm nào khác. Khi đó $h = f \cdot (x - x_P)^n$ có một cực điểm cấp không quá $n$ tại $O$, không có cực điểm nào khác, và có một không điểm cấp ít nhất $n$ tại $-P$. Điều này cũng đúng với $P = -P$, vì khi đó $x - x_P$ có một không điểm kép tại $P$. Ngược lại, mỗi $h$ như vậy cho ta một lát cắt $h/(x - x_P)^n$.

Không gian $H^0(E, \mathcal{O}_E(nO))$ có cơ sở gồm các $x^i$ với $2i \leq n$ và các $x^iy$ với $2i + 3 \leq n$. Chương trình khai triển các hàm này thành chuỗi lũy thừa tại $-P$. Tất cả $n$ hệ số đầu tiên phải bằng $0$. Vậy $h^0$ là số phần tử của cơ sở trừ đi hạng của một ma trận trên $\mathbb{F}_p$.

```go file=examples/G14/basechange/cubic.go region=torsion
// Sections returns h^0 of O(nP - nO) for n > 0. For P != O these are the functions in H^0(O(nO)) that vanish to order n
// at -P, and H^0(O(nO)) has the basis x^i with 2i <= n and x^i y with 2i + 3 <= n.
func (e Cubic) Sections(n int, q Point) int {
    if q.Infinity {
        return 1
    }
    x, y := e.expand(n, Point{X: q.X, Y: mod(e.P, -q.Y)})
    var rows [][]int
    power := make([]int, n) // the expansion of x^i
    power[0] = 1
    for i := 0; 2*i <= n; i++ {
        rows = append(rows, power)
        if 2*i+3 <= n {
            rows = append(rows, multiply(e.P, power, y))
        }
        power = multiply(e.P, power, x)
    }
    return len(rows) - cech.Rank(e.P, rows)
}
```

Đường cong này có $8$ điểm trên $\mathbb{F}_7$: điểm $O$, các điểm $(0, 0)$, $(1, 0)$, $(6, 0)$, và bốn điểm với $x = 4, 5$. Chương trình tìm được số điểm $P$ có $h^0(\mathcal{O}_E(nP - nO)) = 1$ như sau. Với mọi điểm khác, $h^0 = 0$.

| $n$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- |
| số điểm | $1$ | $4$ | $1$ | $8$ |

Phân thớ $\mathcal{O}_E(nP - nO)$ có bậc $0$. Vậy nó có một lát cắt khác không khi và chỉ khi nó tầm thường, và điều này có nghĩa là $nP = O$ trong nhóm. Nhóm $E(\mathbb{F}_7)$ có $8$ phần tử, bốn trong số đó có $2P = O$, và mọi phần tử đều có $4P = O$. Vậy nhóm này là $\mathbb{Z}/2 \times \mathbb{Z}/4$. Phép kiểm thử của chương trình tính $nP$ bằng các công thức của phép cộng và được cùng một câu trả lời cho đường cong này và ba đường cong khác.
:::

::: solution exr:cohb-complex-flat

1. Với $B = \kappa(y)$, tổng đan dấu $\sum_i (-1)^i\dim H^i(K^\bullet \otimes \kappa(y)) = \sum_i (-1)^i\operatorname{rank} K^i$ không phụ thuộc vào $y \in \mathbb{A}^1_k$, vì mọi $K^i$ là tự do trên $k[t]$. Nhưng $M \otimes \kappa(y)$ có số chiều $1$ với $y = 0$ và số chiều $0$ với mọi $y$ khác.
2. Theo giả thiết, $H^i(K^\bullet \otimes_A B) = 0$ với $i \neq 0$ và mọi $B$, và $H^0(K^\bullet) \cong M$. Gọi $n$ là bậc lớn nhất với $K^n \neq 0$. Nếu $n > 0$ thì $K^{n-1} \to K^n$ là toàn ánh và chẻ ra. Vậy ta có thể bỏ $K^n$ và thay $K^{n-1}$ bằng hạt nhân, và hạt nhân này là xạ ảnh và hữu hạn sinh. Điều này không làm thay đổi đối đồng điều, kể cả sau mọi phép đổi cơ sở. Sau hữu hạn bước, $K^i = 0$ với $i > 0$. Bây giờ $K^\bullet$ là một giải xạ ảnh của $M$, với $K^{-j}$ ở vị trí $j$. Vậy
$$ \operatorname{Tor}_j^A(M, B) = H^{-j}(K^\bullet \otimes_A B) = 0 \quad\text{với mọi } j > 0 $$
và mọi $A$-đại số $B$. Cho $N$ là một $A$-môđun bất kỳ, và cho $B = A \oplus N$ là vành với $N^2 = 0$. Khi đó $\operatorname{Tor}_1^A(M, N)$ là một hạng tử trực tiếp của $\operatorname{Tor}_1^A(M, B) = 0$. Theo @thm:exto-flat, $M$ là phẳng.
:::

::: solution exr:cohb-node

1. Trên $\nu^{-1}(p)$, ta có $s^2 - 1 = 0$, nên thớ này là $\operatorname{Spec} k[s]/(s^2 - 1)$. Nó gồm hai điểm $s = 1$ và $s = -1$. Đặt
$$ e_2(s) = \tfrac{1}{4}(s + 1)^2(2 - s) , \qquad 1 - e_2(s) = \tfrac{1}{4}(s - 1)^2(s + 2) . $$
Tích $e_2(1 - e_2)$ chia hết cho $(s^2 - 1)^2$, nên $e_2$ là một phần tử lũy đẳng modulo $(s^2 - 1)^2$. Nó bằng $1$ tại $s = 1$ và bằng $0$ tại $s = -1$.

2. Ánh xạ $\mathcal{O}_C \to \nu_\ast\mathcal{O}$ không là toàn ánh: $s$ không thuộc $k[s^2 - 1, s(s^2 - 1)]$, vì một hàm trong vành này có cùng giá trị tại $s = 1$ và $s = -1$. Đầy đủ hóa của $\mathcal{O}_{C,p}$ là một vành địa phương (@prop:acmp-local), và nó chỉ có các phần tử lũy đẳng $0$ và $1$. Theo @cor:cohb-formal-local, giới hạn của các vành của các phép làm dày là đầy đủ hóa của $(\nu_\ast\mathcal{O})_p$. Vành lớn hơn này chứa giới hạn của các phần tử lũy đẳng.
3. Bên ngoài $(0, 0)$, cấu xạ là một đẳng cấu với nghịch đảo $s = y/x$, nên thớ trên một điểm $c$ là $\operatorname{Spec}\kappa(c)$. Thớ trên $(0, 0)$ là $\operatorname{Spec} k[s]/(s^2)$. Với mỗi trường mở rộng $K$ của $k$, lược đồ $\operatorname{Spec} K[s]/(s^2)$ là một điểm. Vậy mọi thớ là liên thông hình học. Nhưng $s$ không thuộc $k[s^2, s^3]$. Do đó điều ngược lại của @thm:cohb-connected là sai.
:::

::: solution exr:cohb-birational
Theo @thm:cohb-zariski, có một phép nhúng mở $j : X \to Y'$ và một cấu xạ hữu hạn $g : Y' \to Y$ với $f = g \circ j$. Ta thay $Y'$ bằng ảnh theo nghĩa lược đồ của $j$. Theo @prop:fpr-image, đây là cấu trúc rút gọn trên bao đóng của $X$, nên nó là nguyên và có trường hàm $K(X)$, và $X$ vẫn là mở trong nó.

Cho $V = \operatorname{Spec} A$ là một tập mở afin khác rỗng của $Y$ và $g^{-1}(V) = \operatorname{Spec} B$. Điểm tổng quát của $Y'$ có ảnh là điểm tổng quát của $Y$. Vậy $A \to B$ là đơn ánh, $B$ là một miền nguyên, và $A \subseteq B \subseteq K(X) = K(Y)$. Vành $B$ là hữu hạn trên $A$, nên các phần tử của nó là nguyên trên $A$. Vành $A$ là đóng nguyên trong $K(Y)$, vì $Y$ là chuẩn tắc. Do đó $B = A$. Vậy $g$ là một đẳng cấu, và $f$ là một phép nhúng mở.

Nếu $f$ là hữu hạn thì ảnh của nó cũng là đóng. Ảnh này khác rỗng, và $Y$ là bất khả quy. Vậy ảnh là $Y$, và $f$ là một đẳng cấu.
:::

::: solution exr:cohb-reduced-fibres

1. Đặt $\kappa = \kappa(y)$, gọi $\overline\kappa$ là một bao đóng đại số, và đặt $R = H^0(X_y, \mathcal{O})$. Theo @thm:cech-flat-base-change, $R \otimes_\kappa \overline\kappa$ là vành các hàm trên $(X_y)_{\overline\kappa}$. Nó có số chiều hữu hạn (@cor:sfin-functions). Nó là rút gọn, vì lược đồ là rút gọn, nên nó là một tích của các trường $\overline\kappa$. Lược đồ là liên thông và khác rỗng, nên có đúng một nhân tử. Do đó $\dim_\kappa R = 1$.
2. Lát cắt $1$ của $f_\ast\mathcal{O}_X$ có ảnh là $1 \neq 0$ trong $H^0(X_y, \mathcal{O}_{X_y})$, và không gian này có số chiều $1$. Vậy $\varphi^0(y)$ là toàn ánh. Theo @thm:cohb-base-change với $i = 0$, bó $f_\ast\mathcal{O}_X$ giao hoán với phép đổi cơ sở ở gần $y$. Vì $\varphi^{-1}(y)$ là một ánh xạ đến $0$ nên nó là toàn ánh. Vậy $f_\ast\mathcal{O}_X$ là tự do địa phương ở gần $y$, và hạng của nó là $1$. Ánh xạ $\mathcal{O}_Y \to f_\ast\mathcal{O}_X$ là toàn ánh trên thớ thặng dư tại $y$. Vậy nó là toàn ánh ở gần $y$ (@prop:qcoh-nakayama), và giữa hai bó tự do địa phương hạng $1$, nó là một đẳng cấu. Điều này đúng với mọi $y$. Sau một phép đổi cơ sở $Y' \to Y$, ảnh trực tiếp là kéo lùi của $f_\ast\mathcal{O}_X = \mathcal{O}_Y$, nên nó là $\mathcal{O}_{Y'}$.
3. @ex:flm-cubic là một họ phẳng trên $\mathbb{A}^1_k$. Mọi thớ với $a \neq 0$ là các đường bậc ba xoắn, đẳng cấu với $\mathbb{P}^1$ trên trường thặng dư của chúng. Thớ $X_0$ là một đường bậc ba phẳng $C$ với một điểm nhúng. Các hàm bằng $0$ trên $C$ là các bội của một hàm $z$ tại điểm nhúng, một không gian có số chiều $1$. Từ $0 \to \kappa(p) \to \mathcal{O}_{X_0} \to \mathcal{O}_C \to 0$ và $h^0(\mathcal{O}_C) = 1$, ta được $h^0(\mathcal{O}_{X_0}) = 2$. Thớ $X_0$ là liên thông hình học, nhưng nó không rút gọn.
:::

::: solution exr:cohb-obstructed
Đặt $S = k[w, x, y, z]$. Ở bậc $m \geq 1$, không gian $(S/I)_m$ có cơ sở gồm $w^{m-j}x^j$ với $0 \leq j \leq m$, $w^{m-j}y^j$ với $1 \leq j \leq m$, và $w^{m-1}z$. Bốn hệ thức tuyến tính sinh ra mọi hệ thức giữa các phần tử sinh $xy, xz, yz, z^2$:
$$ z \cdot xy = y \cdot xz , \quad x \cdot yz = y \cdot xz , \quad z \cdot xz = x \cdot z^2 , \quad z \cdot yz = y \cdot z^2 . $$

1. Gọi $u$ là ánh xạ có các giá trị này. Nó phải tương thích với các hệ thức trên modulo $I$. Các giá trị của vế trái và vế phải là $-wz^2$ và $-wxy$, rồi $0$ và $-wxy$, rồi $-wxz$ và $-wxz$, và $0$ và $-wyz$. Tất cả đều bằng $0$ trong $S/I$. Vậy $u$ là một đồng cấu $I \to S/I$ bậc $0$, và nó cho ta một lát cắt của bó pháp.
2. Ta làm việc trong mảnh $w = 1$. Giả sử có một họ phẳng trên $R = k[t]/(t^3)$ với iđêan $J \subset R[x, y, z]$ có thu hẹp là họ đã cho. Khi đó $J$ chứa các phần tử
$$ F_1 = xy - tz + t^2a , \quad F_2 = xz - tx + t^2b , \quad F_3 = yz + t^2c $$
với $a, b, c \in k[x, y, z]$. Thật vậy, theo @prop:cohb-hilbert-tangent, họ trên $k[t]/(t^2)$ có iđêan gồm mọi $f + tv$ với $f \in I$ và $v \equiv u(f)$ modulo $I$, và ta có thể nâng các phần tử của iđêan này. Bây giờ
$$ xF_3 - yF_2 - tF_1 = t^2(xc - yb + z) $$
trong $R[x, y, z]$, vì $t^3 = 0$. Đây là một phần tử của $J$. Theo tính phẳng, $t^2v \in J$ kéo theo $v \in I$. Vậy $xc - yb + z = 0$ trong $k[x, y, z]/I$. Vành này có cơ sở $1, x, x^2, \dots, y, y^2, \dots, z$. Các tích $xc$ và $yb$ không có số hạng chứa $z$, vì $x$ và $y$ triệt tiêu $z$. Đây là một mâu thuẫn.

3. Họ các đường thẳng chéo nhau trong Mục 8.8 có iđêan $(xy, xz - twx, yz, z^2 - twz)$. Nó cho ta lát cắt với $xz \mapsto -wx$, $z^2 \mapsto -wz$ và $0$ với các phần tử sinh khác. Họ thứ hai có các phần tử sinh
$$ xy - twz + t^3w^2 , \quad xz , \quad yz , \quad z^2 - t^2wz . $$
Nó cho ta $xy \mapsto -wz$ và $0$ với các phần tử sinh khác. Tổng của hai lát cắt này là $u$. Với $t \neq 0$, lược đồ thứ hai gồm đường conic $z = 0$, $xy = -t^3w^2$ và điểm $(1 : 0 : 0 : t^2)$: ba phương trình cuối nói rằng $z = 0$, hoặc $x = y = 0$ và $z = t^2w$, và phương trình thứ nhất đúng tại điểm này.

   Họ thứ hai là phẳng. Như trong @ex:flm-lines, ta dùng các phần tử sinh như các quy tắc, bây giờ là $xy \mapsto twz - t^3w^2$, $xz \mapsto 0$, $yz \mapsto 0$, $z^2 \mapsto t^2wz$. Các tích duy nhất có hai cách rút gọn khác nhau là $xyz$, $xz^2$ và $yz^2$. Với $xyz$, quy tắc thứ nhất cho $twz^2 - t^3w^2z$, và biểu thức này là $t \cdot t^2w^2z - t^3w^2z = 0$. Các quy tắc khác cho $0$. Với $xz^2$ và $yz^2$, mọi quy tắc đều cho $0$. Vậy các đơn thức ở trên là một cơ sở của vành thương trên $k[t]$ ở mỗi bậc $m \geq 1$.
4. Theo các hệ thức trên, một lát cắt của $\mathcal{N}_{Z/\mathbb{P}^3}$ được cho bởi các ảnh $a, b, c, d \in H^0(Z, \mathcal{O}_Z(2))$ của $xy, xz, yz, z^2$, với
$$ za = yb , \quad xc = yb , \quad zb = xd , \quad zc = yd \quad\text{trong } H^0(Z, \mathcal{O}_Z(3)) . $$
Với $m \geq 1$, ánh xạ $(S/I)_m \to H^0(Z, \mathcal{O}_Z(m))$ là một đẳng cấu. Nó là đơn ánh, vì không có phần tử khác không nào của $S/I$ ở bậc $m \geq 1$ bị triệt tiêu bởi một lũy thừa của $w$. Cả hai vế có số chiều $2m + 2$: bó $\mathcal{O}_Z(m)$ là một mở rộng của $\mathcal{O}_D(m)$ bởi $\kappa(p)$, trong đó $D$ là đường conic phẳng $xy = 0$ và $p$ là điểm nhúng, và $h^0(\mathcal{O}_D(m)) = 2m + 1$.

   Vậy $a, b, c, d$ là các tổ hợp của $w^2, wx, x^2, wy, y^2, wz$. Tích $za$ là một bội của $w^2z$, $yb$ là một tổ hợp của $w^2y, wy^2, y^3$, và $xc$ là một tổ hợp của $w^2x, wx^2, x^3$. Vậy trong hai phương trình đầu, mọi vế đều bằng $0$. Do đó $a$ không có số hạng $w^2$, $b$ không có các số hạng $w^2, wy, y^2$, và $c$ không có các số hạng $w^2, wx, x^2$. Khi đó trong hai phương trình cuối, $zb = zc = 0$, nên $xd = yd = 0$ và $d$ là một bội của $wz$. Các điều kiện này cũng là điều kiện đủ. Còn lại $5 + 3 + 3 + 1 = 12$ tham số, nên $h^0(\mathcal{N}_{Z/\mathbb{P}^3}) = 12$.

   Hai đường thẳng có $4 + 4 = 8$ tham số. Một đường conic và một điểm có $8 + 3 = 11$ tham số. Cả hai số đều nhỏ hơn $12$. Một cặp đường thẳng chéo nhau có $h^0(\mathcal{N}) = 8$, vì mỗi đường thẳng có $\mathcal{N} = \mathcal{O}(1)^2$. Một đường conic trơn và một điểm nằm ngoài nó có $h^0(\mathcal{N}) = 8 + 3 = 11$ theo @exr:cohb-conic. Cả hai họ gặp nhau tại $Z$. Theo phần 2 và phần 3, tổng của một phương tiếp xúc của họ này và một phương tiếp xúc của họ kia có thể bị cản trở.
:::

::: solution exr:cohb-lean
Phát biểu thứ nhất đúng vì ta có thể chia một hệ thức trên $k[t]$ cho $t$ cho đến khi một hệ số khác $0$ tại $t = 0$. Với phát biểu thứ hai, ta chọn các cột của $M(0)$ lập thành một cơ sở của không gian sinh bởi các cột của nó. Theo phát biểu thứ nhất, chính các cột đó của $M$ là độc lập tuyến tính trên $k[t]$, và do đó cũng độc lập tuyến tính trên $k(t)$.

```lean
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.FieldTheory.RatFunc.Basic

open Polynomial

variable {k : Type*} [Field k] {m n : Type*}

theorem linearIndependent_of_eval_zero {ι : Type*} [Fintype ι] (v : ι → m → k[X])
    (h : LinearIndependent k fun i a => (v i a).eval 0) : LinearIndependent k[X] v := by
  rw [Fintype.linearIndependent_iff] at h ⊢
  have key : ∀ N (g : ι → k[X]), ∑ i, g i • v i = 0 → ∀ i, X ^ N ∣ g i := by
    intro N
    induction N with
    | zero => intro g _ i; simp
    | succ N ih =>
      intro g hg
      have h0 : ∀ i, X ∣ g i := by
        intro i
        rw [X_dvd_iff, coeff_zero_eq_eval_zero]
        refine h (fun i => (g i).eval 0) ?_ i
        ext a
        simpa [eval_finsetSum] using congrArg (eval 0) (congrFun hg a)
      choose q hq using h0
      have hq0 : ∑ i, q i • v i = 0 := by
        have : (X : k[X]) • ∑ i, q i • v i = 0 := by
          rw [Finset.smul_sum, ← hg]
          exact Finset.sum_congr rfl fun i _ => by rw [hq i, mul_smul]
        exact (smul_eq_zero.mp this).resolve_left X_ne_zero
      intro i
      rw [hq i, pow_succ']
      exact mul_dvd_mul_left X (ih q hq0 i)
  intro g hg i
  ext d
  exact X_pow_dvd_iff.mp (key (d + 1) g hg i) d (Nat.lt_succ_self d)

theorem rank_eval_zero_le [Fintype m] [Fintype n] (M : Matrix m n k[X]) :
    (M.map (eval 0)).rank ≤ (M.map (algebraMap k[X] (RatFunc k))).rank := by
  classical
  obtain ⟨κ, c, hc, hspan, hind⟩ := exists_linearIndependent' k (M.map (eval 0)).col
  have := Fintype.ofInjective c hc
  have hv := linearIndependent_of_eval_zero (fun i a => M a (c i)) hind
  have hw : LinearIndependent (RatFunc k)
      ((M.map (algebraMap k[X] (RatFunc k))).col ∘ c) := by
    rw [← LinearIndependent.iff_fractionRing k[X] (RatFunc k)]
    refine hv.map' ((Algebra.linearMap k[X] (RatFunc k)).compLeft m) ?_
    rw [LinearMap.ker_eq_bot]
    intro x y hxy
    ext1 a
    exact IsFractionRing.injective k[X] (RatFunc k) (congrFun hxy a)
  rw [Matrix.rank_eq_finrank_span_cols, Matrix.rank_eq_finrank_span_cols, ← hspan,
    finrank_span_eq_card hind, ← finrank_span_eq_card hw]
  exact Submodule.finrank_mono (Submodule.span_mono (Set.range_comp_subset_range c _))
```
:::
