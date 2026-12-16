---
title: Bài tập
source: content/A3-groups/12-small-groups/exercises.md
source_hash: "94336e23"
translator: agent
reviewed_by: ""
---

::: exercise exr:cls-name-units {level=1}
Tìm phân bố cấp của mỗi nhóm, và gọi tên nhóm đó bằng bảng ở @sec:cls-table.

1. $U(7)$ và $U(9)$.
2. $U(15)$ và $U(16)$.
:::

::: exercise exr:cls-name-shapes {level=1}
Gọi tên mỗi nhóm.

1. Các phép quay của một chiếc hộp có ba cạnh dài khác nhau.
2. Nhóm con $\langle (1\ 2\ 3\ 4), (1\ 3) \rangle$ của $S_4$.
3. Nhóm $\mathrm{GL}_2(\mathbb{F}_2)$ các ma trận khả nghịch $2 \times 2$ trên $\mathbb{F}_2$.
:::

::: exercise exr:cls-profiles-ten {level=1}
Tìm phân bố cấp của $D_5$, $\mathbb{Z}/10$ và $\mathbb{Z}/2 \times \mathbb{Z}/5$. Hai nhóm nào trong số này đẳng cấu với nhau?
:::

::: exercise exr:cls-count-orders {level=1}
Có bao nhiêu nhóm cấp 22, 25, 26, 33, 35 và 39? Hãy nêu các kết quả của chương này mà bạn dùng.
:::

::: exercise exr:cls-order-nine {level=2}
Cho $G$ là một nhóm cấp 9 không có phần tử cấp 9. Chứng minh rằng $G$ là abel mà không dùng phương trình lớp. Lấy $a \neq e$ và $H = \langle a \rangle$, và dùng @cor:act-smallest-prime-index để chứng minh rằng $H$ chuẩn tắc. Sau đó chứng minh rằng phép liên hợp bởi một $b \in G$ bất kỳ là một tự đẳng cấu của $H$ có cấp chia hết 3, và rằng $\operatorname{Aut}(H)$ có cấp 2.
:::

::: exercise exr:cls-order-21 {level=2}
Cho $G = \mathbb{Z}/7 \rtimes_\varphi \mathbb{Z}/3$ với $\varphi_1(x) = 2x$.

1. Chứng minh rằng $2$ có cấp 3 trong $U(7)$, nên $\varphi$ là một đồng cấu, và rằng $G$ không abel.
2. Chứng minh rằng mọi phần tử $(a, j)$ với $j \neq 0$ đều có cấp 3, và tìm phân bố cấp của $G$.
3. Cho $G'$ là nhóm với $\varphi_1(x) = 4x$ thay cho $2x$. Chứng minh rằng $(a, j) \mapsto (a, 2j)$ là một đẳng cấu từ $G'$ vào $G$.
:::

::: exercise exr:cls-tell-twelve {level=2}
Đếm các phần tử cấp 2 và các phần tử cấp 3 trong $D_6$, $A_4$ và $\mathrm{Dic}_3$, và tìm tâm của mỗi nhóm. Những bất biến nào trong số này phân biệt được cả ba nhóm?
:::

::: exercise exr:cls-two-p {level=2}
Cho $p$ là một số nguyên tố lẻ và $G$ là một nhóm cấp $2p$. Không dùng @prop:cls-2p, hãy chứng minh rằng $G$ có hoặc đúng một phần tử cấp 2 hoặc đúng $p$ phần tử cấp 2. Chứng minh rằng trong trường hợp thứ nhất phần tử cấp 2 nằm trong tâm, và $G$ là cyclic.
:::

::: exercise exr:cls-matrices {level=2}
Gọi tên nhóm sinh bởi hai ma trận trong mỗi phần, và cho phân bố cấp của nó.

1. $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ và $B = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, với các phần tử thực.
2. $I = \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix}$ và $J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, với các phần tử phức.
:::

::: exercise exr:cls-compute {level=2 compute=true}
Dùng gói `smallgroups` của @alg:cls-isomorphic.

1. Với 28 nhóm của `All`, in ra `Profile`, `Center` và `Subgroups`, và so sánh kết quả với bảng ở @sec:cls-table.
2. Chạy `Isomorphism` trên mọi cặp nhóm cùng cấp, và kiểm tra rằng nó không tìm ra đẳng cấu nào.
3. Dựng bảng nhân của $U(21)$, và dùng `Isomorphism` để tìm nhóm trong bảng khớp với nó.
:::

::: exercise exr:cls-pq-choice {level=3}
Cho $p < q$ là các số nguyên tố với $p \mid q - 1$, và cho $b$ và $c$ là hai phần tử cấp $p$ trong $U(q)$. Chứng minh rằng $\mathbb{Z}/q \rtimes \mathbb{Z}/p$ với $\varphi_1(x) = bx$ và với $\varphi_1(x) = cx$ là đẳng cấu. Dùng @prop:fab-field-cyclic để viết $c = b^j$ với $p \nmid j$, và tổng quát hóa phần 3 của @exr:cls-order-21.
:::

