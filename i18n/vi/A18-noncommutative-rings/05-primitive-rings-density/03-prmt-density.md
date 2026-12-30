---
title: "Định lý trù mật"
source: content/A18-noncommutative-rings/05-primitive-rings-density/03-prmt-density.md
source_hash: "79929282"
translator: agent
reviewed_by: ""
---

Một vành đưa mọi danh sách hữu hạn các vectơ của một môđun đơn, độc lập trên vành chia của môđun đó, tới bất kỳ danh sách nào khác có cùng độ dài. Chứng minh tìm các phần tử triệt tiêu một không gian con mà không triệt tiêu một vectơ cho trước.

Trong mục này, $V$ là một $R$-môđun trái đơn và $D$ là vành chia của nó, tác động bên phải như trong @eq:prmt-right-action. Một không gian con là một $D$-không gian con của $V$. Với một không gian con $W$, iđêan trái $\operatorname{Ann}(W)$ triệt tiêu $W$. Bổ đề nói rằng, khi $W$ hữu hạn chiều, iđêan này không triệt tiêu vectơ nào nằm ngoài $W$.

::: lemma lem:prmt-annihilator (Linh hóa tử của các không gian con) {lean="none: Mathlib has jacobson_density but no lemma on annihilators of subspaces over the endomorphism ring"}
Cho $W$ là một không gian con của $V$ có số chiều hữu hạn trên $D$, và cho $v \in V$ với $v \notin W$. Khi đó có $r \in \operatorname{Ann}(W)$ với $rv \neq 0$.
:::

::: proof
Ta quy nạp theo $\dim W$. Nếu $W = 0$, thì $v \neq 0$, và $r = 1$ thỏa yêu cầu.

Cho $\dim W = m \geq 1$, và viết $W = W' + wD$ với $\dim W' = m - 1$ và $w \notin W'$. Giả thiết quy nạp đúng với $W'$ và mọi vectơ ngoài $W'$. Đặt $I = \operatorname{Ann}(W')$. Giả sử $rv = 0$ với mọi $r \in \operatorname{Ann}(W)$. Ta sẽ dẫn tới một mâu thuẫn.

