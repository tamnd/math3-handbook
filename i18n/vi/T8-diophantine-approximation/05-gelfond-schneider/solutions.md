---
title: "Lời giải"
source: content/T8-diophantine-approximation/05-gelfond-schneider/solutions.md
source_hash: "c034a8c8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dgsc-opening
1. Các giá trị là $e^{2\pi ik\sqrt2}$ với $k \in \mathbb{Z}$. Với $k = 0$, giá trị là $1$. Với $k \neq 0$, giá trị siêu việt theo @prop:dgsc-logarithms.
2. Có, vì $\sqrt3 \neq 0, 1$ là số đại số, và $1/\sqrt3$ là số đại số vô tỉ. Nhưng $8^{\log_23} = 27$. Ở đây, số mũ siêu việt, và định lý không áp dụng được.
3. Có. Cơ số $i$ là số đại số khác $0$ và $1$, và $\sqrt[3]{2}$ là số đại số vô tỉ. Định lý nói về mọi giá trị.
:::

::: answer chk:dgsc-sizes
1. Các liên hợp là $\pm\sqrt2/6$, nên nhà là $\sqrt2/6 = 0.23570\ldots$. Số $m\sqrt2/6$ là một nghiệm của $x^2 - m^2/18$. Vậy $18$ phải là ước của $m^2$, và số $m$ nhỏ nhất như vậy là $6$.
2. Ở đây $d = 2$, mẫu số là $1$ và nhà là $(1 + \sqrt2)^{10} = 6725.99985\ldots$. Cận là $1/\operatorname{house}(x)$, và $x = (\sqrt2 - 1)^{10}$ bằng đúng cận này. Bất đẳng thức trở thành đẳng thức với liên hợp nhỏ hơn của một phần tử khả nghịch bậc hai.
3. Tích là $1$, với mẫu số $1$. Các mẫu số của $\sqrt2$ và $\sqrt2/2$ là $1$ và $2$. Vậy tích của các mẫu số là $2$. Ta chỉ có tính chia hết.
:::

::: answer chk:dgsc-siegel
1. Có một nghiệm với $\lvert x\rvert_\infty \leq (3 \cdot 100)^{1/2} = 17.3\ldots$, tức là với các tọa độ có giá trị tuyệt đối không quá $17$.
2. Nghiệm là hiệu của hai điểm của hộp. Với hộp thứ nhất, các tọa độ của nó không quá $B$, và với hộp thứ hai, ta chỉ biết chúng không quá $2B$.
3. Ta có $S = \begin{pmatrix} 1 & \sqrt2 \\ 1 & -\sqrt2 \end{pmatrix}$, và $S^{-1}$ có các hàng $(\frac12, \frac12)$ và $(\frac{1}{2\sqrt2}, -\frac{1}{2\sqrt2})$. Các tổng của các giá trị tuyệt đối là $1$ và $\frac{1}{\sqrt2}$. Vậy $c_0 = 1$, $W = \sqrt2$ và $c_K = 2\sqrt2$.
:::

::: answer chk:dgsc-real
1. Các bậc là $2$, $1$ và $0$, nên $D = 3 + 2 + 1 = 6$. Có không quá $5$ không điểm thực, tính cả bội.
2. Trong @lem:dgsc-nonzero. Phép đếm không điểm chỉ đúng cho các hàm thực với các số mũ thực $j\log\alpha$, và cho các điểm thực $s + t\beta$.
3. Khi đó $L = S^2$ và $T_1S = S^2$. Cái lợi $L/2$ và cái giá $eT_1R\lvert\log\alpha\rvert$ có cùng cấp $S^2$, và các hằng số của các cái giá có thể lớn hơn $\frac12$.
:::

::: answer chk:dgsc-gelfond
1. Ta có $m = 6$, $q = 36$, $n = 108$. Có $mn = 648$ phương trình và $q^2 = 1296$ ẩn.
2. Các hệ số phải thuộc một trường số, để ta có thể nhân với một mẫu số và dùng @cor:dgsc-siegel-number-field. Số $\lambda$ siêu việt.
3. Các số mũ $a + \frac b2$ bằng nhau với $(1, 3)$ và $(2, 1)$, và cũng bằng nhau với $(2, 3)$ và $(3, 1)$. Các giá trị là $\frac52$ và $\frac72$.
:::

