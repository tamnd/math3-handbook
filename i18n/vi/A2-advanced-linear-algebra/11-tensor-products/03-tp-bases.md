---
title: Cơ sở và hạng
source: content/A2-advanced-linear-algebra/11-tensor-products/03-tp-bases.md
source_hash: "3c4e5bcb"
translator: agent
reviewed_by: ""
---

Tính chất phổ dụng cho biết $V \otimes W$ làm gì, nhưng không cho biết nó lớn đến đâu. Một cơ sở trả lời câu hỏi này.

::: theorem thm:tp-basis (Cơ sở của một tích tensor)
Cho $e_1, \dots, e_m$ là một cơ sở của $V$ và $f_1, \dots, f_n$ là một cơ sở của $W$. Khi đó $mn$ tensor $e_i \otimes f_j$ lập thành một cơ sở của $V \otimes W$. Đặc biệt
$$ \dim (V \otimes W) = \dim V \cdot \dim W. $$ {#eq:tp-dimension}
:::

::: proof
*Tính sinh.* Cho $v = \sum_i v_i e_i$ và $w = \sum_j w_j f_j$. Vì $\otimes$ song tuyến tính,
$$ v \otimes w = \sum_{i=1}^{m} \sum_{j=1}^{n} v_i w_j \, e_i \otimes f_j. $$ {#eq:tp-pure-coordinates}
Vậy mọi tensor thuần là một tổ hợp của các $e_i \otimes f_j$, và theo @prop:tp-sum-of-pure mọi tensor cũng vậy.

*Tính độc lập.* Gọi $\varepsilon_1, \dots, \varepsilon_m$ là cơ sở đối ngẫu của $V^{*}$ và $\varphi_1, \dots, \varphi_n$ là cơ sở đối ngẫu của $W^{*}$ (@thm:dual-basis): $\varepsilon_k(v) = v_k$ và $\varphi_l(w) = w_l$. Với mỗi cặp $(k, l)$, ánh xạ $(v, w) \mapsto \varepsilon_k(v)\varphi_l(w)$ là song tuyến tính, nên có một ánh xạ tuyến tính $c_{kl} : V \otimes W \to F$ với $c_{kl}(v \otimes w) = v_k w_l$. Đặc biệt $c_{kl}(e_i \otimes f_j)$ bằng 1 khi $(i, j) = (k, l)$ và bằng 0 trong các trường hợp còn lại. Nếu $\sum_{i, j} t_{ij}\, e_i \otimes f_j = 0$, áp dụng $c_{kl}$ ta được $t_{kl} = 0$. Điều này đúng với mọi $(k, l)$.
:::

::: lean thm:tp-basis
:::

Chứng minh đó cũng đúng cho các không gian vô hạn chiều với các cơ sở $(e_i)_{i \in I}$ và $(f_j)_{j \in J}$: các $e_i \otimes f_j$ lập thành một cơ sở của $V \otimes W$. Đặc biệt $F[x] \otimes F[y]$ có cơ sở $x^a \otimes y^b$, và nó đẳng cấu với không gian $F[x, y]$ các đa thức hai biến qua $p \otimes q \mapsto p(x)q(y)$.

## Tensor như ma trận

Theo @thm:tp-basis, một tensor $t \in V \otimes W$ có đúng một biểu diễn $t = \sum_{i, j} t_{ij}\, e_i \otimes f_j$. Ta gọi ma trận $m \times n$ $[t_{ij}]$ là ma trận hệ số của $t$ trong hai cơ sở đó. Ánh xạ $t \mapsto [t_{ij}]$ là một đẳng cấu từ $V \otimes W$ lên $F^{m \times n}$, và theo @eq:tp-pure-coordinates nó gửi một tensor thuần $v \otimes w$ tới ma trận $[v_i w_j]$, tích ngoài của các vectơ tọa độ.

Với $V = F^m$ và $W = F^n$ cùng các cơ sở chính tắc của chúng, điều này cho
$$ F^m \otimes F^n \cong F^{m \times n}, \qquad v \otimes w \mapsto v w^{\mathsf T}. $$ {#eq:tp-matrices}
Vậy tích ngoài của @sec:tp-problem là một tích tensor, như ta mong đợi. Với $v = (1, 2, -1)$ và $w = (2, 0, 3)$, tensor $v \otimes w$ có ma trận hệ số của @fig:tp-opening:
$$ v w^{\mathsf T} = \begin{bmatrix} 2 & 0 & 3 \\ 4 & 0 & 6 \\ -2 & 0 & -3 \end{bmatrix}. $$

Tensor chỉ phụ thuộc vào $v$ và $w$; ma trận còn phụ thuộc vào các cơ sở. Nếu các tọa độ mới là $P^{-1}v$ và $Q^{-1}w$ với $P$ và $Q$ khả nghịch, thì theo tính tuyến tính, ma trận hệ số $C$ của mọi tensor trở thành $P^{-1} C Q^{-\mathsf T}$. Nhân với các ma trận khả nghịch ở hai phía không làm thay đổi hạng, và điều này dẫn tới một định nghĩa hạng cho tensor không cần đến cơ sở.

::: definition def:tp-tensor-rank (Hạng của một tensor)
**Hạng tensor** của $t \in V \otimes W$ là số $r$ nhỏ nhất sao cho $t$ là tổng của $r$ tensor thuần. Tensor không có hạng 0.
:::

::: lean def:tp-tensor-rank
:::

Các tensor thuần khác không chính là các tensor hạng 1. Với một tensor có hai thừa số, hạng là một số quen thuộc.

::: proposition prop:tp-rank-matrix (Hạng tensor là hạng ma trận) {lean="none: thư viện này có hạng tensor, nhưng không có liên hệ của nó với hạng của ma trận hệ số; chứng minh dài"}
Hạng tensor của $t \in V \otimes W$ bằng hạng của ma trận hệ số của nó trong một cặp cơ sở bất kỳ.
:::

::: proof
Nếu $t = \sum_{k=1}^{r} v_k \otimes w_k$, ma trận hệ số là $C = \sum_k a_k b_k^{\mathsf T}$ với các vectơ tọa độ $a_k$ của $v_k$ và $b_k$ của $w_k$, nên các cột của nó nằm trong không gian sinh bởi $a_1, \dots, a_r$ và $\operatorname{rank} C \le r$. Ngược lại, một cơ sở $a_1, \dots, a_r$ của không gian cột viết $C$ thành một tổng $\sum_k a_k b_k^{\mathsf T}$ của $r$ tích ngoài, và điều này cho $t$ dưới dạng tổng của $r$ tensor thuần. @exr:tp-rank-matrix điền các chi tiết.
:::

Đặc biệt, một tensor khác không là thuần đúng khi ma trận hệ số của nó có hạng 1, tức là khi mọi định thức con $2 \times 2$ $t_{ij} t_{kl} - t_{il} t_{kj}$ của nó bằng không. Tensor $e_1 \otimes e_1 + e_2 \otimes e_2$ của @pit:tp-not-pure có ma trận hệ số $I$ hạng 2, nên nó không thuần.

## Các quy tắc cho tích tensor của các không gian

Tích tensor hành xử giống như tích của các số: nó giao hoán, kết hợp và phân phối đối với tổng trực tiếp, và $F$ là đơn vị của nó. Mỗi tính chất này đúng theo nghĩa có một đẳng cấu tự nhiên.

::: theorem thm:tp-isomorphisms (Giao hoán, kết hợp, đơn vị và phân phối)
Cho $U$, $V$, $V_1$, $V_2$ và $W$ là các không gian vectơ hữu hạn chiều trên $F$. Có các đẳng cấu tuyến tính duy nhất
$$ V \otimes W \to W \otimes V, \qquad v \otimes w \mapsto w \otimes v, $$
$$ (U \otimes V) \otimes W \to U \otimes (V \otimes W), \qquad (u \otimes v) \otimes w \mapsto u \otimes (v \otimes w), $$
$$ F \otimes V \to V, \qquad c \otimes v \mapsto cv, $$
$$ (V_1 \oplus V_2) \otimes W \to (V_1 \otimes W) \oplus (V_2 \otimes W), \qquad (v_1 + v_2) \otimes w \mapsto (v_1 \otimes w, v_2 \otimes w). $$
:::

::: proof
Mỗi ánh xạ đến từ một ánh xạ song tuyến tính qua tính chất phổ dụng, điều này cũng làm nó duy nhất, và theo @thm:tp-basis nó gửi một cơ sở tới một cơ sở. Với ánh xạ thứ nhất, $(v, w) \mapsto w \otimes v$ là song tuyến tính, và ánh xạ gửi $e_i \otimes f_j$ tới $f_j \otimes e_i$. @ex:tp-f-tensor-v đã làm ánh xạ thứ ba. Ánh xạ thứ hai cần thêm một bước, vì $(U \otimes V) \otimes W$ được dựng từ không gian $U \otimes V$; @exr:tp-associative làm việc này, và @exr:tp-distributive làm ánh xạ thứ tư.
:::

::: lean thm:tp-isomorphisms
:::

Các đẳng cấu này đúng cho các không gian có số chiều bất kỳ, với cùng các chứng minh và dùng ánh xạ ngược thay cho cơ sở [@roman2008, Chapter 14]. Nhờ đẳng cấu thứ hai, ta viết $U \otimes V \otimes W$ và $u \otimes v \otimes w$ mà không cần dấu ngoặc.

Khi $W = V$, đẳng cấu thứ nhất là một ánh xạ $V \otimes V \to V \otimes V$ không phải là ánh xạ đồng nhất: trên các ma trận hệ số, nó là phép chuyển vị. Chương 12 nghiên cứu các tensor mà nó giữ nguyên và các tensor mà nó đổi dấu.

## Ba thừa số

Một tensor trong $U \otimes V \otimes W$, với các cơ sở có kích thước $m$, $n$ và $p$, là một bảng $t_{ijk}$ gồm $mnp$ số, một khối hộp các số thay cho một hình chữ nhật. Hạng của nó được định nghĩa theo cùng cách, là số nhỏ nhất các tensor thuần $u \otimes v \otimes w$ có tổng bằng $t$. Không có phép khử cho các khối hộp, và hạng của một bảng ba chiều hành xử theo những cách mà hạng của một ma trận không có.

Thứ nhất, nó khó tính. Việc quyết định xem hạng của một khối hộp các số hữu tỉ có không quá $r$ hay không là NP-khó [@hastad1990]. Thứ hai, hạng có thể phụ thuộc vào trường: @exr:tp-rank-r-vs-c cho một bảng thực $2 \times 2 \times 2$ có hạng 3 trên $\mathbb{R}$ và hạng 2 trên $\mathbb{C}$. Thứ ba, một giới hạn của các tensor hạng 2 có thể có hạng 3. Lấy
$$ t = e_1 \otimes e_1 \otimes e_2 + e_1 \otimes e_2 \otimes e_1 + e_2 \otimes e_1 \otimes e_1 \in F^2 \otimes F^2 \otimes F^2. $$ {#eq:tp-w-tensor}
Trên $\mathbb{R}$ và trên $\mathbb{C}$, tensor này có hạng 3 [@landsberg2012, Chapter 3]. Khai triển lập phương của $e_1 + \varepsilon e_2$ theo tính tam tuyến tính:
$$ (e_1 + \varepsilon e_2)^{\otimes 3} = e_1^{\otimes 3} + \varepsilon\, t + \varepsilon^2 (e_1 \otimes e_2 \otimes e_2 + e_2 \otimes e_1 \otimes e_2 + e_2 \otimes e_2 \otimes e_1) + \varepsilon^3 e_2^{\otimes 3}, $$
trong đó $x^{\otimes 3} = x \otimes x \otimes x$. Vậy tensor $\frac{1}{\varepsilon}\bigl((e_1 + \varepsilon e_2)^{\otimes 3} - e_1^{\otimes 3}\bigr)$ có hạng không quá 2, và nó dần tới $t$ khi $\varepsilon \to 0$. Với ma trận điều này không thể xảy ra: các ma trận có hạng không quá $r$ là các không điểm của các định thức con cấp $r + 1$, và giới hạn của các không điểm của đa thức vẫn là một không điểm. @sec:tp-rank cho thấy vì sao hạng của các bảng ba chiều quan trọng đối với việc tính toán.

::: check chk:tp-bases
1. Số chiều của $F^2 \otimes F^3 \otimes F^4$ là bao nhiêu? Của $F^{2 \times 2} \otimes F^3$ thì sao?
2. Hãy tìm hạng của tensor $e_1 \otimes f_1 + e_1 \otimes f_2 + e_2 \otimes f_1 + e_2 \otimes f_2$ trong $F^2 \otimes F^2$, và viết nó bằng đúng số tensor thuần đó.
3. Qua @eq:tp-matrices, ma trận nào ứng với $e_1 \otimes (e_1 + e_2) - e_2 \otimes e_2$ trong $F^2 \otimes F^2$?
:::
