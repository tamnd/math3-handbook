---
title: Ghi chú
source: content/F1-proofs/08-integers/notes.md
source_hash: "87b68194"
translator: agent
reviewed_by: ""
---

## Lịch sử

Thuật toán Euclid mở đầu Quyển VII của bộ Cơ sở, viết vào khoảng năm 300 trước Công nguyên. Các mệnh đề 1 và 2 tìm độ đo chung lớn nhất của hai số: lấy số lớn trừ đi số nhỏ, lặp đi lặp lại. Euclid chứng minh rằng số cuối cùng, số đo được số đứng trước nó, là độ đo chung lớn nhất [@joyce1996d]. Phép trừ lặp lại $b$ khỏi $a$ chính là phép chia có dư của chúng ta, làm từng bước một. Người Hy Lạp dùng cùng quá trình này cho các độ dài, và với độ dài thì quá trình có thể kéo dài mãi mãi. Với cạnh và đường chéo của một hình vuông, nó không bao giờ dừng, và đây là một cách để thấy $\sqrt{2}$ là số vô tỉ.

Việc phân tích tốc độ của thuật toán là một trong những phép phân tích thuật toán đầu tiên. Năm 1844, Gabriel Lamé chứng minh rằng số phép chia không vượt quá năm lần số chữ số thập phân của số nhỏ hơn. Jeffrey Shallit lần theo kết quả này và các kết quả đi trước nó, trong đó có nhận xét rằng các số Fibonacci liên tiếp là trường hợp tệ nhất [@shallit1994]. Phần trình bày của Knuth về thuật toán Euclid, về thuật toán mở rộng và về chi phí của chúng là tài liệu tham khảo chuẩn [@knuth1997, Mục 4.5.2 và 4.5.3].

Đẳng thức Bézout mang tên Étienne Bézout, một tác giả người Pháp viết sách giáo khoa ở thế kỷ mười tám, người đã chứng minh một phiên bản của nó cho đa thức. Biểu diễn theo cơ số còn cổ hơn mọi kết quả này: người Babylon viết các số trong cơ số 60, và phút và giây của chúng ta vẫn còn làm vậy. Câu hỏi ở @exr:div-frobenius, những số tiền nào trả được bằng các đồng xu có hai mệnh giá, được James Joseph Sylvester đặt ra năm 1884; cuốn sách của Ramírez Alfonsín mô tả nhiều dạng về sau của nó [@ramirezalfonsin2005].

## Đi tiếp từ đây

Chương 9 dùng mọi kết quả của chương này. Tính duy nhất của phân tích thành thừa số nguyên tố dựa trên @lem:div-coprime-divides, các phần tử nghịch đảo theo môđun $n$ đến từ đẳng thức Bézout và thuật toán mở rộng, và định lý phần dư Trung Hoa được giải bằng cùng thuật toán đó. Phiên bản thu nhỏ của RSA ở cuối Chương 9 cần thuật toán Euclid và phép lũy thừa nhanh, và tốc độ của nó dựa trên @prop:div-euclid-halving. Chương 11 xây dựng $\mathbb{Z}$ từ $\mathbb{N}$, dưới dạng các cặp số tự nhiên, và chứng minh các quy tắc của @def:integers mà chương này đã thừa nhận.

Ngoài tập này, các quy tắc của @def:integers là các tiên đề của một vành giao hoán, chủ đề của các tập về đại số. Một vành trong đó có phép chia với số dư nhỏ hơn, như với các số nguyên, là một miền Euclid. Các đa thức một biến tạo thành một miền như vậy: thuật toán Euclid tính ước chung lớn nhất của hai đa thức, và cùng chứng minh đó cho đẳng thức Bézout đối với chúng. Biểu diễn theo cơ số còn trở lại trong D1 Toán rời rạc và trong mọi nghiên cứu về cách máy tính lưu trữ các số.

## Sách khác

Cuốn “An Introduction to the Theory of Numbers” của Hardy và Wright là tài liệu tham khảo kinh điển cho các kết quả của chương này và chương sau [@hardy2008]. Cuốn “Book of Proof” miễn phí của Hammack trình bày tính chia hết và thuật toán chia với nhiều bài tập ở mức của chương này [@hammack2018]. Cuốn “How to Prove It” của Velleman có một mục cẩn thận về ước chung lớn nhất và thuật toán mở rộng [@velleman2019]. Về các thuật toán, hãy đọc Knuth [@knuth1997]. Trong Mathlib, các số nguyên là `Int`, và phép chia của @thm:division-algorithm là `Int.ediv` và `Int.emod`, cùng với `Int.emod_nonneg` và `Int.emod_lt_of_pos`. Ước chung lớn nhất là `Nat.gcd` cùng với `Nat.gcd_rec`, đẳng thức Bézout là `Nat.gcd_eq_gcd_ab`, và các chữ số trong một cơ số là `Nat.digits` [@mathlib2026].
