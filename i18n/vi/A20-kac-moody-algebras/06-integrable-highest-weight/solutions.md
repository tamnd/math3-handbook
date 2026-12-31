---
title: "Lời giải"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/solutions.md
source_hash: "40e0a449"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ihwm-opening

1. Từ này có hai chữ $f_0$ và một chữ $f_1$, nên trọng của nó là $\Lambda_0 - (2, 1) = \Lambda_0 - 2\alpha_0 - \alpha_1 = \Lambda_0 + \alpha_1 - 2\delta$. Đặt $y = f_1 f_0 v$, có trọng $\Lambda_0 - \delta$, với $\langle \Lambda_0 - \delta, \alpha_0^\vee \rangle = 1$. Ở đây $e_0 y = f_1 e_0 f_0 v = f_1 v = 0$. Vậy $e_0 f_0 y = f_0 e_0 y + \alpha_0^\vee y = y = f_1 f_0 v$.
2. Với $u = v$ trọng là $\Lambda_0$, nên lập luận rằng $U(\mathfrak{g})u$ là môđun con thực sự không còn đúng: $U(\mathfrak{g})v$ là toàn bộ $V$.
:::

::: answer chk:ihwm-verma

1. Theo @lem:sltw-commutation, $e_1 f_1^{m+1} v_\Lambda = (m + 1) f_1^m (\alpha_1^\vee - m) v_\Lambda = (m + 1)(m - m) f_1^m v_\Lambda = 0$. Vì $\mathfrak{n}_+ = \mathbb{C}e_1$, vectơ này bị $\mathfrak{n}_+$ triệt tiêu, và nó khác $0$ theo phần 1 của @prop:ihwm-verma.
2. $\mathbb{C} \oplus M(\Lambda)$ thuộc $\mathcal{O}$, với hai nón $D(0)$ và $D(\Lambda)$. $\bigoplus_{k \ge 0} M(\Lambda - k\alpha_1)$ thuộc $\mathcal{O}$: mọi trọng nằm trong $D(\Lambda)$, và $\Lambda - n\alpha_1$ có bội $n + 1$. $\bigoplus_{k \ge 0} M(\Lambda + k\alpha_1)$ không thuộc $\mathcal{O}$: trọng $\Lambda$ có bội vô hạn, và các trọng $\Lambda + k\alpha_1$ không nằm trong hợp hữu hạn nào của các nón.
:::

::: answer chk:ihwm-characters

1. Tích là $\sum_{a, b \ge 0} e^{-a\alpha_0 - b\alpha_1}$, với mọi hệ số bằng $1$. Đến chiều cao $2$, tích là $1 + e^{-\alpha_0} + e^{-\alpha_1} + e^{-2\alpha_0} + e^{-\alpha_0 - \alpha_1} + e^{-2\alpha_1}$. Bảng có $K(1, 1) = 2$, vì $\delta = \alpha_0 + \alpha_1$ cũng là một nghiệm.
2. Tích là một tổng hình thức xác định tốt: một tập $S$ các số mũ $n$ với $\sum_{n \in S} (-\alpha_1 + n\delta) = \mu$ có số phần tử $|S|$ được xác định bởi $\mu$, và chỉ có hữu hạn tập như vậy. Số hạng $e^{\mu_n}$ với $\mu_n = n\alpha_0 + (n - 1)\alpha_1$ có hệ số $1$. Nếu vô hạn $\mu_n$ nằm trong cùng một nón $D(\lambda_j)$, thì $\operatorname{ht}(\lambda_j - \mu_1) \ge \operatorname{ht}(\mu_n - \mu_1) = 2n - 2$ với các $n$ này, điều này không thể xảy ra. Một hợp hữu hạn các nón chứa mọi $\mu_n$ sẽ chứa vô hạn $\mu_n$ trong cùng một nón. Vậy giá không nằm trong hợp hữu hạn nào của các nón.
:::

::: answer chk:ihwm-integrable

1. Các giá trị trên $(\alpha_0^\vee, \alpha_1^\vee)$ là $(1, 0)$ với $\Lambda_0$, $(3, -2)$ với $\Lambda_0 - \alpha_1$, $(-1, 1)$ với $\tfrac12\alpha_1$ và $(1, 0)$ với $\Lambda_0 + \tfrac12\delta$. Cả bốn đều nằm trong $P$. Chỉ $\Lambda_0$ và $\Lambda_0 + \tfrac12\delta$ nằm trong $P_+$.
2. Phần 3 cho $\lambda$, $\lambda - \alpha_i$, $\lambda - 2\alpha_i$ và $\lambda - 3\alpha_i$. Trọng cuối cùng là $r_i\lambda = \lambda - 3\alpha_i$.
:::

