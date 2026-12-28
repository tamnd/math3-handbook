---
title: "Phương trình x + y = 1 trong các phần tử S-khả nghịch"
source: content/T8-diophantine-approximation/10-thue-s-unit-equations/05-dsun-s-unit.md
source_hash: "dc57dc62"
translator: agent
reviewed_by: ""
---

T2 phát biểu mà không chứng minh rằng $x + y = 1$ có hữu hạn nghiệm trong các phần tử $S$-khả nghịch (@thm:unth-s-unit-equation). Bây giờ ta chứng minh điều đó, bằng các đồng nhất thức tường minh giữa các lũy thừa và hình học của độ cao trên nhóm các phần tử $S$-khả nghịch. Chứng minh không dùng định lý xấp xỉ nào.

Cho $K$ là một trường số bậc $d$, và $S$ là một tập hữu hạn các iđêan nguyên tố khác không của $\mathcal{O}_K$. Ta viết $M_S$ cho tập các chỗ vô hạn của $K$ và các chỗ của $S$. Các giá trị tuyệt đối được chuẩn hóa như trong @def:dbak-height, nên công thức tích đúng, và $d_v$ là bậc địa phương. Với một điểm $P = (a : b : c)$ trên $K$, đặt $\lVert P\rVert_v = \max(\lvert a\rvert_v, \lvert b\rvert_v, \lvert c\rvert_v)$ và $h(P) = \frac1d\sum_v\log\lVert P\rVert_v$. Theo công thức tích, $h(P)$ không phụ thuộc vào cách chọn tọa độ.

::: theorem thm:dsun-s-unit (Phương trình phần tử S-khả nghịch) {lean="none: Mathlib has the unit theorem but neither S-units nor the height of points"}
Phương trình $x + y = 1$ chỉ có hữu hạn nghiệm với $x, y \in \mathcal{O}_{K,S}^{\times}$.
:::

## Độ cao là một cỡ

Với $u \in \mathcal{O}_{K,S}^{\times}$, đặt $\ell(u) = (\log\lvert u\rvert_v)_{v \in M_S}$. Mọi chỗ khác cho $\lvert u\rvert_v = 1$.

::: lemma lem:dsun-gauge (Độ cao là một cỡ) {lean="none: Mathlib has neither S-units nor the Weil height on them"}
1. Với $u \in \mathcal{O}_{K,S}^{\times}$, ta có $h(u) = \frac{1}{2d}\sum_{v\in M_S}\lvert\ell_v(u)\rvert$.
2. Với mỗi $T$, chỉ có hữu hạn $u \in \mathcal{O}_{K,S}^{\times}$ thỏa mãn $h(u) \leq T$.
3. Ta có $\ell(u) = 0$ khi và chỉ khi $u$ là một căn của đơn vị, và $\ell(\mathcal{O}_{K,S}^{\times})$ là một dàn sinh ra siêu phẳng $H$ gồm các vectơ có tổng tọa độ bằng $0$.

Vậy $h$ là một chuẩn trên $H$, thu hẹp lên dàn của các phần tử $S$-khả nghịch theo môđun các căn của đơn vị.
:::

::: proof
(1) Theo công thức tích, $\sum_v\ell_v(u) = 0$, nên các phần dương và các phần âm có cùng tổng, và $h(u) = \frac1d\sum_v\max(0, \ell_v(u))$ bằng một nửa tổng các giá trị tuyệt đối. (2) là định lý Northcott (@thm:dbak-northcott), vì mọi $u$ nằm trong $K$. (3) Nếu $\ell(u) = 0$ thì $h(u^n) = 0$ với mọi $n$, và theo (2), hai lũy thừa nào đó của $u$ bằng nhau, nên $u$ là một căn của đơn vị. Chiều ngược lại suy ra từ $\lvert\zeta\rvert_v^n = 1$. Theo (1) và (2), ảnh là rời rạc, nên nó là một dàn. Hạng của nó là hạng $r_1 + r_2 - 1 + \lvert S\rvert = \lvert M_S\rvert - 1$ của @thm:unth-s-units, tức là $\dim H$.
:::

@fig:dsun-hexagon cho thấy điều này với $K = \mathbb{Q}$ và $S = \{2, 3\}$. Ở đây $\pm2^a3^b$ có độ cao $\frac12(\lvert a\log2 + b\log3\rvert + \lvert a\rvert\log2 + \lvert b\rvert\log3)$, và các hình cầu của chuẩn này là các hình lục giác.

::: figure fig:dsun-hexagon {fig=t8-dsun-hexagon width=0.8}
Các nghiệm của $x + y = 1$ trong các phần tử $\{2, 3\}$-khả nghịch, với $x = \pm2^a3^b$ được vẽ tại điểm $(a, b)$, dưới dạng một vòng tròn rỗng khi $x < 0$. Các hình lục giác là các tập có độ cao $\log 2$, $\log 4$ và $\log 9$.
:::

