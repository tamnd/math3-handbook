---
title: "Ghi chú"
source: content/P5-information-theory/12-multiuser-channels/notes.md
source_hash: "9156d5c5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1971, tại một hội nghị chuyên đề ở Tsahkadsor, Rudolf Ahlswede và Edward van der Meulen nói về các kênh có nhiều bên gửi [@elgamalkim2010]. Miền cho hai bên gửi bắt nguồn từ bài nói của Ahlswede và từ luận án năm 1972 của Henry Liao tại Đại học Hawaii [@liao1973; @elgamalkim2010]. Bài báo năm 1974 của Ahlswede xét hai bên gửi và hai bên nhận [@ahlswede1974].

Bài báo năm 1972 của Thomas Cover có các đám mây [@cover1972]. Năm 1973, Patrick Bergmans chứng minh rằng các đám mây dùng được cho mỗi kênh suy giảm [@bergmans1973], và năm 1974 ông chứng minh phần đảo cho nhiễu chuẩn [@bergmans1974]. Về miền của một kênh suy giảm, El Gamal và Kim nêu tên Cover, Bergmans và một bài báo năm 1974 của Robert Gallager. El Gamal và Kim lấy từ bài báo này cận cho số giá trị của $U$ [@elgamalkim2010]. Bổ đề bà Gerber có nguồn gốc từ một bài báo năm 1973 của Aaron Wyner và Jacob Ziv [@wynerziv1973]. Định lý trong @exr:mbch-slepian-wolf là của David Slepian và Jack Wolf, cũng trong năm đó [@slepianwolf1973].

## Đi tiếp từ đây

Chương 11 cũng có dạng “một tốc độ cho một cái giá”, trong đó độ méo đứng ở chỗ của người dùng thứ hai. Các ngăn ngẫu nhiên của @exr:mbch-slepian-wolf hoạt động giống như các hàm băm của C9 (Mật mã học): hai từ khác nhau chỉ tình cờ rơi vào cùng một ngăn. Các hàm lồi và các bao lồi của chương này thuộc về C4 (Tối ưu hóa).

## Sách khác

Cover và Thomas trình bày các kênh này trong Chương 15 [@coverthomas2006]. Polyanskiy và Wu có định lý của Slepian và Wolf trong Chương 11 và có bổ đề bà Gerber dưới dạng một bài tập [@polyanskiywu2025]. Cuốn sách của Abbas El Gamal và Young-Han Kim chỉ nói về chủ đề này [@elgamalkim2011], và các bài giảng miễn phí năm 2010 của họ bao gồm phần lớn cùng nội dung đó [@elgamalkim2010].

## Lean

Mathlib có entropy nhị phân dưới tên `Real.binEntropy` và tính lõm ngặt của hàm này dưới tên `Real.strictConcave_binEntropy` [@mathlib2026]. Không tìm thấy ở đó các kênh có hai bên gửi hoặc hai bên nhận và các miền dung lượng. @exr:mbch-lean-star chứng minh hai kết quả về $a * b$.
