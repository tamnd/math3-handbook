---
title: "Lời giải"
source: content/A9-lie-algebras/11-highest-weight-modules/solutions.md
source_hash: "6dfa5c1e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hwm-opening
1. Vectơ $e_i \otimes e_j^*$ có trọng $\varepsilon_i - \varepsilon_j$. Vậy các trọng là sáu nghiệm với bội $1$ và $0$ với bội $3$. Môđun phụ hợp có bội $2$ tại $0$. Các điểm còn lại trùng nhau.
2. Tích $e_1^ie_2^je_3^k$ với $i + j + k = 3$ có trọng $i\varepsilon_1 + j\varepsilon_2 + k\varepsilon_3$. Mười trọng là các đỉnh $3\varepsilon_i$ của một tam giác, hai điểm trên mỗi cạnh, và $0$ ở tâm, từ $e_1e_2e_3$. Mọi bội là $1$. Vectơ cần tìm là $e_1^3$.
3. Cho $v = \sum_{i \leq j} c_{ij}e_ie_j$. Khi đó $E_{12}v = c_{12}e_1^2 + 2c_{22}e_1e_2 + c_{23}e_1e_3$, nên $c_{12} = c_{22} = c_{23} = 0$. Bây giờ $E_{23}v = c_{13}e_1e_2 + 2c_{33}e_2e_3$, nên $c_{13} = c_{33} = 0$. Còn lại $v = c_{11}e_1^2$.
:::

::: answer chk:hwm-weights
1. $\varepsilon_1 = \omega_1$, $\varepsilon_2 = -\omega_1 + \omega_2$ và $\varepsilon_3 = -\omega_2$. Chỉ $\varepsilon_1$ là trội.
2. Với $A_2$ ta có $-\omega_1 = (-1, 0)$, rồi $s_1$ cho $(1, -1)$ và $s_2$ cho $(0, 1)$, nên câu trả lời là $\omega_2$. Với $B_2$ và $G_2$ phần tử $-1 = w_0$ thuộc $W$, nên câu trả lời là $\omega_1$.
3. Với $\mathfrak{sl}_2$ thì có: $\langle\tfrac12\alpha_1, \alpha_1\rangle = 1$, và nó là trọng cao nhất của $V(1)$. Với $\mathfrak{sl}_3$ thì không, vì $\langle\tfrac12\alpha_1, \alpha_2\rangle = -\tfrac12$ không phải là một số nguyên.
:::

