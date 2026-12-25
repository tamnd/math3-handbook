---
title: "Dàn trọng"
source: content/A9-lie-algebras/11-highest-weight-modules/02-hwm-weights.md
source_hash: "07f2cb94"
translator: agent
reviewed_by: ""
---

Các trọng của mọi môđun hữu hạn chiều nằm trong một dàn của $H^*$.

## Các trọng có giá trị nguyên

Với $\lambda \in H^*$ và $\alpha \in \Phi$ ta viết $\langle\lambda, \alpha\rangle = \lambda(h_\alpha)$. Khi $\lambda$ là một nghiệm, đây là số nguyên $\langle\lambda, \alpha\rangle$ của Chương 7, theo @eq:rtsp-cartan-integer. Vậy do tính tuyến tính, nó là phép ghép cặp của Chương 7 trên không gian thực $E$ sinh bởi các nghiệm. Phép phản xạ $s_\alpha(\lambda) = \lambda - \langle\lambda, \alpha\rangle\alpha$ mở rộng ra $H^*$, và tác động của $W$ cũng vậy.

::: definition def:hwm-weight-lattice (Dàn trọng)
Theo định nghĩa, **dàn trọng** của $\Phi$ là $\Lambda = \{\lambda \in H^* : \langle\lambda, \alpha\rangle \in \mathbb{Z} \text{ với mọi } \alpha \in \Phi\}$.
:::

::: lean def:hwm-weight-lattice
:::

$\Lambda$ là một nhóm con của $H^*$. Nó chứa [[root-lattice|dàn nghiệm]] $Q$ (@thm:rtsp-euclidean).

Các đối nghiệm $h_{\alpha_1}, \dots, h_{\alpha_\ell}$ của các nghiệm đơn tạo thành một cơ sở của $H$. Thật vậy, đẳng cấu $H \cong H^*$ của dạng Killing đưa $h_{\alpha_i}$ đến $2\alpha_i/(\alpha_i, \alpha_i)$, và $\Delta$ là một cơ sở của $H^*$. Vậy cơ sở đối ngẫu tồn tại.

::: definition def:hwm-fundamental-weight (Trọng cơ bản)
Theo định nghĩa, các **trọng cơ bản** $\omega_1, \dots, \omega_\ell \in H^*$ là các phần tử thỏa mãn $\langle\omega_i, \alpha_j\rangle = \delta_{ij}$ với $1 \leq i, j \leq \ell$.
:::

::: lean def:hwm-fundamental-weight
:::

::: proposition prop:hwm-lattice-basis (Một cơ sở của dàn trọng) {lean="none: needs the existence of the fundamental weights, which Mathlib does not give"}
Một phần tử $\lambda \in H^*$ thuộc $\Lambda$ khi và chỉ khi $\langle\lambda, \alpha_i\rangle \in \mathbb{Z}$ với mọi $i$. Vậy $\Lambda$ là một nhóm abel tự do với cơ sở $\omega_1, \dots, \omega_\ell$. Nó nằm trong $E$, và $W$ ánh xạ nó lên chính nó.
:::

::: proof
Cho $\Lambda'$ là tập các $\lambda$ với $\langle\lambda, \alpha_i\rangle \in \mathbb{Z}$ với mọi $i$. Với mọi $\lambda \in H^*$ ta có $\lambda = \sum_i \langle\lambda, \alpha_i\rangle\omega_i$, nên các $\omega_i$ là một cơ sở của nhóm $\Lambda'$. Nói riêng $\alpha_i = \sum_j \langle\alpha_i, \alpha_j\rangle\omega_j$. Ma trận của các số nguyên này khả nghịch, vì $\Delta$ cũng là một cơ sở của $H^*$. Vậy mỗi $\omega_i$ là một tổ hợp của $\Delta$ với các hệ số hữu tỉ, và $\Lambda' \subseteq E$.

Nếu $\lambda \in \Lambda'$, thì $s_i\lambda = \lambda - \langle\lambda, \alpha_i\rangle\alpha_i$ thuộc $\Lambda'$, vì $\alpha_i \in \Lambda'$. Do đó $w\Lambda' = \Lambda'$ với mọi $w \in W$ (@thm:wgrp-generated). Cho $\beta$ là một nghiệm dương. Theo @prop:rsys-add-simple, $\beta = w\alpha_i$ với một $w \in W$ nào đó và một $i$ nào đó. Theo @prop:wgrp-finite, $\langle\lambda, \beta\rangle = \langle w^{-1}\lambda, \alpha_i\rangle \in \mathbb{Z}$. Vì $\langle\lambda, -\beta\rangle = -\langle\lambda, \beta\rangle$, điều này cho $\Lambda' = \Lambda$.
:::

