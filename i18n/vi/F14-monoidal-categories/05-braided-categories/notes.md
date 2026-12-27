---
title: Ghi chú
source: content/F14-monoidal-categories/05-braided-categories/notes.md
source_hash: "88f74b38"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1897, Moore cho một trình bày của $S_n$ bằng $n - 1$ phần tử sinh [@moore1897]. Năm 1925, Artin định nghĩa các bện bằng các sợi chỉ giữa hai đường thẳng song song, và tìm ra các phần tử sinh và các quan hệ của $B_n$ [@artin1925]. Các chứng minh đầu tiên của ông dựa vào trực giác, và năm 1947 ông trở lại với chúng [@artin1947]. Năm 1967, Yang gặp một dạng của @eq:brcr-yang-baxter có tham số khi nghiên cứu các hạt trên một đường thẳng [@yang1967], và năm 1972, Baxter gặp nó khi nghiên cứu một mô hình trên một lưới [@baxter1972]. Các phạm trù monoidal đối xứng có trước các phạm trù bện. Năm 1963, Mac Lane nghiên cứu tính nhất quán cho chúng [@maclane1963natural]. Joyal và Street đưa ra các phạm trù bện và liên hệ chúng với các nhóm bện [@joyalstreet1993]. Khái niệm tâm là của Drinfeld, nhưng ông không công bố nó. Nó xuất hiện trong một bài báo của Joyal và Street năm 1991 [@joyalstreet1991c].

## Đi tiếp từ đây

Mục 6.7 xây dựng các biểu diễn của nhóm bện từ các ghép cặp phẳng. Trong Mục 9.7, một phép bện trên các môđun của một đại số Hopf đến từ một phần tử, gọi là R-ma trận.

## Mathlib

Mathlib [@mathlib2026] có các lớp `BraidedCategory`, `SymmetricCategory` và `Functor.Braided`, và @thm:brcr-yang-baxter là `BraidedCategory.yang_baxter`. Thư viện này cũng có `HalfBraiding`, `Center`, `CommMon` và `MarkovCategory`. Ở đó, chúng tôi không tìm thấy nhóm bện, phạm trù các bện hay định lý Fox.

## Sách khác

Chương 1 của [@kasselturaev2008] trình bày các bện trong không gian. Trong [@etingof2015], Mục 7.13 định nghĩa tâm, và Chương 8 trình bày các phạm trù bện. Fritz [@fritz2020] xây dựng một phần của lý thuyết xác suất trong các phạm trù Markov.
