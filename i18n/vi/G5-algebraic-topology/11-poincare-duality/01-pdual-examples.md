---
title: "Các ô đối ngẫu"
source: content/G5-algebraic-topology/11-poincare-duality/01-pdual-examples.md
source_hash: "074f8a28"
translator: agent
reviewed_by: ""
---

Mục này chứng minh đối ngẫu cho các mặt được tam giác phân bằng các ô đối ngẫu của Poincaré. Chứng minh ngắn, và nó cho thấy vì sao các ma trận biên chuyển vị của Chương 9 xuất hiện. Lỗ hổng của nó ở các số chiều cao hơn dẫn tới các phương pháp kỳ dị của các mục sau.

## Các ô đối ngẫu của một mặt

Cho $\mathcal{K}$ là một phức đơn hình hữu hạn (@def:shom-simplicial-complex) có đa diện là một mặt đóng $M$. Ta giả sử rằng mỗi cạnh nằm trong đúng hai tam giác, và các tam giác tại mỗi đỉnh $v$ tạo thành một chu trình, trong đó hai tam giác kề nhau có chung một cạnh tại $v$. Mọi phép tam giác phân của các Chương 5 và 6 đều có hai tính chất này. Ký hiệu $b(s)$ là trọng tâm của một đơn hình $s$. Phép chia trọng tâm của $\mathcal{K}$ (@def:exc-subdivision) có các đơn hình $[b(s_0), \ldots, b(s_m)]$ với $s_0 \subsetneq s_1 \subsetneq \cdots \subsetneq s_m$.

::: definition def:pdual-dual-cells (Các ô đối ngẫu) {lean="none: định nghĩa dùng phép chia trọng tâm của một phức đơn hình, mà Mathlib không có"}
Ô đối ngẫu $s^\vee$ của một đơn hình $s$ của $\mathcal{K}$ là hợp của các đơn hình $[b(s_0), \ldots, b(s_m)]$ của phép chia trọng tâm với $s_0 = s$. Các ô $s^\vee$ tạo thành **phân tích ô đối ngẫu** của $M$.
:::

Trên một mặt có ba trường hợp.