::: answer chk:hwm-highest
1. $E_{1n}$ là một vectơ như vậy: với $i < j$ móc $[E_{ij}, E_{1n}]$ bằng $0$, vì $j \neq 1$ và $i \neq n$. Trọng của nó là $\varepsilon_1 - \varepsilon_n = \alpha_1 + \dots + \alpha_{n-1}$.
2. Không. Giả sử $(v, v')$ là một vectơ trọng cao nhất có trọng $\nu$ sinh ra $V \oplus V'$. Khi đó $v$ sinh ra $V$ và $v'$ sinh ra $V'$. Vậy cả hai đều khác $0$, và cả hai là các vectơ trọng cao nhất có trọng $\nu$. Trọng cao nhất của một môđun là duy nhất, nên cả hai trọng cao nhất là $\nu$. Nhưng chúng khác nhau.
:::

::: answer chk:hwm-verma
1. $\min(4, 2) + 1 = 3$. Với $\gamma = \alpha_1 + \alpha_2$ các đơn thức là $E_{21}E_{32}v_\lambda$ và $E_{31}v_\lambda$.
2. Môđun tầm thường $\mathbb{C}$ là một môđun trọng cao nhất bất khả quy với trọng cao nhất $0$. Vậy nó là $L(0)$. Các trọng của $N(0)$ là mọi $-\gamma$ với $\gamma \in Q^+$ và $\gamma \neq 0$, với các bội $p(\gamma)$.
:::

::: answer chk:hwm-sl2
1. Theo vô hướng của $c$, $M(\lambda)$ chỉ có thể nằm trong $M(\lambda)$ và trong $M(-\lambda - 2)$. Theo @prop:hwm-sl2-verma trường hợp thứ hai xảy ra khi $m = -\lambda - 2$ là một số nguyên $\geq 0$. Vậy câu trả lời là các số nguyên $\lambda \leq -2$.
2. $e$ đưa mỗi $v_i$ đến $(\lambda - i + 1)v_{i-1}$. Vậy hạt nhân sinh bởi $v_0$ và các $v_i$ với $i \geq 1$ và $i = \lambda + 1$. Số chiều của nó là $2$ nếu $\lambda$ là một số nguyên $\geq 0$, và là $1$ nếu không.
3. $\lambda(h_{\alpha_1}) = 2$ và $\lambda(h_{\alpha_2}) = 0$. Các vectơ là $E_{21}^3v_\lambda$ với trọng $2\varepsilon_1 - 3\alpha_1 = -\varepsilon_1 + 3\varepsilon_2$, và $E_{32}v_\lambda$ với trọng $2\varepsilon_1 - \varepsilon_2 + \varepsilon_3$.
:::

::: answer chk:hwm-finite
1. Chỉ với $\lambda = 0$. Một môđun có số chiều $1$ là một không gian trọng, nên $W$ cố định $\lambda$, và $s_i\lambda = \lambda$ cho $\langle\lambda, \alpha_i\rangle = 0$ với mọi $i$. Môđun $L(0)$ là môđun tầm thường.
2. Chỉ $f_2$. Ở đây $\langle\lambda, \alpha_2\rangle = 0$, nên $f_2v = 0$ như trong chứng minh của @thm:hwm-dominant-finite. Nếu một lũy thừa của $f_1$ triệt tiêu $v$, thì $U(S_1)v$ có số chiều hữu hạn, và $\tfrac12$ là một số nguyên theo @thm:sltw-classification.
3. Các trọng trội $\leq (2, 0)$ là $(2, 0)$ và $(0, 1)$. Các quỹ đạo là $(2, 0), (-2, 2), (0, -2)$ và $(0, 1), (1, -1), (-1, 0)$. Đó là sáu điểm của lũy thừa đối xứng bậc hai.
:::

::: answer chk:hwm-examples
1. Đó là $L(\omega_2)$, với $\omega_2 = \varepsilon_1 + \varepsilon_2$. Đối ngẫu của nó là $L(\omega_{4-2})$, nên nó đẳng cấu với đối ngẫu của nó.
2. Đó là $L(0, 2)$, với các trọng $-2\varepsilon_i$ và $-\varepsilon_i - \varepsilon_j$ với $i < j$.
3. Môđun phụ hợp là một $L(\theta)$ bất khả quy. Dạng Killing cho một đẳng cấu của $\mathfrak{g}$ với $\mathfrak{g}^*$. Vậy $L(\theta) \cong L(-w_0\theta)$, và $-w_0\theta = \theta$.
:::

::: answer chk:hwm-limits
1. Điều kiện là $(\lambda + \rho)(h) = \lambda + 1$ là một số nguyên $\geq 1$. Vậy $\lambda$ là một số nguyên $m \geq 0$, và bước này cho $-m - 2$. Đó là các môđun khả quy $M(m)$ và các môđun con của chúng.
2. $(\lambda + \rho)(h_{\alpha_i}) = \tfrac12$ không phải là một số nguyên với $i = 1, 2$. Với $\beta = \alpha_1 + \alpha_2$ ta có $h_\beta = h_{\alpha_1} + h_{\alpha_2}$ và $(\lambda + \rho)(h_\beta) = 1$. Vậy bước ứng với $\beta$ dẫn đến $\lambda - \alpha_1 - \alpha_2$. Không nghiệm đơn nào cho một bước ở đây.
:::

## Bài tập

::: solution exr:hwm-fundamental-a2
1. Với $\omega_1 = x\alpha_1 + y\alpha_2$ các phương trình là $2x - y = 1$ và $-x + 2y = 0$. Vậy $x = 2y$, $3y = 1$ và $\omega_1 = \tfrac13(2\alpha_1 + \alpha_2)$. Đổi chỗ hai nghiệm cho $\omega_2$.
2. Khi $(\alpha_i, \alpha_i) = 2$ ta có $\langle\lambda, \alpha_i\rangle = (\lambda, \alpha_i)$. Vậy $(\omega_1, \omega_1) = \tfrac13(2 \cdot 1 + 0) = \tfrac23$, và cũng có $(\omega_2, \omega_2) = \tfrac23$, trong khi $(\omega_1, \omega_2) = \tfrac13(2 \cdot 0 + 1) = \tfrac13$. Độ dài là $\sqrt{2/3}$. Cosin của góc là $\tfrac12$, nên góc là $60^\circ$.
:::

::: solution exr:hwm-index-a2
1. Theo @exr:hwm-fundamental-a2, $a\omega_1 + b\omega_2 = \tfrac13(2a + b)\alpha_1 + \tfrac13(a + 2b)\alpha_2$. Vì $2a + b = 3a - (a - b)$ và $a + 2b = 3b + (a - b)$, cả hai hệ số là số nguyên khi và chỉ khi $3$ chia hết $a - b$.
2. Ánh xạ $\Lambda \to \mathbb{Z}/3$, $a\omega_1 + b\omega_2 \mapsto a - b$ là một đồng cấu toàn ánh với hạt nhân $Q$. Nó đưa $0$, $\omega_1$, $\omega_2$ đến $0$, $1$, $-1$.
:::

::: solution exr:hwm-triangles
1. $\varepsilon_1$, $\varepsilon_2 = \varepsilon_1 - \alpha_1$ và $\varepsilon_3 = \varepsilon_1 - \alpha_1 - \alpha_2$. Với đối ngẫu: $-\varepsilon_3$, $-\varepsilon_2 = -\varepsilon_3 - \alpha_2$ và $-\varepsilon_1 = -\varepsilon_3 - \alpha_1 - \alpha_2$.
2. $h_{\alpha_1} = \operatorname{diag}(1, -1, 0)$ và $h_{\alpha_2} = \operatorname{diag}(0, 1, -1)$. Vậy $\varepsilon_1, \varepsilon_2, \varepsilon_3$ cho $(1, 0)$, $(-1, 1)$ và $(0, -1)$. Các trọng $-\varepsilon_3, -\varepsilon_2, -\varepsilon_1$ cho $(0, 1)$, $(1, -1)$ và $(-1, 0)$.
:::

::: solution exr:hwm-partition
1. Nghiệm $\alpha_1 + \alpha_2$ xuất hiện $c$ lần, và $\alpha_1$ và $\alpha_2$ mỗi nghiệm xuất hiện $2 - c$ lần, với $c = 0, 1, 2$.
2. Có ba họ: $\alpha_1 + 2\alpha_2$ một lần; $\alpha_1 + \alpha_2$ và $\alpha_2$ mỗi nghiệm một lần; $\alpha_1$ một lần và $\alpha_2$ hai lần.
3. Các nghiệm đơn là các nghiệm dương. Vậy các hệ số của $\gamma$ cho một họ cho $\gamma$, và $p(\gamma) \geq 1$. Trong một họ cho $k\alpha_i$ không thể xuất hiện nghiệm dương nào có hệ số dương tại một nghiệm đơn khác. Nghiệm dương duy nhất không có hệ số như vậy là $\alpha_i$, vì không có bội dương nào khác của $\alpha_i$ là một nghiệm. Vậy $\alpha_i$ xuất hiện $k$ lần, và đây là họ duy nhất.
:::

::: solution exr:hwm-index-rank-two
1. Với $B_2$ ta có $\omega_1 = \alpha_1 + \alpha_2$ và $\omega_2 = \tfrac12(\alpha_1 + 2\alpha_2)$. Vậy $a\omega_1 + b\omega_2 = (a + \tfrac b2)\alpha_1 + (a + b)\alpha_2$, và nó thuộc $Q$ khi và chỉ khi $b$ chẵn. Thương có cấp $2$. Với $G_2$ đặt $\omega = 2\alpha_1 + \alpha_2$. Khi đó $\langle\omega, \alpha_1\rangle = 4 - 3 = 1$ và $\langle\omega, \alpha_2\rangle = -2 + 2 = 0$, nên $\omega = \omega_1$. Theo cùng cách đó $\langle 3\alpha_1 + 2\alpha_2, \alpha_1\rangle = 6 - 6 = 0$ và $\langle 3\alpha_1 + 2\alpha_2, \alpha_2\rangle = -3 + 4 = 1$. Vậy $\Lambda = Q$.
2. Mọi phần tử của $\Lambda$ là hạn chế lên $H$ của một $\sum c_i\varepsilon_i$ nào đó với các số nguyên $c_i$, vì $\omega_k = \varepsilon_1 + \dots + \varepsilon_k$. Các số nguyên này là duy nhất sai khác việc cộng cùng một số nguyên vào tất cả chúng. Vậy $\sum c_i$ được xác định đúng đắn theo môđulô $n$, và ta được một đồng cấu $\Lambda \to \mathbb{Z}/n$ với $\omega_1 \mapsto 1$. Nó là toàn ánh. Nếu $\sum c_i = nc$, thì ta trừ $c$ khỏi mỗi $c_i$ và có thể giả sử $\sum c_i = 0$. Khi đó $\sum c_i\varepsilon_i = \sum_k (c_1 + \dots + c_k)\alpha_k \in Q$. Ngược lại các nghiệm đi đến $0$. Vậy hạt nhân là $Q$, và $\Lambda/Q \cong \mathbb{Z}/n$ sinh bởi lớp của $\omega_1$.
:::

::: solution exr:hwm-finite-dominant
1. Với $\beta = \sum k_i\alpha_i \in \Phi^+$ ta có $(\lambda + \beta)(h) = \lambda(h) + \sum k_i$ với $\sum k_i \geq 1$. Vậy $\lambda + \beta$ không phải là một trọng, và $L_\beta v \subseteq V_{\lambda + \beta} = 0$.
2. Vectơ $v$ sinh ra $V$, nên $V$ là một môđun trọng cao nhất với trọng cao nhất $\lambda$. Theo @thm:hwm-structure mỗi trọng khác là $\mu = \lambda - \sum k_i\alpha_i$ với các số nguyên $k_i \geq 0$, không phải tất cả là $0$. Vậy $\lambda(h) - \mu(h) = \sum k_i \geq 1$.
3. Theo @prop:hwm-weights-integral, $\lambda \in \Lambda$, và $s_i\lambda = \lambda - \langle\lambda, \alpha_i\rangle\alpha_i$ là một trọng. Vậy $\lambda(h) - (s_i\lambda)(h) = \langle\lambda, \alpha_i\rangle$ bằng $0$ hoặc ít nhất là $1$ theo phần 2. Do đó $\lambda$ là trội, và $V \cong L(\lambda)$ theo @thm:hwm-classification. Tính duy nhất của $\lambda$ nằm trong phần 2: số $\lambda(h)$ là số lớn nhất chỉ với một trọng.
:::

::: solution exr:hwm-sl-n-fundamental
1. Cho $w = \sum c_Se_S$ bị mọi $E_{i,i+1}$ triệt tiêu, và cho $S \neq \{1, \dots, k\}$. Khi đó có $i$ với $i + 1 \in S$ và $i \notin S$. Vectơ $E_{i,i+1}w$ là tổng của các $\pm c_Te_{T'}$ trên mọi $T$ với $i + 1 \in T$, $i \notin T$, trong đó $T'$ là $T$ với $i$ thay cho $i + 1$. Các tập $T'$ khác nhau, nên $c_S = 0$. Do đó $w$ là một bội của $e_1 \wedge \dots \wedge e_k$. Theo định lý Weyl môđun là một tổng trực tiếp của các môđun bất khả quy. Mỗi môđun trong số đó có một vectơ trọng cao nhất (@prop:hwm-finite-dominant), và các vectơ này độc lập tuyến tính. Vậy có một hạng tử trực tiếp.
2. Cho $u_k = e_1 \wedge \dots \wedge e_k$, và lấy $p_k$ thừa số $\Lambda^k\mathbb{C}^n$ với mỗi $k$. Cho $u$ là tích tensor của các vectơ $u_k$, mỗi vectơ $p_k$ lần. Nó khác $0$. Một phần tử $x \in \mathfrak{g}$ tác động lên một tích tensor như tổng các tác động của nó lên các thừa số. Vậy $\mathfrak{n}^+u = 0$, và $u$ có trọng $\sum p_k\omega_k$. Khi mọi $p_k$ là $0$, lấy môđun tầm thường.
3. Môđun con $U(\mathfrak{g})u$ là một môđun trọng cao nhất hữu hạn chiều với trọng cao nhất $\lambda = \sum p_k\omega_k$. Theo @cor:hwm-irreducible nó bất khả quy, nên nó là $L(\lambda)$. Theo @prop:hwm-lattice-basis mọi trọng trội đều có dạng này.
:::

::: solution exr:hwm-verma-free
1. Cho $h_i' = h_i - \lambda(h_i)$. Với các số mũ $a$ và $c$ cố định, các tích $y^ah_1^{b_1} \cdots h_\ell^{b_\ell}x^c$ và $y^a(h_1')^{b_1} \cdots (h_\ell')^{b_\ell}x^c$ sinh ra cùng một không gian, vì các $h_i$ giao hoán. Khai triển của tích thứ hai có tích thứ nhất làm số hạng bậc cao nhất. Vậy theo định lý PBW các tích $y^a(h')^bx^c$ cũng là một cơ sở của $U(\mathfrak{g})$. Cho $J$ là không gian sinh bởi các tích với $(b, c) \neq (0, 0)$. Các tích còn lại là các $y^a$, một cơ sở của $U(\mathfrak{n}^-)$. Vậy $U(\mathfrak{g}) = U(\mathfrak{n}^-) \oplus J$, và ta phải chứng tỏ rằng $J = I_\lambda$.

Nếu $(b, c) \neq (0, 0)$, thì thừa số cuối của $y^a(h')^bx^c$ là một $x_j$ hoặc một $h_i'$ nào đó. Vậy $J \subseteq I_\lambda$. Với chiều ngược lại, cho $\chi : U(\mathfrak{b}) \to \mathbb{C}$ là đồng cấu đại số với $\chi(h) = \lambda(h)$ và $\chi(\mathfrak{n}^+) = 0$. Nó tồn tại vì $[\mathfrak{b}, \mathfrak{b}] \subseteq \mathfrak{n}^+$. Nó bằng $0$ trên các phần tử cơ sở $(h')^bx^c$ với $(b, c) \neq (0, 0)$ và bằng $1$ trên $1$. Vậy không gian $K$ sinh bởi các phần tử này là hạt nhân của $\chi$, và $K$ là một iđêan của $U(\mathfrak{b})$. Bây giờ $U(\mathfrak{g}) = U(\mathfrak{n}^-)U(\mathfrak{b})$ và $J = U(\mathfrak{n}^-)K$. Các phần tử sinh của $I_\lambda$ nằm trong $K$, nên
$$ I_\lambda \subseteq U(\mathfrak{g})K = U(\mathfrak{n}^-)U(\mathfrak{b})K = U(\mathfrak{n}^-)K = J . $$

2. Theo phần 1 các lớp của các $y^a$ là một cơ sở. Cho $\overline{1}$ là lớp của $1$. Nó khác $0$, và nó sinh ra thương. Với $h \in H$, $h\overline{1} = \lambda(h)\overline{1}$, vì $h - \lambda(h) \in I_\lambda$. Ngoài ra $x\overline{1} = 0$ với $x \in \mathfrak{n}^+$.

3. Theo tính chất phổ dụng có một đồng cấu $\varphi : M(\lambda) \to U(\mathfrak{g})/I_\lambda$ với $\varphi(v_\lambda) = \overline{1}$. Các phần tử $u \otimes 1$ sinh ra không gian $M(\lambda)$, và mỗi $u$ là một tổng của các tích $y^aw$ với $w \in U(\mathfrak{b})$. Vì $y^aw \otimes 1 = \chi(w)y^a \otimes 1$, các vectơ $y^av_\lambda$ sinh ra không gian $M(\lambda)$. Bây giờ $\varphi$ đưa chúng đến cơ sở của phần 2. Vậy chúng độc lập tuyến tính, và $\varphi$ là song ánh.
:::

::: solution exr:hwm-sl2-verma
1. Các số $\lambda - 2i$ khác nhau, nên mọi không gian trọng là một đường thẳng $\mathbb{C}v_i$. Theo @lem:hwm-weights, $W$ là tổng của một số đường thẳng này, và $i$ tồn tại. Nếu $i \geq 1$, thì $ev_i \in W$ là một bội của $v_{i-1}$, vectơ này không thuộc $W$. Vậy $ev_i = 0$. Với $i = 0$ điều này cũng đúng.
2. Vectơ $v_i$ là một vectơ trọng cao nhất có trọng $\mu = \lambda - 2i$. Cũng như với $v_0$, $cv_i = \tfrac12\mu(\mu + 2)v_i$. Vậy
$$ 0 = (\lambda - \mu)(\lambda + \mu + 2) = 4i(\lambda - i + 1) . $$
Vậy $i = 0$ hoặc $i = \lambda + 1$. Trong trường hợp thứ hai $\lambda = i - 1$ là một số nguyên $\geq 0$. Các vectơ $f^kv_i$ là các bội khác không của $v_{i+k}$, nên $W$ chứa mọi $v_j$ với $j \geq i$, và không chứa vectơ nào khác trong số các vectơ cơ sở. Vậy các môđun con là $0$ và $M(\lambda)$, và với một số nguyên $\lambda \geq 0$ còn có không gian sinh bởi $v_{\lambda+1}, v_{\lambda+2}, \dots$. Không gian này là một môđun con, vì $ev_{\lambda+1} = 0$.
3. Các đồng cấu $M(\mu) \to M(\lambda)$ ứng với các vectơ $w$ có trọng $\mu$ trong $M(\lambda)$ với $ew = 0$. Không gian trọng là một đường thẳng hoặc $0$. Vậy số chiều là $1$ nếu $\mu = \lambda$, hoặc nếu $\lambda$ là một số nguyên $\geq 0$ và $\mu = -\lambda - 2$. Nó là $0$ trong mọi trường hợp khác.
:::

::: solution exr:hwm-endomorphisms
1. Cho $v$ sinh ra $V$ và cho $\varphi : V \to V$ là một đồng cấu. Khi đó $\varphi(v)$ có trọng $\lambda$, và $V_\lambda = \mathbb{C}v$. Vậy $\varphi(v) = sv$ với một số $s$. Với $u \in U(\mathfrak{g})$, $\varphi(uv) = u\varphi(v) = suv$. Vậy $\varphi = s$ trên $V = U(\mathfrak{g})v$.
2. Cho $z$ thuộc tâm. Ánh xạ $w \mapsto zw$ giao hoán với $U(\mathfrak{g})$, nên nó là một đồng cấu $V \to V$. Theo phần 1 nó là một số. Cho $z$ tác động lên $M(\lambda)$ như số $s$. Khi đó nó tác động như $s$ lên mọi thương của $M(\lambda)$, và $V$ là một trong số đó.
:::

::: solution exr:hwm-depth
1. Ở độ sâu $k$ các giá trị với $(a, b) = (k, 0), (k - 1, 1), \dots, (0, k)$ là $1$; $1, 1$; $1, 2, 1$; $1, 2, 2, 1$; $1, 2, 3, 2, 1$. Vậy $d_0, \dots, d_4 = 1, 2, 4, 6, 9$. Giá trị tại $(1, 1)$ là $2$ và giá trị tại $(2, 2)$ là $3$.
2. Theo cùng thứ tự các giá trị là $1$; $1, 1$; $1, 2, 1$; $1, 2, 3, 1$; $1, 2, 4, 3, 1$. Các tổng là $1, 2, 4, 7, 11$.
3. Một họ dùng $\alpha_1 + \alpha_2$ đúng $c$ lần có độ sâu $k$ nếu $\alpha_1$ và $\alpha_2$ xuất hiện tổng cộng $k - 2c$ lần. Điều này cho $k - 2c + 1$ họ. Vậy $d_k = \sum_{0 \leq c \leq k/2} (k - 2c + 1)$. Với $k = 2r$ đây là tổng các số lẻ từ $1$ đến $2r + 1$, tức là $(r + 1)^2 = (k + 2)^2/4$. Với $k = 2r + 1$ nó là tổng các số chẵn từ $2$ đến $2r + 2$, tức là $(r + 1)(r + 2) = ((k + 2)^2 - 1)/4$. Trong cả hai trường hợp đây là $\lfloor (k + 2)^2/4 \rfloor$.
:::

::: solution exr:hwm-lean
```lean
import Mathlib

example (L M : Type*) [LieRing L] [LieAlgebra ℂ L] [LieRing.IsNilpotent L]
    [AddCommGroup M] [Module ℂ M] [LieRingModule L M] [LieModule ℂ L M]
    (χ ψ : L → ℂ) (h : χ ≠ ψ) :
    Disjoint (LieModule.genWeightSpace M χ) (LieModule.genWeightSpace M ψ) := by
  exact (LieModule.iSupIndep_genWeightSpace ℂ L M).pairwiseDisjoint h
```

Định lý nói rằng mỗi không gian có giao bằng $0$ với tổng của mọi không gian khác. Bổ đề `iSupIndep.pairwiseDisjoint` lấy một trong các không gian khác đó.
:::

::: solution exr:hwm-structure
1. Cho $w \in V'$ và $u' \in U(\mathfrak{g})$. Khi đó $\xi(uu'w) = 0$ với mọi $u$, nên $u'w \in V'$. Vậy $V'$ là một môđun con. Vì $\xi(1 \cdot v) = 1$, $v \notin V'$ và $V' \neq V$. Cho $W \neq V$ là một môđun con và $w \in W$. Nếu $\xi(w) \neq 0$, thì thành phần của $w$ trong $V_\lambda = \mathbb{C}v$ là một bội khác không của $v$. Theo @lem:hwm-weights nó thuộc $W$, và khi đó $W = V$, một mâu thuẫn. Vậy $\xi = 0$ trên $W$. Với $w \in W$ và $u \in U(\mathfrak{g})$ ta có $uw \in W$ và $\xi(uw) = 0$. Vậy $W \subseteq V'$.
2. Cho $w \in V$ sao cho $\xi(uw) = 0$ với mọi $u \in U(\mathfrak{n}^+)$. Theo định lý PBW $U(\mathfrak{g})$ sinh bởi các tích $y^ah^bx^c$, trong đó $h^b$ là một đơn thức theo $h_1, \dots, h_\ell$. Nếu $a \neq 0$, thì $y^ah^bx^cw$ thuộc tổng của các không gian $L_{-\beta}V_\mu \subseteq V_{\mu - \beta}$. Mọi $\mu$ đều $\leq \lambda$, nên $\mu - \beta \neq \lambda$, và $\xi$ bằng $0$ trên đó. Nếu $a = 0$, thì $h^b$ nhân thành phần có trọng $\lambda$ với một số $s$, và $\xi(h^bx^cw) = s\xi(x^cw) = 0$.
3. Viết $e_1 = E_{12}$, $e_2 = E_{23}$, $f_1 = E_{21}$, $f_2 = E_{32}$. Ta dùng $[e_i, f_i] = h_{\alpha_i}$ và $[e_1, f_2] = [e_2, f_1] = 0$. Vectơ $f_2v$ có giá trị $b - 2$ đối với $h_{\alpha_2}$ và $a + 1$ đối với $h_{\alpha_1}$. Vậy $e_1f_1f_2v = (a + 1)f_2v$ và $e_2f_1f_2v = bf_1v$. Theo cùng cách đó $e_1f_2f_1v = af_2v$ và $e_2f_2f_1v = (b + 1)f_1v$. Điều này cho bảng sau.

| | $f_1f_2v$ | $f_2f_1v$ |
|---|---|---|
| $e_2e_1$ | $(a + 1)b\,v$ | $ab\,v$ |
| $e_1e_2$ | $ab\,v$ | $a(b + 1)\,v$ |

Các vectơ $f_1f_2v$ và $f_2f_1v$ là một cơ sở của không gian trọng của $\lambda - \alpha_1 - \alpha_2$, vì $[f_1, f_2] = -E_{31}$. Các tích $e_2e_1$ và $e_1e_2$ sinh ra phần của $U(\mathfrak{n}^+)$ nâng trọng này lên $\lambda$. Vậy theo phần 2 không gian $N(\lambda)$ tại trọng này là hạt nhân của ma trận, và $\dim L(\lambda)_{\lambda - \alpha_1 - \alpha_2}$ là hạng của nó. Định thức là
$$ ab\bigl((a + 1)(b + 1) - ab\bigr) = ab(a + b + 1) . $$
Hạng là $2$ nếu $ab(a + b + 1) \neq 0$. Nó là $0$ nếu $a = b = 0$. Trong mọi trường hợp khác có một phần tử nào đó khác $0$, và hạng là $1$.

Môđun phụ hợp có $a = b = 1$. Hạng là $2$, tức bội ở tâm của hình lục giác. Với $\mathbb{C}^3$ có $(1, 0)$, đối ngẫu của nó có $(0, 1)$ và $S^2\mathbb{C}^3$ có $(2, 0)$ hạng là $1$, như trong các hình.
:::

::: solution exr:hwm-dominant-finite
1. Theo @lem:hwm-simple-step mỗi $f_i^{m_i+1}v$ là một vectơ trọng cao nhất có trọng $\lambda - (m_i + 1)\alpha_i$. Các trọng của môđun con mà nó sinh ra đều $\leq \lambda - (m_i + 1)\alpha_i < \lambda$. Vậy $N'_\lambda = 0$, và ảnh $\bar v$ của $v$ trong $V = M(\lambda)/N'$ khác $0$.
2. Trong $V$ ta có $f_i^{m_i+1}\bar v = 0$ theo định nghĩa của $N'$. Tính bất khả quy của $L(\lambda)$ chỉ được dùng cho bước đầu tiên này. Tập các vectơ mà một lũy thừa của $f_i$ triệt tiêu là một môđun con theo @eq:hwm-leibniz, và nó chứa $\bar v$, vectơ sinh ra $V$. Các trọng của $V$ đều $\leq \lambda$, nên các lũy thừa của $e_i$ triệt tiêu mỗi vectơ. Hai bước cuối chỉ dùng điều này, @thm:hwm-structure và @prop:sltw-symmetric. Vậy $W$ hoán vị các trọng của $V$, có hữu hạn trọng, và $\dim V$ hữu hạn.
3. $V$ là một môđun trọng cao nhất hữu hạn chiều, nên nó bất khả quy (@cor:hwm-irreducible). Do đó $N'$ là một môđun con tối đại, và nó là $N(\lambda)$, môđun con tối đại duy nhất (@thm:hwm-structure).
4. Ở đây $m_1 = 1$ và $m_2 = 0$, nên các hệ thức là $f_1^2v = 0$ và $f_2v = 0$. Không gian có trọng $\lambda - \alpha_1 - \alpha_2$ sinh bởi $f_1f_2v = 0$ và $f_2f_1v$. Các trọng của phần của $N'$ sinh bởi $f_1^2v$ đều $\leq \lambda - 2\alpha_1$, nên chúng không chứa trọng này. Trong môđun con sinh bởi $f_2v$ chỉ các bội của $f_1f_2v$ có trọng này. Không gian có số chiều $2$ trong $M(\lambda)$, nên số chiều là $2 - 1 = 1$. Đó là trọng $\varepsilon_3$ của $\mathbb{C}^3$.
:::

::: solution exr:hwm-dual
1. Theo @thm:hwm-dominant-finite, $\dim V_{w_0\lambda} = \dim V_\lambda = 1$. Nếu $w_0\lambda - \alpha_i$ là một trọng, thì $w_0^{-1}(w_0\lambda - \alpha_i) = \lambda - w_0^{-1}\alpha_i$ cũng là một trọng. Vì $w_0^{-1}\alpha_i$ là một nghiệm âm, trọng này $> \lambda$, một mâu thuẫn. Vậy $f_iu = 0$.
2. Với $h \in H$, $(h\xi)(x) = -\xi(hx)$ là $-(w_0\lambda)(h)\xi(x)$ với $x$ trong mỗi không gian trọng. Vậy $\xi$ có trọng $-w_0\lambda$. Vectơ $e_i\xi$ là $x \mapsto -\xi(e_ix)$. Nó chỉ có thể khác không trên $V_{w_0\lambda - \alpha_i} = 0$, nên $e_i\xi = 0$. Theo @lem:hwm-generators, $\xi$ là một vectơ trọng cao nhất. Môđun con $N = U(\mathfrak{g})\xi$ có số chiều hữu hạn, nên $N \cong L(-w_0\lambda)$ theo @cor:hwm-irreducible. Các vectơ của $V$ mà trên đó toàn bộ $N$ bằng $0$ tạo thành một môđun con không chứa $u$, nên nó là $0$. Do đó $N = V^*$.
3. Ánh xạ $v \otimes w \mapsto v \wedge w$ giao hoán với $\mathfrak{g}$, vì $x$ tác động lên một tích ngoài như tổng các tác động của nó lên các thừa số. Một $x \in \mathfrak{sl}_n$ tác động lên $e_1 \wedge \dots \wedge e_n$ như vết của nó, và vết này bằng $0$. Vậy $v \mapsto (w \mapsto v \wedge w)$ là một đồng cấu $\Lambda^k\mathbb{C}^n \to (\Lambda^{n-k}\mathbb{C}^n)^*$. Nó khác $0$, vì $e_S \wedge e_{S'} \neq 0$ với phần bù $S'$ của $S$. Cả hai môđun bất khả quy, nên nó là một đẳng cấu. Đổi chỗ $k$ và $n - k$.
4. $L(a, b)^* \cong L(b, a)$, nên điều kiện là $a = b$.
:::

::: solution exr:hwm-small-modules
1. Các trọng theo tọa độ $(p_1, p_2)$ là $(0, 1)$, rồi $(0, 1) - (-1, 2) = (1, -1)$, rồi $(1, -1) - (2, -2) = (-1, 1)$, và $(-1, 1) - (-1, 2) = (0, -1)$. Chúng khác nhau. Cho $v_1 = v$, $v_2 = f_2v_1$, $v_3 = f_1v_2$ và $v_4 = f_2v_3$. Theo @ex:hwm-b2 mọi trọng có bội $1$. Vậy mọi $f_i$ hoặc $e_i$ không được liệt kê dẫn đến một trọng không xuất hiện, và bằng $0$. Đối với $S_2$ vectơ $v_1$ nguyên thủy có trọng $1$, nên $v_2 \neq 0$ và $e_2v_2 = v_1$. Đối với $S_1$ vectơ $v_2$ nguyên thủy có trọng $1$, nên $v_3 \neq 0$ và $e_1v_3 = v_2$. Đối với $S_2$ vectơ $v_3$ nguyên thủy có trọng $1$, nên $v_4 \neq 0$ và $e_2v_4 = v_3$. Vậy các giá trị khác không là $f_2v_1 = v_2$, $f_1v_2 = v_3$, $f_2v_3 = v_4$, $e_2v_2 = v_1$, $e_1v_3 = v_2$ và $e_2v_4 = v_3$.
2. Các trọng là các tổng của hai trong bốn điểm $\tfrac12(\pm\varepsilon_1 \pm \varepsilon_2)$. Ta được $\pm\varepsilon_1 \pm \varepsilon_2$ mỗi trọng một lần, $\pm\varepsilon_1$ và $\pm\varepsilon_2$ mỗi trọng hai lần, và $0$ bốn lần: $4 + 8 + 4 = 16$. Trọng cao nhất là $2\omega_2$, và $L(0, 2)$ là một hạng tử trực tiếp. Đó là môđun phụ hợp, với tám nghiệm mỗi nghiệm một lần và $0$ hai lần. Còn lại $\pm\varepsilon_1$, $\pm\varepsilon_2$ một lần và $0$ hai lần. Trọng cao nhất trong số chúng là $\omega_1$, và nó cho $L(1, 0)$ với $0$ một lần. Trọng $0$ cuối cùng cho $L(0, 0)$. Vậy môđun là $L(0, 2) \oplus L(1, 0) \oplus L(0, 0)$, với các số chiều $10 + 5 + 1$.
3. Nếu $x \neq 0$ có trọng $\mu$ với $e_ix = 0$ và $m = \langle\mu, \alpha_i\rangle > 0$, thì $f_i^kx \neq 0$ với $k \leq m$ (@thm:sltw-classification). Bắt đầu với $\omega_1 = 2\alpha_1 + \alpha_2$, ở đó $\langle\omega_1, \alpha_1\rangle = 1$. Các trọng trên đường đi là $2\alpha_1 + \alpha_2$, $\alpha_1 + \alpha_2$, $\alpha_1$, $0$, $-\alpha_1$, $-\alpha_1 - \alpha_2$, $-2\alpha_1 - \alpha_2$. Các số mà ta cần là $\langle\alpha_1 + \alpha_2, \alpha_2\rangle = 1$, $\langle\alpha_1, \alpha_1\rangle = 2$, $\langle-\alpha_1, \alpha_2\rangle = 1$ và $\langle-\alpha_1 - \alpha_2, \alpha_1\rangle = 1$. Ở đầu mỗi dây này $e_i$ cho $0$. Thật vậy, $\alpha_1 + 2\alpha_2$, $2\alpha_1$, $-\alpha_1 + \alpha_2$ và $-\alpha_2$ không phải là nghiệm ngắn cũng không phải là $0$, nên chúng không phải là các trọng. Do đó cả bảy vectơ đều khác không.
4. Các trọng là các tổng của hai phần tử khác nhau trong danh sách gồm sáu nghiệm ngắn và $0$. Một nghiệm dài là tổng của hai nghiệm ngắn có góc $60^\circ$, theo một cách. Một nghiệm ngắn $\beta$ là $\beta + 0$ và cũng là tổng của hai nghiệm kề nó trong hình lục giác, nên nó có bội $2$. Trọng $0$ là $\beta + (-\beta)$ theo $3$ cách. Tổng là $6 + 12 + 3 = 21$. Trọng cao nhất là $\omega_2$, nên $L(0, 1)$ là một hạng tử trực tiếp, với mọi nghiệm một lần và $0$ hai lần. Còn lại các nghiệm ngắn một lần và $0$ một lần, đó là các trọng của $L(1, 0)$. Theo @cor:hwm-finite-classification phần còn lại là một tổng trực tiếp của các môđun $L(\mu)$, và trọng cao nhất $\omega_1$ của nó cho hạng tử trực tiếp $L(1, 0)$ có số chiều $7$.
:::

::: solution exr:hwm-verma-maps
Viết $e_1 = E_{12}$ và $e_2 = E_{23}$. Vì $E_{13} = [e_1, e_2]$, một vectơ trọng mà $e_1$ và $e_2$ triệt tiêu là một vectơ trọng cao nhất hoặc $0$. Ta có $\lambda(h_{\alpha_1}) = A - 1$ và $\lambda(h_{\alpha_2}) = B - 1$. Trong $U(\mathfrak{n}^-)$ cho $f_3 = [f_1, f_2] = -E_{31}$. Nó giao hoán với $f_1$ và $f_2$, vì $2\alpha_1 + \alpha_2$ và $\alpha_1 + 2\alpha_2$ không phải là các nghiệm.

1. Cho $w = (c_1f_1f_2 + c_2f_2f_1)v_\lambda$. Các quy tắc giao hoán cho
$$ e_1w = (c_1A + c_2(A - 1))f_2v_\lambda, \qquad e_2w = (c_1(B - 1) + c_2B)f_1v_\lambda . $$
Với $B = 1 - A$ hệ số thứ hai là $-(c_1A + c_2(A - 1))$. Vậy $c_1 = A - 1$, $c_2 = -A$ là một nghiệm của hệ, và hai số này không đồng thời bằng $0$. Các vectơ $f_1f_2v_\lambda$ và $f_2f_1v_\lambda$ độc lập tuyến tính, nên $w \neq 0$.

2. Toán tử $\operatorname{ad} f_1$ là một phép suy dẫn của $U(\mathfrak{n}^-)$ với $f_2 \mapsto f_3 \mapsto 0$. Vậy
$$ (\operatorname{ad} f_1)^k(f_2^n) = n(n - 1) \cdots (n - k + 1)\, f_2^{n-k}f_3^k , $$
và nó bằng $0$ với $k > n$. Trong cơ sở PBW $f_1^if_2^jf_3^k$ phần tử $F(A)$ là một tổ hợp của các đơn thức khác nhau $f_1^{n-k}f_2^{n-k}f_3^k$. Hệ số ứng với $k = 0$ là $1$. Vậy $F(A) \neq 0$.

Cho $l$ và $r$ là phép nhân trái và phép nhân phải với $f_1$. Chúng giao hoán, và $r = l - \operatorname{ad} f_1$. Vậy với một số nguyên $A \geq n$
$$ f_2^nf_1^A = r^A(f_2^n) = \sum_{k=0}^{A} (-1)^k \binom{A}{k} f_1^{A-k}(\operatorname{ad} f_1)^k(f_2^n) = f_1^{A-n}F(A) , $$
vì các số hạng với $k > n$ bằng $0$.

3. Vì $\lambda(h_{\alpha_1}) = A - 1 \geq 0$ là một số nguyên, $f_1^Av_\lambda$ là một vectơ trọng cao nhất có trọng $\lambda - A\alpha_1$ (@lem:hwm-simple-step). Giá trị của trọng này tại $h_{\alpha_2}$ là $B - 1 + A = n - 1 \geq 0$. Vậy theo cùng bổ đề đó $f_2^nf_1^Av_\lambda$ bằng $0$ hoặc là một vectơ trọng cao nhất. Cho $z = F(A)v_\lambda$ và $q = A - n \geq 0$. Theo phần 2, $e_1$ và $e_2$ triệt tiêu $f_1^qz$.

Theo @cor:pbw-domain và @prop:hwm-verma-free, $f_1$ là đơn ánh trên $M(\lambda)$. Vì $e_2$ giao hoán với $f_1$, $f_1^qe_2z = e_2f_1^qz = 0$. Vậy $e_2z = 0$. Trọng của $z$ là $\lambda - n\beta$, và giá trị của nó tại $h_{\alpha_1}$ là $A - 1 - n = q - 1$. Nếu $q = 0$, thì đã có $e_1z = 0$. Nếu $q \geq 1$, thì theo @eq:sltw-commutation
$$ 0 = e_1f_1^qz = f_1^qe_1z + qf_1^{q-1}(h_{\alpha_1} - q + 1)z = f_1^qe_1z , $$
và $e_1z = 0$. Theo phần 2, $z \neq 0$. Vậy $z$ là một vectơ trọng cao nhất.

4. Cố định $n$ và cho $A$ thay đổi, với $B = n - A$. Các hệ số của $F(A)$ trong cơ sở PBW là các đa thức theo $A$. Với $u$ trong cơ sở này, $e_iuv_\lambda$ là một tổ hợp của các vectơ cơ sở với các hệ số là các đa thức theo $\lambda(h_{\alpha_1}) = A - 1$ và $\lambda(h_{\alpha_2}) = n - A - 1$. Vậy các hệ số của $e_iF(A)v_\lambda$ là các đa thức theo $A$. Theo phần 3 chúng bằng $0$ với mọi số nguyên $A \geq n$. Một đa thức có vô hạn không điểm thì bằng $0$. Vậy $e_1$ và $e_2$ triệt tiêu $F(A)v_\lambda$ với mọi $A \in \mathbb{C}$, và vectơ này khác $0$ theo phần 2.

Vậy một bước ứng với nghiệm $\beta$ cho một đồng cấu khác không $M(\lambda - n\beta) \to M(\lambda)$. Với các nghiệm đơn @lem:hwm-simple-step cho một đồng cấu như vậy. Mọi ánh xạ này là đơn ánh (@prop:hwm-verma-injective). Vậy hợp thành của các ánh xạ dọc theo một xích khác $0$.
:::

::: solution exr:hwm-harish-chandra
1. Theo định lý PBW các tích $y^ah^bx^c$ là một cơ sở của $U(\mathfrak{g})$, trong đó $h^b$ là một đơn thức theo $h_1, \dots, h_\ell$. Các tích với $a = 0$ và $c = 0$ là một cơ sở của $U(H)$. Ta chứng tỏ rằng các tích còn lại sinh ra không gian $R = \mathfrak{n}^-U(\mathfrak{g}) + U(\mathfrak{g})\mathfrak{n}^+$. Mỗi tích trong số đó bắt đầu bằng một $y_j$ nào đó hoặc kết thúc bằng một $x_j$ nào đó, nên nó thuộc $R$. Ngược lại, cho $y \in \mathfrak{n}^-$. Tích $y\,y^ah^bx^c$ là một tổng các số hạng $y^{a'}h^bx^c$. Ở đây $yy^a$ thuộc $\mathfrak{n}^-U(\mathfrak{n}^-)$, nên chỉ các $a' \neq 0$ xuất hiện: đồng cấu đại số $U(\mathfrak{n}^-) \to \mathbb{C}$ với $\mathfrak{n}^- \mapsto 0$ đưa $yy^a$ đến $0$ và lấy ra hệ số của $1$. Theo cùng cách đó $y^ah^bx^cx$ với $x \in \mathfrak{n}^+$ là một tổng các số hạng với $c' \neq 0$.

2. Nếu $u \in U(H)$, thì $\pi(uh) = uh$, và $\psi(uh) = \psi(u)\lambda(h)$. Nếu $u \in \mathfrak{n}^-U(\mathfrak{g})$, thì $uh$ cũng nằm trong đó, và cả hai vế bằng $0$. Nếu $u = u'x$ với $x \in \mathfrak{n}^+$, thì $uh = u'hx + u'[x, h]$. Phần tử này thuộc $U(\mathfrak{g})\mathfrak{n}^+$, và cả hai vế bằng $0$. Theo phần 1 ba trường hợp này là đủ. Đẳng thức thứ hai đúng vì $ux \in U(\mathfrak{g})\mathfrak{n}^+$ và $\pi(ux) = 0$.

3. Cho $u \in J_\lambda$ và $u'' \in U(\mathfrak{g})$. Khi đó $\psi(u'u''u) = 0$ với mọi $u'$, nên $u''u \in J_\lambda$. Vậy $J_\lambda$ là một iđêan trái. Vì $\psi(1 \cdot 1) = 1$, $1 \notin J_\lambda$. Theo phần 2, $\psi(u'x) = 0$ và $\psi(u'(h - \lambda(h))) = 0$ với mọi $u'$. Vậy $J_\lambda$ chứa các phần tử này.

4. Cho $K \neq U(\mathfrak{g})$ là một iđêan trái chứa $\mathfrak{n}^+$ và mọi $h - \lambda(h)$. Môđun $V = U(\mathfrak{g})/K$ sinh bởi lớp $\overline{1} \neq 0$. Lớp này có trọng $\lambda$, và $\mathfrak{n}^+$ triệt tiêu nó. Vậy $V$ là một môđun trọng cao nhất, và $V_\lambda = \mathbb{C}\overline{1}$ (@thm:hwm-structure).

Cho $u \in U(\mathfrak{g})$. Theo phần 1 ta có thể viết $u = \pi(u) + u_1 + u_2$ với $u_1 \in \mathfrak{n}^-U(\mathfrak{g})$ và $u_2 \in U(\mathfrak{g})\mathfrak{n}^+$. Khi đó $\pi(u)\overline{1} = \psi(u)\overline{1}$ và $u_2\overline{1} = 0$. Vectơ $u_1\overline{1}$ nằm trong tổng của các không gian $V_\mu$ với $\mu \neq \lambda$, vì $\mathfrak{n}^-$ hạ các trọng. Vậy $\psi(u)$ là hệ số của $\overline{1}$ trong $u\overline{1}$. Nếu $u \in K$, thì $u\overline{1} = 0$, nên $\psi(u) = 0$. Với $u \in K$ và $u' \in U(\mathfrak{g})$ ta có $u'u \in K$, và $\psi(u'u) = 0$. Vậy $K \subseteq J_\lambda$.

Vậy $J_\lambda$ chứa mọi $K$ như vậy. Một iđêan trái khác $U(\mathfrak{g})$ chứa $J_\lambda$ là một $K$ như vậy, nên $J_\lambda$ tối đại. Nó là iđêan trái tối đại duy nhất chứa các phần tử này. Thương $U(\mathfrak{g})/J_\lambda$ bất khả quy, và nó là một môđun trọng cao nhất với trọng cao nhất $\lambda$. Theo @thm:hwm-classification nó đẳng cấu với $L(\lambda)$.
:::
