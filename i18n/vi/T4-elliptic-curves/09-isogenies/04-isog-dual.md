---
title: "Đẳng giống đối ngẫu"
source: content/T4-elliptic-curves/09-isogenies/04-isog-dual.md
source_hash: "6bb136cf"
translator: agent
reviewed_by: ""
---

Đẳng giống bậc 2 của Chương 4 có một bạn đồng hành $\psi$ với $\psi\phi = [2]$. Mọi đẳng giống đều có một bạn đồng hành như vậy.

## Phân tích qua một đẳng giống tách được

::: lemma lem:isog-factor (Phân tích một đẳng giống)
Cho $\phi : E \to E'$ là một đẳng giống tách được, và $\psi : E \to E''$ là một đẳng giống với $\ker \phi \subseteq \ker \psi$. Khi đó có duy nhất một đẳng giống $\lambda : E' \to E''$ với $\psi = \lambda\phi$.
:::

::: proof
Đặt $m = \deg \phi$, nên $\#\ker \phi = m$ theo @thm:isog-kernel-degree. Với $T \in \ker \phi$, phép tịnh tiến $\tau_T(P) = P + T$ là một ánh xạ hữu tỉ có nghịch đảo hữu tỉ $\tau_{-T}$. Vậy $h \mapsto h \circ \tau_T$ là một tự đẳng cấu của $\overline{K}(E)$. Với $T \neq O$, nó làm dịch chuyển $x$, vì $x(P + T) = x(P)$ sẽ buộc $2P = -T$ với mọi $P$. Vậy các tự đẳng cấu này tạo thành một nhóm $H$ cấp $m$.