::: answer chk:ihwm-dominant

1. Ở đây $\langle \Lambda, \alpha_0^\vee \rangle = 2$ và $\langle \Lambda, \alpha_1^\vee \rangle = 1$. Theo @thm:ihwm-integrable, $f_0^k v = 0$ khi và chỉ khi $k \ge 3$, và $f_1^k v = 0$ khi và chỉ khi $k \ge 2$.
2. Trong các tọa độ $(m, n)$, $\Lambda_0 - 2\delta = (0, 2)$. Khi đó $r_1(0, 2) = (0, 2)$ và $r_0(0, 2) = (1, 3)$, tức là $\Lambda_0 + \alpha_1 - 3\delta$. Đó là một trọng, vì $r_0 r_1 \in W$ và $\Lambda_0 - 2\delta$ là một trọng.
:::

::: answer chk:ihwm-weights

1. Với $m = 2$ điều kiện là $n \ge 4$. Vậy $\Lambda_0 + 2\alpha_1 - 3\delta$ không phải là một trọng, và $\Lambda_0 + 2\alpha_1 - 5\delta$ là một trọng.
2. Các trọng trội mức $3$ trong $3\Lambda_0 + Q$, theo môđulô $\delta$, là $3\Lambda_0$ và $\Lambda_0 + 2\Lambda_1 = 3\Lambda_0 + \alpha_1$; các trọng $2\Lambda_0 + \Lambda_1$ và $3\Lambda_1$ không nằm trong $3\Lambda_0 + Q$. Trên dây thứ nhất, trọng trên cùng là $3\Lambda_0$. Trên dây thứ hai, $3\Lambda_0 + \alpha_1 \not\le 3\Lambda_0$, và $3\Lambda_0 + \alpha_1 - \delta = 3\Lambda_0 - \alpha_0 \le 3\Lambda_0$. Vậy các trọng cực đại trội là $3\Lambda_0$ và $\Lambda_0 + 2\Lambda_1 - \delta$.
:::

::: answer chk:ihwm-reducibility

1. Trong Bước 2, $\Phi$ ánh xạ các vectơ trọng cao nhất của các bản sao $(\mu, s)$ lên cơ sở $u_{\mu, 1}, \dots, u_{\mu, r_\mu}$ của $S_\mu$. Vậy $S_\mu \subseteq V'$.
2. Lấy $u = v \otimes v'$. Khi đó $e_i u = e_i v \otimes v' + v \otimes e_i v' = 0$, và $u$ có trọng $\Lambda + \Lambda'$.
:::

::: answer chk:ihwm-unitary

1. Với $c_\alpha = 2m + 4n - 2m^2$: với $\alpha_1 + \delta$, $c_\alpha = 2 + 4 - 2 = 4$. Với $2\delta$, $c_\alpha = 8$.
2. $H(f_1 f_0 v, f_1 f_0 v) = H(f_0 v, e_1 f_1 f_0 v) = 2H(f_0 v, f_0 v) = 2H(v, e_0 f_0 v) = 2H(v, v) = 2$.
:::

::: answer chk:ihwm-examples

1. Ở đây $\langle 2\Lambda_0, \alpha_0^\vee \rangle = 2$ và $f_1 v = 0$. Bậc $(1, 0)$ là bao tuyến tính của $f_0 v$, và $e_0 f_0 v = 2v$, nên số chiều của nó là $1$. Bậc $(2, 0)$ là bao tuyến tính của $f_0^2 v$, với $e_0 f_0^2 v = 2 f_0 (2 - 1) v = 2 f_0 v \ne 0$, nên số chiều của nó là $1$. Trong bậc $(1, 1)$, $f_0 f_1 v = 0$ và $e_1 f_1 f_0 v = \langle 2\Lambda_0 - \alpha_0, \alpha_1^\vee \rangle f_0 v = 2 f_0 v$. Vậy số chiều của nó là $1$.
2. $\Lambda_0 + \Lambda_1 - \alpha_1 - \delta = \Lambda - \alpha_0 - 2\alpha_1$ là bậc $(1, 2)$. Nó bằng $r_1(\Lambda - \delta)$, vì $\langle \Lambda - \delta, \alpha_1^\vee \rangle = 1$, và $\Lambda - \delta$ là một trọng theo @prop:ihwm-weights. Vậy nó là một trọng, với bội $2$.
:::

## Bài tập

