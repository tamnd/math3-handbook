---
title: "Một đại số kết hợp đứng sau L"
source: content/A9-lie-algebras/10-enveloping-pbw/01-pbw-opening.md
source_hash: "59bd469b"
translator: agent
reviewed_by: ""
---

## Một quy tắc cho mọi môđun

Một môđun $V$ trên một đại số Lie $L$ cho một ánh xạ tuyến tính $\rho \colon L \to \operatorname{End}(V)$ tuân theo một quy tắc:
$$ \rho([x, y]) = \rho(x)\rho(y) - \rho(y)\rho(x) \qquad (x, y \in L) . $$ {#eq:pbw-rule}
Vế trái dùng móc của $L$. Vế phải dùng tích của $\operatorname{End}(V)$, và tích này không tồn tại trong $L$.

Trong Chương 2 ta luôn tính với các tích như vậy. Quy tắc $ef = fe + h$ đúng trên mọi môđun của $\mathfrak{sl}_2$. Quy tắc $[e, f^k] = kf^{k-1}(h - k + 1)$ cũng vậy (@lem:sltw-commutation), và $c = ef + fe + \tfrac12 h^2$ giao hoán với $e$, $h$ và $f$ trên mọi môđun (@prop:sltw-c-central). Không chứng minh nào xét đến môđun cụ thể. Chúng chỉ dùng các móc và luật kết hợp. Vậy chúng là các phép tính trong một đại số duy nhất, trong đó $e$, $h$ và $f$ là các ký hiệu và các quy tắc chỉ là những quy tắc mà các móc bắt buộc.

## Đại số có quy tắc đó

Ta hãy dựng đại số này. Ta bắt đầu với đại số tensor $T(L)$ (@def:talg-tensor-algebra). Trong đó ta nhân tự do được các phần tử của $L$, và không có quy tắc nào giữa chúng. Theo @thm:talg-universal ánh xạ tuyến tính $\rho$ mở rộng thành một đồng cấu đại số $T(L) \to \operatorname{End}(V)$. Theo @eq:pbw-rule đồng cấu này đưa mỗi phần tử
$$ x \otimes y - y \otimes x - [x, y] \qquad (x, y \in L) $$ {#eq:pbw-relators}
đến $0$. Vậy nó đưa toàn bộ iđêan $J$ sinh bởi các phần tử ấy đến $0$. Thương $U(L) = T(L)/J$ tác động lên $V$, với mọi môđun $V$.

Nếu mọi móc bằng $0$, thì các phần tử trong @eq:pbw-relators là $x \otimes y - y \otimes x$. Khi đó thương là đại số đối xứng $S(L)$ (@def:talg-symmetric-algebra). Với một cơ sở $x_1, \dots, x_n$ của $L$, nó là đại số đa thức $n$ biến. Trong trường hợp tổng quát, $U(L)$ là một phiên bản biến dạng của các đa thức: đổi chỗ hai chữ cái thì phải trả thêm một móc.

::: example ex:pbw-affine (Đại số với $[x, y] = y$)
Cho $L$ có cơ sở $x, y$ với $[x, y] = y$. Trong $U(L)$ ta có $xy = yx + y = y(x + 1)$. Vậy $x$ đi qua $y$ và trở thành $x + 1$:
$$ x\, y^b = y^b (x + b), \qquad g(x)\, y^b = y^b g(x + b) $$ {#eq:pbw-affine}
với mọi đa thức $g$. Chẳng hạn $x^2y = y(x + 1)^2 = yx^2 + 2yx + y$. Theo @eq:pbw-affine mọi tích của các chữ cái $x$ và $y$ là một tổ hợp của các đơn thức $y^b x^a$.
:::

## Nó lớn đến đâu?

Ví dụ trên để ngỏ một câu hỏi. Các đơn thức $y^bx^a$ có độc lập tuyến tính trong $U(L)$ không? Iđêan $J$ lớn: nó chứa $u(x \otimes y - y \otimes x - [x, y])v$ với mọi $u, v \in T(L)$. Các phần tử của nó có thể kết hợp lại thành một hệ thức bậc thấp mà không ai ngờ tới. Một hệ thức bậc $1$ sẽ là trường hợp xấu nhất, vì khi đó một $x \neq 0$ nào đó của $L$ sẽ bằng $0$ trong $U(L)$, và nó sẽ tác động bằng $0$ lên mọi môđun.

Điều này thực sự xảy ra khi móc không phải là một móc Lie.

::: example ex:pbw-no-jacobi (Cần có đồng nhất thức Jacobi)
Cho $M$ có cơ sở $x, y, z$, với một móc song tuyến tính thay phiên cho bởi $[x, y] = x$, $[y, z] = 0$ và $[z, x] = y$. Tổng Jacobi là
$$ [x, [y, z]] + [y, [z, x]] + [z, [x, y]] = 0 + [y, y] + [z, x] = y , $$
nên $M$ không phải là một đại số Lie. Cho $A$ là thương của $T(M)$ theo các phần tử @eq:pbw-relators. Trong một đại số kết hợp, hoán tử thỏa mãn đồng nhất thức Jacobi. Vậy ảnh của $y$ trong $A$ là $0$. Khi đó ảnh của $x = [x, y]$ cũng là $0$. Không gian ba chiều $M$ co lại thành đường thẳng của $z$, và $A = k[z]$.
:::

Vậy độ lớn của thương phụ thuộc vào đồng nhất thức Jacobi. Phần còn lại của chương đặt hai câu hỏi. $L$ có nằm trong $U(L)$ không? Một cơ sở của $U(L)$ là gì? Mục 10.4 trả lời cả hai: với một đại số Lie, không bao giờ xuất hiện một hệ thức bất ngờ.

::: check chk:pbw-opening
1. Cho $L$ như trong @ex:pbw-affine. Viết $xyx$ và $x^2y^2$ thành các tổ hợp của các đơn thức $y^bx^a$.
2. $U(L)$ là đại số nào khi $L = k$ là đại số Lie có số chiều $1$?
3. Trong @ex:pbw-no-jacobi, tìm một ánh xạ tuyến tính khác không $\rho \colon M \to k$ tuân theo @eq:pbw-rule.
:::
