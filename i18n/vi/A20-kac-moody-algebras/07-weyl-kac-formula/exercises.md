---
title: "Bài tập"
source: content/A20-kac-moody-algebras/07-weyl-kac-formula/exercises.md
source_hash: "616e63c2"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $A$ là một ma trận Cartan suy rộng đối xứng hóa được với một dạng bất biến chuẩn, $\rho$ là một vectơ Weyl, và $\widehat{\mathfrak{sl}}_2$ có các chỉ số $0, 1$ và các bậc $(a, b)$ của @sec:wkch-opening.

::: exercise exr:wkch-rank-one {level=1}
Cho $A = (2)$, nên $\mathfrak{g}(A) = \mathfrak{sl}_2$, và cho $\langle \Lambda, \alpha^\vee \rangle = m \in \mathbb{Z}_{\ge 0}$. Viết @eq:wkch-character-formula cho $L(\Lambda)$ với $x = e^{\alpha/2}$, và chỉ ra rằng $\operatorname{ch} L(\Lambda) = x^m + x^{m-2} + \dots + x^{-m}$.
:::

::: exercise exr:wkch-sign-det {level=1}
Với $\widehat{\mathfrak{sl}}_2$, viết các ma trận của $r_0$ và $r_1$ trên $\mathfrak{h}^*$ trong cơ sở $\alpha_0, \alpha_1, \Lambda_0$, và kiểm tra rằng $\det r_i = -1$, đúng như @lem:wkch-sign nói.
:::

::: exercise exr:wkch-sl3-terms {level=1}
Với $\mathfrak{sl}_3$, đặt $u = e^{-\alpha_1}$ và $v = e^{-\alpha_2}$. Viết sáu số hạng $\varepsilon(w) e^{w\rho - \rho}$ của @eq:wkch-denominator thành các đơn thức theo $u, v$, và kiểm tra đồng nhất thức bằng cách khai triển $(1 - u)(1 - v)(1 - uv)$.
:::

::: exercise exr:wkch-trivial {level=1}
(a) Môđun tầm thường $\mathbb{C}$ là một thương khả tích của $M(0)$. Suy ra @eq:wkch-denominator từ @thm:wkch-character-formula. (b) Chứng minh trong @sec:wkch-denominator không dùng sự kiện $L(0) = \mathbb{C}$ (@exr:ihwm-trivial). Vì sao không cần sự kiện đó?
:::

::: exercise exr:wkch-rho-shift {level=2}
Cho $A$ là một ma trận Cartan suy rộng bất kỳ và $w \in W$. Chỉ ra rằng $\rho - w\rho = \sum_{\alpha \in N(w^{-1})} \alpha$, trong đó $N(w^{-1})$ là tập các nghiệm dương mà $w^{-1}$ biến thành nghiệm âm (@eq:rirt-inversions). Dùng quy nạp theo $\ell(w)$ và chứng minh của @prop:rirt-length.
:::

::: exercise exr:wkch-stabilizer {level=2}
Cho $\Lambda \in P_+$ và $w \in W$ sao cho $w(\Lambda + \rho) = \Lambda + \rho$. Chỉ ra rằng $w = 1$. Đưa về một trọng thực có cùng các giá trị trên các $\alpha_i^\vee$, chuyển trọng đó sang $\mathfrak{h}_{\mathbb{R}}$ nhờ dạng, và dùng @lem:rirt-chamber.
:::

::: exercise exr:wkch-rank-two-mult {level=2}
Cho $A = \begin{pmatrix} 2 & -a \\ -a & 2 \end{pmatrix}$ với $a \ge 2$. Dùng @thm:wkch-gabber-kac để chỉ ra rằng $\mathfrak{n}_-$ trùng với đại số Lie tự do trên $f_1, f_2$ ở các bậc $(k, l)$ có $k, l \le a$. Suy ra rằng $(2, 2)$ có bội $1$ khi $a \ge 2$, và $(3, 3)$ có bội $3$ khi $a \ge 3$. Kiểm tra giá trị thứ nhất bằng @eq:wkch-recursion.
:::

::: exercise exr:wkch-kostant-type {level=2}
Cho $\Lambda \in P_+$, và viết $w \cdot \Lambda = w(\Lambda + \rho) - \rho$. Chỉ ra rằng $\operatorname{ch} L(\Lambda) = \sum_{w \in W} \varepsilon(w) \operatorname{ch} M(w \cdot \Lambda)$, và giải thích vì sao tổng này được xác định trong $\mathcal{E}$. Với $\mathfrak{sl}_3$ và $\Lambda = \omega_1 + \omega_2$, tính $\dim L(\Lambda)_0$ bằng @eq:wkch-kostant.
:::

::: exercise exr:wkch-lambda-one {level=2}
Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = \Lambda_1$, tìm bốn số mũ $\Lambda_1 + \rho - w(\Lambda_1 + \rho)$ với $1 \le \ell(w) \le 2$. Dùng @eq:wkch-kostant để tìm $\dim L(\Lambda_1)_{\Lambda_1 - (a, b)}$ với $(a, b) = (0, 2), (1, 1), (1, 2), (2, 2), (2, 3)$.
:::

