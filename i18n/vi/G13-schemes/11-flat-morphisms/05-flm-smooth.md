---
title: "Phẳng và trơn"
source: content/G13-schemes/11-flat-morphisms/05-flm-smooth.md
source_hash: "4074535b"
translator: agent
reviewed_by: ""
---

Trong Chương 10, một cấu xạ là trơn nếu về mặt địa phương nó được cho bởi $r$ phương trình với một định thức con cỡ $r \times r$ khả nghịch. Các thớ của một cấu xạ như vậy là trơn, nhưng các thớ trơn thì chưa đủ: phép bao hàm gốc tọa độ vào đường thẳng có các thớ trơn. Bây giờ ta chứng minh rằng tính phẳng là điều kiện còn thiếu.

## Chia cho một hàm

Giả sử rằng một họ là phẳng và một hàm không phải là ước của không trên một thớ. Khi đó tập các không điểm của hàm này lại là một họ phẳng ở gần thớ ấy.

::: lemma lem:flm-slicing (Cắt lát một họ phẳng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $(A, \mathfrak{m}) \to (B, \mathfrak{n})$ là một đồng cấu địa phương của các vành địa phương Noether, và cho $M$ là một $B$-môđun hữu hạn sinh phẳng trên $A$. Cho $b \in B$ sao cho phép nhân với $b$ là đơn ánh trên $M/\mathfrak{m}M$. Khi đó phép nhân này là đơn ánh trên $M$, và $M/bM$ phẳng trên $A$.
:::

::: proof
*Đơn ánh trên $M$.* Vì $M$ phẳng, phép bao hàm $\mathfrak{m}^n \to A$ cho $\mathfrak{m}^n \otimes_A M \cong \mathfrak{m}^nM$, và do đó
$$ \mathfrak{m}^nM/\mathfrak{m}^{n + 1}M \cong \mathfrak{m}^n/\mathfrak{m}^{n + 1} \otimes_{A/\mathfrak{m}} M/\mathfrak{m}M . $$
Đây là một tổng trực tiếp của các bản sao của $M/\mathfrak{m}M$, nên $b$ là đơn ánh trên đó. Cho $u \in M$ với $bu = 0$. Nếu $u \in \mathfrak{m}^nM$ thì $u \in \mathfrak{m}^{n + 1}M$. Vậy $u \in \bigcap_n \mathfrak{m}^nM \subseteq \bigcap_n \mathfrak{n}^nM$. Giao này là $0$ theo @thm:acmp-krull-intersection.

*Cũng điều ấy modulo một iđêan.* Cho $I \subseteq \mathfrak{m}$ là một iđêan. Khi đó $M/IM$ phẳng trên $A/I$ (@prop:flt-base-change), nó hữu hạn sinh trên $B/IB$, và nó có cùng thương $M/\mathfrak{m}M$. Theo bước thứ nhất, $b$ là đơn ánh trên $M/IM$.

*Tính phẳng.* Ta dùng tiêu chuẩn iđêan (@thm:flt-ideal-criterion). Cho $I \subseteq \mathfrak{m}$ là một iđêan và $z \in I \otimes_A M/bM$ là một phần tử với ảnh $0$ trong $M/bM$. Nâng $z$ lên một $w \in I \otimes_A M$. Ảnh của $w$ trong $M$ nằm trong $IM$, và nó là $bu$ với một $u \in M$ nào đó. Theo bước thứ hai, $u \in IM$. Vậy $u$ là ảnh của một $w' \in I \otimes_A M$ nào đó. Các phần tử $w$ và $bw'$ có cùng ảnh $bu$ trong $M$. Vì $M$ phẳng, $I \otimes_A M \to M$ là đơn ánh, và $w = bw'$. Vậy $z = 0$.
:::

Giả thiết được đặt trên thớ chứ không phải trên $M$. Với $A = k[t]_{(t)}$, $B = M = k[t, x]_{(t, x)}$ và $b = tx$, phép nhân với $b$ là đơn ánh trên $M$. Nhưng $b = 0$ trên thớ, và $M/bM$ có phần tử xoắn khác không.

## Các cấu xạ trơn là phẳng

::: theorem thm:flm-smooth (Trơn có nghĩa là phẳng với các thớ trơn)
Cho $S$ là một lược đồ Noether địa phương và $f : X \to S$ là một cấu xạ kiểu hữu hạn địa phương. Cho $x \in X$ và $s = f(x)$. Khi đó $f$ trơn tại $x$ khi và chỉ khi $f$ phẳng tại $x$ và thớ $X_s$ trơn trên trường $\kappa(s)$ tại $x$. Trong trường hợp này, các số chiều tương đối của $f$ và của $X_s$ tại $x$ bằng nhau.
:::

::: proof
Ta có thể giả sử rằng $S = \operatorname{Spec} A$ với $A$ Noether và $X = \operatorname{Spec} P/J$ với $P = A[x_1, \dots, x_n]$. Cho $\mathfrak{q} \supseteq J$ là iđêan nguyên tố của $x$ trong $P$ và $\mathfrak{p}$ là iđêan nguyên tố của $s$ trong $A$. Vành $R = P_{\mathfrak{q}}$ phẳng trên $A_{\mathfrak{p}}$, vì $P$ tự do trên $A$. Vành $\bar{R} = R/\mathfrak{p}R$ là vành địa phương của $\mathbb{A}^n_{\kappa(s)}$ tại $x$, và nó chính quy (@prop:rlr-polynomial). Ta viết $\bar{g} \in \bar{R}$ cho ảnh của $g \in R$.

*Một dãy phương trình.* Cho $f_1, \dots, f_r \in \mathfrak{q}$ sao cho một định thức con cỡ $r \times r$ nào đó của $(\partial f_i/\partial x_j)$ khác $0$ trong $\kappa(x)$. Ta khẳng định rằng $R/(f_1, \dots, f_r)R$ phẳng trên $A_{\mathfrak{p}}$. Như trong chứng minh của @thm:smo-regular, các vectơ đạo hàm tại $x$ chỉ phụ thuộc vào các lớp của các $\bar{f}_i$ trong $\bar{\mathfrak{m}}/\bar{\mathfrak{m}}^2$, trong đó $\bar{\mathfrak{m}}$ là iđêan tối đại của $\bar{R}$. Vậy các lớp này độc lập tuyến tính. Theo @prop:rlr-quotient, mỗi vành $\bar{R}/(\bar{f}_1, \dots, \bar{f}_i)$ là chính quy, nên nó là một miền nguyên (@thm:rlr-domain), và $\bar{f}_{i + 1}$ khác $0$ trong đó. Ta áp dụng @lem:flm-slicing $r$ lần. Ở bước $i + 1$, ta lấy vành $R$, môđun $R/(f_1, \dots, f_i)R$ và phần tử $f_{i + 1}$.

*Trơn kéo theo phẳng.* Cho $f$ trơn tại $x$. Sau khi thu nhỏ $X$ và $S$, ta có một dạng chuẩn, $J = (f_1, \dots, f_r)$ với một định thức con cỡ $r \times r$ khác $0$ tại $x$. Theo khẳng định trên, $\mathcal{O}_{X,x} = R/JR$ phẳng trên $A_{\mathfrak{p}}$. Thớ là trơn theo @prop:smo-permanence, với cùng số chiều tương đối $n - r$.

*Chiều ngược lại.* Cho $f$ phẳng tại $x$ và $X_s$ trơn tại $x$. Theo chứng minh của @thm:smo-regular cho thớ, có các $f_1, \dots, f_r \in J$ sao cho một định thức con cỡ $r \times r$ của các đạo hàm khác $0$ tại $x$, và
$$ J\bar{R} = (\bar{f}_1, \dots, \bar{f}_r) . $$ {#eq:flm-fibre-equations}
Ở đây $n - r$ là số chiều tương đối của $X_s$ tại $x$. Ta chứng minh rằng $JR = (f_1, \dots, f_r)R$. Cho $R' = R/(f_1, \dots, f_r)R$ và $J' = JR/(f_1, \dots, f_r)R$. Vậy $R'/J' = \mathcal{O}_{X,x}$ phẳng trên $A_{\mathfrak{p}}$. Theo @eq:flm-fibre-equations, $J' \subseteq \mathfrak{p}R'$.

Ta khẳng định rằng $J' = \mathfrak{p}J'$. Cho $g = \sum_i p_iu_i \in J'$ với $p_i \in \mathfrak{p}A_{\mathfrak{p}}$ và $u_i \in R'$. Khi đó $\sum_i p_iu_i = 0$ trong $R'/J'$. Hệ thức này là tầm thường (@thm:flt-equational): có các $a_{ij} \in A_{\mathfrak{p}}$ và $v_j \in R'$ sao cho $\sum_i p_ia_{ij} = 0$ với mọi $j$ và $u_i - \sum_j a_{ij}v_j \in J'$. Vậy
$$ g = \sum_i p_i\Bigl( u_i - \sum_j a_{ij}v_j \Bigr) \in \mathfrak{p}J' . $$

Iđêan $J'$ hữu hạn sinh trên vành địa phương $R'$, và $\mathfrak{p}R'$ nằm trong iđêan tối đại. Vậy $J' = 0$ theo bổ đề Nakayama. Vì $J$ hữu hạn sinh, $J$ và $(f_1, \dots, f_r)$ trùng nhau sau khi ta làm cho một phần tử $h \in P \setminus \mathfrak{q}$ trở thành khả nghịch. Vậy ở gần $x$, lược đồ $X$ là một lược đồ con mở của $\operatorname{Spec} P/(f_1, \dots, f_r)$, và $f$ trơn tại $x$ với số chiều tương đối $n - r$ theo @lem:smo-minor.
:::

::: lean thm:flm-smooth
:::

Với một đáy không phải là Noether, định lý đúng cho các cấu xạ trình bày hữu hạn địa phương [@grothendieck1967, Théorème 17.5.1].

Với số chiều tương đối $0$, định lý cho định nghĩa của các cấu xạ étale trong nhiều cuốn sách. Với $S$ và $f$ như trên, $f$ étale tại $x$ khi và chỉ khi nó phẳng và không phân nhánh tại $x$. Thật vậy, $\Omega_{X/S} \otimes \kappa(x)$ chỉ phụ thuộc vào thớ, và trên một trường thì không phân nhánh và étale là như nhau (@prop:smo-unramified).

::: example ex:flm-smooth (Cả hai điều kiện đều cần)
1. Họ $xy = t$ là phẳng trên đường thẳng $t$. Mọi thớ đều trơn trừ thớ trên $0$, thớ này không trơn tại gốc tọa độ. Vậy $(x, y) \mapsto xy$ là trơn ở mọi điểm khác gốc tọa độ, và chỉ ở những điểm đó (so sánh với @exr:smo-product-map).
2. Phép bao hàm gốc tọa độ vào $\mathbb{A}^1_k$ có các thớ trơn. Nó không phẳng, vì $k = k[t]/(t)$ là môđun xoắn.
:::

## Hệ quả

::: corollary cor:flm-smooth-locus (Nơi các thớ là trơn) {lean="none: thư viện này chưa phát biểu các phần về quỹ tích trơn"}
Cho $S$ là Noether địa phương và $f : X \to S$ có kiểu hữu hạn địa phương.

1. Nếu $f$ trơn thì $f$ phẳng, và nó mở.
2. Nếu $f$ phẳng thì tập mọi $x \in X$ sao cho $X_{f(x)}$ trơn tại $x$ là mở trong $X$.
3. Cho $S$ là nguyên và Noether với điểm tổng quát $\eta$, cho $f$ có kiểu hữu hạn và $X_\eta$ trơn trên $\kappa(\eta)$. Khi đó có một tập mở khác rỗng $V \subseteq S$ sao cho $X_V \to V$ là trơn.
:::

::: proof
1. Đây là định lý vừa rồi và @thm:flm-open.
2. Theo định lý, đây là tập các điểm mà tại đó $f$ trơn, và tập đó mở theo định nghĩa.
3. Vành địa phương của $S$ tại $\eta$ là một trường. Vậy $f$ phẳng tại mỗi điểm của $X_\eta$, và nó trơn ở đó theo định lý. Tập $Z$ các điểm mà tại đó $f$ không trơn là đóng và không gặp $X_\eta$. Ta áp dụng phần 2 của @cor:mph-generic-image cho $Z \to S$ và được $V$ với $Z \cap f^{-1}(V) = \varnothing$.
:::

Phần 3 là một ví dụ của phép trải rộng, như trong @prop:mph-spreading: một tính chất của thớ tổng quát đúng trên một tập mở. Cho một đường cong trơn trên $\mathbb{Q}$ với các phương trình có hệ số nguyên. Khi đó phần 3 nói rằng thớ trên $p$ là trơn với mọi số nguyên tố $p$ trừ một số hữu hạn. Chương 10 đã tính các số nguyên tố này cho các đường cong phẳng (@alg:smo-bad-primes).

::: check chk:flm-smooth
1. Cho $A = k[t]_{(t)}$ và $B = k[t, x]_{(t, x)}$. Với phần tử nào trong các phần tử $b = x$, $b = x - t$, $b = t$ thì @lem:flm-slicing áp dụng được cho $M = B$?
2. Cấu xạ $\operatorname{Spec}\mathbb{Z}[i] \to \operatorname{Spec}\mathbb{Z}$ có phẳng không? Nó trơn tại những điểm nào?
3. Chứng minh của chiều ngược lại dùng giả thiết $f$ phẳng tại $x$ ở đâu? Điều gì hỏng với gốc tọa độ trong đường thẳng?
4. Cho $f$ phẳng và có kiểu hữu hạn trên $\mathbb{A}^1_k$, và cho thớ trên $0$ là trơn. Các thớ ở gần $0$ có nhất thiết là trơn không? Hãy thử $\operatorname{Spec} k[t, x]/(x(tx - 1)^2)$.
:::
