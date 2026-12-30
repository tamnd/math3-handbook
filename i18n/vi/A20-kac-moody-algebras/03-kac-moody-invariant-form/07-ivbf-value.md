---
title: "Giá trị của nó trên một môđun trọng cao nhất"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/07-ivbf-value.md
source_hash: "4848271a"
translator: agent
reviewed_by: ""
---

Trên một môđun sinh bởi một vectơ bị mọi $e_i$ triệt tiêu, $\Omega$ là một số. Số này hạn chế các trọng mà tại đó những vectơ như vậy có thể xuất hiện bên trong môđun.

Cho $A$ đối xứng hóa được, với một dạng bất biến chuẩn, và cố định một vectơ Weyl $\rho$. Cho $\Lambda \in \mathfrak{h}^*$, và cho $V$ là một $\mathfrak{g}(A)$-môđun sinh bởi một vectơ $v \neq 0$ sao cho
$$ e_i v = 0 \quad (i = 1, \dots, n), \qquad h v = \langle \Lambda, h \rangle v \quad (h \in \mathfrak{h}) . $$ {#eq:ivbf-top}
Chương 6 gọi một môđun như vậy là một môđun trọng cao nhất với trọng cao nhất $\Lambda$. Ở đây ta chỉ cần bổ đề sau. Với $\mu \in \mathfrak{h}^*$, đặt $V_\mu = \{u \in V : hu = \langle \mu, h \rangle u \text{ với mọi } h\}$.

::: lemma lem:ivbf-generated (Một môđun sinh bởi một vectơ) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Bao tuyến tính của các vectơ $f_{i_1} f_{i_2} \cdots f_{i_k} v$ với $k \ge 0$ là $V$. Vậy $V$ là tổng của các $V_\mu$ với $\mu \in \Lambda - Q_+$, và $V$ là môđun hạn chế.
:::

::: proof
Cho $W$ là bao tuyến tính của các vectơ này. Vectơ $w = f_{i_1} \cdots f_{i_k} v$ nằm trong $V_\mu$ với $\mu = \Lambda - \alpha_{i_1} - \dots - \alpha_{i_k}$, vì $[h, f_i] = -\langle \alpha_i, h \rangle f_i$. Vậy $\mathfrak{h} W \subseteq W$, và $f_j W \subseteq W$ theo định nghĩa của $W$. Ta chỉ ra $e_j w \in W$ bằng quy nạp theo $k$. Với $k = 0$, $e_j v = 0$. Với $k \ge 1$, viết $w = f_{i_1} w'$. Khi đó
$$ e_j w = f_{i_1} e_j w' + [e_j, f_{i_1}] w' = f_{i_1} e_j w' + \delta_{j i_1} \alpha_j^\vee w' . $$
Theo giả thiết quy nạp $e_j w' \in W$, và $\alpha_j^\vee w'$ là một bội của $w'$. Vậy $e_j W \subseteq W$. Các $x \in \mathfrak{g}$ sao cho $xW \subseteq W$ lập thành một đại số con, và đại số con này chứa các phần tử sinh $e_i$, $f_i$ và $\mathfrak{h}$. Vậy $W$ là một môđun con. Nó chứa $v$, nên $W = V$.

Với $u \in V_\mu$ và $\alpha \in \Delta_+$ ta có $\mathfrak{g}_\alpha u \subseteq V_{\mu + \alpha}$. Không gian này bằng $0$ trừ khi $\mu + \alpha \in \Lambda - Q_+$, tức là trừ khi $\alpha \le \Lambda - \mu$ trong $Q_+$. Chỉ có hữu hạn $\alpha$ có tính chất này. Mỗi vectơ của $V$ là một tổng hữu hạn của các $u$ như vậy, nên $V$ là môđun hạn chế.
:::

::: corollary cor:ivbf-value (Giá trị của $\Omega$) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Trên $V$, toán tử Casimir là phép nhân với vô hướng
$$ \Omega = (\Lambda \mid \Lambda + 2\rho) = |\Lambda + \rho|^2 - |\rho|^2 . $$ {#eq:ivbf-value}
:::

::: proof
Theo @lem:ivbf-generated, $V$ là môđun hạn chế, nên $\Omega$ xác định. Ta tính $\Omega v$ theo từng số hạng. Thứ nhất, $2\nu^{-1}(\rho) v = 2\langle \Lambda, \nu^{-1}(\rho) \rangle v = 2(\Lambda \mid \rho) v$. Tiếp theo, $\sum_k u_k u^k v = \sum_k \langle \Lambda, u_k \rangle \langle \Lambda, u^k \rangle v = \langle \Lambda, \nu^{-1}(\Lambda) \rangle v = (\Lambda \mid \Lambda) v$, như trong chứng minh của @thm:ivbf-casimir. Cuối cùng, $e_\alpha^{(s)} v \in V_{\Lambda + \alpha} = 0$ với $\alpha \in \Delta_+$, nên mỗi $T_\alpha v = 0$. Do đó $\Omega v = (\Lambda \mid \Lambda + 2\rho) v$. Theo @thm:ivbf-casimir, $\Omega$ giao hoán với mỗi $x \in \mathfrak{g}$, nên $\Omega$ là phép nhân với cùng vô hướng ấy trên mỗi vectơ $x_1 \cdots x_k v$. Bao tuyến tính của các vectơ này là $V$. Dạng thứ hai của giá trị là $(\Lambda + \rho \mid \Lambda + \rho) - (\rho \mid \rho)$.
:::

Giá trị phụ thuộc vào $\rho$. Nếu $\rho$ đổi thành $\rho + \lambda$ với $\lambda$ bằng không trên $\mathfrak{h}'$, giá trị tăng thêm $2(\Lambda \mid \lambda)$. Điều này khớp với @sec:ivbf-casimir: $\Omega$ tăng thêm $2\nu^{-1}(\lambda)$, và phần tử này tác động trên $v$ như phép nhân với $2(\Lambda \mid \lambda)$.

::: example ex:ivbf-value-affine (Các giá trị với $A_1^{(1)}$)
Lấy dạng chuẩn hóa của $A_1^{(1)}$ (@sec:ivbf-affine), và cho $\Lambda_1 \in \mathfrak{h}^*$ là phần tử có $\langle \Lambda_1, \alpha_i^\vee \rangle = \delta_{i1}$ và $\langle \Lambda_1, d \rangle = 0$. Khi đó $\Lambda_1 = \Lambda_0 + \tfrac12 \alpha_1$, vì $\langle \alpha_1, \alpha_0^\vee \rangle = -2$. Vậy $\rho = \Lambda_0 + \Lambda_1 = 2\Lambda_0 + \tfrac12 \alpha_1$ là một vectơ Weyl. Theo @eq:ivbf-light-cone,
$$ (\Lambda_0 \mid \Lambda_0 + 2\rho) = (\Lambda_0 \mid 5\Lambda_0 + \alpha_1) = 0, \qquad (\Lambda_1 \mid \Lambda_1 + 2\rho) = \big(\Lambda_0 + \tfrac12 \alpha_1 \bigm| 5\Lambda_0 + \tfrac32 \alpha_1\big) = \tfrac32 . $$
Với vectơ Weyl $\rho + \delta$, giá trị ứng với $\Lambda_0$ trở thành $2(\Lambda_0 \mid \delta) = 2$.
:::

Hàm `CasimirValue` tính @eq:ivbf-value bằng phân số chính xác. Phép kiểm thử của nó kiểm tra @ex:ivbf-value-affine, giá trị $6$ với $\mathfrak{sl}_3$ và nghiệm cao nhất của nó, và giá trị $-\tfrac{12}{5}$ với $(2, -3; -3, 2)$ và $\Lambda_1$.

::: proposition prop:ivbf-singular (Các vectơ bị mọi $e_i$ triệt tiêu nằm ở đâu) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $V$ như trong @eq:ivbf-top, và cho $u \in V_\mu$ là một vectơ khác không sao cho $e_i u = 0$ với mọi $i$. Khi đó
$$ |\mu + \rho|^2 = |\Lambda + \rho|^2 . $$
:::

::: proof
Cho $W = U(\mathfrak{g}) u$ là môđun con sinh bởi $u$. Môđun này thỏa @eq:ivbf-top với $u$ và $\mu$ thay cho $v$ và $\Lambda$. Theo @cor:ivbf-value, $\Omega$ tác động trên $W$ như phép nhân với $|\mu + \rho|^2 - |\rho|^2$. Trên $V$, nó tác động như phép nhân với $|\Lambda + \rho|^2 - |\rho|^2$. Toán tử $\Omega$ trên $W$ là thu hẹp của $\Omega$ trên $V$, theo @eq:ivbf-casimir, và $u \ne 0$. Vậy hai số ấy bằng nhau.
:::

Với $A_1^{(1)}$ và $\Lambda = \Lambda_0$, cho $\mu = \Lambda_0 - a\alpha_0 - b\alpha_1$ với $a, b \ge 0$, và $m = a - b$. Khi đó $\mu = \Lambda_0 + m\alpha_1 - a\delta$, và @eq:ivbf-light-cone cho $(\mu \mid \mu + 2\rho) = 2m(m + 1) - 6a$. Vậy điều kiện của @prop:ivbf-singular là
$$ m(m + 1) = 3a . $$ {#eq:ivbf-singular-affine}
Vectơ $f_1 v$ có $(a, b) = (0, 1)$ và $m = -1$. Nó bị $e_0$ triệt tiêu, và cũng bị $e_1$ triệt tiêu, vì $e_1 f_1 v = \langle \Lambda_0, \alpha_1^\vee \rangle v = 0$. Vectơ $f_0 v$ có $(a, b) = (1, 0)$, không thỏa @eq:ivbf-singular-affine. Thật vậy, $e_0 f_0 v = v \ne 0$. @fig:ivbf-singular cho thấy các điểm thỏa phương trình này.

::: figure fig:ivbf-singular {fig=a20-ivbf-singular width=0.9}
Các trọng $\mu = \Lambda_0 + m\alpha_1 - a\delta$ nằm dưới $\Lambda_0$ của $A_1^{(1)}$, đặt tại điểm $(m, -a)$, với $a \le 10$ và $b = a - m \le 16$. Đường cong là parabol $m(m + 1) = 3a$, tức là tập $|\mu + \rho|^2 = |\Lambda_0 + \rho|^2$. Các điểm đặc nằm trên parabol.
:::

::: check chk:ivbf-value

1. Tính $(\Lambda \mid \Lambda + 2\rho)$ với $\mathfrak{sl}_2$, dạng chuẩn và $\Lambda = k\alpha_1/2$.
2. Trong $V$ với $A_1^{(1)}$ và $\Lambda_0$, chỉ ra rằng $e_0 f_0^2 v = 0$, và kiểm tra $(a, b) = (2, 0)$ với @eq:ivbf-singular-affine.
:::