- Ô đối ngẫu của một tam giác $t$ là điểm $b(t)$.
- Ô đối ngẫu của một cạnh $e$ là đường đi từ $b(t)$ qua $b(e)$ tới $b(t')$, trong đó $t$ và $t'$ là hai tam giác tại $e$. Nó cắt $e$ một lần, tại trung điểm của cạnh đó.
- Ô đối ngẫu của một đỉnh $v$ là hợp của các tam giác nhỏ $[b(v), b(e), b(t)]$ với $v \in e \subset t$. Nó là một đa giác quanh $v$, với một đỉnh góc $b(t)$ cho mỗi tam giác tại $v$, và một cạnh cho mỗi cạnh tại $v$.

Vậy một đỉnh có $d$ cạnh cho một đa giác có $d$ cạnh. Trên mặt xuyến của @fig:pdual-opening, mỗi đỉnh có $6$ cạnh, và các ô đối ngẫu của các đỉnh là các lục giác.

::: proposition prop:pdual-dual-surface (Đối ngẫu cho một mặt được tam giác phân) {lean="none: phát biểu dùng các ô đối ngẫu, mà thư viện này chưa định nghĩa"}
Cho $\mathcal{K}$ tam giác phân một mặt đóng $M$ như trên, với $V$ đỉnh, $E$ cạnh và $F$ tam giác.

1. Các ô đối ngẫu là các ô của một cấu trúc CW trên $M$ với $F$ ô số chiều $0$, $E$ ô số chiều $1$ và $V$ ô số chiều $2$.
2. Với hệ số trong $\mathbb{Z}/2$, phức xích tế bào của cấu trúc đối ngẫu là phức đối xích đơn hình của $\mathcal{K}$ với các bậc bị đảo ngược: $s^\vee \mapsto s^*$ ánh xạ $C_{2-k}$ lên $C^k$ và biên thành đối biên.
3. Giả sử các tam giác có thể được định hướng sao cho hai tam giác tại mỗi cạnh cảm sinh trên cạnh đó các định hướng ngược nhau. Khi đó điều tương tự đúng trên $\mathbb{Z}$, với các ma trận
$$ \partial^\vee_1 = \partial_2^T , \qquad \partial^\vee_2 = - \partial_1^T . $$ {#eq:pdual-dual-matrices}

Vậy $H_{2-k}(M; \mathbb{Z}/2) \cong H^k(M; \mathbb{Z}/2)$ với mọi $M$ như vậy, và $H_{2-k}(M) \cong H^k(M)$ trong trường hợp 3.
:::

::: proof
1. Phần trong của $s^\vee$ là $s^\vee$ bỏ đi các ô của các cạnh và các tam giác chứa $s$. Nó là một điểm, một cung mở hoặc một đĩa mở. Mỗi đơn hình $[b(s_0), \ldots, b(s_m)]$ nằm trong $s_0^\vee$, và các điểm trong của nó chỉ nằm trong phần trong của $s_0^\vee$. Vậy các phần trong của các ô đối ngẫu phân hoạch $M$. Biên của $e^\vee$ là $\{ b(t), b(t') \}$, và biên của $v^\vee$ là hợp của các ô $e^\vee$ với các cạnh $e$ tại $v$. Vậy các ô đối ngẫu tạo thành một cấu trúc CW.
2. Ô $e^\vee$ kết thúc tại các điểm $b(t)$ và $b(t')$ của hai tam giác tại $e$. Đa giác $v^\vee$ chạy một lần dọc theo mỗi cạnh $e^\vee$ với $v \in e$. Vậy biên tế bào có một hệ số $\pm 1$ tại $(t^\vee, e^\vee)$ đúng khi $e \subset t$, và tại $(e^\vee, v^\vee)$ đúng khi $v \in e$ (@def:cell-degree). Theo môđun $2$, đây là các hệ số của $\partial_2^T$ và $\partial_1^T$, là các ma trận của các đối biên theo @eq:coh-coboundary và @alg:coh-coboundary.
3. Ta định hướng $e^\vee$ từ tam giác cho $e$ dấu $-1$ tới tam giác cho dấu $+1$. Khi đó $\partial e^\vee = \sum_t [\partial t : e] \, t^\vee$, nên $\partial^\vee_1 = \partial_2^T$. Ta định hướng mỗi đa giác $v^\vee$ theo chiều của các tam giác tại $v$. Ta vẽ $v$ tại gốc tọa độ, các tam giác tại $v$ ngược chiều kim đồng hồ, và một cạnh $e$ từ một điểm $a$ trên nửa trục thực dương tới $v$. Tam giác cho $e$ dấu $+1$ chạy dọc theo $e$ từ $a$ tới $v$, nên nó nằm dưới trục. Khi đó $e^\vee$ cắt trục theo hướng đi xuống, tức là theo chiều kim đồng hồ quanh $v$. Vậy $e^\vee$ đi vào $\partial v^\vee$ với dấu $- [\partial e : v]$, và $\partial^\vee_2 = - \partial_1^T$. Khi đó các ánh xạ $v^\vee \mapsto - v^*$, $e^\vee \mapsto e^*$ và $t^\vee \mapsto t^*$ tạo thành một đẳng cấu của các phức xích.

Cả hai cấu trúc CW đều tính $H_\bullet(M)$ theo @thm:cell-cellular-singular, và các đối xích đơn hình tính $H^\bullet(M)$ theo @prop:coh-cellular. Điều này cho khẳng định cuối.
:::

Điều kiện của phần 3 nói rằng $\sum_t t$ là một chu trình với một cách chọn dấu. Mục 11.3 chỉ ra rằng đây là một định hướng của $M$, và chu trình đó là lớp cơ bản. Với định lý hệ số phổ dụng ở dạng @eq:coh-uct-z, $H^k(M) \cong \mathbb{Z}^{b_k} \oplus T_{k-1}$. Vậy phần 3 cho $b_0 = b_2$ và một nhóm tự do $H_1(M)$, vì $T_0 = 0$.

## Tính các ô đối ngẫu bằng máy tính

Gói Go `duality` dựng phức đối ngẫu của một danh sách các tam giác.

::: algorithm alg:pdual-dual-complex (Phức đối ngẫu của một mặt)
1. đầu vào: các tam giác của $\mathcal{K}$, dưới dạng các bộ ba đỉnh được đánh số $0, \ldots, V - 1$
2. liệt kê các cạnh, và kiểm tra rằng mỗi cạnh nằm trong đúng hai tam giác và các tam giác tại mỗi đỉnh tạo thành một chu trình
3. định hướng một tam giác, và truyền định hướng cho mỗi tam giác kề sao cho cạnh chung nhận các dấu ngược nhau; nếu gặp mâu thuẫn, hãy làm việc theo môđun $2$
4. gán cho mỗi cạnh $e$ cạnh đối ngẫu đi từ tam giác cho nó dấu $-1$ tới tam giác cho nó dấu $+1$, sao cho $\partial^\vee_1 = \partial_2^T$
5. với mỗi đỉnh $v$, đi quanh chu trình các tam giác của nó để lấy các cạnh của $v^\vee$ theo thứ tự, sao cho $\partial^\vee_2 = - \partial_1^T$
6. kiểm tra $\partial^\vee_1 \partial^\vee_2 = 0$, và tính đồng điều của phức đối ngẫu bằng dạng chuẩn Smith (@thm:shom-snf-homology)
7. trả về số các ô, hai ma trận và các đa giác
:::

Với mặt xuyến của @fig:pdual-opening, chương trình tìm được $14$, $21$ và $7$ ô đối ngẫu, $7$ lục giác và đồng điều $\mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$. Với mặt giống $2$, tổng liên thông của hai mặt xuyến như vậy với $11$ đỉnh, $39$ cạnh và $26$ tam giác, nó tìm được $26$, $39$ và $11$ ô và đồng điều $\mathbb{Z}, \mathbb{Z}^4, \mathbb{Z}$. Với $\mathbb{R}P^2$ có $6$ đỉnh, bước 3 gặp một mâu thuẫn. Theo môđun $2$, phức đối ngẫu có $10$ đỉnh, $15$ cạnh và $6$ ngũ giác, và $H_1 \cong \mathbb{Z}/2$.

## Tính đối xứng của các số Betti

Phần 3 của @prop:pdual-dual-surface cho $b_k = b_{2-k}$ với mặt xuyến và các mặt $M_g$. Tính đối xứng đó cũng đúng cho các đa tạp đóng định hướng được khác, như trong @fig:pdual-betti. Không gian xạ ảnh thực $\mathbb{R}P^3$ có $H_\bullet = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}$ theo @prop:cell-rpn, nên các số Betti của nó là $1, 0, 0, 1$. Không gian $\mathbb{C}P^2$ có $1, 0, 1, 0, 1$ theo @prop:cell-cpn.

::: figure fig:pdual-betti {fig=g5-pdual-betti width=0.85}
Các số Betti $b_0, \ldots, b_n$ của một số đa tạp đóng, vẽ thành các cột. Với $S^2$, mặt xuyến, $M_2$, $\mathbb{R}P^3$ và $\mathbb{C}P^2$, chúng đọc từ hai đầu đều như nhau. Với $\mathbb{R}P^2$, các số Betti nguyên $1, 0, 0$ không đối xứng, nhưng các số chiều $1, 1, 1$ trên $\mathbb{Z}/2$ thì đối xứng.
:::

Mặt phẳng xạ ảnh không thỏa, vì các tam giác của nó không thể được định hướng như trong phần 3. Trên $\mathbb{Z}/2$ không có điều kiện như vậy, và $H_\bullet(\mathbb{R}P^2; \mathbb{Z}/2)$ có các số chiều $1, 1, 1$ (@prop:coh-rpn).

## Ý tưởng của Poincaré và lỗ hổng của nó

Ở số chiều $n$, ô đối ngẫu của một đơn hình $k$ chiều có số chiều $n - k$. Vậy $C_{n-k}$ của cấu trúc đối ngẫu là $C^k(\mathcal{K})$, và Poincaré kỳ vọng các ma trận biên là các ma trận chuyển vị, sai khác các dấu [@poincare1899b]. Điều này cho $b_k = b_{n-k}$.

Lỗ hổng nằm ở phần 1. Ô đối ngẫu của $s$ là một nón trên một phép chia của link của $s$, tức hợp của các đơn hình rời với $s$ và cùng với nó căng nên một đơn hình. Nó là một ô khi link là một mặt cầu, như trường hợp của một mặt. Ở các số chiều cao hơn, link của một đơn hình có đồng điều của một mặt cầu, nhưng nó không nhất thiết là một mặt cầu, và một số đa tạp không có phép tam giác phân nào. Các mục sau tránh các phép tam giác phân và làm việc với đồng điều kỳ dị.

::: check chk:pdual-examples
1. Biên của một tứ diện là một mặt cầu với $4$ đỉnh, $6$ cạnh và $4$ tam giác. Hãy mô tả các ô đối ngẫu của nó, và gọi tên khối đa diện có bề mặt do chúng tạo thành.
2. Một đỉnh của một mặt được tam giác phân nằm trên $5$ cạnh. Ô đối ngẫu của nó có bao nhiêu cạnh, và có bao nhiêu tam giác gặp nó?
3. Vì sao phần 2 của @prop:pdual-dual-surface không cần định hướng nào của các tam giác?
:::