::: answer chk:dgsc-proof
1. Ở cận trên. Ở đó, cả $m$ điểm phải là không điểm cấp ít nhất $r$, để $T$ là hàm nguyên.
2. Thừa số $r^{-mr/2}$ đến từ khoảng cách $mr/q$, và khoảng cách này tăng theo $r$. Trên một đường tròn cố định, mỗi thương bị chặn bởi một hằng số, và ta sẽ chỉ được $C^{-r}$. Thừa số này không thắng được $r!$.
3. Cận dưới có số mũ $0$, và cận trên có số mũ $-\frac12$. Với $d = 1$, số $\beta$ thuộc $\mathbb{Q}$, và giả thiết loại trừ điều này.
:::

::: answer chk:dgsc-consequences
1. Số $\log_49 = \log3/\log2$ vô tỉ do sự phân tích duy nhất, nên nó siêu việt. Số $\log_927 = \frac32$ thì không.
2. Lấy $\lambda = i\pi$ và $\beta = -i\sqrt3$. Khi đó $\beta\lambda = \pi\sqrt3$, và $\beta$ là số đại số không hữu tỉ.
3. Các góc là $\frac\pi4$, $\frac\pi4$ và $\frac\pi2$. Mọi thương đều hữu tỉ.
:::

::: answer chk:dgsc-six
1. Số $\pi$ vô tỉ. Lấy $x = (1, \pi)$ và $y = (\log2, \log3, \log5)$. Các số $2, 3, 5$ là số đại số, nên một trong ba số còn lại không phải là số đại số.
2. Vì $t$ vô tỉ và $2^t$ là số nguyên, ít nhất một trong hai số $3^t$ và $5^t$ siêu việt. Định lý không nói đó là số nào.
3. Sáu số là $2, 4, 8, 3, 9, 27$, và tất cả là số nguyên. Các $y_j$ là bội của $\log2$, nên chúng phụ thuộc tuyến tính trên $\mathbb{Q}$.
:::

## Bài tập

::: solution exr:dgsc-i-to-i
Các lôgarit của $i$ là $\lambda = i\pi(\frac12 + 2k)$ với $k \in \mathbb{Z}$. Vậy các giá trị của $i^i$ là $e^{i\lambda} = e^{-\pi(\frac12 + 2k)}$, và đây là các số thực. Giá trị với $k = 0$ là $0.20787\ldots$. Cơ số $i$ là số đại số khác $0$ và $1$, và số mũ $i$ là số đại số không hữu tỉ. Vậy mọi giá trị đều siêu việt theo @thm:dgsc-main.
:::

::: solution exr:dgsc-house-sum
Các liên hợp của $\sqrt2 + \sqrt3$ là $\pm\sqrt2 \pm \sqrt3$ với cả bốn cách chọn dấu, nên nhà là $\sqrt2 + \sqrt3$. Số thứ hai là $1$, với nhà bằng $1$.

Với bất đẳng thức, ta viết $x = (x + y) + (-y)$. Các liên hợp của $-y$ là số đối của các liên hợp của $y$, nên $\operatorname{house}(-y) = \operatorname{house}(y)$. Theo @lem:dgsc-sizes, $\operatorname{house}(x) \leq \operatorname{house}(x + y) + \operatorname{house}(y)$.
:::

::: solution exr:dgsc-siegel-sharp
Các số $A$ và $A - 1$ nguyên tố cùng nhau. Từ $Ax_1 = (A-1)x_2$, suy ra $A$ là ước của $x_2$. Nếu $x_2 = 0$, thì $x_1 = 0$. Vậy với $x \neq 0$, ta có $\lvert x_2\rvert \geq A$. Nghiệm $(A - 1, A)$ có $\lvert x\rvert_\infty = A$. Bổ đề với $N = 2$ và $M = 1$ cho cận $2A$. Vậy với các phương trình này, cận đó lớn hơn giá trị đúng không quá $2$ lần.
:::

::: solution exr:dgsc-tower
Với cơ số dương và số mũ thực, ta có $(u^v)^w = u^{vw}$. Vậy số này là $\sqrt2^{\,2} = 2$. Không có mâu thuẫn. Cơ số $\sqrt2^{\sqrt2}$ siêu việt, nên giả thiết của định lý không được thỏa mãn. Phép tính cho thấy rằng một lũy thừa của một số siêu việt với số mũ đại số vô tỉ có thể là số đại số.
:::

::: solution exr:dgsc-log-elementary
Nếu $\log3/\log2 = p/q$ với các số nguyên dương, thì $3^q = 2^p$. Vế trái lẻ và vế phải chẵn.

Cho $\log a/\log b = p/q$ với $p, q \geq 1$ nguyên tố cùng nhau. Khi đó $a^q = b^p$. Với mỗi số nguyên tố $\ell$, gọi $u$ và $v$ là số mũ của $\ell$ trong $a$ và $b$. Ta có $qu = pv$, nên $p$ là ước của $u$ và $q$ là ước của $v$, và $u/p = v/q$. Do đó $a = g^p$ và $b = g^q$ với cùng một số nguyên $g \geq 2$. Ngược lại, các số như vậy cho $p/q$. Vậy thương hữu tỉ khi và chỉ khi $a$ và $b$ là lũy thừa của cùng một số nguyên. Trong mọi trường hợp khác, nó siêu việt theo @cor:dgsc-quotient.
:::

