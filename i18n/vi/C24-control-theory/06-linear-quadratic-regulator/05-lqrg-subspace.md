---
title: Không gian con ổn định
source: content/C24-control-theory/06-linear-quadratic-regulator/05-lqrg-subspace.md
source_hash: "19c459f6"
translator: agent
reviewed_by: ""
---

Với bộ tích phân kép, ma trận Hamilton của @ex:lqrg-double-hamiltonian có các trị riêng $\rho^{-1/4} (\pm 1 \pm i) / \sqrt2$, và vòng kín tối ưu của @ex:lqrg-double-are có đa thức đặc trưng $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$. Các nghiệm của đa thức này là $\rho^{-1/4} (-1 \pm i) / \sqrt2$, tức là hai trị riêng của $H$ trong nửa mặt phẳng trái. Đây không phải là một sự tình cờ. Mục này tìm nghiệm của @eq:lqrg-are từ các vectơ riêng của $H$, không cần giới hạn nào theo thời gian.

## Các nghiệm ổn định hóa

::: definition def:lqrg-stabilizing (Nghiệm ổn định hóa) {lean="none: Mathlib chưa có các hệ điều khiển"}
Một nghiệm $X$ của @eq:lqrg-are là một **nghiệm ổn định hóa** nếu $A - G X$ là một ma trận Hurwitz.
:::

Với $K = -R^{-1} B^{\mathsf T} X$ ta có $A + BK = A - GX$, nên một nghiệm ổn định hóa cho một luật điều khiển làm ổn định. Theo @thm:lqrg-detectable, ma trận $P$ của @thm:lqrg-infinite là một nghiệm ổn định hóa khi $(Q, A)$ phát hiện được. Trong ví dụ $x' = x + u$ với $Q = 0$ của @sec:lqrg-infinite, nghiệm $p = 2$ là nghiệm ổn định hóa và $p = 0$ thì không.

::: proposition prop:lqrg-unique-stabilizing (Nhiều nhất một nghiệm ổn định hóa) {lean="none: Mathlib chưa có các hệ điều khiển"}
Phương trình @eq:lqrg-are có nhiều nhất một nghiệm ổn định hóa.
:::

::: proof
Cho $X_1$ và $X_2$ là các nghiệm ổn định hóa, đặt $F_i = A - G X_i$ và $D = X_1 - X_2$. Vì $X_1 G X_1 - X_2 G X_2 = X_1 G D + D G X_2$, hiệu của hai phương trình là $A^{\mathsf T} D + D A - X_1 G D - D G X_2 = 0$, tức là
$$ F_1^{\mathsf T} D + D F_2 = 0 . $$
Các trị riêng của $F_1^{\mathsf T}$ có phần thực âm và các trị riêng của $-F_2$ có phần thực dương, nên $F_1^{\mathsf T}$ và $-F_2$ không có trị riêng chung. Theo @cor:tp-sylvester, phương trình chỉ có nghiệm $D = 0$.
:::

## Bổ đề về không gian con ổn định

Chương 8 cần cùng phép dựng này với dấu ngược lại của số hạng bậc hai. Vì vậy bổ đề cho phép một ma trận đối xứng $N$ nửa xác định dương hoặc nửa xác định âm. Với bộ điều chỉnh, $N = -G$.

Với một ma trận thực $H \in \mathbb{R}^{2n \times 2n}$, cho $\mathcal{X}_-(H) \subseteq \mathbb{C}^{2n}$ là tổng của các không gian riêng suy rộng của @def:jor-generalized-eigenspace ứng với các trị riêng có phần thực âm. Ta gọi nó là *không gian con ổn định* của $H$. Nó bất biến dưới $H$, và thu hẹp của $H$ lên nó có đúng các trị riêng này. Vì $H$ là ma trận thực nên liên hợp của không gian riêng suy rộng ứng với $\lambda$ là không gian riêng suy rộng ứng với $\bar\lambda$, nên không gian con ổn định đóng đối với phép lấy liên hợp. Với mỗi $z$ trong nó, $\operatorname{Re} z = \frac12 (z + \bar z)$ và $\operatorname{Im} z$ cũng nằm trong nó. Vậy nó được sinh bởi các vectơ thực, và nó có một cơ sở gồm các vectơ thực.

