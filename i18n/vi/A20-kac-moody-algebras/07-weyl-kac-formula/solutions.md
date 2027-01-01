---
title: "Lời giải"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/solutions.md
source_hash: "b8a61682"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wkch-opening

1. Theo @exr:wkch-rho-shift, hoặc trực tiếp: $\rho - r_0 r_1 \rho = \alpha_0 + r_0\alpha_1 = (3, 1)$. Khi đó $\rho - r_1 r_0 r_1 \rho = \alpha_1 + r_1(3, 1)$. Ở đây $\langle (3, 1), \alpha_1^\vee \rangle = -6 + 2 = -4$, nên $r_1(3, 1) = (3, 5)$, và kết quả là $(3, 6)$. Điểm này nằm trên parabol: $(3 - 6)^2 = 9 = 3 + 6$.
2. Các nghiệm dương $(n, n - 1)$, $(n - 1, n)$, $(n, n)$ có các chiều cao $2n - 1$, $2n - 1$, $2n$. Vậy chỉ các nghiệm có $n \le (k + 1)/2$ mới có chiều cao không quá $k$. Hệ số của $u^a v^b$ với $a + b \le k$ chỉ dùng các nhân tử của các nghiệm này, nên nó là một tổng hữu hạn.
:::

::: answer chk:wkch-algebra

1. $r_1 e^{\rho - (3, 1)} = e^{r_1\rho - r_1(3, 1)} = e^{\rho - \alpha_1 - (3, 5)} = e^{\rho - (3, 6)}$. Trong bảng, $(3, 1)$ đến từ $r_0 r_1$ với dấu $+$, và $(3, 6)$ đến từ $r_1 r_0 r_1$ với dấu $-$. Hai dấu ngược nhau, đúng như @lem:wkch-antisymmetric đòi hỏi.
2. Lấy $f = g = \sum_{k \ge 0} e^{-k\alpha_1}$. Khi đó $r_1 g = \sum_{k \ge 0} e^{k\alpha_1}$, và hệ số của $e^0$ trong $f(r_1 g)$ là tổng vô hạn $1 + 1 + 1 + \cdots$.
:::

::: answer chk:wkch-linkage

1. Đặt $\beta = (a, b)$. Khi đó $|\Lambda_0 - \beta + \rho|^2 = |\Lambda_0 + \rho|^2$ nghĩa là $|\beta|^2 = 2(\Lambda_0 + \rho \mid \beta) = 2(2a + b)$. Vì $|\beta|^2 = 2(a - b)^2$, điều kiện này là $(a - b)^2 = 2a + b$. Với $(4, 1)$: $9 = 9$.
2. $V_\Lambda$ có số chiều $1$, nên $L(\Lambda)$ xuất hiện đúng một lần. Một không gian trọng $M(\nu)_\mu$ có số chiều $K(\nu - \mu)$, và số này có thể lớn hơn $1$, nên bội của $L(\mu)$ không bị chặn bởi $1$ theo cùng cách đó.
:::

::: answer chk:wkch-formula

1. Nếu $\langle \mu + \rho, \alpha_i^\vee \rangle = 0$ thì $r_i(\mu + \rho) = \mu + \rho$. Tính phản đối xứng cho $c_\mu = \varepsilon(r_i) c_\mu = -c_\mu$, nên $c_\mu = 0$. Nhưng $\mu$ đã được chọn sao cho $c_\mu \neq 0$.
2. $\Lambda + \rho = 3\omega_1 + \omega_2$, nên $x = 3$ và $y = 1$. Công thức cho $\dim L(2\omega_1) = 3 \cdot 1 \cdot 4/2 = 6$.
:::

::: answer chk:wkch-denominator

1. Các nghiệm nằm dưới $(1, 2)$ là $(1, 0)$, $(0, 1)$, $(1, 1)$, mỗi nghiệm có bội $1$. Hệ số của $uv^2$ trong $(1 - u)(1 - v)(1 - uv)$ là $1$, đến từ $(-v)(-uv)$. Tổng không có số hạng nào tại $(1, 2)$: các số hạng có độ dài $2$ của nó nằm tại $(4, 1)$ và $(1, 4)$. Vậy $m(1, 2) = 1 - 0 = 1$.
2. $K(\gamma) \neq 0$ đòi hỏi $w(\Lambda + \rho) \ge \lambda + \rho$. Các điểm $w(\Lambda + \rho)$ đôi một phân biệt theo @exr:wkch-stabilizer, chúng $\le \Lambda + \rho$, và chỉ có hữu hạn trọng nằm giữa $\lambda + \rho$ và $\Lambda + \rho$.
:::

::: answer chk:wkch-serre

