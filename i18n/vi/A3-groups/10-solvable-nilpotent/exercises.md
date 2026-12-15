---
title: Bài tập
source: content/A3-groups/10-solvable-nilpotent/exercises.md
source_hash: "0959bc5b"
translator: agent
reviewed_by: ""
---

::: exercise exr:solv-derived-small {level=1}
Tìm dãy dẫn xuất của $S_3$, $D_4$ và $Q_8$. Với mỗi nhóm, hãy cho biết cấp của các số hạng và độ dài dẫn xuất.
:::

::: exercise exr:solv-which-solvable {level=1}
Nhóm nào sau đây giải được? Hãy nêu lý do cho từng nhóm.

1. $\mathbb{Z}/7 \times S_4$.
2. $S_3 \times A_5$.
3. $D_{10}$.
4. $\mathrm{GL}_2(\mathbb{F}_2)$.
5. $A_6$.
:::

::: exercise exr:solv-central-d4 {level=1}
Tìm dãy tâm dưới và dãy tâm trên của $D_4$. Kiểm tra rằng chúng dùng cùng các nhóm con, và tìm lớp lũy linh của $D_4$.
:::

::: exercise exr:solv-abelian-class {level=1}
Chứng minh rằng một nhóm có lớp lũy linh không vượt quá 1 khi và chỉ khi nó abel. Những nhóm nào có lớp lũy linh 0?
:::

::: exercise exr:solv-dihedral {level=2}
Chứng minh rằng $D_n' = \langle r^2 \rangle$ với mọi $n \geq 3$. Tìm cấp của $D_n'$ khi $n$ lẻ và khi $n$ chẵn, và chứng minh rằng $D_n$ có độ dài dẫn xuất 2.
:::

::: exercise exr:solv-p2q {level=2}
1. Dùng @cor:solv-pq để chứng minh rằng mọi nhóm cấp 12, 18, 20 hoặc 45 đều giải được.
2. Với mỗi nhóm $\mathbb{Z}/12$, $D_6$ và $A_4$, hãy cho biết những nhóm con Sylow nào là chuẩn tắc.
:::

::: exercise exr:solv-s4-series {level=2}
Tìm dãy dẫn xuất của $S_4$ bằng tay.

1. Chứng minh rằng $[(1\ 2), (1\ 3)]$ là một 3-chu trình, và suy ra rằng $S_4' \supseteq A_4$. Tại sao $S_4' \subseteq A_4$?
2. Chứng minh rằng $[(1\ 2\ 3), (1\ 2\ 4)] \in V$, và suy ra rằng $A_4' = V$.
:::

::: exercise exr:solv-heisenberg-class {level=2}
Cho $H_p$ là nhóm Heisenberg modulo $p$ với phép nhân @eq:solv-heisenberg.

1. Chứng minh rằng $(a, b, c)^n = (na, \; nb + \tbinom{n}{2} ac, \; nc)$ với $n \geq 1$.
2. Với $p$ lẻ, chứng minh rằng mọi phần tử khác $e$ đều có cấp $p$.
3. Chứng minh rằng $H_2$ có một phần tử cấp 4. $H_2$ là nhóm nào trong các nhóm cấp 8?
:::

::: exercise exr:solv-upper-d8 {level=2}
Cho $D_8$ là nhóm các phép đối xứng của hình bát giác đều, với phép quay $r$ cấp 8 và một phép phản xạ $s$.

1. Chứng minh rằng $Z(D_8) = \{e, r^4\}$.
2. Tìm $Z_2$ và $Z_3$, và kiểm tra rằng $Z_3 = D_8$.
3. So sánh với dãy tâm dưới trong @ex:solv-dihedral.
:::

::: exercise exr:solv-generate-s5 {level=2}
Cho $\sigma$ là một 5-chu trình và $\tau$ là một chuyển vị trong $S_5$.

1. Chứng minh rằng có một lũy thừa nào đó của $\sigma$ là một 5-chu trình biến một điểm của $\tau$ thành điểm còn lại. Đánh số lại sao cho lũy thừa này là $(1\ 2\ 3\ 4\ 5)$ và $\tau = (1\ 2)$.
2. Dùng @exr:alt-two-generators để suy ra rằng $\sigma$ và $\tau$ sinh ra $S_5$.
3. Chứng minh rằng $(1\ 2\ 3\ 4)$ và $(1\ 3)$ không sinh ra $S_4$. Phần nào của lập luận không còn đúng?
:::

::: exercise exr:solv-compute {level=2 compute=true}
Dùng gói `solvable` của @alg:solv-derived-series.

1. Tìm dãy dẫn xuất và dãy tâm dưới của nhóm sinh bởi $(1\ 2\ 3\ 4\ 5)$ và $(1\ 2\ 4\ 3)$. Nhóm đó có giải được không? Có lũy linh không?
2. Làm tương tự với nhóm sinh bởi $(1\ 2\ 3\ 4\ 5\ 6\ 7)$ và $(1\ 2\ 4)(3\ 6\ 5)$.
3. Dùng chương trình để chứng minh rằng các 3-chu trình $(1\ 2\ 3)$, $(2\ 3\ 4)$ và $(3\ 4\ 5)$ sinh ra một nhóm bằng nhóm con hoán tử của chính nó. Đó là nhóm nào?
:::

::: exercise exr:solv-series-proof {level=3}
Bài tập này chứng minh phần 1 và phần 2 của @thm:solv-closure với một dãy bất kỳ thay cho dãy dẫn xuất. Cho $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ là một dãy á chuẩn tắc với các nhân tử abel.

