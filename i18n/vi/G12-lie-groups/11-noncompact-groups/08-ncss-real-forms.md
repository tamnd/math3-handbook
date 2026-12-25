---
title: "Các dạng thực và biểu diễn unita"
source: content/G12-lie-groups/11-noncompact-groups/08-ncss-real-forms.md
source_hash: "e01cca88"
translator: agent
reviewed_by: ""
---

Một đại số Lie đơn phức $\mathfrak{l}$ có thể có nhiều dạng thực, tức là các đại số thực $\mathfrak{g}$ có $\mathfrak{g}_{\mathbb{C}} \cong \mathfrak{l}$. Một trong số đó là compact. Ta liệt kê các dạng còn lại của các đại số cổ điển. Các đại số phức cũng là các đại số thực, và chúng có mặt trong danh sách.

Cho $\mathbb{F}$ là $\mathbb{R}$, $\mathbb{C}$ hoặc $\mathbb{H}$, với $d = \dim_{\mathbb{R}}\mathbb{F}$. Các ma trận trên $\mathbb{F}$ tác động lên các cột từ bên trái, và các vô hướng tác động từ bên phải. Ta dùng các đại số Lie thực sau đây.

- $\mathfrak{sl}(n, \mathbb{F})$: các ma trận $X$ cỡ $n \times n$ có $\operatorname{Re}\operatorname{tr} X = 0$, và có $\operatorname{tr} X = 0$ khi $\mathbb{F} = \mathbb{C}$.
- $\mathfrak{so}(p, q)$, $\mathfrak{su}(p, q)$, $\mathfrak{sp}(p, q)$: các $X$ trên $\mathbb{R}$, $\mathbb{C}$, $\mathbb{H}$ có $X^*S + SX = 0$ với $S = \operatorname{diag}(1, \dots, 1, -1, \dots, -1)$, trong đó có $p$ dấu $+$ và $q$ dấu $-$. Khi $\mathbb{F} = \mathbb{C}$ thì thêm $\operatorname{tr} X = 0$.
- $\mathfrak{sp}(2n, \mathbb{R})$: các $X$ có $X^TS + SX = 0$ với $S = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$ viết theo các khối cỡ $n$.
- $\mathfrak{so}^*(2n)$: các ma trận $X$ cỡ $n \times n$ trên $\mathbb{H}$ có $X^*S + SX = 0$ với $S = j \cdot 1$.

::: proposition prop:ncss-real-forms (Nghiệm hạn chế của các nhóm cổ điển) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mỗi đại số trong bảng là nửa đơn, và $\theta X = -X^*$ là một phép đối hợp Cartan. Bảng cho biết $K$ của nhóm ma trận liên thông, hạng thực, và các nghiệm hạn chế. Ở đây $i < j$, mọi dấu đều xuất hiện, và bội đứng sau dấu hai chấm. Một nghiệm có bội $0$ thì không có mặt.

| $\mathfrak{g}$ | $K$ | hạng | nghiệm hạn chế |
| --- | --- | --- | --- |
| $\mathfrak{sl}(n, \mathbb{F})$, $n \ge 2$ | $SO(n)$, $SU(n)$, $Sp(n)$ | $n - 1$ | $\pm(t_i - t_j) : d$ |
| $\mathfrak{so}(p, q)$, $1 \le p \le q$, $p + q \ge 3$ | $SO(p) \times SO(q)$ | $p$ | $\pm t_i \pm t_j : 1$, $\pm t_i : q - p$ |
| $\mathfrak{su}(p, q)$, $1 \le p \le q$ | $S(U(p) \times U(q))$ | $p$ | $\pm t_i \pm t_j : 2$, $\pm t_i : 2(q - p)$, $\pm2t_i : 1$ |
| $\mathfrak{sp}(p, q)$, $1 \le p \le q$ | $Sp(p) \times Sp(q)$ | $p$ | $\pm t_i \pm t_j : 4$, $\pm t_i : 4(q - p)$, $\pm2t_i : 3$ |
| $\mathfrak{sp}(2n, \mathbb{R})$, $n \ge 1$ | $U(n)$ | $n$ | $\pm t_i \pm t_j : 1$, $\pm2t_i : 1$ |
| $\mathfrak{so}^*(2n)$, $n \ge 2$ | $U(n)$ | $r = \lfloor n/2 \rfloor$ | $\pm t_i \pm t_j : 4$, $\pm t_i : 4(n - 2r)$, $\pm2t_i : 1$ |