1. Các phần tử Serre $(\operatorname{ad} f_1)^3 f_2$ và $(\operatorname{ad} f_2)^3 f_1$ có các bậc $(3, 1)$ và $(1, 3)$. Với $\alpha = 3\alpha_1 + \alpha_2$: $|\alpha|^2 = 9 \cdot 2 + 2 + 2 \cdot 3 \cdot (-2) = 8$, và $2(\rho \mid \alpha) = 2(3 + 1) = 8$. Bậc $(1, 3)$ cũng vậy, do tính đối xứng.
2. Ở chiều cao $3$, đại số Lie tự do trên $f_1, f_2$ có các bậc $(2, 1)$ và $(1, 2)$, mỗi bậc có số chiều $1$, lần lượt là bao tuyến tính của $[f_1, [f_1, f_2]]$ và của $[f_2, [f_2, f_1]]$. Không bậc nào trong hai bậc đó là nghiệm của $\mathfrak{sl}_3$. Vậy $\mathfrak{r}_-$ có số chiều $1$ ở mỗi bậc đó.
:::

::: answer chk:wkch-relations

1. $m_0 = \langle \Lambda_1, \alpha_0^\vee \rangle = 0$ và $m_1 = 1$. Vậy $J$ sinh bởi $f_0 v_{\Lambda_1}$ và $f_1^2 v_{\Lambda_1}$.
2. $J = \sum_i U(\mathfrak{n}_-) u_i$, và $u_i$ có trọng $\Lambda - (m_i + 1)\alpha_i < \Lambda$. Các phần tử của $U(\mathfrak{n}_-)$ hạ trọng.
:::

::: answer chk:wkch-principal

1. $A^T = A$ có một nghiệm dương, với đối nghiệm $\alpha^\vee$. Ở đây $\langle \Lambda + \rho, \alpha^\vee \rangle = m + 1$ và $\langle \rho, \alpha^\vee \rangle = 1$. Vậy $F_\Lambda = (1 - q^{m+1})/(1 - q) = 1 + q + \dots + q^m$, và $F_\Lambda(1) = m + 1 = \dim L(\Lambda)$.
2. Các phân hoạch của $5$ thành các phần lẻ là $5$, $3 + 1 + 1$ và $1 + 1 + 1 + 1 + 1$, nên hệ số là $3$. Trên đường chéo $a + b = 5$, hình có $1$ tại $(2, 3)$ và $2$ tại $(3, 2)$, và tổng in màu là $3$.
:::

## Bài tập

::: solution exr:wkch-rank-one
Ở đây $\mathfrak{h}^*$ có số chiều $1$, $\rho = \alpha/2$, $\Lambda = m\alpha/2$ và $W = \{1, r\}$ với $r\lambda = -\lambda$. Vậy $e^\rho R = e^{\alpha/2}(1 - e^{-\alpha}) = x - x^{-1}$, và vế phải của @eq:wkch-character-formula là $x^{m+1} - x^{-m-1}$. Mà $(x - x^{-1})(x^m + x^{m-2} + \dots + x^{-m}) = x^{m+1} - x^{-m-1}$, vì các số hạng ở giữa triệt tiêu nhau. Phần tử $R$ khả nghịch trong $\mathcal{E}$, nên $\operatorname{ch} L(\Lambda) = x^m + x^{m-2} + \dots + x^{-m}$.
:::

::: solution exr:wkch-sign-det
Dùng $r_i\lambda = \lambda - \langle \lambda, \alpha_i^\vee \rangle \alpha_i$ với $\langle \alpha_0, \alpha_0^\vee \rangle = 2$, $\langle \alpha_1, \alpha_0^\vee \rangle = -2$, $\langle \Lambda_0, \alpha_0^\vee \rangle = 1$, $\langle \Lambda_0, \alpha_1^\vee \rangle = 0$. Khi đó $r_0\alpha_0 = -\alpha_0$, $r_0\alpha_1 = 2\alpha_0 + \alpha_1$, $r_0\Lambda_0 = \Lambda_0 - \alpha_0$, và $r_1\alpha_0 = \alpha_0 + 2\alpha_1$, $r_1\alpha_1 = -\alpha_1$, $r_1\Lambda_0 = \Lambda_0$. Lấy các ảnh này làm các cột,
$$ r_0 = \begin{pmatrix} -1 & 2 & -1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}, \qquad r_1 = \begin{pmatrix} 1 & 0 & 0 \\ 2 & -1 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
Cả hai ma trận đều là ma trận tam giác, với các đường chéo $(-1, 1, 1)$ và $(1, -1, 1)$. Vậy cả hai định thức đều bằng $-1$.
:::

