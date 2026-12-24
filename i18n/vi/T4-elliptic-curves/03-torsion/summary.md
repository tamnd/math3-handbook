---
title: Tóm tắt
source: content/T4-elliptic-curves/03-torsion/summary.md
source_hash: "1dfccad4"
translator: agent
reviewed_by: ""
---

- Một điểm xoắn là một điểm có cấp hữu hạn. Các điểm cấp 2 có $y = 0$ (@prop:tors-order-two), và các điểm cấp 3 là các điểm uốn, các nghiệm của $\psi_3$ (@prop:tors-order-three-flex).
- Các đa thức chia $\psi_n$ được dựng bằng một hệ thức truy hồi (@def:tors-division-polynomial, @alg:tors-division). Trong đặc số 0, chúng triệt tiêu đúng trên $E[n] \setminus \{O\}$, và $x(nP) = \phi_n/\psi_n^2$ (@prop:tors-division-recursion). Trên $\mathbb{C}$, $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$.
- Trên $y^2 = x^3 + ax + b$ với hệ số nguyên, một điểm có cấp hữu hạn có tọa độ nguyên, và $y = 0$ hoặc $y^2 \mid 4a^3 + 27b^2$ (@thm:tors-nagell-lutz). Điều này cho một danh sách hữu hạn các ứng viên (@alg:tors-nagell-lutz), và nhóm con xoắn của $y^2 = x^3 + 1$ là $\mathbb{Z}/6\mathbb{Z}$ (@prop:tors-x3-plus-1).
- Chứng minh dùng các nhóm con $E(p^k)$ gồm các điểm có $x$ thỏa $v_p(x) \leq -2k$. Trong tọa độ $t = x/y$, phép cộng là phép cộng modulo $p^{5k}$, và $E(p)$ không có điểm xoắn, với mọi số nguyên tố $p$, kể cả 2 (@thm:tors-filtration).
- Phép rút gọn modulo một số nguyên tố $p \nmid 2(4a^3 + 27b^2)$ là một đồng cấu có hạt nhân $E(p)$, đơn ánh trên nhóm con xoắn, nên cấp của nhóm con xoắn chia hết mỗi $\#\tilde{E}(\mathbb{F}_p)$ (@thm:tors-reduction-injective, @alg:tors-reduce). Một đường cong có rút gọn tốt tại $p$ khi có một phương trình nào đó với hệ số nguyên có $p \nmid \Delta$ (@def:tors-good-reduction).
- Các điểm nguyên không nhất thiết có cấp hữu hạn: $y^2 = x^3 + 17$ có mười sáu điểm nguyên và nhóm con xoắn tầm thường. Định lý Siegel nói rằng chỉ có hữu hạn điểm nguyên (@thm:tors-siegel).
- Định lý Mazur liệt kê mười lăm nhóm xoắn có thể có trên $\mathbb{Q}$ (@thm:tors-mazur). Dạng chuẩn Tate cho một đường cong cho mỗi nhóm (@prop:tors-tate-normal-form).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E(\mathbb{Q})_{\mathrm{tors}}$ | nhóm con xoắn của $E(\mathbb{Q})$, gồm các điểm có cấp hữu hạn của nó | @sec:tors-points |
| $E[n]$ | nhóm con xoắn cấp $n$ của một đường cong eliptic, gồm các điểm $P$ với $nP = O$ | @sec:tors-points |
| $\psi_n$ | đa thức chia $\psi_n$, bằng không tại các điểm của $E[n]$ khác $O$ | @sec:tors-division |
| $\phi_n$ | đa thức $x\psi_n^2 - \psi_{n+1}\psi_{n-1}$, tử số của $x(nP)$ | @sec:tors-division |
| $\tilde{E}$ | rút gọn modulo $p$ của một đường cong có hệ số nguyên, một đường cong trên $\mathbb{F}_p$ | @sec:tors-reduction |
| $\tilde{P}$ | rút gọn modulo $p$ của một điểm của $E(\mathbb{Q})$, một điểm của đường cong rút gọn | @sec:tors-reduction |