::: solution exr:ihwm-first-weights
Theo @eq:ihwm-weights-l0, các trọng với $n \le 1$ là $\Lambda_0$ với $n = 0$, và $\Lambda_0 + \alpha_1 - \delta$, $\Lambda_0 - \delta$, $\Lambda_0 - \alpha_1 - \delta$ với $n = 1$. Chúng là các bậc $(0, 0)$, $(1, 0)$, $(1, 1)$ và $(1, 2)$, và @sec:ihwm-opening chỉ ra rằng mỗi trọng có bội $1$. Ngoài ra $\Lambda_0 + \alpha_1 - \delta = r_0 \Lambda_0$ và $\Lambda_0 - \alpha_1 - \delta = r_1 r_0 \Lambda_0$, nên @cor:ihwm-dominant-orbit lại cho bội $1$ với hai trọng này.

Một trọng $\lambda$ là cực đại nếu $\lambda + \delta$ không phải là một trọng. Điều này đúng với $\Lambda_0$ và với $\Lambda_0 \pm \alpha_1 - \delta$, vì $\Lambda_0 \pm \alpha_1$ có $n = 0 < 1 = m^2$. Điều này sai với $\Lambda_0 - \delta$.
:::

::: solution exr:ihwm-trivial
Cho $v$ là vectơ trọng cao nhất của $L(0)$. Với mọi $i$ và $j$, $e_j f_i v = f_i e_j v + \delta_{ij} \alpha_i^\vee v = \delta_{ij} \langle 0, \alpha_i^\vee \rangle v = 0$. Vậy $f_i v$ bị mọi $e_j$ triệt tiêu, và phần 2 của @prop:ihwm-schur cho $f_i v \in \mathbb{C}v$. Trọng của nó là $-\alpha_i \ne 0$, nên $f_i v = 0$. Theo @lem:ivbf-generated, bao tuyến tính của các từ $f_{i_1} \cdots f_{i_k} v$ là $L(0)$, nên $L(0) = \mathbb{C}v$. Trên đó $\mathfrak{h}$ tác động bằng $0$ và mọi $e_i$, $f_i$ tác động bằng $0$. Vì các phần tử này sinh ra $\mathfrak{g}$, $L(0)$ là môđun tầm thường.
:::

::: solution exr:ihwm-integrable-quotient
Cho $V = \bigoplus_\lambda V_\lambda$. Vì $\mathfrak{h}N \subseteq N$, phần 2 của @lem:kmal-weight-parts cho $N = \bigoplus_\lambda (N \cap V_\lambda)$. Khi đó $V/N = \bigoplus_\lambda V_\lambda / (N \cap V_\lambda)$ cũng là một tổng của các không gian trọng. Nếu $X$ là $e_i$ hoặc $f_i$ và $X^k u = 0$, thì $X^k(u + N) = 0$ trong $V/N$. Trên $N$ toán tử $X$ là thu hẹp, nên nó cũng lũy linh địa phương ở đó.
:::

::: solution exr:ihwm-tensor-character
Phần tử $h \in \mathfrak{h}$ tác động lên $u \otimes w$ với $u \in V_\lambda$ và $w \in W_\mu$ bằng $\langle \lambda + \mu, h \rangle$. Vì $V \otimes W = \bigoplus_{\lambda, \mu} V_\lambda \otimes W_\mu$, không gian trọng của $\nu$ là $\bigoplus_{\lambda + \mu = \nu} V_\lambda \otimes W_\mu$. Số chiều của nó là $\sum_{\lambda + \mu = \nu} \dim V_\lambda \dim W_\mu$. Đây là hệ số của $e^\nu$ trong $\operatorname{ch} V \operatorname{ch} W$, theo quy tắc nhân trong $\mathcal{E}$ (@sec:ihwm-characters).
:::

::: solution exr:ihwm-verma-not-integrable
Phần tử $f_i^k$ là một đơn thức khác không của $U(\mathfrak{n}_-)$ theo @thm:pbw-theorem. Vậy $f_i^k v_\Lambda \ne 0$ với mọi $k$ theo phần 1 của @prop:ihwm-verma, và $f_i$ không lũy linh địa phương trên $M(\Lambda)$.

Cho $V$ khả tích. Bước từ 3 suy ra 2 trong chứng minh của @thm:ihwm-integrable chỉ dùng $e_i v = 0$, tác động của $\mathfrak{h}$ lên $v$ và $f_i^N v = 0$. Vậy bước đó áp dụng được cho $V$. Nó cho $m_i = \langle \Lambda, \alpha_i^\vee \rangle \in \mathbb{Z}_{\ge 0}$, và $k$ nhỏ nhất sao cho $f_i^k v = 0$ là $m_i + 1$.