::: solution exr:wkch-sl3-terms
Theo @exr:wkch-rho-shift, $\rho - w\rho$ là tổng các phần tử của $N(w^{-1})$. Điều này cho $0$ với $w = 1$, $\alpha_1$ với $r_1$, $\alpha_2$ với $r_2$, $2\alpha_1 + \alpha_2$ với $r_1 r_2$, $\alpha_1 + 2\alpha_2$ với $r_2 r_1$, và $2\alpha_1 + 2\alpha_2$ với $r_1 r_2 r_1$. Với các dấu $(-1)^{\ell(w)}$, tổng là $1 - u - v + u^2 v + u v^2 - u^2 v^2$. Mặt khác $(1 - u)(1 - v) = 1 - u - v + uv$, và nhân với $1 - uv$ cho $1 - u - v + uv - uv + u^2 v + u v^2 - u^2 v^2$, cũng là đa thức đó.
:::

::: solution exr:wkch-trivial
(a) Ánh xạ $M(0) \to \mathbb{C}$ gửi $v_0$ đến $1$ tồn tại theo @prop:ihwm-verma, vì $\mathbb{C}$ sinh bởi một vectơ có trọng $0$ bị mọi $e_i$ triệt tiêu. Mọi $e_i$ và $f_i$ tác động lên $\mathbb{C}$ bằng $0$, nên $\mathbb{C}$ khả tích. Định lý với $\Lambda = 0$ cho $e^\rho R = \sum_w \varepsilon(w) e^{w\rho}$. Nhân với $e^{-\rho}$.

(b) Định lý đúng với mọi thương khả tích của $M(0)$, không chỉ với $L(0)$. Chứng minh cần một thương như vậy, và $\mathbb{C}$ là một thương như vậy. Thực ra khi đó @cor:wkch-irreducible lại cho $\mathbb{C} \cong L(0)$.
:::

::: solution exr:wkch-rho-shift
Quy nạp theo $\ell(w)$. Với $w = 1$, cả hai vế đều bằng $0$. Cho $\ell(w) = k \ge 1$, và viết $w = r_i w'$ với $\ell(w') = k - 1$. Khi đó $w^{-1} = w'^{-1} r_i$ và $\ell(w'^{-1} r_i) = \ell(w'^{-1}) + 1$. Theo phần 3 của @prop:rirt-length, $w'^{-1}\alpha_i \in \Delta_+$. Vậy $\alpha_i \notin N(w'^{-1})$, và chứng minh của phần 2 cho $N(w^{-1}) = r_i N(w'^{-1}) \cup \{\alpha_i\}$, một hợp rời. Vì $r_i\rho = \rho - \alpha_i$,
$$ \rho - w\rho = (\rho - r_i\rho) + r_i(\rho - w'\rho) = \alpha_i + \sum_{\alpha \in N(w'^{-1})} r_i\alpha = \sum_{\alpha \in N(w^{-1})} \alpha . $$
:::

::: solution exr:wkch-stabilizer
Đặt $\lambda = \Lambda + \rho$ và $n_i = \langle \lambda, \alpha_i^\vee \rangle$, một số nguyên $\ge 1$. Với mọi $\mu \in \mathfrak{h}^*$, phần tử $w\mu - \mu \in Q$ chỉ phụ thuộc vào các số $\langle \mu, \alpha_i^\vee \rangle$. Thật vậy, $r_j(w\mu) - \mu = (w\mu - \mu) - \langle w\mu, \alpha_j^\vee \rangle \alpha_j$, và $\langle w\mu, \alpha_j^\vee \rangle = \langle \mu, \alpha_j^\vee \rangle + \langle w\mu - \mu, \alpha_j^\vee \rangle$; dùng quy nạp theo $\ell(w)$.

