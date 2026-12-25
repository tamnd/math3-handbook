---
title: Đại số tensor
source: content/A6-modules/08-tensor-algebras/01-talg-tensor-algebra.md
source_hash: "20fc1895"
translator: agent
reviewed_by: ""
---

## Lũy thừa tensor

Trong chương này, $R$ là một vành giao hoán, và môđun là một $R$-môđun. Một ánh xạ $f: M^k \to N$ là $k$-tuyến tính khi nó tuyến tính theo từng biến. Lũy thừa tensor $T^k(M) = M \otimes \dots \otimes M$, với $k$ thừa số, được dựng như trong @def:tnsm-tensor-product, từ môđun tự do trên $M^k$. Mỗi ánh xạ $k$-tuyến tính $f$ cho đúng một ánh xạ tuyến tính $L: T^k(M) \to N$ với $L(x_1 \otimes \dots \otimes x_k) = f(x_1, \dots, x_k)$. Ta đặt $T^0(M) = R$ và $T^1(M) = M$. Các tensor thuần $x_1 \otimes \dots \otimes x_k$ sinh ra $T^k(M)$.

::: lemma lem:talg-words (Lũy thừa tensor của một môđun tự do)
Cho $M$ là môđun tự do có cơ sở $e_1, \dots, e_n$. Khi đó $T^k(M)$ là tự do với cơ sở gồm $n^k$ tensor $e_{i_1} \otimes \dots \otimes e_{i_k}$, mỗi tensor ứng với một dãy $(i_1, \dots, i_k)$ các số trong $\{1, \dots, n\}$.
:::

::: proof
Khai triển theo tính $k$-tuyến tính: các tensor này là một hệ sinh. Với một dãy $w = (i_1, \dots, i_k)$, gọi $x_{j,i}$ là tọa độ thứ $i$ của $x_j$. Tích $x_{1,i_1} \cdots x_{k,i_k}$ là $k$-tuyến tính. Vậy nó cho một dạng tuyến tính $L_w$ trên $T^k(M)$, bằng $1$ trên tensor của $w$ và bằng $0$ trên các tensor còn lại. Áp dụng mỗi $L_w$ vào một quan hệ để thấy rằng các hệ số của nó bằng $0$.
:::

::: lean lem:talg-words
:::

Với $M = R^2$ có cơ sở $x, y$, ta đọc cơ sở $x \otimes x$, $x \otimes y$, $y \otimes x$, $y \otimes y$ của $T^2(R^2)$ thành các từ $xx$, $xy$, $yx$, $yy$.

## Đại số của tất cả các lũy thừa tensor

