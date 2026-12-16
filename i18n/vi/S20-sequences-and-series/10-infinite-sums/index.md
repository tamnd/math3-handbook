---
title: "Một tổng vô hạn có thể hữu hạn không?"
source: content/S20-sequences-and-series/10-infinite-sums/index.md
source_hash: "f749e546"
translator: agent
reviewed_by: ""
---

Lan đứng cách một bức tường 1 m. Bạn ấy đi một nửa khoảng cách, $\frac12$ m. Rồi bạn ấy đi một nửa phần còn lại, $\frac14$ m, rồi lại một nửa phần còn lại, và cứ thế. Sau mỗi bước luôn còn một khoảng trống, nên danh sách các bước không bao giờ kết thúc. Lan đi tổng cộng bao xa? Mỗi bước cộng thêm một độ dài dương, và có vô hạn bước. Tổng có thể là một số hữu hạn không?

::: figure fig:inf-opening {fig=s20-inf-opening width=0.38}
Một hình vuông có diện tích 1. Một nửa của nó được tô đậm, rồi một nửa phần còn lại, rồi lại một nửa phần còn lại. Các mảnh $\frac12, \frac14, \frac18, \dots$ lấp đầy ngày càng nhiều phần của hình vuông, và mỗi lần lại còn một khoảng trống nhỏ hơn.
:::

Hình vẽ trong @fig:inf-opening gợi ý câu trả lời là 1. Nhưng ta không thể cộng vô hạn số lần lượt từng số một, vì công việc không bao giờ kết thúc. Chương này đưa ra một ý nghĩa cho một tổng không có điểm kết thúc. Ta cộng $n$ số hạng đầu tiên, rồi hỏi các tổng hữu hạn này đi về đâu khi $n$ tăng. Một số tổng không có điểm kết thúc có một giá trị, một số lớn vượt mọi số, và một số nhảy giữa các giá trị mãi mãi.

::: note {for=teachers}
@sec:inf-zeno bắt đầu từ các câu đố của Zeno và hỏi một tổng không có điểm kết thúc có nghĩa là gì. @sec:inf-partial-sums định nghĩa một chuỗi vô hạn, các tổng riêng của nó và tổng của nó, với một sai số cho phép theo cách của các dãy số ổn định ở Chương 1. @sec:inf-without-bound cho thấy các chuỗi có tổng riêng vượt qua mọi số, trong đó có chuỗi điều hòa. @sec:inf-no-sum cho thấy một chuỗi có các tổng riêng nhảy qua lại, và chứng minh rằng các số hạng của một chuỗi có tổng phải trở nên nhỏ. @sec:inf-compare cho thấy các số hạng dương với các tổng riêng bị chặn cho ta một tổng, và so sánh các chuỗi. Cuốn sách này không định nghĩa giới hạn một cách tổng quát; N1 Giải tích làm điều đó. Lỗi thường gặp là tin rằng các số hạng trở nên nhỏ thì luôn cho một tổng. Hãy yêu cầu học sinh viết các tổng riêng $S_1, S_2, S_3$ của mỗi chuỗi mới trước khi đoán.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. viết các tổng riêng của một chuỗi vô hạn và tìm một công thức cho chúng trong các trường hợp đơn giản;
2. phát biểu điều kiện để một chuỗi có tổng, và kiểm tra nó với một sai số cho phép;
3. chứng minh rằng một chuỗi không có tổng khi các tổng riêng của nó vượt qua mọi số hoặc nhảy giữa hai giá trị;
4. chứng minh bằng cách nhóm của Oresme rằng chuỗi điều hòa không có tổng;
5. dùng độ lớn của các số hạng và một phép so sánh với một chuỗi đã biết để quyết định một chuỗi có tổng hay không.

## Kiến thức cần có

Từ Chương 1, bạn cần một [[number-sequence]], các [[sequence-term|số hạng]] của nó, một [[increasing-sequence]] và ý tưởng về các số hạng ổn định gần một số. Từ Chương 3, bạn cần [[sum-of-first-terms|tổng $n$ số hạng đầu]]. Từ Chương 4, bạn cần một [[geometric-sequence]] và [[common-ratio]] của nó, và từ Chương 5, [[geometric-sum]] của @thm:gsm-sum. Từ Chương 6, bạn cần [[sigma-notation]] và [[telescoping-sum]], và từ Chương 8, [[mathematical-induction]]. Từ S10, bạn cần [[absolute-value-as-distance|giá trị tuyệt đối]] như một khoảng cách, và từ S18, [[number-e]] và [[natural-log|lôgarit tự nhiên]].
