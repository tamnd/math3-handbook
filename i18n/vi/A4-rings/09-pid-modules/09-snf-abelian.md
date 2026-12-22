---
title: Lại nói về nhóm abel
source: content/A4-rings/09-pid-modules/09-snf-abelian.md
source_hash: "5328b38b"
translator: agent
reviewed_by: ""
---

Lấy $R = \mathbb{Z}$. Một môđun trên $\mathbb{Z}$ là một nhóm abel (@prop:modh-abelian-z), nên các kết quả của chương này trở thành các kết quả của A3.

::: corollary cor:snf-abelian-groups (Nhóm abel hữu hạn sinh)
1. Một nhóm con của $\mathbb{Z}^n$ tự do với hạng không quá $n$ (@thm:fab-subgroup-free).
2. Một nhóm abel hữu hạn sinh đẳng cấu với $\mathbb{Z}^s \oplus \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$ với các số nguyên $1 < d_1 \mid d_2 \mid \dots \mid d_t$, và $s$ cùng các $d_i$ được xác định bởi nhóm (@thm:fab-structure và @thm:fab-uniqueness).
3. Nó cũng đẳng cấu với $\mathbb{Z}^s$ cộng một tổng trực tiếp của các nhóm cyclic có cấp là lũy thừa nguyên tố, và các cấp này được xác định bởi nhóm, tính cả số lần lặp lại.
:::

::: proof
Đây là @thm:snf-submodule-free, @thm:snf-structure, @thm:snf-uniqueness và @thm:snf-elementary với $R = \mathbb{Z}$. Các phần tử khả nghịch của $\mathbb{Z}$ là $\pm 1$, nên ta có thể lấy mỗi $d_i$ dương, và khi đó nó duy nhất.
:::

Các chứng minh trong A3 và ở đây chạy cùng một thuật toán. A3 rút gọn một ma trận trên $\mathbb{Z}$ bằng phép chia có dư, và cỡ $|a|$ của một phần tử giảm sau mỗi bước. Ở đây một bước Bézout thay cho phép chia, và độ dài $\ell(a)$ giảm. Vậy các chứng minh của chương này đúng cho mọi miền iđêan chính, kể cả các vành như $\mathbb{Z}[(1 + \sqrt{-19})/2]$ không có phép chia có dư. Với $R = F[x]$, chương này cho các dạng chính tắc của A2, là chủ đề của Chương 10.

Định lý cấu trúc cũng đếm được nhiều thứ. Một nhóm con $N$ có chỉ số $n$ trong $\mathbb{Z}^2$ là một dàn, và thương $\mathbb{Z}^2 / N$ là một nhóm cấp $n$. Theo @cor:snf-cyclic-test, thương là cyclic khi và chỉ khi $d_1 = 1$, tức là khi các phần tử của một ma trận của một cơ sở của $N$ có ước chung lớn nhất $1$.

::: proposition prop:snf-sublattice-count (Nhóm con có chỉ số hữu hạn trong mặt phẳng)
Với mỗi $n \geq 1$, các nhóm con có chỉ số $n$ trong $\mathbb{Z}^2$ là các nhóm con sinh bởi $(a, b)$ và $(0, d)$ với $ad = n$ và $0 \leq b < d$, mỗi nhóm con xuất hiện một lần. Vậy có $\sigma(n) = \sum_{d \mid n} d$ nhóm con như vậy. Thương cho một nhóm con như vậy là cyclic khi và chỉ khi $\gcd(a, b, d) = 1$.
:::

::: proof
Cho $N$ có chỉ số $n$. Khi đó $n \mathbb{Z}^2 \subseteq N$, vì $n$ triệt tiêu thương. Các vectơ của $N$ có dạng $(0, y)$ tạo thành một nhóm con $0 \oplus d\mathbb{Z}$ với $d \geq 1$, vì nó chứa $(0, n)$. Các tọa độ thứ nhất của các vectơ của $N$ tạo thành một nhóm con $a\mathbb{Z}$ với $a \geq 1$. Chọn $(a, b) \in N$. Ta có thể cộng các bội của $(0, d)$, nên có đúng một vectơ như vậy với $0 \leq b < d$.

Cho $(x, y) \in N$. Khi đó $x = ka$ với một số nguyên $k$ nào đó, và $(x, y) - k(a, b) = (0, y - kb)$ nằm trong $N$, nên nó là một bội của $(0, d)$. Vậy $(a, b)$ và $(0, d)$ sinh ra $N$. Ma trận $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ có định thức $ad$, nên chỉ số là $ad$ theo @prop:fab-index-det, và $ad = n$. Các số $a$, $d$ và $b$ được xác định bởi $N$, nên các bộ ba khác nhau cho các nhóm con khác nhau. Với mỗi ước $d$ của $n$ có $d$ cách chọn $b$, điều này cho $\sigma(n)$ nhóm con.

Thương là cyclic khi và chỉ khi $d_1 = 1$. Theo @prop:snf-minors, $d_1$ là ước chung lớn nhất của các phần tử $a$, $b$, $0$ và $d$.
:::

@fig:snf-sublattice-count cho thấy số đếm với $n \leq 40$. Với $n$ không có ước chính phương, mọi thương đều cyclic, như @cor:snf-cyclic-test dự đoán: một nhóm cấp $n$ có dạng $\mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2$ với $d_1 \mid d_2$ thì có $d_1^2 \mid n$. @exr:snf-sublattice-count chỉ ra rằng số nhóm con có thương cyclic là $n \prod_{p \mid n} (1 + 1/p)$.

::: figure fig:snf-sublattice-count {fig=a4-snf-sublattice-count width=0.95}
Số $\sigma(n)$ các nhóm con có chỉ số $n$ trong $\mathbb{Z}^2$ với $n = 1, \dots, 40$. Phần dưới của mỗi cột đếm các nhóm con có thương cyclic. Phần trên, chỉ có khi $n$ có một ước chính phương lớn hơn 1, đếm các nhóm con có thương $\mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2$ với $d_1 > 1$. Với $n = 36$, hai phần là $72$ và $19$.
:::

::: example ex:snf-index-four (Các nhóm con có chỉ số 4)
Các ước của $4$ cho $1 + 2 + 4 = 7$ nhóm con. Với $a = 4$, $d = 1$: nhóm con sinh bởi $(4, 0), (0, 1)$. Với $a = 2$, $d = 2$: $(2, 0), (0, 2)$ và $(2, 1), (0, 2)$. Với $a = 1$, $d = 4$: $(1, b), (0, 4)$ với $b = 0, 1, 2, 3$. Chỉ có $2\mathbb{Z}^2$, sinh bởi $(2, 0)$ và $(0, 2)$, có $\gcd(a, b, d) = 2$. Thương của nó là $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. Sáu thương còn lại là $\mathbb{Z}/4$.
:::

::: check chk:snf-abelian
1. Có bao nhiêu nhóm abel cấp $72$, sai khác đẳng cấu?
2. $\mathbb{Z}^2$ có bao nhiêu nhóm con có chỉ số $6$, và mọi thương có cyclic không?
3. Nhóm con sinh bởi $(2, 2)$ và $(0, 4)$ có phải là một trong các nhóm con của @prop:snf-sublattice-count không? Thương của nó là gì?
:::
