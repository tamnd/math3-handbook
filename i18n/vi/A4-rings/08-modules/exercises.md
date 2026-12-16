---
title: Bài tập
source: content/A4-rings/08-modules/exercises.md
source_hash: "d0b0e9b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:modh-modules-or-not {level=1}
Cái nào dưới đây là môđun? Nêu lý do cho từng câu trả lời.

1. $\mathbb{R}$ trên $\mathbb{Q}$, với phép nhân của $\mathbb{R}$.
2. $\mathbb{Z}$ trên $\mathbb{Q}$, với phép nhân của $\mathbb{Q}$.
3. $\mathbb{Z}/2$ trên $\mathbb{Z}/4$, với $(a + 4\mathbb{Z})(b + 2\mathbb{Z}) = ab + 2\mathbb{Z}$.
4. $\mathbb{Z}/4$ trên $\mathbb{Z}/2$, với $(a + 2\mathbb{Z})(b + 4\mathbb{Z}) = ab + 4\mathbb{Z}$.
:::

::: exercise exr:modh-submodules-z12 {level=1}
1. Liệt kê các môđun con của $\mathbb{Z}/12$ như một $\mathbb{Z}$-môđun, và vẽ chúng theo thứ tự bao hàm.
2. Liệt kê các môđun con của $\mathbb{Z}/12$ như một $\mathbb{Z}/12$-môđun. So sánh với phần 1.
3. Môđun con nào trong số đó là cyclic?
:::

::: exercise exr:modh-is-hom {level=1}
Ánh xạ nào dưới đây là đồng cấu môđun?

1. $\mathbb{Z}^2 \to \mathbb{Z}$, $(a, b) \mapsto 2a - b$, trên $\mathbb{Z}$.
2. $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto n^2$, trên $\mathbb{Z}$.
3. $\mathbb{Z}/6 \to \mathbb{Z}/3$, $x \mapsto x$ modulo $3$, trên $\mathbb{Z}$.
4. $V_T \to V_T$, $v \mapsto -v$, và $V_T \to V_T$, $(a, b) \mapsto (a, 0)$, trên $\mathbb{R}[x]$, trong đó $T$ là phép quay của @ex:modh-rotation.
:::

::: exercise exr:modh-presentation-z2-z {level=1}
1. Viết các ma trận biểu diễn của $\mathbb{Z}/2 \oplus \mathbb{Z}$, của $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ và của $\mathbb{Z}^3$.
2. Ma trận $\begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}$ biểu diễn môđun nào trên $\mathbb{Z}$?
:::

::: exercise exr:modh-hom-zm-zn {level=2}
1. Tìm $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/12, \mathbb{Z}/18)$ và $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/5, \mathbb{Z}/7)$, và liệt kê các giá trị tại $1$.
2. Chứng minh rằng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}, M) \cong M$ với mọi nhóm abel $M$, và $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/n, \mathbb{Z}) = 0$ với $n \geq 1$.
3. Chứng minh rằng $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Q}, \mathbb{Z}) = 0$.
:::

::: exercise exr:modh-ideal-free {level=2}
Cho $R$ là một miền nguyên và $I$ là một iđêan khác không của $R$, xem như một $R$-môđun.

1. Chứng minh rằng hai phần tử bất kỳ của $I$ phụ thuộc tuyến tính.
2. Chứng minh rằng $I$ tự do khi và chỉ khi nó là iđêan chính.
3. Chứng minh rằng iđêan $(2, x)$ của $\mathbb{Z}[x]$ không phải là một $\mathbb{Z}[x]$-môđun tự do.
:::

::: exercise exr:modh-q-not-free {level=2}
1. Chứng minh rằng $\mathbb{Q}$ không hữu hạn sinh như một $\mathbb{Z}$-môđun. Gợi ý: một tập hữu hạn các phân số có một mẫu số chung.
2. Chứng minh rằng $\mathbb{Z}[\tfrac12] = \{a / 2^k : a \in \mathbb{Z}, k \geq 0\}$ không xoắn trên $\mathbb{Z}$, nhưng không tự do.
:::

