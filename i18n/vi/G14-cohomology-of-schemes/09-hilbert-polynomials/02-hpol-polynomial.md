---
title: "Đa thức"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/02-hpol-polynomial.md
source_hash: "bee90fe0"
translator: agent
reviewed_by: ""
---

## Các đa thức nhận giá trị nguyên

Đa thức $\frac{1}{2}z(z - 1)$ có các hệ số hữu tỉ, nhưng các giá trị của nó tại các số nguyên đều là số nguyên. Các đặc trưng Euler dẫn đến những đa thức thuộc loại này. Trong chương này, đa thức $0$ có bậc $-\infty$, và không gian rỗng có số chiều $-\infty$.

::: definition def:hpol-numerical (Đa thức nhận giá trị nguyên) {lean="none: thư viện này chưa phát biểu định nghĩa này"}
Cho $r \geq 1$. Một **đa thức nhận giá trị nguyên** theo $r$ biến là một đa thức $P \in \mathbb{Q}[z_1, \dots, z_r]$ thỏa mãn $P(m) \in \mathbb{Z}$ với mọi $m \in \mathbb{Z}^r$.
:::

Với $a \geq 0$, đặt $\binom{z}{a} = \frac{1}{a!}z(z - 1)\cdots(z - a + 1)$, và với $\alpha \in \mathbb{Z}^r_{\geq 0}$, đặt $B_\alpha = \binom{z_1}{\alpha_1}\cdots\binom{z_r}{\alpha_r}$, một đa thức có bậc $\lvert\alpha\rvert = \alpha_1 + \dots + \alpha_r$. Đây là các đa thức nhận giá trị nguyên: với một số nguyên âm, ta dùng $\binom{-m}{a} = (-1)^a\binom{m+a-1}{a}$. Với một hàm $f$ trên $\mathbb{Z}^r$ và vectơ đơn vị $e_j$, đặt $(\Delta_jf)(m) = f(m + e_j) - f(m)$.

::: lemma lem:hpol-numerical (Các sai phân) {lean="none: thư viện này chưa phát biểu bổ đề này"}
Cho $r \geq 1$ và cho một số nguyên $d \geq 0$.

1. Các $B_\alpha$ với $\lvert\alpha\rvert \leq d$ lập thành một cơ sở của $\mathbb{Q}$-không gian vectơ các đa thức $r$ biến có bậc nhiều nhất là $d$. Một đa thức nhận giá trị nguyên khi và chỉ khi các hệ số của nó theo các $B_\alpha$ là số nguyên.
2. Cho $f : \mathbb{Z}^r \to \mathbb{Z}$ là một hàm sao cho mỗi $\Delta_jf$ được cho bởi một đa thức có bậc nhiều nhất là $d - 1$. Khi đó $f$ được cho bởi một đa thức nhận giá trị nguyên có bậc nhiều nhất là $d$. Nếu $r = 1$, $d \geq 1$ và $\Delta_1f$ có bậc đúng bằng $d - 1$, thì $f$ có bậc đúng bằng $d$.
:::

::: proof

1. Hạng tử bậc cao nhất của $B_\alpha$ là $z^\alpha/\alpha!$. Vậy các $B_\alpha$ lập thành một cơ sở, bằng quy nạp theo bậc. Quy tắc $\binom{z+1}{a} - \binom{z}{a} = \binom{z}{a-1}$ cho ta $\Delta_jB_\alpha = B_{\alpha - e_j}$, và $0$ nếu $\alpha_j = 0$. Hơn nữa, $B_\alpha(0) = 0$ với $\alpha \neq 0$, còn $B_0 = 1$. Đặt $\Delta^\beta = \Delta_1^{\beta_1}\cdots\Delta_r^{\beta_r}$. Với một đa thức $P = \sum c_\alpha B_\alpha$, ta được $c_\beta = (\Delta^\beta P)(0)$. Đây là một số nguyên nếu $P$ nhận giá trị nguyên. Chiều ngược lại cũng đúng, vì các $B_\alpha$ nhận giá trị nguyên.

2. Đặt $g = f(0) + \sum_{0 < \lvert\alpha\rvert \leq d}(\Delta^\alpha f)(0)\,B_\alpha$. Các toán tử $\Delta_i$ giao hoán với nhau. Vậy
$$ \Delta_jg = \sum_{\alpha_j \geq 1}(\Delta^{\alpha - e_j}\Delta_jf)(0)\,B_{\alpha - e_j} = \Delta_jf $$
theo phần 1 cho đa thức $\Delta_jf$. Do đó $f - g$ không đổi khi ta đi một bước theo bất kỳ hướng nào, nên hiệu này là một hằng số. Tại $0$, nó bằng $0$. Vậy $f = g$, và các hệ số là số nguyên. Với $r = 1$, toán tử $\Delta_1$ làm bậc của một đa thức có bậc ít nhất $1$ giảm đi đúng một.
:::