## Các đồng nhất thức giữa ba lũy thừa

Với $N \geq 0$ và $m = 2N + 1$, đặt
$$ \begin{aligned} A_N(a, b) &= \sum_{k=0}^{N}\binom{3N+1}{k}\binom{2N-k}{N}a^{N-k}b^k, \\ B_N(a, b) &= (-1)^NA_N(b, a), \qquad C_N(a, b) = A_N(a + b, -b) . \end{aligned} $$

::: lemma lem:dsun-syzygy (Các đồng nhất thức Thue) {lean="none: Mathlib has no approximants of Padé"}
Đặt $c = a + b$.

1. Ta có $A_Na^m + B_Nb^m = C_Nc^m$.
2. Tổng các giá trị tuyệt đối của các hệ số không quá $2\cdot32^N$ với $A_N$ và $B_N$, và không quá $2\cdot64^N$ với $C_N$.
3. Ta có $A_Na^mB_{N+1}b^{m+2} - A_{N+1}a^{m+2}B_Nb^m = k_N(abc)^m(a^2 + ab + b^2)$, với $k_N = (-1)^{N+1}\binom{2N+2}{N+1}\binom{3N+1}{N} \neq 0$.
:::

Với $N = 0$, đồng nhất thức là $a + b = c$; với $N = 1$, nó là $(2a + 4b)a^3 - (4a + 2b)b^3 = (2a - 2b)c^3$; và với $N = 2$, ta có $A_2 = 6a^2 + 21ab + 21b^2$ và $C_2 = 6a^2 - 9ab + 6b^2$. Chương trình kiểm tra (1) và (3) với $N \leq 8$.

::: proof
Gọi $T$ là không gian các bộ ba $(A, B, C)$ gồm các dạng bậc $N$ với $Aa^m + Bb^m = Cc^m$. Đặt $a = 1$ và $b = -z$. Khi đó $(A(1, -z), C(1, -z))$ nằm trong không gian $V$ của chứng minh của @prop:dsun-pade-root, với $r = N$ và số mũ $m$ thay cho $\frac13$. Chứng minh đó cũng cho $\dim V \leq 1$ ở đây: ở cuối chứng minh, $(1-z)^mB_1$ có bậc ít nhất $m > N$, trừ khi $B_1 = 0$. Vì $B$ được xác định bởi $A$ và $C$, ta có $\dim T \leq 1$.

Chứng minh phần (1) của @prop:dsun-pade-root đúng với mọi số mũ thực. Với số mũ $m$ và $r = N$, nó cho $X_N(z) = A_N(1, -z)$ và một đa thức $U_N$ sao cho $X_N - (1-z)^mU_N = z^mR(z)$ với $\deg R \leq N$ và $R(0) = (-1)^N\binom{3N+1}{N}$. Ở dạng thuần nhất, đây là một phần tử $(A_N, B', C')$ của $T$ với $B'(1, 0) = R(0)$ và $C'(1, 0) = A_N(1, 0)$.

Hai phép thế ánh xạ $T$ vào chính nó. Phép đổi chỗ $a$ và $b$ đổi chỗ hai dạng đầu. Phép thế $(a, b) \mapsto (a + b, -b)$ ánh xạ $(a, b, c)$ thành $(c, -b, a)$, và vì $m$ lẻ, nó đổi chỗ dạng thứ nhất và dạng thứ ba. Mỗi phép thế là nghịch đảo của chính nó, nên nó nhân các phần tử của $T$ với $\pm1$. Phép so sánh các hệ số của $a^N$ cho thấy $B' = B_N$ và $C' = C_N$. Đây là (1).

(2) Ta có $\binom{3N+1}{k} \leq 2^{3N+1}$ và $\binom{2N-k}{N} \leq 4^N$. Các dạng $B_N$ và $A_N$ có cùng các hệ số về giá trị tuyệt đối, và phép thế trong $C_N$ nhân cận với nhiều nhất $2^N$.

(3) Gọi vế trái là $M$. Nó là $a^mb^m$ nhân với một dạng. Vì $Bb^m = Cc^m - Aa^m$, nó cũng là $\pm a^mc^m$ nhân với một dạng, và tương tự là $\pm b^mc^m$ nhân với một dạng. Vậy $M = (abc)^mq$ với một dạng toàn phương $q$. Hai phép thế ở trên nhân $M$ và $(abc)^m$ với $\pm1$, nên $q(b, a) = \pm q(a, b)$ và $q(a + b, -b) = \pm q(a, b)$. Với $q = \alpha a^2 + \beta ab + \gamma b^2$, điều kiện thứ hai với dấu $+$ buộc $\beta = \alpha$, còn với dấu $-$ nó buộc $\alpha = 0$ và $\beta = 2\gamma$. Cùng với điều kiện thứ nhất, chỉ còn lại các bội của $a^2 + ab + b^2$. Tại $b = 0$, ta có $q(1, 0) = -A_{N+1}(1, 0)B_N(1, 0) = k_N$.
:::

