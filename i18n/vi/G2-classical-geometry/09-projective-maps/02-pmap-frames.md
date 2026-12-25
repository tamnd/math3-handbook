---
title: Mục tiêu xạ ảnh và định lý cơ bản
source: content/G2-classical-geometry/09-projective-maps/02-pmap-frames.md
source_hash: "5e76a91c"
translator: agent
reviewed_by: ""
---

Một ánh xạ tuyến tính của $F^{n+1}$ được xác định bởi ảnh của $n + 1$ vectơ cơ sở. Một ánh xạ xạ ảnh chỉ thấy các điểm $[v_i]$, không thấy các vectơ, nên nó cần thêm một điểm.

::: definition def:pmap-frame (Mục tiêu xạ ảnh)
Một **mục tiêu xạ ảnh** của $\mathbf{P}^n(F)$ là một danh sách gồm $n + 2$ điểm sao cho mọi $n + 1$ điểm trong đó đều được sinh bởi các vectơ độc lập tuyến tính. Trong $\mathbf{P}^2(F)$, một mục tiêu là một danh sách gồm bốn điểm, không có ba điểm nào nằm trên một đường thẳng. Mục tiêu chuẩn là $[e_1], \dots, [e_{n+1}], [e_1 + \dots + e_{n+1}]$.
:::

::: lean def:pmap-frame
:::

::: theorem thm:pmap-frame (Mục tiêu xác định ánh xạ xạ ảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $P_1, \dots, P_{n+2}$ và $Q_1, \dots, Q_{n+2}$ là hai mục tiêu xạ ảnh của $\mathbf{P}^n(F)$. Có đúng một phép biến đổi xạ ảnh $f$ với $f(P_i) = Q_i$ với mọi $i$.
:::

::: proof
Chọn các vectơ $v_i$ với $P_i = [v_i]$. Các vectơ $v_1, \dots, v_{n+1}$ tạo thành một cơ sở, nên $v_{n+2} = a_1 v_1 + \dots + a_{n+1} v_{n+1}$. Mỗi $a_i$ đều khác không: nếu $a_j = 0$, thì $v_{n+2}$ và các $v_i$ với $i \ne j, n + 2$ là $n + 1$ vectơ phụ thuộc của mục tiêu. Thay $v_i$ bởi $a_i v_i$. Việc này không làm thay đổi các điểm, và bây giờ
$$v_{n+2} = v_1 + \dots + v_{n+1}.$$
Tương tự, chọn $w_i$ với $Q_i = [w_i]$ và $w_{n+2} = w_1 + \dots + w_{n+1}$. Cho $A$ là ánh xạ tuyến tính với $Av_i = w_i$ với $i \le n + 1$. Khi đó $Av_{n+2} = w_{n+2}$, nên $f_A$ biến mỗi $P_i$ thành $Q_i$.

Cho $f_B$ là một ánh xạ thứ hai như vậy. Khi đó $Bv_i = c_i w_i$ với $i \le n + 1$, và $Bv_{n+2} = c\, w_{n+2}$, với các $c_i$ và $c$ khác không. Áp dụng $B$ vào $v_{n+2} = \sum v_i$:
$$c_1 w_1 + \dots + c_{n+1} w_{n+1} = c\, w_1 + \dots + c\, w_{n+1}.$$
Các $w_i$ độc lập, nên mỗi $c_i = c$, và $B = cA$. Theo @prop:pmap-pgl-kernel, $f_B = f_A$.
:::

Chứng minh này cũng là một thuật toán. Để đưa mục tiêu chuẩn của $\mathbf{P}^2(F)$ đến $Q_1, \dots, Q_4$, ta giải $w_4 = a_1 w_1 + a_2 w_2 + a_3 w_3$ và lấy ma trận có các cột $a_1 w_1$, $a_2 w_2$, $a_3 w_3$. Để đưa một mục tiêu đến một mục tiêu khác, ta đi ngược về mục tiêu chuẩn rồi đi tới. @sec:pmap-compute làm việc này bằng chương trình.

::: example ex:pmap-frame-matrix (Một ánh xạ từ mục tiêu chuẩn)
Đưa mục tiêu chuẩn đến $Q_1 = [1 : 0 : 1]$, $Q_2 = [0 : 1 : 1]$, $Q_3 = [0 : 0 : 1]$, $Q_4 = [1 : 1 : 3]$. Giải $(1, 1, 3) = a_1(1, 0, 1) + a_2(0, 1, 1) + a_3(0, 0, 1)$: khi đó $a_1 = 1$, $a_2 = 1$ và $a_3 = 1$. Ma trận là
$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix}.$$
Trong bản đồ $z \ne 0$, nó biến $(x, y)$ thành $(x, y) / (x + y + 1)$. Hình vuông đơn vị đi đến tứ giác có các đỉnh $(0, 0)$, $(1/2, 0)$, $(1/3, 1/3)$ và $(0, 1/2)$.
:::