Nếu $\mathfrak{g}$ là một đại số nửa đơn phức có dạng thực compact $\mathfrak{u}$, và $\mathfrak{t}$ là không gian con abel tối đại trong $\mathfrak{u}$ thì $\mathfrak{k} = \mathfrak{u}$, $\mathfrak{p} = i\mathfrak{u}$ và $\mathfrak{a} = i\mathfrak{t}$. Các nghiệm hạn chế là các nghiệm của $\mathfrak{g}$ đối với $\mathfrak{t}_{\mathbb{C}}$, tất cả có bội $2$.
:::

*Kế hoạch:* một chứng minh là đủ cho các đại số của một dạng $\langle v, w \rangle = v^*Sw$. Một phần tử $X$ cũng chính là một dạng $\langle v, Xw \rangle$ có một tính đối xứng.

::: proof
*Tính nửa đơn.* Mọi đại số này chứa $X^*$ cùng với $X$. Sai khác một đẳng cấu, các phức hóa là $\mathfrak{sl}_n$, $\mathfrak{sl}_n \oplus \mathfrak{sl}_n$, $\mathfrak{sl}_{2n}$ trong hàng thứ nhất, rồi đến $\mathfrak{so}_{p + q}$, $\mathfrak{sl}_{p + q}$, $\mathfrak{sp}_{2(p + q)}$, $\mathfrak{sp}_{2n}$ và $\mathfrak{so}_{2n}$. Với $\mathbb{H}$, hãy dùng @prop:gliea-quaternionic: $M(n, \mathbb{H})$ là dạng thực của $M(2n, \mathbb{C})$ gồm các ma trận giao hoán với một ánh xạ phản tuyến tính. Phần $j$ của $v^*Sw$ là một dạng song tuyến tính phức trên $\mathbb{C}^{2n}$. Nó thay phiên khi $S = \operatorname{diag}(\pm1)$ và đối xứng khi $S = j \cdot 1$, và $\mathfrak{g}$ gồm các ma trận quaternion bảo toàn nó. Các đại số phức này là nửa đơn (@ex:kill-semisimple). Vậy tâm của $\mathfrak{g}$ là $0$, và ta áp dụng được @prop:ncss-star.

*Hàng thứ nhất.* Chứng minh giống như chứng minh của @ex:ncss-roots-sln, với $\mathfrak{g}_\alpha = \mathbb{F}E_{ij}$. Một ma trận Hermite giao hoán với một ma trận đường chéo có các phần tử thực khác nhau thì là đường chéo, và các phần tử của nó là số thực.

*Các vectơ đẳng hướng.* Trong các hàng còn lại $S^* = \varepsilon S$ và $S^*S = 1$, với $\varepsilon = -1$ trong hai hàng cuối và $\varepsilon = 1$ trong các hàng kia. Ta tìm các vectơ $v_i^+$, $v_i^-$ với $1 \le i \le r$ và một phần còn lại $V_0$ sao cho $\langle v_i^+, v_i^+ \rangle = \langle v_i^-, v_i^- \rangle = 0$ và $\langle v_i^+, v_i^- \rangle \ne 0$. Mọi đường thẳng này và $V_0$ phải trực giao với nhau đối với $v^*w$, hơn nữa các cặp khác nhau và $V_0$ cũng phải trực giao với nhau đối với dạng này. Với $S = \operatorname{diag}(\pm1)$, lấy $v_i^\pm = e_i \pm e_{p + i}$. Với $\mathfrak{sp}(2n, \mathbb{R})$, lấy $e_i$ và $e_{n + i}$. Với $\mathfrak{so}^*(2n)$, lấy $v_l^\pm = e_{2l - 1} \pm e_{2l}i$ với $1 \le l \le r$ và quaternion $i$, trong đó $(e_1 + e_2i)^*S(e_1 + e_2i) = j - iji = 0$. Phần còn lại $V_0$ có số chiều $q - p$, $0$ và $n - 2r \le 1$. Cho $Hv_i^\pm = \pm t_iv_i^\pm$ và $HV_0 = 0$. Các $H$ này là ma trận Hermite, nằm trong $\mathfrak{g}$ và tạo thành một không gian abel $\mathfrak{a} \subseteq \mathfrak{p}$ có số chiều $r$.

*Không gian này là tối đại.* Cho $X \in \mathfrak{p}$ giao hoán với $\mathfrak{a}$. Nó giữ các đường thẳng và $V_0$. Trên $v_i^\pm$ nó là một số thực $c_i^\pm$, vì nó là ma trận Hermite. Vì $\langle v_i^+, v_i^- \rangle \ne 0$, ta được $c_i^- = -c_i^+$. Trên $V_0$ ma trận $S$ là $\pm1$ hoặc $j$. Nếu nó là $\pm1$ thì $X^* = -X$, nên $X = 0$ ở đó. Nếu nó là $j$ thì $X$ là một số thực $x$ có $2xj = 0$. Vậy $X \in \mathfrak{a}$.

