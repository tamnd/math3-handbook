---
title: Tóm tắt
source: content/A5-galois-theory/10-computing-galois-groups/summary.md
source_hash: "f1a3d0cb"
translator: agent
reviewed_by: ""
---

- Biệt thức của $f = a\prod(x - \alpha_i)$ là $\Delta = a^{2n-2}\delta^2$ với $\delta = \prod_{i<j}(\alpha_i - \alpha_j)$ (@def:cgal-discriminant). Nó nằm trong $K$ và có được từ kết thức của $f$ và $f'$, không cần các nghiệm (@prop:cgal-cubic-formula, @alg:cgal-discriminant). Với $x^3 + px + q$, nó là $-4p^3 - 27q^2$.
- Một hoán vị $\sigma$ của các nghiệm biến $\delta$ thành $\operatorname{sgn}(\sigma)\delta$. Vậy nhóm của $f$ nằm trong $A_n$ đúng khi $\Delta$ là một bình phương trong $K$ (@thm:cgal-discriminant-square).
- Một đa thức bậc ba bất khả quy có nhóm $A_3$ khi $\Delta$ là một bình phương và $S_3$ trong trường hợp còn lại (@thm:cgal-cubic). Đa thức bậc ba phải bất khả quy (@pit:cgal-cubic-reducible).
- Các nhóm con bắc cầu của $S_4$ là $S_4$, $A_4$, $D_4$, $C_4$ và $V_4$ (@prop:cgal-transitive-s4). Giải thức bậc ba có các nghiệm $\alpha_1\alpha_2 + \alpha_3\alpha_4$ và hai liên hợp của nó (@def:cgal-resolvent-cubic). Các nghiệm hữu tỉ của nó cùng với $\Delta$ phân biệt năm nhóm (@thm:cgal-quartic, @prop:cgal-c4-d4, @alg:cgal-quartic, @ex:cgal-quartic-groups).
- Định lý Dedekind: nếu $p \nmid \Delta(f)$, bậc của các nhân tử của $f$ modulo $p$ là độ dài các chu trình của một phần tử của nhóm (@thm:cgal-dedekind). Các mẫu cho các cận dưới của nhóm, và hai mẫu thường buộc nhóm là $S_n$ (@ex:cgal-quintic-s5). Đa thức bậc bốn $x^4 + 1$ khả quy modulo mọi số nguyên tố (@prop:cgal-x4-plus-1).
- Định lý Chebotarev: các số nguyên tố có lớp Frobenius là $C$ có mật độ $\lvert C\rvert/\lvert G\rvert$ (@thm:cgal-chebotarev). Vậy mỗi kiểu chu trình xuất hiện làm mẫu với mật độ bằng tỉ lệ của nó trong $G$ (@cor:cgal-frobenius-density). Đếm các mẫu modulo nhiều số nguyên tố cho một phỏng đoán về nhóm.
- Giải thức của $f$ ứng với một đa thức $F$ theo $n$ biến có các nghiệm là các giá trị của $F$ tại các nghiệm đã hoán vị, một nghiệm cho mỗi lớp kề của nhóm con ổn định $H$ (@def:cgal-resolvent). Một nghiệm hữu tỉ đơn đặt nhóm vào một liên hợp của $H$ (@prop:cgal-resolvent-root). Giải thức bậc sáu quyết định một đa thức bậc năm bất khả quy có giải được không, tức là nhóm của nó có nằm trong một liên hợp của $F_{20}$ không, khi nghiệm hữu tỉ của nó là nghiệm đơn (@prop:cgal-quintic-f20, @prop:cgal-sextic-resolvent, @ex:cgal-sextic-four).
- Mọi nhóm abel hữu hạn là nhóm Galois của một trường con của một trường chia đường tròn (@thm:cgal-abelian-inverse). Định lý bất khả quy Hilbert cho $S_n$ với mọi $n$ (@prop:cgal-hilbert-irreducibility). Câu hỏi mọi nhóm hữu hạn có xuất hiện trên $\mathbb{Q}$ không là bài toán Galois ngược, vẫn còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Delta(f)$, $\Delta$ | biệt thức của $f$ | @sec:cgal-discriminant |
| $\delta$ | tích các hiệu $\alpha_i - \alpha_j$ với $i < j$ | @sec:cgal-discriminant |
| $\theta_1, \theta_2, \theta_3$ | các nghiệm $\alpha_1\alpha_2 + \alpha_3\alpha_4$, $\alpha_1\alpha_3 + \alpha_2\alpha_4$, $\alpha_1\alpha_4 + \alpha_2\alpha_3$ của giải thức bậc ba | @sec:cgal-quartics |
| $R$ | giải thức bậc ba của một đa thức bậc bốn | @sec:cgal-quartics |
| $\tau F$ | đa thức $F$ với các biến được hoán vị bởi $\tau$ | @sec:cgal-resolvents |
| $R_F$ | giải thức của $f$ ứng với $F$ | @sec:cgal-resolvents |
| $F_{20}$ | nhóm các ánh xạ $k \mapsto ak + b$ của $\mathbb{Z}/5$ | @sec:cgal-resolvents |
