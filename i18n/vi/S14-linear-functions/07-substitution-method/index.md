---
title: "Giải hệ bằng phương pháp thế"
source: content/S14-linear-functions/07-substitution-method/index.md
source_hash: "7be0b628"
translator: agent
reviewed_by: ""
---

Lan cắt một dải ruy băng dài 7 m thành hai đoạn. Đoạn dài hơn dài hơn hai lần đoạn ngắn 1 m. Mỗi đoạn dài bao nhiêu? Gọi độ dài đoạn ngắn là $x$ m và đoạn dài là $y$ m. Các dữ kiện cho hệ $y = 2x + 1$, $x + y = 7$. @fig:sub-opening cho thấy hai đường thẳng và giao điểm của chúng.

::: figure fig:sub-opening {fig=s14-sub-opening width=0.55}
Hai đường thẳng $y = 2x + 1$ và $x + y = 7$ cắt nhau tại $(2, 5)$. Phương pháp thế tìm ra điểm này mà không cần hình vẽ: đặt $2x + 1$ vào chỗ của $y$, rồi giải $x + (2x + 1) = 7$.
:::

Phương trình thứ nhất nói rằng $y$ và $2x + 1$ là cùng một số. Vì vậy trong phương trình thứ hai, ta có thể viết $2x + 1$ vào chỗ của $y$: $x + (2x + 1) = 7$. Đây là một phương trình một ẩn, như trong S11. Nó cho $3x + 1 = 7$, nên $3x = 6$ và $x = 2$. Khi đó $y = 2 \times 2 + 1 = 5$. Hai đoạn dài 2 m và 5 m. Thử lại: $2 + 5 = 7$, và $5 = 2 \times 2 + 1$.

Trong Chương 6, đồ thị cho ta giao điểm, nhưng đôi khi chỉ là một ước lượng. Phương pháp của chương này cho nghiệm chính xác của mọi hệ hai phương trình bậc nhất. Nó biến hai phương trình hai ẩn thành một phương trình một ẩn, loại phương trình mà ta đã biết cách giải.

::: note {for=teachers}
Chương này định nghĩa phương pháp thế và chứng minh rằng phương pháp đó đúng: hệ $y = mx + b$, $px + qy = r$ có cùng các nghiệm với hệ $y = mx + b$, $px + q(mx + b) = r$. Mục thứ hai giải một phương trình $px + qy = r$ theo một ẩn, và chọn ẩn có hệ số 1 hoặc $-1$ khi có một ẩn như vậy. Mục thứ ba chứng minh rằng phép thế kết thúc bằng một phương trình $(p + qm)x = r - qb$, và rằng ba trường hợp của phương trình $ax = b$ trong S11, Chương 12 tương ứng với ba trường hợp của Chương 6. Mục cuối dùng phép thế trong các câu chuyện, và chứng minh quy tắc chia theo một tỉ số của S9. Các lỗi hay gặp là thế một biểu thức mà không đặt trong dấu ngoặc, thế vào chính phương trình đã cho ra biểu thức đó, và đưa ra nghiệm chỉ với một ẩn. Người học cũng đọc $0 = 0$ thành $x = 0$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- giải một hệ hai phương trình bậc nhất bằng phương pháp thế, và thử lại nghiệm;
- giải thích vì sao phép thế không làm thay đổi các nghiệm của một hệ;
- chọn ẩn để giải theo, và dùng dấu ngoặc khi thế một biểu thức;
- nhận ra từ một phương trình như $0 = 5$ hay $0 = 0$ rằng một hệ vô nghiệm hay có vô số nghiệm;
- viết các nghiệm của một hệ có vô số nghiệm;
- giải các câu chuyện bằng phương pháp thế, kể cả việc chia một đại lượng theo một tỉ số.

## Trước khi bắt đầu

Từ Chương 6, bạn cần [[system-of-equations|hệ phương trình]], [[solution-of-system|nghiệm của hệ]], và ba trường hợp: một nghiệm, vô nghiệm và vô số nghiệm. Từ S11, bạn cần [[substitution|thay]] một biểu thức vào một biểu thức khác, khai triển dấu ngoặc, và giải [[linear-equation|phương trình bậc nhất]] một ẩn bằng các [[equivalent-equations|phương trình tương đương]]. Bạn cũng cần các phương trình $ax = b$ với $a = 0$ trong S11, Chương 12, ở đó $0 = 0$ là một [[identity|hằng đẳng thức]]. Từ S9, bạn cần một [[ratio|tỉ số]] như $3 : 5$.
