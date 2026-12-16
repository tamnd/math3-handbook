---
title: Bài tập
source: content/A4-rings/09-pid-modules/exercises.md
source_hash: "89d24da5"
translator: agent
reviewed_by: ""
---

::: exercise exr:snf-two-by-two {level=1}
Tìm dạng chuẩn Smith trên $\mathbb{Z}$ của mỗi ma trận, và nhóm $\mathbb{Z}^2 / N$, trong đó $N$ sinh bởi các cột.

1. $\begin{pmatrix} 3 & 6 \\ 9 & 12 \end{pmatrix}$.
2. $\begin{pmatrix} 4 & 10 \\ 6 & 14 \end{pmatrix}$.
3. $\begin{pmatrix} 5 & 0 \\ 0 & 7 \end{pmatrix}$.
:::

::: exercise exr:snf-z4-z6-z9 {level=1}
Cho $G = \mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/9$.

1. Tìm các ước sơ cấp và các nhân tử bất biến của $G$.
2. $G$ có đẳng cấu với $\mathbb{Z}/12 \oplus \mathbb{Z}/18$ không?
:::

::: exercise exr:snf-order-60 {level=1}
Liệt kê các nhóm abel cấp $60$, sai khác đẳng cấu. Cho mỗi nhóm bằng các nhân tử bất biến và bằng các ước sơ cấp của nó.
:::

::: exercise exr:snf-cyclic-sums {level=1}
Môđun nào trong các môđun sau là cyclic?

1. $\mathbb{Z}/6 \oplus \mathbb{Z}/35$ và $\mathbb{Z}/6 \oplus \mathbb{Z}/9$, trên $\mathbb{Z}$.
2. $\mathbb{Q}[x]/(x^2 + 1) \oplus \mathbb{Q}[x]/(x - 1)$, trên $\mathbb{Q}[x]$.
3. $\mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1)$, trên $\mathbb{Q}[x]$.
:::

::: exercise exr:snf-order-360 {level=2}
Liệt kê các nhóm abel cấp $360$, sai khác đẳng cấu, bằng các nhân tử bất biến của chúng. Có bao nhiêu nhóm trong số đó là cyclic?
:::

::: exercise exr:snf-qx-two {level=2}
Trên $\mathbb{Q}[x]$, tìm dạng chuẩn Smith của $xI - A$ với mỗi ma trận $A$, và mô tả môđun $V_A$ như một tổng trực tiếp của các môđun cyclic.

1. $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
2. $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
3. $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$.
:::

::: exercise exr:snf-stacked-basis {level=2}
Cho $N \subseteq \mathbb{Z}^2$ sinh bởi $(3, 1)$ và $(1, 3)$. Tìm các cơ sở xếp chồng cho $N \subseteq \mathbb{Z}^2$, kiểm tra rằng chúng đúng, và tìm $\mathbb{Z}^2 / N$.
:::

::: exercise exr:snf-z3-quotient {level=2}
Cho $N \subseteq \mathbb{Z}^3$ sinh bởi các cột của
$$ A = \begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix} . $$
Tìm các nhân tử bất biến và các ước sơ cấp của $\mathbb{Z}^3 / N$, và kiểm tra rằng cấp của nó là $|\det A|$.
:::

::: exercise exr:snf-index-p {level=2}
Cho $p$ là một số nguyên tố.

1. Chứng minh rằng một nhóm con $N$ có chỉ số $p$ trong $\mathbb{Z}^n$ chứa $p\mathbb{Z}^n$, và $\mathbb{Z}^n / N \cong \mathbb{Z}/p$.
2. Chứng minh rằng các nhóm con có chỉ số $p$ tương ứng với các không gian con có số chiều $n - 1$ của $\mathbb{F}_p^n$, và có $(p^n - 1)/(p - 1)$ nhóm con như vậy.
3. Kiểm tra số đếm này với @prop:snf-sublattice-count khi $n = 2$.
:::

::: exercise exr:snf-not-pid {level=2}
Trên $R = \mathbb{Z}[x]$, chứng minh rằng ma trận cỡ $1 \times 2$ $\begin{pmatrix} 2 & x \end{pmatrix}$ không tương đương với một ma trận $\begin{pmatrix} d & 0 \end{pmatrix}$. Vậy @thm:snf-smith không đúng trên $\mathbb{Z}[x]$.
:::

::: exercise exr:snf-subgroups-q {level=3}
1. Chứng minh rằng mọi nhóm con hữu hạn sinh của $\mathbb{Q}$ là cyclic.
2. Suy ra $\mathbb{Q}$ không hữu hạn sinh như một $\mathbb{Z}$-môđun.
3. Chứng minh rằng $\mathbb{Q}$ không có phần tử xoắn nào ngoài $0$. Giả thiết nào của @cor:snf-torsion-free không thỏa?
:::

::: exercise exr:snf-unimodular-row {level=3}
Cho $R$ là một miền iđêan chính, và cho $a_1, \dots, a_n \in R$ có ước chung lớn nhất $1$. Chứng minh rằng có một ma trận khả nghịch cỡ $n \times n$ trên $R$ có hàng đầu là $(a_1, \dots, a_n)$. Tìm một ma trận như vậy cho $(6, 10, 15)$ trên $\mathbb{Z}$.
:::

::: exercise exr:snf-hom-count {level=3}
Cho $G = \mathbb{Z}/m_1 \oplus \dots \oplus \mathbb{Z}/m_k$ và $H = \mathbb{Z}/n_1 \oplus \dots \oplus \mathbb{Z}/n_l$.

