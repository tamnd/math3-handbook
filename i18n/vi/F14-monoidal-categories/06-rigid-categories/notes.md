---
title: Ghi chú
source: content/F14-monoidal-categories/06-rigid-categories/notes.md
source_hash: "eafd1b42"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1980, Kelly và Laplaza mô tả phạm trù đóng compact tự do trên một phạm trù, có kèm chứng minh [@kellylaplaza1980]. Năm 1989, Freyd và Yetter nghiên cứu các phạm trù pivotal ngặt [@freydyetter1989; @barrettwestbury1999]. Barrett và Westbury đưa ra các phạm trù cầu [@barrettwestbury1999].

Năm 1971, Temperley và Lieb gặp các quan hệ @eq:rgpv-tl-relations khi họ giải các mô hình trên các lưới phẳng [@temperleylieb1971]. Jones tìm ra cùng các quan hệ ấy một cách độc lập trong công trình của ông về các nhân tử con (subfactor) [@jones1983], và ông dùng chúng để định nghĩa một đa thức của các nút [@jones1985]. Các từ dạng chuẩn @eq:rgpv-normal là của ông, và Wenzl đưa ra các lũy đẳng của @exr:rgpv-idempotent [@ridoutsaintaubin2014]. Kauffman nhìn đại số này như một đại số gồm các hình, và ông tính đa thức của Jones bằng tổng trong @fig:rgpv-bracket [@kauffman1987; @abramsky2009].

Năm 1993, Bennett và năm người khác mô tả viễn tải lượng tử [@bennettetal1993]. Năm 2004, Abramsky và Coecke phát biểu nó trong các phạm trù đóng compact [@abramskycoecke2004]. Joyal, Street và Verity định nghĩa vết như một cấu trúc thêm vào, cho các phạm trù không nhất thiết có đối ngẫu [@joyalstreetverity1996].

## Đi tiếp từ đây

Chương 9 tìm các vật đối ngẫu và các cấu trúc pivotal cho các môđun của một đại số Hopf từ ánh xạ đối cực của nó. Chương 10 dùng @thm:rgpv-transformation-iso và @lem:rgpv-generator để tìm lại một nhóm hữu hạn từ các biểu diễn của nó.

## Mathlib

Mathlib [@mathlib2026] có `ExactPairing`, `HasRightDual` và `RigidCategory`, với tên của hai phía như trong @pit:rgpv-sides. Các đối tác là `rightAdjointMate`, các cặp liên hợp là `tensorLeftAdjunction` và `tensorRightAdjunction`, và @prop:rgpv-braided-duals nằm trong tệp `Rigid/Braided.lean`. Chúng tôi không tìm thấy ở đó các phạm trù pivotal, vết phạm trù hay cặp ghép phẳng.

## Sách khác

[@etingof2015] có các vật đối ngẫu trong Section 2.10 và các phạm trù tensor trong Chapter 4. Section 4.7 ở đó bàn về các vết. Vết trái của sách ấy là vết phải của ta, và các phạm trù cầu của sách ấy được định nghĩa bởi $\dim V = \dim V^*$. [@heunenvicary2019] phát triển các vật đối ngẫu và viễn tải lượng tử bằng hình. [@delignemilne1982] bàn về các phạm trù cứng đối xứng và các hàm tử tới các không gian vectơ. Proposition 1.17 ở đó là trường hợp đối xứng của @prop:rgpv-unit-simple.
