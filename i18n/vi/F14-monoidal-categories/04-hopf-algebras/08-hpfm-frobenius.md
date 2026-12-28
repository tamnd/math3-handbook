---
title: Đối ngẫu hữu hạn chiều và đại số Frobenius
source: content/F14-monoidal-categories/04-hopf-algebras/08-hpfm-frobenius.md
source_hash: "3f8d1f55"
translator: agent
reviewed_by: ""
---

Đại số $K^G$ của các hàm trên một nhóm hữu hạn là không gian đối ngẫu của $K[G]$: một hàm trên $G$ là một dạng tuyến tính trên $K[G]$. Phép nhân của nó đến từ phép đối nhân của $K[G]$, và phép đối nhân của nó đến từ phép nhân. Mỗi đại số Hopf hữu hạn chiều có một đại số Hopf đi đôi như thế không?

## Đại số Hopf đối ngẫu

Cho $H$ là một đại số Hopf hữu hạn chiều với [[dual-space|không gian đối ngẫu]] $H^*$. Với $f, f' \in H^*$, gọi $f \otimes f'$ là dạng $x \otimes y \mapsto f(x) f'(y)$ trên $H \otimes H$. Cách đặt này đồng nhất $H^* \otimes H^*$ với $(H \otimes H)^*$, vì nó đưa một tích của các cơ sở đối ngẫu đến một cơ sở đối ngẫu.

