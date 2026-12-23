---
title: Tính duy nhất
source: content/A4-rings/09-pid-modules/07-snf-uniqueness.md
source_hash: "8a90ea83"
translator: agent
reviewed_by: ""
---

Một môđun có nhiều trình bày, và các dạng chuẩn Smith của chúng khác nhau. Các ma trận $(2)$ và $\operatorname{diag}(1, 2)$ đều trình bày $\mathbb{Z}/2$. Vậy @prop:snf-minors, khẳng định rằng một ma trận có một dạng chuẩn Smith, không chỉ ra rằng các nhân tử bất biến của một môđun được xác định tốt. Ta cần các bất biến của chính môđun. Hạng đến từ môđun con xoắn, và các ước sơ cấp đến từ việc đếm số chiều trên các trường $R/(p)$.

::: theorem thm:snf-uniqueness (Tính duy nhất của các bất biến)
Cho $M$ là một môđun hữu hạn sinh trên một miền iđêan chính $R$. Trong @thm:snf-structure, hạng $s$ và các nhân tử bất biến $d_1, \dots, d_t$, mỗi nhân tử sai khác một phần tử khả nghịch, được xác định bởi $M$. Trong @thm:snf-elementary, các ước sơ cấp được xác định bởi $M$, sai khác các phần tử khả nghịch và thứ tự của chúng. Vậy hai $R$-môđun hữu hạn sinh đẳng cấu khi và chỉ khi chúng có cùng hạng và cùng các nhân tử bất biến.
:::

::: proof
Cho $N = R^s \oplus T$ với $T = R/(d_1) \oplus \dots \oplus R/(d_t)$, và cho $M \cong N$.

Hạng. Một phần tử $(v, x)$ của $N$ là phần tử xoắn khi và chỉ khi $v = 0$. Thật vậy, nếu $r(v, x) = 0$ với $r \neq 0$, thì $rv = 0$ trong $R^s$, nên $v = 0$ vì $R$ là một miền nguyên. Ngược lại, $d_t$ triệt tiêu mọi $x \in T$, và $d_t \neq 0$. Vậy $N_{\mathrm{tors}} = 0 \oplus T$, và $N / N_{\mathrm{tors}} \cong R^s$. Một đẳng cấu gửi phần tử xoắn đến phần tử xoắn, nên $M_{\mathrm{tors}} \cong T$ và $M / M_{\mathrm{tors}} \cong R^s$. Theo @thm:modh-rank, $s$ được xác định bởi $M$, và $T$ được xác định sai khác đẳng cấu.

