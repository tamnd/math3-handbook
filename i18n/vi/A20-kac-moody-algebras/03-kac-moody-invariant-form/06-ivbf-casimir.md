---
title: "Toán tử Casimir"
source: content/A20-kac-moody-algebras/03-kac-moody-invariant-form/06-ivbf-casimir.md
source_hash: "f1ce6557"
translator: agent
reviewed_by: ""
---

Phần tử Casimir của một đại số nửa đơn là một tổng theo các cơ sở đối ngẫu. Với $\mathfrak{g}(A)$ tổng này vô hạn, và ta sắp xếp lại nó để nó tác động trên một lớp môđun rộng.

Cho $A$ đối xứng hóa được, với một dạng bất biến chuẩn $(\cdot \mid \cdot)$ trên $\mathfrak{g} = \mathfrak{g}(A)$. Trong A9, vectơ Weyl là một nửa tổng các nghiệm dương, và $\langle \rho, \alpha_i^\vee \rangle = 1$ với mỗi $i$ (@prop:wchf-rho). Ở đây tổng ấy vô hạn, nên ta chỉ giữ tính chất thứ hai.

::: definition def:ivbf-weyl-vector (Vectơ Weyl) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Một **vectơ Weyl của đại số Kac-Moody** $\mathfrak{g}(A)$ là một phần tử $\rho \in \mathfrak{h}^*$ sao cho $\langle \rho, \alpha_i^\vee \rangle = 1$ với $i = 1, \dots, n$.
:::

