---
title: "Cách tấn công một bài toán"
source: content/D11-olympiad-combinatorics/01-attack/index.md
source_hash: "626e76f3"
translator: agent
reviewed_by: ""
---

Đặt sáu điểm trên một đường tròn và nối mỗi cặp điểm bằng một dây cung. Các dây cung cắt hình tròn thành bao nhiêu miền? @fig:atk-opening cho thấy sáu trường hợp đầu tiên. Với một điểm có một miền, rồi 2, 4, 8 và 16. Ai nhìn vào năm số này cũng chờ đợi số tiếp theo là 32. Hình tròn thứ sáu có 31 miền.

::: figure fig:atk-opening {fig=d11-atk-opening}
Các dây cung giữa $n$ điểm trên một đường tròn, với $n = 1, 2, \dots, 6$, không có ba dây cung nào đi qua một điểm bên trong. Các số đếm gấp đôi bốn lần, rồi việc gấp đôi dừng lại: sáu điểm cho 31 miền, không phải 32.
:::

Chương này nói về việc phải làm gì với một bài toán mà bạn không giải được ngay, đó là tình trạng thường gặp ở một kỳ thi Olympic. Không có công thức nấu ăn nào, nhưng có những thói quen giúp ích, và chương này cho thấy chúng hoạt động trên các bài toán thật. Mục 1 đọc một bài toán thật chậm. Mục 2 lập bảng và đoán, và cho thấy qua ví dụ hình tròn rằng một quy luật có thể sai. Mục 3 biến dự đoán thành chứng minh, trong đó có bài toán cái cân của Olympic Toán học Quốc tế năm 2011. Mục 4 và 5 thay đổi bài toán: làm ngược, đếm phần bù, chuyển đổi, hay đặt một câu hỏi tổng quát hơn. Mục 6 nói về lời giải viết ra.

## Mục tiêu

Học xong chương này, bạn có thể:

- đọc một bài toán và nói được cái gì đã cho, cái gì được hỏi và đáp số có dạng gì;
- tính các trường hợp nhỏ, xếp chúng vào một bảng, và đưa ra một dự đoán từ bảng đó;
- kiểm tra một dự đoán trước khi tin nó, và biết rằng vài trường hợp không bao giờ chứng minh được một quy luật;
- biến một dự đoán thành một chứng minh bằng quy nạp hay bằng một hệ thức truy hồi tìm thấy trong cấu trúc của bài toán;
- thay đổi một bài toán: làm ngược, đếm phần bù, chuyển đổi nó, và thêm hay bỏ một điều kiện;
- chứng minh một mệnh đề mạnh hơn khi mệnh đề yếu hơn không chịu khuất phục trước quy nạp;
- viết một lời giải đầy đủ, nêu đáp số, chứng tỏ nó thỏa mãn và chứng tỏ không có gì khác thỏa mãn.

## Kiến thức cần có

Bạn cần [[proof-by-induction|chứng minh bằng quy nạp]] và [[strong-induction|quy nạp mạnh]] từ F1 Chương 7, với [[base-case|bước cơ sở]] và [[induction-hypothesis|giả thiết quy nạp]], và [[proof-by-contradiction|chứng minh bằng phản chứng]] của F1 Chương 3. Bạn cần các [[binomial-coefficient|hệ số nhị thức]] và các [[fibonacci-number|số Fibonacci]] của F1 Chương 7, cùng phép đếm của D1 Chương 2 và các hệ thức truy hồi của D1 Chương 6. Từ D1 Chương 9 bạn cần ngôn ngữ của đồ thị: đỉnh, cạnh và [[vertex-degree|bậc]] của một đỉnh. Mục 2 dùng dạng nhị phân của một số, tức [[base-representation|biểu diễn theo cơ số]] 2 của F1 Chương 8. Một bài tập đếm các miền bằng công thức Euler, @thm:euler-formula của D1 Chương 13.
