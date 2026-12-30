---
title: "Lời giải"
source: content/T8-diophantine-approximation/09-subspace-theorem/solutions.md
source_hash: "08be44d7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dsub-opening
1. Trên $z = 0$, tích là $(x^2 - 2y^2)(x + \sqrt2\,y)$. Tại $(577, -408)$, ta có $x^2 - 2y^2 = 1$, nên tích là $577 - 408\sqrt2 = 1/(577 + 408\sqrt2) = 0.000867$. Vì $577 + 408\sqrt2 = 1153.999\ldots$, kết quả này khớp với $1/1154$ đến ba chữ số.
2. Điểm $x = 1$ thỏa mãn $\lvert x/10\rvert = 0.1 < 1 = \lvert x\rvert^{-\delta}$, và nó không nằm trong $0$. Chỉ có hữu hạn nghiệm, nhưng chúng không nằm trong các không gian con thực sự.
3. Đó là bước với $\alpha$ vô tỉ, ở đó ta áp dụng định lý Roth với $\varepsilon = \frac\delta2$. Số $\alpha = -a/b$ là số đại số, vì các hệ số là số đại số.
:::

::: answer chk:dsub-approximation
1. Các số nguyên $p_i$ là các số nguyên gần $q\alpha_i$ nhất, nên $q$ xác định chúng. Số nguyên gần nhất là duy nhất, vì $\alpha_i$ vô tỉ.
2. Các số $1, \sqrt2, \sqrt8$ phụ thuộc tuyến tính, vì $\sqrt8 = 2\sqrt2$. Mọi điểm $q = k(2, -1)$ cho $q \cdot \alpha = 0$, nên có vô hạn $q$ thỏa mãn @eq:dsub-linear-form.
3. Cả hai nói rằng $q^{1+\delta}\lVert q\alpha_1\rVert < 1$ có hữu hạn nghiệm $q \neq 0$. Đây là định lý Roth.
:::

::: answer chk:dsub-parametric
1. Ma trận có các hàng $(1, 0, 0)$, $(\sqrt2, -1, 0)$, $(\sqrt3, 0, -1)$, với định thức $1$. Vậy thể tích là $2^3/1 = 8$ với mọi $Q$.
2. Một giá trị $L_i(x) \neq 0$ là một phần tử của $K$ có mẫu số bị chặn và các liên hợp không quá $B\lvert x\rvert$. Bất đẳng thức Liouville cho $\lvert L_i(x)\rvert \geq \lvert x\rvert^{-d}$ với $\lvert x\rvert$ lớn, nên $a_i \geq -d$.
3. Đó là hằng số $C_2/4$. Ở đây $C_2 = 4^2 \cdot 2/V_2 = 32/\pi$, nên $C_2/4 = 8/\pi = 2.546\ldots$.
:::

::: answer chk:dsub-index
1. Ở đây $\beta = 1$ và $T_i(J) = j_{1i}/8 - \frac12$. Điều kiện $\lvert T_1(J)\rvert > \frac14$ nghĩa là $j_{11} \in \{0, 1, 7, 8\}$, và $T_2$ cho cùng các $J$ đó, vì $j_{12} = 8 - j_{11}$. Vậy các $J$ xấu là $(0, 8)$, $(1, 7)$, $(7, 1)$ và $(8, 0)$.
2. Vì $Q_1 \leq Q_h$, ta có $\prod_hQ_h^{-\delta r_h/2} \leq Q_1^{-\delta\sum r_h/2}$.
3. Các biến $y_{hk}$ ứng với cả $n - 1$ vectơ $v_{hk}$. Cận $\lvert u_{hik}\rvert \leq Q_h^{-\delta}$ cần $\lambda_k(Q_h) \leq Q_h^{-\delta}$ với mọi $k \leq n - 1$.
:::

::: answer chk:dsub-heights
1. Ta có $(1, 2, 0) \times (0, 1, 2) = (4, -2, 1)$, và vectơ này nguyên thủy. Vậy độ cao là $\sqrt{21}$.
2. Vì $\sum c_i = 0$, có một $c_i \geq 0 \geq -\eta/2$.
3. Nó được dùng trong cận $\lvert L_i(v_j)\rvert \leq \lambda_jQ^{c_i} \leq Q^{c_i-\delta}$ với mọi $j \leq n - 1$.
:::