::: solution exr:dgsc-two-logarithms
Giả sử $\beta_1\lambda_1 + \beta_2\lambda_2 = 0$ với các số đại số $\beta_1, \beta_2$ không cùng bằng không. Cả hai $\lambda_i$ khác không, vì chúng độc lập tuyến tính. Vậy cả hai $\beta_i$ khác không, và $\lambda_1/\lambda_2 = -\beta_2/\beta_1$ là số đại số. Theo @cor:dgsc-quotient, nó hữu tỉ. Khi đó $\lambda_1$ và $\lambda_2$ phụ thuộc tuyến tính trên $\mathbb{Q}$, mâu thuẫn.

Với chiều ngược lại, cho $\lambda \neq 0$ với $e^\lambda$ đại số, và cho $\beta$ là số đại số vô tỉ. Giả sử $e^{\beta\lambda}$ là số đại số. Các lôgarit $\lambda_1 = \beta\lambda$ và $\lambda_2 = \lambda$ độc lập tuyến tính trên $\mathbb{Q}$, vì $\beta \notin \mathbb{Q}$. Nhưng $\lambda_1 - \beta\lambda_2 = 0$ là một hệ thức với các hệ số đại số. Điều này mâu thuẫn với phát biểu. Vậy cách phát biểu với lôgarit trong @prop:dgsc-logarithms là đúng, và nó tương đương với định lý.
:::

::: solution exr:dgsc-integer-triangle
Đặt $\theta = \pi p/q$ và $\zeta = e^{i\theta}$. Khi đó $\zeta^{2q} = 1$, nên $\zeta$ và $\zeta^{-1}$ là các số nguyên đại số, và $2\cos\theta = \zeta + \zeta^{-1}$ là một số nguyên đại số. Theo định lý côsin, nó hữu tỉ. Vậy nó là một số nguyên hữu tỉ (@prop:nfld-fractions). Vì $0 < \theta < \pi$, ta có $-2 < 2\cos\theta < 2$. Vậy $\cos\theta$ là $\frac12$, $0$ hoặc $-\frac12$, và góc bằng $60$, $90$ hoặc $120$ độ. Cả ba trường hợp đều xảy ra. Các tam giác có cạnh $1, 1, 1$, rồi $3, 4, 5$, và $3, 5, 7$ cho các góc này, với $9 + 25 - 49 = -15 = 2 \cdot 3 \cdot 5 \cdot (-\frac12)$ trong tam giác thứ ba.
:::

::: solution exr:dgsc-three-terms
Hàm này có ba đa thức hằng, nên $D = 3$ trong @lem:dgsc-real-zeros. Có không quá hai không điểm thực, tính cả bội. Tại $x = 0$, giá trị là $1 - 2 + 1 = 0$, và tại $x = 1$, giá trị là $3 - 4 + 1 = 0$. Vậy các không điểm là $0$ và $1$, và cả hai là không điểm đơn.

Với $x + 1 - 2^x$, các đa thức là $x + 1$ và $-1$. Vậy $D = 2 + 1 = 3$, và có không quá hai không điểm. Một lần nữa, $0$ và $1$ là các không điểm.
:::

::: solution exr:dgsc-siegel-minkowski
Đánh số lại các ẩn sao cho $D$ ứng với $M$ cột cuối. Đặt $c = \lvert D\rvert^{1/(N-M)} \geq 1$. Xét $N$ dạng tuyến tính $x_1, \dots, x_{N-M}$ và $\sum_ja_{ij}x_j$ với $1 \leq i \leq M$. Ma trận có dạng khối $\begin{pmatrix} I & 0 \\ * & B \end{pmatrix}$ với $\det B = D$, nên định thức của nó là $D$. Tích của các cận $c, \dots, c, 1, \dots, 1$ là $c^{N-M} = \lvert D\rvert$. Theo @prop:geon-linear-forms, có $x \in \mathbb{Z}^N$, $x \neq 0$, với $\lvert x_j\rvert \leq c$ khi $j \leq N - M$ và $\lvert\sum_ja_{ij}x_j\rvert < 1$ với mọi $i$. Các số sau cùng là số nguyên, nên chúng bằng không. Do đó $x$ là một nghiệm.