Vì $\phi\tau_T = \phi$, nhóm $H$ cố định $\phi^*\overline{K}(E')$. Theo định lý Artin (@thm:ftgt-artin), trường cố định $F$ của $H$ có $[\overline{K}(E) : F] = m$. Nó chứa $\phi^*\overline{K}(E')$, trường này cũng có chỉ số $m$ theo @lem:isog-field-degree, nên hai trường bằng nhau. Vì $\ker \phi \subseteq \ker \psi$, ta có $\psi\tau_T = \psi$, nên $H$ cũng cố định $\psi^*\overline{K}(E'')$, và $\psi^*\overline{K}(E'') \subseteq \phi^*\overline{K}(E')$.

Vậy có $a, b \in \overline{K}(E')$ với $\phi^*a = \psi^*x$ và $\phi^*b = \psi^*y$, và chúng thỏa mãn phương trình của $E''$ vì $\phi^*$ là đơn ánh. Vậy $\lambda = (a, b)$ là một ánh xạ hữu tỉ với $\lambda\phi = \psi$, và nó là một đẳng giống vì $\psi$ là một đẳng giống. Nếu cũng có $\lambda'\phi = \psi$ thì $(\lambda - \lambda')\phi = 0$, và $\phi$ là toàn ánh, nên $\lambda = \lambda'$.
:::

Vậy hai đẳng giống tách được $\phi_1, \phi_2$ có cùng hạt nhân thỏa mãn $\phi_2 = \lambda\phi_1$ và $\phi_1 = \lambda'\phi_2$, và tính duy nhất làm cho $\lambda'\lambda$ và $\lambda\lambda'$ là ánh xạ đồng nhất. Vậy đường cong $E/G$ của công thức Vélu được xác định bởi $G$ sai khác một đẳng cấu.

## Đối ngẫu

::: definition def:isog-dual (Đẳng giống đối ngẫu)
Cho $\phi : E \to E'$ là một đẳng giống bậc $m$. Một **đẳng giống đối ngẫu** của $\phi$ là một đẳng giống $\hat{\phi} : E' \to E$ với $\hat{\phi}\phi = [m]$. Đối ngẫu của $0$ là $0$.
:::

::: theorem thm:isog-dual (Đẳng giống đối ngẫu)
Cho $\phi : E \to E'$ là một đẳng giống bậc $m$.

1. $\phi$ có đúng một đối ngẫu $\hat{\phi}$, và $\phi\hat{\phi} = [m]$ trên $E'$.
2. $\deg \hat{\phi} = m$ và $\hat{\hat{\phi}} = \phi$.
3. Với một đẳng giống $\psi : E' \to E''$, $\widehat{\psi\phi} = \hat{\phi}\hat{\psi}$.
4. Với $\phi, \psi \in \operatorname{Hom}(E, E')$, $\widehat{\phi + \psi} = \hat{\phi} + \hat{\psi}$.
5. $\widehat{[n]} = [n]$ với mọi số nguyên $n$.
:::

::: proof
*Tính duy nhất.* Nếu $\lambda\phi = \lambda'\phi$ thì $(\lambda - \lambda')\phi = 0$. Vì $\phi$ là toàn ánh theo @thm:isog-kernel-degree, $\lambda = \lambda'$.

*Sự tồn tại khi $\phi$ tách được.* Khi đó $\ker \phi$ có $m$ điểm, nên nó nằm trong $E[m]$, và @lem:isog-factor với $\psi = [m]$ cho $\hat{\phi}$.

*Những gì ta trích dẫn.* Sự tồn tại khi $\phi$ không tách được, và phần 4 trong trường hợp tổng quát, ta lấy từ [@silverman2009, Theorems III.6.1 and III.6.2]. Nói vắn tắt, một đẳng giống không tách được phân tích qua ánh xạ $(x, y) \mapsto (x^p, y^p)$ [@silverman2009, Corollary II.2.12], và quy tắc tổng 4 cần đến nhóm các lớp ước.

*Phần còn lại.* Với 1, $(\phi\hat{\phi})\phi = \phi[m] = [m]\phi$, và $\phi$ là toàn ánh, nên $\phi\hat{\phi} = [m]$. Với 3, $(\hat{\phi}\hat{\psi})(\psi\phi) = \hat{\phi}[\deg \psi]\phi = [\deg \psi \deg \phi]$, và $\deg \psi\phi = \deg \psi \deg \phi$ theo @lem:isog-field-degree. Tính duy nhất cho 3. Với 5, $[\pm1]$ có bậc 1 và bình phương bằng $[1]$, và phần 4 cho phần còn lại bằng quy nạp. Phần 2 suy ra từ @prop:isog-deg-n dưới đây, mà chứng minh của nó chỉ dùng 1, 3, 4 và 5: từ $\hat{\phi}\phi = [m]$ ta có $\deg \hat{\phi} \cdot m = m^2$, nên $\deg \hat{\phi} = m$. Khi đó $\phi\hat{\phi} = [\deg \hat{\phi}]$ nói rằng $\phi$ là đối ngẫu của $\hat{\phi}$.
:::

Với đẳng giống bậc 2 của Chương 4, $\psi\phi = [2]$ theo @prop:mord-two-isogeny, nên $\psi = \hat{\phi}$. @fig:isog-dual cho thấy mô hình này đối với một đẳng giống bậc 3.

::: figure fig:isog-dual {fig=t4-isog-dual width=0.8}
Một đẳng giống $\phi : E \to E'$ bậc 3 và đối ngẫu $\hat{\phi} : E' \to E$ của nó. Ở đây $E$ là $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, $E'$ là $y^2 = x^3 + x + 4$, và $\ker \phi = \{O, (2, 1), (2, 4)\}$. Mỗi ánh xạ trong hai ánh xạ có một hạt nhân cấp 3. Hai vòng lặp là $[3] = \hat{\phi}\phi$ trên $E$ và $[3] = \phi\hat{\phi}$ trên $E'$, mỗi vòng có một hạt nhân cấp 9.
:::

## Phép nhân với n

::: proposition prop:isog-deg-n (Ánh xạ [n])
Cho $n \neq 0$ là một số nguyên.

1. $\deg[n] = n^2$.
2. Nếu $p \nmid n$ thì $\#E[n] = n^2$ và $E[n] \cong \mathbb{Z}/n \times \mathbb{Z}/n$.
3. Nếu $p > 0$ thì $E[p]$ là tầm thường hoặc cyclic cấp $p$.
:::

::: proof
1. Theo phần 5 của @thm:isog-dual, $[n][n] = \widehat{[n]}[n] = [\deg[n]]$, nên $[n^2 - \deg[n]] = 0$. Vì $[k] \neq 0$ với $k \neq 0$, ta có $\deg[n] = n^2$.

2. Với $|n| = 1$ thì không có gì phải chứng minh, nên cho $|n| \geq 2$. Theo @sec:isog-degree, $[n]$ tách được khi $p \nmid n$, nên $\#E[n] = n^2$ theo @thm:isog-kernel-degree. Theo @thm:fab-structure, $E[n] \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ với $d_1 \mid \dots \mid d_t$, và $d_t \mid n$. Cho $\ell$ là một ước nguyên tố của $d_1$. Các phần tử bị $\ell$ triệt tiêu tạo thành một nhóm $(\mathbb{Z}/\ell)^t$ bên trong $E[\ell]$, nhóm này có $\ell^2$ điểm vì $p \nmid \ell$. Vậy $t \leq 2$. Khi đó $n^2 = d_1 \cdots d_t \leq |n|^t$ buộc $t = 2$ và $d_1 = d_2 = |n|$.

3. Ánh xạ $[p]$ không tách được, nên $\#E[p] < p^2$. Mọi phần tử khác không của $E[p]$ có cấp $p$, nên $E[p] \cong (\mathbb{Z}/p)^t$ với $p^t < p^2$, và $t \leq 1$.
:::

Trên $\mathbb{C}$, phần 2 lại là @thm:ctor-torsion, giờ đây với một chứng minh đại số.

## Bậc như một dạng toàn phương

Chương 6 đã thấy rằng bậc là một dạng toàn phương trên các tự đồng cấu trên $\mathbb{F}_q$ (@lem:ecff-quadratic). Điều tương tự đúng trên mọi nhóm các đẳng giống.

::: proposition prop:isog-deg-quadratic (Bậc là một dạng toàn phương)
Cho $E$ và $E'$ là các đường cong eliptic trên $K$. Với $\phi, \psi \in \operatorname{Hom}(E, E')$, đặt $B(\phi, \psi) = \deg(\phi + \psi) - \deg \phi - \deg \psi$. Khi đó $B$ đối xứng và song tuyến tính, $B(\phi, \phi) = 2\deg \phi$, và $\deg \phi > 0$ với $\phi \neq 0$. Đặc biệt, $B(\phi, \psi)^2 \leq 4\deg \phi \deg \psi$.
:::

Chứng minh đi theo @lem:ecff-quadratic, với @thm:isog-dual thay cho các sự kiện được tạm thừa nhận; đó là @exr:isog-deg-quadratic.

## Chặn Hasse với đối ngẫu của Frobenius

Chương 6 đã chứng minh chặn Hasse (@thm:ecff-hasse) từ @prop:ecff-degree. Các phần của mệnh đề đó giờ đây được suy ra: (a) theo @lem:isog-field-degree và @prop:isog-deg-n, (b) theo @thm:isog-kernel-degree và @lem:isog-differential, (c) theo @thm:isog-dual, và (d) theo @prop:isog-deg-n. Vì $\varphi$ không tách được, đối ngẫu của nó tồn tại theo [@silverman2009, Theorem III.6.1] đã trích dẫn. Khi đó @lem:ecff-char-poly cho $\hat{\varphi} = a - \varphi$, trong đó $a$ là vết. Với $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$, với $a = -3$, điều này là $\hat{\varphi} = -3 - \varphi$. Thật vậy, $\varphi^2 + 3\varphi + 5 = 0$ cho $(-3 - \varphi)\varphi = 5$.

Các chứng minh này dựa trên ba sự kiện được trích dẫn. Đó là đối ngẫu của $\varphi$ không tách được, quy tắc tổng của các đối ngẫu, và tính hằng cùng quy tắc tổng của $c_\phi$. Quy tắc tổng của các đối ngẫu cho $\deg[n] = n^2$ và tính song tuyến tính của $B$. Các Mục 9.1 đến 9.3 cũng trích dẫn việc mở rộng các ánh xạ hữu tỉ, @thm:isog-homomorphism và công thức Vélu. Vậy chương này hoàn tất chặn Hasse $|a| \leq 2\sqrt{q}$ dựa trên các sự kiện được trích dẫn, chứ không phải từ các nguyên lý cơ bản.

::: check chk:isog-dual
1. Đối ngẫu của $[i]$ trên $y^2 = x^3 - x$ là gì?
2. Cho $\phi$ có bậc 5. $\hat{\phi}\phi\hat{\phi}$ bằng gì?
3. Trên $\mathbb{F}_7$, $E[7]$ có bao giờ đẳng cấu với $\mathbb{Z}/7 \times \mathbb{Z}/7$ không?
:::
