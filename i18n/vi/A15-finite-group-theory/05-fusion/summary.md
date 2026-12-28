---
title: "Tóm tắt"
source: content/A15-finite-group-theory/05-fusion/summary.md
source_hash: "c7c560dc"
translator: agent
reviewed_by: ""
---

- Các ánh xạ $c_g : A \to P$ giữa các nhóm con của một nhóm con Sylow $P$ là fusion của $G$ trong $P$ (@def:fusn-fusion). Một nhóm con $H \ge P$ kiểm soát fusion nếu nó cho mọi ánh xạ này (@def:fusn-control).
- Nếu $P$ là abel, $N_G(P)$ kiểm soát fusion (@thm:fusn-abelian). Nếu $W \le Z(P)$ đóng yếu trong $P$, thì $N_G(W)$ kiểm soát fusion (@thm:fusn-grun).
- $P \cap G'$ được sinh bởi các phần tử $x^{-1}y$ với $x, y \in P$ fusion với nhau trong $G$ (@thm:fusn-focal). $p$-thương abel lớn nhất của $G$ đẳng cấu với $P/\operatorname{Foc}_G(P)$ (@cor:fusn-abelian-quotient).
- Định lý Alperin: mỗi ánh xạ $c_g : A \to P$ là một tích của các phép liên hợp bởi các phần tử của các chuẩn hóa tử $N_G(Q_i)$ với $Q_i \le P$ được chuẩn hóa đầy đủ (@thm:fusn-alperin).
- Chỉ cần $P$ và các nhóm con cốt yếu (@thm:fusn-essential). Với một nhóm con cốt yếu $Q$, nhóm $N_G(Q)/QC_G(Q)$ có một nhóm con $p$-nhúng mạnh, nên đồ thị các $p$-nhóm con Sylow của nó có nhiều phần (@lem:fusn-embedded).
- Với $P = D_4$, có ba kiểu (@cor:fusn-dihedral).
- Frobenius: $G$ là $p$-lũy linh khi và chỉ khi mọi $N_G(Q)/C_G(Q)$ là $p$-nhóm, và khi và chỉ khi $P$ kiểm soát fusion của chính nó (@thm:fusn-frobenius).
- Thompson: với $p$ lẻ, chỉ cần $N_G(J(P))$ và $C_G(Z(P))$ là $p$-lũy linh (@thm:fusn-thompson). Lý do là một $p$-nhóm abel không thể giữ cố định quá nhiều vectơ (@lem:fusn-fixed-vectors). Với $p = 2$, nhóm $S_4$ là một phản ví dụ.
- Fusion của một nhóm hữu hạn là một hệ fusion bão hòa (@thm:fusn-saturated). Một số hệ bão hòa không đến từ nhóm hữu hạn nào.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c_g$ | phép liên hợp $x \mapsto gxg^{-1}$, thường là trên một nhóm con của $P$ | 5.2 |
| $\operatorname{Foc}_G(P)$ | nhóm con tiêu điểm, được sinh bởi các $x^{-1}y$ với $x, y \in P$ fusion với nhau trong $G$ | @def:fusn-focal |
| $V_1$, $V_2$ | hai nhóm con đẳng cấu với $V_4$ trong các ma trận tam giác của $\mathrm{GL}_3(2)$ | @eq:fusn-v1-v2 |
| $\mathcal{A}(P)$ | tập các nhóm con abel có cấp lớn nhất của $P$ | @def:pgrp-thompson-subgroup |
| $J(P)$ | nhóm con Thompson của $P$, được sinh bởi các phần tử của $\mathcal{A}(P)$ | @def:pgrp-thompson-subgroup |
| $O^p(G)$ | nhóm con chuẩn tắc nhỏ nhất có thương là một $p$-nhóm | @exr:tnsf-kernel |
| $\mathcal{F}_P(G)$ | hệ fusion của $G$ trên $P$ | @def:fusn-system |
| $\operatorname{Hom}_{\mathcal{F}}(A, B)$ | các cấu xạ $A \to B$ trong một hệ fusion | @def:fusn-system |
| $\operatorname{Aut}_{\mathcal{F}}(A)$ | nhóm các cấu xạ $A \to A$ trong một hệ fusion | 5.8 |
| $N_\varphi$ | nhóm con lớn nhất mà $\varphi$ có thể mở rộng lên | @eq:fusn-extension |