Còn phải ước lượng $M$ tọa độ cuối. Quy tắc Cramer cho mỗi tọa độ này dưới dạng $\sum_{j \leq N-M}e_jx_j$, trong đó $e_j$, sai khác một dấu, là thương của hai định thức con với mẫu số $D$. Định thức con $D$ có giá trị tuyệt đối lớn nhất, nên $\lvert e_j\rvert \leq 1$. Vậy các tọa độ này có giá trị tuyệt đối không quá $(N - M)c$.

Theo công thức của định thức, $\lvert D\rvert \leq M!A^M$. Vậy cận này có cùng số mũ $M/(N - M)$ của $A$ như @lem:dgsc-siegel.
:::

::: solution exr:dgsc-gaussian
Viết $x_j = u_j + iv_j$ với các số nguyên $u_j, v_j$, và $a_{ij} = r_{ij} + is_{ij}$. Phương trình thứ $i$ tương đương với hai phương trình
$$ \sum_j(r_{ij}u_j - s_{ij}v_j) = 0, \qquad \sum_j(s_{ij}u_j + r_{ij}v_j) = 0 . $$
Đây là $2M$ phương trình với $2N$ ẩn. Các hệ số có giá trị tuyệt đối không quá $A$. @lem:dgsc-siegel cho một nghiệm khác không với $\lvert u_j\rvert, \lvert v_j\rvert \leq (2NA)^{2M/(2N-2M)}$. Do đó $\lvert x_j\rvert = \sqrt{u_j^2 + v_j^2} \leq \sqrt2(2NA)^{M/(N-M)}$.
:::

::: solution exr:dgsc-ramanujan
Lấy $\lambda = i\pi$ và $\beta = -i\sqrt{163}$. Khi đó $e^\lambda = -1$ và $\beta\lambda = \pi\sqrt{163}$. Số $\beta$ là số đại số không hữu tỉ. Theo @prop:dgsc-logarithms, số $e^{\pi\sqrt{163}}$ siêu việt.

Khoảng cách từ nó đến số nguyên $262537412640768744$ là khoảng $7.5 \cdot 10^{-13}$. Nếu phép tính có một cận sai số đã được chứng minh, thì điều này cho thấy số này không phải là số nguyên. Nó không loại trừ một phân số có mẫu số lớn hoặc một số đại số bậc cao hơn. Các số như vậy trù mật, nên không có số hữu hạn chữ số nào loại trừ được chúng. (Khoảng cách nhỏ này có lý do trong lý thuyết phép nhân phức, và lý do đó cần các phương pháp nằm ngoài tập này.)
:::

::: solution exr:dgsc-beta-rational
Trong @prop:dgsc-real-case, bước sai đầu tiên nằm ngay ở chỗ bắt đầu. Các điểm $s + \frac t2$ không phân biệt khi $S \geq 3$, chẳng hạn $0 + \frac22 = 1 + \frac02$. Vậy hai cột của định thức bằng nhau, $\Delta = 0$, và bất đẳng thức Liouville không áp dụng được. Với $S = 2$, bốn điểm vẫn phân biệt, nhưng chứng minh cần $S$ lớn.

Trong chứng minh của @thm:dgsc-main, hàm $R$ tồn tại. Nhưng các số mũ $a + \frac b2$ không phân biệt, nên @lem:dgsc-first-order không đúng. Chẳng hạn, $\eta_{13} = 1$ và $\eta_{21} = -1$ với mọi hệ số khác bằng $0$ cho $R = 0$. Khi đó không có cấp $r$ và không có số $\rho \neq 0$ nào.
:::

::: solution exr:dgsc-rational-power
Lấy $u = \sqrt2$ và $v = 2\log_23$. Khi đó $u^v = 2^{\log_23} = 3$. Số $\sqrt2$ vô tỉ, và $\log_23 = \log3/\log2$ vô tỉ theo @exr:dgsc-log-elementary. Vậy $v$ vô tỉ.

Nếu $u$ và $v$ cùng là số đại số, thì $u \neq 0, 1$, và $v$ vô tỉ. Vậy $u^v$ sẽ siêu việt theo @thm:dgsc-main. Do đó $u$ và $v$ không thể cùng là số đại số.
:::

::: solution exr:dgsc-integer-power
Vì $2^t > 0$, các nghiệm là $t = \log_2N$ với các số nguyên $N \geq 1$. Nếu $t = p/q$ ở dạng tối giản với $q \geq 1$, thì $N^q = 2^p$. Vậy $N = 2^j$ là một lũy thừa của hai với $jq = p$, và khi đó $t = j$ là số nguyên. Nếu $N$ không phải là một lũy thừa của hai, thì $t$ vô tỉ. Nó là thương của hai lôgarit, nên nó siêu việt theo @cor:dgsc-quotient. Không có $t$ nào là số đại số vô tỉ.
:::

