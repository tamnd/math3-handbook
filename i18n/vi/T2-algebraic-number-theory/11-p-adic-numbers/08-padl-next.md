---
title: "Những gì tiếp theo"
source: content/T2-algebraic-number-theory/11-p-adic-numbers/08-padl-next.md
source_hash: "a8e3fda8"
translator: agent
reviewed_by: ""
---

Một mở rộng hữu hạn $F$ của $\mathbb{Q}_p$ được gọi là một *trường địa phương*. Theo @thm:padl-local-degree, các bổ sung đầy đủ $K_{\mathfrak{p}}$ là các trường địa phương. Cho $L/K$ là một mở rộng của các trường số. Khi đó một nguyên tố $\mathfrak{P}$ của $L$ trên $\mathfrak{p}$ cho một mở rộng $L_{\mathfrak{P}}/K_{\mathfrak{p}}$. T5 chứng minh ba sự kiện về các trường địa phương.

- *Mỗi lần một nguyên tố.* Một trường địa phương có một nguyên tố, nên các số nguyên của nó là một miền iđêan chính và $n = ef$. Mở rộng là *không phân nhánh* nếu $e = 1$ và *phân nhánh hoàn toàn* nếu $f = 1$. Mọi mở rộng của các trường địa phương là một mở rộng không phân nhánh, rồi tiếp theo là một mở rộng phân nhánh hoàn toàn.
- *Các mở rộng không phân nhánh dễ hiểu.* Với mỗi $f$, sai khác đẳng cấu, có đúng một mở rộng không phân nhánh của $\mathbb{Q}_p$ có bậc $f$. Nó được sinh bởi các căn của đơn vị có cấp $p^f - 1$. Nhóm Galois của nó là cyclic, và phần tử Frobenius của Mục 4.8 sinh ra nhóm này.
- *Nhóm phân rã là một nhóm Galois.* Nếu $L/K$ là Galois thì nhóm phân rã của $\mathfrak{P}$ trong Mục 4.7 là nhóm Galois của $L_{\mathfrak{P}}/K_{\mathfrak{p}}$.

Để dùng mọi chỗ cùng nhau, người ta ghép mọi bổ sung đầy đủ lại. Một *adele* của $\mathbb{Q}$ là một họ $(x_\infty, x_2, x_3, x_5, \dots)$ với $x_\infty \in \mathbb{R}$, $x_p \in \mathbb{Q}_p$, và $x_p \in \mathbb{Z}_p$ với mọi $p$ trừ hữu hạn số. Một *idele* là một adele có một adele nghịch đảo. Một số hữu tỉ khác không $x$ cho idele $(x, x, x, \dots)$, vì $x$ khả nghịch trong $\mathbb{Z}_p$ với mọi $p$ trừ hữu hạn số. Công thức tích nói rằng các idele này nằm trong hạt nhân của ánh xạ $(x_v) \mapsto \prod_v \lvert x_v \rvert_v$. Các idele của một trường số $K$ được định nghĩa theo cùng cách với mọi chỗ của $K$. T6 xây dựng lý thuyết trường các lớp trên nhóm này, và nhóm lớp iđêan của $K$ là một trong các nhóm thương của nó.
