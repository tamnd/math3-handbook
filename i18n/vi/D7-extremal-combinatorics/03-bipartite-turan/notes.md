---
title: "Ghi chú"
source: content/D7-extremal-combinatorics/03-bipartite-turan/notes.md
source_hash: "5354a793"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Erdős gặp bài toán đầu tiên thuộc loại này năm 1938 [@erdos1938a]. Ông hỏi có thể chọn bao nhiêu số nguyên dương không quá $n$ sao cho mọi tích của hai số trong đó đều khác nhau. Để trả lời, ông chặn số cạnh của một đồ thị không chứa $C_4$. K. Zarankiewicz đặt câu hỏi của ông về ma trận năm 1951. T. Kővári, V. T. Sós và P. Turán trả lời câu hỏi đó bằng cận ở @sec:zara-matrix năm 1954 [@kovari1954], và I. Reiman tìm ra trường hợp đẳng thức với $s = t = 2$ năm 1958 [@reiman1958].

W. G. Brown tìm ra cấp đúng cho $K_{3,3}$ năm 1966, từ các mặt cầu trong một không gian trên một trường hữu hạn [@brown1966]. Ba mươi năm sau, J. Kollár, L. Rónyai và T. Szabó định nghĩa các đồ thị chuẩn, dùng được cho mọi $s$ [@kollar1996], và N. Alon, Rónyai và Szabó cải tiến chúng năm 1999 [@alonronyai1999].

J. A. Bondy và M. Simonovits công bố cận cho các chu trình chẵn năm 1974, và bài báo của họ có @lem:zara-ab-paths [@bondysimonovits1974]. Dạng của chứng minh ở @sec:zara-even-cycles gần với dạng của J. Verstraëte [@verstraete2000]. Các đồ thị của C. T. Benson có từ năm 1966 [@benson1966], và cách dựng ở @sec:zara-wenger lấy từ bài báo năm 1991 của R. Wenger [@wenger1991].

## Đi tiếp từ đây

Các đồ thị không chứa $C_4$ trở lại ở Chương 12. Chương đó đếm tất cả các đồ thị thuộc loại này trên $n$ đỉnh được gán nhãn, và đồ thị lớn nhất ở @sec:zara-reiman cho biết quy mô của câu trả lời. Cuốn sách về hình học tổ hợp (D23) trình bày các khoảng cách đơn vị và các phép đếm liên quan về điểm nằm trên đường thẳng. Cuốn sách về thiết kế và hình học hữu hạn (D19) trình bày các mặt phẳng xạ ảnh. Phương pháp phương trình đa thức ngẫu nhiên của B. Bukh và D. Conlon nối phương pháp xóa của D4 với hình học đại số [@bukhconlon2018].

## Sách khác

Bài tổng quan của Z. Füredi và M. Simonovits [@furedisimonovits2013] là tài liệu chuẩn cho toàn bộ chủ đề này, với nhiều bài toán mở và phần lịch sử. Y. Zhao [@zhao2023, Chapter 1] chứng minh cận Kővári-Sós-Turán, dựng các đồ thị cho $K_{2,2}$, $K_{3,3}$ và $K_{s,t}$, và trình bày các chu trình chẵn, cũng với các điểm và các đường thẳng của Wenger.

Mathlib định nghĩa hàm `zarankiewicz` trong tệp `Zarankiewicz.lean` của `Mathlib/Combinatorics/SimpleGraph/Extremal` [@mathlib2026]. Định nghĩa này nói về các đồ thị hai phía, và cấm mọi bản sao của $K_{s,t}$. Vậy với $s \ne t$, giá trị của nó có thể nhỏ hơn giá trị của ta, như @pit:zara-order giải thích, còn với $s = t$ thì hai hàm bằng nhau. Các định lý `two_mul_extremalNumber_le_zarankiewicz_symm` và `zarankiewicz_le_extremalNumber` là hai phần của @prop:zara-graphs cho hàm đó. Phiên bản mà ta dùng không có cận Kővári-Sós-Turán, không có đồ thị chuẩn và không có cận cho các chu trình chẵn. @exr:zara-lean chứng minh bằng tay trường hợp nhỏ nhất đáng quan tâm của @thm:zara-reiman.
