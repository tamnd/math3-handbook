---
title: Bài tập
source: content/G1-topology/01-spaces-and-bases/exercises.md
source_hash: "65da3043"
translator: agent
reviewed_by: ""
---

::: exercise exr:tsp-five-families {level=1}
Họ nào trong các họ sau là tôpô?

1. Trên $\mathbb{R}$: $\varnothing$, $\mathbb{R}$ và các tia $(a, \infty)$.
2. Trên $\mathbb{R}$: $\varnothing$, $\mathbb{R}$ và các tia $[a, \infty)$.
3. Trên $\mathbb{N}$: $\varnothing$ và các tập chứa $0$.
4. Trên $\mathbb{N}$: $\mathbb{N}$ và các tập hữu hạn.
5. Trên $\mathbb{Z}$: các tập $U$ sao cho $-n \in U$ với mỗi $n \in U$.
:::

::: exercise exr:tsp-two-points {level=1}
Liệt kê các tôpô trên tập $\{a, b\}$. Tôpô nào trong số đó khả mêtric?
:::

::: exercise exr:tsp-cofinite-closure {level=1}
Cho $\mathbb{Z}$ tôpô đối hữu hạn. Tìm bao đóng, phần trong và biên của tập các số chẵn, của $\{0, 1, 2\}$ và của $\mathbb{Z} \setminus \{0\}$.
:::

::: exercise exr:tsp-order-nat {level=1}
1. Chứng tỏ rằng tôpô thứ tự trên $\mathbb{N}$ là rời rạc.
2. Cho $[0, \omega] = \mathbb{N} \cup \{\omega\}$, với $n < \omega$ với mỗi $n \in \mathbb{N}$, cùng tôpô thứ tự của nó. Chứng tỏ rằng mỗi $\{n\}$ là mở, rằng $\{\omega\}$ không mở, và rằng $n \to \omega$.
:::

::: exercise exr:tsp-closure-union {level=2}
Cho $X$ là một không gian tôpô.

1. Chứng minh $\overline{A \cup B} = \overline{A} \cup \overline{B}$ bằng @prop:tsp-closure-limit-points.
2. Chứng tỏ rằng với một họ vô hạn, bao đóng của hợp chứa hợp của các bao đóng, và tìm một ví dụ trong $\mathbb{R}$ mà hai tập này khác nhau.
3. Chứng tỏ rằng $\overline{A \cap B} \subseteq \overline{A} \cap \overline{B}$, và tìm một ví dụ mà hai tập này khác nhau.
:::

::: exercise exr:tsp-cofinite-sequences {level=2}
Cho $\mathbb{N}$ tôpô đối hữu hạn.

1. Chứng tỏ rằng một dãy trong đó không có giá trị nào xuất hiện vô hạn lần thì hội tụ tới mọi điểm.
2. Tìm các giới hạn của dãy $0, 1, 0, 2, 0, 3, \dots$.
:::

::: exercise exr:tsp-product-order {level=2}
Cho $\mathcal{B}$ là một cơ sở trên $X$ và $\mathcal{C}$ là một cơ sở trên $Y$.

1. Chứng tỏ rằng các tập $B \times C$ với $B \in \mathcal{B}$ và $C \in \mathcal{C}$ tạo thành một cơ sở trên $X \times Y$.
2. Với các khoảng mở làm $\mathcal{B}$ và $\mathcal{C}$, chứng tỏ rằng cơ sở này sinh ra tôpô chuẩn của $\mathbb{R}^2$.
:::

::: exercise exr:tsp-sorgenfrey {level=2}
1. Chứng tỏ rằng $[a, b)$ đóng trong $\mathbb{R}_{\ell}$, nên $\mathbb{R}_{\ell}$ là hợp của hai tập mở khác rỗng rời nhau $(-\infty, 0)$ và $[0, \infty)$.
2. Chứng tỏ rằng $1/n \to 0$ trong $\mathbb{R}_{\ell}$, và $-1/n$ không hội tụ trong $\mathbb{R}_{\ell}$.
:::

