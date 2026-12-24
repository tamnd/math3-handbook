---
title: "Tóm tắt"
source: content/A9-lie-algebras/04-killing-form/summary.md
source_hash: "ff55f330"
translator: agent
reviewed_by: ""
---

- Một môđun $V$ của $L$ cho dạng vết $\beta_V(x, y) = \operatorname{tr}(x_Vy_V)$, và môđun phụ hợp cho dạng Killing $\kappa$ (@def:kill-trace-form, @def:kill-killing-form). Các dạng vết đối xứng và bất biến (@prop:kill-invariant). Vậy không gian trực giao của một iđêan là một iđêan (@prop:kill-perp-ideal), và $\kappa_I$ là thu hẹp của $\kappa_L$ lên một iđêan $I$ (@prop:kill-ideal-restriction).
- $\kappa$ là $2n\operatorname{tr}(xy)$ trên $\mathfrak{sl}_n$, $(n - 2)\operatorname{tr}(xy)$ trên $\mathfrak{so}_n$ và $(2n + 2)\operatorname{tr}(xy)$ trên $\mathfrak{sp}_{2n}$ (@prop:kill-sl-n, @prop:kill-classical).
- Trong đặc số $0$, $L$ giải được khi và chỉ khi $\kappa([L, L], L) = 0$ (@cor:kill-solvable-killing, @prop:kill-solvable-converse). Chứng minh dùng bổ đề vết (@lem:kill-trace-lemma) và định lý Engel.
- Trong đặc số $0$, $L \neq 0$ nửa đơn khi và chỉ khi $\kappa$ không suy biến (@thm:kill-cartan-semisimple).
- Một đại số nửa đơn là tổng trực tiếp của các iđêan đơn của nó (@thm:kill-simple-ideals). Các iđêan của nó là các tổng của chúng, và $L = [L, L]$ (@cor:kill-ideals).
- Mọi phép suy dẫn của một đại số nửa đơn là trong (@thm:kill-derivations-inner).
- Trên $\mathbb{R}$ ký số của $\kappa$ là một bất biến (@prop:kill-iso). Nó phân biệt $\mathfrak{sl}_2(\mathbb{R})$ với $\mathfrak{so}_3$ (@cor:kill-real-forms).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\beta_V$ | dạng vết của một môđun $V$ của một đại số Lie, $\operatorname{tr}(x_V y_V)$ | @sec:kill-trace-forms |
| $\kappa$ | dạng Killing của một đại số Lie, $\operatorname{tr}(\operatorname{ad} x \operatorname{ad} y)$ | @sec:kill-trace-forms |
| $U^{\perp}$ | không gian trực giao của một không gian con $U$ của một đại số Lie đối với một dạng bất biến đối xứng | @sec:kill-trace-forms |
| $\operatorname{rad} \kappa$ | căn của dạng Killing, các phần tử trực giao với toàn bộ đại số Lie | @sec:kill-trace-forms |
