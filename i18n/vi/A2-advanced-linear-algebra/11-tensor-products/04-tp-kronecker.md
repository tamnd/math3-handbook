---
title: Tích tensor của các ánh xạ và tích Kronecker
source: content/A2-advanced-linear-algebra/11-tensor-products/04-tp-kronecker.md
source_hash: "e9f5f318"
translator: agent
reviewed_by: ""
---

Hai ánh xạ tuyến tính $S : V \to V'$ và $T : W \to W'$ tác động cùng lúc lên hai thừa số của $V \otimes W$. Trong tọa độ, điều này cho một phép nhân ma trận khác với phép nhân thông thường.

::: proposition prop:tp-map-product (Tích tensor của các ánh xạ)
Cho $S : V \to V'$ và $T : W \to W'$ là tuyến tính. Có đúng một ánh xạ tuyến tính $S \otimes T : V \otimes W \to V' \otimes W'$ với
$$ (S \otimes T)(v \otimes w) = Sv \otimes Tw \quad \text{với mọi } v \in V, \ w \in W. $$
Với các ánh xạ tuyến tính $S' : V'' \to V$ và $T' : W'' \to W$, nó thỏa mãn $(S \otimes T)(S' \otimes T') = SS' \otimes TT'$, và $\mathrm{id}_V \otimes \mathrm{id}_W$ là ánh xạ đồng nhất của $V \otimes W$. Nếu $S$ và $T$ khả nghịch thì $S \otimes T$ cũng khả nghịch, với nghịch đảo $S^{-1} \otimes T^{-1}$.
:::

::: proof
Ánh xạ $(v, w) \mapsto Sv \otimes Tw$ là song tuyến tính, nên tính chất phổ dụng cho đúng một ánh xạ tuyến tính như vậy. Hai vế của quy tắc tích là các ánh xạ tuyến tính gửi $v \otimes w$ tới $SS'v \otimes TT'w$, và các tensor thuần sinh ra không gian, nên chúng bằng nhau. Khẳng định về ánh xạ đồng nhất được chứng minh theo cùng cách, và nghịch đảo suy ra từ quy tắc tích.
:::

::: lean prop:tp-map-product
:::

## Tích Kronecker

