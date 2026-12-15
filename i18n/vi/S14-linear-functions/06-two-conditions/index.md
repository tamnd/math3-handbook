---
title: "Hai điều kiện cùng lúc: hệ phương trình"
source: content/S14-linear-functions/06-two-conditions/index.md
source_hash: "6dac221d"
translator: agent
reviewed_by: ""
---

Mai có 10 đồng xu trong túi. Một số là đồng 2 và số còn lại là đồng 5, và tất cả có giá trị 32. Bạn ấy có bao nhiêu đồng xu mỗi loại? Gọi $x$ là số đồng 2 và $y$ là số đồng 5. Dữ kiện thứ nhất nói $x + y = 10$. Dữ kiện thứ hai nói $2x + 5y = 32$. @fig:tcs-opening cho thấy đồ thị của hai phương trình.

::: figure fig:tcs-opening {fig=s14-tcs-opening width=0.6}
Đồ thị của $x + y = 10$ và $2x + 5y = 32$. Mỗi đường thẳng chứa mọi cặp số phù hợp với một dữ kiện. Hai đường thẳng gặp nhau tại một điểm, $(6, 4)$: 6 đồng 2 và 4 đồng 5.
:::

Mỗi dữ kiện có nhiều nghiệm. Sáu đồng 2 và bốn đồng 5 là 10 đồng xu, nhưng ba và bảy cũng vậy. Các cặp $(6, 4)$ và $(1, 6)$ đều có giá trị 32, nhưng $(1, 6)$ chỉ là 7 đồng xu. Chỉ một cặp phù hợp với cả hai dữ kiện: $(6, 4)$. Kiểm tra: $6 + 4 = 10$ và $2 \times 6 + 5 \times 4 = 12 + 20 = 32$. Trên hình, cặp này là điểm mà hai đường thẳng gặp nhau.

Hai phương trình phải cùng đúng tạo thành một hệ. Chương này định nghĩa hệ và nghiệm của hệ, giải hệ bằng bảng và bằng đồ thị, và chứng minh rằng một hệ hai phương trình bậc nhất có đúng một nghiệm, vô nghiệm, hoặc có vô số nghiệm. Sau đó Chương 7 và Chương 8 đưa ra hai phương pháp luôn tìm được nghiệm chính xác.

::: note {for=teachers}
Chương này định nghĩa hệ hai phương trình bậc nhất hai ẩn và nghiệm của nó, một cặp số thỏa mãn cả hai phương trình. Chương giải các hệ $x + y = s$, $ax + by = c$ bằng một bảng, và chứng minh rằng giá trị của $ax + by$ thay đổi một lượng $a - b$ ở mỗi bước dọc theo đường thẳng thứ nhất. Sau đó chương chứng minh rằng các nghiệm là các điểm chung của hai đồ thị, và giải các hệ bằng đồ thị và một phép kiểm tra. Mục thứ ba chứng minh rằng hệ có đúng một nghiệm khi các hệ số góc khác nhau, vô nghiệm với các đường thẳng song song, và có vô số nghiệm khi cả hai phương trình cho cùng một đường thẳng. Mục này cũng chứng minh rằng một hệ không bao giờ có đúng hai nghiệm. Mục cuối chuyển các câu chuyện thành hệ. Các lỗi hay gặp là kiểm tra một cặp số chỉ trong một phương trình, đọc một điểm trên đồ thị và coi nó là chính xác, và kết luận “cùng hệ số góc nên vô nghiệm” mà không nhìn các tung độ gốc. Người học cũng trộn lẫn các đơn vị trong hai phương trình của một câu chuyện.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết một hệ hai phương trình từ hai dữ kiện, và kiểm tra một cặp số có phải là nghiệm của hệ không;
- giải một hệ bằng bảng, khi một phương trình là $x + y = s$;
- giải một hệ bằng đồ thị, và kiểm tra điểm tìm được trong cả hai phương trình;
- giải thích vì sao một điểm đọc trên đồ thị có thể sai, và khi nào đồ thị chỉ cho một ước lượng;
- nhìn các hệ số góc và tung độ gốc mà quyết định một hệ có một nghiệm, vô nghiệm, hay có vô số nghiệm;
- giải thích vì sao một hệ hai phương trình bậc nhất không bao giờ có đúng hai nghiệm;
- chuyển một câu chuyện có hai ẩn thành một hệ, giải nó, và kiểm tra câu trả lời trong câu chuyện.

## Trước khi bắt đầu

Từ Chương 3, bạn cần các [[linear-equation-in-two-variables|phương trình bậc nhất hai ẩn]] $px + qy = r$, và sự kiện rằng đồ thị của một phương trình như vậy là một đường thẳng. Bạn cũng cần [[slope-intercept-form|dạng hệ số góc và tung độ gốc]] $y = mx + b$, [[slope-of-line|hệ số góc]], và [[y-intercept|tung độ gốc]]. Từ Chương 4, bạn cần sự kiện rằng qua hai điểm khác nhau có đúng một đường thẳng. Từ Chương 5, bạn cần định lý rằng hai đường thẳng khác nhau không thẳng đứng song song khi và chỉ khi chúng có cùng hệ số góc. Từ S11, bạn cần [[solution|nghiệm]] của một phương trình, và các bước giải [[linear-equation|phương trình bậc nhất]] một ẩn.
