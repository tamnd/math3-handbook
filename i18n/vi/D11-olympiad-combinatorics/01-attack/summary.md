---
title: "Tóm tắt"
source: content/D11-olympiad-combinatorics/01-attack/summary.md
source_hash: "14d276fb"
translator: agent
reviewed_by: ""
---

- Đọc một bài toán thật chậm và viết ra cái gì đã cho, cái gì được hỏi và đáp số có dạng gì. Câu đố bắt tay (@prop:atk-handshake) chịu thua trước cách đọc này: cận trên các câu trả lời buộc danh sách $0, 1, \dots, 2n$, các câu trả lời cực đoan tạo thành một cặp vợ chồng, và một phép quy nạp bỏ cặp đó đi.
- Tính các trường hợp nhỏ, xếp chúng vào một bảng và ghi lại mọi nhận xét. Bảng của vòng tròn Josephus cho dự đoán $J(2^m + l) = 2l + 1$.
- Một bảng không phải là một chứng minh. Số miền của một hình tròn bị cắt bởi các dây cung giữa $n$ điểm bắt đầu bằng $1, 2, 4, 8, 16$ và tiếp tục với $31$, không phải $32$. Một điều kiện như “không có ba dây cung nào đi qua một điểm” có thể cần thiết để đáp số là một hàm của $n$.
- Một hệ thức truy hồi tìm thấy trong cấu trúc của bài toán biến một dự đoán thành một chứng minh. Một vòng quanh vòng tròn Josephus chia đôi nó (@lem:atk-josephus-rec, @prop:atk-josephus). Trong bài toán cái cân của IMO 2011, quả cân nặng nhất trên cân quyết định (@lem:atk-heaviest), và quả cân nhẹ nhất có thể được thêm vào theo $2n - 1$ cách, nên $f(n) = 1 \cdot 3 \cdots (2n - 1)$ (@prop:atk-balance).
- Thay đổi bài toán. Làm ngược từ cuối, như trong trò chơi tới 100. Đếm phần bù, như với các xâu có hai số 1 liền nhau. Chuyển thành một phép đếm, như với tích các số nguyên liên tiếp (@prop:atk-consecutive-product). Thêm hay bỏ một điều kiện để xem nó làm gì.
- Một mệnh đề tổng quát hơn có thể dễ chứng minh hơn. Cận $1 + \frac14 + \dots + \frac{1}{n^2} \le 2 - \frac{1}{n}$ đi qua được phép quy nạp trong khi cận 2 thì không (@prop:atk-inverse-squares). $m$ dây cung bất kỳ với $c$ giao điểm và không có ba dây nào đi qua một điểm cắt hình tròn thành $1 + m + c$ miền (@lem:atk-chords), và vì vậy $n$ điểm trên một đường tròn cho $1 + \binom{n}{2} + \binom{n}{4}$ miền (@prop:atk-circle-regions).
- Một lời giải viết ra nêu đáp số trước, chứng minh đáp số thỏa mãn, và chứng minh không có gì khác thỏa mãn (@prop:atk-equal-split). Mỗi bước có lý do của nó trên trang giấy.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J(n)$ | người sống sót của vòng tròn Josephus gồm $n$ người | @sec:atk-small-cases |
| $R(n)$ | số miền của một hình tròn bị cắt bởi các dây cung giữa $n$ điểm ở vị trí tổng quát trên đường tròn của nó | @sec:atk-small-cases |
