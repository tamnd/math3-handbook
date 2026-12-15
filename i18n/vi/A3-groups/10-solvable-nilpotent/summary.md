---
title: Tóm tắt
source: content/A3-groups/10-solvable-nilpotent/summary.md
source_hash: "b263e9cd"
translator: agent
reviewed_by: ""
---

- Một nhóm là giải được khi nó có một dãy á chuẩn tắc có các nhân tử abel (@def:solv-solvable). Dãy dẫn xuất $G^{(i+1)} = (G^{(i)})'$ (@def:solv-derived-series) gồm các nhóm con chuẩn tắc (@lem:solv-derived-normal), và $G$ giải được khi và chỉ khi dãy này đạt tới $\{e\}$ (@prop:solv-derived-criterion). Một nhóm hữu hạn giải được khi và chỉ khi các nhân tử hợp thành của nó có cấp nguyên tố (@prop:solv-composition).
- $S_n$ giải được khi và chỉ khi $n \leq 4$. Với $n \geq 5$ dãy dẫn xuất dừng lại ở $A_n$ (@thm:solv-sn). @alg:solv-derived-series tính dãy dẫn xuất của một nhóm hoán vị từ các phần tử sinh, và nhóm khối Rubik không giải được.
- Nhóm con và nhóm thương của các nhóm giải được là giải được, và một mở rộng của một nhóm giải được bởi một nhóm giải được là giải được (@thm:solv-closure). Các nhóm cấp $pq$ và $p^2 q$ là giải được (@cor:solv-pq).
- Một đa thức giải được bằng căn thức khi và chỉ khi nhóm Galois của nó giải được. Phương trình bậc năm $x^5 - 4x + 2$ có nhóm Galois $S_5$ và không có công thức nghiệm bằng căn thức (@sec:solv-galois).
- Một nhóm là lũy linh khi nó có một dãy tâm (@def:solv-central-series, @def:solv-nilpotent). Dãy tâm dưới đi xuống và dãy tâm trên đi lên (@def:solv-lower-central, @def:solv-upper-central), và cả hai đạt tới điểm cuối sau cùng một số bước, đó là lớp lũy linh (@prop:solv-lower-upper, @def:solv-class). Các nhóm lũy linh là giải được (@prop:solv-nilpotent-solvable), và $S_3$ cho thấy chiều ngược lại sai.
- $Q_8$, $D_4$ và các nhóm Heisenberg có lớp 2, và $D_{2^k}$ có lớp $k$. $D_n$ lũy linh khi và chỉ khi $n$ là một lũy thừa của 2 (@ex:solv-dihedral). Mọi $p$-nhóm hữu hạn đều lũy linh (@prop:solv-p-group-nilpotent).
- Trong một nhóm lũy linh, mọi nhóm con thực sự đều nhỏ hơn chuẩn hóa tử của nó (@prop:solv-normalizers-grow). Một nhóm hữu hạn lũy linh khi và chỉ khi nó là tích trực tiếp của các nhóm con Sylow của nó (@thm:solv-finite-nilpotent).
- Định lý Burnside nói rằng các nhóm cấp $p^a q^b$ là giải được (@thm:solv-burnside), và định lý Feit-Thompson nói rằng các nhóm cấp lẻ là giải được (@thm:solv-feit-thompson). Một nhóm đơn giải được có cấp nguyên tố (@lem:solv-simple).
