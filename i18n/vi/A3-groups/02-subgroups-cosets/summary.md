---
title: Tóm tắt
source: content/A3-groups/02-subgroups-cosets/summary.md
source_hash: "535edf77"
translator: agent
reviewed_by: ""
---

- Một nhóm con là một tập con của một nhóm và là một nhóm với cùng phép toán (@def:cos-subgroup). Một tập con khác rỗng $H$ là một nhóm con khi và chỉ khi $ab^{-1} \in H$ với mọi $a$, $b$ thuộc $H$. Một tập con hữu hạn khác rỗng đóng với phép nhân là một nhóm con, và giao của các nhóm con là một nhóm con.
- Nhóm con $\langle S \rangle$ sinh bởi một tập $S$ là nhóm con nhỏ nhất chứa $S$; nó là tập các từ theo các phần tử của $S$ và nghịch đảo của chúng. Một nhóm là nhóm cyclic khi một phần tử sinh ra nó. Cấp của $\langle g \rangle$ là cấp của $g$.
- Mọi nhóm con của $\mathbb{Z}$ đều là $n\mathbb{Z}$ với một $n \geq 0$ nào đó. Một nhóm cyclic cấp $n$ có đúng một nhóm con với mỗi cấp $d$ chia hết $n$, và có $\varphi(n)$ phần tử sinh.
- Một đồ thị Cayley vẽ một nhóm từ một tập phần tử sinh: một điểm cho mỗi phần tử, và một mũi tên từ $g$ tới $gs$ cho mỗi phần tử sinh $s$. Nó liên thông khi và chỉ khi tập đó sinh ra nhóm. Nhóm quaternion $Q_8$ có cấp 8 và không đẳng cấu với $D_4$.
- Các lớp kề trái $gH$ của một nhóm con $H$ tạo thành một phân hoạch của $G$, và mỗi lớp kề có $|H|$ phần tử. Lớp kề trái và lớp kề phải có thể khác nhau, như với $\langle (1\ 2) \rangle$ trong $S_3$. Chỉ số $[G : H]$ là số các lớp kề trái.
- Định lý Lagrange: $|G| = [G : H] \cdot |H|$ với một nhóm hữu hạn $G$ (@thm:cos-lagrange). Vậy cấp của mỗi phần tử chia hết $|G|$, $g^{|G|} = e$, một nhóm có cấp nguyên tố là nhóm cyclic, và các định lý của Fermat và Euler được suy ra.
- Mệnh đề đảo sai: $A_4$ có cấp 12 và không có nhóm con cấp 6 (@prop:cos-a4-no-six). Chỉ số có tính nhân: $[G : K] = [G : H] \cdot [H : K]$.
- Các nhóm con của một nhóm, sắp thứ tự theo quan hệ bao hàm, tạo thành dàn các nhóm con của nó, mà @alg:cos-all-subgroups tính được. Với các nhóm con hữu hạn, $|HK| = |H| \, |K|/|H \cap K|$, và $HK$ không nhất thiết là một nhóm con.
- Một không gian con của một không gian vectơ là một nhóm con của nhóm cộng của nó, và các lớp kề của nó là các lớp kề $v + W$ của A2.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle S \rangle$ | nhóm con sinh bởi một tập $S$ | @sec:cos-cyclic |
| $n\mathbb{Z}$ | các bội của $n$, một nhóm con của nhóm các số nguyên | @sec:cos-cyclic |
| $Q_8$ | nhóm quaternion cấp 8 | @sec:cos-cayley-graphs |
| $gH$ | lớp kề trái của $H$ qua $g$ | @sec:cos-cosets |
| $Hg$ | lớp kề phải của $H$ qua $g$ | @sec:cos-cosets |
| $[G : H]$ | chỉ số của một nhóm con $H$ trong $G$ | @sec:cos-cosets |
| $A_4$ | mười hai phép quay của một tứ diện đều, xem như các hoán vị của các đỉnh | @sec:cos-converse |
| $HK$ | tập các tích hk của hai nhóm con | @sec:cos-lattice |
