---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/notes.md
source_hash: "aefae405"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler giải phương trình $x^3 = 1$ trong cuốn Elements of Algebra năm 1770 của ông [@euler1984]. Ông chia $x^3 - 1$ cho $x - 1$ rồi giải phương trình bậc hai $x^2 + x + 1 = 0$. Theo cách viết của ông, hai nghiệm mới là $\frac{-1 + \sqrt{-3}}{2}$ và $\frac{-1 - \sqrt{-3}}{2}$. Trong sách này ta viết chúng là $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$, vì lý do nêu ở @pit:uni-root-sign. Sau đó Euler nhận xét rằng mỗi số đều có ba căn bậc ba.

Mối liên hệ giữa các căn của đơn vị và các đa giác đều đã cho ra cách dựng mới đầu tiên của một đa giác đều kể từ thời Hy Lạp cổ đại. Trước khi rời Göttingen năm 1798, Gauss đã phát hiện rằng có thể dựng đa giác đều 17 cạnh bằng thước kẻ và compa. Ông trình bày phương pháp này trong Mục VII của cuốn Disquisitiones Arithmeticae năm 1801 [@oconnor1996b]. Gauss cũng nêu ra với những số cạnh nào thì phép dựng thực hiện được, và danh sách đó không chứa 7 hay 9 [@stillwell2010].

## Đi tiếp từ đây

Chương 11 bắt đầu từ các nhân tử của $z^n - 1$. Mỗi đa thức với hệ số phức đều phân tích được thành các nhân tử dạng $z - c$, và các căn bậc $n$ của đơn vị là nghiệm của một ví dụ như vậy. Các tổng trong @sec:sums-and-products là trường hợp đầu tiên của hệ thức Vieta, liên hệ các nghiệm của một đa thức với các hệ số của nó.

Quy tắc tính tổng @prop:uni-power-sums là nền tảng của phép biến đổi Fourier rời rạc trong N8 Giải tích Fourier. Phép biến đổi này viết một dãy $n$ số thành một tổ hợp của các dãy $1, \omega^k, \omega^{2k}, \dots$, và đó là phương pháp máy tính dùng để xử lý âm thanh và hình ảnh. Đa thức có các nghiệm là các căn nguyên thủy bậc $n$ của đơn vị có các hệ số nguyên. Các tập sách về đại số nghiên cứu đa thức này, và chứng minh khẳng định của Gauss về các đa giác đều.

Trong thư viện Lean của sách này, các căn bậc $n$ của đơn vị tạo thành nhóm `rootsOfUnity n` gồm các phần tử khả nghịch của tập số phức, và một căn nguyên thủy thỏa mãn `IsPrimitiveRoot`. Số $\omega$ của @eq:uni-omega là một căn nguyên thủy theo `Complex.isPrimitiveRoot_exp`.

## Sách khác

Andreescu và Andrica [@andreescu2005] có cả một chương về căn của đơn vị, với nhiều bài toán lấy từ các kỳ thi học sinh giỏi. Needham [@needham2023] vẽ các căn của đơn vị và các đa giác như những phép quay của mặt phẳng. Rusczyk [@rusczyk2009] dùng căn của đơn vị để giải các bài toán hình học và tổ hợp. Stillwell [@stillwell2010] kể lại lịch sử của các phép dựng đa giác đều.