Vậy một điểm của $\Lambda$ là một danh sách $\ell$ số nguyên $p_i = \langle\lambda, \alpha_i\rangle$. Ta thường viết $(p_1, \dots, p_\ell)$ thay cho $p_1\omega_1 + \dots + p_\ell\omega_\ell$. Trong $\mathfrak{sl}_n$ ta có $\langle\varepsilon_k, \alpha_i\rangle = \delta_{ki} - \delta_{k,i+1}$, nên $\omega_k = \varepsilon_1 + \dots + \varepsilon_k$ với $1 \leq k \leq n - 1$.

::: proposition prop:hwm-index (Chỉ số của dàn nghiệm) {lean="none: the index of the root lattice in the weight lattice is a determinant; Mathlib does not state it"}
Cho $A = (\langle\alpha_i, \alpha_j\rangle)$. Khi đó $\Lambda/Q$ là một nhóm hữu hạn cấp $\det A$.
:::

::: proof
Các hàng của $A$ là các tọa độ của các $\alpha_i$ trong cơ sở $(\omega_j)$. Theo @thm:fab-smith có các cơ sở của $\Lambda$ và của $Q$ mà trong đó ma trận là $\operatorname{diag}(d_1, \dots, d_\ell)$ với các số nguyên $d_i \geq 0$, và $\det A = \pm d_1 \cdots d_\ell$. Vì $\det A \neq 0$, thương $\Lambda/Q$ là tổng trực tiếp của các nhóm $\mathbb{Z}/d_i$, có cấp $\lvert\det A\rvert$. Ma trận $A$ là ma trận Gram $((\alpha_i, \alpha_j))$ nhân với ma trận đường chéo có các phần tử $2/(\alpha_j, \alpha_j) > 0$. Ma trận Gram của một cơ sở có định thức dương, nên $\det A > 0$.
:::

::: example ex:hwm-lattice-rank-two (Hạng hai)
Với $A_2$ các hàng của $A$ là $(2, -1)$ và $(-1, 2)$, nên chỉ số là $3$. Ở đây $\omega_1 = \tfrac13(2\alpha_1 + \alpha_2)$ và $\omega_2 = \tfrac13(\alpha_1 + 2\alpha_2)$. @fig:hwm-lattice-a2 cho thấy cả hai dàn.

Với $B_2$ ta lấy $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2$ (@ex:rsys-b2-base). Các hàng là $(2, -2)$ và $(-1, 2)$, và chỉ số là $2$. Ở đây $\omega_1 = \varepsilon_1$ và $\omega_2 = \tfrac12(\varepsilon_1 + \varepsilon_2)$ (@fig:hwm-fundamental-b2).

Với $G_2$, với nghiệm ngắn $\alpha_1$, các hàng là $(2, -1)$ và $(-3, 2)$. Chỉ số là $1$, nên $\Lambda = Q$, với $\omega_1 = 2\alpha_1 + \alpha_2$ và $\omega_2 = 3\alpha_1 + 2\alpha_2$.
:::

::: figure fig:hwm-lattice-a2 {fig=a9-hwm-lattice-a2 width=0.72}
Dàn trọng của $A_2$. Các chấm lớn là dàn nghiệm $Q$. Các chấm nhỏ và các vòng tròn nhỏ là hai lớp kề khác của nó trong $\Lambda$, lớp của $\omega_1$ và lớp của $\omega_2$. Các mũi tên là các nghiệm đơn và các trọng cơ bản.
:::

::: figure fig:hwm-fundamental-b2 {fig=a9-hwm-fundamental-b2 width=0.62}
Các nghiệm và các trọng cơ bản của $B_2$. Miền được tô màu là buồng cơ bản. Các chấm là các điểm của $\Lambda$, và các chấm lớn thuộc $Q$.
:::

## Trọng của các môđun hữu hạn chiều

::: proposition prop:hwm-weights-integral (Các trọng của môđun hữu hạn chiều) {lean="none: needs Weyl's theorem and the modules of sl2, which Mathlib does not have"}
Cho $V$ là một $\mathfrak{g}$-môđun hữu hạn chiều, $\mu$ là một trọng của $V$ và $\alpha \in \Phi$.

1. $\mu \in \Lambda$.
2. $\dim V_{w\mu} = \dim V_\mu$ với mọi $w \in W$. Vậy $W$ hoán vị các trọng của $V$, và nó giữ nguyên các bội.
3. Nếu $m = \langle\mu, \alpha\rangle \geq 0$, thì $\dim V_{\mu - k\alpha} \geq \dim V_\mu$ với $0 \leq k \leq m$. Vậy $\mu, \mu - \alpha, \dots, \mu - m\alpha$ là các trọng.
:::

