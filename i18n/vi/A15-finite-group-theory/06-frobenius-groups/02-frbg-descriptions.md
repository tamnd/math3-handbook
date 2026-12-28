---
title: "Ba cách mô tả một nhóm Frobenius"
source: content/A15-finite-group-theory/06-frobenius-groups/02-frbg-descriptions.md
source_hash: "da545813"
translator: agent
reviewed_by: ""
---

A8 định nghĩa một [[frobenius-group|nhóm Frobenius]] qua các nhóm con của nó (@def:bpq-frobenius-group). Đó là một nhóm hữu hạn $G$ có một nhóm con $H$ sao cho $1 \ne H \ne G$ và $H \cap gHg^{-1} = 1$ với mọi $g \in G \setminus H$. Một $H$ như thế là một [[frobenius-complement|phần bù Frobenius]]. [[frobenius-kernel|Hạt nhân Frobenius]] $N$ gồm 1 và các phần tử của $G$ không nằm trong liên hợp nào của $H$. Trong chương này, hạt nhân luôn được gọi là $N$.

Có thể nhìn các nhóm này theo hai cách khác: như các nhóm hoán vị và như các tích nửa trực tiếp.

## Mệnh đề

::: proposition prop:frbg-descriptions (Nhóm con, tác động, tích nửa trực tiếp) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Cho $H$ là một nhóm con của một nhóm hữu hạn $G$ với $1 \ne H \ne G$. Các điều sau tương đương.

1. $G$ là một nhóm Frobenius với phần bù $H$.
2. $G$ tác động bắc cầu lên một tập $X$ sao cho $H$ là nhóm con ổn định của một điểm, và chỉ phần tử đơn vị giữ cố định hai điểm trở lên.
3. $G$ có một nhóm con chuẩn tắc $N$ với $G = NH$ và $N \cap H = 1$, và $hnh^{-1} \ne n$ với mọi $h \in H$ và $n \in N$ mà $h \ne 1$ và $n \ne 1$.

Nhóm con $N$ trong 3 là hạt nhân Frobenius. Trong 2, nó gồm 1 và các phần tử không có điểm bất động.
:::

::: proof
*Từ 1 suy ra 2.* Cho $X = G/H$ là tập các lớp kề, với $H$ là nhóm con ổn định của điểm $H$. Nhóm con ổn định của $xH$ là $xHx^{-1}$. Với hai điểm khác nhau $xH$ và $yH$, phần tử $g = x^{-1}y$ không nằm trong $H$. Vậy các phần tử giữ cố định cả hai điểm tạo thành nhóm $xHx^{-1} \cap yHy^{-1} = x(H \cap gHg^{-1})x^{-1} = 1$.

*Từ 2 suy ra 1.* Cho $H$ là nhóm con ổn định của $x$, và cho $g \notin H$. Khi đó $gx \ne x$, và $gHg^{-1}$ là nhóm con ổn định của $gx$. Một phần tử của $H \cap gHg^{-1}$ giữ cố định hai điểm $x$ và $gx$, nên nó bằng 1.

*Từ 1 suy ra 3.* Cho $N$ là hạt nhân Frobenius. Theo @thm:bpq-frobenius-kernel, nó là một nhóm con chuẩn tắc với $G = NH$ và $N \cap H = 1$. Cho $hnh^{-1} = n$ với $n \in N$ và $n \ne 1$. Khi đó $h = nhn^{-1}$ nằm trong $H \cap nHn^{-1}$. Vì $n \notin H$, nhóm này là tầm thường, và $h = 1$.

*Từ 3 suy ra 1.* Cho $g \in G \setminus H$. Viết $g = nh$ với $n \in N$ và $h \in H$. Khi đó $n \ne 1$ và $gHg^{-1} = nHn^{-1}$. Cho $k$ là một phần tử của $H \cap nHn^{-1}$, chẳng hạn $k = nk'n^{-1}$ với $k' \in H$. Modulo $N$, ta có $k = k'$, và $N \cap H = 1$. Vậy $k = k'$, và $k$ giao hoán với $n$. Theo 3, ta được $k = 1$.

*Hạt nhân.* Cho $N$ như trong 3. Với $g \in G$, ta có $N \cap gHg^{-1} = g(N \cap H)g^{-1} = 1$. Vậy $N$ nằm trong hạt nhân Frobenius. Cả hai tập có $|G : H|$ phần tử, theo $G = NH$ và theo phép đếm trong A8, Mục 7.6. Do đó chúng bằng nhau. Trong 2, các liên hợp của $H$ là các nhóm con ổn định của các điểm (@lem:prim-transitive). Một phần tử không nằm trong nhóm con ổn định của điểm nào khi và chỉ khi nó không có điểm bất động.
:::