Ngược lại, giả sử rằng $\Lambda \in P_+$ và $f_i^{m_i + 1} v = 0$ với mọi $i$. Theo phần 2 của @prop:ihwm-verma, $V$ thuộc $\mathcal{O}$ với các trọng trong $D(\Lambda)$. Vậy mỗi $e_i$ lũy linh địa phương. Lập luận cho $f_i$ trong bước từ 2 suy ra 1 của @thm:ihwm-integrable chỉ dùng $v \in L^{(i)}$ và việc $v$ sinh ra môđun. Vậy lập luận đó cho $L^{(i)} = V$. Ví dụ, $M(\Lambda_0)/U(\mathfrak{g})f_1 v_{\Lambda_0}$ không khả tích (@pit:ihwm-dominant-not-enough), vì $f_0^2 v \ne 0$ ở đó.
:::

::: solution exr:ihwm-adjoint
Các trọng của môđun phụ hợp là $0$, với không gian trọng $\mathfrak{h}$, và các nghiệm, với các không gian trọng $\mathfrak{g}_\alpha$. Mọi không gian này đều có chiều hữu hạn.

Nếu $A$ có kiểu hữu hạn, thì $\Delta$ hữu hạn theo @cor:rirt-finite-dimensional. Mỗi trọng $\lambda$ nằm trong nón $D(\lambda)$ của chính nó, nên hữu hạn nón phủ các trọng, và $\mathfrak{g}$ thuộc $\mathcal{O}$.

Ngược lại, cho các trọng nằm trong $D(\lambda_1) \cup \dots \cup D(\lambda_s)$. Nếu $\alpha \in \Delta_+$ nằm trong $D(\lambda_j)$, thì $\lambda_j - \alpha \in Q_+$. Vậy $\lambda_j \in Q$ và $\operatorname{ht}\alpha \le \operatorname{ht}\lambda_j$. Do đó chiều cao của các nghiệm dương bị chặn, và chỉ có hữu hạn phần tử của $Q_+$ có chiều cao bị chặn. Vậy $\Delta_+$ và $\Delta = \Delta_+ \cup (-\Delta_+)$ hữu hạn, và $\mathfrak{g} = \mathfrak{h} \oplus \bigoplus_\alpha \mathfrak{g}_\alpha$ có chiều hữu hạn. Theo @cor:rirt-finite-dimensional, $A$ có kiểu hữu hạn.
:::

::: solution exr:ihwm-primitive
Phần tử $f_i^{m+1}$ là một đơn thức khác không của $U(\mathfrak{n}_-)$, nên $u \ne 0$ theo phần 1 của @prop:ihwm-verma. Với $j \ne i$, $[e_j, f_i] = 0$, nên $e_j u = f_i^{m+1} e_j v_\Lambda = 0$. Với $j = i$, @lem:sltw-commutation cho $e_i u = (m + 1) f_i^m (\alpha_i^\vee - m) v_\Lambda = 0$.

Tập các $x \in \mathfrak{g}$ với $xu = 0$ là một đại số Lie con, vì $[x, y]u = xyu - yxu$. Nó chứa mọi $e_j$, mà các $e_j$ sinh ra $\mathfrak{n}_+$, nên $\mathfrak{n}_+ u = 0$. Theo @thm:pbw-theorem, $U(\mathfrak{g}) = U(\mathfrak{n}_-)U(\mathfrak{h})U(\mathfrak{n}_+)$, nên $U(\mathfrak{g})u = U(\mathfrak{n}_-)u$. Các trọng của nó $\le \Lambda - (m + 1)\alpha_i$, nên nó không chứa $v_\Lambda$. Nó là một môđun con thực sự khác không. Với $\Lambda \in P_+$ mỗi $\langle \Lambda, \alpha_i^\vee \rangle$ nằm trong $\mathbb{Z}_{\ge 0}$, nên $M(\Lambda)$ khả quy.
:::

::: solution exr:ihwm-finite-dimensional
Cho $L(\Lambda)$ có chiều hữu hạn. Khi đó nó có hữu hạn trọng. Mỗi $e_i^k$ ánh xạ $L(\Lambda)_\lambda$ vào $L(\Lambda)_{\lambda + k\alpha_i}$, và mỗi $f_i^k$ ánh xạ nó vào $L(\Lambda)_{\lambda - k\alpha_i}$, nên chúng bằng $0$ khi $k$ lớn. Do đó $L(\Lambda)$ khả tích, và $\Lambda \in P_+$ theo @thm:ihwm-integrable.

Mỗi nghiệm có mức $0$ (@sec:ihwm-weights), nên $[K, e_j] = \langle \alpha_j, K \rangle e_j = 0$ và $[K, f_j] = 0$. Ngoài ra $[K, \mathfrak{h}] = 0$. Vậy $K$ thuộc tâm. Nó tác động lên $v$ bằng mức $k = \langle \Lambda, K \rangle$, do đó bằng $k$ trên toàn bộ $L(\Lambda) = U(\mathfrak{g})v$.

