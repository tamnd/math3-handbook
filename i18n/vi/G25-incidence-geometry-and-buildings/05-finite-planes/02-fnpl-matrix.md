---
title: "Ma trận của một mặt phẳng"
source: content/G25-incidence-geometry-and-buildings/05-finite-planes/02-fnpl-matrix.md
source_hash: "9892a0af"
translator: agent
reviewed_by: ""
---

Trong mục này, $\Pi$ là một mặt phẳng hữu hạn cấp $n$, và $v = n^2 + n + 1$. Ta đánh số các điểm của mặt phẳng này là $P_1, \dots, P_v$ và các đường thẳng của nó là $L_1, \dots, L_v$. Ma trận liên thuộc $A$ là ma trận cỡ $v \times v$ với $A_{ij} = 1$ nếu $P_j \in L_i$ và $A_{ij} = 0$ trong trường hợp ngược lại. Vậy các hàng là các đường thẳng, và các cột là các điểm. Ta viết $I$ cho ma trận đơn vị, $J$ cho ma trận cỡ $v \times v$ có mọi phần tử bằng $1$, và $\mathbf{1}$ cho vectơ cột có mọi phần tử bằng $1$.

Ma trận của @ex:fnpl-seven là một ví dụ. Mỗi tính chất của mặt phẳng là một tính chất của $A$, và mệnh đề sau gom các tính chất đầu tiên.