Các đối nghiệm độc lập tuyến tính, nên vectơ Weyl tồn tại. Hai vectơ Weyl sai khác một $\lambda$ bằng không trên $\mathfrak{h}'$, và các $\lambda$ này lập thành một không gian có chiều $\dim \mathfrak{h} - n = n - r$. Vậy $\rho$ duy nhất khi và chỉ khi $\det A \ne 0$. Với một ma trận afin không phân tích được, các $\lambda$ ấy là các bội của $\delta$, vì $\delta \ne 0$ bằng không trên $\mathfrak{h}'$ (@sec:ivbf-affine). Theo @eq:ivbf-coroot, mọi vectơ Weyl đều có
$$ (\rho \mid \alpha_i) = \tfrac12 (\alpha_i \mid \alpha_i) . $$ {#eq:ivbf-rho}

::: definition def:ivbf-restricted (Môđun hạn chế) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Một $\mathfrak{g}(A)$-môđun $V$ là một **môđun hạn chế** nếu với mỗi $v \in V$ ta có $\mathfrak{g}_\alpha v = 0$ với mọi $\alpha \in \Delta_+$, trừ một số hữu hạn $\alpha$.
:::

Môđun phụ hợp không hạn chế khi $\Delta_+$ vô hạn, vì $[x, h] = -\operatorname{ht}(\alpha)\, x \ne 0$ với mỗi phần tử khác không $x \in \mathfrak{g}_\alpha$ khi $\langle \alpha_i, h \rangle = 1$ với mọi $i$. Các môđun của @sec:ivbf-value là hạn chế.

Với $\alpha \in Q_+ \setminus \{0\}$, cho $e_\alpha^{(1)}, \dots, e_\alpha^{(m)}$ là một cơ sở của $\mathfrak{g}_\alpha$, với $m = \dim \mathfrak{g}_\alpha$, có thể bằng $0$. Theo phần 2 của @thm:ivbf-form, có một cơ sở đối ngẫu $e_{-\alpha}^{(1)}, \dots, e_{-\alpha}^{(m)}$ của $\mathfrak{g}_{-\alpha}$, với $(e_\alpha^{(s)} \mid e_{-\alpha}^{(t)}) = \delta_{st}$. Cho $u_1, \dots, u_N$ là một cơ sở của $\mathfrak{h}$ và $u^1, \dots, u^N$ là [[dual-basis|cơ sở đối ngẫu]] của nó đối với dạng, với $(u_k \mid u^j) = \delta_{kj}$. Trong đại số bao $U(\mathfrak{g})$ (@def:pbw-enveloping), đặt
$$ T_\alpha = \sum_s e_{-\alpha}^{(s)} e_\alpha^{(s)} . $$
Trên một môđun hạn chế $V$, $T_\alpha v = 0$ trừ khi $\mathfrak{g}_\alpha v \ne 0$. Vậy với $v \in V$, tổng sau chỉ có hữu hạn số hạng khác không:
$$ \Omega v = 2\nu^{-1}(\rho)\, v + \sum_k u_k u^k v + 2\sum_{\alpha \in \Delta_+} T_\alpha v . $$ {#eq:ivbf-casimir}

::: definition def:ivbf-casimir (Toán tử Casimir) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Toán tử $\Omega$ của @eq:ivbf-casimir là **toán tử Casimir của đại số Kac-Moody** $\mathfrak{g}(A)$ trên môđun hạn chế $V$.
:::

Vì sao lại là ba số hạng này? Giả sử $A^T$ là ma trận Cartan của một đại số Lie đơn hữu hạn chiều $L$. Khi đó $\mathfrak{g} \cong L$ (@thm:kmal-finite), và phần tử Casimir của dạng (@def:ssla-casimir) là
$$ \sum_k u_k u^k + \sum_{\alpha > 0} \sum_s \big( e_\alpha^{(s)} e_{-\alpha}^{(s)} + e_{-\alpha}^{(s)} e_\alpha^{(s)} \big) = \sum_k u_k u^k + \sum_{\alpha > 0} \nu^{-1}(\alpha) + 2\sum_{\alpha > 0} T_\alpha , $$
theo @eq:ivbf-root-bracket, vì mỗi $\mathfrak{g}_\alpha$ có chiều $1$. Một nửa tổng các nghiệm dương là $\rho$, nên phần tử này là $\Omega$. Khi có vô hạn nghiệm, $2\nu^{-1}(\rho)$ thay cho tổng của các $\nu^{-1}(\alpha)$.

$\Omega$ phụ thuộc vào các lựa chọn. Nếu $\rho$ đổi thành $\rho + \lambda$, thì $\Omega$ thay đổi một lượng $2\nu^{-1}(\lambda)$, một phần tử của $\mathfrak{c}$. Nếu dạng được nhân với $t > 0$, mọi cơ sở đối ngẫu đều bị chia cho $t$, và $\nu^{-1}$ cũng vậy; vậy $\Omega$ bị chia cho $t$. Đổi $\mathfrak{h}''$ thì dạng trên $\mathfrak{h}$ đổi, và cùng với nó là hai số hạng đầu. Phần tử $T_\alpha$ không phụ thuộc vào các cơ sở (@exr:ivbf-casimir-bases).

::: lemma lem:ivbf-dual-shift (Chuyển một thừa số qua các cơ sở đối ngẫu) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $\alpha, \beta \in Q_+ \setminus \{0\}$ và $z \in \mathfrak{g}_{\beta - \alpha}$. Khi đó, trong $\mathfrak{g} \otimes \mathfrak{g}$,
$$ \sum_s e_{-\alpha}^{(s)} \otimes [z, e_\alpha^{(s)}] = \sum_s [e_{-\beta}^{(s)}, z] \otimes e_\beta^{(s)} . $$ {#eq:ivbf-dual-shift}
:::

::: proof
Cả hai vế nằm trong $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\beta$. Định nghĩa một phép ghép cặp song tuyến tính giữa $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\beta$ và $\mathfrak{g}_\alpha \otimes \mathfrak{g}_{-\beta}$ bởi $\langle x \otimes y, x' \otimes y' \rangle = (x \mid x')(y \mid y')$. Theo tính đối xứng của dạng, cơ sở $e_{-\alpha}^{(s)} \otimes e_\beta^{(t)}$ ghép cặp với cơ sở $e_\alpha^{(p)} \otimes e_{-\beta}^{(q)}$ cho $\delta_{sp}\delta_{tq}$. Vậy phép ghép cặp là hoàn hảo, và chỉ cần ghép cả hai vế với mỗi $e_\alpha^{(p)} \otimes e_{-\beta}^{(q)}$. Vế trái cho $([z, e_\alpha^{(p)}] \mid e_{-\beta}^{(q)})$, và vế phải cho $([e_{-\beta}^{(q)}, z] \mid e_\alpha^{(p)})$. Với mọi $x$, $y$, tính bất biến và tính đối xứng cho
$$ ([z, x] \mid y) = -([x, z] \mid y) = -(x \mid [z, y]) = (x \mid [y, z]) = ([y, z] \mid x) . $$
Với $x = e_\alpha^{(p)}$ và $y = e_{-\beta}^{(q)}$, hai số ấy bằng nhau. Khi $\mathfrak{g}_\alpha$ hoặc $\mathfrak{g}_\beta$ bằng $0$, cả hai vế bằng $0$.
:::

::: theorem thm:ivbf-casimir (Toán tử Casimir giao hoán) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Cho $V$ là một $\mathfrak{g}(A)$-môđun hạn chế. Khi đó $\Omega x v = x \Omega v$ với mọi $x \in \mathfrak{g}(A)$ và $v \in V$.
:::

Chứng minh chỉ dùng việc $V$ hạn chế. Ta không cần $\mathfrak{h}$ tác động chéo hóa được trên $V$.

::: proof
*Các tổng hữu hạn.* Cho $x \in \mathfrak{g}$ và $v \in V$. Chọn một tập hữu hạn $F \subset \Delta_+$ chứa mọi $\alpha$ sao cho $\mathfrak{g}_\alpha v \ne 0$ hoặc $\mathfrak{g}_\alpha x v \ne 0$. Cho $\Omega_F$ là phần tử của $U(\mathfrak{g})$ cho bởi @eq:ivbf-casimir với tổng chỉ lấy trên $F$. Khi đó $\Omega v = \Omega_F v$ và $\Omega x v = \Omega_F x v$, nên $(x\Omega - \Omega x) v = [x, \Omega_F] v$. Điều này vẫn đúng khi $F$ lớn lên. Ta tính $[x, \Omega_F]$ trong $U(\mathfrak{g})$.

*Phần Cartan.* Với $h \in \mathfrak{h}$ ta có $[h, T_\alpha] = \sum_s \big( -\langle \alpha, h \rangle + \langle \alpha, h \rangle \big) e_{-\alpha}^{(s)} e_\alpha^{(s)} = 0$, và $U(\mathfrak{h})$ giao hoán. Vậy $[h, \Omega_F] = 0$.

*Phần tử $e_i$.* Với $\lambda \in \mathfrak{h}^*$ ta có $\sum_k \langle \lambda, u_k \rangle u^k = \nu^{-1}(\lambda) = \sum_k \langle \lambda, u^k \rangle u_k$, vì giá trị của dạng trên mỗi vế và $u_j$ đều bằng $\langle \lambda, u_j \rangle$. Cùng với $[e_i, h] = -\langle \alpha_i, h \rangle e_i$, điều này cho
$$ \Big[e_i, \sum_k u_k u^k\Big] = -e_i \nu^{-1}(\alpha_i) - \nu^{-1}(\alpha_i) e_i = -2\nu^{-1}(\alpha_i) e_i + (\alpha_i \mid \alpha_i) e_i . $$
Theo @eq:ivbf-rho, $[e_i, 2\nu^{-1}(\rho)] = -2(\rho \mid \alpha_i) e_i = -(\alpha_i \mid \alpha_i) e_i$. Vậy vectơ Weyl khử số hạng cuối, và hai số hạng đầu của $\Omega_F$ cho $-2\nu^{-1}(\alpha_i) e_i$.

Với $\gamma \in Q_+ \setminus \{0\}$, đặt $Y_\gamma = \sum_s [e_i, e_{-\gamma}^{(s)}] e_\gamma^{(s)}$ và $X_\gamma = \sum_s e_{-\gamma}^{(s)} [e_i, e_\gamma^{(s)}]$, vậy $[e_i, T_\gamma] = Y_\gamma + X_\gamma$. Áp dụng @lem:ivbf-dual-shift với $\beta = \gamma + \alpha_i$ và $z = e_i$, rồi áp dụng ánh xạ $a \otimes b \mapsto ab$. Ta được $X_\gamma = -Y_{\gamma + \alpha_i}$. Ta có $Y_\gamma v \ne 0$ chỉ khi $\mathfrak{g}_\gamma v \ne 0$, và $X_\gamma v \ne 0$ chỉ khi $\mathfrak{g}_{\gamma + \alpha_i} v \ne 0$. Vậy ta có thể lấy $F$ đủ lớn để mọi $\gamma$ như vậy đều nằm trong $F$, và khi đó
$$ \sum_{\gamma \in F} [e_i, T_\gamma] v = \sum_\gamma Y_\gamma v - \sum_\gamma Y_{\gamma + \alpha_i} v = \sum_{\gamma - \alpha_i \notin Q_+ \setminus \{0\}} Y_\gamma v , $$
với $\gamma$ chạy trên $Q_+ \setminus \{0\}$. Trong tổng cuối, $\gamma = \alpha_i$ cho $Y_{\alpha_i} = [e_i, f_i] e_i / \varepsilon_i = \nu^{-1}(\alpha_i) e_i$, vì $f_i / \varepsilon_i$ đối ngẫu với $e_i$. Mọi $\gamma$ khác của tổng này không chứa $\alpha_i$, nên $\alpha_i - \gamma$ không nằm trong $Q_+$ và cũng không nằm trong $-Q_+$. Khi đó $[e_i, \mathfrak{g}_{-\gamma}] \subseteq \mathfrak{g}_{\alpha_i - \gamma} = 0$, và $Y_\gamma = 0$. Do đó $[e_i, \Omega_F] v = -2\nu^{-1}(\alpha_i) e_i v + 2\nu^{-1}(\alpha_i) e_i v = 0$.

*Phần tử $f_i$.* Theo cùng cách, với $[f_i, h] = \langle \alpha_i, h \rangle f_i$ và @eq:ivbf-rho, hai số hạng đầu của $\Omega_F$ cho $2 f_i \nu^{-1}(\alpha_i)$. Đặt $Y'_\gamma = \sum_s [f_i, e_{-\gamma}^{(s)}] e_\gamma^{(s)}$ và $X'_\gamma = \sum_s e_{-\gamma}^{(s)} [f_i, e_\gamma^{(s)}]$. Khi đó $X'_{\alpha_i} = (f_i / \varepsilon_i)[f_i, e_i] = -f_i \nu^{-1}(\alpha_i)$. Với $\gamma \ne \alpha_i$, @lem:ivbf-dual-shift với $\beta = \gamma - \alpha_i$ và $z = f_i$ cho $X'_\gamma = -Y'_{\gamma - \alpha_i}$ khi $\gamma - \alpha_i \in Q_+$; trong trường hợp ngược lại, $\mathfrak{g}_{\gamma - \alpha_i} = 0$ và $X'_\gamma = 0$. Vậy các tổng của các $Y'_\gamma v$ và của các $X'_\gamma v$ triệt tiêu nhau, trừ $X'_{\alpha_i} v$, và $[f_i, \Omega_F] v = 2f_i \nu^{-1}(\alpha_i) v - 2f_i \nu^{-1}(\alpha_i) v = 0$.

*Sinh.* Các $x \in \mathfrak{g}$ sao cho $x\Omega = \Omega x$ trên $V$ lập thành một đại số con: nếu $x$ và $y$ giao hoán với $\Omega$, thì $xy\Omega - yx\Omega = \Omega xy - \Omega yx$. Theo @prop:kmal-derived, các $e_i$ và $f_i$ sinh ra $\mathfrak{g}'(A)$, và $\mathfrak{g}(A) = \mathfrak{g}'(A) + \mathfrak{h}$. Vậy đại số con ấy là toàn bộ $\mathfrak{g}(A)$.
:::

@fig:ivbf-casimir cho thấy sự triệt tiêu với $e_1$.

::: figure fig:ivbf-casimir {fig=a20-ivbf-casimir width=0.8}
Sự triệt tiêu trong chứng minh của @thm:ivbf-casimir với $z = e_1$ và $A = (2, -3; -3, 2)$, trên các nghiệm dương $\gamma = x\alpha_1 + y\alpha_2$ có chiều cao không quá $6$. Một mũi tên từ $\gamma$ đến $\gamma + \alpha_1$ nghĩa là $X_\gamma$ và $Y_{\gamma + \alpha_1}$ triệt tiêu nhau. Mọi nghiệm khác mà không có mũi tên đi vào đều có $Y_\gamma = 0$. Chỉ còn lại $Y_{\alpha_1}$ (hình vuông), và nó triệt tiêu với các số hạng đến từ $\mathfrak{h}$.
:::

::: check chk:ivbf-casimir

1. Với $A = (2, -2; -2, 2)$, cho hai vectơ Weyl khác nhau, và hiệu của hai toán tử Casimir của chúng.
2. Trong chứng minh, vì sao $Y_\gamma = 0$ với $\gamma = \alpha_2$ và $z = e_1$?
:::
