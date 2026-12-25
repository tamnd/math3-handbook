---
title: "Các vi phân của một đại số"
source: content/G13-schemes/10-smooth-morphisms/02-smo-kaehler.md
source_hash: "79445ee9"
translator: agent
reviewed_by: ""
---

## Các phép suy dẫn và phép suy dẫn phổ dụng

Cho $A \to B$ là một đồng cấu vành và $M$ là một $B$-môđun. Một *$A$-phép suy dẫn* $D : B \to M$ là một ánh xạ cộng tính với $D(bb') = b\,D(b') + b'D(b)$ với mọi $b, b' \in B$, và $D(a) = 0$ với các ảnh $a$ của các phần tử của $A$. Quy tắc tích cho thấy $D$ là $A$-tuyến tính. Các $A$-phép suy dẫn tạo thành một $B$-môđun $\operatorname{Der}_A(B, M)$. Ta muốn có một phép suy dẫn mà mọi phép suy dẫn khác đều đến từ nó.

::: definition def:smo-kaehler (Vi phân)
Cho $A \to B$ là một đồng cấu vành. **Môđun các vi phân Kähler** $\Omega_{B/A}$ là $B$-môđun có một phần tử sinh $db$ với mỗi $b \in B$, và có các quan hệ
$$ d(b + b') = db + db', \qquad d(bb') = b\,db' + b'\,db, \qquad da = 0 $$ {#eq:smo-relations}
với $b, b' \in B$ và mọi ảnh $a$ của các phần tử của $A$. Ánh xạ $d : B \to \Omega_{B/A}$ là một $A$-phép suy dẫn.
:::

::: lean def:smo-kaehler
:::

Một ánh xạ tuyến tính trên $\Omega_{B/A}$ là một cách chọn các giá trị cho các $db$ thỏa mãn các quan hệ. Vậy với mỗi $B$-môđun $M$, ta có một song ánh
$$ \operatorname{Hom}_B(\Omega_{B/A}, M) \to \operatorname{Der}_A(B, M), \qquad h \mapsto h \circ d . $$ {#eq:smo-universal}
Mỗi phép suy dẫn phân tích qua $d$ theo đúng một cách (@fig:smo-kaehler). G7 có một định nghĩa khác cho một đường cong với trường hàm $K$: một vi phân là một dạng tuyến tính trên các phép suy dẫn của $K$ (G7, @def:cdiv-differential). Theo @eq:smo-universal với $M = K$, các phép suy dẫn là không gian đối ngẫu của $\Omega_{K/k}$. Không gian này có số chiều hữu hạn, nên nó là song đối ngẫu của chính nó. Do đó hai khái niệm khớp với nhau, và $df$ là như nhau.

::: figure fig:smo-kaehler {fig=g13-smo-kaehler width=0.75}
Một phép suy dẫn $D$ từ $B$ đến một môđun $M$ đi qua phép suy dẫn phổ dụng $d$. Ánh xạ tuyến tính $h$ gửi $db$ đến $D(b)$, và nó là ánh xạ duy nhất làm điều này.
:::

::: proposition prop:smo-jacobian (Vi phân từ các phương trình) {lean="none: thư viện này chưa phát biểu tiêu chuẩn Jacobi cho thương theo các hệ thức"}
Cho $P = A[x_i : i \in I]$ là một vành đa thức với một tập biến bất kỳ, và cho $B = P/(f_j : j \in J)$. Khi đó $\Omega_{P/A}$ là tự do với cơ sở $(dx_i)_{i \in I}$. Môđun $\Omega_{B/A}$ trên $B$ được sinh bởi các $dx_i$ với các quan hệ
$$ \sum_i \frac{\partial f_j}{\partial x_i}\,dx_i = 0 \qquad (j \in J) . $$ {#eq:smo-jacobian}
Vậy với hữu hạn biến và hữu hạn phương trình, $\Omega_{B/A}$ là đối hạt nhân của *ma trận Jacobi* $(\partial f_j/\partial x_i)$, có một cột cho mỗi phương trình.
:::

::: proof
Gọi $N$ là $B$-môđun có các phần tử sinh $e_i$ và các quan hệ $\sum_i (\partial f_j/\partial x_i)e_i = 0$. Ánh xạ $D : P \to N$, $f \mapsto \sum_i (\partial f/\partial x_i)e_i$, là một $A$-phép suy dẫn. Nó thỏa mãn $D(gf_j) = g\,D(f_j) + f_jD(g) = 0$, vì $f_j = 0$ trong $B$ và $D(f_j) = 0$ theo các quan hệ của $N$. Vậy nó cho một $A$-phép suy dẫn $D : B \to N$ với $D(x_i) = e_i$. Theo @eq:smo-universal, có một ánh xạ tuyến tính $h : \Omega_{B/A} \to N$ với $h(dx_i) = e_i$.

Theo chiều ngược lại, ta gửi $e_i$ đến $dx_i$. Cách làm này tôn trọng các quan hệ, vì các quy tắc @eq:smo-relations cho $\sum_i (\partial f_j/\partial x_i)dx_i = d(f_j(x)) = 0$ trong $\Omega_{B/A}$. Hai ánh xạ là nghịch đảo của nhau, vì các $dx_i$ sinh ra $\Omega_{B/A}$. Với $J = \varnothing$, ta được khẳng định về $P$.
:::

Mỗi $A$-đại số có một cách trình bày như vậy, nên mệnh đề tính được mọi môđun các vi phân.

::: example ex:smo-node-cusp (Điểm nút và điểm lùi)
Cho $k$ là một trường. Với đường cong có điểm nút $B = k[x, y]/(xy)$, môđun $\Omega_{B/k}$ có các phần tử sinh $dx$, $dy$ và quan hệ $y\,dx + x\,dy = 0$. Với đường cong có điểm lùi $B = k[x, y]/(y^2 - x^3)$, quan hệ là $2y\,dy = 3x^2dx$. Trong cả hai trường hợp, ma trận bằng $0$ tại gốc tọa độ. Vậy thớ thặng dư của $\Omega_{B/k}$ tại đó có số chiều $2$, theo @eq:qcoh-rank-matrix.

Tại mỗi điểm khác của đường cong có điểm nút, $x$ hoặc $y$ khác $0$, và số chiều là $1$. Tại một điểm khác của đường cong có điểm lùi, cả $x$ và $y$ đều khác $0$. Trong mỗi đặc số, $2$ hoặc $3$ là một phần tử khả nghịch, nên số chiều lại là $1$ (@fig:smo-cusp).
:::

::: figure fig:smo-cusp {fig=g13-smo-cusp width=0.75}
Số chiều của thớ thặng dư của các vi phân tại các điểm của đường cong có điểm lùi $y^2 = x^3$. Nó là $1$ tại các điểm trơn và là $2$ tại gốc tọa độ. Hình bên phải vẽ nó theo tham số $t$ của điểm $(t^2, t^3)$.
:::

::: example ex:smo-gaussian (Các số nguyên Gauss)
Với $\mathbb{Z}[i] = \mathbb{Z}[x]/(x^2 + 1)$ trên $\mathbb{Z}$, ta có một phần tử sinh $di$ và quan hệ $2i\,di = 0$. Vì $i$ là một phần tử khả nghịch nên $\Omega_{\mathbb{Z}[i]/\mathbb{Z}} \cong \mathbb{Z}[i]/(2)$. Môđun này có bốn phần tử, và giá của nó là điểm $(1 + i)$ trên $2$. Đây là số nguyên tố mà tại đó $x^2 + 1$ có một nghiệm kép.
:::

## Iđêan của đường chéo

Có một phép dựng thứ hai, và phép dựng này sẽ dùng được trên các lược đồ. Hai bản sao của $B$ cho các hàm $b \otimes 1$ và $1 \otimes b$ trên $\operatorname{Spec} B \times_{\operatorname{Spec} A}\operatorname{Spec} B$. Hiệu của chúng là sự thay đổi của $b$ từ điểm thứ nhất đến điểm thứ hai. Vi phân $db$ là sự thay đổi này, sai khác các số hạng cấp hai.

::: proposition prop:smo-diagonal (Vi phân từ đường chéo)
Gọi $I$ là hạt nhân của phép nhân $B \otimes_A B \to B$. Khi đó $I/I^2$ là một $B$-môđun, và
$$ \Omega_{B/A} \to I/I^2, \qquad db \mapsto 1 \otimes b - b \otimes 1 $$ {#eq:smo-diagonal}
là một đẳng cấu.
:::

::: proof
Đặt $\delta(b) = 1 \otimes b - b \otimes 1 \in I$. Môđun $I/I^2$ là một môđun trên $(B \otimes_A B)/I = B$. Vậy $b \otimes 1$ và $1 \otimes b$ tác động lên nó theo cùng một cách, đó là phép nhân với $b$. Công thức
$$ \delta(bb') = (1 \otimes b)\,\delta(b') + (b' \otimes 1)\,\delta(b) $$
cho thấy $\delta : B \to I/I^2$ là một $A$-phép suy dẫn. Nó cho ánh xạ tuyến tính @eq:smo-diagonal. Nếu $\sum b_i \otimes c_i \in I$ thì $\sum b_ic_i = 0$, nên phần tử này là $\sum (b_i \otimes 1)\,\delta(c_i)$. Do đó ánh xạ là toàn ánh.

Để có nghịch đảo, đặt $\Omega = \Omega_{B/A}$, và cho $B \oplus \Omega$ là vành với tích $(b, \omega)(b', \omega') = (bb', b\omega' + b'\omega)$. Ánh xạ $b \otimes c \mapsto (bc, b\,dc)$ là một đồng cấu vành $B \otimes_A B \to B \oplus \Omega$. Nó gửi $I$ vào $0 \oplus \Omega$, nên nó gửi $I^2$ đến $0$. Ta được một ánh xạ tuyến tính $I/I^2 \to \Omega$ với $\delta(b) \mapsto db$. Ánh xạ này là nghịch đảo của @eq:smo-diagonal, vì các $\delta(b)$ sinh ra $I/I^2$ và các $db$ sinh ra $\Omega$.
:::

::: lean prop:smo-diagonal
:::

Vành trong chứng minh này có ích trong trường hợp tổng quát. Với một đồng cấu $B \to C$ và một $C$-môđun $M$, gọi $C \oplus M$ là vành với $(c, m)(c', m') = (cc', cm' + c'm)$. Với $M = C$, đó là $C[\varepsilon]$. Một ánh xạ $b \mapsto (b, D(b))$ từ $B$ đến $C \oplus M$ là một đồng cấu của các $A$-đại số khi và chỉ khi $D$ là một $A$-phép suy dẫn. Vậy một phép suy dẫn là một vectơ tiếp xúc, với các giá trị trong một môđun.

::: check chk:smo-kaehler
1. Tính $\Omega_{B/A}$ với $B = A/I$ và với $B = A[x]/(x^2 - x)$.
2. Trong $\Omega_{B/k}$ của đường cong có điểm nút, tìm một phần tử $\omega \neq 0$ với $x\omega = 0$ và $y\omega = 0$.
3. Cho $k$ có đặc số $p$. Chứng tỏ rằng $d(b^p) = 0$ với mọi $b$ trong một $k$-đại số $B$.
4. Viết $\delta(b)$ với $b = x^2$ trong $k[x] \otimes_k k[x] = k[x, y]$, và rút gọn nó modulo $(y - x)^2$.
:::