::: exercise exr:wkch-tensor {level=2}
Cho $\Lambda, \Lambda' \in P_+$, và viết $L(\Lambda) \otimes L(\Lambda') = \bigoplus_\mu m_\mu L(\mu)$ như trong @prop:ihwm-tensor. Chỉ ra rằng với $\mu \in P_+$, số $m_\mu$ là hệ số của $e^{\mu + \rho}$ trong $e^\rho R \operatorname{ch} L(\Lambda) \operatorname{ch} L(\Lambda')$. Với $\widehat{\mathfrak{sl}}_2$, tìm $m_\mu$ trong $L(\Lambda_0) \otimes L(\Lambda_0)$ với $\mu = 2\Lambda_0$, $2\Lambda_0 - \alpha_0$ và $2\Lambda_0 - \delta$.
:::

::: exercise exr:wkch-principal-level-three {level=2}
Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = 2\Lambda_0 + \Lambda_1$, dùng @prop:wkch-principal để chỉ ra rằng
$$ F_\Lambda(q) = \prod_{n \ge 1} \frac{1}{1 - q^{2n-1}} \cdot \prod_{n \ge 1} \frac{1}{(1 - q^{5n-4})(1 - q^{5n-1})} , $$
và tìm các hệ số của nó đến $q^6$.
:::

::: exercise exr:wkch-table-four {level=2 compute=true}
Dùng chương trình `examples/A20/character` để tính các bội của nghiệm $m(k, l)$ với $a_{12} = a_{21} = -4$ đến chiều cao $14$. Kiểm tra các tính đối xứng $m(k, l) = m(l, k)$ và $m(k, l) = m(k, 4k - l)$, và giải thích tính đối xứng thứ hai bằng $r_2$.
:::

::: exercise exr:wkch-freudenthal {level=3 source=kac1990}
Cho $\Lambda \in P_+$, $V = L(\Lambda)$ và $d_\lambda = \dim V_\lambda$. Chứng minh công thức Freudenthal
$$ \big(|\Lambda + \rho|^2 - |\lambda + \rho|^2\big) d_\lambda = 2 \sum_{\alpha \in \Delta_+} \operatorname{mult}\alpha \sum_{k \ge 1} (\lambda + k\alpha \mid \alpha)\, d_{\lambda + k\alpha} . $$
Lấy vết của toán tử Casimir trên $V_\lambda$. Kiểm tra công thức với $\Lambda_0$ của $\widehat{\mathfrak{sl}}_2$ và $\lambda = \Lambda_0 - \delta$.
:::

::: exercise exr:wkch-peterson {level=3 source=kac1990}
Với $\beta \in Q_+ \setminus \{0\}$, đặt $c_\beta = \sum_{k \ge 1} \frac{1}{k} \operatorname{mult}(\beta/k)$, trong đó $\operatorname{mult}(\beta/k) = 0$ nếu $\beta/k$ không là nghiệm. Chứng minh công thức truy hồi Peterson
$$ (\beta \mid \beta - 2\rho)\, c_\beta = \sum_{\beta' + \beta'' = \beta} (\beta' \mid \beta'')\, c_{\beta'} c_{\beta''} , $$
với tổng lấy trên các cặp có thứ tự trong $Q_+ \setminus \{0\}$. Áp dụng toán tử $e^\lambda \mapsto |\lambda|^2 e^\lambda$ cho @eq:wkch-denominator. Kiểm tra công thức truy hồi với $\beta = \delta$ và $\beta = 2\delta$ trong $\widehat{\mathfrak{sl}}_2$.
:::

::: exercise exr:wkch-garland-lepowsky {level=4 source=garlandlepowsky1976}
Cho $\Lambda \in P_+$ và $L = L(\Lambda)$. Các xích $C_k = \Lambda^k \mathfrak{n}_- \otimes L$, với toán tử bờ của đồng điều của đại số Lie, tính đồng điều $H_k = H_k(\mathfrak{n}_-, L)$, và $\mathfrak{h}$ tác động trên toàn bộ các không gian này. (a) Chỉ ra rằng mỗi không gian trọng của $C_k$ có chiều hữu hạn, rằng một trọng cho trước chỉ xuất hiện trong hữu hạn $C_k$, và rằng $R \operatorname{ch} L = \sum_k (-1)^k \operatorname{ch} H_k$. (b) Với $A = (2)$, tính $H_0$ và $H_1$, và kiểm tra rằng $H_k = \bigoplus_{\ell(w) = k} \mathbb{C}_{w(\Lambda + \rho) - \rho}$. (c) Garland và Lepowsky đã chứng minh công thức này cho $H_k$ với mọi $A$ đối xứng hóa được. Thừa nhận công thức đó, hãy suy ra @eq:wkch-character-formula cho $L(\Lambda)$.
:::

::: exercise exr:wkch-lean-two-generators {level=2 lean=true}
Với ma trận có $a_{12} = a_{21} = -3$, các nghiệm dương có chiều cao không quá $3$ là $(1, 0)$, $(0, 1)$, $(1, 1)$, $(2, 1)$, $(1, 2)$. Chứng minh trong Lean, bằng `ring`, rằng
$$ (1 - u)(1 - v)(1 - uv)(1 - u^2 v)(1 - u v^2) $$
bằng khai triển của nó trong một vành giao hoán. Tìm phần có bậc không quá $3$, và so sánh nó với các số hạng có chiều cao không quá $3$ của @eq:wkch-denominator.
:::
