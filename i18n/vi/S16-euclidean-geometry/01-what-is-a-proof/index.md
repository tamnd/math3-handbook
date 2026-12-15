---
title: Chứng minh là gì?
source: content/S16-euclidean-geometry/01-what-is-a-proof/index.md
source_hash: "77011059"
translator: agent
reviewed_by: ""
---

Đặt một số điểm trên một đường tròn và nối mỗi cặp điểm bằng một đường thẳng. Các đường thẳng chia phần bên trong đường tròn thành các miền. Với 1 điểm có 1 miền, với 2 điểm có 2 miền, với 3 điểm có 4, với 4 điểm có 8 và với 5 điểm có 16 (@fig:prf-opening). Với 6 điểm thì có bao nhiêu miền?

::: figure fig:prf-opening {fig=s16-prf-opening width=1.0}
Từ một đến năm điểm trên một đường tròn, mỗi cặp điểm được nối bằng một đường thẳng. Số miền là 1, 2, 4, 8 và 16.
:::

Các số tăng gấp đôi mỗi lần, nên câu trả lời có vẻ là 32. Hãy vẽ thật cẩn thận rồi đếm. Bạn sẽ được 31, không bao giờ là 32. Còn nếu bạn đặt 6 điểm ở các đỉnh của một lục giác đều, bạn chỉ được 30. Năm hình vẽ cho một quy luật, và quy luật đó sai. Chương này hỏi làm sao ta biết được một mệnh đề hình học đúng với mọi hình, chứ không chỉ với những hình ta đã vẽ. Câu trả lời là một chứng minh: một chuỗi lý lẽ bắt đầu từ một vài mệnh đề mà ta chấp nhận, gọi là các tiên đề.

## Mục tiêu

Sau chương này, bạn có thể:

1. giải thích vì sao một quy luật hay một hình vẽ không chứng minh được một mệnh đề;
2. phân biệt một khái niệm không định nghĩa với một khái niệm được định nghĩa, và kiểm tra một định nghĩa;
3. phát biểu bốn tiên đề đầu tiên của cuốn sách, về đường thẳng, khoảng cách, hai phía của một đường thẳng và số đo góc;
4. chứng minh một định lý theo hai cột, và chứng minh một định lý bằng phản chứng;
5. viết mệnh đề đảo của một mệnh đề, và xét xem nó có đúng không.

## Trước khi bắt đầu

Bạn cần các từ điểm, đường thẳng, đoạn thẳng, tia và góc, cùng số đo góc theo độ, từ S7 Hình, diện tích và thể tích. Bạn cần giá trị tuyệt đối $|x|$ của một số từ S10 Số nguyên và số hữu tỉ. Ý tưởng phản ví dụ đến từ S11 Biểu thức và phương trình. S12 Hình học và các phép biến hình đã cho những lý lẽ đầu tiên trong hình học; chương này bắt đầu lại từ đầu.

::: note {for=teachers}
Chương này đặt ra luật chơi cho cả cuốn sách, nên nó đi chậm hơn các chương sau. Các tiên đề theo Birkhoff [@birkhoff1932]: một thước thẳng và một thước đo góc có số là một phần của các tiên đề, nhờ đó quan hệ nằm giữa và phép cộng góc quy về các sự kiện về số. Học sinh không cần học thuộc các tiên đề, nhưng phải biết viện dẫn chúng. Các định lý của chương cố ý được chọn dễ: hai góc đối đỉnh, hai đường thẳng cắt nhau tại một điểm, và đường vuông góc tại một điểm. Trọng tâm là hình thức của chứng minh. Các lỗi hay gặp nhất là một lý do kiểu “theo hình vẽ”, và một chứng minh dùng chính kết luận của nó (@pit:prf-circular). Mục 6 về mệnh đề đảo tạo một thói quen mà mọi chương sau đều dùng. Mục 1 và 2 vừa một tiết học, Mục 3 và 4 mỗi mục cần một tiết, và Mục 5 đáng hai tiết.
:::