## Chứng minh của định lý

Kế hoạch chứng minh: mỗi nghiệm có một hướng trong một không gian có số chiều cố định. Với hai nghiệm lớn có hướng gần như nhau, đồng nhất thức Thue có bậc $N$ thích hợp cho một số $\Delta_N$ quá nhỏ đối với công thức tích, nên số đó là $0$. Theo phần (3) của @lem:dsun-syzygy, nó không bằng $0$ với cả $N$ lẫn $N + 1$. Hữu hạn nón hẹp phủ mọi hướng.

::: proof
Một nghiệm $(x, y)$ cho điểm $P = (a : b : c) = (x : y : 1)$ với $a + b = c$. Với $v \in M_S$, gọi $\alpha_v$, $\beta_v$, $\gamma_v$ là các lôgarit của $\lvert a\rvert_v/\lVert P\rVert_v$, $\lvert b\rvert_v/\lVert P\rVert_v$ và $\lvert c\rvert_v/\lVert P\rVert_v$. Chúng không quá $0$, và một trong chúng là $0$. Vì mỗi số trong $a, b, c$ là tổng hoặc hiệu của hai số kia, số ở giữa ít nhất là $-d_v\log 2$ tại một chỗ vô hạn và là $0$ tại một chỗ hữu hạn. Theo công thức tích cho $abc$,
$$ \frac1d\sum_{v\in M_S}(\alpha_v + \beta_v + \gamma_v) = -3h(P), \qquad \frac1d\sum_{v\in M_S}\sigma_v \leq -3h(P) + \log2 , $$ {#eq:dsun-small-sum}
trong đó $\sigma_v$ là số nhỏ nhất trong $\alpha_v, \beta_v, \gamma_v$. Gọi $\lambda(P) \in \mathbb{R}^{3\lvert M_S\rvert}$ là vectơ của các số $\alpha_v/d$, $\beta_v/d$, $\gamma_v/d$. Tổng các giá trị tuyệt đối của các tọa độ của nó là $3h(P)$. Khi $h(P) > 0$, hướng của nó là $u(P) = \lambda(P)/(3h(P))$.

*Bước 1: số $\Delta_N$.* Cho $P' = (a' : b' : c')$ là một nghiệm thứ hai, với $h(P') = \Lambda h(P)$, $\Lambda \geq 1$, và với $\lvert u(P) - u(P')\rvert_1 \leq \varepsilon = \frac{1}{100}$, trong đó $\lvert\cdot\rvert_1$ là tổng các giá trị tuyệt đối của các tọa độ. Khi đó $\rho = \lambda(P') - \Lambda\lambda(P)$ thỏa mãn $\lvert\rho\rvert_1 \leq 3\varepsilon\Lambda h(P)$. Với $N \geq 0$, đặt
$$ \Delta_N = A_Na^mb' - B_Nb^ma' = A_Na^mc' - C_Nc^ma' = C_Nc^mb' - B_Nb^mc' , $$
trong đó $A_N = A_N(a, b)$, và tương tự với các dạng khác. Ba biểu thức này bằng nhau theo @lem:dsun-syzygy và $a' + b' = c'$.

*Bước 2: một cận trên.* Tại một chỗ ngoài $M_S$, ta có $\lvert\Delta_N\rvert_v \leq 1$. Cho $v \in M_S$, và dùng biểu thức có hai số nhỏ nhất trong $\alpha_v, \beta_v, \gamma_v$, chẳng hạn $\alpha_v = \sigma_v$ và $\beta_v$. Theo phần (2) của @lem:dsun-syzygy, $\lvert A_N\rvert_v \leq 2^{d_v}64^{Nd_v}\lVert P\rVert_v^N$ tại một chỗ vô hạn và $\lvert A_N\rvert_v \leq \lVert P\rVert_v^N$ tại một chỗ hữu hạn, và cũng vậy với $B_N$ và $C_N$. Với $\alpha'_v = \Lambda\alpha_v + d\rho_{\alpha,v}$ và $\beta'_v = \Lambda\beta_v + d\rho_{\beta,v}$, ta có
$$ \log\lvert\Delta_N\rvert_v \leq e_v + (3N+1)\log\lVert P\rVert_v + \log\lVert P'\rVert_v + \max(m\sigma_v + \Lambda\beta_v, m\beta_v + \Lambda\sigma_v) + d\lvert\rho_v\rvert_1 , $$
trong đó $e_v = (N+1)d_v\log64$ tại một chỗ vô hạn, $e_v = 0$ tại một chỗ hữu hạn, và $\rho_v$ gồm ba tọa độ của $\rho$ tại $v$. Vì $\beta_v \leq 0$, giá trị lớn nhất này không quá $\min(m, \Lambda)\sigma_v$. Lấy tổng theo $v$ và dùng @eq:dsun-small-sum cùng với $\min(m, \Lambda) \leq 2N+1$, ta được
$$ \frac1d\sum_v\log\lvert\Delta_N\rvert_v \leq (N+1)\log256 + h(P)\,F_N(\Lambda), \qquad F_N(\Lambda) = 3N + 1 + \Lambda(1 + 3\varepsilon) - 3\min(m, \Lambda) . $$
Nếu $\Delta_N \neq 0$ thì vế trái là $0$ theo công thức tích. Vậy nếu $h(P) > 4\log256$ và $F_N(\Lambda) \leq -\frac{N+1}{4}$ thì $\Delta_N = 0$.

*Bước 3: một khoảng trống.* Với $N = 0$, số $\Delta_0 = ab' - ba'$ khác $0$ nếu $P' \neq P$. Với $1 \leq \Lambda < \frac53$, ta có $F_0(\Lambda) = 1.03\Lambda - 2 < -\frac14$. Vậy hai nghiệm khác nhau với $h(P) > 4\log256$ và $\lvert u(P) - u(P')\rvert_1 \leq \varepsilon$ có $\Lambda \geq \frac53$.