::: lemma lem:lqrg-stable-subspace (Không gian con ổn định là một đồ thị) {lean="none: Mathlib chưa có các ma trận Hamilton"}
Cho $A, N, Q \in \mathbb{R}^{n \times n}$ với $N$ và $Q$ đối xứng, và cho $N \succeq 0$ hoặc $N \preceq 0$. Cho $(A, N)$ ổn định hóa được, và cho
$$ H = \begin{bmatrix} A & N \\ -Q & -A^{\mathsf T} \end{bmatrix} $$
không có trị riêng nào trên trục ảo. Khi đó $\mathcal{X}_-(H)$ có số chiều $n$, và có một ma trận đối xứng thực $X$ sao cho $\mathcal{X}_-(H)$ là không gian sinh bởi các cột của $\begin{bmatrix} I \\ X \end{bmatrix}$. Ma trận $X$ này thỏa
$$ A^{\mathsf T} X + X A + X N X + Q = 0 , $$ {#eq:lqrg-are-general}
và $A + N X$ là một ma trận Hurwitz.
:::

Hướng chứng minh có bốn ý.

- Tính ghép cặp của @prop:lqrg-pairs cho số chiều $n$, và một cơ sở thực cho $H Z = Z \Lambda$ với một ma trận Hurwitz $\Lambda$.
- Tính đối xứng của $J H$ trở thành một phương trình Lyapunov cho $Z^{\mathsf T} J Z$, và nghiệm duy nhất của phương trình đó là $0$.
- Hạt nhân của khối trên $Z_1$ bất biến dưới $\Lambda$, và một vectơ riêng trong hạt nhân đó mâu thuẫn với tính ổn định hóa được.
- Vậy $Z_1$ khả nghịch, và $X = Z_2 Z_1^{-1}$ có mọi tính chất cần thiết.

::: proof
Bước 1: số chiều. Ma trận $H$ là ma trận Hamilton, vì $J H$ có các khối $-Q$, $-A^{\mathsf T}$ và $-A$, $-N$, và $N$ và $Q$ đối xứng. Theo @prop:lqrg-pairs, $\lambda$ và $-\lambda$ có cùng bội đại số. Không có trị riêng nào thuần ảo, nên các trị riêng có phần thực âm có tổng bội bằng $n$. Theo @thm:jor-decomposition, không gian riêng suy rộng của một trị riêng có số chiều bằng bội của trị riêng đó, nên $\mathcal{X}_-(H)$ có số chiều $n$. Cho các cột của một ma trận thực $Z = \begin{bmatrix} Z_1 \\ Z_2 \end{bmatrix} \in \mathbb{R}^{2n \times n}$ là một cơ sở. Vì không gian này bất biến nên $H Z = Z \Lambda$ với một ma trận thực $\Lambda$, ma trận biểu diễn $H$ trên không gian này. Vậy $\Lambda$ là ma trận Hurwitz. Viết theo khối,
$$ A Z_1 + N Z_2 = Z_1 \Lambda , \qquad -Q Z_1 - A^{\mathsf T} Z_2 = Z_2 \Lambda . $$ {#eq:lqrg-invariant-blocks}

Bước 2: một tích đối xứng. Tính đối xứng của $J H$ cho $H^{\mathsf T} J = -J H$, vì $J^{\mathsf T} = -J$. Đặt $V = Z^{\mathsf T} J Z$. Khi đó
$$ \Lambda^{\mathsf T} V = (H Z)^{\mathsf T} J Z = Z^{\mathsf T} H^{\mathsf T} J Z = -Z^{\mathsf T} J H Z = -V \Lambda . $$
Vậy $\Lambda^{\mathsf T} V + V \Lambda = 0$, và theo tính duy nhất trong @lem:lqrg-lyapunov, $V = 0$. Vì $V = Z_1^{\mathsf T} Z_2 - Z_2^{\mathsf T} Z_1$ nên ma trận $Z_1^{\mathsf T} Z_2$ đối xứng.

Bước 3: hạt nhân của $Z_1$ bất biến. Cho $w \in \mathbb{C}^n$ với $Z_1 w = 0$. Phương trình thứ nhất của @eq:lqrg-invariant-blocks cho $N Z_2 w = Z_1 \Lambda w$. Nhân với $(Z_2 w)^*$ ở bên trái và dùng bước 2:
$$ (Z_2 w)^* N (Z_2 w) = w^* Z_2^{\mathsf T} Z_1 \Lambda w = w^* Z_1^{\mathsf T} Z_2 \Lambda w = (Z_1 w)^* Z_2 \Lambda w = 0 . $$
Với một ma trận $N$ nửa xác định, điều này buộc $N Z_2 w = 0$, như ta thấy từ căn bậc hai của $N$ hoặc của $-N$. Khi đó $Z_1 \Lambda w = N Z_2 w = 0$. Vậy $\ker Z_1$ bất biến dưới $\Lambda$, và $N Z_2 w = 0$ với mỗi $w$ trong nó.

Bước 4: $Z_1$ khả nghịch. Giả sử $\ker Z_1 \ne 0$. Khi đó $\Lambda$ có một vectơ riêng $w$ trong hạt nhân này, với $\Lambda w = \lambda w$ và $\operatorname{Re} \lambda < 0$. Đặt $y = Z_2 w$. Vì $Z w = (0, y)$ và các cột của $Z$ độc lập tuyến tính nên $y \ne 0$. Phương trình thứ hai của @eq:lqrg-invariant-blocks cho $-A^{\mathsf T} y = \lambda y$, và bước 3 cho $N y = 0$. Lấy chuyển vị liên hợp: $y^* A = -\bar\lambda y^*$ và $y^* N = 0$. Vậy $y^* [\mu I - A, N] = 0$ với $\mu = -\bar\lambda$ và $\operatorname{Re} \mu > 0$. Điều này mâu thuẫn với @thm:stbz-stabilizable (b). Vậy $Z_1$ khả nghịch.

Bước 5: đồ thị. Đặt $X = Z_2 Z_1^{-1}$, một ma trận thực. Khi đó $Z = \begin{bmatrix} I \\ X \end{bmatrix} Z_1$, nên hai ma trận này có cùng không gian cột. Ma trận $X = Z_1^{-\mathsf T} (Z_1^{\mathsf T} Z_2) Z_1^{-1}$ đối xứng theo bước 2. Đặt $\Lambda' = Z_1 \Lambda Z_1^{-1}$, một ma trận Hurwitz. Khi đó $H \begin{bmatrix} I \\ X \end{bmatrix} = \begin{bmatrix} I \\ X \end{bmatrix} \Lambda'$. Hàng khối thứ nhất cho $A + N X = \Lambda'$. Hàng khối thứ hai cho $-Q - A^{\mathsf T} X = X \Lambda' = X A + X N X$, tức là @eq:lqrg-are-general.
:::

Chiều ngược lại cũng đúng. Cho $X$ là một nghiệm đối xứng của @eq:lqrg-are-general, và đặt $T = \begin{bmatrix} I & 0 \\ X & I \end{bmatrix}$. Một phép nhân trực tiếp, với @eq:lqrg-are-general cho khối dưới bên trái, cho
$$ T^{-1} H T = \begin{bmatrix} A + N X & N \\ 0 & -(A + N X)^{\mathsf T} \end{bmatrix} . $$
Vậy các trị riêng của $H$ là các trị riêng của $A + NX$ và các số đối của chúng. Nếu $A + NX$ là ma trận Hurwitz thì $H$ không có trị riêng thuần ảo, và không gian sinh bởi các cột của $\begin{bmatrix} I \\ X \end{bmatrix}$ là một không gian con bất biến mà trên đó $H$ tác động như $A + NX$. Vậy nó là không gian con ổn định.

## Khi nào có một nghiệm ổn định hóa

::: theorem thm:lqrg-hamiltonian (Sự tồn tại của nghiệm ổn định hóa) {lean="none: Mathlib chưa có các hệ điều khiển"}
Cho $A$, $B$ và $R \succ 0$ như trong @sec:lqrg-infinite, và cho $Q = C^{\mathsf T} C$ với $C \in \mathbb{R}^{p \times n}$. Khi đó @eq:lqrg-are có một nghiệm ổn định hóa khi và chỉ khi $(A, B)$ ổn định hóa được và
$$ \operatorname{rank}_{\mathbb{C}} \begin{bmatrix} A - i \omega I \\ C \end{bmatrix} = n \quad \text{với mỗi } \omega \in \mathbb{R} . $$ {#eq:lqrg-axis-rank}
Nghiệm ổn định hóa $X$ nửa xác định dương, và không gian con ổn định của ma trận $H$ của @eq:lqrg-hamiltonian là không gian sinh bởi các cột của $\begin{bmatrix} I \\ X \end{bmatrix}$.
:::

::: proof
Với $y \in \mathbb{C}^n$ ta có $y^* G y = |R^{-1/2} B^{\mathsf T} y|^2$. Vậy $y^* G = 0$ khi và chỉ khi $y^* B = 0$. Theo @thm:stbz-stabilizable (b), $(A, -G)$ ổn định hóa được khi và chỉ khi $(A, B)$ ổn định hóa được.

Chiều đảo. Cho $H$ là ma trận của @eq:lqrg-hamiltonian, tức là ma trận của bổ đề với $N = -G$. Giả sử $H z = i \omega z$ với $\omega$ thực và $z = (x, y) \ne 0$. Hai hàng khối là $A x - G y = i \omega x$ và $-C^{\mathsf T} C x - A^{\mathsf T} y = i \omega y$. Nhân hàng thứ nhất với $y^*$, và nhân chuyển vị liên hợp của hàng thứ hai với $x$:
$$ y^* A x - y^* G y = i \omega \, y^* x , \qquad -|C x|^2 - y^* A x = -i \omega \, y^* x . $$
Tổng của chúng là $-y^* G y - |Cx|^2 = 0$. Vậy $C x = 0$ và $B^{\mathsf T} y = 0$, do đó $G y = 0$. Khi đó $A x = i \omega x$ và $y^* A = i \omega y^*$. Nếu $x \ne 0$ thì điều này mâu thuẫn với @eq:lqrg-axis-rank. Nếu $x = 0$ thì $y \ne 0$ và $y^* [i \omega I - A, B] = 0$, mâu thuẫn với @thm:stbz-stabilizable (b). Vậy $H$ không có trị riêng thuần ảo, và @lem:lqrg-stable-subspace cho một ma trận đối xứng $X$ với $\operatorname{Ric}(X) = 0$ và $A - GX$ là ma trận Hurwitz.

Tính nửa xác định. Với $F = A - GX$, như trong @eq:lqrg-closed-lyapunov, $F^{\mathsf T} X + X F = -(Q + X G X)$. Ở đây $Q + XGX \succeq 0$ và $F$ là ma trận Hurwitz, nên theo @lem:lqrg-lyapunov, $X \succeq 0$.

Chiều thuận. Cho $X$ là nghiệm ổn định hóa. Khi đó $K = -R^{-1} B^{\mathsf T} X$ làm cho $A + BK$ là ma trận Hurwitz, nên $(A, B)$ ổn định hóa được. Cho $A x = i \omega x$ và $C x = 0$ với $x \ne 0$. Nhân $F^{\mathsf T} X + X F = -C^{\mathsf T} C - X G X$ với $x^*$ và $x$. Ở vế trái, $x^* (A^{\mathsf T} X + X A) x = (-i\omega + i \omega) x^* X x = 0$, nên vế trái là $-2 x^* X G X x$. Vế phải là $-x^* X G X x$. Vậy $x^* X G X x = |R^{-1/2} B^{\mathsf T} X x|^2 = 0$, và $G X x = 0$. Khi đó $F x = A x = i \omega x$, mâu thuẫn với việc $F$ là ma trận Hurwitz.
:::

Nếu $(C, A)$ cũng phát hiện được thì @thm:lqrg-detectable cho thấy ma trận $P$ của @thm:lqrg-infinite là nghiệm ổn định hóa. Không có tính phát hiện được thì hai ma trận này có thể khác nhau: với $x' = x + u$ và $C = 0$, điều kiện trên trục ảo đúng, vì $1 - i\omega \ne 0$, và nghiệm ổn định hóa là $p = 2$, trong khi $P = 0$. Một bài tập chỉ ra rằng nghiệm ổn định hóa là nghiệm lớn nhất.

::: example ex:lqrg-butterworth (Điều khiển rẻ và điều khiển đắt)
Với bộ tích phân kép, @ex:lqrg-double-hamiltonian cho các trị riêng ổn định $\rho^{-1/4} (-1 \pm i) / \sqrt2$ của $H$. Theo chiều ngược lại ở trên, chúng là các nghiệm của vòng kín tối ưu, nên đa thức đặc trưng của vòng kín là $s^2 + \sqrt2 \, \rho^{-1/4} s + \rho^{-1/2}$, như trong @ex:lqrg-double-are. Các nghiệm nằm trên hai tia xuất phát từ $0$, tạo góc $45$ độ với nửa trục thực âm, ở khoảng cách $\rho^{-1/4}$ tới $0$. Điều khiển rẻ, $\rho \to 0$, đẩy chúng ra vô cùng dọc theo các tia. Điều khiển đắt, $\rho \to \infty$, kéo chúng về $0$, tức là về các nghiệm của đối tượng điều khiển. Góc của các tia không phụ thuộc vào $\rho$. @fig:lqrg-butterworth cho thấy các nghiệm.
:::

::: figure fig:lqrg-butterworth {fig=c24-lqrg-butterworth width=0.7}
Các nghiệm của vòng kín tối ưu của bộ tích phân kép với $\rho$ từ $100$ tới $0.01$, với các chấm tại $\rho = 100, 1, 0.01$. Chúng di chuyển trên hai tia tạo góc $45$ độ với nửa trục thực âm, ở khoảng cách $\rho^{-1/4}$ tới $0$. Nửa đường tròn nét đứt có bán kính $1$.
:::

::: example ex:lqrg-broom (Cây chổi trên chiếc xe)
Lấy cây chổi của @eq:stbz-cart với trạng thái $(z, z', \theta, \theta')$, $\lambda^2 = 9.81$, $Q = \operatorname{diag}(1, 0, 1, 0)$ và $R = \rho$. Vậy $C$ có các hàng $e_1^{\mathsf T}$ và $e_3^{\mathsf T}$. Cặp $(C, A)$ quan sát được, vì $z$ và $\theta$ cùng các đạo hàm của chúng cho toàn bộ trạng thái. Chương trình của chương này tính không gian con ổn định của $H$ và $X = Z_2 Z_1^{-1}$. Theo quy ước dấu của @ex:stbz-cart-gains, các độ lợi tối ưu như sau, làm tròn tới bốn chữ số thập phân:

| $\rho$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ |
|---|---|---|---|---|
| $1$ | $1.0000$ | $2.0546$ | $30.5164$ | $9.7379$ |
| $0.01$ | $10.0000$ | $11.0190$ | $69.3655$ | $21.9154$ |

Với $\rho = 1$, các nghiệm của vòng kín là $-3.1359 \pm 0.1586 i$ và $-0.7057 \pm 0.7050 i$. Khác với các luật điều khiển của @ex:stbz-cart-gains, các độ lợi này đến từ một chi phí chứ không đến từ một cách chọn nghiệm.
:::

## Khi giả thiết nửa xác định không được thỏa mãn

@lem:lqrg-stable-subspace cần $N$ nửa xác định. Cho $A = \operatorname{diag}(-1, 1)$ và $N = Q = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Ở đây $N$ khả nghịch, nên $(A, N)$ ổn định hóa được, nhưng $N$ không xác định dấu. Các hàng của $H$ là $(-1, 0, 0, 1)$, $(0, 1, 1, 0)$, $(0, -1, 1, 0)$ và $(-1, 0, 0, -1)$. Vậy $H e_1 = -e_1 - e_4$ và $H e_4 = e_1 - e_4$. Không gian sinh bởi $e_1$ và $e_4$ bất biến, và $H$ tác động trên nó bởi $\Lambda = \begin{bmatrix} -1 & 1 \\ -1 & -1 \end{bmatrix}$, với các trị riêng $-1 \pm i$. Theo @prop:lqrg-pairs, các trị riêng còn lại là $1 \pm i$. Vậy $H$ không có trị riêng thuần ảo, và không gian con ổn định của nó là không gian sinh bởi $e_1$ và $e_4$. Khối trên $Z_1 = \operatorname{diag}(1, 0)$ của nó suy biến, nên không gian con này không phải là một đồ thị. Theo chiều ngược lại ở trên, @eq:lqrg-are-general không có nghiệm $X$ nào với $A + NX$ là ma trận Hurwitz.

::: check chk:lqrg-subspace
1. Với $x' = ax + bu$, $q > 0$ và $r > 0$, tìm trị riêng ổn định của $H$ và so sánh nó với @ex:lqrg-scalar-infinite.
2. Với $A = 0$, $B = 1$ và $Q = 0$, điều kiện nào của @thm:lqrg-hamiltonian không được thỏa mãn, và các nghiệm của @eq:lqrg-are là gì?
3. Trong bước 3 của chứng minh của @lem:lqrg-stable-subspace, ta dùng giả thiết $N$ nửa xác định ở đâu?
:::
