---
title: Ghi chú
source: content/F5-computability/05-lambda-calculus/notes.md
source_hash: "f85fe6ab"
translator: agent
reviewed_by: ""
---

## Lịch sử

Church đưa ra ký hiệu λ năm 1932, trong một hệ logic [@church1932]. Kleene và Rosser chứng minh hệ đó mâu thuẫn năm 1935 [@kleenerosser1935], và phép tính thuần túy còn tồn tại. Church và Rosser chứng minh tính hợp lưu năm 1936 [@churchrosser1936], và Church dùng các hàm λ-định nghĩa được để đưa ra bài toán không quyết định được đầu tiên [@church1936a]. Kleene chứng minh rằng chúng là các hàm đệ quy tổng quát [@kleene1936a], và Turing chứng minh rằng chúng là các hàm mà máy của ông tính [@turing1937a]. Schönfinkel loại bỏ biến ràng buộc năm 1924 [@schonfinkel1924], và Curry xây dựng logic tổ hợp từ năm 1930 [@curry1930]. Chứng minh bằng phép rút gọn song song là của Tait và Martin-Löf, và tam giác là của Takahashi [@takahashi1995].

## Đi tiếp từ đây

Chương 6 chứng minh rằng bài toán dừng không quyết định được, và do đó việc một hạng thức có dạng chuẩn hay không cũng vậy (@exr:lcalc-undecidable). Chương 8 chứng minh định lý đệ quy của Kleene, tức định lý điểm bất động của chương này cho các chương trình. F7 phát triển lại phép tính không kiểu, thêm kiểu cho các hạng thức, chứng minh rằng các hạng thức có kiểu đều chuẩn hóa được, và đọc các hạng thức có kiểu như các chứng minh.

## Sách khác

[@barendregt1984] là tài liệu tham khảo cho phép tính không kiểu. [@hindley2008] trình bày λ-hạng thức và tổ hợp tử song song với nhau. Mathlib không có phép tính λ không kiểu; `Nat.Partrec` của nó là đích của @thm:lcalc-equivalence [@mathlib2026].