::: hint exr:dgsc-derivatives
Với phần 1, viết hàng của $f(z) = \sum_na_nz^n$ dưới dạng $\sum_na_nz^nv_n$ với các vectơ $v_n$ không phụ thuộc vào hàng.
:::

::: solution exr:dgsc-derivatives
(1) Cho $f_\nu(z) = \sum_na_{\nu n}z^n$. Khi đó
$$ z^kf_\nu^{(k)}(z\xi_\mu) = \sum_{n \geq k}a_{\nu n}\,n(n-1)\cdots(n-k+1)\,\xi_\mu^{n-k}z^n . $$
Vậy hàng $\nu$ là $\sum_na_{\nu n}z^nv_n$. Vectơ $v_n$ có các phần tử $n(n-1)\cdots(n-k+1)\xi_\mu^{n-k}$ (bằng không khi $k > n$), và nó không phụ thuộc vào $\nu$. Do tính tuyến tính theo các hàng, hệ số của $z^m$ trong $\Psi$ là một tổng của các số $a_{1n_1} \cdots a_{Ln_L}\det(v_{n_1}, \dots, v_{n_L})$ với $n_1 + \dots + n_L = m$. Nếu hai trong các số $n_\nu$ bằng nhau, thì định thức bằng không. Nếu không, $m \geq L(L-1)/2$. Ngoài ra $\Psi(1) = \Delta$, nên @cor:cif-maximum-boundary chặn $\Delta$ như trước.

(2) Nếu $\Delta = 0$, thì có một tổ hợp $F = \sum c_{ij}x^i\alpha^{jx}$ với các hệ số không cùng bằng không sao cho $F^{(k)}(\xi_\mu) = 0$ với mọi $\mu$ và mọi $k < K$. Vậy $F$ có ít nhất $nK = L$ không điểm thực, tính cả bội. Theo @lem:dgsc-real-zeros, nó có không quá $T_0T_1 - 1 = L - 1$ không điểm.

(3) Với $T_0 = 1$, các hàm là $\alpha^{jx}$, và đạo hàm cấp $k$ là $j^k(\log\alpha)^k\alpha^{jx}$. Thừa số $(\log\alpha)^k$ là như nhau trong cả cột, nên ta có thể đưa nó ra ngoài. Phần còn lại $j^k\alpha^{jx}$ là số đại số tại $x = s + t\beta$ nếu $\alpha^\beta$ là số đại số. Với $T_0 \geq 2$ và $k \geq 1$, phần tử ứng với $i = 1$ là $j^k(\log\alpha)^kx\alpha^{jx} + kj^{k-1}(\log\alpha)^{k-1}\alpha^{jx}$. Với $j \geq 1$, nó có hai lũy thừa khác nhau của $\log\alpha$. Sau khi chia cho $(\log\alpha)^k$, số siêu việt $1/\log\alpha$ còn lại. Vậy chỉ có $T_0 = 1$ dùng được. Với $T_0 = 1$, người ta dùng hai số mũ, như trong hàm của Gelfond.
:::

::: hint exr:dgsc-six-proof
Lấy $q = 4n^3$ và $N = 2n^2$, và cho $F$ bằng không tại các điểm với $1 \leq k_1, k_2, k_3 \leq N$. Gọi $M$ là số nguyên lớn nhất sao cho $F$ bằng không tại mọi điểm với $1 \leq k_i \leq M$. Xét một giá trị khác không với $\max k_i = M + 1$. Nguyên lý môđun cực đại trên một đường tròn bán kính $8YM$, với $Y = \lvert y_1\rvert + \lvert y_2\rvert + \lvert y_3\rvert$, cho một thừa số $2^{-M^3}$.
:::

::: solution exr:dgsc-six-proof
Giả sử sáu số $e^{x_iy_j}$ thuộc một trường số $K \subset \mathbb{C}$ bậc $d$. Các chữ $C_1, C_2, \dots$ là các hằng số ít nhất là $1$, chỉ phụ thuộc vào các $x_i$, các $y_j$ và $K$. Với $k = (k_1, k_2, k_3)$, đặt $z_k = k_1y_1 + k_2y_2 + k_3y_3$. Các điểm này phân biệt với các vectơ nguyên $k$ phân biệt.

