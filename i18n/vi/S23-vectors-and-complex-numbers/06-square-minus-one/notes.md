---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/06-square-minus-one/notes.md
source_hash: "54adac33"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu chuyện về phương trình bậc ba ở Mục 1 dựa theo các tiểu sử trên MacTutor [@oconnor2005; @oconnor1998]. Cuốn Ars Magna của Cardano, năm 1545, đã có một phép tính với căn bậc hai của số âm. Cardano tìm hai số có tổng bằng 10 và tích bằng 40. Ông tìm được $5 + \sqrt{-15}$ và $5 - \sqrt{-15}$, và ông nhân chúng với nhau để được $25 - (-15) = 40$. Ông viết rằng điều này tinh tế đến mức vô dụng [@oconnor1998].

Rafael Bombelli sinh ở Bologna năm 1526. Ông làm kỹ sư, và trong nhiều năm ông tháo nước cho các đầm lầy ở Val di Chiana, miền trung nước Ý [@oconnor2000d]. Trong một thời gian công việc này bị gián đoạn, ông viết cuốn Algebra, và ông muốn có một cuốn sách rõ ràng mà những người đọc ít được học toán cũng theo được. Sau đó ông tìm thấy cuốn Arithmetica của Diophantus, và 143 trong số 272 bài toán của Quyển III của cuốn Algebra lấy từ đó. Ba quyển đầu của cuốn Algebra ra đời năm 1572, có lẽ cũng là năm Bombelli mất [@oconnor2000d].

Trong hai thế kỷ sau Bombelli, nhiều nhà toán học dùng số phức trong tính toán nhưng không tin vào chúng. Chữ $i$ để chỉ $\sqrt{-1}$ bắt nguồn từ Leonhard Euler [@nahin2010]. Phần Ghi chú của Chương 7 kể lại số phức đã có được một hình ảnh như thế nào.

## Đi tiếp từ đây

Chương 7 biểu diễn mỗi số phức $a + bi$ bằng điểm $(a, b)$ của một mặt phẳng. Số thực $z\overline{z} = a^2 + b^2$ của @prop:cx-conj-rules trở thành bình phương khoảng cách từ 0 đến $z$, và số phức liên hợp trở thành một phép đối xứng. Chương 8 cho thấy phép nhân quay và co giãn mặt phẳng. Chương 9 tính các lũy thừa như $(1 + i)^8$ bằng công thức De Moivre, và Chương 10 giải phương trình $z^n = 1$. Chương 11 phát biểu rằng mọi phương trình đa thức đều có một nghiệm phức, nên sau $\mathbb{C}$ không cần thêm loại số mới nào nữa.

Trong thư viện Lean của sách này, một số phức là một cặp số thực gồm một phần thực và một phần ảo, như trong @rem:cx-pairs, và $i$ là số `Complex.I`.

## Sách khác

Nahin [@nahin2010, Chương 1] kể chi tiết hơn câu chuyện về phương trình bậc ba và về Bombelli. Stillwell [@stillwell2010, Chương 14] đặt những lần dùng số phức đầu tiên vào lịch sử của đại số. Needham [@needham2023, Chương 1] bắt đầu với cùng lịch sử đó và chuyển ngay sang hình vẽ. Andreescu và Andrica [@andreescu2005, Chương 1] có nhiều bài toán về dạng đại số, ở mức các kỳ thi học sinh giỏi. Rusczyk [@rusczyk2009] cho thêm bài luyện tập về các phép tính với số phức và về phương trình bậc hai.