*Các nghiệm.* Với $X \in \mathfrak{g}$, cho $\beta_X(v, w) = \langle v, Xw \rangle$. Cách này cho mọi dạng tuyến tính theo $w$ và có $\beta(w, v) = -\varepsilon\overline{\beta(v, w)}$. Ta cũng có $\beta_{[H, X]}(v, w) = -\beta_X(Hv, w) - \beta_X(v, Hw)$. Vậy nếu $\beta_X$ chỉ khác $0$ trên một cặp không gian riêng của $H$ có các giá trị $\mu$ và $\nu$ thì $X$ có trọng $-(\mu + \nu)$. Với $i \ne j$, giá trị trên $v_i^\pm, v_j^\pm$ là một phần tử bất kỳ của $\mathbb{F}$, và điều này cho $\pm t_i \pm t_j$ với bội $d$. Các giá trị trên $v_i^\pm$ và $V_0$ cho $\pm t_i$ với bội $d \dim V_0$. Giá trị $c$ trên $v_i^\pm, v_i^\pm$ có $c = -\varepsilon\bar c$. Với $\varepsilon = 1$ nó là ảo, có $d - 1$ chiều, và với $\varepsilon = -1$ nó là thực. Điều này cho $\pm2t_i$. Với $\mathbb{F} = \mathbb{C}$, điều kiện $\operatorname{tr} X = 0$ chỉ bỏ đi một phần của trọng $0$.

*Nhóm $K$.* Đại số của nó gồm các $X \in \mathfrak{g}$ có $X^* = -X$. Trong hàng thứ nhất, đây là đại số của $SO(n)$, $SU(n)$ hoặc $Sp(n)$. Trong các hàng còn lại, điều kiện có nghĩa là $X^* = -X$ và $SX = XS$. Với $S = \operatorname{diag}(\pm1)$, đây là các cặp khối. Trong hai hàng cuối $X$ giao hoán với $S$, mà $S$ và các số thực sinh ra một bản sao của $\mathbb{C}$, nên ta được $\mathfrak{u}(n)$.

*Các đại số phức.* Theo chứng minh của @cor:ncss-compact-forms, phép liên hợp ứng với $\mathfrak{u}$ là một phép đối hợp Cartan. Phần còn lại là phân tích theo nghiệm của $\mathfrak{g}$, mà các không gian trong đó có số chiều phức $1$.
:::

Mỗi hàng đều qua được một phép kiểm tra: $\dim\mathfrak{p}$ bằng hạng cộng với tổng các bội của các nghiệm dương. Với $\mathfrak{su}(p, q)$, số này là $2pq$.

Một số đại số nhỏ nằm ngoài danh sách hoặc xuất hiện hai lần. Các đại số $\mathfrak{so}(1, 1)$, $\mathfrak{so}^*(2)$ và $\mathfrak{so}(2, \mathbb{C})$ là các đại số abel. Các đại số $\mathfrak{so}(2, 2) \cong \mathfrak{sl}(2, \mathbb{R}) \oplus \mathfrak{sl}(2, \mathbb{R})$, $\mathfrak{so}^*(4) \cong \mathfrak{su}(2) \oplus \mathfrak{sl}(2, \mathbb{R})$ và $\mathfrak{so}(4, \mathbb{C})$ không đơn. Trong số chiều $3$ ta có $\mathfrak{su}(1, 1) \cong \mathfrak{so}(1, 2) \cong \mathfrak{sp}(2, \mathbb{R}) = \mathfrak{sl}(2, \mathbb{R})$.

Ta phát biểu mà không chứng minh rằng danh sách cổ điển là đầy đủ [@cartan1914; @helgason2001]. Năm đại số phức ngoại lệ có tất cả $12$ dạng thực không compact: một của $G_2$, hai của $F_4$, bốn của $E_6$, ba của $E_7$ và hai của $E_8$. Bản thân năm đại số đó, xem như các đại số thực, không được tính trong số $12$ này.

## Các lớp liên hợp của $SL(2, \mathbb{R})$ {#sec:ncss-classes}

Trong $SL(2, \mathbb{R})$ không có nhóm con abel nào gặp mọi lớp (@fig:ncss-classes). Cho $g \in SL(2, \mathbb{R})$ có vết $s$, nên các trị riêng của nó là các nghiệm của $\lambda^2 - s\lambda + 1$.