*Hàm phụ trợ.* Với $n \geq 1$, đặt $q = 4n^3$ và $N = 2n^2$. Khi đó $q^2 = 16n^6 = 2N^3$. Ta tìm các $p_{ab} \in \mathcal{O}_K$, $0 \leq a, b < q$, không cùng bằng không, sao cho $F(z) = \sum p_{ab}e^{(ax_1 + bx_2)z}$ bằng không tại mọi $z_k$ với $1 \leq k_i \leq N$. Ta có
$$ F(z_k) = \sum_{a,b}p_{ab}\prod_{j=1}^3(e^{x_1y_j})^{ak_j}(e^{x_2y_j})^{bk_j} . $$
Đây là $N^3$ phương trình với $2N^3$ ẩn. Nếu $c \geq 1$ là một mẫu số chung của sáu số, thì khi nhân với $c^{6qN}$, các hệ số trở thành số nguyên đại số, và nhà của chúng không quá $C_1^{qN}$. Theo @cor:dgsc-siegel-number-field với số mũ $1$, có một nghiệm với $\operatorname{house}(p_{ab}) \leq C_2^{qN}$.

*Hàm này không bằng không khắp nơi.* Các số $ax_1 + bx_2$ phân biệt, vì $x_1$ và $x_2$ độc lập tuyến tính. Nếu $F = 0$, thì mọi đạo hàm tại $0$ bằng không, và lập luận của @lem:dgsc-first-order cho thấy rằng mọi $p_{ab}$ bằng không.

*Giá trị khác không đầu tiên.* Cố định $n$. Ta khẳng định rằng $F(z_k) \neq 0$ với một $k$ nào đó có mọi $k_i \geq 1$. Giả sử không phải vậy. Cho $w \in \mathbb{C}$, và cho $M$ là một số nguyên với $YM \geq \lvert w\rvert$, trong đó $Y = \sum\lvert y_j\rvert$. Hàm $F(z)\prod_k\frac{w - z_k}{z - z_k}$, với tích trên $1 \leq k_i \leq M$, là hàm nguyên, và giá trị của nó tại $w$ là $F(w)$. Trên $\lvert z\rvert = 5YM$, mỗi thương trong $M^3$ thương có giá trị tuyệt đối không quá $\frac{2YM}{4YM} = \frac12$. (Nếu $w$ là một trong các $z_k$, thì dù sao ta cũng có $F(w) = 0$.) Vậy $\lvert F(w)\rvert \leq 2^{-M^3}\max_{\lvert z\rvert = 5YM}\lvert F(z)\rvert \leq 2^{-M^3}B^M$, với một số $B$ phụ thuộc vào $F$ nhưng không phụ thuộc vào $M$. Khi $M \to \infty$, ta được $F(w) = 0$ với mỗi $w$, mâu thuẫn.

Vậy có một số $M \geq N$ lớn nhất sao cho $F(z_k) = 0$ với mọi $k$ thỏa mãn $1 \leq k_i \leq M$. Có $k'$ với $\max k_i' = M + 1$, mọi $k_i' \geq 1$ và $\xi = F(z_{k'}) \neq 0$.

*Nhỏ.* Ta có $\lvert z_{k'}\rvert \leq Y(M+1) \leq 2YM$. Trên đường tròn $\lvert z\rvert = 8YM$, các thương $\frac{z_{k'} - z_k}{z - z_k}$ có giá trị tuyệt đối không quá $\frac{3YM}{7YM} < \frac12$. Vậy
$$ \lvert\xi\rvert \leq 2^{-M^3}\max_{\lvert z\rvert = 8YM}\lvert F(z)\rvert \leq 2^{-M^3} \cdot q^2C_2^{qN}e^{8YMq(\lvert x_1\rvert + \lvert x_2\rvert)} \leq 2^{-M^3}C_3^{qM} . $$

*Lớn.* Số $c^{6q(M+1)}\xi$ là một số nguyên đại số, và $\operatorname{house}(\xi) \leq q^2C_2^{qN}C_4^{q(M+1)} \leq C_5^{qM}$. Theo @lem:dgsc-liouville, $\lvert\xi\rvert \geq C_6^{-qM}$.

*Mâu thuẫn.* Ta được $2^{M^3} \leq (C_3C_6)^{qM}$. Vì $q^2 = 2N^3 \leq 2M^3$, ta có $qM \leq \sqrt2M^{5/2}$. Vậy $M^{1/2} \leq \sqrt2\log(C_3C_6)/\log2$. Nhưng $M \geq N = 2n^2$, và $n$ là tùy ý. Với $n$ lớn, đây là một mâu thuẫn.
:::

::: hint exr:dgsc-lower-bound
Đặt $\theta = \log2/\log3$. So sánh các định thức của các số $(s + t\theta)^i3^{js}2^{jt}$ và $(s + t\beta)^i3^{js}2^{jt}$. Định thức thứ nhất là một định thức nội suy cho các hàm $x^i3^{jx}$, và định thức thứ hai thuộc $\mathbb{Q}(\beta)$. Để chọn các điểm, hãy chứng tỏ rằng không có đa thức khác không $\sum c_{ij}X^iY^j$ nào bằng không tại mọi điểm $(s + t\beta, 3^s2^t)$ của một hộp lớn.
:::