1. Chứng minh rằng số đồng cấu $G \to H$ là $\prod_{i, j} \gcd(m_i, n_j)$. Dùng @prop:modh-hom-cyclic.
2. Đếm các đồng cấu $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \to \mathbb{Z}/6 \oplus \mathbb{Z}/8$.
3. Chứng minh rằng hai nhóm abel hữu hạn $G$ và $G'$ với $|\operatorname{Hom}(\mathbb{Z}/q, G)| = |\operatorname{Hom}(\mathbb{Z}/q, G')|$ với mọi lũy thừa nguyên tố $q$ thì đẳng cấu.
:::

::: exercise exr:snf-sublattice-count {level=3}
Cho $n \geq 1$.

1. Chứng minh rằng các nhóm con $N$ của $\mathbb{Z}^2$ với $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$ là hạt nhân của các toàn cấu $\mathbb{Z}^2 \to \mathbb{Z}/n$, và hai ánh xạ như vậy có cùng hạt nhân khi và chỉ khi chúng sai khác một tự đẳng cấu của $\mathbb{Z}/n$.
2. Chứng minh rằng có $n^2 \prod_{p \mid n} (1 - 1/p^2)$ toàn cấu $\mathbb{Z}^2 \to \mathbb{Z}/n$.
3. Suy ra số các nhóm con này là $n \prod_{p \mid n} (1 + 1/p)$, và kiểm tra điều đó khi $n = 4$ với @ex:snf-index-four.
:::

::: exercise exr:snf-smith1861 {level=4 source=smith1861}
Bài báo của Smith [@smith1861] làm việc với một ma trận chữ nhật các số nguyên. Tìm chỗ bài báo định nghĩa các bất biến của ma trận bằng các ước chung lớn nhất của các định thức con, và chỗ nó chứng minh rằng một ma trận có thể đưa về dạng đường chéo. So sánh các phát biểu với @thm:snf-smith và @prop:snf-minors. Chứng minh của Smith dùng những bước nào của chứng minh @thm:snf-smith?
:::

::: exercise exr:snf-frobenius1879 {level=4 source=frobenius1879}
Frobenius [@frobenius1879] xét chung các ma trận số nguyên và các ma trận đa thức. Tìm tên ông dùng cho các nhân tử bất biến, và chứng minh của ông rằng hai ma trận cùng cỡ tương đương khi và chỉ khi chúng có cùng các nhân tử bất biến. So sánh nó với chứng minh của @thm:snf-uniqueness, vốn dùng môđun thay cho ma trận.
:::

::: exercise exr:snf-kaplansky1949 {level=4 source=kaplansky1949}
Kaplansky [@kaplansky1949] gọi một vành giao hoán $R$ là một *vành ước sơ cấp* khi mọi ma trận trên $R$ tương đương với một ma trận đường chéo có các phần tử trên đường chéo lần lượt chia hết cho nhau.

1. Đọc định nghĩa trong bài báo, và kiểm tra rằng một miền iđêan chính là một vành ước sơ cấp.
2. Một miền là một *miền Bézout* khi mỗi iđêan có hai phần tử sinh là iđêan chính. Chứng minh rằng một miền ước sơ cấp là một miền Bézout. Dùng ma trận $\begin{pmatrix} a & b \end{pmatrix}$.
:::

::: exercise exr:snf-compute {level=2 compute=true}
Dùng gói `examples/A4/smith`.

1. Tìm dạng chuẩn Smith của ma trận $G$ cỡ $6 \times 6$ với các phần tử $\gcd(i, j)$. Kiểm tra rằng tích các nhân tử bất biến là $\det G = \varphi(1)\varphi(2)\cdots\varphi(6) = 32$, trong đó $\varphi$ là hàm Euler.
2. Làm tương tự cho ma trận cỡ $8 \times 8$, và so sánh.
3. Chọn ngẫu nhiên các ma trận cỡ $2 \times 2$ với các phần tử từ $-10$ đến $10$, và giữ lại các ma trận có $\det A \neq 0$. Ước lượng tỉ lệ các ma trận mà $\mathbb{Z}^2 / A\mathbb{Z}^2$ là cyclic. So sánh nó với $1/\zeta(4) = 90/\pi^4 \approx 0.924$, mật độ của các bộ bốn số nguyên có ước chung lớn nhất $1$.
:::

## Cùng trao đổi

- Định lý cấu trúc có hai dạng, theo nhân tử bất biến và theo ước sơ cấp. Thảo luận với một người bạn xem dạng nào giúp đếm các nhóm có một cấp cho trước dễ hơn, và dạng nào giúp đọc ra số phần tử sinh ít nhất dễ hơn.
- Chứng minh của @thm:snf-smith chỉ cần mỗi cặp phần tử có một ước chung lớn nhất là một tổ hợp của chúng. Trao đổi với một người bạn về chỗ chứng minh sẽ hỏng trên $\mathbb{Z}[x]$, và vì sao cần độ dài $\ell(a)$.
- Trên một trường, mọi môđun đều tự do, và định lý cấu trúc chỉ nói rằng một không gian vectơ có số chiều. Giải thích cho một người bạn định lý cho thông tin mới gì trên $\mathbb{Z}$, và cho gì trên $F[x]$.
- Một dự án nhỏ: với mỗi $n$ đến $200$, đếm các nhóm abel cấp $n$, và tìm $n$ có nhiều nhóm nhất.