Toán tử $\alpha_i^\vee = e_i f_i - f_i e_i$ trên $L(\Lambda)$ có vết $0$, vì vết của một giao hoán tử bằng $0$. Vậy $K = \sum_i a_i^\vee \alpha_i^\vee$ có vết $0$, và $k \dim L(\Lambda) = 0$. Do đó $k = 0$, và $\dim L(\Lambda) = 1$ theo phần về mức $0$ trong @sec:ihwm-weights.
:::

::: solution exr:ihwm-strings-infinite
Theo phần 2 của @prop:ihwm-weights với $\lambda = \Lambda$, và bằng quy nạp theo $n$, mỗi $\Lambda - n\delta$ là một trọng. Các trọng này khác nhau, nên $L(\Lambda)$ có chiều vô hạn.
:::

::: solution exr:ihwm-form-unique
Cho $p : M(\Lambda) \to L(\Lambda)$ là ánh xạ thương, và cho $H_L$ là dạng của @prop:ihwm-contravariant. Đặt $H(u, w) = H_L(pu, pw)$. Vì $p$ là một đồng cấu môđun, $H$ là một dạng Hermite phản biến, và $H(v_\Lambda, v_\Lambda) = 1$.

Cho $H'$ là một dạng Hermite phản biến bất kỳ trên $M(\Lambda)$. Áp dụng quy tắc $H'(xu, w) = -H'(u, \omega_0(x)w)$ $k$ lần, với $-\omega_0(f_i) = e_i$, ta được
$$ H'(f_{i_1} \cdots f_{i_k} v_\Lambda, w) = H'(v_\Lambda, e_{i_k} \cdots e_{i_1} w) . $$
Bây giờ cho $z \in M(\Lambda)_\mu$ với $\mu \ne \Lambda$, và $h \in \mathfrak{h}_{\mathbb{R}}$. Cả $\Lambda$ và $\mu$ đều nằm trong $\mathfrak{h}^*_{\mathbb{R}}$, nên
$$ \langle \Lambda, h \rangle H'(v_\Lambda, z) = H'(hv_\Lambda, z) = H'(v_\Lambda, hz) = \langle \mu, h \rangle H'(v_\Lambda, z) . $$
Hai phần tử của $\mathfrak{h}^*_{\mathbb{R}}$ trùng nhau trên $\mathfrak{h}_{\mathbb{R}}$ thì bằng nhau, nên có một $h$ cho $\langle \Lambda, h \rangle \ne \langle \mu, h \rangle$, và $H'(v_\Lambda, z) = 0$.

Viết $e_{i_k} \cdots e_{i_1} w = c\,v_\Lambda + z$ với $z$ trong các không gian trọng còn lại. Khi đó $H'(f_{i_1} \cdots f_{i_k} v_\Lambda, w) = c\,H'(v_\Lambda, v_\Lambda)$, và $c$ không phụ thuộc vào $H'$. Bao tuyến tính của các từ $f_{i_1} \cdots f_{i_k} v_\Lambda$ là $M(\Lambda)$. Vậy $H' = H'(v_\Lambda, v_\Lambda) H$, và $H'(v_\Lambda, v_\Lambda)$ là số thực vì $H'$ là dạng Hermite.

Căn của $H$ là tập các $w$ sao cho $H_L(pu, pw) = 0$ với mọi $u$. Vì $p$ là toàn ánh và $H_L$ không suy biến, điều này có nghĩa là $pw = 0$. Vậy căn là $\ker p = M'(\Lambda)$.
:::