Chỉ bước từ 1 đến 3 là khó, và nó dùng các đặc trưng. Nếu một nhóm được cho dưới dạng một tích nửa trực tiếp, ta thấy ngay hạt nhân, và không cần định lý nào. Cách mô tả thứ ba cũng cho ta biết cách dựng các nhóm Frobenius. Lấy một nhóm $N$ và một nhóm $H \ne 1$ gồm các tự đẳng cấu của $N$ sao cho mỗi $h \ne 1$ trong $H$ chỉ giữ cố định phần tử 1 của $N$. Khi đó $N \rtimes H$ là một nhóm Frobenius nếu $N \ne 1$ (@def:sdp-semidirect).

@fig:frbg-partition cho thấy cách mô tả thứ nhất. Nhóm là hợp rời của $\{1\}$, tập $N \setminus \{1\}$ và các tập $gHg^{-1} \setminus \{1\}$.

::: figure fig:frbg-partition {fig=a15-frbg-partition width=0.9}
Nhóm gồm 21 ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$ với $a \in \{1, 2, 4\}$. Bảy phép tịnh tiến tạo thành hạt nhân $N$, ở hàng trên cùng. Mỗi cột bên dưới chứa hai ánh xạ khác 1 giữ cố định điểm $x$. Cùng với phép đồng nhất, chúng tạo thành một liên hợp của $H$.
:::

::: example ex:frbg-affine (Cấp 20 và cấp 21)
Cho $q$ là một lũy thừa của một số nguyên tố, và cho $A \ne 1$ là một nhóm con của $\mathbb{F}_q^\times$. Các ánh xạ $x \mapsto ax + b$ với $a \in A$ tạo thành một nhóm Frobenius cấp $q|A|$. Hạt nhân của nó là nhóm các phép tịnh tiến, và $H = \{x \mapsto ax\}$ là cyclic (@prop:fab-field-cyclic). Thật vậy, $ax = x$ với $a \ne 1$ cho $x = 0$.

1. Với $q = 5$ và $|A| = 4$, cấp là 20. Có 4 phép tịnh tiến khác 1, và $5 \cdot 3 = 15$ ánh xạ có một điểm bất động.
2. Với $q = 7$ và $A = \{1, 2, 4\}$, cấp là 21. Có 6 phép tịnh tiến khác 1, và $7 \cdot 2 = 14$ ánh xạ có một điểm bất động.
3. Với $q = 9$ và $|A| = 8$, ta được nhóm $G_1$ của Mục 6.1.
:::

::: example ex:frbg-plane (Một nhóm tác động theo hai cách)
Cho $V = \mathbb{F}_7^2$, và cho $h$ là một ma trận đường chéo cấp 3. Số 2 có cấp 3 modulo 7.

1. Cho $h = \operatorname{diag}(2, 4)$. Các giá trị riêng của $h$ và $h^2$ đều khác 1. Vậy $V \rtimes \langle h \rangle$ là một nhóm Frobenius cấp $49 \cdot 3 = 147$.
2. Cho $h = \operatorname{diag}(2, 1)$. Khi đó $h$ giữ cố định bảy vectơ $(0, t)$. Nhóm $V \rtimes \langle h \rangle$ cũng có cấp 147, nhưng nó không phải là một nhóm Frobenius. Nó là tích của một nhóm cấp 21 và một nhóm cấp 7. Vậy nó có tâm cấp 7. Theo @lem:frbg-centralizers dưới đây, tâm của một nhóm Frobenius là 1.

Điều kiện $H$ tác động trung thành lên $N$ là chưa đủ. Từng phần tử $h \ne 1$ phải tác động mà không có điểm bất động.
:::

## Cấp và tâm hóa tử

Ta đã thấy trong A8 rằng $|H|$ là ước của $|N| - 1$ (@exr:bpq-frobenius-count). Lý do là $H$ tác động lên $N \setminus \{1\}$ bằng phép liên hợp với các nhóm con ổn định tầm thường, nên mọi quỹ đạo có $|H|$ phần tử. Nói riêng, $|H|$ và $|N|$ nguyên tố cùng nhau.

::: lemma lem:frbg-centralizers (Tâm hóa tử và lớp kề) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$.

1. $C_G(n) \le N$ với mỗi $n \in N$ mà $n \ne 1$.
2. $C_G(h) \le H$ với mỗi $h \in H$ mà $h \ne 1$.
3. Nếu $h \in H$ và $h \ne 1$, thì lớp kề $Nh$ gồm các phần tử $nhn^{-1}$ với $n \in N$, và các phần tử này đôi một khác nhau.
:::

::: proof
*Phần 1.* Cho $g$ giao hoán với $n$, và giả sử $g \notin N$. Khi đó $g = xhx^{-1}$ với $x \in G$, $h \in H$ và $h \ne 1$. Vậy $h$ giao hoán với $x^{-1}nx$, một phần tử khác 1 của $N$. Điều này mâu thuẫn với phần 3 của @prop:frbg-descriptions.

*Phần 2.* Cho $g$ giao hoán với $h$. Khi đó $h = ghg^{-1}$ nằm trong $H \cap gHg^{-1}$. Nhóm này không tầm thường, nên $g \in H$.