::: exercise exr:modh-torsion-quotient {level=2}
Cho $M = \mathbb{Z}^2 / \mathbb{Z}(2, 4)$.

1. Chứng minh rằng lớp của $(1, 2)$ là một phần tử xoắn khác không của $M$.
2. Tìm $M_{\mathrm{tors}}$ và $M / M_{\mathrm{tors}}$.
3. Chứng minh rằng $M \cong \mathbb{Z}/2 \oplus \mathbb{Z}$. Gợi ý: đổi cơ sở của $\mathbb{Z}^2$ thành $(1, 2), (0, 1)$.
:::

::: exercise exr:modh-invariant-subspaces {level=2}
1. Chứng minh rằng các môđun con của $V_T$ là các không gian con $W$ với $T(W) \subseteq W$.
2. Tìm mọi môđun con của $V_T$ với $T = \operatorname{diag}(1, 2)$ trên $\mathbb{R}^2$, và với $T(a, b) = (b, 0)$.
3. Chứng minh rằng $V_T$ với phép quay của @ex:modh-rotation là cyclic, sinh bởi bất kỳ vectơ khác không nào, và nó đẳng cấu với $\mathbb{R}[x]/(x^2 + 1)$.
:::

::: exercise exr:modh-cokernel {level=2}
Tìm hạt nhân, ảnh và đối hạt nhân của các ánh xạ $\mathbb{Z}^2 \to \mathbb{Z}^2$ cho bởi
$$ A = \begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix} \quad\text{và}\quad B = \begin{pmatrix} 2 & 0 \\ 0 & 4 \end{pmatrix} . $$
:::

::: exercise exr:modh-isomorphism-proof {level=3}
1. Chứng minh định lý đẳng cấu thứ nhất cho môđun từ các định nghĩa, không dựa vào A3: chứng minh rằng $\bar\varphi$ được xác định tốt, là một đồng cấu, đơn ánh và toàn ánh lên ảnh của nó.
2. Dùng định lý đẳng cấu thứ hai để chứng minh rằng $(4\mathbb{Z} + 6\mathbb{Z})/6\mathbb{Z} \cong \mathbb{Z}/3$.
3. Cho $N \subseteq L \subseteq M$ là các môđun con. Chứng minh rằng nếu $N$ là một hạng tử trực tiếp của $M$, thì $N$ là một hạng tử trực tiếp của $L$. Chiều ngược lại có đúng không?
:::

::: exercise exr:modh-rank-proof {level=3}
Cho $R$ là một vành giao hoán khác không.

1. Chứng minh rằng nếu có một đồng cấu toàn ánh $R^m \to R^n$, thì $m \geq n$.
2. Suy ra rằng một môđun tự do hạng $n$ không thể sinh ra bởi ít hơn $n$ phần tử.
3. Chứng minh của @thm:modh-rank dùng $R \neq 0$ ở đâu? Điều gì hỏng với vành không?
:::

::: exercise exr:modh-splitting-lemma {level=3}
Chứng minh rằng phần 2 kéo theo phần 3 trong @thm:modh-split. Cho $r: M \to N$ với $rf = \mathrm{id}_N$, và chứng minh rằng $m \mapsto (r(m), g(m))$ là một đẳng cấu $M \to N \oplus P$ có nghịch đảo $h$ thỏa các tính chất của phần 3.
:::

::: exercise exr:modh-not-finitely-generated {level=3}
Cho $F$ là một trường và $R = F[x_1, x_2, x_3, \dots]$, vành các đa thức theo đếm được biến. Mỗi đa thức chỉ dùng hữu hạn biến trong số đó.