::: solution exr:ihwm-tensor-top
Cho $V = L(\Lambda) \otimes L(\Lambda')$, với các vectơ trọng cao nhất $v$ và $v'$. Theo @prop:ihwm-tensor và @thm:ihwm-complete-reducibility, $V$ chứa $L(\mu)$ đúng $\dim S_\mu$ lần. Không gian trọng của $\Lambda + \Lambda'$ là $\mathbb{C}\,v \otimes v'$, vì $\mu + \mu' = \Lambda + \Lambda'$ với $\mu \le \Lambda$ và $\mu' \le \Lambda'$ buộc $\mu = \Lambda$ và $\mu' = \Lambda'$. Vectơ này bị mọi $e_i$ triệt tiêu, nên $\dim S_{\Lambda + \Lambda'} = 1$.

Cho $m_i = \langle \Lambda, \alpha_i^\vee \rangle$ và $m'_i = \langle \Lambda', \alpha_i^\vee \rangle$. Theo @thm:ihwm-integrable, $f_i v \ne 0$ khi và chỉ khi $m_i > 0$, và $L(\Lambda)_{\Lambda - \alpha_i}$ là bao tuyến tính của $f_i v$. Vậy không gian trọng của $\Lambda + \Lambda' - \alpha_i$ là bao tuyến tính của $f_i v \otimes v'$ và $v \otimes f_i v'$. Các $e_j$ với $j \ne i$ triệt tiêu cả hai, và
$$ e_i (a\, f_i v \otimes v' + b\, v \otimes f_i v') = (a m_i + b m'_i)\, v \otimes v' . $$
Nếu $m_i, m'_i > 0$, không gian trọng có chiều $2$ và $e_i$ ánh xạ nó lên $\mathbb{C}\,v \otimes v'$, nên $\dim S = 1$. Nếu đúng một trong hai số bằng $0$, không gian trọng là một đường thẳng trên đó $e_i$ là đơn ánh, nên $\dim S = 0$. Nếu cả hai bằng $0$, không gian trọng là $0$. Với $\Lambda = \Lambda' = \Lambda_0$ và $i = 0$, đây là bản sao của $L(2\Lambda_1 - \delta)$ trong @ex:ihwm-tensor-square.
:::

::: solution exr:ihwm-gram-determinants
`TestGramDeterminants` trong `examples/A20/hwmodule` xây dựng các cơ sở này. Nó kiểm tra rằng các định thức dương trong mọi bậc với $a \le 5$ và $b \le 8$. Bảng cho các định thức với $|a - b| \le 1$; các số chiều là các bội của @sec:ihwm-examples.

| $a$ | $(a, a - 1)$ | $(a, a)$ | $(a, a + 1)$ |
|---|---|---|---|
| 0 | | $1$ | |
| 1 | $1$ | $2$ | $2^2$ |
| 2 | $2$ | $2^5$ | $2^3$ |
| 3 | $2^7$ | $2^{12}$ | $2^{11}$ |
| 4 | $2^{14}$ | $2^{30}$ | $9 \cdot 2^{20}$ |
| 5 | $2^{34}$ | $9 \cdot 2^{52}$ | $9 \cdot 2^{44}$ |

Trong bậc $(2, 2)$ cơ sở là $u_1, u_2$ của @ex:ihwm-gram, với định thức $32$. Nếu $P$ là một ma trận khả nghịch và cơ sở mới là $u'_s = \sum_r P_{rs} u_r$, thì ma trận Gram mới là $\bar P^T G P$. Định thức của nó là $|\det P|^2 \det G$. Thừa số $|\det P|^2$ phụ thuộc vào cơ sở, nhưng nó dương, nên dấu không đổi. Ví dụ, thay $u_1$ bằng $2u_1$ nhân định thức với $4$.
:::

::: solution exr:ihwm-no-composition
Đặt $\mu_0 = 0$, cho $i_k = 1$ với $k$ chẵn và $i_k = 0$ với $k$ lẻ, và đặt $\mu_{k+1} = \mu_k - (2k + 1)\alpha_{i_k}$. Ta chỉ ra bằng quy nạp rằng $\langle \mu_k, \alpha_{i_k}^\vee \rangle = 2k$. Các giá trị của $\alpha_1$ trên $(\alpha_0^\vee, \alpha_1^\vee)$ là $(-2, 2)$, và các giá trị của $\alpha_0$ là $(2, -2)$. Vậy $\mu_k$ có các giá trị $(2k, -2k)$ với $k$ lẻ và $(-2k, 2k)$ với $k$ chẵn. Ví dụ $\mu_1 = -\alpha_1$ có $(2, -2)$, và $\mu_2 = \mu_1 - 3\alpha_0$ có $(-4, 4)$. Nếu $k$ lẻ, thì $\mu_{k+1} = \mu_k - (2k + 1)\alpha_0$ có các giá trị $(2k - 4k - 2, -2k + 4k + 2) = (-2(k+1), 2(k+1))$. Trường hợp $k$ chẵn giống như vậy với hai chỉ số đổi chỗ cho nhau.

Theo @exr:ihwm-primitive với $m = 2k$, vectơ $u_k = f_{i_k}^{2k+1} v_{\mu_k}$ của $M(\mu_k)$ khác $0$, bị $\mathfrak{n}_+$ triệt tiêu, và có trọng $\mu_{k+1}$. Theo phần 2 của @prop:ihwm-verma có một đồng cấu môđun $\varphi_k : M(\mu_{k+1}) \to M(\mu_k)$ với $v_{\mu_{k+1}} \mapsto u_k$. Nó ánh xạ $y v_{\mu_{k+1}}$ thành $y f_{i_k}^{2k+1} v_{\mu_k}$ với $y \in U(\mathfrak{n}_-)$.

Đại số $U(\mathfrak{n}_-)$ không có ước của không. Thật vậy, theo @thm:pbw-theorem, đại số phân bậc của nó ứng với bộ lọc theo bậc là vành đa thức trên một cơ sở của $\mathfrak{n}_-$, và các phần bậc cao nhất của $y \ne 0$ và $y' \ne 0$ có tích khác không. Vậy $y f_{i_k}^{2k+1} \ne 0$ với $y \ne 0$, và $\varphi_k$ là đơn ánh theo phần 1 của @prop:ihwm-verma.

Cho $N_k$ là ảnh của $\varphi_0 \circ \dots \circ \varphi_{k-1}$ trong $M(0)$, với $N_0 = M(0)$. Khi đó $N_k \cong M(\mu_k)$ và $N_{k+1} \subseteq N_k$. Các trọng của $N_{k+1}$ đều $\le \mu_{k+1} < \mu_k$, và $N_k$ có trọng $\mu_k$. Vậy $N_0 \supsetneq N_1 \supsetneq N_2 \supsetneq \cdots$. Nếu $M(0)$ có một dãy hợp thành, thì nó có độ dài hữu hạn, nên nó là môđun Artin theo @thm:flen-finite-length. Dãy trên cho thấy nó không phải là môđun Artin, nên $M(0)$ không có dãy hợp thành. Trong mỗi không gian trọng, dãy này đạt đến $0$ sau hữu hạn bước, vì $\operatorname{ht}(-\mu_k) = k^2$. Vậy dãy này không mâu thuẫn với @lem:ihwm-local-series.
:::

::: solution exr:ihwm-not-unitary
Ở đây $\langle \Lambda, \alpha_0^\vee \rangle = -1$ và $\langle \Lambda, \alpha_1^\vee \rangle = 0$. Vì $e_0 f_0 v = -v \ne 0$, vectơ $f_0 v$ khác $0$, và
$$ H(f_0 v, f_0 v) = H(v, e_0 f_0 v) = -1 . $$
Như trong @sec:ihwm-opening, $f_1 v = 0$. Đặt $y = f_0 v$, $z = f_0^2 v$ và $x = f_1 f_0 v$. Trọng của $y$ có các giá trị $(-3, 2)$ trên $(\alpha_0^\vee, \alpha_1^\vee)$, và @lem:sltw-commutation cho $e_0 z = 2 f_0(-1 - 1)v = -4y$. Vậy $H(z, z) = -4H(y, y) = 4 > 0$, và $H(x, x) = H(y, e_1 x) = 2H(y, y) = -2$.

Bậc $(2, 1)$ là bao tuyến tính của $p_1 = f_1 z$ và $p_2 = f_0 x$, vì $f_0^2 f_1 v = 0$. Trọng của $z$ có giá trị $4$ trên $\alpha_1^\vee$, và trọng của $x$ có giá trị $-1$ trên $\alpha_0^\vee$. Ngoài ra $e_0 x = f_1 e_0 f_0 v = -f_1 v = 0$. Vậy
$$ e_1 p_1 = 4z, \quad e_0 p_1 = f_1 e_0 z = -4x, \quad e_0 p_2 = -x, \quad e_1 p_2 = f_0 e_1 x = 2z . $$
Do đó $H(p_1, p_1) = 4H(z, z) = 16$, $H(p_2, p_2) = -H(x, x) = 2$ và $H(p_1, p_2) = H(z, e_1 p_2) = 8$. Ma trận Gram $\begin{pmatrix} 16 & 8 \\ 8 & 2 \end{pmatrix}$ có định thức $-32 < 0$. Vậy nó có một giá trị riêng dương và một giá trị riêng âm, và dạng không xác định dấu ở đó. `TestNotDominant` kiểm tra rằng $H(f_0 v, f_0 v) = -1$ và rằng một ma trận Gram nào đó của $L(-\Lambda_0)$ không xác định dấu.

@eq:ihwm-unitary vẫn đúng, vì chứng minh của nó chỉ dùng việc $A$ đối xứng hóa được và $\Lambda$ thực. Bước không còn đúng là dấu của thừa số: chứng minh dấu đó đã dùng @cor:ihwm-dominant-orbit, và hệ quả này cần $\Lambda \in P_+$. Với dạng chuẩn hóa, $(\alpha_0 \mid \alpha_0) = 2$ và $\langle \Lambda + \rho, \alpha_0^\vee \rangle = 0$, nên với $u = f_0 v$ thừa số là $2(\Lambda + \rho \mid \alpha_0) - (\alpha_0 \mid \alpha_0) = -2$. Đẳng thức trở thành $-2 \cdot (-1) = 2H(e_0 f_0 v, e_0 f_0 v) = 2$.
:::

::: solution exr:ihwm-category-closed
*Tổng.* $(V \oplus W)_\lambda = V_\lambda \oplus W_\lambda$, và các nón của $V$ cùng các nón của $W$ phủ các trọng.

*Môđun con và môđun thương.* Với một môđun con $N$ của $V$, $\mathfrak{h}N \subseteq N$, nên $N = \bigoplus_\lambda (N \cap V_\lambda)$ theo phần 2 của @lem:kmal-weight-parts. Khi đó $N_\lambda \subseteq V_\lambda$ và $(V/N)_\lambda = V_\lambda / N_\lambda$ có chiều hữu hạn, và các trọng của chúng là các trọng của $V$.

*Tích tensor.* Cho các trọng của $V$ nằm trong các nón $D(\lambda_j)$ và các trọng của $W$ nằm trong các nón $D(\lambda'_l)$. Như trong @exr:ihwm-tensor-character, $(V \otimes W)_\nu = \bigoplus_{\mu + \mu' = \nu} V_\mu \otimes W_{\mu'}$. Với một số hạng có $\mu \le \lambda_j$ và $\mu' \le \lambda'_l$, các phần tử $\lambda_j - \mu$ và $\lambda'_l - \mu'$ của $Q_+$ có tổng cố định $\lambda_j + \lambda'_l - \nu$. Vậy với mỗi cặp $(j, l)$ chỉ có hữu hạn số hạng, và $(V \otimes W)_\nu$ có chiều hữu hạn. Mọi trọng nằm trong các nón $D(\lambda_j + \lambda'_l)$.

*Ví dụ.* Tổng của vô hạn bản sao của môđun tầm thường $\mathbb{C}$ có không gian trọng chiều vô hạn tại $0$. Với $A = (2)$, lấy $V = M(\Lambda)$ với các trọng $\Lambda - k\alpha_1$, $k \ge 0$. Trong $\bigoplus_\lambda (V_\lambda)^*$ không gian $(V_\lambda)^*$ có trọng $-\lambda$, vì $(h\varphi)(u) = -\varphi(hu)$. Vậy các trọng là $-\Lambda + k\alpha_1$ với mọi $k \ge 0$. Một nón $D(\lambda_j)$ chỉ chứa các trọng với $k$ không vượt quá hệ số của $\alpha_1$ trong $\lambda_j + \Lambda$, nên không có hợp hữu hạn nào của các nón chứa tất cả chúng.
:::

::: solution exr:ihwm-lean-primitive
Bổ đề đó là `IsSl2Triple.HasPrimitiveVectorWith.lie_e_pow_succ_toEnd_f`. Với `P : t.HasPrimitiveVectorWith m μ` nó phát biểu `⁅e, ψ (n + 1)⁆ = ((n + 1) * (μ - n)) • ψ n`, trong đó `ψ n` là `((toEnd R L M f) ^ n) m`. Một cách viết chứng minh, mà chúng tôi chưa biên dịch, như sau.

```text
open LieModule in
example {R L M : Type*} [CommRing R] [LieRing L] [LieAlgebra R L]
    [AddCommGroup M] [Module R M] [LieRingModule L M] [LieModule R L M]
    {h e f : L} {t : IsSl2Triple h e f} {m : M} {n : ℕ}
    (P : t.HasPrimitiveVectorWith m (n : R)) :
    ⁅e, ((toEnd R L M f) ^ (n + 1)) m⁆ = 0 := by
  rw [P.lie_e_pow_succ_toEnd_f n, sub_self, mul_zero, zero_smul]
```

Bổ đề `pow_toEnd_f_eq_zero_of_eq_nat` cần `[IsNoetherian R M]`. Với $R = \mathbb{C}$ điều này nói rằng $M$ có chiều hữu hạn, điều không đúng với $L(\Lambda)$ trong hầu hết các trường hợp, ví dụ ở mức dương (@exr:ihwm-strings-infinite). Chứng minh của bổ đề này chỉ ra rằng nếu $f^{n+1} m \ne 0$ thì nó là một vectơ nguyên thủy với giá trị riêng $-n - 2$, và chiều hữu hạn không cho phép điều này. Trong @thm:ihwm-integrable, phần 2 của @prop:ihwm-schur thay thế vai trò đó: trong $L(\Lambda)$, một vectơ có trọng $\ne \Lambda$ mà mọi $e_j$ triệt tiêu thì bằng $0$. Các $e_j$ với $j \ne i$ giao hoán với $f_i$, nên chúng không cần bổ đề loại này.
:::
