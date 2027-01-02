---
title: "Ghi chú"
source: content/T6-class-field-theory/01-tate-cohomology/notes.md
source_hash: "eeee7856"
translator: agent
reviewed_by: ""
---

## Lịch sử

Milne trích lời Mac Lane về sự khởi đầu của chủ đề này [@milne2020, Introduction, Notes]. Khoảng năm 1948, Artin nói rằng đối đồng điều của nhóm phải có một ứng dụng trong lý thuyết trường lớp. Hochschild và Nakayama dùng đối đồng điều thay cho các lập luận với nhóm Brauer [@hochschildnakayama1952]. Năm 1952, Tate nối đồng điều và đối đồng điều của một nhóm hữu hạn thành một dãy khớp dài duy nhất. Với ánh xạ hạn chế và đồng cấu chuyển, ông đưa ra một dạng mới của lý thuyết trường lớp [@milne2020, Introduction, Notes].

Bài báo của Tate [@tate1952] chứng minh định lý $\widehat{H}^r(G, \mathbb{Z}) \cong \widehat{H}^{r+2}(G, C)$ của ông trong Chương 2 chỉ ở các bậc $r \geq 0$, vì chưa có tài liệu in nào trình bày các nhóm ở bậc âm. Cách dựng các nhóm ở mọi bậc xuất hiện lần đầu trong sách của Cartan và Eilenberg, theo các ý tưởng của Tate [@milne2020, Chapter II, Notes] [@cartaneilenberg1956].

Định lý cơ sở chuẩn tắc cổ hơn [@milne2022, Chapter 5, Notes after Theorem 5.18]. Eisenstein phát biểu nó cho các trường hữu hạn năm 1850, và Hensel chứng minh nó cho các trường này năm 1888. Dedekind dùng cơ sở chuẩn tắc của các trường số năm 1880, không có chứng minh tổng quát. Noether chứng minh định lý cho một số trường vô hạn [@noether1932], và Deuring đưa ra một chứng minh cho mọi trường [@deuring1933].

## Đi tiếp từ đây

Chương 2 định nghĩa tích cup trên các nhóm $\widehat{H}^q$ và chứng minh định lý của Tate bằng @thm:tcoh-vanishing. Chương 3 tính nhóm Brauer của một trường địa phương bằng thương Herbrand, và Chương 7 dùng thương Herbrand cho các phần tử khả nghịch và các idele của các trường toàn cục.

Mathlib dựng đối đồng điều Tate từ một phức cố định, với dãy khớp dài của nó và sự trùng khớp với các nhóm cũ [@mathlib2026]. Nó có đồng cấu chuyển `MonoidHom.transfer` bằng các đại diện của lớp kề. Chúng tôi không tìm thấy trong đó giải thức đầy đủ, ánh xạ hạn chế trên các nhóm Tate, thương Herbrand hay định lý cơ sở chuẩn tắc.

## Sách khác

[@milne2020, Chapter II] trình bày cùng nội dung, và chứng minh @thm:tcoh-vanishing bằng một nhóm giải được. [@sharifi2026, Chapter 1] định nghĩa các nhóm Tate từ đồng điều và đối đồng điều, tính chúng bằng một giải thức vô hạn về hai phía, và chứng minh định lý của Nakayama và Tate trong @rem:tcoh-nakayama-tate. [@milne2022, Chapter 5] chứng minh định lý cơ sở chuẩn tắc bằng một lập luận cho mọi trường.
