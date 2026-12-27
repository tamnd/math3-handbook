---
title: "Bài tập"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/exercises.md
source_hash: "b965867e"
translator: agent
reviewed_by: ""
---

::: exercise exr:schz-dihedral-hall {level=1}
Tìm các nhóm con Hall của $D_{15}$ ứng với mỗi tập số nguyên tố, và đếm chúng. Chứng minh rằng mọi nhóm con của $D_{15}$ đều là một nhóm con Hall. $D_{15}$ có bao nhiêu nhóm con?
:::

::: exercise exr:schz-order-fifteen {level=1}
Chứng minh rằng mọi nhóm cấp 15 đều cyclic. Từ đó suy ra một lần nữa rằng $A_5$ không có nhóm con nào cấp 15. Số $n$ nhỏ nhất sao cho $S_n$ có một nhóm con cấp 15 là số nào?
:::

::: exercise exr:schz-dihedral-complement {level=1}
Cho $n \ge 3$ là số lẻ. Tìm tất cả các phần bù của nhóm các phép quay trong $D_n$, và chứng minh bằng tính toán trực tiếp rằng chúng liên hợp với nhau. Điều gì thay đổi khi $n$ chẵn?
:::

::: exercise exr:schz-chief-factors {level=1}
Chứng minh rằng $S_4$ có đúng một dãy chính, và tìm các nhân tử của nó. $S_4$ có bao nhiêu dãy hợp thành? Sau đó tìm tất cả các dãy chính của $D_6$, nhóm cấp 12.
:::

::: exercise exr:schz-normal-hall {level=2}
Cho $H$ là một nhóm con Hall chuẩn tắc của một nhóm hữu hạn $G$. Chứng minh rằng $H$ đặc trưng trong $G$. Suy ra rằng nếu $N \trianglelefteq G$ và $H$ là một nhóm con Hall chuẩn tắc của $N$, thì $H \trianglelefteq G$.
:::

::: exercise exr:schz-hall-normal {level=2}
Cho $G$ là một nhóm hữu hạn giải được có một nhóm con chuẩn tắc $N$. Ký hiệu $\nu(G)$ là số $\pi$-nhóm con Hall của $G$.

1. Chứng minh rằng mọi $\pi$-nhóm con Hall của $G/N$ có dạng $HN/N$, và mọi $\pi$-nhóm con Hall của $N$ có dạng $H \cap N$, trong đó $H$ là một $\pi$-nhóm con Hall của $G$.
2. Chứng minh rằng $\nu(G/N)$ và $\nu(N)$ là các ước của $\nu(G)$.
3. Tìm một nhóm con $U$ của $S_3$ và một nhóm con Hall $H$ của $S_3$ sao cho $H \cap U$ không phải là một nhóm con Hall của $U$ ứng với cùng các số nguyên tố ấy.
:::

::: exercise exr:schz-s5-hall {level=2}
Chứng minh rằng $S_5$ có một nhóm con Hall ứng với $\{2, 3\}$, nhưng không có nhóm con Hall nào ứng với $\{2, 5\}$ và cũng không có nhóm con Hall nào ứng với $\{3, 5\}$.
:::

::: exercise exr:schz-minimal-normal-solvable {level=2}
Cho $N$ là một nhóm con chuẩn tắc tối tiểu của một nhóm hữu hạn giải được $G$. Chứng minh rằng $N$ là một $p$-nhóm abel sơ cấp với một số nguyên tố $p$. Hãy dùng nhóm con hoán tử của $N$, và không dùng @thm:prim-minimal-normal.
:::

::: exercise exr:schz-sylow-tower {level=2}
Cho $G$ là một nhóm hữu hạn trong đó mỗi nhóm con tối đại có chỉ số nguyên tố, và cho $p_1 > p_2 > \dots > p_k$ là các ước nguyên tố của $|G|$. Bước 1 trong chứng minh của @thm:schz-huppert cho thấy $p_1$-nhóm con Sylow là chuẩn tắc. Chứng minh rằng có các nhóm con chuẩn tắc $1 = T_0 < T_1 < \dots < T_k = G$ sao cho $T_i/T_{i-1}$ là một $p_i$-nhóm con Sylow của $G/T_{i-1}$. Suy ra rằng các phần tử cấp lẻ trong một nhóm siêu giải được tạo thành một nhóm con chuẩn tắc. Sau đó tìm một nhóm có một dãy như thế mà không siêu giải được.
:::

::: exercise exr:schz-transitive-automorphisms {level=2}
Cho $G \ne 1$ là một nhóm hữu hạn sao cho với mọi $x, y \in G$ khác 1 có một tự đẳng cấu $\alpha$ của $G$ với $\alpha(x) = y$. Chứng minh rằng $G$ là một $p$-nhóm abel sơ cấp. Chứng minh rằng tất cả các $p$-nhóm abel sơ cấp đều có tính chất này.
:::

::: exercise exr:schz-commutator-group {level=2}
Cho $A$ tác động lên một nhóm hữu hạn $G$ bằng các tự đẳng cấu. Hai cấp không nhất thiết nguyên tố cùng nhau.