Các ước sơ cấp. Viết $T = R/(q_1) \oplus \dots \oplus R/(q_l)$ với các lũy thừa nguyên tố $q_j$, theo @prop:snf-crt-split. Cố định một $p$ bất khả quy và một số nguyên $k \geq 1$, và đặt
$$ V_k(T) = p^{k-1}T / p^k T . $$
Phần tử $p$ triệt tiêu $V_k(T)$, nên $V_k(T)$ là một không gian vectơ trên trường $R/(p)$ (@prop:ufd-pid-irreducible-maximal), với $(a + (p)) \cdot y = ay$. Một đẳng cấu $T \to T'$ gửi $p^j T$ lên $p^j T'$ với mỗi $j$, nên nó cảm sinh một đẳng cấu không gian vectơ $V_k(T) \to V_k(T')$. Vậy $c_k(p) = \dim V_k(T)$ chỉ phụ thuộc vào $M$.

Ta tính $c_k(p)$. Vì $p^j(X \oplus Y) = p^j X \oplus p^j Y$, $V_k$ của một tổng trực tiếp là tổng trực tiếp của các $V_k$, và số chiều cộng lại. Lấy một hạng tử $X = R/(q)$.

- Nếu $q = p'^e$ với $p'$ không liên kết với $p$, thì $p$ và $q$ có ước chung lớn nhất $1$, và $sp + uq = 1$ với các $s, u \in R$ nào đó. Vậy $p$ tác động lên $X$ như một ánh xạ khả nghịch, $p^j X = X$ với mọi $j$, và $V_k(X) = 0$.
- Nếu $q = p^e$ và $k > e$, thì $p^{k-1}X = 0$ và $V_k(X) = 0$.
- Nếu $q = p^e$ và $k \leq e$, thì $p^{k-1}X = (p^{k-1})/(p^e)$ và $p^k X = (p^k)/(p^e)$, nên $V_k(X) \cong (p^{k-1})/(p^k)$. Ánh xạ $a \mapsto p^{k-1}a$ từ $R$ lên $(p^{k-1})/(p^k)$ có hạt nhân $(p)$, vì $R$ là một miền nguyên. Vậy $V_k(X) \cong R/(p)$, có số chiều $1$.

Vậy $c_k(p)$ là số các $j$ với $q_j \sim p^e$ với một $e \geq k$ nào đó. Khi đó số ước sơ cấp liên kết với $p^e$ là $c_e(p) - c_{e+1}(p)$, chỉ phụ thuộc vào $M$.

Các nhân tử bất biến. Cho $d_1 \mid \dots \mid d_t$ là các phần tử không khả nghịch với các ước sơ cấp $q_j$. Với mỗi $p$, số mũ của $p$ trong $d_i$ không giảm khi $i$ tăng. Các giá trị khác không của nó là các số mũ của các lũy thừa của $p$ trong các $q_j$. Vì $d_1$ không khả nghịch, có một $p$ chia hết $d_1$ và do đó chia hết mọi $d_i$, và không $p$ nào có nhiều hơn $t$ lũy thừa. Vậy các $d_i$ được cho bởi quy tắc của @thm:snf-elementary, phần 2, từ các $q_j$, và chúng được xác định bởi $M$.
:::

Các số $c_k(p)$ có một hình ảnh. Vẽ các ước sơ cấp là lũy thừa của $p$ thành các hàng của một biểu đồ, một hàng gồm $e$ ô cho $p^e$, hàng dài nhất trước. Khi đó $c_k(p)$ là số ô trong cột $k$, như trong @fig:snf-young. A3 đã chứng minh tính duy nhất cho các nhóm abel hữu hạn (@thm:fab-uniqueness) bằng cách đếm các phần tử bị $p^k$ triệt tiêu. Chứng minh ở đây đếm ảnh thay vì hạt nhân, và nó đúng trên mọi miền iđêan chính.

::: figure fig:snf-young {fig=a4-snf-young width=0.7}
Các ước sơ cấp $p^3, p^2, p^2, p$ của một môđun dưới dạng một biểu đồ với các hàng gồm $3$, $2$, $2$ và $1$ ô. Cột $k$ có $c_k(p) = \dim p^{k-1}T / p^k T$ ô: $c_1 = 4$, $c_2 = 3$ và $c_3 = 1$. Các hàng và các cột mang cùng một lượng thông tin.
:::

::: example ex:snf-not-isomorphic (Phân biệt các nhóm)
1. Cho $T = \mathbb{Z}/4 \oplus \mathbb{Z}/4$ và $T' = \mathbb{Z}/2 \oplus \mathbb{Z}/8$, cả hai đều có cấp $16$. Với $p = 2$, $T/2T \cong (\mathbb{Z}/2)^2$ và $T'/2T' \cong (\mathbb{Z}/2)^2$, nên $c_1 = 2$ cho cả hai. Nhưng $2T/4T \cong (\mathbb{Z}/2)^2$, còn $2T'/4T' \cong \mathbb{Z}/2$. Vậy $c_2 = 2$ cho $T$ và $c_2 = 1$ cho $T'$, và hai nhóm không đẳng cấu.
2. Trên $\mathbb{Q}[x]$, cho $T = \mathbb{Q}[x]/((x - 1)^2)$ và $T' = \mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1)$. Cả hai đều có số chiều $2$ trên $\mathbb{Q}$. Với $p = x - 1$, $T/pT$ có số chiều $1$ và $T'/pT'$ có số chiều $2$. Vậy hai môđun không đẳng cấu. Theo ngôn ngữ của A2, khối Jordan $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ không đồng dạng với ma trận đơn vị.
:::

::: pitfall pit:snf-matrix-not-module (Một ma trận không phải là một môđun)
Hai ma trận trình bày của cùng một môđun không nhất thiết tương đương. Chúng có thể có cỡ khác nhau, và chúng có thể khác nhau bởi các phần tử khả nghịch trên đường chéo, như $(2)$ và $\operatorname{diag}(1, 2)$. Điều @thm:snf-uniqueness khẳng định là về các dạng chuẩn Smith của chúng: các phần tử khác không và không khả nghịch trên đường chéo, mỗi phần tử sai khác một phần tử khả nghịch, và số hàng trừ đi hạng, là như nhau với mọi ma trận trình bày.
:::

::: check chk:snf-uniqueness
1. $\mathbb{Z}/6 \oplus \mathbb{Z}/4$ và $\mathbb{Z}/12 \oplus \mathbb{Z}/2$ có đẳng cấu không?
2. Cho $T = \mathbb{Z}/8 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/3$. Tìm $c_1(2)$, $c_2(2)$, $c_3(2)$ và $c_1(3)$.
3. Chứng minh rằng $\mathbb{Z}/9 \oplus \mathbb{Z}/3$ và $\mathbb{Z}/27$ không đẳng cấu bằng cách so sánh $T/3T$.
:::