::: exercise exr:cls-abelian-p-cubed {level=3}
Cho $p$ là một số nguyên tố. Đếm các phần tử $x$ với $p x = 0$ trong mỗi nhóm $\mathbb{Z}/p^3$, $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ và $(\mathbb{Z}/p)^3$. Kết luận rằng ba nhóm đôi một không đẳng cấu, và dùng @thm:fab-structure để chứng minh rằng mọi nhóm abel cấp $p^3$ đều đẳng cấu với một trong số chúng.
:::

::: exercise exr:cls-dic3-order {level=3}
Cho $G = \langle a, x \mid a^6, \ x^2 = a^3, \ x a x^{-1} = a^{-1} \rangle$. Chứng minh rằng mọi phần tử của $G$ có dạng $a^m x^n$ với $0 \leq m < 6$ và $0 \leq n \leq 1$. Dùng toàn cấu lên $\mathrm{Dic}_3$ ở @sec:cls-order-twelve để chứng minh rằng $|G| = 12$ và $G \cong \mathrm{Dic}_3$.
:::

::: exercise exr:cls-twelve-no-six {level=3}
Cho $G$ là một nhóm cấp 12 có bốn 3-nhóm con Sylow. Không dùng @thm:cls-order-twelve, hãy chứng minh các điều sau.

1. $G$ có đúng tám phần tử cấp 3.
2. Bốn phần tử còn lại tạo thành một nhóm con chuẩn tắc.
3. $G$ không có phần tử cấp 6. Dùng $n_3 = [G : N_G(P)]$ từ @thm:syl-third.
:::

::: exercise exr:cls-abelianization {level=3}
Với mỗi nhóm $G$ trong năm nhóm cấp 12, tìm nhóm con hoán tử $G'$ và nhóm thương $G / G'$ của @prop:hom-abelianization. Chứng minh rằng năm nhóm thương phân biệt được $A_4$, $D_6$ và $\mathrm{Dic}_3$.
:::

::: exercise exr:cls-sixteen-compute {level=3 compute=true}
Dùng gói `smallgroups`. Dựng mười một nhóm cấp 16: năm nhóm abel của @sec:cls-beyond, $D_4 \times \mathbb{Z}/2$, $Q_8 \times \mathbb{Z}/2$, `Twist(8, 2, a)` với $a = 3, 5, 7$, và `Twist(4, 4, 3)`.

1. Tìm phân bố cấp của mỗi nhóm, và các nhóm có chung một phân bố.
2. Dùng `Center` và `Subgroups` để chứng minh rằng không có hai nhóm nào trong mười một nhóm là đẳng cấu.
:::

::: exercise exr:cls-p-cubed {level=4 source=holder1893}
Cho $p$ là một số nguyên tố lẻ và $G$ là một nhóm cấp $p^3$ không abel. Chứng minh @prop:cls-p-cubed cho $G$ theo các bước sau.

1. Chứng minh rằng $|Z(G)| = p$ và $G / Z(G) \cong \mathbb{Z}/p \times \mathbb{Z}/p$. Dùng @prop:act-p-group-center và @exr:hom-center-cyclic-quotient.
2. Đặt $[x, y] = x y x^{-1} y^{-1}$. Chứng minh rằng mọi $[x, y]$ đều nằm trong $Z(G)$, rằng $(x y)^n = x^n y^n [y, x]^{n(n-1)/2}$ với $n \geq 1$, và rằng $x \mapsto x^p$ là một đồng cấu từ $G$ vào $Z(G)$.
3. Nếu $x^p = e$ với mọi $x$, hãy chọn $x, y$ có ảnh sinh ra $G / Z(G)$, và dùng định lý von Dyck để chứng minh rằng $G \cong U_3(\mathbb{F}_p)$.
4. Nếu không, cho $a$ có cấp $p^2$ và cho $K$ là hạt nhân của $x \mapsto x^p$. Tìm $b \in K$ với $b \notin \langle a \rangle$, và chứng minh rằng $G \cong \mathbb{Z}/p^2 \rtimes_\varphi \mathbb{Z}/p$ với $\varphi_1(x) = (1 + p) x$.
5. Chứng minh rằng hai nhóm ở phần 3 và phần 4 không đẳng cấu.
:::

::: exercise exr:cls-abelian-counts {level=4 source=besche2002 compute=true}
Thư viện các nhóm nhỏ của Besche, Eick và O'Brien liệt kê các nhóm của mỗi cấp tới 2000, trừ cấp 1024.

1. Dùng @prop:fab-count-p-power để đếm các nhóm abel cấp 1024, cấp 1728 và cấp 2000.
2. Viết một chương trình đếm các nhóm abel cấp $n$ với mỗi $n \leq 2000$. Cấp nào có nhiều nhóm abel nhất? Với bao nhiêu giá trị $n$ thì số đếm bằng 1?
3. Có khoảng $4.9 \cdot 10^{10}$ nhóm cấp 1024. Hãy ước lượng tỉ lệ các nhóm abel trong số đó.
:::