::: definition def:talg-tensor-algebra (Đại số tensor)
Cho $M$ là một môđun. **Đại số tensor** của $M$ là tổng trực tiếp
$$ T(M) = \bigoplus_{k \geq 0} T^k(M) = R \oplus M \oplus (M \otimes M) \oplus \dots , $$
với phép nhân viết tensor này tiếp sau tensor kia:
$$ (x_1 \otimes \dots \otimes x_p) \cdot (y_1 \otimes \dots \otimes y_q) = x_1 \otimes \dots \otimes x_p \otimes y_1 \otimes \dots \otimes y_q . $$ {#eq:talg-concatenate}
Các phần tử của $T^k(M)$ là thuần nhất bậc $k$.
:::

::: lean def:talg-tensor-algebra
:::

Vế phải của @eq:talg-concatenate là $p$-tuyến tính theo các $x_i$ và $q$-tuyến tính theo các $y_j$, nên tính chất phổ dụng cho một phép nhân song tuyến tính $T^p(M) \times T^q(M) \to T^{p+q}(M)$. Trên các tensor thuần, $(uv)w$ và $u(vw)$ là cùng một phép ghép nối, nên phép nhân có tính kết hợp, với phần tử đơn vị $1 \in R$. Vậy $T(M)$ là một $R$-đại số (@def:tnsm-algebra). Với $M = R$, $T(R) = R[x]$. Với $M = R^2$, $xy \neq yx$, nên $T(R^2)$ không giao hoán.

## Đại số tự do

Các từ theo các chữ cái có nghĩa với mọi tập chữ cái.

::: definition def:talg-free-algebra (Đại số tự do)
Cho $X$ là một tập. **Đại số tự do** $R\langle X \rangle$ là $R$-môđun tự do có cơ sở gồm tất cả các từ $x_1 x_2 \cdots x_k$ theo các chữ cái $x_i \in X$, với $k \geq 0$. Từ rỗng là $1$. Tích của hai từ viết từ này tiếp sau từ kia, và nó mở rộng lên $R\langle X \rangle$ theo tính song tuyến tính. Với $X = \{x_1, \dots, x_n\}$, ta viết $R\langle x_1, \dots, x_n \rangle$.
:::

::: lean def:talg-free-algebra
:::

Theo @lem:talg-words, $e_{i_1} \otimes \dots \otimes e_{i_k} \mapsto x_{i_1} \cdots x_{i_k}$ là một đẳng cấu đại số $T(R^n) \to R\langle x_1, \dots, x_n \rangle$ (@fig:talg-words).

::: figure fig:talg-words {fig=a6-talg-words width=0.9}
Các từ theo $x$ và $y$ dưới dạng một cây: mỗi từ $w$ có các con $wx$ và $wy$. Đường đi tới $xyx$ được đánh dấu.
:::

## Tính chất phổ dụng

::: theorem thm:talg-universal (Tính chất phổ dụng của đại số tensor)
Cho $M$ là một môđun, $A$ là một $R$-đại số, và $f: M \to A$ là một ánh xạ tuyến tính. Có đúng một đồng cấu $R$-đại số $F: T(M) \to A$ với $F(x) = f(x)$ với mỗi $x \in M$. Nó là
$$ F(x_1 \otimes \dots \otimes x_k) = f(x_1) f(x_2) \cdots f(x_k) . $$
:::

::: proof
Tích $f(x_1) \cdots f(x_k)$ là $k$-tuyến tính, nên nó cho một ánh xạ tuyến tính $F_k: T^k(M) \to A$. Đặt $F_0(r) = r \cdot 1$ và $F = \sum_k F_k$. Trên các tensor thuần, $F(uv) = F(u)F(v)$, vì hai vế là cùng một tích các giá trị của $f$. Hai vế đều song tuyến tính, nên điều này đúng với mọi $u, v$. Tính duy nhất: $M$ sinh ra $T(M)$ như một đại số, vì $x_1 \otimes \dots \otimes x_k = x_1 \cdots x_k$.
:::

::: lean thm:talg-universal
:::

Vậy ta có thể gửi các chữ cái của một đại số tự do tới các phần tử bất kỳ của một $R$-đại số bất kỳ, và các phần tử này không cần giao hoán với nhau. So sánh với @prop:pring-universal.

::: example ex:talg-matrix-units (Hai chữ cái thành ma trận)
Gửi $x \mapsto E_{12}$ và $y \mapsto E_{21}$ trong $M_2(\mathbb{Z})$. Ta được $F: \mathbb{Z}\langle x, y \rangle \to M_2(\mathbb{Z})$ với $F(xy) = E_{11}$, $F(yx) = E_{22}$ và $F(xyx) = E_{12}$. Các giá trị $F(xy)$, $F(x)$, $F(y)$, $F(yx)$ là các ma trận đơn vị cơ sở, nên $F$ là toàn ánh. Nó không là đơn ánh, vì $F(x^2) = 0$.
:::

::: check chk:talg-tensor-algebra
1. Khai triển $(x + y)^2$ và $(x + y)^3$ trong $\mathbb{Z}\langle x, y \rangle$. Có bao nhiêu từ xuất hiện trong $(x + y)^3$?
2. Tìm hạng của $T^3(\mathbb{Z}^3)$ và của $T^0(\mathbb{Z}^3) \oplus \dots \oplus T^3(\mathbb{Z}^3)$.
3. Trong @ex:talg-matrix-units, tìm $F(yxy)$ và $F((xy)^5)$.
:::