Nhóm $\mathrm{PGL}_3(F)$ tác động trên các mục tiêu có thứ tự của $\mathbf{P}^2(F)$, và @thm:pmap-frame nói rằng với mỗi mục tiêu có đúng một phần tử của nhóm đưa mục tiêu chuẩn đến nó. Vậy số mục tiêu có thứ tự bằng số phần tử của $\mathrm{PGL}_3(F)$. Trên $\mathbb{F}_q$, cả hai số đều bằng $q^3(q^3 - 1)(q^2 - 1)$ (@exr:pmap-pgl-count).

## Định lý cơ bản

Trên các số thực, giữ nguyên đường thẳng là đủ để là ánh xạ xạ ảnh.

::: theorem thm:pmap-fundamental (Định lý cơ bản của hình học xạ ảnh thực) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mọi phép cộng tuyến của $\mathbb{RP}^2$ đều là một phép biến đổi xạ ảnh.
:::

::: proof
Cho $f$ là một phép cộng tuyến, và cho $\ell_\infty$ là đường thẳng $z = 0$. Đường thẳng $f(\ell_\infty)$ là ảnh của $\ell_\infty$ qua một phép biến đổi xạ ảnh $g$ nào đó, vì $\mathrm{PGL}_3(\mathbb{R})$ đưa một đường thẳng bất kỳ đến một đường thẳng bất kỳ khác (chọn các mục tiêu chứa hai điểm của mỗi đường thẳng). Vậy $h = g^{-1} \circ f$ là một phép cộng tuyến biến $\ell_\infty$ thành chính nó.

Khi đó $h$ biến phần bù của $\ell_\infty$, tức là bản đồ $\mathbb{R}^2$, thành chính nó. Một đường thẳng của $\mathbb{R}^2$ là một đường thẳng xạ ảnh khác $\ell_\infty$, bỏ đi điểm ở vô cực của nó. Vậy $h$ biến các đường thẳng của $\mathbb{R}^2$ thành các đường thẳng của $\mathbb{R}^2$. Theo định lý cơ bản của hình học afin (@thm:afg-fundamental), $h$ trùng trên $\mathbb{R}^2$ với một ánh xạ afin $a$. Theo @prop:pmap-affine-maps, $a$ là một phép biến đổi xạ ảnh.

Phép cộng tuyến $k = a^{-1} \circ h$ giữ cố định mỗi điểm của $\mathbb{R}^2$ và biến $\ell_\infty$ thành chính nó. Cho $P$ là một điểm của $\ell_\infty$, và cho $m$ là một đường thẳng qua $P$ khác $\ell_\infty$. Đường thẳng $m$ có hai điểm $X$ và $Y$ trong $\mathbb{R}^2$, được $k$ giữ cố định, nên $k(m) = m$. Khi đó $k(P) = k(m \cap \ell_\infty) = m \cap \ell_\infty = P$. Vậy $k$ là ánh xạ đồng nhất, và $f = g \circ a$ là ánh xạ xạ ảnh.
:::

Định lý không còn đúng trên $\mathbb{C}$, như ánh xạ liên hợp của @sec:pmap-transformations cho thấy. Phát biểu tổng quát cần đến các tự đẳng cấu của trường: các song ánh $\sigma \colon F \to F$ với $\sigma(a + b) = \sigma(a) + \sigma(b)$ và $\sigma(ab) = \sigma(a)\sigma(b)$.

::: remark rem:pmap-semilinear (Phép cộng tuyến trên các trường khác)
Cho $F$ là một trường. Mọi phép cộng tuyến của $\mathbf{P}^2(F)$ đều có dạng $[v] \mapsto [A\sigma(v)]$, trong đó $A$ là một ma trận khả nghịch và $\sigma$ là một tự đẳng cấu của $F$ áp dụng vào từng tọa độ [@artin1957]. Trường $\mathbb{R}$ không có tự đẳng cấu nào khác ánh xạ đồng nhất, và $\mathbb{F}_p$ cũng vậy. Vậy trên các trường này mọi phép cộng tuyến đều là ánh xạ xạ ảnh. Trường $\mathbb{C}$ có phép liên hợp, và $\mathbb{F}_{p^k}$ với $k \ge 2$ có ánh xạ $x \mapsto x^p$.
:::

::: check chk:pmap-frames
1. Các điểm $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[0 : 0 : 1]$ có tạo thành một mục tiêu xạ ảnh không?
2. Tìm ma trận đưa mục tiêu chuẩn đến $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 2 : 3]$.
3. Trong chứng minh của @thm:pmap-fundamental, vì sao đường thẳng $f(\ell_\infty)$ không thể là một tập điểm không phải là đường thẳng?
:::