Áp dụng giả thiết quy nạp cho $W'$ và $w$, ta được $r \in I$ với $rw \neq 0$. Vậy $Iw$ là một môđun con khác không của $V$, vì $I$ là một iđêan trái, và $Iw = V$. Ta định nghĩa $\varphi : V \to V$ bởi
$$ \varphi(rw) = rv \qquad (r \in I) . $$
Ánh xạ này được định nghĩa đúng đắn. Nếu $r, r' \in I$ và $rw = r'w$, thì $r - r'$ triệt tiêu $W'$ và $w$, nên nó triệt tiêu $W$. Theo điều đã giả sử, $(r - r')v = 0$, nên $rv = r'v$. Ánh xạ $\varphi$ cộng tính, và với $s \in R$ ta có $sr \in I$ và $\varphi(s \cdot rw) = \varphi((sr)w) = srv = s \, \varphi(rw)$. Vậy $\varphi$ là $R$-tuyến tính, và $\varphi$ là một phần tử $d$ của $D$ với $\varphi(u) = ud$. Với $r \in I$, điều này cho
$$ rv = \varphi(rw) = (rw)d = r(wd) , \qquad \text{nên} \qquad r(v - wd) = 0 . $$
Vậy mọi phần tử của $\operatorname{Ann}(W')$ đều triệt tiêu $v - wd$. Theo giả thiết quy nạp cho $W'$ và vectơ $v - wd$, điều này buộc $v - wd \in W'$. Khi đó $v \in W' + wD = W$, mâu thuẫn.
:::

@fig:prmt-density cho thấy bước quy nạp.

::: figure fig:prmt-density {fig=a18-prmt-density width=0.9}
Bước quy nạp trong chứng minh của @lem:prmt-annihilator. Không gian con $W = W' + wD$ và một vectơ $v$ nằm ngoài nó. Iđêan trái $I = \operatorname{Ann}(W')$ đưa $w$ tới mọi vectơ của $V$. Nếu $I$ kéo $v$ đi theo $w$, thì quy tắc $rw \mapsto rv$ là một phần tử $d$ của $D$, và $v - wd$ nằm trong $W'$.
:::

::: theorem thm:prmt-density (Định lý trù mật Jacobson) {lean="none: Mathlib's jacobson_density is a form of this theorem for semisimple modules; the chapter uses the right action of D, which has no Mathlib name"}
Cho $V$ là một $R$-môđun trái đơn với vành chia $D$. Cho $v_1, \dots, v_n \in V$ độc lập tuyến tính trên $D$, và cho $w_1, \dots, w_n \in V$. Khi đó có $r \in R$ sao cho $r v_i = w_i$ với mọi $i = 1, \dots, n$.
:::

Đây là **định lý trù mật Jacobson**.

::: proof
Cố định $i$. Gọi $W_i$ là không gian con sinh bởi các $v_j$ với $j \neq i$. Nó hữu hạn chiều, và $v_i \notin W_i$, vì các $v_j$ độc lập. Theo @lem:prmt-annihilator, có $r_i \in \operatorname{Ann}(W_i)$ với $r_i v_i \neq 0$. Vì $V$ là đơn, $R r_i v_i = V$, nên có $s_i \in R$ với $s_i r_i v_i = w_i$. Đặt $r = \sum_i s_i r_i$. Với mỗi $j$, các số hạng có $i \neq j$ triệt tiêu $v_j$, vì $v_j \in W_i$. Vậy
$$ r v_j = \sum_i s_i r_i v_j = s_j r_j v_j = w_j . $$
:::

Phát biểu theo môđun $V^n$, định lý nói rằng: nếu $v_1, \dots, v_n$ độc lập trên $D$, thì phần tử $(v_1, \dots, v_n)$ sinh ra $R$-môđun trái $V^n$.

Tên gọi đến từ một tôpô. Trang bị cho $\operatorname{End}(V_D)$ tôpô mà trong đó mỗi lân cận cơ sở của $T$ là tập các ánh xạ trùng với $T$ trên một tập hữu hạn cho trước. Trên một không gian con $W$ hữu hạn chiều, một ánh xạ $T$ được xác định bởi các giá trị của nó trên một cơ sở của $W$. Vậy định lý nói rằng ảnh $\rho(R)$ giao với mọi lân cận của mọi $T$, tức là $\rho(R)$ trù mật trong $\operatorname{End}(V_D)$.

Độc lập trên $D$ là điều kiện thích hợp. Cho $R = \mathbb{C}$ và $V = \mathbb{C}$. Khi đó $D = \mathbb{C}$. Các vectơ $1$ và $i$ độc lập trên $\mathbb{R}$, nhưng không có $r \in \mathbb{C}$ nào thỏa $r \cdot 1 = 1$ và $r \cdot i = 0$.

::: example ex:prmt-density-matrices (Tính trù mật với các ma trận cấp hai)
Cho $R = M_2(\mathbb{Q})$ và $V = \mathbb{Q}^2$, với $D = \mathbb{Q}$ theo @ex:prmt-matrix. Cho $v_1 = (1, 1)^{\mathsf{T}}$, $v_2 = (1, -1)^{\mathsf{T}}$, $w_1 = e_1$ và $w_2 = 0$. Ta làm theo chứng minh. Linh hóa tử của $v_2$ là tập các ma trận có mỗi hàng là một bội của $(1, 1)$. Ta lấy
$$ r_1 = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix} , \qquad r_1 v_1 = \begin{pmatrix} 2 \\ 0 \end{pmatrix} , \qquad s_1 = \tfrac12 I . $$
Vì $w_2 = 0$, ta có thể lấy $s_2 = 0$. Vậy $r = \frac12 r_1$ thỏa $r v_1 = e_1$ và $r v_2 = 0$. Nói bằng ma trận, $r$ là tích của ma trận có các cột $w_1, w_2$ với nghịch đảo của ma trận có các cột $v_1, v_2$.
:::

Với $R = M_n(D)$ và một cơ sở $v_1, \dots, v_n$ của $D^n$, định lý nói rằng mọi ánh xạ $D$-tuyến tính của $D^n$ đều là tác động của một ma trận nào đó. Đây lại là @eq:prmt-end-matrices.

::: check chk:prmt-density

1. Trong @ex:prmt-density-matrices, tìm $r$ với $r v_1 = 0$ và $r v_2 = e_1$.
2. Cho $V$ là môđun đơn và $v \neq 0$. Đẳng thức $Rv = V$ là trường hợp nào của định lý?
3. Cho $R = \mathbb{H}$, vành các quaternion, và $V = \mathbb{H}$. $D$ là gì? Có $r$ nào với $r \cdot 1 = 1$ và $r \cdot i = j$ không?
:::