::: solution exr:dgsc-lower-bound
Đặt $\theta = \log2/\log3$, $\varepsilon = \lvert\beta - \theta\rvert$ và $h = \log H > 1$. Nếu $\varepsilon \geq 1$, thì không có gì phải chứng minh. Vậy cho $\varepsilon < 1$, và khi đó $\lvert\beta\rvert < 2$. Các chữ $C_1, C_2, \dots$ là các hằng số ít nhất là $1$, chỉ phụ thuộc vào $d$. Cho $\kappa \geq 2$ là một số nguyên, được chọn ở cuối như một hàm của $d$, và đặt
$$ g = \lceil h\rceil, \quad T_0 = \kappa^3g, \quad T_1 = \kappa g, \quad L = T_0T_1 = \kappa^4g^2, \quad S_1 = \kappa g, \quad S_2 = \kappa^2g, \quad S = 2\kappa^2g . $$

*Bước 1: một định thức khác không.* Với $0 \leq s, t < S$, xét cột gồm $L$ số $(s + t\beta)^i3^{js}2^{jt}$ với $0 \leq i < T_0$ và $0 \leq j < T_1$. Ta khẳng định rằng các cột này sinh ra không gian $L$ chiều. Nếu không, có một đa thức $P(X, Y) = \sum_jP_j(X)Y^j \neq 0$ với $\deg P_j < T_0$ và $j < T_1$ bằng không tại mọi điểm $(s + t\beta, 3^s2^t)$.

Gọi $J$ là tập các $j$ với $P_j \neq 0$. Các số $3^s2^t$ với $0 \leq s, t < S_1$ phân biệt, và số lượng của chúng là $S_1^2 \geq T_1 \geq \lvert J\rvert$. Chọn $\lvert J\rvert$ cặp $(s_\nu, t_\nu)$, và đặt $x_\nu = s_\nu + t_\nu\beta$ và $y_\nu = 3^{s_\nu}2^{t_\nu}$. Xét đa thức
$$ A(X) = \det\bigl(P_j(X + x_\nu)y_\nu^j\bigr)_{\nu,\,j \in J} . $$
Bậc của nó không quá $\lvert J\rvert(T_0 - 1) < L$. Hệ số của lũy thừa cao nhất có thể có là tích của các hệ số cao nhất của các $P_j$ nhân với $\det(y_\nu^j)$. Định thức này khác không. Nếu nó bằng không, thì một hàm $\sum_{j \in J}c_je^{jx}$ với các hệ số không cùng bằng không sẽ có $\lvert J\rvert$ không điểm thực phân biệt $\log y_\nu$, trái với @lem:dgsc-real-zeros. Vậy $A \neq 0$.

Bây giờ lấy $s', t'$ với $0 \leq s', t' < S_2$. Ta có $s_\nu + s' < S$ và $t_\nu + t' < S$. Vậy với $x' = s' + t'\beta$ và $y' = 3^{s'}2^{t'}$, ta được $\sum_{j \in J}P_j(x' + x_\nu)y_\nu^jy'^j = 0$ với mọi $\nu$. Các số $y'^j$ khác không, nên các cột của ma trận phụ thuộc tuyến tính, và $A(x') = 0$. Các số $x'$, với số lượng $S_2^2 = L$, phân biệt vì $\beta$ vô tỉ. Vậy $A$ có nhiều không điểm hơn bậc của nó, mâu thuẫn.

Do đó có $L$ cặp $(s, t)$ sao cho định thức $\Delta_\beta$ của các số $(s + t\beta)^i3^{js}2^{jt}$ khác không. Gọi $\Delta_\theta$ là định thức cho cùng các cặp này với $\theta$ thay cho $\beta$.

*Bước 2: $\Delta_\beta$ không quá nhỏ.* Gọi $a \leq H$ là hệ số cao nhất của đa thức tối tiểu. Khi đó $a\beta$ là một số nguyên đại số, nên $a^{LT_0}\Delta_\beta$ cũng vậy. Một nghiệm của đa thức có giá trị tuyệt đối không quá $1 + H$. Vậy mỗi liên hợp của $s + t\beta$ có giá trị tuyệt đối không quá $S(2 + H) \leq 2SH$, và $\operatorname{house}(\Delta_\beta) \leq L^L(2SH)^{T_0L}6^{T_1SL}$. Với $E_1 = T_0(h + \log S) + T_1S + \log L$, @lem:dgsc-liouville cho
$$ \log\lvert\Delta_\beta\rvert \geq -C_1LE_1 . $$

