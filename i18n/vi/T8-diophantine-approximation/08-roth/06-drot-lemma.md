---
title: "Bổ đề Roth"
source: content/T8-diophantine-approximation/08-roth/06-drot-lemma.md
source_hash: "f45a8058"
translator: agent
reviewed_by: ""
---

Bước 3 của kế hoạch phải chứng tỏ rằng một đa thức nguyên với các hệ số không quá lớn có chỉ số nhỏ tại một điểm hữu tỉ có các mẫu số lớn. Với một biến, đó là bổ đề Gauss, và với hai biến, Chương 7 dùng một định thức của các đạo hàm (@lem:dsie-nonvanishing). Với $m$ biến, Roth dùng các định thức với các đạo hàm hỗn hợp, và một phép quy nạp theo $m$.

## Định thức Wronski suy rộng

Cho $K$ là một trường có đặc số $0$, và cho $\varphi_1, \dots, \varphi_l \in K[x_1, \dots, x_k]$.

::: definition def:drot-wronskian (Định thức Wronski suy rộng)
Cho $J_1, \dots, J_l$ là các đa chỉ số trong $\mathbb{Z}_{\geq0}^k$ sao cho $\lvert J_i\rvert \leq i - 1$ với mỗi $i$. **Định thức Wronski suy rộng** của $\varphi_1, \dots, \varphi_l$ ứng với $J_1, \dots, J_l$ là định thức
$$ \det\bigl(\partial_{J_i}\varphi_\nu\bigr)_{1\leq i,\nu\leq l} . $$ {#eq:drot-wronskian}
:::

Với $k = 1$ và $J_i = i - 1$, đây là định thức Wronski của một biến, sai khác một thừa số hằng khác không do các đạo hàm chia. Với nhiều biến, có nhiều [[generalized-wronskian|định thức Wronski suy rộng]].

::: example ex:drot-wronskian-xy (Các đa thức 1, x và y)
Cho $k = 2$ và $(\varphi_1, \varphi_2, \varphi_3) = (1, x, y)$. Với $J_1 = (0, 0)$, $J_2 = (1, 0)$ và $J_3 = (0, 1)$, các hàng là $(1, x, y)$, $(0, 1, 0)$ và $(0, 0, 1)$, và định thức là $1 \neq 0$. Với $J_2 = (1, 0)$ và $J_3 = (2, 0)$, hàng cuối là $0$, và định thức cũng vậy.
:::

::: lemma lem:drot-wronskian (Định thức Wronski kiểm tra tính độc lập) {lean="none: Mathlib has only Polynomial.wronskian for two polynomials"}
Cho $K$ có đặc số $0$, và cho $\varphi_1, \dots, \varphi_l \in K[x_1, \dots, x_k]$. Khi đó $\varphi_1, \dots, \varphi_l$ độc lập tuyến tính trên $K$ khi và chỉ khi ít nhất một trong các định thức Wronski suy rộng của chúng khác $0$.
:::

Bổ đề Roth dùng chiều “độc lập suy ra có một định thức Wronski khác không”. Ta chứng minh cả hai chiều.

::: proof
*Phụ thuộc cho định thức bằng không.* Cho $\sum_\nu c_\nu\varphi_\nu = 0$ với các hằng số $c_\nu \in K$, không phải tất cả đều bằng $0$. Áp dụng $\partial_J$, ta được $\sum_\nu c_\nu\partial_J\varphi_\nu = 0$ với mọi $J$. Vậy các cột trong @eq:drot-wronskian thỏa mãn hệ thức này, và mỗi định thức bằng $0$.

*Độc lập cho một định thức khác không.* Đặt $F = K(x_1, \dots, x_k)$ và $\Phi = (\varphi_1, \dots, \varphi_l) \in F^l$. Viết $\partial_J\Phi$ cho vectơ gồm các $\partial_J\varphi_\nu$, và $D_h = \partial/\partial x_h$, một phép lấy đạo hàm của $F$. Với $s \geq 0$, gọi $W_s \subseteq F^l$ là không gian sinh trên $F$ bởi các vectơ $\partial_J\Phi$ với $\lvert J\rvert \leq s$.

*Bước 1: dãy các không gian.* Ta có $D_h\partial_J = (j_h + 1)\partial_{J+e_h}$, trong đó $e_h$ là vectơ đơn vị thứ $h$. Giả sử $W_{s+1} = W_s$. Cho $\lvert J\rvert = s + 2$, và viết $J = J' + e_h$ với $\lvert J'\rvert = s + 1$. Khi đó $\partial_{J'}\Phi = \sum_Ig_I\partial_I\Phi$ với $g_I \in F$ và $\lvert I\rvert \leq s$, và
$$ (j'_h + 1)\,\partial_J\Phi = D_h\partial_{J'}\Phi = \sum_I(D_hg_I)\,\partial_I\Phi + \sum_Ig_I\,(i_h + 1)\,\partial_{I+e_h}\Phi . $$
Tổng thứ nhất thuộc $W_s$, tổng thứ hai thuộc $W_{s+1} = W_s$. Vì $j'_h + 1 \neq 0$ trong $K$, ta được $\partial_J\Phi \in W_s$. Vậy $W_{s+2} = W_{s+1}$: dãy $W_0 \subseteq W_1 \subseteq \dots$ là hằng kể từ $s$ đầu tiên mà tại đó nó không tăng. Vì $\dim W_0 = 1$, ta có $\dim W_s \geq s + 1$ cho đến khi dãy dừng. Gọi $W$ là không gian cuối cùng, tức là không gian sinh bởi mọi $\partial_J\Phi$.

*Bước 2: $W = F^l$.* Giả sử điều này sai. Khi đó không gian $V$ gồm mọi $g \in F^l$ thỏa mãn $\sum_\nu g_\nu\partial_J\varphi_\nu = 0$ cho mọi $J$ là một không gian khác $0$. Nó đóng đối với mỗi $D_h$. Thật vậy, áp dụng $D_h$ vào hệ thức cho $J$ và dùng hệ thức cho $J + e_h$, ta được $\sum_\nu(D_hg_\nu)\,\partial_J\varphi_\nu = -\sum_\nu g_\nu\,(j_h + 1)\,\partial_{J+e_h}\varphi_\nu = 0$. Chọn $g \in V$, $g \neq 0$, có số tọa độ khác không nhỏ nhất, và chia nó cho một trong các tọa độ đó, để $g_\mu = 1$. Khi đó $D_hg \in V$ có tọa độ $D_h1 = 0$ tại $\mu$, và chỉ có tọa độ khác không ở những chỗ mà $g$ cũng có. Theo cách chọn $g$, $D_hg = 0$ với mọi $h$.

*Bước 3: các hằng số.* Một hàm hữu tỉ $g_\nu \in F$ thỏa mãn $D_hg_\nu = 0$ với mọi $h$ thì thuộc $K$. Để thấy điều này, viết $L = K(x_2, \dots, x_k)$, nên $F = L(x_1)$, và $g_\nu = u/v$ với $u, v \in L[x_1]$ nguyên tố cùng nhau, $v$ monic. Khi đó $D_1u\cdot v = u\cdot D_1v$, nên $v$ là ước của $u\,D_1v$, và do đó là ước của $D_1v$. Vì $D_1v$ có bậc nhỏ hơn, $D_1v = 0$, và trong đặc số $0$ điều này cho $v = 1$. Khi đó $D_1u = 0$, và $u \in L$ theo cùng cách. Vậy $g_\nu \in K(x_2, \dots, x_k)$, và ta tiếp tục với $x_2$ trong trường này. Sau $k$ bước, $g_\nu \in K$.

Vậy $g \in K^l$ khác $0$, và hệ thức của nó với $J = 0$ là $\sum_\nu g_\nu\varphi_\nu = 0$. Điều này mâu thuẫn với tính độc lập. Do đó $W = F^l$.

*Bước 4: cách chọn các hàng.* Lấy $J_1 = 0$. Với $s = 1, 2, \dots$, nối thêm vào danh sách các đa chỉ số $J$ với $\lvert J\rvert = s$ sao cho các $\partial_J\Phi$ của danh sách lập thành một cơ sở của $W_s$. Làm được như vậy vì $W_s$ được sinh bởi $W_{s-1}$ và các $\partial_J\Phi$ với $\lvert J\rvert = s$. Danh sách kết thúc với $l$ phần tử, vì $W = F^l$. Nếu $J_i$ có cấp $s \geq 1$, thì nó được thêm vào sau một cơ sở của $W_{s-1}$, nên $i > \dim W_{s-1} \geq s$. Do đó $\lvert J_i\rvert \leq i - 1$. Các vectơ $\partial_{J_1}\Phi, \dots, \partial_{J_l}\Phi$ là một cơ sở của $F^l$, nên định thức của chúng khác $0$.
:::

Với một biến, chứng minh chọn $J_i = i - 1$, nên định thức Wronski thông thường của các đa thức độc lập khác $0$. Bước 1 và bước 3 đã dùng đặc số $0$, và trong đặc số $p$ bổ đề không còn đúng (@exr:drot-char-p).

## Phát biểu

Ta theo chứng minh trong sách của Schmidt [@schmidt1980, Chapter V], với các hằng số của riêng ta.

::: theorem thm:drot-roth-lemma (Bổ đề Roth) {lean="none: Mathlib has no generalized Wronskians"}
Cho $m \geq 1$, cho $\omega$ là một số thực, cho $d_1, \dots, d_m$ là các số nguyên dương, và cho $p_1/q_1, \dots, p_m/q_m$ là các phân số tối giản với $q_h \geq 1$. Cho $P \in \mathbb{Z}[x_1, \dots, x_m]$, $P \neq 0$, có bậc không quá $d_h$ theo $x_h$. Giả sử

1. $0 < \omega \leq 10^{-2^{m-1}}$;
2. $d_{h+1} \leq \omega d_h$ với $1 \leq h < m$;
3. $q_h^{d_h} \geq q_1^{d_1}$ với $1 \leq h \leq m$, và $q_1^\omega \geq 64$;
4. $H(P) \leq q_1^{\omega d_1}$.

Khi đó chỉ số của $P$ tại $r = (p_1/q_1, \dots, p_m/q_m)$ với các trọng số $1/d_1, \dots, 1/d_m$ thỏa mãn
$$ \operatorname{ind}P \leq 10\,\omega^{2^{1-m}} . $$ {#eq:drot-roth-lemma}
:::

Đây là **bổ đề Roth**. Theo giả thiết 1, vế phải của @eq:drot-roth-lemma không quá $1$. Không thể bỏ giả thiết 2, tức là các bậc giảm nhanh: $(x_1 - x_2)^d$ với $d_1 = d_2 = d$ có chỉ số $1$ tại $(\frac pq, \frac pq)$ và có các hệ số nhỏ (@exr:drot-decreasing-degrees).

## Chứng minh

Chứng minh dùng quy nạp theo $m$, và @fig:drot-induction cho thấy một bước.

::: figure fig:drot-induction {fig=t8-drot-induction width=0.95}
Bước quy nạp trong bổ đề Roth. Định thức Wronski $W$ của phép tách $P$ là một tích $U(x_1, \dots, x_{m-1})V(x_m)$, sai khác một hằng số. Bổ đề cho $m - 1$ chặn chỉ số của $U$, và bổ đề Gauss chặn chỉ số của $V$. Chỉ số của $P$ cho một cận dưới của chỉ số của $W$.
:::

::: proof
*Trường hợp $m = 1$.* Gọi $k$ là cấp của không điểm của $P$ tại $p_1/q_1$, nên $\operatorname{ind}P = k/d_1$. Đa thức $(q_1x - p_1)^k$ là ước của $P$ trong $\mathbb{Q}[x]$. Nó là nguyên bản, vì $\gcd(p_1, q_1) = 1$ và lũy thừa của một đa thức nguyên bản là nguyên bản (@thm:pring-gauss-lemma). Vậy nó là ước của $P$ trong $\mathbb{Z}[x]$ (@lem:pring-divides-primitive), và $q_1^k$ là ước của hệ số cao nhất của $P$. Do đó $q_1^k \leq H(P) \leq q_1^{\omega d_1}$. Vì $q_1 \geq 64^{1/\omega} > 1$, ta được $k \leq \omega d_1$, và $\operatorname{ind}P \leq \omega \leq 10\omega$.

*Bước quy nạp.* Cho $m \geq 2$, và giả sử bổ đề đúng với $m - 1$ biến. Đặt $\theta = \operatorname{ind}P$ tại $r$. Viết $x' = (x_1, \dots, x_{m-1})$, $D = d_1 + \dots + d_m$, và $\partial_m^{(k)}$ cho đạo hàm chia cấp $k$ theo $x_m$.

*Bước 1: phép tách.* Viết $P = \sum_{k=0}^{d_m}P_k(x')x_m^k$. Gọi $l$ là số chiều của không gian sinh trên $\mathbb{Q}$ bởi $P_0, \dots, P_{d_m}$, và chọn một cơ sở $\varphi_1, \dots, \varphi_l$ trong số các $P_k$. Mỗi $P_k$ là một tổ hợp hữu tỉ $\sum_\nu b_{k\nu}\varphi_\nu$, và
$$ P = \sum_{\nu=1}^l\varphi_\nu(x')\,\psi_\nu(x_m), \qquad \psi_\nu = \sum_{k=0}^{d_m}b_{k\nu}x_m^k . $$ {#eq:drot-split}
Ở đây $1 \leq l \leq d_m + 1$, các $\varphi_\nu$ có hệ số nguyên và có bậc không quá $d_h$ theo $x_h$, và chúng độc lập trên $\mathbb{Q}$. Ma trận $(b_{k\nu})$ có hạng $l$, vì các $P_k$ sinh ra một không gian $l$ chiều, nên các $\psi_\nu$ cũng độc lập.

*Bước 2: định thức Wronski.* Theo @lem:drot-wronskian, có các đa chỉ số $J_1, \dots, J_l$ trong $m - 1$ biến với $\lvert J_i\rvert \leq i - 1$ và $U_0 = \det\bigl(\partial_{J_i}\varphi_\nu\bigr)_{i,\nu} \neq 0$. Với một biến, ta có $V_0 = \det\bigl(\partial_m^{(k-1)}\psi_\nu\bigr)_{\nu,k} \neq 0$. Đặt
$$ W = \det\bigl(\partial_{J_i}\partial_m^{(k-1)}P\bigr)_{1\leq i,k\leq l} . $$ {#eq:drot-w}
Theo @eq:drot-split, ma trận này là tích của hai ma trận kia, và $W = U_0V_0 \neq 0$.

*Bước 3: các nhân tử nguyên.* Ta có $W \in \mathbb{Z}[x]$. Viết $U_0 = uU$ và $V_0 = vV$ với $u, v$ hữu tỉ và $U \in \mathbb{Z}[x']$, $V \in \mathbb{Z}[x_m]$ nguyên bản, tức là có các hệ số nguyên nguyên tố cùng nhau. Các hệ số của $UV$ là các tích của một hệ số của $U$ và một hệ số của $V$, vì hai đa thức này không có biến chung. Một số nguyên tố là ước của mọi tích này thì là ước của mọi hệ số của $U$ hoặc của mọi hệ số của $V$. Vậy $UV$ là nguyên bản. Vì $W = uv\,UV$ có hệ số nguyên, $uv$ là một số nguyên khác không. Do đó $H(U)\,H(V) = H(UV) \leq H(W)$.

*Bước 4: độ lớn của $W$.* Mỗi phần tử của @eq:drot-w có bậc không quá $d_h$ theo $x_h$, nên có không quá $2^D$ đơn thức. Các hệ số của nó không quá $2^DH(P)$, theo hệ quả thứ hai của @eq:drot-divided-monomial. Với các đa thức $A$ và $B$, ta có $H(AB) \leq aH(A)H(B)$ nếu $A$ có $a$ đơn thức. Vậy mỗi tích trong $l!$ tích của định thức có các hệ số không quá $2^{D(l-1)}(2^DH(P))^l$. Với $l! \leq l^l \leq (d_m + 1)^l \leq 2^{Dl}$,
$$ H(W) \leq l!\,2^{D(l-1)}\,2^{Dl}H(P)^l \leq \bigl(8^DH(P)\bigr)^l . $$
Theo giả thiết 2, $D \leq d_1(1 + \omega + \omega^2 + \dots) \leq 2d_1$, nên $8^D \leq 64^{d_1} \leq q_1^{\omega d_1}$ theo giả thiết 3. Cùng với giả thiết 4, $H(W) \leq q_1^{2\omega ld_1}$.

*Bước 5: chỉ số của $U$, bằng quy nạp.* Đa thức $U \neq 0$ có hệ số nguyên và có bậc không quá $ld_h$ theo $x_h$ với $h < m$. Thật vậy, mỗi phần tử của $U_0$ có bậc không quá $d_h$. Ta áp dụng bổ đề cho $m - 1$ biến. Các bậc là $d'_h = ld_h$, số là $\omega' = 2\omega$, và các phân số là $p_1/q_1, \dots, p_{m-1}/q_{m-1}$. Các giả thiết của nó đúng:

1. $\omega' \leq 2\cdot10^{-2^{m-1}} \leq 10^{-2^{m-2}}$, vì $2 \leq 10^{2^{m-2}}$;
2. $d'_{h+1} \leq \omega ld_h \leq \omega'd'_h$;
3. $q_h^{d'_h} = (q_h^{d_h})^l \geq (q_1^{d_1})^l = q_1^{d'_1}$, và $q_1^{\omega'} \geq q_1^\omega \geq 64$;
4. $H(U) \leq H(W) \leq q_1^{2\omega ld_1} = q_1^{\omega'd'_1}$, theo bước 3 và bước 4.

Vậy chỉ số của $U$ với các trọng số $1/(ld_h)$ không quá $10(2\omega)^{2^{2-m}}$. Với các trọng số $1/d_h$, mọi trọng số lớn gấp $l$ lần, và $\operatorname{ind}U \leq 10\,l\,(2\omega)^{2^{2-m}}$.

*Bước 6: chỉ số của $V$.* Đa thức $V \in \mathbb{Z}[x_m]$ khác $0$. Gọi $k$ là cấp của không điểm của nó tại $p_m/q_m$. Như trong trường hợp $m = 1$, $q_m^k \leq H(V) \leq q_1^{2\omega ld_1} \leq q_m^{2\omega ld_m}$, theo bước 3, bước 4 và giả thiết 3. Vậy $k \leq 2\omega ld_m$, và với trọng số $1/d_m$, ta được $\operatorname{ind}V \leq 2\omega l$.

*Bước 7: một cận dưới của chỉ số của $W$.* Các bậc giảm dần, nên $d_h \geq d_{m-1}$ với $h < m$, và trọng số của $J_i$ không quá $\lvert J_i\rvert/d_{m-1} \leq (i - 1)/d_{m-1}$. Theo quy tắc 3 của @prop:drot-index-rules, phần tử $(i, k)$ của @eq:drot-w có chỉ số ít nhất $\max(0, \theta - \frac{k-1}{d_m}) - \frac{i-1}{d_{m-1}}$. Một hạng tử của định thức lấy một phần tử từ mỗi hàng và mỗi cột. Theo quy tắc 1 và quy tắc 2,
$$ \operatorname{ind}W \geq \sum_{k=0}^{l-1}\max\Bigl(0, \theta - \frac k{d_m}\Bigr) - \frac{l(l-1)}{2d_{m-1}} . $$
Hạng tử cuối không quá $\frac{l\,d_m}{2d_{m-1}} \leq \frac{l\omega}2$, vì $l - 1 \leq d_m \leq \omega d_{m-1}$. Ta có thể giả sử $\theta > 0$, vì với $\theta = 0$ thì không có gì phải chứng minh. Đặt $d = d_m$. Với tổng $s$ ở trên, có hai trường hợp. Nếu $\theta d \geq l - 1$, thì mọi hạng tử là $\theta - k/d$, và $s = l\theta - \frac{l(l-1)}{2d} \geq \frac{l\theta}2$. Nếu $\theta d < l - 1$, đặt $K = \lfloor\theta d\rfloor$. Các hạng tử khác không có $k \leq K$, và $s = (K + 1)(\theta - \frac K{2d}) \geq (K + 1)\frac\theta2 > \frac{\theta^2d}2 \geq \frac{l\theta^2}4$, vì $K \leq \theta d < K + 1$ và $l \leq d + 1 \leq 2d$. Trong cả hai trường hợp, $s \geq \frac l4\min(\theta, \theta^2)$, và
$$ \operatorname{ind}W \geq \frac l4\min(\theta, \theta^2) - \frac{l\omega}2 . $$ {#eq:drot-ind-w}

*Bước 8: kết thúc.* Theo quy tắc 2, $\operatorname{ind}W = \operatorname{ind}U + \operatorname{ind}V$, vì $uv$ là một hằng số khác không. Từ bước 5, bước 6 và @eq:drot-ind-w, sau khi chia cho $\frac l4$,
$$ \min(\theta, \theta^2) \leq 40\,(2\omega)^{2^{2-m}} + 8\omega + 2\omega \leq 80\,\omega^{2^{2-m}} + 10\,\omega^{2^{2-m}} = 90\,\omega^{2^{2-m}} . $$
Ở đây $2^{2^{2-m}} \leq 2$, và $\omega \leq \omega^{2^{2-m}}$ vì $\omega < 1$ và $2^{2-m} \leq 1$. Theo giả thiết 1, $\omega^{2^{2-m}} = (\omega^{2^{1-m}})^2 \leq \frac1{100}$, nên vế phải không quá $0.9$. Nếu $\theta \geq 1$, thì vế trái sẽ là $\theta \geq 1$. Vậy $\theta < 1$, vế trái là $\theta^2$, và $\theta \leq \sqrt{90}\,\omega^{2^{1-m}} < 10\,\omega^{2^{1-m}}$. Đây là @eq:drot-roth-lemma cho $m$ biến.
:::

Mỗi bước kết thúc bằng một phép lấy căn bậc hai, và điều này buộc $\omega$ phải nhỏ như trong giả thiết 1. Với $m = 139$, giá trị mà bổ đề đếm cho với một số bậc hai và $\varepsilon = \frac1{10}$, cận đó là $10^{-2^{138}}$. Mục 8.7 dùng bổ đề đếm với $\frac\varepsilon{12}$, nên $m$ ở đó còn lớn hơn nhiều. Vậy chứng minh cần những phân số vượt xa mọi phép tính.

::: check chk:drot-lemma
1. Tìm một định thức Wronski suy rộng khác không của $1$, $x$ và $x^2 + y$ trong $\mathbb{Q}[x, y]$.
2. Trong bước 1, cho $P = x_1x_2 + x_1 + 2x_2 + 2$. Tìm $l$, các $\varphi_\nu$ và các $\psi_\nu$.
3. Với $m = 2$, giả thiết 1 cho phép $\omega$ lớn nhất là bao nhiêu, và @eq:drot-roth-lemma cho điều gì với số đó?
:::