::: answer chk:dsub-roth-lemma
1. Ta có $H = 9$ và $a = 3$. Khi đó $g_1 = \gcd(9, 4) = 1$ và $g_2 = \gcd(9, 6) = 3$. Vì $H^{1/2} = 3$, cả $b = 1$ (với $q = 9$) và $b = 2$ (với $q = 3$) đều tốt.
2. Mọi hạng tử của $P$ có thể đều chứa $X_D$. Khi đó $P = 0$ tại $X_D = 0$, và $G$ sẽ là $0$.
3. Giả thiết 4 không đúng: hệ số của $X_{1a}^{r_1}$ là $N_{1a}^{r_1}$, nên $H(P) \geq H_1^{r_1}$. Trong các tọa độ của Bước 1, $P = y_1^{r_1}$, với chỉ số $r_1/r_1 = 1$.
:::

::: answer chk:dsub-three
1. Ta có $\sum c''_i = \sum c_i + \frac\delta2 - \frac\delta2 = 0$. Các cận của $\Pi_{c''}(Q)$ là $Q^{\delta/6}Q^{c_i}$ với $i \neq k$ và $Q^{\delta/6}Q^{c_k}/R$ với $R = Q^{\delta/2}$. Chúng là $Q^{\delta/6}$ nhân với các cận của $K'$.
2. Điểm $x$ thỏa mãn hai phương trình tuyến tính độc lập $w_1 \cdot x = w_2 \cdot x = 0$, và các nghiệm của chúng trong $\mathbb{Q}^3$ tạo thành một đường thẳng.
3. Chứng minh của @lem:dsub-vanishing chặn các hệ số bằng một lũy thừa của $Q_1$, và điều này cần $Q_1 \leq Q_h$ với mọi $h$.
:::

::: answer chk:dsub-general
1. Các tập là $\{1, 2\}$, $\{1, 3\}$, $\{1, 4\}$, $\{2, 3\}$, $\{2, 4\}$, $\{3, 4\}$, với $c_I = c_i + c_j$. Mỗi $c_i$ xuất hiện ba lần, nên tổng là $3\sum c_i = 0$.
2. Một $I$ như vậy có $p$ phần tử và khác $\{q + 1, \dots, n\}$, nên nó chứa một $i \leq q$ nào đó. Khi đó $v_I\wedge v_1\wedge\dots\wedge v_q$ chứa $v_i$ hai lần, và nó bằng $0$.
3. Tại $\infty$, giá trị lớn nhất là $6$; tại $2$ là $\max(\frac14, \frac12) = \frac12$; tại $3$ là $1$, và tại mọi chỗ khác là $1$. Vậy $H(x) = 3$.
:::

::: answer chk:dsub-uses
1. Ta có $N(5, 4, 3) = 125 + 128 + 108 - 360 = 1$.
2. Số $e$ là ước của $d = 5$, và $e \leq 2$. Vậy $e = 1$.
3. Ta có $\xi = \frac14 + \frac1{16} + \dots = \frac13$. Số này hữu tỉ, còn mệnh đề giả sử $\xi$ vô tỉ.
:::

## Bài tập

::: solution exr:dsub-one
Với $x \neq 0$, ta có $\lvert x\rvert^{-\delta} \leq 1$, nên $\lvert\alpha\rvert\lvert x\rvert < 1$ và $\lvert x\rvert < 1/\lvert\alpha\rvert$. Chỉ có hữu hạn số nguyên như vậy. Với $\alpha = \frac1{10}$, số nguyên $x = 1$ là một nghiệm, và nó không nằm trong $0$.
:::

::: solution exr:dsub-plane-y
Ở đây $L_1 = 7 + 4\sqrt3$ và $L_2 = L_3 = 7 - 4\sqrt3$. Vì $49 - 48 = 1$, tích là $7 - 4\sqrt3 = 0.071796\ldots$, và $7 \cdot 0.071796\ldots = 0.50257\ldots < 1$.
:::

::: solution exr:dsub-height-x2y
Pháp vectơ nguyên thủy là $(1, -2, 0)$, nên $H = \sqrt5$ theo @eq:dsub-height. Các điểm nguyên là $(2y, y, z) = y\,(2, 1, 0) + z\,(0, 0, 1)$, nên hai vectơ này là một cơ sở. Tích có hướng của chúng là $(1, -2, 0)$, và điều này xác nhận chỉ số $1$.
:::