::: proof
Cho $S_\alpha$ là không gian sinh bởi bộ ba $e_\alpha, h_\alpha, f_\alpha$ của @eq:rtsp-triple, một bản sao của $\mathfrak{sl}_2$. Không gian $U = \sum_{k \in \mathbb{Z}} V_{\mu + k\alpha}$ là một $S_\alpha$-môđun hữu hạn chiều, vì $e_\alpha$ và $f_\alpha$ thay đổi trọng đi $\pm\alpha$. Phần tử $h_\alpha$ tác động lên $V_{\mu + k\alpha}$ như số $m + 2k$, trong đó $m = \langle\mu, \alpha\rangle$. Các số này khác nhau với các $k$ khác nhau, nên $V_{\mu + k\alpha}$ là không gian trọng của $U$ ứng với trọng $m + 2k$ của $\mathfrak{sl}_2$.

Theo @prop:sltw-symmetric, $m$ là một số nguyên, và điều này chứng minh phần 1. Các trọng $m$ và $-m$ của $U$ có bội bằng nhau, và $-m$ ứng với $\mu - m\alpha = s_\alpha(\mu)$. Các phép phản xạ sinh ra $W$, nên phần 2 được suy ra. Với phần 3, cho $0 \leq k \leq m$. Các bội của $U$ tăng từ trọng $-m$ theo các bước $2$ cho đến $0$ hoặc $1$, rồi giảm. Vậy bội của $m - 2k$ ít nhất bằng bội của $m$.
:::

::: definition def:hwm-dominant (Trọng trội)
Một **trọng trội**, còn gọi là trọng nguyên trội, là một $\lambda \in \Lambda$ thỏa mãn $\langle\lambda, \alpha_i\rangle \geq 0$ với $1 \leq i \leq \ell$. Tập các trọng trội là $\Lambda^+$.
:::

::: lean def:hwm-dominant
:::

Vậy các trọng trội là các điểm của $\Lambda$ nằm trong [[weyl-chamber|buồng cơ bản]] đóng $\overline{C}$ của @eq:wgrp-closed-chamber.

## Quỹ đạo của các trọng

Theo @prop:wgrp-fundamental-domain mọi quỹ đạo của $W$ trong $\Lambda$ chứa đúng một trọng trội. Kích thước quỹ đạo của một $\lambda$ trội là $\lvert W\rvert$ chia cho cấp của nhóm con ổn định. Theo @prop:wgrp-stabilizer các $s_i$ với $\langle\lambda, \alpha_i\rangle = 0$ sinh ra nhóm con ổn định. Trong $A_2$, ở đó $\lvert W\rvert = 6$, quỹ đạo của $(a, b)$ có $6$ điểm với $a, b > 0$. Nó có $3$ điểm khi một trong hai số là $0$, và quỹ đạo của $0$ là một điểm.

Thuật toán tiếp theo tìm trọng trội trước rồi chỉ đi xuống theo thứ tự @eq:hwm-order, trong đó $\mu \leq \lambda$ nghĩa là $\lambda - \mu$ là một tổng của các nghiệm đơn. Nó tính $s_i\mu$ bằng @eq:wgrp-point.

::: algorithm alg:hwm-orbit (Quỹ đạo của một trọng)
Đầu vào: các số nguyên $\langle\alpha_i, \alpha_j\rangle$ và một trọng $\mu \in \Lambda$ cho bởi các số $p_j$ của nó. Đầu ra: quỹ đạo $W\mu$, với trọng trội đứng đầu.

1. Khi còn một $p_i$ âm, thay $\mu$ bằng $s_i\mu$.
2. Bắt đầu một danh sách với kết quả. Với mỗi $\nu$ của danh sách, theo thứ tự, và mỗi $i$ với $\langle\nu, \alpha_i\rangle > 0$, thêm $s_i\nu$ vào cuối nếu nó mới.
:::

Nếu $p_i < 0$, thì $s_i\mu = \mu - p_i\alpha_i > \mu$. Quỹ đạo hữu hạn, nên bước 1 kết thúc, và nó kết thúc ở trọng trội $\mu^+$ của quỹ đạo. Nói riêng $\mu \leq \mu^+$. Bây giờ cho $\nu$ là một điểm bất kỳ của quỹ đạo. Bước 1 dẫn từ $\nu$ lên đến $\mu^+$. Một bước từ $\kappa$ đến $s_i\kappa$ trên đường đi này có $\langle\kappa, \alpha_i\rangle < 0$, nên $\langle s_i\kappa, \alpha_i\rangle > 0$. Do đó bước 2 có thể đi ngược lại theo đường đi, và nó tìm thấy $\nu$. Hàm `Orbit` trong `examples/A9/weights` là thuật toán này.

::: check chk:hwm-weights
1. Viết $\varepsilon_1$, $\varepsilon_2$ và $\varepsilon_3$ của $\mathfrak{sl}_3$ dưới dạng $p_1\omega_1 + p_2\omega_2$. Những trọng nào trong đó là trội?
2. Tìm trọng trội trong quỹ đạo của $-\omega_1$ với $A_2$, $B_2$ và $G_2$.
3. $\mu = \tfrac12\alpha_1$ có thể là một trọng của một môđun hữu hạn chiều với $\mathfrak{sl}_2$, và với $\mathfrak{sl}_3$, hay không?
:::
