---
title: "Ghi chú"
source: content/G17-geometric-group-theory/05-ends-of-groups/notes.md
source_hash: "d894d9fd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, Freudenthal định nghĩa các đầu của một không gian tôpô và nghiên cứu các đầu của các nhóm tôpô [@freudenthal1931]. Hopf xét các nhóm rời rạc tác động lên các không gian trong một bài báo năm 1943 [@hopf1943]. Stallings chứng minh định lý cấu trúc cho các nhóm có nhiều hơn một đầu, trước hết cho các nhóm không xoắn [@stallings1968] và sau đó cho mọi nhóm hữu hạn sinh [@stallings1971].

Dunwoody tìm ra chứng minh bằng các lát cắt lồng nhau và mở rộng nó cho các đồ thị không phải là đồ thị Cayley [@dunwoody1982]. Chứng minh ngắn của @thm:gend-nested, dùng số lần cắt nhau nhỏ nhất, là của Krön [@kron2010]. Nó bắt nguồn từ công trình của ông cùng Dunwoody về các lát cắt bỏ đi các đỉnh. Ta theo bài báo của ông trong các Mục 5.5 và 5.6, và ông ghi nhận chứng minh ngắn của @lem:gend-finitely-many là của Thomassen và Woess. Để dựng cây, Krön dùng các khối đỉnh, còn ta dùng các lớp lát cắt. Năm 1971 Wall đã phỏng đoán rằng mọi nhóm hữu hạn sinh đều tiếp cận được [@wall1971]. Dunwoody chứng minh điều đó cho các nhóm trình bày hữu hạn [@dunwoody1985] và tìm ra một phản ví dụ cho trường hợp tổng quát [@dunwoody1993].

## Đi tiếp từ đây

Chương 6 đọc ra cấu trúc của $G$ từ cây của @thm:gend-structure-tree và chứng minh định lý Stallings. Chương 4 có một biên cho các nhóm hyperbolic, và biên này mịn hơn không gian các đầu. D3 xét các lát cắt trong các đồ thị hữu hạn, D12 xét các luồng, và G27 nghiên cứu các tập Cantor.

## Sách khác

Bridson và Haefliger xét các đầu trong [@bridsonhaefliger1999, Chapter I.8], Löh trong [@loh2017, Chapter 8], và Druţu và Kapovich trong [@drutukapovich2018, Chapters 9 and 20].

Mathlib có các đầu của một đồ thị với tên `SimpleGraph.end` [@mathlib2026], và `SimpleGraph.nonempty_ends_of_infinite` là một phần của @prop:gend-topology. Ta không tìm thấy các lát cắt lồng nhau hay cây cấu trúc ở đó.
