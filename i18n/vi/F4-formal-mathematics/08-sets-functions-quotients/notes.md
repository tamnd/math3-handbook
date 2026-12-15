---
title: Ghi chú
source: content/F4-formal-mathematics/08-sets-functions-quotients/notes.md
source_hash: "108f5d6f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Lý thuyết kiểu đơn giản của Church năm 1940 coi một tập hợp là một hàm từ một kiểu tới kiểu các giá trị chân lý, như Mục 8.1 làm. Nó có một tiên đề ngoại diên cho các hàm [@church1940]. Năm 1967, Bishop viết rằng một tập hợp được cho bởi một quy tắc cho các phần tử của nó cùng với một quan hệ bằng nhau giữa chúng [@bishop1967]. Lý thuyết kiểu tiếp nhận ý tưởng này: một kiểu kèm một quan hệ tương đương, về sau gọi là setoid, đóng vai một thương trong các lý thuyết không có kiểu thương. Lý thuyết kiểu của Martin-Löf [@martinlof1984] không có kiểu thương, và ở dạng nội hàm của nó, tính ngoại diên của hàm không chứng minh được. Lean cho nhân kiểm tra các kiểu thương của Mục 8.6, và tính ngoại diên của hàm trở thành một định lý. *Theorem Proving in Lean 4* giải thích phép dựng này trong chương về tiên đề và tính toán [@avigad2024tpil]. Ngay từ những năm đầu, Mathlib đã xây dựng các tập hữu hạn trên đa tập, và đa tập như một thương của các danh sách [@mathlib2020]. Lập luận đường chéo của @exr:sfq-cantor có từ bài báo năm 1891 của Cantor [@cantor1891].

## Đi tiếp từ đây

A2, Chương 2 xây dựng các không gian thương, và A3, Chương 3 xây dựng các nhóm thương. Mathlib xây dựng cả hai trên các kiểu thương của Mục 8.6, và viết chúng là `V ⧸ W` và `G ⧸ N`. F3 quay lại với tập hợp như khái niệm cơ bản, với các tiên đề của Zermelo và Fraenkel, và so sánh chúng với các kiểu của cuốn sách này. Chương 9 hình thức hóa một chương của đại số tuyến tính, với các tập vectơ, các ánh xạ tuyến tính dưới dạng cấu trúc đóng gói, và các tương đương.

## Sách khác

*Mathematics in Lean* [@avigad2020mil] bàn về tập hợp và hàm trong chương về tập hợp và hàm, với nhiều bài tập về ảnh và nghịch ảnh, và quay lại với tập hữu hạn và thương ở các chương sau. *Theorem Proving in Lean 4* [@avigad2024tpil] trình bày các thành phần nguyên thủy `Quot`, `Quot.lift` và `Quot.sound`, và chứng minh của `funext` từ chúng.
