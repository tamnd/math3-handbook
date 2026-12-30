---
title: "Có phải do ngẫu nhiên? Kiểm định ý nghĩa"
source: content/S22-statistics/10-significance-tests/index.md
source_hash: "57a55eed"
translator: agent
reviewed_by: ""
---

Một người nếm trà khẳng định rằng chỉ cần nếm là biết sữa hay trà được rót vào tách trước. Ta pha 8 tách trà, mỗi loại 4 tách, và đưa cho người nếm theo một thứ tự ngẫu nhiên. Nhiệm vụ là tìm ra 4 tách cho sữa trước, và người nếm tìm đúng cả 4. @fig:tst-opening cho thấy một người chỉ đoán thì làm được điều đó thường xuyên đến đâu.

::: figure fig:tst-opening {fig=s22-tst-opening width=1}
Số tách cho sữa trước mà một người đoán tìm được, trong 4 tách đã chọn. Trong 70 cách chọn đồng khả năng, 1 cách không tìm được tách nào, 16 cách tìm được một, 36 cách tìm được hai, 16 cách tìm được ba và 1 cách tìm được cả bốn.
:::

Một người đoán chỉ tìm được cả 4 tách trong 1 cách chọn trên 70. Vậy hoặc người nếm gặp may, với xác suất xấp xỉ 1.4%, hoặc người nếm phân biệt được thật. Kết quả là do ngẫu nhiên, hay là một điều gì hơn thế? Một phép kiểm định ý nghĩa trả lời câu hỏi này bằng một con số, giá trị p. Trong chương này, ta tính các giá trị p, ta tìm hiểu chúng có nghĩa là gì và không có nghĩa là gì, và ta nối các phép kiểm định với các khoảng tin cậy của Chương 9.

::: note {for=teachers}
Mục 1 dựng một phép kiểm định bằng phép thử trà, nơi mọi xác suất đều đến từ phép đếm. Mục 2 định nghĩa giá trị p và phát biểu cách hiểu đúng của nó trong một câu; hãy yêu cầu mọi học sinh nói lại câu đó bằng lời của mình trước khi sang Mục 3. Mục 3 đưa ra kiểm định $z$ cho một tỉ lệ, kèm một mô phỏng, và Mục 4 đưa ra kiểm định cho một trung bình. Mục 4 cũng chứng minh rằng một kiểm định hai phía ở mức 5% bác bỏ một giá trị khi và chỉ khi khoảng 95% bỏ giá trị đó ra ngoài. Mục 5 bàn về hai loại sai lầm và lực của kiểm định. Mục 6 tách “có ý nghĩa” khỏi “quan trọng”. Lỗi hay gặp nhất là hiểu giá trị p bằng 0.03 thành xác suất 3% để giả thuyết không đúng.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. phát biểu một giả thuyết không và một giả thuyết đối cho một câu hỏi về một tổng thể;
2. tính một giá trị p bằng phép đếm, bằng mô phỏng và bằng đường cong chuẩn, cho một tỉ lệ và cho một trung bình;
3. nói trong một câu giá trị p là gì, và giải thích nó không phải là gì;
4. chứng minh rằng một kiểm định hai phía cho trung bình ở mức 5% bác bỏ một giá trị khi và chỉ khi khoảng tin cậy 95% không chứa giá trị đó;
5. gọi tên hai loại sai lầm, và tính lực của một phép kiểm định;
6. phân biệt một kết quả có ý nghĩa thống kê với một kết quả quan trọng, và giải thích mối nguy của việc làm nhiều phép kiểm định.

## Bạn cần gì

Từ Chương 8, bạn cần [[sample-proportion|tỉ lệ mẫu]], [[standard-error-school|sai số chuẩn]] và [[central-limit-theorem-school|định lý giới hạn trung tâm]]. Từ Chương 9, bạn cần [[confidence-interval-school|khoảng tin cậy]], @prop:cfi-turn và @thm:cfi-cover. Từ Chương 4, bạn cần [[standard-normal-curve|đường cong chuẩn tắc]] và các quy tắc về diện tích trong @prop:nor-rules. Từ S21, bạn cần [[binomial-coefficient-school|số cách chọn]] $\binom{n}{k}$ và [[binomial-distribution-school|phân phối nhị thức]].
