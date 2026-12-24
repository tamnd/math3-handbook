---
title: "Tóm tắt"
source: content/A9-lie-algebras/03-nilpotent-solvable/summary.md
source_hash: "43e7032c"
translator: agent
reviewed_by: ""
---

- Dãy dẫn xuất $L^{(i)}$ lấy móc của mỗi số hạng với chính nó (@def:nsol-derived-series), và $L$ giải được khi dãy đi đến $0$ (@def:nsol-solvable). Đại số con, thương và mở rộng của các đại số giải được thì giải được, và tổng của các iđêan giải được cũng vậy (@prop:nsol-solvable-closed). Vậy $L$ có một iđêan giải được lớn nhất $\operatorname{Rad} L$ (@prop:nsol-radical).
- Dãy tâm dưới $L^i$ lấy móc với $L$ ở mỗi bước (@def:nsol-lower-central), và $L$ lũy linh khi dãy đi đến $0$ (@def:nsol-nilpotent). Các đại số lũy linh thì giải được (@prop:nsol-nilpotent-solvable), nhưng $\mathfrak{b}_2$ không lũy linh. Một $L \ne 0$ lũy linh có $Z(L) \ne 0$ (@prop:nsol-center).
- Nếu $x$ là một ma trận lũy linh, thì $\operatorname{ad} x$ lũy linh (@lem:nsol-ad-of-nilpotent). Một đại số Lie gồm các ánh xạ lũy linh nằm trong $\mathfrak{n}_n$ với một cơ sở thích hợp (@thm:nsol-engel-common, @cor:nsol-strict-triangular). Định lý Engel: $L$ lũy linh khi và chỉ khi mọi phần tử là ad-lũy linh (@thm:nsol-engel), trên mọi trường.
- Trên $\mathbb{C}$, một đại số giải được các ánh xạ có một vectơ riêng chung (@lem:nsol-invariance, @thm:nsol-lie). Vậy nó nằm trong $\mathfrak{b}_n$ với một cơ sở thích hợp (@cor:nsol-triangular), và $[L, L]$ lũy linh (@cor:nsol-derived-nilpotent). Các môđun bất khả quy hữu hạn chiều của nó có số chiều $1$ (@cor:nsol-irreducible-one).
- Định lý Lie không đúng trong đặc số $p$ (@prop:nsol-char-p) và trên $\mathbb{R}$. Đại số $\mathfrak{sl}_2$ có một cơ sở gồm các ma trận lũy linh và không lũy linh.
- Trên $\mathbb{C}$, số chiều của $[L, L]$ phân loại các đại số Lie có số chiều $3$ (@prop:nsol-dim-three).
- $L$ nửa đơn khi $L \ne 0$ và $\operatorname{Rad} L = 0$ (@def:nsol-semisimple). Nếu $L$ không giải được, thì $L/\operatorname{Rad} L$ nửa đơn (@prop:nsol-quotient-semisimple). Ngoài ra $L$ nửa đơn khi và chỉ khi nó không có iđêan abel khác không (@prop:nsol-no-abelian). Định lý Levi tách $\operatorname{Rad} L$ ra cùng một đại số con nửa đơn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L^{(i)}$ | số hạng thứ $i$ của dãy dẫn xuất của đại số Lie $L$, với $L^{(0)} = L$ và $L^{(i + 1)} = [L^{(i)}, L^{(i)}]$ | @sec:nsol-solvable |
| $L^{i}$ | số hạng thứ $i$ của dãy tâm dưới của đại số Lie $L$, với $L^0 = L$ và $L^{i+1} = [L, L^i]$ | @sec:nsol-nilpotent |
| $\operatorname{Rad} L$ | căn của một đại số Lie $L$ hữu hạn chiều, iđêan giải được lớn nhất của nó | @sec:nsol-solvable |
