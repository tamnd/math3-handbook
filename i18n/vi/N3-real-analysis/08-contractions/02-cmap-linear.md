---
title: Phương trình tuyến tính và chuỗi Neumann
source: content/N3-real-analysis/08-contractions/02-cmap-linear.md
source_hash: "71996405"
translator: agent
reviewed_by: ""
---

Cho $V$ là một không gian Banach và cho $T \in L(V)$ là một ánh xạ tuyến tính bị chặn. Ta muốn giải phương trình
$$ x - Tx = y $$ {#eq:cmap-linear}
với một $y \in V$ cho trước. Viết dưới dạng $x = Tx + y$, phương trình đòi một điểm bất động của ánh xạ $F(x) = Tx + y$. Vì $F(x) - F(x') = T(x - x')$, ánh xạ $F$ là một ánh xạ Lipschitz với hằng số $\lVert T \rVert$. Vậy nếu $\lVert T \rVert < 1$, thì @thm:cmap-banach cho đúng một nghiệm, với mỗi $y$.

Các bước lặp của $F$ từ $x_0 = 0$ là $x_1 = y$, $x_2 = Ty + y$, và tổng quát
$$ x_n = y + Ty + T^2 y + \cdots + T^{n-1} y . $$
Vậy nghiệm là tổng của chuỗi $\sum_k T^k y$. Mệnh đề tiếp theo tính tổng của chính chuỗi các toán tử, trong không gian Banach $L(V)$, và tìm nghịch đảo của $I - T$, với $I$ là ánh xạ đồng nhất của $V$.

::: proposition prop:cmap-neumann (Chuỗi Neumann)
Cho $V$ là một không gian Banach và cho $T \in L(V)$ với $\sum_{k \ge 0} \lVert T^k \rVert < \infty$. Điều này đúng khi $\lVert T \rVert < 1$. Khi đó $I - T$ là một song ánh của $V$, nghịch đảo của nó bị chặn, và
$$ (I - T)^{-1} = \sum_{k = 0}^\infty T^k \quad \text{trong } L(V) . $$
Nếu $\lVert T \rVert < 1$, thì $\lVert (I - T)^{-1} \rVert \le 1/(1 - \lVert T \rVert)$.
:::

::: proof
Nếu $\lVert T \rVert < 1$, thì $\lVert T^k \rVert \le \lVert T \rVert^k$ theo @thm:nsp-bounded-continuous, nên chuỗi các chuẩn hội tụ khi so sánh với một chuỗi cấp số nhân. Không gian $L(V)$ là một không gian Banach theo cùng định lý đó. Vậy theo @thm:nsp-absolute-series, chuỗi $\sum_k T^k$ hội tụ trong $L(V)$ tới một toán tử $S$, với $\lVert S \rVert \le \sum_k \lVert T^k \rVert$. Với $\lVert T \rVert < 1$, số này nhiều nhất là $\sum_k \lVert T \rVert^k = 1/(1 - \lVert T \rVert)$.

Đặt $S_n = \sum_{k=0}^{n} T^k$. Tổng này rút gọn liên tiếp:
$$ (I - T) S_n = S_n (I - T) = I - T^{n+1} . $$
Các số hạng của một chuỗi hội tụ dần tới $0$, nên $\lVert T^{n+1} \rVert \to 0$. Phép nhân với toán tử cố định $I - T$ là một ánh xạ tuyến tính bị chặn của $L(V)$, nên nó liên tục, và $(I - T) S_n \to (I - T) S$. Qua giới hạn, $(I - T) S = S (I - T) = I$. Vậy $I - T$ là một song ánh với nghịch đảo $S$.
:::

::: lean prop:cmap-neumann
:::

Chuỗi $\sum_k T^k$ là **chuỗi Neumann** của $T$. Đó là chuỗi cấp số nhân $1/(1 - t) = \sum t^k$, với một toán tử thay cho số $t$. Các tổng riêng của nó là các bước lặp ở trên, nên @prop:cmap-a-posteriori cho một cận sai số cho chúng. Điều kiện $\sum \lVert T^k \rVert < \infty$ yếu hơn $\lVert T \rVert < 1$. @sec:cmap-integral-equations dùng nó cho các toán tử có lũy thừa co lại nhanh, trong khi bản thân toán tử không nhỏ.

Mệnh đề cũng cho thấy một toán tử bị chặn gần một toán tử khả nghịch thì khả nghịch. Sự kiện này trở lại trong Chương 11, trong chứng minh định lý hàm ngược.

::: corollary cor:cmap-invertible-open (Thay đổi nhỏ vẫn giữ được nghịch đảo)
Cho $V$ là một không gian Banach, và cho $A \in L(V)$ có một nghịch đảo bị chặn. Nếu $B \in L(V)$ thỏa mãn $\lVert B - A \rVert < 1/\lVert A^{-1} \rVert$, thì $B$ cũng có một nghịch đảo bị chặn.
:::

::: proof
Viết $B = A(I - T)$ với $T = A^{-1}(A - B)$. Khi đó $\lVert T \rVert \le \lVert A^{-1} \rVert \, \lVert A - B \rVert < 1$, nên $I - T$ có một nghịch đảo bị chặn theo @prop:cmap-neumann. Vậy $B$ có nghịch đảo bị chặn $(I - T)^{-1} A^{-1}$.
:::

::: lean cor:cmap-invertible-open
:::

## Phép lặp Jacobi

Cho $A$ là một ma trận $n \times n$ với các phần tử $a_{ij}$, và cho $b \in \mathbb{R}^n$. Hệ $Ax = b$ có thể giải theo các ẩn trên đường chéo. Nếu mọi $a_{ii} \ne 0$, thì phương trình thứ $i$ là
$$ x_i = \frac{1}{a_{ii}} \Big( b_i - \sum_{j \ne i} a_{ij} x_j \Big) . $$
[Phép lặp Jacobi]{.idx} đặt các giá trị cũ của mọi ẩn vào vế phải và tính các giá trị mới. Ở dạng ma trận, viết $A = D + R$, với $D$ là phần đường chéo của $A$. Khi đó mỗi bước là $x \mapsto Tx + D^{-1} b$, với $T = -D^{-1} R$. Ma trận $T$ có các phần tử $-a_{ij}/a_{ii}$ ngoài đường chéo và $0$ trên đường chéo.

Ma trận $A$ là chéo trội ngặt theo hàng nếu $|a_{ii}| > \sum_{j \ne i} |a_{ij}|$ với mỗi $i$. Với chuẩn max trên $\mathbb{R}^n$, chuẩn của một ma trận là tổng hàng lớn nhất của nó (@ex:nsp-operators). Vậy
$$ \lVert T \rVert_\infty = \max_i \frac{1}{|a_{ii}|} \sum_{j \ne i} |a_{ij}| < 1 , $$
và @thm:cmap-banach cho điều sau. Nếu $A$ chéo trội ngặt theo hàng, thì $Ax = b$ có đúng một nghiệm, và các bước lặp Jacobi hội tụ về nó từ mọi điểm xuất phát, với hằng số $L = \lVert T \rVert_\infty$ trong các cận sai số.

::: example ex:cmap-jacobi (Một phép lặp Jacobi)
Lấy hệ $4x + y = 9$, $2x + 5y = 9$, có nghiệm $(2, 1)$. Ma trận chéo trội ngặt theo hàng, với $L = \max(\tfrac14, \tfrac25) = \tfrac25$. Mỗi bước là
$$ (x, y) \mapsto \big( \tfrac14 (9 - y), \ \tfrac15 (9 - 2x) \big) . $$
Từ $(0, 0)$, các bước lặp là $(2.25, 1.8)$, $(1.8, 0.9)$, $(2.025, 1.08)$, $(1.98, 0.99)$ và $(2.0025, 1.008)$. @fig:cmap-jacobi cho thấy chúng. Bước cuối có độ lớn $0.0225$, nên cận hậu nghiệm là $\tfrac{0.4}{0.6} \cdot 0.0225 = 0.015$. Sai số thật là $0.008$.
:::

::: figure fig:cmap-jacobi {fig=n3-cmap-jacobi width=0.6}
Các bước lặp Jacobi của hệ $4x + y = 9$, $2x + 5y = 9$ từ gốc tọa độ. Hai đường thẳng là các tập nghiệm của hai phương trình, và chúng cắt nhau tại $(2, 1)$. Các bước lặp nhảy luân phiên sang hai phía của nghiệm, và khoảng cách tới nghiệm co lại theo một hệ số nhiều nhất là $\tfrac25$ ở mỗi bước.
:::

Mỗi bước lặp cần một phép nhân $R$ với một vectơ. Với một hệ lớn có ít phần tử khác không trên mỗi hàng, một bước rất rẻ, rẻ hơn nhiều so với khử Gauss. Phương pháp Gauss-Seidel dùng mỗi giá trị mới ngay khi biết nó. Phương pháp này cũng hội tụ với các ma trận chéo trội ngặt (@exr:cmap-jacobi-practice).

::: check chk:cmap-linear
1. Tìm chuỗi Neumann của ma trận $T$ có các hàng $(0, a)$ và $(0, 0)$, và nghịch đảo của $I - T$. Chuỗi hội tụ với những $a$ nào?
2. Ma trận có các hàng $(3, 1, 1)$, $(1, 3, 1)$ và $(1, 1, 3)$ có chéo trội ngặt theo hàng không? Tìm $L$ cho phép lặp Jacobi của nó.
3. Cho $\lVert T \rVert = \tfrac12$. Hãy chặn $\lVert (I - T)^{-1} - (I + T) \rVert$.
:::
