---
title: Nhìn lại môđun tự do
source: content/A6-modules/03-projective-modules/01-proj-free.md
source_hash: "4a7fb475"
translator: agent
reviewed_by: ""
---

## Ánh xạ đi ra từ một môđun tự do

Cho $R$ là một vành. Một $R$-môđun trái $F$ có một cơ sở $(b_j)_{j \in J}$ là môđun tự do, và một đồng cấu $F \to M$ có thể gửi cơ sở đến một họ bất kỳ $(m_j)$ các phần tử của $M$. Có đúng một đồng cấu với $b_j \mapsto m_j$, đó là $\sum r_j b_j \mapsto \sum r_j m_j$ (@thm:modh-free-universal). Chương 1 đã lưu ý rằng chứng minh của A4 không bao giờ nhân hai vô hướng theo thứ tự ngược lại, nên nó đúng trên mọi vành. Trên một vành giao hoán, ta viết các phần tử của $R^n$ thành cột và cho ma trận tác động từ bên trái, như A4. Trên các vành khác, ta dùng hàng và cho ma trận tác động từ bên phải, như Chương 1.

Tính chất phổ dụng cho ngay tính chất nâng của môđun tự do.

::: lemma lem:proj-free-lift (Ánh xạ đi ra từ một môđun tự do nâng được)
Cho $F$ là một $R$-môđun trái tự do, $p: M \to N$ là một đồng cấu toàn ánh, và $f: F \to N$ là một đồng cấu. Khi đó có một đồng cấu $g: F \to M$ với $pg = f$.
:::

::: proof
Cho $(b_j)$ là một cơ sở của $F$. Vì $p$ là toàn ánh, với mỗi $j$ ta chọn $m_j \in M$ với $p(m_j) = f(b_j)$. Cho $g: F \to M$ là đồng cấu với $g(b_j) = m_j$. Khi đó $pg$ và $f$ trùng nhau trên cơ sở, nên $pg = f$ theo tính duy nhất trong @thm:modh-free-universal.
:::

::: lean lem:proj-free-lift
:::

Ánh xạ nâng $g$ không duy nhất: phần tử nào của lớp kề $m_j + \ker p$ cũng dùng được. @fig:proj-lifting cho thấy một trường hợp.

::: figure fig:proj-lifting {fig=a6-proj-lifting width=0.95}
Một ánh xạ nâng cho môđun tự do $F = \mathbb{Z}^2$ qua toàn ánh $p: \mathbb{Z}^3 \to \mathbb{Z}^2$, $p(a, b, c) = (a + c, b + c)$, của ánh xạ $f$ có ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Chỉ cần gửi mỗi vectơ cơ sở $e_i$ đến một nghịch ảnh của $f(e_i)$. Ở đây $g(e_1) = (1, 0, 1)$ và $g(e_2) = (0, 0, 1)$. Cộng thêm một bội của $(1, 1, -1)$, vectơ sinh ra $\ker p$, ta được một ánh xạ nâng khác.
:::

## Mọi môđun đều là thương của một môđun tự do

Cho $M$ là một $R$-môđun trái và $(m_j)_{j \in J}$ là một họ sinh ra nó, chẳng hạn họ mọi phần tử của $M$. Môđun tự do $R^{(J)}$ với cơ sở $(b_j)$ có một toàn ánh lên $M$, cho bởi $b_j \mapsto m_j$ (@prop:modh-quotient-of-free). Nếu $M$ được sinh bởi $n$ phần tử thì $M$ là một thương của $R^n$. Một lần nữa, chứng minh của A4 đúng trên mọi vành.

Ta áp dụng điều này hai lần. Hạt nhân $K$ của $R^{(J)} \to M$ cũng là một môđun, nên nó là thương của một môđun tự do $R^{(I)}$. Ánh xạ hợp $R^{(I)} \to K \to R^{(J)}$ cho một dãy khớp
$$ R^{(I)} \xrightarrow{\ a\ } R^{(J)} \to M \to 0 . $$ {#eq:proj-presentation}
Một dãy như vậy là một trình bày của $M$: cơ sở của $R^{(J)}$ cho các phần tử sinh của $M$, và ảnh của cơ sở của $R^{(I)}$ cho các quan hệ giữa chúng. Môđun $M$ có trình bày hữu hạn khi nó có một trình bày với $I$ và $J$ hữu hạn. Trên một vành giao hoán, một trình bày hữu hạn là một ma trận $A$ cỡ $n \times m$, và $M \cong R^n / AR^m$ là đối hạt nhân của $A$.

::: example ex:proj-presentations (Ba trình bày)
1. Trên $\mathbb{Z}$, ma trận $A = \begin{pmatrix} 2 & 4 \\ 6 & 8 \end{pmatrix}$ trình bày $\mathbb{Z}^2 / A\mathbb{Z}^2$. Dạng chuẩn Smith của nó là $\operatorname{diag}(2, 4)$, vì ước chung lớn nhất của các phần tử của ma trận là $2$ và $|\det A| = 8$. Vậy môđun đó là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$ (@thm:snf-smith).
2. Cho ma trận $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ biến $k^2$ thành một $k[x]$-môđun, với $x$ tác động bởi $N$. A4 đã trình bày môđun này bằng ma trận $xI - N$ trên $k[x]$, như đối hạt nhân của $k[x]^2 \to k[x]^2$. Dạng Smith của ma trận đó là $\operatorname{diag}(1, x^2)$, nên môđun này là $k[x]/(x^2)$.
3. Cho $S = M_2(k)$ và cho $V = k^2$ là $S$-môđun trái gồm các cột. Ánh xạ $S \to V$, $a \mapsto ae_1$, gửi một ma trận đến cột đầu tiên của nó, và nó là toàn ánh. Hạt nhân của nó là tập các ma trận có cột đầu tiên bằng $0$, tức là $Se_{22}$, trong đó $e_{22}$ là ma trận đơn vị cơ sở. Vậy $S \xrightarrow{\ \cdot e_{22}\ } S \to V \to 0$ là một trình bày, với ánh xạ đầu tiên là phép nhân bên phải với $e_{22}$.
:::

Trình bày thứ ba có một tính chất mà hai trình bày đầu không có. Hạt nhân $Se_{22}$ của $S \to V$ là một hạng tử trực tiếp của $S$, với phần bù $Se_{11}$. Vậy dãy $0 \to Se_{22} \to S \to V \to 0$ chẻ ra. Trên $\mathbb{Z}$, dãy $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ không chẻ ra, vì $\mathbb{Z}$ không có phần tử cấp $2$. Mục tiếp theo biến sự khác biệt này thành một định nghĩa.

::: check chk:proj-free
1. Trên $\mathbb{Z}$, hãy nâng ánh xạ $f: \mathbb{Z} \to \mathbb{Z}/6$, $f(1) = 5$, qua phép rút gọn $\mathbb{Z} \to \mathbb{Z}/6$. Tìm mọi ánh xạ nâng.
2. Viết một trình bày của $\mathbb{Z}/4 \oplus \mathbb{Z}$ trên $\mathbb{Z}$ với hai phần tử sinh và một quan hệ.
3. Trên $S = M_2(k)$, chứng tỏ rằng $a \mapsto ae_2$ cũng là toàn ánh lên $k^2$, và tìm hạt nhân của nó.
:::