::: solution exr:dsub-subfield
Trên $y = 0$, bốn dạng là $x \pm \sqrt3\,z$, mỗi dấu hai lần, nên $N = (x^2 - 3z^2)^2$. Với $t_1 = (1, 0, 0)$ và $t_2 = (0, 0, 1)$, ta được $\gamma = \sqrt3$, $e = [K : \mathbb{Q}(\sqrt3)] = 2$, $f = 2$ và $g = a^2 - 3b^2$. Các điểm $(2, 0, 1)$, $(7, 0, 4)$, $(26, 0, 15)$ cho $N = 1$.
:::

::: solution exr:dsub-roth-back
Cho $\alpha$ là số đại số vô tỉ, $\varepsilon > 0$, và $\lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$ với $q \geq 1$. Lấy $x = (q, p)$ và các dạng độc lập $x_1$ và $\alpha x_1 - x_2$. Tích của chúng là $q\lvert q\alpha - p\rvert < q^{-\varepsilon}$. Với $A = \lvert\alpha\rvert + 1$, ta có $\lvert x\rvert \leq Aq$, nên tích nhỏ hơn $A^\varepsilon\lvert x\rvert^{-\varepsilon} < \lvert x\rvert^{-\varepsilon/2}$ với $\lvert x\rvert > A^2$. Theo @thm:dsub-subspace với $\frac\varepsilon2$, các $x$ này nằm trên hữu hạn đường thẳng, còn các điểm khác chỉ có hữu hạn. Mọi điểm $(q, p)$ với $q > 0$ trên cùng một đường thẳng cho cùng một phân số $p/q$. Vậy chỉ có hữu hạn phân số.
:::

::: solution exr:dsub-independent
Với một phân số hội tụ $p/q$ của $\sqrt2$, ta có $\lvert\sqrt2\,q - p\rvert < 1/q$ và $p < 2q$, nên $\lvert x\rvert = p$ và
$$ \lvert L_1L_2(q, p)\rvert < q^{-2} < 4\lvert x\rvert^{-2} \leq \lvert x\rvert^{-1} \qquad (\lvert x\rvert \geq 4) . $$
Các điểm $(q, p)$ nguyên thủy và đôi một không tỉ lệ với nhau. Một đường thẳng chỉ chứa hai điểm nguyên thủy, nên không có tập hữu hạn đường thẳng nào chứa tất cả các điểm này.
:::

::: solution exr:dsub-algebraic
Đặt $q_k = 10^{k!}$ và $p_k = q_k\sum_{j\leq k}10^{-j!}$, là một số nguyên. Khi đó $0 < q_k\xi - p_k < 2q_k10^{-(k+1)!}$, và $\lvert x\rvert = q_k$ với $x = (q_k, p_k)$. Vậy tích nhỏ hơn $2q_k^210^{-(k+1)!} = 2 \cdot 10^{-(k-1)k!}$, và số này nhỏ hơn $q_k^{-1} = 10^{-k!}$ với $k \geq 3$. Các phân số $p_k/q_k$ tăng, nên các điểm nằm trên các đường thẳng khác nhau. Các dạng độc lập, và $\xi$ là một số Liouville, nên nó là số siêu việt.
:::

::: solution exr:dsub-exceptional
Ma trận của các dạng có định thức $1$. Trên $x = 0$ và trên $y = 0$, tích là $0$, nên mọi điểm nguyên của các mặt phẳng này là nghiệm. Cho $xy \neq 0$. Vì $x + z$ là một số nguyên, $\lvert x - \sqrt2\,y + z\rvert \geq \lVert\sqrt2\,y\rVert$. Với số nguyên $p$ gần $\sqrt2\lvert y\rvert$ nhất, ta có $\lvert 2y^2 - p^2\rvert \geq 1$ và $\sqrt2\lvert y\rvert + p < 4\lvert y\rvert$, nên $\lVert\sqrt2\,y\rVert > 1/(4\lvert y\rvert)$. Vậy tích lớn hơn $\lvert x\rvert/4 \geq \frac14$. Một nghiệm cần $\lvert u\rvert^{-1/2} > \frac14$, tức là $\lvert u\rvert < 16$. Chỉ có hữu hạn điểm như vậy, chẳng hạn $(1, 1, 0)$.
:::

::: solution exr:dsub-two-roots
Ta có $41\sqrt2 = 57.98275\ldots$ và $41\sqrt3 = 71.01408\ldots$, nên giá trị là $41^{3/2} \cdot 0.017244 \cdot 0.014083 = 0.0637\ldots$. Với $q = 10864$, các khoảng cách là $0.016141\ldots$ và $0.00002657\ldots$, và giá trị là $0.4856\ldots$. Hệ quả chỉ nói rằng danh sách là hữu hạn. Một danh sách dài hơn và một danh sách ngắn hơn đều phù hợp với hệ quả, vì chứng minh không cho cận nào của $q$.
:::