1. Cho $H$ là một nhóm con của $G$. Chứng minh rằng $H \cap G_{i+1}$ chuẩn tắc trong $H \cap G_i$, và $(H \cap G_i)/(H \cap G_{i+1})$ đẳng cấu với một nhóm con của $G_i/G_{i+1}$. Dùng định lý đẳng cấu thứ hai (@thm:hom-second-isomorphism).
2. Cho $N$ là một nhóm con chuẩn tắc của $G$. Chứng minh rằng các ảnh $G_i N / N$ tạo thành một dãy á chuẩn tắc của $G/N$ mà các nhân tử là nhóm thương của các $G_i/G_{i+1}$.
:::

::: exercise exr:solv-order-p-cubed {level=3}
Cho $G$ là một nhóm không abel cấp $p^3$ với $p$ nguyên tố.

1. Chứng minh rằng $|Z(G)| = p$. Dùng @prop:act-p-group-center và @exr:hom-center-cyclic-quotient.
2. Chứng minh rằng $G' = Z(G)$, và suy ra rằng $G$ có lớp lũy linh 2.
3. Kiểm tra điều này với $D_4$, $Q_8$ và nhóm Heisenberg $H_p$.
:::

::: exercise exr:solv-maximal-normal {level=3}
Cho $G$ là một nhóm lũy linh hữu hạn, và cho $M$ là một nhóm con tối đại: $M \neq G$, và không có nhóm con nào nằm thực sự giữa $M$ và $G$.

1. Dùng @prop:solv-normalizers-grow để chứng minh rằng $M$ chuẩn tắc trong $G$.
2. Chứng minh rằng $G/M$ có cấp nguyên tố.
3. Tìm một nhóm con tối đại của $S_3$ không chuẩn tắc.
:::

::: exercise exr:solv-every-order {level=3}
Cho $G$ là một nhóm lũy linh hữu hạn, và cho $d$ là một ước của $|G|$. Chứng minh rằng $G$ có một nhóm con cấp $d$. Dùng @thm:solv-finite-nilpotent và @prop:jh-p-group-series. Chỉ ra bằng một ví dụ rằng $A_4$, một nhóm giải được, không có nhóm con với một cấp nào đó chia hết 12.
:::

::: exercise exr:solv-below-sixty {level=3}
Thừa nhận định lý Burnside (@thm:solv-burnside).

1. Liệt kê các cấp $n < 60$ có ít nhất ba thừa số nguyên tố phân biệt.
2. Cho $|G| = 30$. Bằng cách đếm phần tử, chứng minh rằng $n_3 = 1$ hoặc $n_5 = 1$. Suy ra rằng $G$ giải được.
3. Cho $|G| = 42$. Chứng minh rằng $n_7 = 1$, và suy ra rằng $G$ giải được.
4. Suy ra rằng mọi nhóm cấp nhỏ hơn 60 đều giải được.
:::

::: exercise exr:solv-burnside-proof {level=4 source=burnside1904}
Chứng minh của Burnside gồm hai phần. Phần thứ nhất, cần đến các đặc trưng, là bổ đề sau: nếu một nhóm hữu hạn $G$ có một lớp liên hợp gồm $p^k$ phần tử, trong đó $p$ nguyên tố và $k \geq 1$, thì $G$ không đơn. Thừa nhận bổ đề này, và cho $|G| = p^a q^b$ với $p \neq q$ là các số nguyên tố và $a, b \geq 1$.

1. Cho $Q$ là một $q$-nhóm con Sylow và $z \neq e$ là một phần tử của $Z(Q)$. Chứng minh rằng lớp của $z$ có số phần tử chia hết $p^a$.
2. Nếu lớp của $z$ chỉ có một phần tử, chứng minh rằng $Z(G) \neq \{e\}$. Suy ra rằng trong cả hai trường hợp $G$ đều không đơn.
3. Chứng minh @thm:solv-burnside bằng quy nạp theo $|G|$, dùng @thm:solv-closure.
:::

::: exercise exr:solv-hall {level=4 source=hall1928}
Hall đã chứng minh rằng một nhóm giải được hữu hạn cấp $mn$ với $\gcd(m, n) = 1$ có một nhóm con cấp $m$.

1. Kiểm tra điều này với $G = A_4 \times \mathbb{Z}/5$, cấp 60: tìm các nhóm con cấp 12, 15 và 20.
2. Chứng minh rằng $A_5$ không có nhóm con cấp 20. Cho $H$ là một nhóm con như vậy, và cho $A_5$ tác động lên ba lớp kề trái của $H$. Chứng minh rằng hạt nhân của tác động này là một nhóm con chuẩn tắc khác $\{e\}$ và $A_5$.
3. Chứng minh theo cách tương tự rằng $A_5$ không có nhóm con cấp 15. Tại sao điều này không mâu thuẫn với định lý Hall?
:::

::: exercise exr:solv-twice-odd {level=4 source=feitthompson1963}
Cho $G$ là một nhóm cấp $2m$ với $m$ lẻ.

1. Cho $G$ tác động lên chính nó bằng phép nhân trái, điều này cho một đồng cấu $G \to S_{2m}$ (định lý Cayley). Chứng minh rằng một phần tử $t$ cấp 2 tác động như một tích của $m$ chuyển vị rời nhau.
2. Suy ra rằng các phần tử tác động như hoán vị chẵn tạo thành một nhóm con chuẩn tắc cấp $m$.
3. Dùng @thm:solv-feit-thompson và @thm:solv-closure để chứng minh rằng $G$ giải được.
:::
