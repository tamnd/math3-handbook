---
title: "Bài tập"
source: content/G17-geometric-group-theory/04-hyperbolic-groups/exercises.md
source_hash: "ebb64f35"
translator: agent
reviewed_by: ""
---

::: exercise exr:hypg-cycle {level=1}
Đồ thị Cayley của $\mathbb{Z}/6$ với phần tử sinh $1$ là một đường tròn có độ dài $6$. Chứng minh rằng nó là $\delta$-hyperbolic với $\delta = \frac32$ và không với $\delta$ nào nhỏ hơn.
:::

::: exercise exr:hypg-three-words {level=1}
Cho $g = ab^2a^{-1}$, $h = aba$ và $k = ba$ trong $F(a, b)$. Tính $(g \mid h)_1$, $(h \mid k)_1$, $(g \mid k)_1$ và $(1 \mid h)_g$ từ các từ rút gọn, và kiểm tra tích đầu tiên và tích cuối cùng bằng định nghĩa.
:::

::: exercise exr:hypg-two-words {level=1}
Dùng thuật toán Dehn trong $\langle a, b, c, d \mid [a, b][c, d] \rangle$ để quyết định từ nào trong hai từ có độ dài $10$ sau đây là $1$:
$$ d\,b^{-1}c\,d\,c^{-1}d^{-1}a\,b\,a^{-1}d^{-1} , \qquad a\,b\,a^{-1}b^{-1}c\,d\,c^{-1}d\,c^{-1}d^{-1} . $$
:::

::: exercise exr:hypg-four-groups {level=1}
Trong các nhóm $\mathbb{Z}$, $\mathbb{Z} \times \mathbb{Z}/2$, $\mathbb{Z}^2$ và $F_2 \times \mathbb{Z}$, nhóm nào là nhóm hyperbolic?
:::

::: exercise exr:hypg-tree-morse {level=2}
Cho $\gamma \colon [a, b] \to T$ là một đường tựa trắc địa với các hằng số $(L, C)$ trong một cây $T$, và cho $p \in [\gamma(a), \gamma(b)]$. Chứng minh rằng với mỗi $\epsilon > 0$ có một điểm $\gamma(t)$ cách $p$ không quá $\frac12(C + \epsilon)$. Hãy chứng tỏ bằng một ví dụ rằng không thể thay $\frac12 C$ bằng một số nhỏ hơn.
:::

::: exercise exr:hypg-finite-index {level=2}
Cho $G$ là một nhóm hữu hạn sinh. Chứng minh rằng một nhóm con chỉ số hữu hạn là nhóm hyperbolic khi và chỉ khi $G$ là nhóm hyperbolic. Chứng minh điều tương tự cho một nhóm thương $G/N$ theo một nhóm con chuẩn tắc hữu hạn $N$.
:::

::: exercise exr:hypg-bs {level=2}
Cho $m, n \geq 1$. Chứng minh rằng $BS(m, n)$ không đẳng cấu với nhóm con nào của một nhóm hyperbolic. Hãy cho $a$ tác động lên $\mathbb{R}$ bởi $u \mapsto u + 1$ và $t$ bởi $u \mapsto \frac nm u$, và xét $m \neq n$ và $m = n$.
:::

::: exercise exr:hypg-index {level=2}
Chứng minh rằng $a = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}$ và $b = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ là một cơ sở của một nhóm tự do $F$. Chỉ số của $F$ trong $SL(2, \mathbb{Z})$ có hữu hạn không? Hãy xét các vectơ $(n, n + 1)$. Với $n \geq 3$, chúng nằm ngoài cả hai tập $|x| > 1.4 |y|$ và $|y| > 1.4 |x|$.
:::

::: exercise exr:hypg-fixed-points {level=3}
Cho $g$ là một phần tử cấp vô hạn của một nhóm hyperbolic $G$. Chứng minh rằng $g$ cố định đúng hai điểm của $\partial G$. Với một điểm cố định thứ ba có tia $r$ từ $1$, hãy dùng @lem:hypg-broken cho các điểm $r(s)$, $1$, $g^N$, $g^Nr(s)$.
:::

::: exercise exr:hypg-free-product {level=3}
Cho $A$ và $B$ là hai nhóm hữu hạn không tầm thường và không cùng có cấp $2$. Chứng minh rằng $A * B$ là nhóm hyperbolic và $\partial(A * B)$ là một tập Cantor.
:::

::: exercise exr:hypg-conjugacy {level=3}
Cho $G$ là $\delta$-hyperbolic, và cho $u, v \in G$ liên hợp với nhau. Đặt $c = 4\delta + 3\max(|u|, |v|)$. Chứng minh rằng $u = x^{-1}vx$ với một $x$ nào đó có độ dài nhỏ hơn số phần tử của $B(c)$. Suy ra rằng có một thuật toán quyết định hai từ bất kỳ có liên hợp với nhau trong $G$ hay không.
:::

::: exercise exr:hypg-cone-types {level=4 source=cannon1984}
Cho $G$ là $\delta$-hyperbolic đối với $S$. Kiểu nón của $g \in G$ là tập mọi $h \in G$ với $|gh| = |g| + |h|$.

1. Cho $k \geq 2\delta + 3$ là một số nguyên. Chứng minh rằng kiểu nón của $g$ được xác định bởi tập mọi $h \in B(k)$ với $|gh| < |g|$. Vậy $G$ chỉ có hữu hạn kiểu nón.
2. Cho $s_n$ là số phần tử có độ dài $n$. Chứng minh rằng $\sum_n s_nt^n$ là một hàm hữu tỉ. Với mỗi phần tử, hãy chọn một từ trắc địa, là từ đầu tiên theo thứ tự từ điển, và cho một máy có hữu hạn trạng thái đọc các từ này.
:::

::: exercise exr:hypg-octagon-constant {level=2 compute=true}
Tính hằng số của @alg:hypg-four-points cho các hình cầu $B(1)$ và $B(2)$ của nhóm hình tám cạnh với tám phép ghép cặp các cạnh làm phần tử sinh. Tìm bốn điểm cho hằng số đó. Sau đó làm như vậy với $B(3)$, hình cầu có $457$ điểm. Các con số này nói gì về cả nhóm?
:::

::: exercise exr:hypg-lean-sinh {level=2 lean=true}
Chứng minh trong Lean rằng $\sinh(\log(1 + \sqrt2)) = 1$, đẳng thức nằm sau hằng số của @prop:hypg-plane.
:::

## Cùng trao đổi

1. Hãy giải thích mà không dùng công thức vì sao một người đi bộ trong một mặt phẳng hyperbolic, nếu bắt đầu sai hướng, sẽ đến một nơi rất xa đích. Hãy so sánh với một thành phố có đường phố dạng lưới.
2. Vẽ một tam giác lớn trong một cây, trong một lưới và trong một cách lát bằng các hình tám cạnh. Điểm nào của một cạnh xa hai cạnh còn lại nhất? Khoảng cách của nó tăng thế nào khi tam giác lớn dần?
