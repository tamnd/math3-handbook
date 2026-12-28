---
title: "Tóm tắt"
source: content/A15-finite-group-theory/07-fitting-subgroups/summary.md
source_hash: "06e9f4ce"
translator: agent
reviewed_by: ""
---

- Tích của hai nhóm con chuẩn tắc lũy linh là lũy linh (@thm:gfit-fitting). Vậy mỗi nhóm hữu hạn có một nhóm con chuẩn tắc lũy linh lớn nhất $F(G)$, là tích của các $p$-lõi $O_p(G)$.
- $F(G)$ là tập các phần tử tác động như phép đồng nhất lên mọi nhân tử chính (@thm:gfit-chief). Trong một nhóm giải được, nó chứa tâm hóa tử của nó (@thm:gfit-solvable). Hơn nữa, $F(G/\Phi(G)) = F(G)/\Phi(G)$ (@prop:gfit-frattini).
- Hai nhóm con á chuẩn tắc sinh ra một nhóm con á chuẩn tắc (@thm:gfit-join). Định lý Baer: $x \in F(G)$ khi và chỉ khi $x$ và mỗi liên hợp của $x$ sinh ra một nhóm lũy linh (@thm:gfit-baer).
- Các thành phần khác nhau giao hoán với nhau, và $E(G)$ là tích của chúng (@thm:gfit-layer).
- $F^*(G) = E(G)F(G)$ chứa tâm hóa tử của nó trong mọi nhóm hữu hạn (@thm:gfit-bender). Nó là tập các phần tử tác động lên mỗi nhân tử chính như một tự đẳng cấu trong (@thm:gfit-inner).
- Nếu $G$ là $p$-giải được và $O_{p'}(G) = 1$, thì $C_G(O_p(G)) \le O_p(G)$ (@thm:gfit-hall-higman). Với một $p$-nhóm con $R$ của một nhóm $p$-giải được $G$, ta có $O_{p'}(N_G(R)) \le O_{p'}(G)$ (@thm:gfit-local-core).
- $G$ là hầu đơn khi và chỉ khi $F^*(G)$ là một nhóm đơn không abel (@prop:gfit-almost-simple). Với một nhóm đơn hữu hạn không abel $T$, ta có $\operatorname{Aut}(T^k) \cong \operatorname{Aut}(T) \wr S_k$ (@thm:gfit-power).
- Với $n \ne 2, 6$, mỗi tự đẳng cấu của $S_n$ là một tự đẳng cấu trong và $\operatorname{Aut}(S_n) \cong S_n$ (@thm:gfit-aut-symmetric). Với $n = 6$, sáu hệ năm bộ ghép cặp cho một tự đẳng cấu ngoài, và $|\operatorname{Aut}(S_6)| = 1440$ (@thm:gfit-s6).
- Phía trên căn giải được là một tích của các nhóm đơn không abel, một phần các tự đẳng cấu ngoài của chúng, và một nhóm hoán vị (@thm:gfit-radical-series).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $O_p(G)$ | $p$-lõi của một nhóm hữu hạn $G$, tức là $p$-nhóm con chuẩn tắc lớn nhất của nó | @def:gfit-core |
| $F(G)$ | nhóm con Fitting, tức là nhóm con chuẩn tắc lũy linh lớn nhất | @def:gfit-fitting |
| $E(G)$ | tầng, tức là tích của các thành phần | 7.4 |
| $F^*(G)$ | nhóm con Fitting suy rộng $E(G)F(G)$ | @def:gfit-generalized |
| $O_{p'}(G)$ | nhóm con chuẩn tắc lớn nhất có cấp nguyên tố cùng nhau với $p$ | 7.6 |
| $O_{p',p}(G)$ | nghịch ảnh trong $G$ của $O_p(G/O_{p'}(G))$ | 7.6 |
| $\operatorname{Inn}(T)$, $\operatorname{Out}(T)$ | nhóm các tự đẳng cấu trong, và thương $\operatorname{Aut}(T)/\operatorname{Inn}(T)$ | 7.7 |
| $R(G)$ | căn giải được, tức là nhóm con chuẩn tắc giải được lớn nhất | @def:gfit-radical |