*Phần 3.* Phần tử $nhn^{-1} = n(hn^{-1}h^{-1})h$ nằm trong $Nh$. Nếu $nhn^{-1} = mhm^{-1}$ với $m, n \in N$, thì $m^{-1}n$ giao hoán với $h$. Vậy $m^{-1}n = 1$. Do đó ta có $|N|$ phần tử khác nhau trong một lớp kề có $|N|$ phần tử.
:::

## Nhóm con và nhóm thương

Một nhóm thương của một nhóm Frobenius theo một phần của hạt nhân lại là một nhóm Frobenius. Với một nhóm con, chỉ có ba khả năng.

::: proposition prop:frbg-sections (Nhóm con và nhóm thương) {lean="none: các nhóm Frobenius không có trong Mathlib"}
Cho $G$ là một nhóm Frobenius với hạt nhân $N$ và phần bù $H$.

1. Cho $M \ne N$ là một nhóm con chuẩn tắc của $G$ nằm trong $N$. Khi đó $G/M$ là một nhóm Frobenius với hạt nhân $N/M$ và phần bù $HM/M \cong H$.
2. Cho $U \le G$ và $M = U \cap N$. Khi đó $U \le N$, hoặc $U$ nằm trong một liên hợp của $H$, hoặc $U$ là một nhóm Frobenius với hạt nhân $M$ và một phần bù $U \cap gHg^{-1}$ với một $g \in G$ nào đó.
:::

::: proof
*Phần 1.* Ta kiểm tra cách mô tả thứ ba cho $G/M$. Ta có $G/M = (N/M)(HM/M)$. Một phần tử của $N \cap HM$ có dạng $hm$ với $h \in N \cap H = 1$, nên nó nằm trong $M$. Do đó hai nhóm con giao nhau tại 1, và $HM/M \cong H$ vì $H \cap M = 1$.

Giả sử có một $h \ne 1$ trong $H$ giao hoán với một $nM \ne M$ trong $N/M$. Khi đó mọi lũy thừa của $h$ cũng giao hoán với $nM$. Vậy ta có thể giả thiết $h$ có cấp nguyên tố $r$. Phép liên hợp bởi $h$ biến lớp kề $nM$ thành chính nó. Nó không giữ cố định phần tử nào của $nM$, vì 1 không nằm trong $nM$. Vậy mọi quỹ đạo của $\langle h \rangle$ trên $nM$ có $r$ phần tử, và $r$ là ước của $|nM| = |M|$. Nhưng $r$ là ước của $|H|$, và $|M|$ là ước của $|N|$. Điều này mâu thuẫn với việc $|H|$ và $|N|$ nguyên tố cùng nhau.

*Phần 2.* Giả sử $U$ không nằm trong $N$, và cho $X = G/H$. Ta đếm các phần tử của $U \setminus M$. Mỗi phần tử trong số đó có đúng một điểm bất động trên $X$, còn các phần tử của $M \setminus \{1\}$ không có điểm bất động nào. Vậy $|U| - |M|$ là tổng của $|U_x| - 1$ trên mọi $x \in X$. Cho $O$ là một quỹ đạo của $U$ trên $X$ và gọi $e_O$ là cấp của $U_x$ với các điểm $x \in O$. Khi đó $|O| = |U|/e_O$ theo @thm:act-orbit-stabilizer. Đặt $e = |U : M|$ và chia cho $|U|$. Ta được
$$
1 - \frac{1}{e} = \sum_{O} \Bigl(1 - \frac{1}{e_O}\Bigr) .
$$ {#eq:frbg-orbit-count}
Các quỹ đạo có $e_O = 1$ đóng góp 0, và mọi quỹ đạo khác đóng góp ít nhất $\frac12$. Vế trái nhỏ hơn 1, và nó khác 0 vì $U \ne M$. Vậy có đúng một quỹ đạo có $e_O > 1$, và với quỹ đạo này $e_O = e$.

Lấy một điểm $x$ trong quỹ đạo này. Khi đó $U_x \cap M = 1$ và $|U_x||M| = e|M| = |U|$, nên $U = MU_x$. Nhóm $U_x$ là $U \cap gHg^{-1}$, trong đó $gHg^{-1}$ là nhóm con ổn định của $x$. Nếu $M = 1$, thì $U = U_x$ nằm trong $gHg^{-1}$. Nếu $M \ne 1$, thì $M$ và $U_x$ thỏa mãn cách mô tả thứ ba, vì một phần tử khác 1 của $gHg^{-1}$ không giao hoán với phần tử khác 1 nào của $N$.
:::

::: check chk:frbg-descriptions
1. Nhóm nào trong các nhóm sau là nhóm Frobenius: $D_6$, nhóm gồm mọi ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$, tích của $\mathbb{Z}/3$ và một nhóm Frobenius cấp 20?
2. Một nhóm Frobenius có cấp 56. Tìm $|N|$ và $|H|$.
3. Một nhóm Frobenius cấp 39 có bao nhiêu phần tử cấp 3?
:::
