---
title: Hệ thức truy hồi
source: content/D1-discrete-mathematics/06-recurrence-relations/index.md
source_hash: "6d748528"
translator: agent
reviewed_by: ""
---

Ba chiếc đĩa có kích thước khác nhau nằm trên một cọc, chiếc lớn nhất ở dưới cùng. Bạn phải chuyển chúng sang một cọc thứ hai, mỗi lần một đĩa, và không bao giờ được đặt một đĩa lên trên một đĩa nhỏ hơn. Một cọc thứ ba để trống để hỗ trợ. Bạn cần bao nhiêu bước? Và với 64 đĩa thì cần bao nhiêu bước? Bạn không cần thử mọi cách di chuyển. Với $n$ đĩa, trước hết bạn phải dời $n - 1$ đĩa phía trên ra khỏi chiếc đĩa lớn nhất, rồi chuyển chiếc đĩa lớn nhất, rồi đưa $n - 1$ đĩa trở lại lên trên nó. Vậy số bước cho $n$ đĩa đến từ số bước cho $n - 1$ đĩa.

::: figure fig:rec-hanoi {fig=d1-hanoi width=0.9}
Tháp Hà Nội với ba đĩa. Ba bước đầu tiên đưa hai đĩa phía trên sang cọc 2, bước 4 đưa chiếc đĩa lớn nhất sang cọc 3, và ba bước cuối cùng đưa hai đĩa kia lên trên nó.
:::

Một quy tắc cho mỗi số hạng của một dãy từ các số hạng đứng trước nó là một hệ thức truy hồi. Bạn đã gặp các hệ thức truy hồi ở F1 Chương 7 dưới dạng các [[recursive-definition|định nghĩa đệ quy]], với các [[fibonacci-number|số Fibonacci]] là ví dụ chính. Ở đó, quy nạp chứng minh các sự kiện về một dãy khi bạn đã có một phỏng đoán. Chương này tìm các công thức mà không cần phỏng đoán, cho lớp rộng các hệ thức truy hồi tuyến tính với hệ số hằng. Phương pháp này biến một câu hỏi về dãy thành một câu hỏi về nghiệm của một đa thức. Nó giải thích vì sao các số Fibonacci tăng như các lũy thừa của tỉ số vàng $(1 + \sqrt{5})/2$, và nó cho một cách nhanh để tính chúng.

## Mục tiêu

Học xong chương này, bạn có thể:

- lập một hệ thức truy hồi cho một bài toán đếm bằng cách cắt các đối tượng cỡ $n$ thành các đối tượng nhỏ hơn;
- giải một hệ thức truy hồi tuyến tính với hệ số hằng từ các nghiệm của đa thức đặc trưng của nó, khi các nghiệm phân biệt và khi có nghiệm bội;
- giải một hệ thức truy hồi tuyến tính có thêm một số hạng, dưới dạng một nghiệm riêng cộng với các nghiệm của hệ thức truy hồi không có số hạng đó;
- chứng minh công thức Binet cho các số Fibonacci, và dùng nó để ước lượng độ lớn của chúng và các thương $F_{n+1}/F_n$;
- tính $F_n$ với $n$ lớn trong khoảng $\log_2 n$ bước bằng phương pháp nhân đôi nhanh, và chỉ ra chỗ số học dấu phẩy động thất bại;
- biến một số hệ thức truy hồi không tuyến tính thành hệ thức tuyến tính bằng một phép đổi biến.

## Kiến thức cần có

Bạn cần các [[recursive-definition|định nghĩa đệ quy]], [[strong-induction|quy nạp mạnh]] và các [[fibonacci-number|số Fibonacci]] của F1 Chương 7, cùng các bài tập về đẳng thức Fibonacci ở đó. Bạn cần phép đếm của Chương 1 và Chương 2: [[sum-rule|quy tắc cộng]], các [[word|từ]] và các [[binomial-coefficient|hệ số nhị thức]]. Từ đại số phổ thông, bạn cần các đa thức, nghiệm của chúng và công thức nghiệm của phương trình bậc hai. Mục 2 gặp nghiệm phức một lần, trong một ví dụ, và phần còn lại của chương dùng số thực.
