---
title: Ghi chú
source: content/F14-monoidal-categories/08-coends-day-convolution/notes.md
source_hash: "582ad0f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1960, Yoneda dùng mút và đối mút trong một bài báo về $\operatorname{Ext}$ [@loregian2021]. Năm 1970, Day xây dựng tích chập cho các phạm trù làm giàu trên một phạm trù monoidal đối xứng đóng [@day1970]. Năm 1986, Im và Kelly chứng minh tính chất phổ dụng của nó [@imkelly1986]. Năm 1981, Joyal đưa ra các loài cho một lý thuyết tổ hợp về các chuỗi lũy thừa hình thức [@joyal1981].

## Đi tiếp từ đây

Chương 11 xây dựng một đối đại số $B$ từ một hàm tử $\omega$ tới các không gian vectơ, với $\operatorname{Nat}(\omega, \omega \otimes V) \cong \operatorname{Hom}(B, V)$, và định lý Fubini được dùng cho phép nhân của $B$. Chương 12 thêm các tổng và các ảnh của lũy đẳng, như trong @sec:cody-karoubi, để xây dựng một phạm trù giống như các biểu diễn của $S_n$ với một số $t$ thay cho $n$.

## Mathlib

Mathlib [@mathlib2026] có các mút và đối mút là `end_` và `coend`, bao Karoubi là `Idempotents.Karoubi`, tích chập là `MonoidalCategory.DayConvolution` với hom trong của nó, và có `Profunctor`. Trong phiên bản mà chúng tôi trích dẫn, việc tìm kiếm không thấy @prop:cody-trace và @prop:cody-cauchy. Tệp về `DayFunctor` ghi tính chất phổ dụng của @thm:cody-day-universal là một việc còn phải làm.

## Sách khác

[@maclane1998, Chapters IX and X] có các mút, định lý Fubini và các mở rộng Kan. [@loregian2021] là cả một cuốn sách về phép tính này, với các profunctor ở Chương 5. [@riehl2016, Chapter 6] xây dựng các mở rộng Kan từ các giới hạn và đối giới hạn.