1. Cho $|s| > 2$. Có hai trị riêng thực. Ta có thể nhân một vectơ riêng với một số, nên $g$ liên hợp với $\operatorname{diag}(\lambda, 1/\lambda)$ trong $SL(2, \mathbb{R})$. Có một lớp với mỗi $s$. Lớp này gặp $A$ hoặc $-A$.
2. Cho $|s| < 2$. Khi đó $g$ có các trị riêng $e^{\pm i\varphi}$ với $0 < \varphi < \pi$. Nó liên hợp với một phép quay góc $\varphi$ hoặc góc $-\varphi$. Hai phép quay này liên hợp với nhau trong $GL(2, \mathbb{R})$ qua $D = \operatorname{diag}(1, -1)$. Chúng không liên hợp với nhau trong $SL(2, \mathbb{R})$: mọi ma trận của $GL(2, \mathbb{R})$ liên hợp phép quay này thành phép quay kia là $D$ nhân với một ma trận $x + yJ$ giao hoán với các phép quay, và $\det D(x + yJ) = -(x^2 + y^2) < 0$. Vậy có hai lớp với mỗi $s$, và cả hai đều gặp $K$.
3. Cho $s = 2$ và $g \ne 1$. Khi đó $g$ liên hợp với $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ hoặc với nghịch đảo của ma trận này. Hai ma trận này liên hợp với nhau qua $D$, và các ma trận giao hoán với chúng có định thức $x^2 > 0$. Vậy với $s = 2$ có ba lớp, kể cả lớp của $1$. Với $s = -2$ có thêm ba lớp nữa, là các lớp đối của ba lớp này.

::: figure fig:ncss-classes {fig=g12-ncss-classes width=0.72}
Các lớp liên hợp của $SL(2, \mathbb{R})$. Một ma trận $g$ được vẽ tại điểm $(\frac12\operatorname{tr} g, \frac12(g_{12} - g_{21}))$, điểm này nằm ngoài hình tròn đơn vị mở. Mỗi đường thẳng đứng, hoặc mỗi nửa của một đường thẳng bị hình tròn cắt, là một lớp. Đường thẳng đi qua chấm $1$ và đường thẳng đi qua chấm $-1$ đều có ba lớp.
:::

## Biểu diễn unita {#sec:ncss-unitary}

Theo Chương 5, mọi biểu diễn của một nhóm compact là unita đối với một tích vô hướng nào đó. Với một nhóm đơn không compact thì điều hoàn toàn trái ngược xảy ra.

::: proposition prop:ncss-no-unitary (Không có biểu diễn unita hữu hạn chiều) {lean="none: chứng minh cần vi phân của một đồng cấu liên tục giữa các nhóm Lie, mà Mathlib không có"}
Cho $G$ liên thông, và cho $\mathfrak{g}$ đơn và không compact. Khi đó mọi đồng cấu liên tục $\pi \colon G \to U(n)$ là tầm thường.
:::

::: proof
Theo @thm:gexp-continuous-smooth, $\pi$ trơn. Hạt nhân của $d\pi$ là một iđêan, nên nó là $\mathfrak{g}$ hoặc $0$. Giả sử nó là $0$, và cho $b(X, Y) = -\operatorname{tr}(d\pi(X)d\pi(Y))$. Với $X \ne 0$, ma trận $d\pi(X)$ là phản Hermite và khác $0$, nên $b(X, X)$ là tổng các bình phương của các giá trị tuyệt đối của các phần tử của nó. Do đó $b$ là một tích vô hướng trên $\mathfrak{g}$, và $b([X, Y], Z) = -b(Y, [X, Z])$. Vậy $\operatorname{ad} X$ phản đối xứng đối với $b$, và $\kappa(X, X) = \operatorname{tr}((\operatorname{ad} X)^2) \le 0$ với mọi $X$. Nhưng $\mathfrak{p} \ne 0$, và $\kappa > 0$ ở đó. Vậy $d\pi = 0$, và $\pi = 1$ trên nhóm mà $\exp\mathfrak{g}$ sinh ra, tức là $G$.
:::

Vậy biểu diễn của $SL(2, \mathbb{R})$ trên $\mathbb{C}^2$ không unita đối với bất kỳ tích vô hướng nào. Các biểu diễn unita không tầm thường của $G$ có tồn tại, chẳng hạn trên $L^2(G)$, nhưng chúng có số chiều vô hạn. Tập N26 nghiên cứu chúng.

::: check chk:ncss-real-forms
1. Tìm $K$, hạng thực và các nghiệm hạn chế của $\mathfrak{sp}(1, 1)$. Đại số $\mathfrak{so}(p, q)$ nào có cùng các số này?
2. $\operatorname{diag}(2, \frac12)$ có liên hợp với nghịch đảo của nó trong $SL(2, \mathbb{R})$ không?
3. Giả thiết nào của @prop:ncss-no-unitary không đúng với $SU(2) \times SL(2, \mathbb{R})$?
:::