## Định lý

Cho $X$ là một lược đồ xạ ảnh trên một trường $k$, và cho $\mathcal{L}$ là một [[very-ample-sheaf|bó khả nghịch rất dồi dào]] trên $X$. Vậy có một phép nhúng đóng $i : X \to \mathbb{P}^n_k$ với $i^\ast\mathcal{O}(1) \cong \mathcal{L}$. Với $X = \mathbb{P}^n_k$, $\mathcal{L} = \mathcal{O}(1)$ và $\mathcal{F} = \mathcal{O}$, các số $\chi(\mathcal{O}(m)) = \binom{m+n}{n}$ của @eq:cpsp-euler là các giá trị của một đa thức bậc $n$ theo $m$, kể cả với $m < 0$.

::: theorem thm:hpol-polynomial (Đa thức Hilbert) {lean="none: Mathlib có đa thức của một chuỗi lũy thừa dưới tên Polynomial.hilbertPoly, và không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$ là một lược đồ xạ ảnh trên một trường $k$, $\mathcal{L}$ là một bó khả nghịch rất dồi dào trên $X$, và $\mathcal{F}$ là một bó mạch lạc trên $X$. Khi đó có đúng một đa thức $P \in \mathbb{Q}[z]$ thỏa mãn
$$ P(m) = \chi(X, \mathcal{F} \otimes \mathcal{L}^m) \qquad \text{với mọi } m \in \mathbb{Z} . $$ {#eq:hpol-polynomial}
Đa thức này nhận giá trị nguyên, và bậc của nó là $d = \dim\operatorname{Supp}\mathcal{F}$. Với $\mathcal{F} \neq 0$, hệ số cao nhất của nó là $e/d!$ với một số nguyên $e \geq 1$. Với mọi $m$ đủ lớn, ta có $P(m) = h^0(X, \mathcal{F} \otimes \mathcal{L}^m)$.
:::

::: proof
Một đa thức có vô số nghiệm thì bằng $0$, nên có nhiều nhất một đa thức như vậy. Khẳng định cuối cùng suy ra từ định lý triệt tiêu của Serre (@thm:sfin-serre).

*Quy về không gian xạ ảnh.* Công thức chiếu (@prop:cech-projection) cho ta $i_\ast(\mathcal{F} \otimes \mathcal{L}^m) \cong (i_\ast\mathcal{F})(m)$. Theo phần 4 của @prop:sfin-euler, các bó $\mathcal{F} \otimes \mathcal{L}^m$ và $(i_\ast\mathcal{F})(m)$ có cùng đặc trưng Euler. Giá của $\mathcal{F}$ và giá của $i_\ast\mathcal{F}$ đồng phôi với nhau. Vậy ta có thể giả sử $X = \mathbb{P}^n_k$ và $\mathcal{L} = \mathcal{O}(1)$.

*Các lược đồ con nguyên.* Cho $Z \subseteq \mathbb{P}^n_k$ là một lược đồ con đóng nguyên có số chiều $d$. Ta chứng minh định lý cho $\mathcal{F} = \mathcal{O}_Z$ bằng quy nạp theo $d$, cùng với trường hợp tổng quát ở số chiều $d - 1$. Với $d = 0$, lược đồ $Z$ là một điểm đóng. Khi đó $\mathcal{O}_Z(m) \cong \mathcal{O}_Z$, và $P$ là hằng số $\dim_k H^0(Z, \mathcal{O}_Z) \geq 1$.

Giả sử $d \geq 1$. Có một tọa độ $x_j$ không đồng nhất bằng $0$ trên $Z$. Gọi $H$ là siêu phẳng $x_j = 0$. Nếu $Z \cap H$ rỗng thì $Z$ là một lược đồ con đóng của không gian afin $x_j \neq 0$, nên $Z = \operatorname{Spec} A$ với $A = H^0(Z, \mathcal{O}_Z)$. Theo @thm:sfin-serre, $A$ sẽ có số chiều hữu hạn trên $k$, và $Z$ sẽ có số chiều $0$. Vậy $Z \cap H \neq \emptyset$. Cho $x$ là một điểm đóng của $Z \cap H$. Khi đó $\dim\mathcal{O}_{Z,x} = d$ theo @prop:mph-dimension. Tại $x$, lược đồ $Z \cap H$ được cho bởi một phần tử khác $0$ trong miền nguyên $\mathcal{O}_{Z,x}$. Vậy $\dim\mathcal{O}_{Z \cap H,x} = d - 1$ theo @prop:hsam-hypersurface. Do đó $\dim(Z \cap H) = d - 1$. Với mỗi $m$, dãy
$$ 0 \to \mathcal{O}_Z(m - 1) \xrightarrow{\ x_j\ } \mathcal{O}_Z(m) \to \mathcal{O}_{Z \cap H}(m) \to 0 $$ {#eq:hpol-cut}
là khớp, vì $Z$ nguyên. Vậy $\chi(\mathcal{O}_Z(m)) - \chi(\mathcal{O}_Z(m - 1)) = \chi(\mathcal{O}_{Z \cap H}(m))$. Theo giả thiết quy nạp, vế phải là một đa thức bậc $d - 1$ có hệ số cao nhất dương. Theo @lem:hpol-numerical, vế trái đến từ một đa thức nhận giá trị nguyên bậc $d$, cũng có hệ số cao nhất dương.

*Mọi bó mạch lạc có giá với số chiều $d$.* Gọi $M$ là môđun phân bậc $\Gamma_{\geq 0}(\mathcal{F})$ trên $S = k[x_0, \dots, x_n]$. Môđun này hữu hạn sinh, và bó của nó là $\mathcal{F}$ (@thm:sfin-gamma-star). Nếu $M \neq 0$ thì trong số các linh hóa tử của các phần tử thuần nhất khác không của $M$ có một linh hóa tử cực đại, $\mathfrak{p} = \operatorname{Ann}(u)$. Nó là một iđêan nguyên tố. Để thấy điều này, chỉ cần xét các phần tử thuần nhất $f, g$ với $fgu = 0$ và $gu \neq 0$: khi đó $f \in \operatorname{Ann}(gu) = \mathfrak{p}$. Vậy $Su$ đẳng cấu với $S/\mathfrak{p}$, sai khác một phép dịch bậc. Ta chia theo $Su$ và lặp lại. Vì $M$ là môđun Noether, ta được một xích hữu hạn các môđun con phân bậc với các thương $(S/\mathfrak{p}_i)(-e_i)$. Hàm tử từ các môđun phân bậc đến các bó là khớp. Vậy $\mathcal{F}$ có một xích hữu hạn các bó con mạch lạc mà mỗi thương là $0$, nếu $\mathfrak{p}_i$ chứa mọi biến, hoặc là $\mathcal{O}_{Z_i}(-e_i)$ với lược đồ con đóng nguyên $Z_i = V_+(\mathfrak{p}_i)$. Giá của $\mathcal{F}$ là hợp của các $Z_i$, và
$$ \chi(\mathcal{F}(m)) = \sum_i\chi(\mathcal{O}_{Z_i}(m - e_i)) . $$
Mỗi số hạng là một đa thức nhận giá trị nguyên theo $m$, có bậc $\dim Z_i$ và có hệ số cao nhất dương. Trong tổng, các hạng tử bậc cao nhất không thể triệt tiêu lẫn nhau, nên bậc của tổng là $\max\dim Z_i = \dim\operatorname{Supp}\mathcal{F}$. Theo @lem:hpol-numerical, hệ số cao nhất là một số nguyên chia cho $d!$.
:::

Trường $k$ có thể hữu hạn: chứng minh dùng một tọa độ cho mỗi $Z$ và không dùng siêu phẳng tổng quát nào.

::: definition def:hpol-polynomial (Đa thức Hilbert của một bó) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Đa thức $P$ của định lý là **đa thức Hilbert của bó mạch lạc** $\mathcal{F}$ đối với $\mathcal{L}$. Ta viết $P_{\mathcal{F}}$, và viết $P_X$ khi $\mathcal{F} = \mathcal{O}_X$. Với $\mathcal{F} \neq 0$, số nguyên $e$ là *bậc* của $\mathcal{F}$. Với một lược đồ con đóng khác rỗng $X \subseteq \mathbb{P}^n_k$ cùng $\mathcal{L} = \mathcal{O}_X(1)$, số này là bậc $\deg X$ của $X$.
:::

Đối với một bó khả nghịch trên một đường cong, số $e$ không phải là bậc trong Chương 6. Bậc trong Chương 6 nằm ở hạng tử tự do của đa thức.

Vậy $P_X$ chứa ba con số: số chiều của $X$ là bậc của đa thức, $\deg X$ nằm trong hệ số cao nhất, và $P_X(0) = \chi(\mathcal{O}_X)$. Với $X \neq \emptyset$, con số cuối cùng cho ta [[arithmetic-genus|giống số học]] $p_a(X) = (-1)^{\dim X}(P_X(0) - 1)$. Một phép mở rộng của trường $k$ không làm thay đổi $P_X$, theo phần 2 của @prop:sfin-euler.

::: example ex:hpol-list (Điểm và đường cong)

1. Nếu $X$ hữu hạn trên $k$ thì $P_X$ là hằng số $\dim_k H^0(X, \mathcal{O}_X)$. Với $r$ điểm $k$-hữu tỉ khác nhau, hằng số này là $r$, và với một điểm trong số đó, nó là $1$.
2. Cho $C \subseteq \mathbb{P}^n_k$ là một lược đồ con đóng thuần chiều $1$. Theo @thm:rrcv-degree, ta có $\chi(\mathcal{O}_C(m)) = m\deg\mathcal{O}_C(1) + \chi(\mathcal{O}_C)$. Vậy $P_C(m) = dm + 1 - p_a(C)$, và bậc $d$ của $C$ là bậc của phân thớ đường $\mathcal{O}_C(1)$.
3. Một đường thẳng có $P(m) = m + 1$. Một đường cong phẳng bậc $d$ có
$$ P(m) = dm + 1 - \frac{(d - 1)(d - 2)}{2} $$ {#eq:hpol-plane-curve}
theo @eq:sfin-plane-genus. Đa thức này là $m + 1$, $2m + 1$, $3m$, $4m - 2$ ứng với $d = 1, 2, 3, 4$.

4. Hai đường thẳng chéo nhau có $P(m) = 2(m + 1) = 2m + 2$. Bậc của chúng là $2$, như đối với một đường conic, nhưng $p_a = -1$.
:::

## Hàm Hilbert

Một lược đồ con đóng $X \subseteq \mathbb{P}^n_k$ có một iđêan bão hòa $I \subseteq S$ và một vành phân bậc $R = S/I$. [[hilbert-function|Hàm Hilbert]] của nó là $H_X(m) = \dim_k R_m$. Bây giờ có ba con số cạnh tranh nhau ở bậc $m$: $H_X(m)$, $h^0(\mathcal{O}_X(m))$ và $P_X(m)$.

::: proposition prop:hpol-agreement (Hàm và đa thức) {lean="none: phát biểu dùng đối đồng điều của các bó mạch lạc trên không gian xạ ảnh, mà thư viện này chưa phát biểu"}
Cho $n \geq 1$, cho $X \subseteq \mathbb{P}^n_k$ là một lược đồ con đóng với bó iđêan $\mathcal{I}_X$, và gọi $H_X$ là hàm Hilbert của nó.

1. Với mọi $m \geq -n$, ta có
$$ H_X(m) - P_X(m) = \sum_{i \geq 1}(-1)^i h^i(\mathbb{P}^n_k, \mathcal{I}_X(m)) . $$ {#eq:hpol-difference}

2. Giả sử $\mathcal{I}_X$ là $r$-chính quy với $r \geq 0$. Khi đó $H_X(m) = h^0(X, \mathcal{O}_X(m)) = P_X(m)$ với mọi $m \geq r - 1$.
3. Cho $J \subseteq S$ là một iđêan thuần nhất bất kỳ có bó $\mathcal{I}_X$. Khi đó $P_X$ là [[hilbert-polynomial|đa thức Hilbert]] của môđun phân bậc $S/J$. Nếu $k$ đóng đại số và $X$ rút gọn thì $P_X$ cũng là đa thức Hilbert của đa tạp xạ ảnh gồm các điểm đóng của $X$ (@def:bzt-hilbert-polynomial).
:::

::: proof

1. Iđêan bão hòa là $I_m = H^0(\mathcal{I}_X(m))$, nên $H_X(m) = \dim S_m - h^0(\mathcal{I}_X(m))$. Với $m \geq -n$, ta có $\dim S_m = \chi(\mathcal{O}(m))$ theo @cor:cpsp-numbers. Hơn nữa, $P_X(m) = \chi(\mathcal{O}(m)) - \chi(\mathcal{I}_X(m))$. Ta trừ hai đẳng thức và được $\chi(\mathcal{I}_X(m)) - h^0(\mathcal{I}_X(m))$.

2. Ta dùng @thm:sfin-mumford. Với $m \geq r - 1$ và $i \geq 1$, nhóm $H^i(\mathcal{I}_X(m))$ bằng $0$, vì $m \geq r - i$. Vậy $H_X(m) = P_X(m)$ theo phần 1, vì $m \geq -1 \geq -n$. Theo @cor:sfin-equations, $H^i(\mathcal{O}_X(m)) = 0$ với $i > 0$. Vậy $h^0(\mathcal{O}_X(m)) = P_X(m)$.

3. Các iđêan $J$ và $I$ có cùng một bó, nên $J_m = I_m$ với mọi $m$ đủ lớn theo @thm:sfin-gamma-star. Do đó $\dim(S/J)_m = P_X(m)$ với $m$ đủ lớn theo phần 2, vì $\mathcal{I}_X$ là $r$-chính quy với một $r$ nào đó. Đây chính là tính chất định nghĩa đa thức của @thm:hsam-hilbert. Trong trường hợp thứ hai, iđêan gồm mọi dạng triệt tiêu trên đa tạp là iđêan căn, và nó xác định $X$.
:::

::: example ex:hpol-quartic (Đường cong hữu tỉ bậc bốn)
Gọi $C \subset \mathbb{P}^3_k$ là ảnh của $(s : t) \mapsto (s^4 : s^3t : st^3 : t^4)$. Khi đó $\mathcal{O}_C(1)$ có bậc $4$ và $\chi(\mathcal{O}_C) = 1$, nên $P_C(m) = 4m + 1$. Hàm $H_C$ đếm các số mũ có thể viết thành tổng của $m$ số lấy từ $\{0, 1, 3, 4\}$:
$$ H_C = 1, 4, 9, 13, 17, \dots , \qquad P_C = 1, 5, 9, 13, 17, \dots \qquad (m = 0, 1, 2, 3, 4) . $$
Hàm và đa thức chỉ khác nhau tại $m = 1$ (@fig:hpol-function). Không thể có tổng $2$ nếu chỉ dùng một số. Theo @eq:hpol-difference, hiệu $-1$ là $-h^1(\mathcal{I}_C(1))$: lát cắt $s^2t^2$ của $\mathcal{O}_C(1)$ không phải là một dạng tuyến tính trên $\mathbb{P}^3$. Chỉ số chính quy của $\mathcal{I}_C$ là $3$ (@ex:sfin-regularities), và phần 2 cho ta đẳng thức với $m \geq 2$. Ở đây, cận này là tốt nhất có thể.
:::

::: figure fig:hpol-function {fig=g14-hpol-function width=0.8}
Hàm Hilbert của đường cong hữu tỉ bậc bốn (các chấm) và đa thức Hilbert $4m + 1$ của nó (đường thẳng). Chúng chỉ khác nhau tại $m = 1$, ở đó thiếu một lát cắt của $\mathcal{O}_C(1)$.
:::

::: example ex:hpol-three-points (Ba điểm)
Ba điểm $k$-hữu tỉ khác nhau trong $\mathbb{P}^2_k$ có $P_X(m) = 3$. Nếu chúng thẳng hàng thì $H_X = 1, 2, 3, 3, \dots$, vì trên đường thẳng, với $m \leq 2$, các dạng bậc $m$ theo hai biến được xác định bởi các giá trị của chúng tại $3$ điểm. Nếu chúng không thẳng hàng thì các dạng tuyến tính đã tách được chúng, và $H_X = 1, 3, 3, 3, \dots$ (@fig:hpol-points). Đa thức cho biết số điểm, còn hàm Hilbert cho biết cả vị trí của các điểm. Trường hợp thứ nhất có chỉ số chính quy $3$, trường hợp thứ hai có chỉ số chính quy $2$.
:::

::: figure fig:hpol-points {fig=g14-hpol-points width=0.9}
Ba điểm ở vị trí tổng quát và ba điểm trên một đường thẳng. Đa thức là $3$ trong cả hai trường hợp. Các hàm Hilbert là $1, 3, 3, 3$ và $1, 2, 3, 3$ với $m = 0, 1, 2, 3$.
:::

::: check chk:hpol-polynomial

1. Tìm các hệ số của $\frac{1}{2}z(z + 1)$ theo cơ sở $1, z, \binom{z}{2}$.
2. Tìm đa thức Hilbert của $\mathcal{O}_{\mathbb{P}^1}(3) \oplus \mathcal{O}_x$ với một điểm $k$-hữu tỉ $x$ của $\mathbb{P}^1_k$.
3. Một lược đồ con đóng $X \subset \mathbb{P}^4_k$ có $P_X(m) = 7m - 3$. Số chiều, bậc và giống số học của nó là bao nhiêu?
:::