::: proposition prop:fnpl-matrix (Ma trận liên thuộc) {lean="none: this library has not stated it yet"}
Cho $A$ là ma trận liên thuộc của một mặt phẳng cấp $n \ge 2$. Khi đó
$$ A A^{\mathsf T} = A^{\mathsf T} A = n I + J, \qquad A J = J A = (n + 1) J , $$ {#eq:fnpl-matrix}
và $|\det A| = (n + 1) \, n^{n(n+1)/2}$.
:::

::: proof
Phần tử $(i, k)$ của $A A^{\mathsf T}$ là $\sum_j A_{ij} A_{kj}$, tức là số điểm nằm trên $L_i$ và nằm trên $L_k$. Số này là $n + 1$ nếu $i = k$, và là $1$ nếu $i \ne k$, vì hai đường thẳng cắt nhau tại một điểm. Vậy $A A^{\mathsf T} = n I + J$. Tương tự, phần tử $(j, l)$ của $A^{\mathsf T} A$ là số đường thẳng đi qua $P_j$ và $P_l$, và số này là $n + 1$ hoặc $1$. Mỗi hàng của $A$ có $n + 1$ phần tử $1$, nên $A J = (n + 1) J$. Mỗi cột có $n + 1$ phần tử $1$, nên $J A = (n + 1) J$.

Với định thức, đặt $M = n I + J$. Khi đó $J \mathbf{1} = v \mathbf{1}$, nên $M \mathbf{1} = (n + v) \mathbf{1} = (n + 1)^2 \mathbf{1}$. Với một vectơ $u$ có $u_1 + \dots + u_v = 0$, ta có $J u = 0$ và $M u = n u$. Các vectơ $\mathbf{1}$ và $e_k - e_v$ với $k = 1, \dots, v - 1$ là một cơ sở của $\mathbb{R}^v$, vì $e_v = (\mathbf{1} - \sum_{k < v} (e_k - e_v)) / v$. Cho $B$ là ma trận có các cột này. Khi đó $B^{-1} M B$ là ma trận đường chéo với phần tử $(n + 1)^2$ một lần và phần tử $n$ đúng $v - 1$ lần. Theo @thm:det-product,
$$ (\det A)^2 = \det A \, \det A^{\mathsf T} = \det M = (n + 1)^2 \, n^{v - 1} . $$
Ở đây $v - 1 = n^2 + n = n(n + 1)$, và lấy căn bậc hai ta được khẳng định.
:::

::: example ex:fnpl-det-two (Định thức 24)
Với $n = 2$, công thức cho $|\det A| = 3 \cdot 2^3 = 24$. Hãy kiểm tra điều này bằng các trị riêng: $A A^{\mathsf T} = 2 I + J$ có trị riêng $9$ một lần và trị riêng $2$ sáu lần, và $9 \cdot 2^6 = 576 = 24^2$. Chương trình tính định thức của ma trận liên thuộc của $\mathbf{P}^2(\mathbb{F}_2)$ bằng các số nguyên và tìm được $-24$. Dấu phụ thuộc vào thứ tự của các hàng. Với $n = 3$, chương trình tìm được $|\det A| = 2916 = 4 \cdot 3^6$.
:::

Vậy $A$ khả nghịch trên các số hữu tỉ. Điều này cho một sự kiện đầu tiên về các phép cộng tuyến. Một phép cộng tuyến $g$ là một song ánh trên các điểm biến các đường thẳng lên các đường thẳng (@def:pmap-collineation). Các đường thẳng khác nhau có các ảnh khác nhau, nên $g$ cũng hoán vị $v$ đường thẳng.

::: corollary cor:fnpl-orbits (Số điểm bất động bằng số đường thẳng bất động) {lean="none: this library has not stated it yet"}
Cho $\Pi$ là một mặt phẳng hữu hạn.

1. Mỗi phép cộng tuyến của $\Pi$ có số điểm bất động bằng số đường thẳng bất động.
2. Mỗi nhóm các phép cộng tuyến của $\Pi$ có số quỹ đạo trên các điểm bằng số quỹ đạo trên các đường thẳng.
:::

::: proof
Cho $g$ là một phép cộng tuyến. Cho $S$ là ma trận cỡ $v \times v$ với $S_{kj} = 1$ nếu $P_k = g(P_j)$ và $S_{kj} = 0$ trong trường hợp ngược lại. Cho $R$ là ma trận với $R_{ik} = 1$ nếu $L_k = g^{-1}(L_i)$ và $R_{ik} = 0$ trong trường hợp ngược lại. Cả hai đều là ma trận hoán vị. Ta tính một phần tử theo hai cách:
$$ (A S)_{ij} = A_{i k} \text{ với } P_k = g(P_j), \qquad (R A)_{ij} = A_{k j} \text{ với } L_k = g^{-1}(L_i) . $$
Phần tử thứ nhất bằng $1$ khi và chỉ khi $g(P_j) \in L_i$. Phần tử thứ hai bằng $1$ khi và chỉ khi $P_j \in g^{-1}(L_i)$, và đây là cùng một điều kiện. Vậy $R A = A S$, và $S = A^{-1} R A$ vì $A$ khả nghịch. Các ma trận đồng dạng có cùng vết. Vết của $S$ là số điểm với $g(P_j) = P_j$. Vết của $R$ là số đường thẳng với $g^{-1}(L_i) = L_i$, và đó là các đường thẳng mà $g$ cố định. Điều này chứng minh phần 1.

Với phần 2, cho $G$ là một nhóm hữu hạn các phép cộng tuyến. Theo bổ đề Burnside (@thm:act-burnside), số quỹ đạo của $G$ trên các điểm là trung bình, lấy trên $g \in G$, của số điểm bất động của $g$. Điều tương tự đúng cho các đường thẳng. Theo phần 1, hai trung bình này bằng nhau.
:::

::: example ex:fnpl-fixed (Một phép cộng tuyến của mặt phẳng cấp 2)
Trong @ex:fnpl-seven, cho $g(x) = 2x$ modulo $7$. Ánh xạ này biến $L_i = \{i, i + 1, i + 3\}$ lên $\{2i, 2i + 2, 2i + 6\}$, và đây là $L_{2i + 6}$. Vậy $g$ là một phép cộng tuyến. Phép cộng tuyến này cố định điểm $0$, và đường thẳng duy nhất mà nó cố định là $L_1 = \{1, 2, 4\}$, vì $2i + 6 \equiv i$ cho $i \equiv 1$. Nhóm sinh bởi $g$ có cấp $3$. Các quỹ đạo của nhóm này trên các điểm là $\{0\}$, $\{1, 2, 4\}$ và $\{3, 5, 6\}$. Trên các đường thẳng, các quỹ đạo là $\{L_1\}$, $\{L_0, L_6, L_4\}$ và $\{L_2, L_3, L_5\}$. Mỗi bên có ba quỹ đạo.
:::

## Phép đối cực

Một phép đối cực của một mặt phẳng $\Pi$ là một ánh xạ $\pi$ biến mỗi điểm thành một đường thẳng và mỗi đường thẳng thành một điểm, sao cho $P \in L$ khi và chỉ khi $\pi(L) \in \pi(P)$. Ngoài ra, $\pi(\pi(X)) = X$ phải đúng với mỗi điểm và mỗi đường thẳng $X$. Vậy $\pi$ là một song ánh từ các điểm lên các đường thẳng, đồng thời theo cả hai chiều, đảo ngược quan hệ liên thuộc và có cấp $2$. Một điểm $P$ là một **điểm tuyệt đối** của $\pi$ nếu $P \in \pi(P)$. Một phép đối cực của không gian xạ ảnh $\mathbf{P}^2(F)$ như trong @def:fprj-correlation, trên các điểm và các đường thẳng, là một phép đối cực theo nghĩa này, và nó có cùng các điểm tuyệt đối.

::: example ex:fnpl-standard-polarity (Phép đối cực của tích vô hướng)
Trong $\mathbf{P}^2(F)$, viết $x \cdot y = x_1 y_1 + x_2 y_2 + x_3 y_3$. Cho $\pi$ biến điểm $[x]$ thành đường thẳng $x^\perp = \{ [y] : x \cdot y = 0 \}$, và biến đường thẳng $u^\perp$ thành điểm $[u]$. Khi đó $[x] \in u^\perp$ và $[u] \in x^\perp$ là cùng một điều kiện $x \cdot u = 0$, và $\pi(\pi(X)) = X$. Vậy $\pi$ là một phép đối cực. Một điểm $[x]$ là điểm tuyệt đối khi và chỉ khi $x_1^2 + x_2^2 + x_3^2 = 0$. Trên $\mathbb{F}_3$, mỗi bình phương là $0$ hoặc $1$, nên với $x \ne 0$, tổng này bằng $0$ khi và chỉ khi cả ba $x_i$ đều khác $0$. Điều này cho bốn điểm tuyệt đối
$$ [1 : 1 : 1], \quad [1 : 1 : 2], \quad [1 : 2 : 1], \quad [1 : 2 : 2] . $$
:::

Số $4 = 3 + 1$ không phải là ngẫu nhiên. Số này bị buộc bởi các trị riêng của ma trận.

::: theorem thm:fnpl-absolute (Điểm tuyệt đối của một phép đối cực) {lean="none: this library has not stated it yet"}
Cho $\pi$ là một phép đối cực của một mặt phẳng cấp $n$, và cho $a$ là số điểm tuyệt đối của nó.

1. Nếu $n$ không phải là một số chính phương, thì $a = n + 1$.
2. Nếu $n = m^2$ với một số nguyên $m$, thì $a \equiv 1 \pmod m$. Nói riêng, $a \ne 0$.
:::

::: proof
Đánh số các điểm là $P_1, \dots, P_v$, và đặt $L_i = \pi(P_i)$. Khi đó $A_{ij} = 1$ nghĩa là $P_j \in \pi(P_i)$. Áp dụng $\pi$: điều này tương đương với $P_i = \pi(\pi(P_i)) \in \pi(P_j)$, nên $A_{ij} = A_{ji}$. Vậy $A$ đối xứng. Phần tử trên đường chéo $A_{ii}$ của nó bằng $1$ khi và chỉ khi $P_i$ là điểm tuyệt đối, nên $\operatorname{tr} A = a$.

Theo @thm:spectral-real, có một ma trận trực giao $Q$ và một ma trận đường chéo $\Lambda$ với $A = Q \Lambda Q^{\mathsf T}$. Các cột $q_1, \dots, q_v$ của $Q$ là một cơ sở với $A q_i = \lambda_i q_i$. Theo @prop:fnpl-matrix,
$$ Q \Lambda^2 Q^{\mathsf T} = A^2 = A A^{\mathsf T} = n I + J . $$
Trong chứng minh của @prop:fnpl-matrix, ma trận $n I + J$ có trị riêng $(n + 1)^2$ với các vectơ riêng $c \mathbf{1}$, và trị riêng $n$ trên các vectơ có tổng $0$. Vậy mỗi $\lambda_i^2$ là $(n + 1)^2$ hoặc $n$. Vì $n I + J$ có dạng chéo trong cơ sở $q_1, \dots, q_v$, các vectơ riêng ứng với $(n + 1)^2$ được sinh bởi các $q_i$ với $\lambda_i^2 = (n + 1)^2$. Các vectơ riêng này tạo thành đường thẳng gồm các bội của $\mathbf{1}$, nên có đúng một $q_i$ thuộc loại này, và $q_i$ đó là một bội của $\mathbf{1}$. Vì $A \mathbf{1} = (n + 1) \mathbf{1}$, trị riêng $\lambda_i$ của $q_i$ là $n + 1$. Mỗi trị riêng trong $v - 1 = n^2 + n$ trị riêng còn lại là $\sqrt{n}$ hoặc $-\sqrt{n}$. Giả sử $r$ trị riêng trong số đó là $\sqrt{n}$ và $s$ trị riêng là $-\sqrt{n}$. Vết của $Q \Lambda Q^{\mathsf T}$ là vết của $\Lambda Q^{\mathsf T} Q = \Lambda$, nên
$$ a = \operatorname{tr} A = n + 1 + (r - s) \sqrt{n} . $$ {#eq:fnpl-trace}

Nếu $n$ không phải là một số chính phương, thì $\sqrt{n}$ là số vô tỉ. Nếu $r \ne s$, thì @eq:fnpl-trace cho $\sqrt{n} = (a - n - 1)/(r - s)$, một số hữu tỉ. Vậy $r = s$, và $a = n + 1$. Nếu $n = m^2$, thì @eq:fnpl-trace cho $a = m^2 + 1 + (r - s) m$, và $a \equiv 1 \pmod m$. Một mặt phẳng có $n \ge 2$, nên $m \ge 2$, và $1$ không chia hết cho $m$. Vậy $a \ne 0$.
:::

Chứng minh cho nhiều hơn thế. Nếu $n$ không phải là một số chính phương, thì $r = s = n(n + 1)/2$, và mọi trị riêng của $A$ đều được biết. Nếu $n = m^2$, chứng minh chỉ cho $r - s = (a - n - 1)/m$, và đây là độ tự do trong một cấp chính phương.

Moorhouse phát biểu phần 1 dưới dạng Định lý 10.10 trong các bài giảng của ông [@moorhouse2007]. Ông thêm một sự kiện về vị trí của $n + 1$ điểm đó. Các điểm này tạo thành một đường thẳng nếu $n$ chẵn. Nếu $n$ lẻ, các điểm này tạo thành một oval, tức là một tập gồm $n + 1$ điểm không có ba điểm nào cùng nằm trên một đường thẳng (@def:fnpl-arc). @exr:fnpl-polarity-odd và @exr:fnpl-polarity-even chứng minh sự kiện này. Alexeev và Mixon đưa ra các bước của chứng minh này và ghi công các bước đó cho hai bài báo của Baer, năm 1945 và năm 1946 [@alexeevmixon2025, Section 5].

::: example ex:fnpl-absolute-counts (Điểm tuyệt đối trong các cấp chính phương)
Với $q = 4$, phép đối cực của @ex:fnpl-standard-polarity có các điểm tuyệt đối với $x_1^2 + x_2^2 + x_3^2 = (x_1 + x_2 + x_3)^2 = 0$, vì $1 + 1 = 0$. Đó là $5$ điểm của đường thẳng $x_1 + x_2 + x_3 = 0$, và $5 \equiv 1 \pmod 2$. Bây giờ cho $q = s^2$, và cho $\pi$ biến điểm $[x]$ thành đường thẳng có tọa độ $(x_1^s, x_2^s, x_3^s)$, và biến đường thẳng có tọa độ $u$ thành điểm $[u_1^s : u_2^s : u_3^s]$. Vì $(y + z)^s = y^s + z^s$ và $x^{s^2} = x$ trong $\mathbb{F}_q$, đây cũng là một phép đối cực. Chương trình đếm các điểm tuyệt đối của phép đối cực này: $9$ với $q = 4$ và $28$ với $q = 9$. Cả hai số đều lớn hơn một bội của $s$ đúng $1$ đơn vị, và @exr:fnpl-unital giải thích các số $9 = 2^3 + 1$ và $28 = 3^3 + 1$.
:::

::: check chk:fnpl-matrix
1. Hãy nêu các trị riêng của $A A^{\mathsf T}$ cho một mặt phẳng cấp $3$, cùng với bội của chúng.
2. Một phép cộng tuyến của một mặt phẳng cấp $4$ cố định đúng $5$ điểm. Phép cộng tuyến này cố định bao nhiêu đường thẳng?
3. Một phép đối cực của một mặt phẳng cấp $5$ có bao nhiêu điểm tuyệt đối? Của một mặt phẳng cấp $7$ thì sao?
:::
