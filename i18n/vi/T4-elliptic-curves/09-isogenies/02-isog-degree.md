---
title: "Bậc của một đẳng giống"
source: content/T4-elliptic-curves/09-isogenies/02-isog-degree.md
source_hash: "1edc96b2"
translator: agent
reviewed_by: ""
---

Chương 6 đo một tự đồng cấu bằng bậc của tọa độ thứ nhất của nó. Cùng thước đo ấy dùng được cho mọi đẳng giống.

::: definition def:isog-degree (Bậc của một đẳng giống)
Cho $\phi : E \to E'$ là một đẳng giống có dạng @eq:isog-form, và viết $r = u/v$ với $u, v \in \overline{K}[x]$ nguyên tố cùng nhau. **Bậc của một đẳng giống** $\phi$ là $\deg \phi = \max(\deg u, \deg v)$. Đẳng giống được gọi là *tách được* khi $r' \neq 0$, và *không tách được* trong trường hợp ngược lại. Ta đặt $\deg 0 = 0$.
:::

Với các tự đồng cấu trên $\mathbb{F}_q$, đây chính là @def:ecff-degree. Ba ví dụ:

1. Tự đồng cấu Frobenius có $r = x^q$, nên $\deg \varphi = q$, và $r' = 0$. Nó không tách được.
2. Đẳng giống bậc 2 của $y^2 = x^3 - x$ có $r = (x^2 - 1)/x$, có bậc 2, và $r' = 1 + 1/x^2 \neq 0$. Nó tách được.
3. Với $[2]$ trên @eq:isog-curve, tiếp tuyến tại $P$ có hệ số góc $f'(x)/(2y)$, và tổng ba nghiệm của phương trình bậc ba mà nó cắt ra là $\lambda^2 - a_2$. Vậy
$$ x(2P) = \frac{f'(x)^2 - 4(2x + a_2)f(x)}{4f(x)} . $$ {#eq:isog-duplication}
Tử số có hạng tử cao nhất $9x^4 - 8x^4 = x^4$, và tại một nghiệm $e$ của $f$ nó bằng $f'(e)^2 \neq 0$, nên tử số và mẫu số nguyên tố cùng nhau. Do đó $\deg[2] = 4$. Với dạng rút gọn, tử số là $x^4 - 2ax^2 - 8bx + a^2$, như trong Chương 6.

## Bậc như một bậc mở rộng trường

Một đẳng giống $\phi$ có dạng @eq:isog-form cho một ánh xạ $\phi^* : \overline{K}(E') \to \overline{K}(E)$ thay $x$ bởi $r$ và $y$ bởi $ys$. Nó tôn trọng $y^2 = g(x)$, vì $(ys)^2 = g(r)$, nên nó là một đồng cấu trường đơn ánh có ảnh $\overline{K}(r, ys)$.

::: lemma lem:isog-field-degree (Bậc là một bậc mở rộng trường)
Cho $\phi : E \to E'$ và $\psi : E' \to E''$ là các đẳng giống. Khi đó
$$ [\overline{K}(E) : \phi^*\overline{K}(E')] = \deg \phi . $$
Hợp thành $\psi\phi$ là một đẳng giống, và $\deg(\psi\phi) = \deg \psi \cdot \deg \phi$.
:::

::: proof
Theo @lem:aclo-rational-degree, $[\overline{K}(x) : \overline{K}(r)] = \deg \phi$, nên $[\overline{K}(E) : \overline{K}(r)] = 2\deg \phi$. Tiếp theo, $ys$ không nằm trong $\overline{K}(x)$, vì $s \neq 0$, nên nó không nằm trong $\overline{K}(r)$. Bình phương của nó, $g(r)$, nằm trong $\overline{K}(r)$. Vậy $[\overline{K}(r, ys) : \overline{K}(r)] = 2$, và công thức tháp cho $[\overline{K}(E) : \overline{K}(r, ys)] = \deg \phi$.

Hợp thành là một ánh xạ hữu tỉ gửi $O$ tới $O''$, với tọa độ thứ nhất $r_\psi(r_\phi)$. Một hàm hữu tỉ $r_\phi$ không phải hằng thì siêu việt trên $\overline{K}$. Vậy $u_\psi(r_\phi) - c\,v_\psi(r_\phi) \neq 0$ với mọi $c \in \overline{K}$, và $r_\psi(r_\phi)$ không phải hằng. Do đó $\psi\phi$ là một đẳng giống, với $(\psi\phi)^* = \phi^*\psi^*$. Trong tháp $\overline{K}(E) \supseteq \phi^*\overline{K}(E') \supseteq \phi^*\psi^*\overline{K}(E'')$, bước trên có bậc $\deg \phi$. Bước dưới là ảnh qua $\phi^*$ của $\overline{K}(E') \supseteq \psi^*\overline{K}(E'')$, nên nó có bậc $\deg \psi$.
:::

## Tính tách được

::: lemma lem:isog-inseparable (Các đẳng giống không tách được)
Cho $\phi$ là một đẳng giống với $r = u/v$ như trong @def:isog-degree. Nếu $r' = 0$ thì $p > 0$, $u' = v' = 0$, và $p$ chia hết $\deg \phi$.
:::

::: proof
Từ $r' = (u'v - uv')/v^2 = 0$ ta có $u'v = uv'$. Vậy $u$ chia hết $u'v$, và vì $\gcd(u, v) = 1$ nên nó chia hết $u'$. Do $\deg u' < \deg u$, điều này buộc $u' = 0$. Tương tự, $v' = 0$. Nếu $p = 0$ thì $u$ và $v$ là hằng và $r$ là hằng, điều này không thể xảy ra. Vậy $p > 0$, và @prop:sepn-inseparable-form cho $u = u_1(x^p)$ và $v = v_1(x^p)$, với $\deg \phi = p\max(\deg u_1, \deg v_1)$.
:::

Trong đặc số 0, mọi đẳng giống đều tách được. Định lý tiếp theo nói rằng một đẳng giống tách được có bậc $d$ là ánh xạ $d$ đối 1.

::: theorem thm:isog-kernel-degree (Hạt nhân và bậc)
Cho $\phi : E \to E'$ là một đẳng giống.

1. $\phi$ ánh xạ $E(\overline{K})$ lên $E'(\overline{K})$, và mọi thớ $\phi^{-1}(Q)$ là một lớp kề của $\ker \phi$.
2. $\#\ker \phi \leq \deg \phi$, với dấu bằng xảy ra đúng khi $\phi$ tách được.
:::

::: proof
Ta tạm thừa nhận rằng $x(\phi(P)) = r(x(P))$ khi $P \neq O$ và $v(x(P)) \neq 0$, và $\phi(P) = O'$ khi $v(x(P)) = 0$ [@silverman2009, Section II.2].

Đặt $d = \deg \phi$. Gọi $A$ là tập các $a \in \overline{K}$ với $g(a) = 0$ hoặc $\deg(u - av) < d$. Thêm vào $A$ mỗi giá trị $r(x_0)$, trong đó $x_0$ là một nghiệm của $f$, một cực điểm của $s$ hoặc, khi $u'v - uv' \neq 0$, một nghiệm của $u'v - uv'$. Tập này hữu hạn: điều kiện về $\deg(u - av)$ loại đi nhiều nhất là tỉ số của các hệ số cao nhất của $u$ và $v$. Lấy $Q = (a, b) \in E'(\overline{K})$ với $a \notin A$, nên $b \neq 0$.

Gọi $x_1, \dots, x_k$ là các nghiệm phân biệt của $u - av$. Có ít nhất một nghiệm, vì $\deg(u - av) = d \geq 1$, và $v(x_i) \neq 0$, vì $u$ và $v$ nguyên tố cùng nhau. Một điểm $P$ với $\phi(P) = Q$ thì khác $O$ và có $v(x(P)) \neq 0$, nên $r(x(P)) = a$ và $x(P) = x_i$ với một $i$ nào đó. Ngược lại, đặt $y_i^2 = f(x_i)$, nên $y_i \neq 0$. Khi đó $\phi(x_i, \pm y_i) = (a, \pm y_is(x_i))$, và $(y_is(x_i))^2 = g(a) = b^2 \neq 0$ theo @eq:isog-form. Vậy đúng một trong hai điểm được ánh xạ tới $Q$, và $\#\phi^{-1}(Q) = k$.

Ảnh của $\phi$ là một nhóm con chứa mọi điểm có $a \notin A$. Một $Q$ bị thiếu sẽ cho một lớp kề vô hạn $Q + \phi(E(\overline{K}))$ nằm ngoài ảnh, trái với tính hữu hạn của $A$. Vậy $\phi$ là toàn ánh. Nếu $\phi(P_0) = Q$ thì $\phi(P) = Q$ đúng khi $P - P_0 \in \ker \phi$, nên thớ là $P_0 + \ker \phi$. Đặc biệt, $\#\ker \phi = k$.

Nếu $\phi$ tách được, một nghiệm bội $x_0$ của $u - av$ sẽ thỏa mãn $u(x_0) = av(x_0)$ và $u'(x_0) = av'(x_0)$. Khi đó $(u'v - uv')(x_0) = 0$, nên $a = r(x_0) \in A$, điều mà ta đã loại trừ. Vậy $k = d$. Nếu $\phi$ không tách được thì $u' = v' = 0$ theo @lem:isog-inseparable, nên $(u - av)' = 0$ và mọi nghiệm của $u - av$ đều là nghiệm bội. Khi đó $k \leq d/2 < d$.
:::

Vậy hạt nhân của một đẳng giống là hữu hạn. Tự đồng cấu Frobenius có bậc $q$ và hạt nhân tầm thường, nên nó là một song ánh trên $E(\overline{\mathbb{F}}_q)$. Hạt nhân của $[2]$ gồm $O$ và ba điểm $(e, 0)$, và $\deg[2] = 4$, nên $[2]$ tách được.

## Hằng số của một đẳng giống

Với một đẳng giống có dạng @eq:isog-form, đặt $c_\phi = r'/s \in \overline{K}(x)$. Với đẳng giống bậc 2 của $y^2 = x^3 - x$ ta được $c_\phi = 1$, với $[-1]$ ta được $-1$, và với $[i]$ ta được $-1/i = i$.

::: lemma lem:isog-differential (Hằng số của một đẳng giống)
Cho $\phi, \psi : E \to E'$ và $\chi : E' \to E''$ là các đẳng giống.

1. $c_\phi$ là một hằng số trong $\overline{K}$, và $\phi$ tách được đúng khi $c_\phi \neq 0$.
2. $c_{\chi\phi} = c_\chi c_\phi$.
3. Nếu $\phi + \psi \neq 0$ thì $c_{\phi + \psi} = c_\phi + c_\psi$.
:::

::: proof
Khẳng định thứ hai trong 1 đúng vì $s \neq 0$. Với 2, hợp thành có tọa độ thứ nhất $r_\chi(r_\phi)$ và tọa độ thứ hai $ys_\phi\,s_\chi(r_\phi)$, nên quy tắc dây chuyền cho
$$ c_{\chi\phi} = \frac{r_\chi'(r_\phi)\,r_\phi'}{s_\phi\,s_\chi(r_\phi)} = c_\chi(r_\phi)\,c_\phi . $$
Một khi đã biết $c_\chi$ là hằng, biểu thức này bằng $c_\chi c_\phi$. Tính hằng trong 1 và quy tắc tổng 3 thì ta tạm thừa nhận. Trong [@silverman2009, Section III.5], $c_\phi$ là thừa số mà $\phi$ nhân vào vi phân bất biến $dx/(2y)$. Nó là hằng vì các vi phân chỉnh hình tạo thành một không gian có số chiều 1, như được ghi chú ở đó trước Proposition III.5.1. Theorem III.5.2 ở đó chứng minh quy tắc tổng.
:::

Vì $c_{[1]} = 1$ và $[n] \neq 0$ với $n \neq 0$, quy tắc tổng cho $c_{[n]} = n$ bằng quy nạp, và $c_{[-n]} = c_{[-1]}c_{[n]} = -n$. Vậy $[n]$ tách được đúng khi $p \nmid n$. Trên $\mathbb{F}_q$, tự đồng cấu Frobenius có $c_\varphi = 0$. Cho $r$ và $s$ là các số nguyên với $p \nmid r$. Nếu $s = 0$ thì $r + s\varphi = [r]$ tách được. Nếu $s \neq 0$ và $r + s\varphi = 0$ thì $s\varphi = [-r]$, nhưng $c_{s\varphi} = c_{[s]}c_\varphi = 0$ và $c_{[-r]} = -r \neq 0$. Vậy $r + s\varphi \neq 0$, và quy tắc tổng cho $c_{r + s\varphi} = r \neq 0$. Do đó $r + s\varphi$ tách được. Điều này cùng với @thm:isog-kernel-degree chứng minh phần (b) của @prop:ecff-degree.

::: check chk:isog-degree
1. Hãy tìm bậc của $[-1]$ và của $[i]$, và cho biết mỗi đẳng giống có tách được không.
2. Trên $\mathbb{F}_3$, $[3]$ có tách được không? Biết $\deg[3] = 9$, @thm:isog-kernel-degree cho ta biết gì về $\#E[3]$?
3. Cho $\phi$ có bậc 3 và $\psi$ có bậc 5. Nếu cả hai đều tách được thì $\#\ker(\psi\phi)$ bằng bao nhiêu?
:::
