---
title: Một mẫu nhỏ cho biết gì về một nhóm lớn?
source: content/S13-data-and-chance/06-samples/index.md
source_hash: "875f06b4"
translator: agent
reviewed_by: ""
---

Thầy hiệu trưởng trường của Mai có một câu hỏi mới: “Học sinh của trường mình đọc sách bao nhiêu phút mỗi tuần?” Trường có 600 học sinh. Hỏi từng em một sẽ mất nhiều tuần. Vì vậy Mai chọn 40 học sinh bằng một cách công bằng, chỉ hỏi các bạn ấy, và dùng câu trả lời của các bạn để nói điều gì đó về cả 600 học sinh. @fig:smp-opening vẽ trường học thành 600 chấm, và 40 học sinh được chọn là các chấm tô đậm.

::: figure fig:smp-opening {fig=s13-smp-opening width=1}
600 học sinh của trường, mỗi học sinh một chấm. 40 chấm tô đậm là những học sinh mà Mai hỏi.
:::

40 câu trả lời có thể cho ta biết về 600 học sinh không? Có thể, nếu 40 học sinh đó được chọn tốt, và nếu ta nhớ rằng câu trả lời là một ước lượng chứ không phải một con số chính xác. Trong chương này, ta học cách chọn học sinh, những cách chọn nào cho câu trả lời sai, và câu trả lời có thể thay đổi bao nhiêu khi ta chọn lại.

::: note {for=teachers}
Chương này nói về bước đi từ một mẫu đến một tổng thể. Mục thứ nhất định nghĩa tổng thể và mẫu, và ước lượng một số lượng bằng cách nhân lên theo tỉ lệ. Mục này chứng minh các giới hạn chắc chắn duy nhất mà một mẫu cho ta. Mục thứ hai định nghĩa mẫu bị lệch và chứng minh rằng số trung bình cộng của một tổng thể gồm hai phần nằm giữa số trung bình cộng của hai phần đó. Vì vậy một mẫu lấy từ một phần sẽ ước lượng sai số trung bình cộng. Mục thứ ba định nghĩa mẫu ngẫu nhiên, chọn một mẫu như vậy bằng một bảng chữ số ngẫu nhiên, và chứng minh rằng ước lượng luôn nằm trong các giới hạn chắc chắn. Mục thứ tư cho thấy sự dao động của mẫu qua số trung bình cộng của nhiều mẫu. Mục này chứng minh rằng các số trung bình cộng có thể có của các mẫu gồm $n$ phần tử nằm trong một khoảng ngày càng hẹp khi $n$ tăng. Chương này nói về “cùng một cơ hội” bằng lời lẽ hằng ngày, và Chương 7 làm cho khái niệm cơ hội trở nên chính xác. Các lỗi hay gặp là đọc một ước lượng thành một con số chính xác và coi một mẫu bị lệch lớn hơn là cách chữa sự lệch. Các lỗi khác là coi một cách chọn tùy tiện là một cách chọn ngẫu nhiên, và quá tin vào một mẫu nhỏ.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- gọi tên tổng thể và mẫu của một cuộc khảo sát;
- ước lượng một số lượng hoặc một số trung bình cộng của tổng thể từ một mẫu;
- nhận ra một mẫu bị lệch và nói nó kéo câu trả lời về phía nào;
- chọn một mẫu ngẫu nhiên bằng cách bốc tên trong hộp hoặc bằng một bảng chữ số ngẫu nhiên;
- giải thích vì sao các mẫu khác nhau cho câu trả lời khác nhau, và vì sao các mẫu lớn hơn dao động ít hơn.

## Trước khi bắt đầu

Từ Chương 1, bạn cần [[survey|cuộc khảo sát]], từ Chương 3, bạn cần [[measure-of-centre|số đo xu thế trung tâm]] và [[data-median|số trung vị]], và từ Chương 2, bạn cần [[dot-plot|biểu đồ chấm]]. Bạn cũng cần phân số và phần trăm của một nhóm, như ở S8.
