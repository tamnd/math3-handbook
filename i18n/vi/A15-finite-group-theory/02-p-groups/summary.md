---
title: "Tóm tắt"
source: content/A15-finite-group-theory/02-p-groups/summary.md
source_hash: "8b338bda"
translator: agent
reviewed_by: ""
---

- Trong một $p$-nhóm, mọi nhóm con chuẩn tắc khác 1 đều có giao không tầm thường với tâm, và mọi nhóm con tối đại đều chuẩn tắc và có chỉ số $p$ (@lem:pgrp-basic).
- Bổ đề ba nhóm con cho $[\gamma_i, \gamma_j] \le \gamma_{i+j}$. Trong lớp 2, hoán tử là song tuyến tính, và $(xy)^n = x^ny^n[y, x]^{n(n-1)/2}$ (@lem:pgrp-three-subgroups, @thm:pgrp-lower-central, @prop:pgrp-class-two).
- Nhóm con Frattini gồm các phần tử mà không tập sinh nào cần đến. Nó lũy linh (@thm:pgrp-nongenerators, @thm:pgrp-frattini-nilpotent).
- Với một $p$-nhóm, $P/\Phi(P)$ là một không gian vectơ trên $\mathbb{F}_p$. Các cơ sở của nó là ảnh của các tập sinh không có phần tử thừa. Một tự đẳng cấu có cấp nguyên tố cùng nhau với $p$ và tầm thường trên không gian này thì tầm thường (@thm:pgrp-burnside-basis, @thm:pgrp-coprime-automorphism).
- Một nhóm con chuẩn tắc abel tối đại $A$ là tâm hóa tử của chính nó, và $n \le a(a+1)/2$ với $|P| = p^n$ và $|A| = p^a$ (@thm:pgrp-self-centralizing, @cor:pgrp-abelian-bound).
- Một $p$-nhóm không abel có một nhóm con cyclic chỉ số $p$ là $M_{p^n}$, hoặc $p = 2$ và nó là nhị diện, nửa nhị diện hoặc quaternion suy rộng. Một $p$-nhóm chỉ có một nhóm con cấp $p$ là cyclic hoặc quaternion suy rộng (@thm:pgrp-cyclic-maximal, @thm:pgrp-unique-subgroup).
- Một nhóm siêu đặc biệt là một không gian symplectic cùng một ánh xạ lũy thừa. Với mỗi cấp $p^{1+2n}$, có hai nhóm như thế (@thm:pgrp-extraspecial).
- Có ít nhất $p^{(2/27)n^3 - 2n^2}$ nhóm cấp $p^n$, ngay cả khi chỉ xét các nhóm có nhóm con Frattini abel sơ cấp và nằm trong tâm (@thm:pgrp-higman).
- Một 2-nhóm không abel với $|P : P'| = 4$ là nhị diện, nửa nhị diện hoặc quaternion suy rộng (@thm:pgrp-maximal-class).
- Các $p$-nhóm con Sylow của $S_n$ là các tích của những tích vòng hoa lặp. Khi viết $n$ trong cơ số $p$, mỗi đơn vị trong các chữ số ứng với một tích vòng hoa lặp (@thm:pgrp-sylow-symmetric).
- Phép gom nhân trong một $p$-nhóm bằng các quy tắc của một dãy tâm (@alg:pgrp-collection).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\gamma_i(G)$ | số hạng thứ $i$ của dãy tâm dưới của $G$ | @sec:pgrp-commutators |
| $\Phi(G)$ | nhóm con Frattini của $G$ | @sec:pgrp-frattini |
| $P^p$ | nhóm con được sinh bởi các lũy thừa bậc $p$ trong $P$ | @sec:pgrp-frattini |
| $d(P)$ | số phần tử sinh nhỏ nhất của $P$ | @sec:pgrp-frattini |
| $\mathcal{A}(P)$ | tập các nhóm con abel của $P$ có cấp lớn nhất | @sec:pgrp-abelian |
| $J(P)$ | nhóm con Thompson của $P$ | @sec:pgrp-abelian |
| $SD_{2^n}$ | nhóm nửa nhị diện cấp $2^n$ | @sec:pgrp-cyclic |
| $Q_{2^n}$ | nhóm quaternion suy rộng cấp $2^n$ | @sec:pgrp-cyclic |
| $M_{p^n}$ | nhóm không abel cấp $p^n$ với $srs^{-1} = r^{1 + p^{n-2}}$ và $s^p = 1$ | @sec:pgrp-cyclic |
| $H \circ K$ | tích tâm của $H$ và $K$ | @sec:pgrp-extraspecial |
| $p_+^{1+2n}$, $p_-^{1+2n}$ | hai nhóm siêu đặc biệt cấp $p^{1+2n}$ | @sec:pgrp-extraspecial |
| $P_k$ | tích vòng hoa lặp của $k$ bản sao của $\mathbb{Z}/p$ | @sec:pgrp-symmetric |
| $\nu_p(m)$ | số mũ của $p$ trong $m$ | @sec:pgrp-symmetric |