::: solution exr:dsub-product-two
Cho $v_1, v_2$ đạt các cực tiểu. Chúng là các vectơ nguyên độc lập, nên $\lvert\det(v_1, v_2)\rvert \geq 1$. Vì $\lvert L_i(v_j)\rvert \leq \lambda_jQ^{c_i}$ và $c_1 + c_2 = 0$,
$$ \lvert D\rvert \leq \lvert\det(Mv_1, Mv_2)\rvert = \lvert L_1(v_1)L_2(v_2) - L_1(v_2)L_2(v_1)\rvert \leq 2\lambda_1\lambda_2 . $$
Với vật lồi của @fig:dsub-body, chuẩn tại $Q = 3$ là $\max(\lvert x_1\rvert/3, 3\lvert\sqrt2\,x_1 - x_2\rvert)$. Nó là $\frac23$ tại $(2, 3)$ và là $1$ tại $(3, 4)$. Các điểm với $\lvert x_1\rvert \leq 1$ có chuẩn ít nhất là $3(\sqrt2 - 1) = 1.24\ldots$, nên $\lambda_1 = \frac23$ và $\lambda_2 = 1$. Tích $\frac23$ nằm giữa $\frac12$ và $8/\pi$.
:::

::: solution exr:dsub-dual-body
Ma trận $M$ có các hàng $(1, 0)$ và $(\sqrt2, -1)$, và $M^2 = I$. Vậy $M^{-\mathsf T} = M^{\mathsf T}$, và $L^*_1(y) = y_1 + \sqrt2\,y_2$, $L^*_2(y) = -y_2$. Thật vậy, $L^*_1L_1 + L^*_2L_2 = y_1x_1 + y_2x_2$. Vật lồi $\Pi^\dagger$ là $\lvert y_1 + \sqrt2\,y_2\rvert \leq Q^{-1}$, $\lvert y_2\rvert \leq Q$. Tại $Q = 3$, chuẩn là $\frac23$ tại $(-3, 2)$ và là $1$ tại $(-4, 3)$, còn các điểm với $\lvert y_2\rvert \leq 1$ có chuẩn ít nhất là $1.24\ldots$. Vậy $\mu_1 = \frac23$ và $\mu_2 = 1$. Khi đó $\lambda_1\mu_2 = \lambda_2\mu_1 = \frac23$, và số này nằm trong $[\frac12, c(2)]$.
:::

::: solution exr:dsub-cross-four
Gọi $V$ là ma trận cỡ $4 \times 3$ với các cột $v_j$. Khi bỏ hàng cuối cùng, nó là ma trận đơn vị, với định thức con $1$. Khi bỏ hàng đầu tiên, định thức con là $\det\begin{pmatrix}0&1&0\\0&0&1\\1&1&1\end{pmatrix} = 1$, và hai định thức con còn lại cũng là $\pm1$. Tích có hướng trực giao với các $v_j$, nên nó là $\pm(1, 1, 1, -1)$. Nó nguyên thủy, nên chỉ số là $k = 1$, các vectơ là một cơ sở, và $H(S) = \lvert(1, 1, 1, -1)\rvert_2 = 2$.
:::

::: solution exr:dsub-dichotomy-lines
Với $n = 2$, siêu phẳng $S(Q)$ là đường thẳng của $v_1 = (q, p)$. Vectơ $v_1$ nguyên thủy, nên $N(Q) = \pm(p, -q)$ và $H(S(Q)) = \lvert v_1\rvert_2$. Ở đây $\eta = \frac12$ và $I = \{i : c_i \geq -\frac14\} = \{1\}$. Theo @exr:dsub-dual-body, $L^*_1(y) = y_1 + \sqrt2\,y_2$, và dạng này không có không điểm nguyên nào ngoài $0$, nên $V(I) = 0$. Với $d = 2$, ta được $\gamma = \frac18$.

Nếu $\lambda_1(Q) \leq Q^{-1/2}$, thì $\lvert q\rvert \leq Q^{1/2}$ và $\lvert\sqrt2\,q - p\rvert \leq Q^{-3/2}$, nên $q \neq 0$. Như trong @exr:dsub-exceptional, $\lvert\sqrt2\,q - p\rvert > 1/(4\lvert q\rvert)$. Vậy $Q^{3/2} < 4\lvert q\rvert \leq 4Q^{1/2}$, và $Q < 4$. Như vậy tập $\mathcal{Q}$ bị chặn, đúng như chứng minh của @thm:dsub-penultimate cho thấy với $V(I) = 0$.
:::