Các đối nghiệm độc lập tuyến tính trong $\mathfrak{h}_{\mathbb{R}}$, nên có một $\lambda'$ thực sao cho $\langle \lambda', \alpha_i^\vee \rangle = n_i$ với mọi $i$. Khi đó $w\lambda = \lambda$ khi và chỉ khi $w\lambda' = \lambda'$. Dạng là thực trên $\mathfrak{h}_{\mathbb{R}}$ và bất biến dưới $W$. Đặt $h = \nu^{-1}(\lambda') \in \mathfrak{h}_{\mathbb{R}}$. Theo @eq:ivbf-coroot,
$$ \langle \alpha_i, h \rangle = (\lambda' \mid \alpha_i) = \tfrac12 (\alpha_i \mid \alpha_i)\, n_i > 0 . $$
Vậy $h \in C$, và $wh = \nu^{-1}(w\lambda') = h \in C$. Theo @lem:rirt-chamber, $w$ là một tích của các phép phản xạ $r_i$ sao cho $\langle \alpha_i, h \rangle = 0$. Không có phép phản xạ nào như vậy, nên $w = 1$.
:::

::: solution exr:wkch-rank-two-mult
Các phần tử Serre loại $f$ là $\theta_1 = (\operatorname{ad} f_1)^{a+1} f_2$ và $\theta_2 = (\operatorname{ad} f_2)^{a+1} f_1$, có các bậc $(a + 1, 1)$ và $(1, a + 1)$. Chứng minh của @thm:kmal-serre, đọc trong $\tilde{\mathfrak{g}}$ và chuyển qua bởi $\tilde{\omega}$, chỉ ra rằng $[e_k, \theta_j] = 0$. Cho $I_-$ là iđêan của $\tilde{\mathfrak{n}}_-$ sinh bởi $\theta_1, \theta_2$. Iđêan này ổn định dưới $\operatorname{ad} f_k$ và $\operatorname{ad}\mathfrak{h}$. Từ $[e_k, [f_m, z]] = \delta_{km}[\alpha_k^\vee, z] + [f_m, [e_k, z]]$ và quy nạp theo bậc, nó ổn định dưới $\operatorname{ad} e_k$. Với $I_+ = \tilde{\omega}(I_-)$, không gian $I_- \oplus I_+$ là một iđêan của $\tilde{\mathfrak{g}}$ chứa các phần tử Serre và nằm trong $\mathfrak{s}$. Vậy $\mathfrak{s}_- = I_-$. Theo @thm:wkch-gabber-kac, $\mathfrak{r}_- = I_-$.

Móc với $\tilde{\mathfrak{n}}_-$ làm tăng bậc, nên mọi bậc của $I_-$ đều $\ge (a + 1, 1)$ hoặc $\ge (1, a + 1)$. Một bậc $(k, l)$ có $k, l \le a$ không thỏa điều nào trong hai điều đó, nên tại bậc đó $\mathfrak{n}_- = \tilde{\mathfrak{n}}_-/\mathfrak{r}_-$ là đại số Lie tự do (@thm:kmal-big-algebra, phần 4).

Cho $d(k, l)$ là số chiều của đại số Lie tự do ở bậc $(k, l)$. Đại số bao phổ dụng của nó là đại số kết hợp tự do, với chuỗi $1/(1 - u - v)$. Theo định lý Poincaré, Birkhoff và Witt, $1/(1 - u - v) = \prod (1 - u^k v^l)^{-d(k, l)}$. Lấy lôgarit:
$$ \sum_{n \ge 1} \frac{(u + v)^n}{n} = \sum_{(k, l)} d(k, l) \sum_{j \ge 1} \frac{u^{jk} v^{jl}}{j} . $$
Tại $u^2 v^2$: $\binom{4}{2}/4 = d(2, 2) + d(1, 1)/2$, nên $d(2, 2) = 3/2 - 1/2 = 1$. Tại $u^3 v^3$: $\binom{6}{3}/6 = d(3, 3) + d(1, 1)/3$, nên $d(3, 3) = 10/3 - 1/3 = 3$. Đây là các bội khi $a \ge 2$ và khi $a \ge 3$.

Kiểm tra bằng @eq:wkch-recursion: các nghiệm nằm dưới $(2, 2)$ là $(1, 0)$, $(0, 1)$, $(1, 1)$, $(2, 1)$, $(1, 2)$, mỗi nghiệm có bội $1$. Hệ số của $u^2 v^2$ trong $(1 - u)(1 - v)(1 - uv)(1 - u^2 v)(1 - u v^2)$ đến từ $\{u, v, uv\}$, $\{u^2 v, v\}$ và $\{u v^2, u\}$: $-1 + 1 + 1 = 1$. Tổng không có số hạng nào tại $(2, 2)$, vì các số hạng có độ dài $2$ của nó nằm tại $(a + 1, 1)$ và $(1, a + 1)$. Vậy $m(2, 2) = 1$.
:::

::: solution exr:wkch-kostant-type
Theo @eq:wkch-verma, $\operatorname{ch} M(w \cdot \Lambda) = e^{w(\Lambda + \rho) - \rho} R^{-1}$. Tất cả các đặc trưng này đều nằm trong nón $D(\Lambda)$. Hệ số của $e^\lambda$ trong $\operatorname{ch} M(w \cdot \Lambda)$ bằng $0$ trừ khi $w(\Lambda + \rho) \ge \lambda + \rho$, và điều này chỉ đúng với hữu hạn $w$, như trong @sec:wkch-denominator. Vậy họ này hữu hạn địa phương, và tổng được xác định trong $\mathcal{E}$. Theo @eq:wkch-distributive, tổng bằng $e^{-\rho} R^{-1} \sum_w \varepsilon(w) e^{w(\Lambda + \rho)} = \operatorname{ch} L(\Lambda)$.

Với $\mathfrak{sl}_3$, các nghiệm dương là $\alpha_1, \alpha_2, \alpha_1 + \alpha_2$, nên $K(a\alpha_1 + b\alpha_2) = \min(a, b) + 1$: ta chọn số bản sao của $\alpha_1 + \alpha_2$. Ở đây $\Lambda = \rho = \alpha_1 + \alpha_2$ và $\lambda = 0$, nên số hạng ứng với $w$ là $\varepsilon(w) K(2w\rho - \rho) = \varepsilon(w) K(\rho - 2(\rho - w\rho))$. Với $w \neq 1$, $\rho - w\rho$ là một trong các phần tử $\alpha_1$, $\alpha_2$, $2\alpha_1 + \alpha_2$, $\alpha_1 + 2\alpha_2$, $2\alpha_1 + 2\alpha_2$ (@exr:wkch-sl3-terms). Khi đó $\rho - 2(\rho - w\rho)$ có một hệ số âm, và $K$ bằng $0$. Vậy $\dim L(\rho)_0 = K(\alpha_1 + \alpha_2) = 2$.
:::

::: solution exr:wkch-lambda-one
$\Lambda_1 + \rho$ có các giá trị $1, 2$ trên $\alpha_0^\vee, \alpha_1^\vee$. Vậy $r_0$ cho $(1, 0)$ và $r_1$ cho $(0, 2)$. Với $r_0 r_1$: $r_1(\Lambda_1 + \rho) = \Lambda_1 + \rho - 2\alpha_1$ có giá trị $1 + 4 = 5$ trên $\alpha_0^\vee$, nên số mũ là $(5, 2)$. Tương tự, $r_1 r_0$ cho $(1, 4)$. Do đó
$$ \dim L(\Lambda_1)_{\Lambda_1 - (a, b)} = K(a, b) - K(a - 1, b) - K(a, b - 2) + \cdots , $$
trong đó dấu chấm thay cho $K(a - 5, b - 2) + K(a - 1, b - 4)$ và các số hạng có độ dài ít nhất $3$. Với $a \le 2$, $b \le 3$, chỉ ba số hạng đầu có thể khác $0$. Dùng $K(0, 0) = K(1, 0) = K(0, 1) = K(2, 0) = K(0, 2) = 1$, $K(1, 1) = 2$, $K(1, 2) = K(2, 1) = K(1, 3) = 3$, $K(2, 2) = 6$, $K(2, 3) = 8$, ta được:

- $(0, 2)$: $1 - 0 - 1 = 0$;
- $(1, 1)$: $2 - 1 - 0 = 1$;
- $(1, 2)$: $3 - 1 - 1 = 1$;
- $(2, 2)$: $6 - 3 - 1 = 2$;
- $(2, 3)$: $8 - 3 - 3 = 2$.

Các giá trị trên dây $\Lambda_1 - n\delta$ bắt đầu bằng $1, 1, 2$, như với $\Lambda_0$.
:::

::: solution exr:wkch-tensor
Theo @exr:ihwm-tensor-character và @thm:wkch-character-formula,
$$ e^\rho R \operatorname{ch} L(\Lambda) \operatorname{ch} L(\Lambda') = \sum_\mu m_\mu \sum_{w \in W} \varepsilon(w) e^{w(\mu + \rho)} . $$
Cho $\nu \in P_+$. Một số hạng $e^{w(\mu + \rho)}$ bằng $e^{\nu + \rho}$ chỉ khi $w(\mu + \rho) = \nu + \rho$. Giả sử điều này đúng với một $w \neq 1$. Viết $w = w' r_i$ với $\ell(w') = \ell(w) - 1$. Theo phần 3 của @prop:rirt-length, $w\alpha_i \in \Delta_-$, nên $w\alpha_i = -\sum_j c_j \alpha_j$, trong đó mọi $c_j \ge 0$ và các $c_j$ không đồng thời bằng $0$. Với mỗi $j$, $(\nu + \rho \mid \alpha_j) = \frac12 (\alpha_j \mid \alpha_j) \langle \nu + \rho, \alpha_j^\vee \rangle > 0$, nên $(\nu + \rho \mid w\alpha_i) < 0$. Nhưng dạng bất biến dưới $W$, nên $(\nu + \rho \mid w\alpha_i) = (\mu + \rho \mid \alpha_i)$, và số này $> 0$ vì $\mu \in P_+$. Đây là một mâu thuẫn, nên $w = 1$, và hệ số của $e^{\nu + \rho}$ là $m_\nu$.

Với $L(\Lambda_0) \otimes L(\Lambda_0)$, viết $\operatorname{ch} L(\Lambda_0) = e^{\Lambda_0}(1 + u + uv + \cdots)$, trong đó các số hạng ở dấu chấm có bậc không $\le (1, 1)$. Chỉ giữ lại các bậc $\le (1, 1)$. Khi đó $e^{-2\Lambda_0} \operatorname{ch}^2 \equiv 1 + 2u + 2uv$ và $R \equiv 1 - u - v$, nên tích là $\equiv 1 + u - v + 0 \cdot uv$. Các trọng $2\Lambda_0$, $2\Lambda_0 - \alpha_0$ và $2\Lambda_0 - \delta$ thuộc $P_+$, tại các bậc $(0, 0)$, $(1, 0)$, $(1, 1)$. Vậy $m_{2\Lambda_0} = 1$, $m_{2\Lambda_0 - \alpha_0} = 1$ và $m_{2\Lambda_0 - \delta} = 0$. Với $\Lambda_1 = \Lambda_0 + \frac12\alpha_1$ như trong Chương 6, ta có $2\Lambda_0 - \alpha_0 = 2\Lambda_1 - \delta$, một trọng cực đại trội của $L(2\Lambda_0)$.
:::

::: solution exr:wkch-principal-level-three
$A^T = A$, nên các nghiệm là $(n, n - 1)$, $(n - 1, n)$, $(n, n)$, có bội $1$, đọc thành $a\alpha_0^\vee + b\alpha_1^\vee$. $\Lambda + \rho$ có các giá trị $3, 2$, còn $\rho$ có các giá trị $1, 1$. Vậy tử số có các số mũ $5n - 2$, $5n - 3$, $5n$, và mẫu số có $2n - 1$, $2n - 1$, $2n$. Các số mũ $5n - 3$, $5n - 2$, $5n$ là các số nguyên $\ge 1$ thỏa $\equiv 0, 2, 3 \pmod 5$. Mẫu số là $\prod (1 - q^{2n-1}) \cdot \prod (1 - q^n)$. Tử số chia cho $\prod (1 - q^n)$ là $1/\prod (1 - q^m)$, với tích lấy trên các $m \ge 1$ có $m \equiv 1, 4 \pmod 5$. Điều này cho công thức.

Nhân tử thứ nhất có các hệ số $1, 1, 1, 2, 2, 3, 4$ (@eq:wkch-odd-parts). Nhân tử thứ hai đếm các phân hoạch thành các phần $\equiv \pm 1 \pmod 5$, tức là $1, 4, 6, \dots$; các hệ số của nó là $1, 1, 1, 1, 2, 2, 3$. Tích có các hệ số $1, 2, 3, 5, 8, 12, 18$ đến $q^6$. Chương trình `examples/A20/character` kiểm tra chúng đến $q^{14}$.
:::

::: solution exr:wkch-table-four
Chương trình cho các giá trị sau, với $k \le l$ (phần còn lại suy ra từ $m(k, l) = m(l, k)$):

| $k$ | $m(k, l)$ với $l = k, k + 1, \dots$ |
| --- | --- |
| $1$ | $1, 1, 1, 1$ ($l = 1$ đến $4$) |
| $2$ | $1, 2, 2, 2, 1, 1$ ($l = 2$ đến $7$) |
| $3$ | $3, 5, 6, 6, 6, 5, 3, 2, 1$ ($l = 3$ đến $11$) |
| $4$ | $8, 13, 16, 20, 20, 20, 16$ ($l = 4$ đến $10$) |
| $5$ | $23, 36, 50, 63, 72$ ($l = 5$ đến $9$) |
| $6$ | $64, 106, 151$ ($l = 6$ đến $8$) |
| $7$ | $195$ ($l = 7$) |

Tính đối xứng thứ nhất đến từ việc đổi chỗ hai chỉ số. Với tính đối xứng thứ hai, $\langle k\alpha_1 + l\alpha_2, \alpha_2^\vee \rangle = -4k + 2l$, nên $r_2(k, l) = (k, 4k - l)$. Phép phản xạ $r_2$ giữ nguyên các bội, và nó biến các nghiệm dương khác $\alpha_2$ thành các nghiệm dương. Chẳng hạn $m(3, 4) = m(3, 8) = 5$, và $m(2, 8) = m(2, 0) = 0$. Phép kiểm thử `TestExerciseTableFour` kiểm tra bảng và cả hai tính đối xứng.
:::

::: solution exr:wkch-freudenthal
Theo @cor:ivbf-value, $\Omega$ tác động lên $V$ bằng $|\Lambda + \rho|^2 - |\rho|^2$. Trên $V_\lambda$, hai số hạng đầu của @eq:ivbf-casimir tác động bằng $2(\rho \mid \lambda) + |\lambda|^2$. Lấy vết trên $V_\lambda$, và đặt $t_\alpha(\lambda) = \operatorname{tr}(T_\alpha \mid V_\lambda)$:
$$ \big(|\Lambda + \rho|^2 - |\lambda + \rho|^2\big) d_\lambda = 2 \sum_{\alpha \in \Delta_+} t_\alpha(\lambda) . $$
Chỉ có hữu hạn $t_\alpha(\lambda)$ khác $0$, vì $T_\alpha$ bằng $0$ trên $V_\lambda$ trừ khi $\lambda + \alpha$ là một trọng.

Với $X \colon V_{\lambda+\alpha} \to V_\lambda$ và $Y \colon V_\lambda \to V_{\lambda+\alpha}$, ta có $\operatorname{tr}(XY) = \operatorname{tr}(YX)$. Vậy $t_\alpha(\lambda) = \operatorname{tr}\big(\sum_s e_\alpha^{(s)} e_{-\alpha}^{(s)} \bigm| V_{\lambda+\alpha}\big)$. Theo @eq:ivbf-root-bracket và $(e_\alpha^{(s)} \mid e_{-\alpha}^{(s)}) = 1$,
$$ \sum_s e_\alpha^{(s)} e_{-\alpha}^{(s)} = T_\alpha + \operatorname{mult}\alpha \cdot \nu^{-1}(\alpha) , $$
và $\nu^{-1}(\alpha)$ tác động lên $V_{\lambda+\alpha}$ bằng $(\lambda + \alpha \mid \alpha)$. Do đó
$$ t_\alpha(\lambda) = t_\alpha(\lambda + \alpha) + \operatorname{mult}\alpha\, (\lambda + \alpha \mid \alpha)\, d_{\lambda+\alpha} . $$
Với $k$ lớn, $\lambda + k\alpha$ không $\le \Lambda$, nên $t_\alpha(\lambda + k\alpha) = 0$. Lặp lại đẳng thức này, và ta được công thức.

Kiểm tra: $\lambda = \Lambda_0 - \delta$. Vế trái là $(2(\Lambda_0 + \rho \mid \delta) - |\delta|^2) d_\lambda = 2(1 + 2) d_\lambda = 6 d_\lambda$. Ở vế phải, $\lambda + \alpha_0 = \Lambda_0 - \alpha_1$ không là trọng. Nghiệm $\alpha_1$ cho $(\Lambda_0 - \alpha_0 \mid \alpha_1) \cdot 1 = 2$, và $\delta$ cho $(\Lambda_0 \mid \delta) \cdot 1 = 1$. Vậy $6 d_\lambda = 2(2 + 1)$, và $d_\lambda = 1$, như trong @sec:wkch-denominator.
:::

::: solution exr:wkch-peterson
Làm việc với các tổng hình thức $F = \sum_{\beta \in Q_+} f_\beta e^{-\beta}$ có hệ số hữu tỉ. Định nghĩa $\Delta F = \sum |\beta|^2 f_\beta e^{-\beta}$, $\partial F = \sum (\rho \mid \beta) f_\beta e^{-\beta}$, và $\langle F, G \rangle = \sum_{\beta, \gamma} (\beta \mid \gamma) f_\beta g_\gamma e^{-\beta-\gamma}$. Từ $|\beta + \gamma|^2 = |\beta|^2 + 2(\beta \mid \gamma) + |\gamma|^2$,
$$ \Delta(FG) = (\Delta F)G + 2\langle F, G \rangle + F\,\Delta G , $$
và $\partial$ là một phép suy dẫn.

Toán tử $e^\lambda \mapsto |\lambda|^2 e^\lambda$ biến $e^\rho F$ thành $e^\rho(|\rho|^2 F - 2\partial F + \Delta F)$. Nó biến vế phải của @eq:wkch-denominator, nhân với $e^\rho$, thành $|\rho|^2$ nhân với chính nó, vì $|w\rho|^2 = |\rho|^2$. Vậy $\Delta R - 2\partial R = 0$.

Tiếp theo, $\log(1 - e^{-\alpha}) = -\sum_{k \ge 1} e^{-k\alpha}/k$, nên $\log R = -C$ với $C = \sum_\beta c_\beta e^{-\beta}$, và $R = \exp(-C)$. Các quy tắc ở trên cho $\partial R = -R\,\partial C$ và $\Delta R = R(-\Delta C + \langle C, C \rangle)$, trước hết cho các lũy thừa của $C$ và sau đó cho hàm mũ. Vì $R$ khả nghịch,
$$ \Delta C - 2\partial C = \langle C, C \rangle . $$
Hệ số của $e^{-\beta}$ chính là công thức truy hồi, vì $|\beta|^2 - 2(\rho \mid \beta) = (\beta \mid \beta - 2\rho)$.

Kiểm tra với $\widehat{\mathfrak{sl}}_2$, nơi $|\delta|^2 = 0$, $(\rho \mid \delta) = 2$ và $(\alpha_0 \mid \alpha_1) = -2$. Với $\beta = \delta$: vế trái là $-4c_\delta$, và các cặp $(\alpha_0, \alpha_1)$, $(\alpha_1, \alpha_0)$ cho $-4$. Vậy $c_\delta = 1 = \operatorname{mult}\delta$. Với $\beta = 2\delta$, vế trái là $-8c_{2\delta}$. Các cặp có thứ tự $(1, 0) + (1, 2)$ cho $2 \cdot (-2) = -4$, và $(0, 1) + (2, 1)$ cho $-4$. Các cặp $(2, 0) + (0, 2)$ cho $2 \cdot (-8) \cdot \frac14 = -4$, vì $c_{2\alpha_i} = \frac12$. Cặp $(1, 1) + (1, 1)$ cho $0$. Vậy $c_{2\delta} = 3/2 = \operatorname{mult}(2\delta) + \frac12 \operatorname{mult}\delta$, và $\operatorname{mult}(2\delta) = 1$.
:::

::: solution exr:wkch-garland-lepowsky
(a) $\Lambda^k \mathfrak{n}_-$ có các trọng $-\beta$ với $\operatorname{ht}\beta \ge k$. Một trọng $\mu$ của $C_k$ có dạng $-\beta + \lambda$, trong đó $\lambda \le \Lambda$ là một trọng của $L$, nên $\beta \le \Lambda - \mu$. Chỉ có hữu hạn $\beta$ và $\lambda$ như vậy, và $k \le \operatorname{ht}(\Lambda - \mu)$. Vậy mỗi không gian trọng có chiều hữu hạn và chỉ nằm trong hữu hạn $C_k$. Toán tử bờ giao hoán với $\mathfrak{h}$. Trên một không gian trọng, phức là một phức hữu hạn gồm các không gian có chiều hữu hạn, nên tổng đan dấu của các số chiều của các xích bằng tổng đan dấu của các số chiều của đồng điều. Cuối cùng, $\Lambda \mathfrak{n}_- = \bigotimes_\alpha \Lambda \mathfrak{g}_{-\alpha}$, và $\sum_k (-1)^k \operatorname{ch} \Lambda^k \mathfrak{g}_{-\alpha} = (1 - e^{-\alpha})^{\operatorname{mult}\alpha}$. Vậy $\sum_k (-1)^k \operatorname{ch} C_k = R \operatorname{ch} L$.

(b) Ở đây $\mathfrak{n}_- = \mathbb{C}f$, nên phức là $0 \to \mathbb{C}f \otimes L \to L \to 0$ với $f \otimes v \mapsto fv$. Đặt $\Lambda = m\alpha/2$; khi đó $L$ là bao tuyến tính của các $f^j v$, $0 \le j \le m$. Ta có $H_0 = L/fL = \mathbb{C}_\Lambda$, ứng với $w = 1$. Hạt nhân là bao tuyến tính của $f \otimes f^m v$, có trọng $\Lambda - (m + 1)\alpha$. Với $w = r$: $r(\Lambda + \rho) - \rho = -\Lambda - \alpha = \Lambda - (m + 1)\alpha$. Vậy $H_1 = \mathbb{C}_{r(\Lambda + \rho) - \rho}$. Ngoài ra $C_k = 0$ với $k \ge 2$, và $W = \{1, r\}$ với $\ell(r) = 1$, nên công thức đúng với mọi $k$.

(c) Theo (a) và công thức cho $H_k$, $R \operatorname{ch} L = \sum_k (-1)^k \sum_{\ell(w) = k} e^{w(\Lambda + \rho) - \rho} = \sum_w \varepsilon(w) e^{w(\Lambda + \rho) - \rho}$. Nhân với $e^\rho$.
:::

::: solution exr:wkch-lean-two-generators
Khai triển là
$$ 1 - u - v + u^3 v + u v^3 + u^2 v^2 - u^3 v^3 - u^4 v^2 - u^2 v^4 + u^5 v^4 + u^4 v^5 - u^5 v^5 . $$
Trong Lean:

```lean
example {R : Type*} [CommRing R] (u v : R) :
    (1 - u) * (1 - v) * (1 - u * v) * (1 - u ^ 2 * v) * (1 - u * v ^ 2) =
      1 - u - v + u ^ 3 * v + u * v ^ 3 + u ^ 2 * v ^ 2 - u ^ 3 * v ^ 3 - u ^ 4 * v ^ 2
        - u ^ 2 * v ^ 4 + u ^ 5 * v ^ 4 + u ^ 4 * v ^ 5 - u ^ 5 * v ^ 5 := by
  ring
```

Phần có bậc không quá $3$ là $1 - u - v$. Trong @eq:wkch-denominator, các số hạng có chiều cao không quá $3$ là $1$, $-e^{-\alpha_1}$, $-e^{-\alpha_2}$: các số hạng có độ dài $2$ nằm tại $(4, 1)$ và $(1, 4)$, có chiều cao $5$. Hai bên khớp nhau. Ở bậc $4$, tích có $u^3 v + u v^3 + u^2 v^2$, trong khi $R$ đầy đủ có thêm các nhân tử ở bậc đó, chẳng hạn $1 - u^3 v$ cho nghiệm $(3, 1)$; vậy phép cắt cụt chỉ đúng đến bậc $3$. Phép kiểm thử `TestExerciseLeanIdentity` kiểm tra khai triển bằng chương trình.
:::
