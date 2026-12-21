---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/notes.md
source_hash: "14dc5852"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frobenius và Schur đưa ra chỉ số này năm 1906 [@frobeniusschur1906]. Họ chứng minh rằng với một đặc trưng bất khả quy, tổng của $\chi(g^2)$ trên nhóm bằng $|G|$, $0$ hoặc $-|G|$, và dấu của nó quyết định biểu diễn có tương đương với một biểu diễn thực hay không. Trong cùng bài báo, họ đếm các căn bậc hai của một phần tử bằng các đặc trưng, như trong @thm:fsi-square-roots. Trước đó trong cùng tập san, Schur nghiên cứu các trường mà trên đó một biểu diễn có thể được viết ra [@schur1906]. Ở đó ông đưa ra chỉ số $m_F(\chi)$ và chứng minh rằng nó chia hết $\chi(1)$.

## Đi tiếp từ đây

Chương 9 dựng các biểu diễn bất khả quy của $S_n$ trên $\mathbb{Q}$ (@cor:ytab-rational), và @cor:fsi-symmetric-involutions dùng điều này. Chương 11 làm việc trên các trường có đặc số dương.

Trong Mathlib [@mathlib2026], `QuaternionGroup n` là nhóm quaternion suy rộng cấp $4n$, với `QuaternionGroup.orderOf_xa` và `QuaternionGroup.xa_sq` cho các phần tử cấp $4$ của nó, như trong @exr:fsi-lean-quaternion. Định lý `Representation.char_dual` nói rằng đối ngẫu có đặc trưng $g \mapsto \chi(g^{-1})$, bước đầu tiên của @prop:fsi-self-dual. Chỉ số Frobenius-Schur và chỉ số Schur chưa có trong Mathlib.

## Sách khác

[@isaacs1976, Chapter 4] chứng minh @thm:fsi-indicator và @thm:fsi-square-roots. [@isaacs1976, Chapter 10] phát triển chỉ số Schur trên một trường bất kỳ có đặc số $0$. [@serre1977, Section 13.2] xét trường $\mathbb{R}$ và ba kiểu. [@fultonharris1991, Lecture 3] mô tả các biểu diễn thực và quaternion bằng các dạng bất biến.