::: theorem thm:hpfm-dual (Đối ngẫu của một đại số Hopf)
Cho $H$ là một đại số Hopf hữu hạn chiều. Khi đó $H^*$ là một đại số Hopf với phép nhân, phép đối nhân và ánh xạ đối cực
$$ (f f')(x) = \sum f(x_1) f'(x_2) , \qquad \Delta(f)(x \otimes y) = f(xy) , \qquad S(f) = f \circ S , $$ {#eq:hpfm-dual}
đơn vị $\varepsilon$ và đối đơn vị $f \mapsto f(1)$. Ánh xạ lấy giá trị $H \to H^{**}$ là một đẳng cấu đại số Hopf. $H^*$ giao hoán khi và chỉ khi $H$ đối giao hoán.
:::

::: proof
Hai phần tử của $H^* \otimes H^* \otimes H^*$ bằng nhau nếu chúng có cùng giá trị tại mọi $x \otimes y \otimes z$. Vậy ta lấy giá trị của hai vế trong mỗi tiên đề. Nếu $\Delta(f) = \sum f_1 \otimes f_2$, thì @eq:hpfm-dual nói rằng $f(xy) = \sum f_1(x) f_2(y)$.

- *Đại số.* Phép nhân là tích chập của $\operatorname{Hom}(H, K)$ với đơn vị $\varepsilon$ (@prop:hpfm-convolution).
- *Đối đại số.* Cả hai vế của luật đối kết hợp đều có giá trị $f(xyz)$. Các luật đối đơn vị là $\sum f_1(1) f_2(x) = f(1x) = f(x)$ và $\sum f_1(x) f_2(1) = f(x)$.
- *Song đại số.* Theo các tiên đề của $H$, giá trị của $\Delta(f f')$ tại $x \otimes y$ là
$$ \begin{aligned} (f f')(xy) &= \sum f(x_1 y_1) f'(x_2 y_2) = \sum f_1(x_1) f_2(y_1) f'_1(x_2) f'_2(y_2) \\ &= \sum (f_1 f'_1)(x) \, (f_2 f'_2)(y) , \end{aligned} $$
và đó là giá trị của $\Delta(f) \Delta(f')$. Đẳng thức $\varepsilon(xy) = \varepsilon(x) \varepsilon(y)$ nói rằng đơn vị $\varepsilon$ của $H^*$ có kiểu nhóm. Đối đơn vị tương thích với tích và đơn vị vì $(f f')(1) = f(1) f'(1)$ và $\varepsilon(1) = 1$.
- *Ánh xạ đối cực.* Giá trị của $\sum S(f_1) f_2$ tại $x$ là $\sum f_1(S(x_1)) f_2(x_2) = f\bigl( \sum S(x_1) x_2 \bigr) = \varepsilon(x) f(1)$. Đó là đối đơn vị của $f$ nhân với đơn vị. Đẳng thức còn lại cũng thế.

Ánh xạ lấy giá trị đưa $x$ đến dạng $f \mapsto f(x)$ và là song ánh khi số chiều hữu hạn. Tích của các ảnh của $x$ và $y$ đưa $f$ đến $\sum f_1(x) f_2(y) = f(xy)$. Phép đối nhân của ảnh của $x$ đưa $f \otimes f'$ đến $(f f')(x) = \sum f(x_1) f'(x_2)$. Ảnh của $1$ là $f \mapsto f(1)$, tức là đối đơn vị của $H^*$, và vì thế là đơn vị của $H^{**}$. Đối đơn vị của $H^{**}$ là giá trị tại đơn vị $\varepsilon$ của $H^*$, và với ảnh của $x$, đó là $\varepsilon(x)$. Vậy ánh xạ lấy giá trị là một ánh xạ song đại số, và nó tương thích với $S$ theo @thm:hpfm-antipode.

Nếu $H$ đối giao hoán, thì $f f' = f' f$ theo @eq:hpfm-dual. Ngược lại, giả sử $H^*$ giao hoán. Khi đó $f \otimes f'$ có cùng giá trị tại $\Delta(x)$ và tại $\sigma(\Delta(x))$ với mọi $f$ và $f'$, nên hai phần tử ấy bằng nhau.
:::

Với $H = K[G]$, ta được đại số Hopf $K^G$ trong @ex:hpfm-antipodes. Với một số nhóm, đối ngẫu lại là một đại số nhóm. Điều này giải thích đẳng cấu với $\mathbb{C}^4$ trong @sec:hpfm-opening.

::: proposition prop:hpfm-fourier (Các đặc trưng của một nhóm abel hữu hạn)
Cho $G$ là một nhóm abel hữu hạn có $|G|$ đồng cấu khác nhau $G \to K^\times$. Chúng lập thành một nhóm $\widehat{G}$ với phép nhân hàm số. Ánh xạ
$$ K[G] \to K^{\widehat{G}} , \qquad g \mapsto (\chi \mapsto \chi(g)) , $$
là một đẳng cấu đại số Hopf, và ánh xạ tuyến tính $K[\widehat{G}] \to K^G$ với $\chi \mapsto \chi$ cũng vậy.
:::

::: proof
Cho $f \in K^G$. Khi đó $\Delta(f) = f \otimes f$ có nghĩa là $f(gh) = f(g) f(h)$, và điều kiện về đối đơn vị là $f(1) = 1$. Vậy các phần tử kiểu nhóm của $K^G$ là các đồng cấu $G \to K^\times$. Theo @prop:hpfm-grouplike, chúng độc lập. Có $|G| = \dim K^G$ phần tử như thế, nên $\widehat{G}$ là một cơ sở của $K^G$. Ánh xạ $K[\widehat{G}] \to K^G$ là song ánh, và nó tương thích với tích. Nó tương thích với các phép đối nhân và các đối đơn vị, vì $\chi$ có kiểu nhóm ở cả hai bên. Vậy nó là một đẳng cấu đại số Hopf. Đối ngẫu của nó là một đẳng cấu từ $(K^G)^* \cong K[G]$ đến $K[\widehat{G}]^* = K^{\widehat{G}}$, và nó đưa $g$ đến hàm $\chi \mapsto \chi(g)$.
:::

Với $\mathbb{Z}/4$ trên $\mathbb{C}$, đó là ánh xạ $F$ trong @sec:hpfm-opening. Đại số $K^{\widehat{G}}$ chỉ phụ thuộc vào số $|G|$. Phải xét đến phép đối nhân của đại số này thì mới cần nhóm $\widehat{G}$.

## Những đại số là đối ngẫu của chính mình

Đại số ma trận có một phép đối nhân $\Delta(e_{ij}) = \sum_k e_{ik} \otimes e_{kj}$ không khớp với phép nhân theo kiểu của một song đại số. Nó có khớp theo một cách khác không? Với $a, b \in M_n(K)$, ta tìm được $\Delta(ab) = a \Delta(b) = \Delta(a) b$, trong đó $a(u \otimes v) b = au \otimes vb$. Phần còn lại của mục này nói về điều đó.

::: definition def:hpfm-frobenius (Đại số Frobenius)
Một **đại số Frobenius** là một đại số hữu hạn chiều $A$ cùng với một dạng tuyến tính $\tau \colon A \to K$ mà hạt nhân không chứa iđêan trái nào ngoài 0.
:::

Không gian đối ngẫu $A^*$ là một môđun trái trên $A$ với $(af)(x) = f(xa)$. Một ánh xạ môđun $\Phi \colon A \to A^*$ được xác định bởi $\tau = \Phi(1)$, vì $\Phi(a) = a \tau$ là dạng $x \mapsto \tau(xa)$.

::: theorem thm:hpfm-frobenius (Ba cách mô tả một đại số Frobenius)
Cho $A$ là một đại số hữu hạn chiều và $\tau \colon A \to K$ là một dạng tuyến tính. Các điều sau tương đương.

1. Hạt nhân của $\tau$ không chứa iđêan trái nào ngoài 0.
2. Ánh xạ môđun $A \to A^*$, $a \mapsto a \tau$, là một đẳng cấu.
3. Có một phép đối nhân $\Delta$ trên $A$ với đối đơn vị $\tau$ sao cho $\Delta(ab) = a \Delta(b) = \Delta(a) b$ với mọi $a, b \in A$.
:::

::: proof
*1 và 2 tương đương.* Một phần tử $a$ thuộc hạt nhân của $a \mapsto a \tau$ khi và chỉ khi $\tau(xa) = 0$ với mọi $x$, tức là khi iđêan trái $Aa$ nằm trong $\ker \tau$. Vậy 1 nói rằng ánh xạ ấy là đơn ánh. Vì $\dim A = \dim A^*$, điều này tương đương với việc ánh xạ ấy là song ánh.

*Từ 3 đến 1.* Đặt $\Delta(1) = \sum_i u_i \otimes v_i$, và cho $a$ thuộc một iđêan trái $L$ với $\tau(L) = 0$. Khi đó $\Delta(a) = \Delta(1) a = \sum_i u_i \otimes v_i a$. Theo luật đối đơn vị, $a = \sum_i u_i \tau(v_i a)$. Tổng này bằng 0, vì $v_i a \in L$.

*Từ 2 đến 3.* Dạng song tuyến tính $(x, y) \mapsto \tau(xy)$ có tính chất là chỉ $y = 0$ thỏa mãn $\tau(xy) = 0$ với mọi $x$. Vậy nó không suy biến. Lấy một cơ sở $v_1, \dots, v_n$ của $A$ và cơ sở $u_1, \dots, u_n$ với $\tau(v_i u_j) = \delta_{ij}$. Với mọi $a \in A$, ta có
$$ a = \sum_i u_i \, \tau(v_i a) , \qquad a = \sum_i \tau(a u_i) \, v_i , $$ {#eq:hpfm-dual-bases}
vì đẳng thức thứ nhất đúng với $a = u_j$ và đẳng thức thứ hai đúng với $a = v_j$. Đặt $c = \sum_i u_i \otimes v_i$. Ta khẳng định rằng $ac = ca$. Dùng công thức thứ nhất cho $a u_i$ rồi công thức thứ hai cho $v_j a$:
$$ ac = \sum_i a u_i \otimes v_i = \sum_{i, j} u_j \, \tau(v_j a u_i) \otimes v_i = \sum_j u_j \otimes v_j a = ca . $$
Định nghĩa $\Delta(a) = ac = ca$. Khi đó $\Delta(ab) = a(bc) = a \Delta(b)$ và $\Delta(ab) = (ca) b = \Delta(a) b$. Các luật đối đơn vị là @eq:hpfm-dual-bases. Với luật đối kết hợp, cả hai vế là những ánh xạ tương thích với phép nhân nhân tử thứ nhất với $a$ ở bên trái. Vậy chỉ cần so sánh chúng tại 1:
$$ \sum_i \Delta(u_i) \otimes v_i = \sum_i c u_i \otimes v_i = \sum_{i, j} u_j \otimes v_j u_i \otimes v_i = \sum_j u_j \otimes v_j c = \sum_j u_j \otimes \Delta(v_j) . $$
:::

Trong @fig:hpfm-frobenius, hai đẳng thức ấy là ba hình có cùng một dạng.

::: figure fig:hpfm-frobenius {fig=f14-hpfm-frobenius width=0.95}
Luật Frobenius $a \Delta(b) = \Delta(ab) = \Delta(a) b$. Một sợi nối một phép đối nhân với một phép nhân có thể trượt từ bên này sang bên kia. Cả ba hình có cùng một dạng liên thông, với hai đầu ở trên và hai đầu ở dưới.
:::

::: example ex:hpfm-frobenius (Ba đại số Frobenius)
1. *Ma trận.* Cho $\tau$ là vết trên $M_n(K)$. Các cơ sở $v_{ij} = e_{ij}$ và $u_{ij} = e_{ji}$ thỏa mãn $\tau(v_{ij} u_{kl}) = \delta_{ik} \delta_{jl}$. Vậy $c = \sum_{i, j} e_{ji} \otimes e_{ij}$, và $\Delta(e_{ij}) = e_{ij} c = \sum_k e_{ik} \otimes e_{kj}$. Vết không tương thích với tích khi $n \ge 2$, vì $\tau(e_{12} e_{21}) = 1$ và $\tau(e_{12}) = 0$. Vậy đây không phải là một song đại số.
2. *Đại số nhóm.* Đặt $\tau(g) = 1$ với $g = 1$ và $\tau(g) = 0$ với $g \neq 1$. Cơ sở $g^{-1}$ là đối ngẫu của cơ sở $g$, và $\Delta(h) = \sum_g h g^{-1} \otimes g$. Đây không phải là phép đối nhân $h \otimes h$.
3. *Đa thức cắt cụt.* Đặt $A = K[x]/(x^n)$, và cho $\tau$ là ánh xạ lấy hệ số của $x^{n - 1}$. Mỗi iđêan khác 0 đều chứa $x^{n - 1}$, nên điều kiện 1 đúng. Ở đây $\Delta(1) = \sum_i x^i \otimes x^{n - 1 - i}$. Với $n = 2$, đó là $\Delta(1) = x \otimes 1 + 1 \otimes x$ với $\tau(a + bx) = b$, và $\mu(\Delta(1)) = 2x$.
:::

Không phải đại số nào cũng thuộc loại này. Trong $A = K[x, y]/(x^2, xy, y^2)$, mỗi không gian con của mặt phẳng sinh bởi $x$ và $y$ là một iđêan. Hạt nhân của một dạng tuyến tính có số chiều ít nhất là 2 trong không gian $A$ có số chiều 3, nên nó cắt mặt phẳng này theo một iđêan khác 0.

Các tiên đề của điều kiện 3 lại là những hình vẽ, nên một *vị nhóm Frobenius* có nghĩa trong mỗi phạm trù monoidal, không cần phép đối xứng. Mỗi đại số Hopf hữu hạn chiều cũng là một đại số Frobenius, và Chương 9 chứng minh điều này.

::: check chk:hpfm-frobenius
1. Cơ sở đối ngẫu của $1, x, x^2$ đối với $\tau$ trên $K[x]/(x^3)$ là gì?
2. Dạng $\tau(a + bx) = a$ trên $K[x]/(x^2)$ có phải là một dạng Frobenius không?
3. Với những $x \in K^G$ nào thì $\Delta(x) = x \otimes x$, nếu $G$ là nhóm đối xứng $S_3$ và $K = \mathbb{C}$?
:::