*Bước 3: $\Delta_\theta$ nhỏ.* Ta có $3^\theta = 2$, nên $3^{js}2^{jt} = 3^{j(s + t\theta)}$. Vậy $\Delta_\theta$ là định thức nội suy của các hàm $x^i3^{jx}$ tại các điểm $s + t\theta$, có giá trị tuyệt đối không quá $2S$. @lem:dgsc-small với $E = e$ và $R = 2S$ cho
$$ \log\lvert\Delta_\theta\rvert \leq -\frac{L(L-1)}{2} + C_2LE_1 . $$

*Bước 4: hiệu.* Ta có $\lvert s + t\beta\rvert \leq 3S$ và $\lvert s + t\theta\rvert \leq 3S$. Vậy hai phần tử ở cùng một vị trí khác nhau không quá $\varepsilon ST_0(3S)^{T_0-1}6^{T_1S} \leq \varepsilon T_0(3S)^{T_0}6^{T_1S}$. Trong hiệu của hai tích có $L$ phần tử, ta thay từng thừa số một. Có $L!$ tích, nên
$$ \lvert\Delta_\beta - \Delta_\theta\rvert \leq \varepsilon \cdot L! \cdot L \cdot T_0\bigl((3S)^{T_0}6^{T_1S}\bigr)^L \leq \varepsilon e^{C_3LE_1} . $$

*Bước 5: cách chọn $\kappa$.* Ta có $h \leq g$, $T_0h/L \leq 1/\kappa$ và $T_1S/L = 2/\kappa$. Ngoài ra, $T_0\log S/L = \log(2\kappa^2g)/(\kappa g)$ và $\log L/L$ nhỏ khi $\kappa$ lớn, một cách đều theo $g \geq 1$. Vậy với một $\kappa$ thích hợp, chỉ phụ thuộc vào $d$, ta có $(C_1 + C_2 + C_3)E_1 \leq L/16$ và $L \geq 16$. Khi đó
$$ \lvert\Delta_\beta\rvert \geq e^{-L^2/16}, \qquad \lvert\Delta_\theta\rvert \leq e^{-L^2/2 + L/2 + L^2/16} \leq e^{-L^2/4} \leq \tfrac12e^{-L^2/16} . $$
Vậy $\varepsilon e^{L^2/16} \geq \lvert\Delta_\beta - \Delta_\theta\rvert \geq \frac12e^{-L^2/16}$, và $\varepsilon \geq \frac12e^{-L^2/8} \geq e^{-L^2}$. Ở đây $L^2 = \kappa^8g^4 \leq \kappa^8(2h)^4$. Vậy $\varepsilon \geq \exp(-16\kappa^8(\log H)^4)$.

Mọi hằng số đều tính được, nên cận này là hữu hiệu. Cận tốt hơn $H^{-C}$ có số mũ $1$ thay cho $4$. Nó là một trường hợp của một định lý của Baker cho các hệ số đại số [@baker1975b, Chapter 3]. Chương 6 phát biểu định lý cho các hệ số nguyên.
:::

::: solution exr:dgsc-lean
Ta viết phương trình dưới dạng một ma trận có một hàng và dùng bổ đề của Mathlib với $m = 1$.

```lean
import Mathlib.NumberTheory.SiegelsLemma

open Matrix
open scoped Matrix.Norms.Elementwise

example {n : ℕ} (hn : 2 ≤ n) (a : Fin n → ℤ) :
    ∃ x : Fin n → ℤ, x ≠ 0 ∧ ∑ j, a j * x j = 0 ∧
      ‖x‖ ≤ (n * max 1 ‖a‖) ^ ((1 : ℝ) / (n - 1)) := by
  have hA : ‖replicateRow (Fin 1) a‖ = ‖a‖ := norm_replicateRow a
  obtain ⟨x, hx, h0, hb⟩ :=
    Int.Matrix.exists_ne_zero_int_vec_norm_le (replicateRow (Fin 1) a)
      (by rw [Fintype.card_fin, Fintype.card_fin]; omega) (by rw [Fintype.card_fin]; omega)
  refine ⟨x, hx, congrFun h0 0, ?_⟩
  rw [hA, Fintype.card_fin, Fintype.card_fin, Nat.cast_one] at hb
  exact hb
```

Dòng `hA` nói rằng chuẩn của một ma trận có một hàng là chuẩn của hàng đó. Bổ đề của Mathlib đòi hỏi số phương trình nhỏ hơn số ẩn và có ít nhất một phương trình, và `omega` chứng minh cả hai điều này.
:::