::: definition def:tp-kronecker (Tích Kronecker)
**Tích Kronecker** của một ma trận $m \times n$ $A = [a_{ij}]$ và một ma trận $p \times q$ $B$ là ma trận khối $mp \times nq$
$$ A \otimes B = \begin{bmatrix} a_{11} B & a_{12} B & \cdots & a_{1n} B \\ \vdots & \vdots & & \vdots \\ a_{m1} B & a_{m2} B & \cdots & a_{mn} B \end{bmatrix}. $$ {#eq:tp-kronecker}
Phần tử của nó ở hàng $(i - 1)p + k$ và cột $(j - 1)q + l$ là $a_{ij} b_{kl}$.
:::

::: lean def:tp-kronecker
:::

@fig:tp-kronecker-pattern cho thấy mẫu khối với hai ma trận $2 \times 2$. Tích Kronecker của hai vectơ cột là một vectơ cột: với $u \in F^m$ và $w \in F^p$, vectơ $u \otimes w$ có các khối $u_1 w, \dots, u_m w$. Qua đẳng cấu @eq:tp-matrices, nó là ma trận $u w^{\mathsf T}$ đọc theo từng hàng.

::: figure fig:tp-kronecker-pattern {fig=a2-tp-kronecker-pattern width=1}
Tích Kronecker của $A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$ và $B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Các đường đậm cắt $A \otimes B$ thành bốn khối có cỡ bằng $B$, và khối ở vị trí $(i, j)$ là $a_{ij} B$.
:::

Tên gọi tích tensor của các ma trận cũng được dùng, và định lý sau giải thích vì sao.

::: theorem thm:tp-kronecker-matrix (Ma trận của $S \otimes T$)
Cho $S : V \to V'$ có ma trận $m \times n$ $A$ trong các cơ sở $e_1, \dots, e_n$ của $V$ và $e'_1, \dots, e'_m$ của $V'$, và cho $T : W \to W'$ có ma trận $p \times q$ $B$ trong các cơ sở $f_1, \dots, f_q$ của $W$ và $f'_1, \dots, f'_p$ của $W'$. Sắp các cơ sở $e_j \otimes f_l$ của $V \otimes W$ và $e'_i \otimes f'_k$ của $V' \otimes W'$ theo thứ tự từ điển:
$$ e_1 \otimes f_1, \ e_1 \otimes f_2, \ \dots, \ e_1 \otimes f_q, \ e_2 \otimes f_1, \ \dots, \ e_n \otimes f_q, $$
và làm tương tự với cơ sở thứ hai. Khi đó ma trận của $S \otimes T$ trong các cơ sở này là $A \otimes B$.
:::

::: proof
Các cột của $A$ và $B$ cho $Se_j = \sum_i a_{ij} e'_i$ và $Tf_l = \sum_k b_{kl} f'_k$. Vậy
$$ (S \otimes T)(e_j \otimes f_l) = Se_j \otimes Tf_l = \sum_{i=1}^{m} \sum_{k=1}^{p} a_{ij} b_{kl} \, e'_i \otimes f'_k. $$
Vectơ cơ sở $e_j \otimes f_l$ có số thứ tự $(j - 1)q + l$ trong thứ tự của $V \otimes W$, và $e'_i \otimes f'_k$ có số thứ tự $(i - 1)p + k$ trong thứ tự của $V' \otimes W'$. Vậy ma trận có phần tử $a_{ij} b_{kl}$ ở hàng $(i - 1)p + k$ và cột $(j - 1)q + l$, đó chính là phần tử của $A \otimes B$.
:::

::: lean thm:tp-kronecker-matrix
:::

Cùng với @prop:tp-map-product, định lý này biến các quy tắc cho ánh xạ thành các quy tắc cho ma trận.

::: proposition prop:tp-kronecker-rules (Các quy tắc của tích Kronecker)
Với các ma trận có cỡ sao cho các tích được xác định,

1. $(A \otimes B)(C \otimes D) = AC \otimes BD$;
2. $(A \otimes B)^{\mathsf T} = A^{\mathsf T} \otimes B^{\mathsf T}$;
3. nếu $A$ và $B$ khả nghịch thì $(A \otimes B)^{-1} = A^{-1} \otimes B^{-1}$;
4. nếu $A$ và $B$ vuông thì $\operatorname{tr}(A \otimes B) = \operatorname{tr} A \cdot \operatorname{tr} B$.
:::

::: proof
Quy tắc 1 là quy tắc tích của @prop:tp-map-product đọc qua @thm:tp-kronecker-matrix, với $A$, $B$, $C$, $D$ là ma trận của các ánh xạ giữa các không gian cột. Quy tắc 3 suy ra từ quy tắc 1. Với quy tắc 2, phần tử của $(A \otimes B)^{\mathsf T}$ ở hàng $(j - 1)q + l$ và cột $(i - 1)p + k$ là $a_{ij} b_{kl}$, và đây là phần tử của $A^{\mathsf T} \otimes B^{\mathsf T}$ ở vị trí đó. Với quy tắc 4, các khối trên đường chéo của $A \otimes B$ là $a_{11} B, \dots, a_{nn} B$, nên vết là $\sum_i a_{ii} \operatorname{tr} B$.
:::

::: lean prop:tp-kronecker-rules
:::

Tích Kronecker không giao hoán, nhưng đẳng cấu $V \otimes W \to W \otimes V$ của @thm:tp-isomorphisms hoán vị các vectơ cơ sở, nên $B \otimes A = P (A \otimes B) Q$ với hai ma trận hoán vị $P$ và $Q$, và $P = Q^{-1}$ khi $A$ và $B$ vuông.

Hàm Go `Kron` trong `examples/A2/tensor/kron.go` điền các phần tử $a_{ij} b_{kl}$ của @def:tp-kronecker với chỉ số bắt đầu từ 0. Các kiểm thử của nó kiểm tra ví dụ của @fig:tp-kronecker-pattern và quy tắc 1 của @prop:tp-kronecker-rules trên các ma trận ngẫu nhiên.

## Trị riêng và định thức

::: proposition prop:tp-kronecker-eigen (Các trị riêng của $A \otimes B$) {lean="none: chứng minh cần dạng tam giác của A và B trên C và tích Kronecker của hai ma trận tam giác, và nó dài"}
Cho $A$ là một ma trận phức $n \times n$ với các trị riêng $\lambda_1, \dots, \lambda_n$ và $B$ là một ma trận phức $m \times m$ với các trị riêng $\mu_1, \dots, \mu_m$, mỗi danh sách tính cả bội đại số. Khi đó $nm$ trị riêng của $A \otimes B$ là các tích $\lambda_i \mu_k$, và các trị riêng của $A \otimes I_m + I_n \otimes B$ là các tổng $\lambda_i + \mu_k$.
:::

::: proof
Theo @thm:inv-triangularization, $A = P R P^{-1}$ và $B = Q R' Q^{-1}$ với $R$ và $R'$ tam giác trên. Theo các quy tắc 1 và 3 của @prop:tp-kronecker-rules, $A \otimes B$ đồng dạng với $R \otimes R'$, là ma trận tam giác trên với các phần tử đường chéo $\lambda_i \mu_k$; @exr:tp-kronecker-eigen-proof kiểm tra điều này và khẳng định cho tổng.
:::

Định thức không cần đến số phức, và nó đúng trên mọi trường.

::: proposition prop:tp-kronecker-det (Định thức của một tích Kronecker)
Với một ma trận $n \times n$ $A$ và một ma trận $m \times m$ $B$ trên $F$,
$$ \det(A \otimes B) = (\det A)^m (\det B)^n. $$ {#eq:tp-kronecker-det}
:::

::: proof
Theo quy tắc 1 của @prop:tp-kronecker-rules, $A \otimes B = (A \otimes I_m)(I_n \otimes B)$. Thừa số thứ hai là ma trận chéo khối với $n$ khối $B$. Thừa số thứ nhất là $P^{-1}(I_m \otimes A)P$ với một ma trận hoán vị $P$, theo nhận xét sau các quy tắc. Quy tắc tích @thm:det-product cho $(\det A)^m (\det B)^n$.
:::

::: lean prop:tp-kronecker-det
:::

## Đẳng thức vec

Nhiều phương trình ma trận có ẩn nằm giữa một tích, chẳng hạn $AXB = C$. Tích tensor biến chúng thành các hệ tuyến tính thông thường. Viết $\operatorname{vec} X$ cho cột có độ dài $np$ thu được từ một ma trận $n \times p$ $X$ bằng cách xếp chồng các cột của nó, cột thứ nhất ở trên cùng, như trong @fig:tp-vec-trick (a). Khi đó $\operatorname{vec}$ là một đẳng cấu từ $F^{n \times p}$ lên $F^{np}$, và $\operatorname{vec}(u w^{\mathsf T}) = w \otimes u$ với các cột $u \in F^n$ và $w \in F^p$, vì cột $j$ của $u w^{\mathsf T}$ là $w_j u$.

::: proposition prop:tp-vec (Đẳng thức vec)
Với một ma trận $m \times n$ $A$, một ma trận $n \times p$ $X$ và một ma trận $p \times q$ $B$,
$$ \operatorname{vec}(AXB) = (B^{\mathsf T} \otimes A) \operatorname{vec} X. $$ {#eq:tp-vec}
:::

::: proof
Hai vế đều tuyến tính theo $X$, và các ma trận $u w^{\mathsf T}$ sinh ra $F^{n \times p}$, nên chỉ cần lấy $X = u w^{\mathsf T}$. Khi đó $AXB = (Au)(B^{\mathsf T} w)^{\mathsf T}$, và
$$ \operatorname{vec}(AXB) = B^{\mathsf T} w \otimes Au = (B^{\mathsf T} \otimes A)(w \otimes u) = (B^{\mathsf T} \otimes A) \operatorname{vec} X, $$
theo quy tắc 1 của @prop:tp-kronecker-rules áp dụng cho các vectơ cột $w$ và $u$.
:::

::: lean prop:tp-vec
:::

::: figure fig:tp-vec-trick {fig=a2-tp-vec-trick width=1}
(a) Ánh xạ $\operatorname{vec}$ xếp chồng các cột của $X$. (b) Các hình dạng trong @eq:tp-vec với một ma trận $3 \times 3$ $A$ và một ma trận $2 \times 2$ $B$: ma trận $6 \times 6$ $B^{\mathsf T} \otimes A$ có bốn khối $b_{ji} A$, và nó tác động lên cột $\operatorname{vec} X$ có độ dài 6.
:::

Đẳng thức này cũng dùng được theo chiều ngược lại, và chiều này tiết kiệm thời gian. Để nhân ma trận $mq \times np$ $B^{\mathsf T} \otimes A$ với một vectơ $v$, chương trình không cần lập ra ma trận đó. Nó cắt $v$ thành các cột của một ma trận $X$ và tính $AXB$.

::: algorithm alg:tp-vec-trick (Tích với một ma trận Kronecker)
1. cho $A$ có cỡ $m \times n$, $B$ có cỡ $p \times q$ và $v$ có độ dài $np$
2. cắt $v$ thành $p$ cột có độ dài $n$: ma trận $n \times p$ $X$ với $\operatorname{vec} X = v$
3. tính $Y = (AX)B$
4. trả về $\operatorname{vec} Y$
:::

Hàm Go `KronMulVec` trong `examples/A2/tensor/kron.go` làm theo các bước này.

Khi cả bốn cỡ đều bằng $n$, chi phí giảm từ $2n^4$ xuống $4n^3$ phép tính, và bộ nhớ giảm từ $n^4$ số xuống $n^2$. Với $n = 40$, các phép đo hiệu năng của gói đo được 28.5 ms khi lập ra ma trận và 0.59 ms với @alg:tp-vec-trick. Số phép tính giải thích một hệ số 20, phần còn lại đến từ bộ nhớ: ma trận được lập ra chiếm 20 MB, nhiều hơn bộ nhớ đệm chứa được.

## Phương trình Sylvester

Phương trình $AX + XB = C$, với $A$ cỡ $m \times m$, $B$ cỡ $n \times n$ và ẩn $X$ cỡ $m \times n$, là phương trình Sylvester. Nó xuất hiện trong lý thuyết điều khiển và trong việc nghiên cứu tính ổn định của các phương trình vi phân. Theo @eq:tp-vec, với $AX = AXI_n$ và $XB = I_m X B$, nó là hệ tuyến tính
$$ (I_n \otimes A + B^{\mathsf T} \otimes I_m) \operatorname{vec} X = \operatorname{vec} C $$ {#eq:tp-sylvester}
cỡ $mn$.

::: corollary cor:tp-sylvester (Khi nào phương trình Sylvester có một nghiệm duy nhất) {lean="none: chứng minh cần các trị riêng của tổng Kronecker, mà thư viện này chưa phát biểu"}
Cho $A$ và $B$ là các ma trận vuông phức. Phương trình $AX + XB = C$ có đúng một nghiệm $X$ với mọi $C$ khi và chỉ khi không có trị riêng $\lambda$ nào của $A$ và trị riêng $\mu$ nào của $B$ thỏa mãn $\lambda + \mu = 0$. Một cách tương đương, $A$ và $-B$ không có trị riêng chung.
:::

::: proof
Hệ @eq:tp-sylvester có đúng một nghiệm với mọi vế phải khi và chỉ khi ma trận của nó khả nghịch, tức là khi 0 không phải là một trị riêng. Ma trận $B^{\mathsf T}$ có cùng các trị riêng $\mu_k$ như $B$, nên theo @prop:tp-kronecker-eigen, áp dụng với các thừa số theo thứ tự $B^{\mathsf T}$, $A$, các trị riêng của $I_n \otimes A + B^{\mathsf T} \otimes I_m$ là các tổng $\mu_k + \lambda_i$.
:::

::: check chk:tp-kronecker
1. Hãy tính $\begin{bmatrix} 1 & -1 \end{bmatrix} \otimes \begin{bmatrix} 2 \\ 3 \end{bmatrix}$ và $\begin{bmatrix} 2 \\ 3 \end{bmatrix} \otimes \begin{bmatrix} 1 & -1 \end{bmatrix}$.
2. Một ma trận $3 \times 3$ $A$ có định thức 2 và một ma trận $2 \times 2$ $B$ có định thức 5. Hãy tìm $\det(A \otimes B)$, và $\operatorname{tr}(I_3 \otimes B)$ nếu $\operatorname{tr} B = 4$.
3. Hãy viết $\operatorname{vec}\begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}$, và ma trận mà $AX$ trở thành trong @eq:tp-vec khi $B = I$.
:::
