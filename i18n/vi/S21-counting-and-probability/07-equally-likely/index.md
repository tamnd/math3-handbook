---
title: "Xác suất với các kết quả đồng khả năng"
source: content/S21-counting-and-probability/07-equally-likely/index.md
source_hash: "108206e6"
translator: agent
reviewed_by: ""
---

Một lớp có 23 học sinh. Có khả năng cao là hai em có cùng ngày sinh nhật không? Hầu hết mọi người đoán là không. Một năm có 365 ngày, và 23 là một số nhỏ so với 365. Nhưng xác suất đó lớn hơn $\frac{1}{2}$ một chút. Trong một lớp 30 học sinh, xác suất đó khoảng 0.71, và trong một nhóm 57 người, nó lớn hơn 0.99.

::: figure fig:eql-opening {fig=s21-eql-opening width=0.9}
Xác suất để ít nhất hai người trong một nhóm $n$ người có cùng ngày sinh nhật, với $n = 1$ đến 60. Đường cong vượt qua $\frac{1}{2}$ giữa $n = 22$ và $n = 23$, và nó gần bằng 1 khi $n = 57$.
:::

@fig:eql-opening vẽ xác suất cho các nhóm với mỗi cỡ đến 60. Trong S13, bạn đã tìm xác suất bằng một danh sách hoặc một bảng tất cả các kết quả. Ở đây không thể lập danh sách. Ngày sinh nhật của 23 người cho $365^{23}$ kết quả, một số có 59 chữ số. Trong chương này, ta dùng phép đếm của Chương 1 đến Chương 3, và tìm những xác suất như vậy bằng vài dòng tính toán. Ta cũng làm cho các từ của S13 trở nên chính xác: một kết quả, một biến cố, và xác suất của một biến cố.

::: note {for=teachers}
@sec:eql-space định nghĩa một không gian mẫu hữu hạn, và một biến cố là một tập con của nó. Các từ “hoặc”, “và” và “không” trở thành hợp, giao và phần bù của Chương 6. @sec:eql-rules chứng minh các quy tắc của xác suất từ các số đếm: công thức cộng cho các biến cố xung khắc, quy tắc cho hợp của hai biến cố bất kỳ, và quy tắc của phần bù. @sec:eql-counting dùng chỉnh hợp và tổ hợp cho các lá bài, các ban và ngày sinh nhật. @sec:eql-model gán cho mỗi kết quả một trọng số, để các kết quả không cần đồng khả năng, và chỉ ra rằng mọi quy tắc vẫn đúng. Lỗi thường gặp của chương là một không gian mẫu có các kết quả không đồng khả năng, chẳng hạn 11 tổng của hai con xúc xắc. Hãy yêu cầu học sinh gọi tên các kết quả và nói tại sao chúng đồng khả năng trước khi đếm.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. viết không gian mẫu của một phép thử và các biến cố trong đó dưới dạng tập hợp;
2. viết “A hoặc B”, “A và B” và “không A” bằng hợp, giao và phần bù;
3. chứng minh và dùng công thức cộng, quy tắc cho hợp của hai biến cố và quy tắc của phần bù;
4. đếm các kết quả của một biến cố bằng chỉnh hợp và tổ hợp, và tìm xác suất của nó;
5. kiểm tra rằng các kết quả của một không gian mẫu là đồng khả năng, và dùng một mô hình xác suất khi chúng không đồng khả năng.

## Những gì bạn cần

Từ S13, Chương 7, bạn cần [[probability-of-event|xác suất]] của một biến cố khi các kết quả là [[equally-likely-outcomes|đồng khả năng]], và [[complementary-event]]. Từ S13, Chương 9, bạn cần [[table-of-outcomes|bảng kết quả]] của hai giai đoạn. Từ Chương 1 đến Chương 3, bạn cần [[multiplication-principle]], các [[k-permutation|chỉnh hợp]] và các [[binomial-coefficient-school|hệ số nhị thức]] $\binom{n}{k}$. Từ Chương 6, bạn cần [[count-union|hợp]] và [[count-intersection|giao]] của hai tập, và [[inclusion-exclusion-school|nguyên lý bao hàm và loại trừ]] cho hai tập.
