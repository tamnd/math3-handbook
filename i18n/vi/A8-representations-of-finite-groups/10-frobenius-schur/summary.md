---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/summary.md
source_hash: "916f1c0a"
translator: agent
reviewed_by: ""
---

- Một biểu diễn bất khả quy có kiểu thực nếu các ma trận thực cho ra nó, kiểu phức nếu đặc trưng của nó không nhận giá trị thực, và kiểu quaternion trong trường hợp còn lại (@def:fsi-type).
- $\chi$ nhận giá trị thực đúng khi $V \cong V^*$, đúng khi $V$ có một dạng bất biến khác không. Dạng đó duy nhất sai khác một vô hướng, và nó đối xứng với kiểu thực và thay phiên với kiểu quaternion (@prop:fsi-self-dual, @prop:fsi-form-type, @thm:fsi-real-realizable).
- Chỉ số $\nu(\chi) = \frac{1}{|G|}\sum_g \chi(g^2)$ bằng $1$, $0$ hoặc $-1$ với ba kiểu (@thm:fsi-indicator).
- Số căn bậc hai của $g$ là $\sum_\chi \nu(\chi)\chi(g)$, và $S_n$ có $\sum_\lambda f^\lambda$ phần tử có bình phương $1$ (@thm:fsi-square-roots, @cor:fsi-symmetric-involutions).
- Số đặc trưng bất khả quy nhận giá trị thực bằng số lớp thực (@prop:fsi-real-count, @cor:fsi-odd-order).
- $\mathbb{R}[G]$ có một nhân tử trên $\mathbb{R}$, $\mathbb{H}$ hoặc $\mathbb{C}$ cho mỗi đặc trưng kiểu thực hoặc kiểu quaternion, hoặc mỗi cặp kiểu phức. Chỉ số Schur $m_{\mathbb{Q}}(\psi)$ bằng $2$ với $Q_8$ (@thm:fsi-real-wedderburn, @def:fsi-schur-index).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\nu(\chi)$ | chỉ số Frobenius-Schur của một đặc trưng $\chi$ | @sec:fsi-indicator |
| $W_{\mathbb{C}}$ | phức hóa của một biểu diễn thực $W$ | @sec:fsi-real-algebra |
| $m_F(\chi)$ | chỉ số Schur của $\chi$ trên trường $F$ | @sec:fsi-real-algebra |
