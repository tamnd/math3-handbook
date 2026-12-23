---
title: "Bất đẳng thức Golden-Thompson"
source: content/P8-high-dimensional-probability/07-matrix-concentration/03-mci-golden-thompson.md
source_hash: "2d402121"
translator: agent
reviewed_by: ""
---

::: theorem thm:mci-golden-thompson (Bất đẳng thức Golden-Thompson) {lean="none: không có trong Mathlib"}
Cho $A$ và $B$ là các ma trận đối xứng $n \times n$. Khi đó
$$ \operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B) . $$ {#eq:mci-golden-thompson}
:::

Đây là **bất đẳng thức Golden-Thompson**. Nếu $A$ và $B$ giao hoán thì đây là một đẳng thức (@exr:mci-commuting). Chứng minh viết mỗi hàm mũ thành tích của $q$ nhân tử bằng nhau. Khi $q$ lớn, các nhân tử này gần như giao hoán, và $(e^{A/q} e^{B/q})^q$ gần với $e^{A+B}$. Vậy chỉ cần chứng tỏ rằng vết không giảm khi ta sắp xếp lại $2q$ nhân tử.

::: lemma lem:mci-sorting (Sắp xếp các nhân tử) {lean="none: không có trong Mathlib"}
Cho $U$ và $V$ là các ma trận nửa xác định dương $n \times n$ và $q = 2^k$ với $k \ge 0$. Khi đó $\operatorname{tr}\big( (UV)^q \big) \le \operatorname{tr}(U^q V^q)$. Ngoài ra, $\lvert \operatorname{tr} Z^{2q} \rvert \le \operatorname{tr}\big( (ZZ^{\mathsf T})^q \big)$ với mọi ma trận thực $Z$ cỡ $n \times n$.
:::

::: proof
Ta dùng $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, và bất đẳng thức Cauchy-Schwarz cho các phần tử, $\lvert \operatorname{tr}(XY) \rvert \le \lVert X \rVert_F \lVert Y \rVert_F$. Gọi khẳng định thứ nhất là $a_k$ và khẳng định thứ hai là $b_k$. Với $q = 1$, khẳng định $a_0$ là một đẳng thức, còn $b_0$ là $\lvert \operatorname{tr}(ZZ) \rvert \le \lVert Z \rVert_F^2$. Cho $k \ge 1$, và giả sử $a_j$ và $b_j$ đúng với mọi $j < k$.

Để chứng minh $b_k$, đặt $W = Z^2$ và $r = q/2$. Khi đó $b_{k-1}$ cho $\lvert \operatorname{tr} Z^{2q} \rvert = \lvert \operatorname{tr} W^{2r} \rvert \le \operatorname{tr}\big( (WW^{\mathsf T})^r \big)$. Trong $(WW^{\mathsf T})^r = (Z Z Z^{\mathsf T} Z^{\mathsf T})^r$, ta chuyển nhân tử $Z$ đầu tiên về cuối. Với $U = ZZ^{\mathsf T}$ và $V = Z^{\mathsf T} Z$, khẳng định $a_{k-1}$ và bất đẳng thức Cauchy-Schwarz cho
$$ \operatorname{tr}\big( (UV)^r \big) \le \operatorname{tr}(U^r V^r) \le \lVert U^r \rVert_F \lVert V^r \rVert_F = \big( \operatorname{tr} U^{q} \big)^{1/2} \big( \operatorname{tr} V^{q} \big)^{1/2} = \operatorname{tr}\big( (ZZ^{\mathsf T})^q \big) , $$
vì $\operatorname{tr} V^q = \operatorname{tr} U^q$, cũng nhờ một phép chuyển nhân tử đầu về cuối.

Để chứng minh $a_k$, đặt $Z = UV$. Theo $b_{k-1}$, ta có $\operatorname{tr}\big( (UV)^q \big) \le \operatorname{tr}\big( (UV^2U)^{q/2} \big) = \operatorname{tr}\big( (U^2 V^2)^{q/2} \big)$. Áp dụng $a_{k-1}$ cho $U^2$ và $V^2$, ta thấy số này không vượt quá $\operatorname{tr}(U^q V^q)$.
:::

::: proof (Chứng minh của @thm:mci-golden-thompson)
Đặt $q = 2^k$, $U = e^{A/q}$ và $V = e^{B/q}$. Khi đó $U^q = e^A$ và $V^q = e^B$, và @lem:mci-sorting cho
$$ \operatorname{tr}\big( (e^{A/q} e^{B/q})^q \big) \le \operatorname{tr}(e^A e^B) . $$
Còn phải chứng tỏ rằng $(UV)^q \to e^{A+B}$ khi $q \to \infty$. Đặt $E = e^{(A+B)/q}$ và $a = \lVert A \rVert + \lVert B \rVert$. Theo chuỗi mũ, cả $E$ và $UV$ đều bằng $I + (A + B)/q$, sai khác các số hạng cỡ $q^{-2}$, nên $\lVert E - UV \rVert \le K/q^2$ với một số $K$ không phụ thuộc vào $q$. Chuẩn của $E$ và chuẩn của $UV$ không vượt quá $e^{a/q}$. Bây giờ ta thay lần lượt từng nhân tử:
$$ \lVert E^q - (UV)^q \rVert = \Big\lVert \sum_{j=0}^{q-1} E^j (E - UV) (UV)^{q-1-j} \Big\rVert \le q \, e^a \, \frac{K}{q^2} \to 0 . $$
Vết là một hàm liên tục của ma trận.
:::

@fig:mci-golden vẽ cả hai vế với các ma trận của @ex:mci-two-traces. Ở đây $\operatorname{tr}(e^{sA} e^{sB}) = 2 \cosh^2 s$ và $\operatorname{tr} e^{s(A+B)} = 2 \cosh(\sqrt2 s)$. Hai chuỗi trùng nhau đến số hạng $s^3$, và hiệu của chúng bắt đầu bằng $\frac13 s^4$.

::: figure fig:mci-golden {fig=p8-mci-golden width=0.85}
Vết của $e^{sA} e^{sB}$, nét đứt, và vết của $e^{s(A+B)}$, nét liền, theo $s$, với các ma trận của @ex:mci-two-traces.
:::

::: example ex:mci-three (Ba ma trận)
Bất đẳng thức $\operatorname{tr} e^{A+B+C} \le \lvert \operatorname{tr}(e^A e^B e^C) \rvert$ là sai. Ba ma trận
$$ A = s \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix} , \qquad B, C = \frac s2 \begin{bmatrix} -1 & \pm\sqrt3 \\ \pm\sqrt3 & 1 \end{bmatrix} $$
có tổng bằng $0$, nên $\operatorname{tr} e^{A+B+C} = 2$ với mọi $s$. Với $\sinh s = \sqrt2$, tức là $s = 1.146$, vết của $e^A e^B e^C$ bằng $0$ (@exr:mci-three).
:::

Vậy không thể áp dụng @eq:mci-golden-thompson cho cả $N$ số hạng trong một bước. Mỗi lần dùng, bất đẳng thức này chỉ tách ra một số hạng.

::: check chk:mci-golden-thompson
1. Với $A$ và $B$ đối xứng, $\operatorname{tr}(e^A e^B)$ có luôn dương không?
2. Hãy chứng tỏ rằng $\operatorname{tr}\big( (UV)^2 \big) \le \operatorname{tr}(U^2 V^2)$ với $U$ và $V$ đối xứng, bằng cách tính $\lVert UV - VU \rVert_F^2$.
3. Bước nào trong chứng minh của @lem:mci-sorting dùng giả thiết $q$ là một lũy thừa của $2$?
:::
