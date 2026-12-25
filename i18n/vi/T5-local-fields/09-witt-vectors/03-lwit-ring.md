---
title: "Vành W(A)"
source: content/T5-local-fields/09-witt-vectors/03-lwit-ring.md
source_hash: "da9b6f7c"
translator: agent
reviewed_by: ""
---

Bây giờ $A$ là một vành bất kỳ. Ta không đặt điều kiện nào về $p$ trong $A$.

::: definition def:lwit-witt-vector (Vectơ Witt)
Một **vectơ Witt** trên $A$ là một dãy $x = (x_0, x_1, x_2, \ldots)$ các phần tử của $A$, gọi là các *thành phần* của nó. Tập mọi vectơ Witt trên $A$ được ký hiệu là $W(A)$. Với $x, y \in W(A)$, ta định nghĩa
$$ x + y = (S_n(x, y))_{n \geq 0} , \qquad xy = (P_n(x, y))_{n \geq 0} , \qquad -x = (I_n(x))_{n \geq 0} , $$ {#eq:lwit-operations}
trong đó $S_n(x, y)$ là giá trị của $S_n$ khi $X_i = x_i$ và $Y_i = y_i$, và tương tự với $P_n$ và $I_n$. Ta đặt $0 = (0, 0, 0, \ldots)$ và $1 = (1, 0, 0, \ldots)$.

Phần tử $w_n(x) = w_n(x_0, \dots, x_n) \in A$ là **thành phần ma** (ghost component) thứ $n$ của $x$. Ánh xạ $w: W(A) \to A^{\mathbb{N}}$ với $w(x) = (w_0(x), w_1(x), \ldots)$ là *ánh xạ ma* (ghost map).
:::

::: lean def:lwit-witt-vector
:::

Các đa thức trên được chọn sao cho
$$ w_n(x + y) = w_n(x) + w_n(y) , \qquad w_n(xy) = w_n(x)w_n(y) , \qquad w_n(-x) = -w_n(x) $$ {#eq:lwit-ghost-rules}
với mọi $x, y \in W(A)$ và mọi $n$. Ta cũng có $w_n(0) = 0$ và $w_n(1) = 1$. Trong $A^{\mathbb{N}}$, ta cộng và nhân riêng theo từng vị trí. Do đó có hai cách tính tổng, và @fig:lwit-ghost cho thấy cả hai cách khi $A = \mathbb{Z}$.

::: figure fig:lwit-ghost {fig=t5-lwit-ghost width=0.95}
Hai cách cộng trong $W(\mathbb{Z})$ khi $p = 2$. Bên trái: ba thành phần đầu tiên của $x = (1, 1, 0)$, của $y = (1, 0, 1)$ và của $x + y = (2, 0, -2)$. Bên phải: các thành phần ma $(1, 3, 3)$, $(1, 1, 5)$ và $(2, 4, 8)$. Các mũi tên là ánh xạ ma. Ở bên phải, tổng được tính riêng theo từng vị trí, còn ở bên trái, tổng được tính bằng $S_0, S_1, S_2$.
:::

Một đồng cấu vành $h: A \to B$ cho một ánh xạ $W(h): W(A) \to W(B)$, $(x_0, x_1, \ldots) \mapsto (h(x_0), h(x_1), \ldots)$. Ánh xạ này bảo toàn tổng, tích và phần tử đối, vì các đa thức $S_n$, $P_n$, $I_n$ có hệ số nguyên. Đây chính là chỗ ta cần @thm:lwit-integral.

::: theorem thm:lwit-ring (Các vectơ Witt lập thành một vành)
1. Với mỗi vành $A$, tập $W(A)$ cùng các phép toán @eq:lwit-operations là một vành giao hoán với phần tử không là $0$ và phần tử đơn vị là $1$. Các ánh xạ $w_n: W(A) \to A$ là các đồng cấu vành.
2. Với mỗi đồng cấu vành $h: A \to B$, ánh xạ $W(h)$ là một đồng cấu vành. Ta có $W(\operatorname{id}) = \operatorname{id}$ và $W(h \circ g) = W(h) \circ W(g)$.
3. Nếu $p$ không phải là ước của không trong $A$ thì ánh xạ ma $w: W(A) \to A^{\mathbb{N}}$ là đơn ánh.
:::

::: proof
Kế hoạch: trước hết ta chứng minh các luật của vành trong trường hợp ánh xạ ma là đơn ánh, rồi dùng $W(h)$ để chuyển chúng sang mọi vành.

*Phần 3.* Cho $w(x) = w(y)$, và giả sử $x_i = y_i$ với $i < n$. Khi đó $w_n(x) = w_n(y)$ kéo theo $p^nx_n = p^ny_n$, nên $x_n = y_n$. Bằng quy nạp, $x = y$.

*Phần 1 khi $p$ không phải là ước của không trong $A$.* Theo @eq:lwit-ghost-rules, đơn ánh $w$ bảo toàn ba phép toán, $0$ và $1$. Các luật của vành đúng trong $A^{\mathbb{N}}$. Chẳng hạn, $w((x + y)z) = w(xz + yz)$, và do đó $(x + y)z = xz + yz$. Các luật khác được suy ra tương tự.

*Phần 1 trong trường hợp tổng quát.* Mỗi luật của vành chứa nhiều nhất ba phần tử $x, y, z \in W(A)$. Đặt $R = \mathbb{Z}[X_i, Y_i, Z_i : i \geq 0]$, và gọi $h: R \to A$ là đồng cấu với $h(X_i) = x_i$, $h(Y_i) = y_i$, $h(Z_i) = z_i$. Khi đó $W(h)$ biến các vectơ $(X_i)$, $(Y_i)$, $(Z_i)$ của $W(R)$ thành $x, y, z$. Luật này đúng trong $W(R)$, vì $p$ không phải là ước của không trong $R$. Ánh xạ $W(h)$ bảo toàn các phép toán, nên luật này đúng với $x, y, z$. Theo @eq:lwit-ghost-rules, các ánh xạ $w_n$ là đồng cấu.

*Phần 2.* Trước định lý, ta đã thấy rằng $W(h)$ bảo toàn các phép toán. Hai quy tắc còn lại suy ra từ định nghĩa của $W(h)$.
:::

::: lean thm:lwit-ring
:::

Phần 2 nói rằng $W$ là một *hàm tử*: một quy tắc cho ứng mỗi vành với một vành, mỗi đồng cấu với một đồng cấu, và bảo toàn phép hợp thành. Đây không chỉ là một nhận xét hình thức. Đó là công cụ của chứng minh, và ta dùng lại nó trong cả ba mục tiếp theo. Xét một đồng nhất thức giữa các vectơ Witt có các thành phần cho bởi các đa thức phổ dụng. Nếu nó đúng với các vành đa thức trên $\mathbb{Z}$ thì nó đúng với mọi vành. Trong các vành đa thức này, ta có thể tính bằng các thành phần ma.

::: remark rem:lwit-one-structure (Không có lựa chọn nào khác)
Giả sử mỗi tập $W(A)$ có thêm một cấu trúc vành thứ hai sao cho mọi $w_n$ và mọi $W(h)$ đều là đồng cấu. Với $R$ như trong chứng minh, $w$ là đơn ánh, nên hai cấu trúc trùng nhau trên $W(R)$. Dùng $W(h)$, ta suy ra rằng chúng trùng nhau trên mỗi $W(A)$. Vậy các thành phần ma xác định duy nhất các phép toán @eq:lwit-operations.
:::

::: pitfall pit:lwit-ghost (Các thành phần ma cho biết rất ít trong đặc số p)
Nếu $pA = 0$ thì $w_n(x) = x_0^{p^n}$. Mọi thành phần ma chỉ phụ thuộc vào $x_0$, và ánh xạ ma không hề là đơn ánh. Do đó ta không thể kiểm tra một đẳng thức trong $W(\mathbb{F}_p)$ bằng các thành phần ma. Trước hết ta phải nâng nó lên một vành trong đó $p$ không phải là ước của không, như trong chứng minh trên.
:::

## Các vectơ có độ dài hữu hạn

Các thành phần có chỉ số nhỏ hơn $n$ của $x + y$ và của $xy$ chỉ phụ thuộc vào các thành phần có chỉ số nhỏ hơn $n$ của $x$ và $y$. Do đó ta có thể cắt mọi vectơ tại cùng một chỗ.

::: definition def:lwit-truncated (Vectơ Witt cắt cụt)
Một **vectơ Witt cắt cụt** có độ dài $n \geq 1$ trên $A$ là một phần tử $(x_0, \dots, x_{n - 1})$ của $A^n$. Với các phép toán cho bởi $S_i, P_i, I_i$ với $i < n$, các vectơ này lập thành vành $W_n(A)$.
:::

::: lean def:lwit-truncated
:::

Ánh xạ $W(A) \to W_n(A)$ bỏ đi các thành phần $x_n, x_{n + 1}, \ldots$ là một đồng cấu vành toàn ánh, và điều này cũng chứng minh các luật của vành trong $W_n(A)$. Ta có $W_1(A) = A$. Một vectơ Witt cũng là một dãy các vectơ cắt cụt tương thích với nhau, nên $W(A)$ là [[inverse-limit|giới hạn ngược]] của các vành $W_n(A)$.

::: example ex:lwit-w2-f4 (Một vành có 16 phần tử)
Lấy $p = 2$ và $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ với $\omega^2 = \omega + 1$. Vành $W_2(\mathbb{F}_4)$ có các phần tử $(a, b)$ và các phép toán
$$ (a, b) + (a', b') = (a + a', \, b + b' + aa') , \qquad (a, b)(a', b') = (aa', \, a^2b' + a'^2b) . $$ {#eq:lwit-w2}
Quy tắc thứ nhất là $S_1$ trong @ex:lwit-s-one. Với quy tắc thứ hai, $w_1(x)w_1(y) = (X_0^2 + 2X_1)(Y_0^2 + 2Y_1)$ bằng $X_0^2Y_0^2 + 2P_1$, nên $P_1 \equiv X_0^2Y_1 + X_1Y_0^2$ modulo $2$.

Ta có $2(a, b) = (a, b) + (a, b) = (0, a^2)$ và $4(a, b) = (0, 0)$. Do đó $W_2(\mathbb{F}_4)$ không phải là $\mathbb{Z}/16$. Vậy nó là vành nào? Đặt $\theta = (\omega, 0)$. Khi đó
$$ \theta^2 + \theta = (\omega^2, 0) + (\omega, 0) = (1, \omega^3) = (1, 1) , \qquad \theta^2 + \theta + 1 = (1, 1) + (1, 0) = (0, 0) . $$
Do đó có một đồng cấu $(\mathbb{Z}/4)[x]/(x^2 + x + 1) \to W_2(\mathbb{F}_4)$ với $x \mapsto \theta$. Giả sử $r + s\theta = 0$ với $r, s \in \mathbb{Z}/4$. Thành phần thứ nhất cho $r + s\omega = 0$ trong $\mathbb{F}_4$, nên $r = 2r'$ và $s = 2s'$. Khi đó $2(r' + s'\theta) = (0, (r' + s'\omega)^2)$ bằng $0$, nên $r'$ và $s'$ đều chẵn, và do đó $r = s = 0$. Vậy ánh xạ này là đơn ánh, và cả hai vành đều có $16$ phần tử. Do đó $W_2(\mathbb{F}_4) \cong (\mathbb{Z}/4)[x]/(x^2 + x + 1)$.
:::

::: check chk:lwit-ring
1. Hãy tính $(1, 1) + (1, 1)$ và $(1, 1) \cdot (1, 1)$ trong $W_2(\mathbb{F}_4)$ và trong $W_2(\mathbb{Z})$ khi $p = 2$.
2. Vì sao $w_n(1) = 1$ với $1 = (1, 0, 0, \ldots)$? Vectơ nào trên $\mathbb{Z}$ có các thành phần ma $(0, p, p, p, \ldots)$?
3. Cho $A = 0$ là vành không. Vành $W(A)$ là gì?
:::