::: exercise exr:tsp-minimal-basis {level=2}
Cho $X$ là một không gian hữu hạn, với các tập mở nhỏ nhất $U_x$. Chứng tỏ rằng mỗi cơ sở của $X$ chứa mỗi $U_x$, nên các tập $U_x$ tạo thành cơ sở nhỏ nhất.
:::

::: exercise exr:tsp-interior-axioms {level=3}
Cho $i$ là một ánh xạ trên các tập con của $X$ với $i(X) = X$, $i(A) \subseteq A$, $i(i(A)) = i(A)$ và $i(A \cap B) = i(A) \cap i(B)$. Chứng tỏ rằng có đúng một tôpô trên $X$ có ánh xạ phần trong là $i$.
:::

::: exercise exr:tsp-seven {level=3}
Cho $i$ là phần trong và $c$ là bao đóng trong một không gian tôpô.

1. Chứng tỏ rằng $icic = ic$ và $cici = ci$.
2. Chứng tỏ rằng $i$ và $c$ tạo ra nhiều nhất bảy tập từ một tập $A$: $A$, $iA$, $cA$, $icA$, $ciA$, $iciA$ và $cicA$.
3. Với tập $A$ của @thm:tsp-fourteen, tìm bảy tập đó và chứng tỏ rằng chúng khác nhau.
:::

::: exercise exr:tsp-fourteen-distinct {level=3}
Chứng tỏ rằng tập $A$ của @thm:tsp-fourteen cho đúng 14 tập dưới bao đóng và phần bù.
:::

::: exercise exr:tsp-kuratowski-paper {level=4 source=kuratowski1922a}
Bài báo năm 1922 của Kuratowski lấy bốn tính chất của @def:tsp-kuratowski làm tiên đề, cho các tập điểm của không gian Euclid.

1. Từ bốn tính chất đó, chứng tỏ rằng $c$ giữ quan hệ bao hàm, và $c(A) \setminus c(B) \subseteq c(A \setminus B)$.
2. Đọc phần của bài báo về mười bốn tập, và so sánh chứng minh ở đó với chứng minh của @thm:tsp-fourteen.
:::

::: exercise exr:tsp-hausdorff-axioms {level=4 source=hausdorff1914}
Hausdorff cho mỗi điểm $x$ của một tập $X$ một họ các tập $U_x$, các lân cận của nó, với ba tiên đề. (A) Mỗi $U_x$ chứa $x$, và $x$ có ít nhất một $U_x$. (B) Hai lân cận của $x$ chứa một lân cận thứ ba của $x$. (C) Nếu $y \in U_x$, thì có một $U_y \subseteq U_x$.

1. Chứng tỏ rằng các lân cận của mọi điểm tạo thành một cơ sở trên $X$.
2. Chứng tỏ rằng trong tôpô mà chúng sinh ra, một tập $N$ là một lân cận của $x$ theo nghĩa của @def:tsp-neighbourhood đúng khi nó chứa một $U_x$ nào đó.
3. Tiên đề thứ tư (D) của Hausdorff đòi hỏi hai điểm có các lân cận rời nhau. Tìm một không gian của chương này không thỏa tiên đề đó.
:::

::: exercise exr:tsp-count-compute {level=2 compute=true}
Dùng chương trình của @alg:tsp-count và @alg:tsp-orbit.

1. Đếm các tôpô trên $n \le 6$ điểm, và so sánh với @fig:tsp-count.
2. Đếm các tôpô trong đó các tập $U_x$ đôi một khác nhau. Chứng tỏ rằng chúng tương ứng với các thứ tự bộ phận trên $n$ điểm.
3. Với mỗi $n \le 6$, tìm quỹ đạo lớn nhất của một tập dưới bao đóng và phần bù.
4. Tìm một không gian trên bảy điểm và một tập trong đó có quỹ đạo gồm 14 tập.
:::

::: exercise exr:tsp-lean {level=2 lean=true}
Trong Mathlib, `IsOpen s` nói rằng một tập `s` là mở, `nhds x` là họ các lân cận của `x`, và `closure s` là bao đóng. Hãy chứng minh trong Lean rằng một tập là mở đúng khi nó là một lân cận của mỗi điểm của nó, và $\overline{A \cup B} = \overline{A} \cup \overline{B}$.
:::

::: lean exr:tsp-lean
:::