1. Chứng minh rằng iđêan $I = (x_1, x_2, x_3, \dots)$ không hữu hạn sinh.
2. Suy ra rằng một môđun con của một môđun hữu hạn sinh không nhất thiết hữu hạn sinh.
3. Môđun $R/I$ là cyclic. Chứng minh rằng môđun các quan hệ của nó với phần tử sinh $1 + I$ là $I$, nên phần tử sinh này không cho ma trận biểu diễn nào có hữu hạn cột.
:::

::: exercise exr:modh-noether {level=4 source=noether1927}
Bài báo của Noether [@noether1927] xây dựng lý thuyết iđêan từ các tiên đề về môđun. Tìm chỗ bài báo phát biểu các định lý đẳng cấu cho môđun, và so sánh các giả thiết của nó với các giả thiết của @thm:modh-isomorphism-theorems. Sau đó viết định lý đẳng cấu thứ nhất bằng lời và ký hiệu của bài báo.
:::

::: exercise exr:modh-projective {level=4 source=dummitfoote2004}
Một $R$-môđun $P$ là *xạ ảnh* khi mọi dãy khớp ngắn $0 \to N \to M \to P \to 0$ đều chẻ ra. Đọc [@dummitfoote2004, Section 10.5], và chứng minh các khẳng định sau.

1. Mọi môđun tự do đều xạ ảnh.
2. Một môđun là xạ ảnh khi và chỉ khi nó là một hạng tử trực tiếp của một môđun tự do.
3. Với $n \geq 2$, $\mathbb{Z}/n$ không phải là một $\mathbb{Z}$-môđun xạ ảnh, nhưng nó là một $\mathbb{Z}/n$-môđun xạ ảnh. Môđun con $\{0, 2, 4\}$ của $\mathbb{Z}/6$ là một $\mathbb{Z}/6$-môđun xạ ảnh nhưng không tự do.
:::

::: exercise exr:modh-zmodule-compute {level=2 compute=true}
Dùng gói `examples/A4/zmodule`.

1. Tìm cấp của các môđun được biểu diễn bởi $\begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$, bởi $\begin{pmatrix} 2 & 4 & 6 \\ 3 & 6 & 9 \end{pmatrix}$ và bởi $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 10 \end{pmatrix}$.
2. Liệt kê các phần tử của $\mathbb{Z}^2 / A\mathbb{Z}^2$ với $A = \begin{pmatrix} 4 & 6 \\ 6 & 4 \end{pmatrix}$, và tìm cấp của lớp của $e_1$.
3. Lấy $10^5$ ma trận $2 \times 2$ ngẫu nhiên với các phần tử từ $-N$ đến $N$, với $N = 5$, $20$ và $100$. Đếm số lần môđun bằng $0$, tức là số lần $\det A = \pm 1$, và số lần nó vô hạn.
:::

## Cùng trao đổi

- Một không gian vectơ có cơ sở, và các không gian con của nó có phần bù. Một môđun trên $\mathbb{Z}$ có thể không có cả hai thứ đó. Thảo luận với một người bạn xem những chứng minh nào của A1 dùng phép chia cho một vô hướng khác không, và những chứng minh nào vẫn đúng trên $\mathbb{Z}$.
- Định lý về hạng đi từ $R$ sang một trường $R/\mathfrak{m}$. Giải thích cho một người bạn vì sao cùng ý tưởng đó không phân biệt được $\mathbb{Z}/4$ với $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ modulo $2\mathbb{Z}$, và công cụ nào khác thì làm được.
- Các ma trận đồng dạng cho các môđun đẳng cấu $V_A \cong V_B$. Trao đổi về cách điều này biến câu hỏi “$A$ và $B$ có đồng dạng không?” thành một câu hỏi về môđun.
- Một dự án nhỏ: với mỗi $n$ đến $30$, đếm các môđun con của $\mathbb{Z}/n \oplus \mathbb{Z}/n$ bằng tìm kiếm, và so sánh các số đếm với số ước của $n$.