*Bước 4: hai số cạnh nhau.* Bây giờ $F_N(\Lambda) = \max\bigl(3N + 1 - 1.97\Lambda,\ 1.03\Lambda - 3N - 2\bigr)$. Một phép tính ngắn cho thấy $F_N(\Lambda) \leq -\frac{N+1}{4}$ và $F_{N+1}(\Lambda) \leq -\frac{N+2}{4}$ khi $\frac{5N+7}{3} \leq \Lambda \leq \frac{8N+5}{3}$. Với $N \geq 3$, các đoạn này phủ $[\frac{22}{3}, \infty)$. Vậy khi $\Lambda \geq \frac{22}{3}$ và $h(P) > 4\log256$, ta được $\Delta_N = \Delta_{N+1} = 0$ với một $N$ nào đó. Khi đó cả hai vectơ $(A_Na^m, B_Nb^m)$ và $(A_{N+1}a^{m+2}, B_{N+1}b^{m+2})$ là bội của $(a', b')$. Theo phần (3) của @lem:dsun-syzygy, $a^2 + ab + b^2 = 0$. Khi đó $a$, $b$ và $c$ chỉ sai khác nhau những nhân tử là căn của đơn vị, trái với $h(P) > 0$.

*Bước 5: phép phủ.* Các hướng $u(P)$ nằm trên mặt cầu $\lvert u\rvert_1 = 1$. Phủ nó bằng hữu hạn hình lập phương có đường kính không quá $\varepsilon$ đối với $\lvert\cdot\rvert_1$ (@fig:dsun-cones). Giả sử một hình lập phương chứa hướng của năm nghiệm với $4\log256 < h(P_1) \leq \dots \leq h(P_5)$. Khi đó, theo Bước 3, $h(P_5)/h(P_1) \geq (\frac53)^4 > \frac{22}{3}$, điều mà Bước 4 loại trừ. Vậy mỗi hình lập phương chứa nhiều nhất bốn nghiệm với $h(P) > 4\log256$. Các nghiệm còn lại có $h(x), h(y) \leq h(P) \leq 4\log256$, và theo @lem:dsun-gauge chỉ có hữu hạn nghiệm như vậy.
:::

::: figure fig:dsun-cones {fig=t8-dsun-cones width=0.85}
Chứng minh của @thm:dsun-s-unit trong một hình vẽ phẳng. Bên trong đường tròn bán kính $4\log256$ có hữu hạn nghiệm. Với hai nghiệm trong cùng một nón hẹp có tỉ số các độ cao là $\Lambda$, các đồng nhất thức với $2N + 1$ gần $\Lambda$ loại trừ nghiệm thứ hai.
:::

Chứng minh này chặn số các nghiệm nhưng không chặn độ cao của chúng, nên nó không hữu hiệu.

::: check chk:dsun-s-unit
1. Kiểm tra đồng nhất thức của @lem:dsun-syzygy với $N = 1$ tại $a = 1$, $b = 2$.
2. Vì sao chứng minh không thể lấy $\Lambda$ gần $1$ với $N \geq 1$, và Bước 3 tránh điều này như thế nào?
3. Phần (3) của @lem:dsun-syzygy cho phép những nghiệm nào, và vì sao chúng không gây hại cho chứng minh?
:::