1. Chứng minh rằng $[G, A]$ chuẩn tắc trong $G$, và nó là nhóm con chuẩn tắc $A$-bất biến $N$ nhỏ nhất của $G$ sao cho $A$ giữ cố định mọi phần tử của $G/N$.
2. $[G, A]$ là gì nếu $A = G$ tác động bằng phép liên hợp?
3. Tìm một nhóm $G \ne 1$ với một nhóm $A$ các tự đẳng cấu sao cho $[[G, A], A] = 1$ và $[G, A] \ne 1$.
:::

::: exercise exr:schz-self-centralizing {level=2}
Cho $N$ là một nhóm con chuẩn tắc của một nhóm hữu hạn $G$ với $C_G(N) \le N$. Cho $\alpha$ là một tự đẳng cấu của $G$ có cấp nguyên tố cùng nhau với $|G|$, và giả sử $\alpha(x) = x$ với mọi $x \in N$. Chứng minh rằng $\alpha = 1$. Tìm một tự đẳng cấu của $D_4$ cho thấy giả thiết về cấp là cần thiết.
:::

::: exercise exr:schz-supersolvable-closure {level=2}
Chứng minh rằng các nhóm con, các thương và các tích trực tiếp của các nhóm siêu giải được đều siêu giải được. Chứng minh rằng $G$ siêu giải được nếu $G/N$ siêu giải được với một nhóm con chuẩn tắc cyclic $N$. Chỉ cần $N$ và $G/N$ siêu giải được thì đã đủ chưa?
:::

::: exercise exr:schz-hall-number {level=3 source=hall1928}
Cho $G$ là một nhóm hữu hạn giải được. Chứng minh rằng số $\pi$-nhóm con Hall của nó là một tích các lũy thừa của số nguyên tố, mỗi lũy thừa đồng dư với 1 modulo một số nguyên tố nào đó trong $\pi$. Gợi ý: so sánh $G$ với $G/M$, trong đó $M$ là một nhóm con chuẩn tắc tối tiểu. Thương của hai số là số phần bù của $M$ trong một nhóm con.
:::

::: exercise exr:schz-order-sixty {level=2}
Cho $|G| = 60$, và giả sử một 5-nhóm con Sylow của $G$ là chuẩn tắc. Chứng minh rằng $G$ giải được mà không dùng định lý Burnside. $G$ có thể có bao nhiêu nhóm con cấp 15?
:::

::: exercise exr:schz-permuting {level=3}
Cho $p_1, \dots, p_k$ là các ước nguyên tố của $|G|$. Giả sử với mỗi $i$, $G$ có một $p_i$-nhóm con Sylow $P_i$ sao cho $P_iP_j = P_jP_i$ với mọi $i$ và $j$. Chứng minh rằng $G$ giải được. Với những cặp số nguyên tố nào thì $A_5$ có hai nhóm con Sylow $P$ và $Q$ sao cho $PQ = QP$?
:::

::: exercise exr:schz-nilpotent-numbers {level=4 source=pazderski1959 compute=true}
Gọi $n$ là một *số lũy linh* nếu mọi nhóm cấp $n$ đều lũy linh. Pazderski đã chứng minh tiêu chuẩn sau: $n$ là một số lũy linh khi và chỉ khi không có ước nguyên tố nào của $n$ là ước của $p^k - 1$ với một lũy thừa $p^k > 1$ của một số nguyên tố $p$ mà $p^k$ là ước của $n$.

1. Chứng minh rằng điều kiện này là cần. Gợi ý: $p^k - 1$ là ước của cấp của $\mathrm{GL}_k(p)$.
2. Tìm tất cả các số lũy linh nhỏ hơn 1000 bằng một chương trình. Có bao nhiêu số, và trong đó có bao nhiêu số không phải là lũy thừa của số nguyên tố? Những số chẵn nào xuất hiện?
3. Với những số $n$ nào trong các số này thì mọi nhóm cấp $n$ đều abel?
:::

::: exercise exr:schz-lean-complement {level=2 lean=true}
Cho $N$ là một nhóm con chuẩn tắc cấp 4 và chỉ số 3 trong một nhóm $G$. Chứng minh trong Lean rằng $G$ có một nhóm con $H$ cấp 3 với $N \cap H = 1$ sao cho $N$ và $H$ sinh ra $G$. Mathlib có phần tồn tại của định lý Schur-Zassenhaus dưới tên `Subgroup.exists_right_complement'_of_coprime`.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ bảng của @fig:schz-averaging, và nhờ ai đó chọn một ánh xạ trong mỗi cột. Tính trung bình của ba hàng được chọn và chỉ ra phần bù thu được. Những cách chọn nào cho cùng một phần bù?
- Với một số nguyên tố, mọi nhóm đều có một nhóm con Sylow. Với hai số nguyên tố, một nhóm có thể thiếu một nhóm con Hall. Một chứng minh của định lý Sylow hỏng ở chỗ nào nếu bạn thay $p$ bằng một tập gồm hai số nguyên tố?
- Tính liên hợp của các phần bù đúng trong mọi trường hợp, nhưng một trường hợp cần định lý cấp lẻ. Bạn sẽ phát biểu định lý có hay không có giả thiết về tính giải được? Người đọc cần biết điều gì?
- Dự án: Chương trình của @sec:schz-computing tìm một phần bù. Hãy mở rộng nó để nó liệt kê tất cả các phần bù và chia chúng thành các lớp liên hợp. Nhóm con chuẩn tắc nào của một nhóm nhỏ có nhiều lớp phần bù nhất? Các cỡ của các lớp có điểm gì chung?