::: solution exr:dsub-quadratic
Cho $f(t) = x_2t^2 + x_1t + x_0$ là đa thức tối tiểu nguyên bản của $\beta$, $x = (x_0, x_1, x_2)$, nên $H(\beta) = \lvert x\rvert$ và $x_2 \neq 0$. Gọi $\beta'$ là nghiệm kia, và giả sử $\lvert\alpha - \beta\rvert \leq \lvert x\rvert^{-3-\delta}$. Từ $x_2(\beta + \beta') = -x_1$, ta được $\lvert x_2(\alpha - \beta')\rvert \leq A\lvert x\rvert$ với $A = 2\lvert\alpha\rvert + 2$. Vậy
$$ \lvert x_0 + x_1\alpha + x_2\alpha^2\rvert = \lvert x_2(\alpha - \beta)(\alpha - \beta')\rvert \leq A\lvert x\rvert^{-2-\delta} . $$
Đặt $q = (x_1, x_2)$. Khi đó $\lvert q\rvert \leq \lvert x\rvert$, nên $\lvert q\rvert^{2+\delta/2}\lVert q \cdot (\alpha, \alpha^2)\rVert \leq A\lvert x\rvert^{-\delta/2} < 1$ với $\lvert x\rvert$ lớn. Các số $1, \alpha, \alpha^2$ độc lập, vì bậc ít nhất là $3$. Theo @cor:dsub-linear-form với $n = 2$, một hệ quả dựa vào @thm:dsub-three, chỉ có hữu hạn $q$. Mỗi $q$ cho $x_0$ là số nguyên gần $-q \cdot (\alpha, \alpha^2)$ nhất, và $x$ cho hai số $\beta$. Chỉ có hữu hạn $x$ với $\lvert x\rvert$ bị chặn.
:::

::: solution exr:dsub-two-forms
Ma trận $M$ có các hàng $(1, 0, 0)$, $(\alpha_1, -1, 0)$, $(\alpha_2, 0, -1)$, và $M^2 = I$. Vậy $M^{-\mathsf T} = M^{\mathsf T}$, và các dạng đối ngẫu là $y_0 + \alpha_1y_1 + \alpha_2y_2$, $-y_1$ và $-y_2$. Với $y_0 = -x_0$, $y_1 = x_1$, $y_2 = x_2$, chúng là các dạng $\alpha_1x_1 + \alpha_2x_2 - x_0$, $x_1$, $x_2$ trong chứng minh của @cor:dsub-linear-form, sai khác dấu.

Cho $\lambda_1(Q) \leq Q^{-\delta}$ đối với $\Pi_c(Q)$. Theo @eq:dsub-dual-minima, $\mu_3 \geq 1/(3\lambda_1) \geq Q^\delta/3$. Vì $\det M^{-\mathsf T} = 1$, áp dụng @eq:dsub-product cho $\Pi^\dagger$, ta được $\mu_1\mu_2 \leq 9.93/\mu_3 \leq 30Q^{-\delta}$. Có thể đổi vai trò của hai hệ, vì đối ngẫu của hệ đối ngẫu là hệ ban đầu. Vậy cả hai hệ quả với $n = 2$ đều dựa vào @thm:dsub-three cho hai hệ đối ngẫu với nhau.
:::

::: solution exr:dsub-lacunary
Chữ số $a_j$ là $1$ khi và chỉ khi $j$ là một lũy thừa của $2$. Có vô hạn chữ số $1$, và các khoảng cách giữa chúng không bị chặn. Một dãy tuần hoàn từ một chỗ nào đó trở đi với vô hạn chữ số $1$ có các khoảng cách bị chặn, nên $\xi$ vô tỉ. Với $k \geq 2$, đặt $U = a_1\cdots a_{2^k}$ và $V = 0^{2^{k-1}}$. Các chữ số tại các vị trí $2^k + 1, \dots, 2^{k+1} - 1$ là $0$, và $2^k + \frac32 \cdot 2^{k-1} \leq 2^{k+1} - 1$. Vậy các chữ số bắt đầu bằng $UV^{3/2}$, với $\lvert U\rvert = 2\lvert V\rvert$ và $\lvert V\rvert \to \infty$. Theo @prop:dsub-repetitions với $w = \frac32$ và $C = 2$, $\xi$ là số siêu việt. Điều này dựa vào @thm:dsub-p-adic, được phát biểu mà không chứng minh.
:::

::: solution exr:dsub-two-places
Nhân mỗi điểm với một lũy thừa của $\ell$, và chia nó cho ước chung lớn nhất của các tọa độ, sao cho $x \in \mathbb{Z}^3$ nguyên thủy và $H(x) = \lvert x\rvert$. Lũy thừa của $\ell$ không làm thay đổi vế nào của @eq:dsub-p-adic. Việc chia cho một thừa số $g$ nguyên tố cùng nhau với $\ell$ chia vế trái cho $g^3$ và không làm thay đổi $H$. Các thay đổi là:

1. *Các vật lồi.* Có các số mũ $c_{iv}$ với $i \leq 3$ và $v \in \{\infty, \ell\}$, có tổng $0$. Các điều kiện $\lvert L_{i\ell}(x)\rvert_\ell \leq Q^{c_{i\ell}}$ xác định một dàn con $\Lambda(Q)$ của $\mathbb{Z}^3$ (nếu mọi $c_{i\ell} \leq 0$; trong trường hợp tổng quát là một dàn trong $\mathbb{Z}[\frac1\ell]^3$). Đối thể tích của nó là tích của các thừa số $\ell$-adic, còn các điều kiện thực cho một hình hộp. Khẳng định của @eq:dsub-product đúng cho vật lồi và dàn này.
2. *Phép đưa về dạng tham số.* Các số mũ $\log\lvert L_{iv}(x)\rvert_v/\log\lvert x\rvert$ nằm trong một tập compact. Bất đẳng thức Liouville tại $\ell$ dùng công thức tích cho các giá trị $L_{i\ell}(x) \neq 0$.
3. *Đa thức.* Đếm bằng @eq:dsub-count cho ba dạng tại mỗi chỗ. Bổ đề Siegel không thay đổi.
4. *Nhỏ, nên bằng không.* Một hệ số $r \neq 0$ của $G$ trong $\mathbb{Z}[\frac1\ell]$ có $\lvert r\rvert_\infty\lvert r\rvert_\ell \geq 1$ theo công thức tích. Chứng minh cho thấy $\lvert r\rvert_\infty\lvert r\rvert_\ell < 1$.
5. *Độ cao và bổ đề Roth.* Các mặt phẳng là hữu tỉ, nên @prop:dsub-dichotomy cần các dạng đối ngẫu tại cả hai chỗ, còn @thm:dsub-roth-lemma không thay đổi.
6. *Bổ đề Davenport và tính đối ngẫu.* Bổ đề Davenport thay đổi số mũ $c_{kv}$ tại chỗ mà ở đó đạt cực tiểu thứ nhất. Vật lồi đối ngẫu dùng vật đối cực tại $\infty$ và dàn đối ngẫu tại $\ell$.
:::

::: solution exr:dsub-one-lean
Chứng minh khẳng định thứ nhất của @exr:dsub-one trong Lean.

```lean
import Mathlib.Analysis.SpecialFunctions.Pow.Real

example (α δ : ℝ) (hα : α ≠ 0) (hδ : 0 < δ) :
    Set.Finite {x : ℤ | x ≠ 0 ∧ |α * x| < |(x : ℝ)| ^ (-δ)} := by
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / |α|)
  apply (Set.finite_Icc (-(N : ℤ)) N).subset
  rintro x ⟨hx0, hx⟩
  have h1 : (1 : ℝ) ≤ |(x : ℝ)| := by
    rw [← Int.cast_abs]; exact_mod_cast Int.one_le_abs hx0
  have h2 : |(x : ℝ)| ^ (-δ) ≤ 1 :=
    Real.rpow_le_one_of_one_le_of_nonpos h1 (by linarith)
  have hpos : 0 < |α| := abs_pos.mpr hα
  have h3 : |(x : ℝ)| < 1 / |α| := by
    rw [lt_div_iff₀ hpos, mul_comm, ← abs_mul]; linarith
  have h4 : ((|x| : ℤ) : ℝ) < (N : ℤ) := by
    rw [Int.cast_abs]; push_cast; linarith
  obtain ⟨h5, h6⟩ := abs_lt.mp (by exact_mod_cast h4 : |x| < (N : ℤ))
  exact ⟨h5.le, h6.le⟩
```
:::
