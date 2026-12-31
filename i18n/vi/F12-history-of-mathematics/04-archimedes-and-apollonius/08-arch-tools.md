---
title: Đường cônic như những công cụ
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/08-arch-tools.md
source_hash: "60c5e7fe"
translator: agent
reviewed_by: ""
---

Chương 3 đã gặp cách dùng đầu tiên của các đường cônic. Menaechmus gấp đôi hình lập phương bằng hai đường cônic: các parabol $x^2 = y$ và $y^2 = 2x$ cắt nhau ở chỗ $x^3 = 2$ (@prop:eucl-menaechmus). Một bài toán được giải bằng điểm mà hai đường cong cắt nhau. @sec:eucl-problems đã liệt kê ba bài toán mà thước kẻ và compa không giải được.

## Phẳng, khối và đường

Pappus phân loại các bài toán theo các đường cong mà chúng cần. Heath thuật lại [@heath1921v1, p. 218]: “Người xưa, Pappus nói, chia chúng thành ba lớp, mà họ lần lượt gọi là phẳng, khối, và đường.” Các bài toán phẳng chỉ cần đường thẳng và đường tròn. Các bài toán khối cần các đường cônic. Các bài toán đường cần những đường cong khác, chẳng hạn các đường xoắn ốc, các đường cầu phương, các đường concoit và các đường xixoit. Vậy đường xoắn ốc của @sec:arch-spiral giải bài toán chia ba một góc như một bài toán đường.

Bài toán chia ba một góc cũng là một bài toán khối. Đặt $c = \cos\theta$ và $k = \cos 3\theta$. Khi đó
$$ 4c^3 - 3c = k. $$ {#eq:arch-trisection-cubic}
Thay $y = x^2$ vào $x(4y - 3) = k$. Điều này cho $4x^3 - 3x = k$. Vậy parabol $y = x^2$ và đường hypebol $x(4y - 3) = k$, với các tiệm cận $x = 0$ và $y = \frac34$, cắt nhau tại các điểm có $x = \cos\theta$, $\cos(\theta + 120^\circ)$ và $\cos(\theta + 240^\circ)$. Một góc $3\theta$ cho trước cho $k$ bằng thước kẻ và compa, và giao điểm cho $\cos\theta$. Với $3\theta = 60^\circ$, phương trình bậc ba là $4c^3 - 3c = \frac12$, và A5 chỉ ra rằng nghiệm $\cos 20^\circ$ của nó không dựng được (@thm:rcc-trisection).

Vậy bài toán gấp đôi hình lập phương và bài toán chia ba một góc là các bài toán khối. Bài toán cầu phương hình tròn không phẳng cũng không khối. Các giao điểm của hai đường cônic có tọa độ đại số, và $\pi$ không phải là số đại số, theo định lý Lindemann trong A5. Một chương sau của tập này, Chương 6, theo cùng phương pháp này sang toán học Ả Rập: Khayyam giải các phương trình bậc ba bằng hai đường cônic cắt nhau.

## Phát biểu lại làm mất gì

Pappus phân loại các bài toán theo các đường cong giải chúng. Phát biểu lại phân loại chúng theo bậc của một phương trình: một bài toán bậc 2 là phẳng, và một bài toán bậc 3 hoặc bậc 4 là khối. Mối liên hệ đó cần đại số với các chữ cái chỉ các đường thẳng chưa biết, thứ ra đời nhiều thế kỷ sau Pappus. Nó cũng cần các chứng minh rằng một bài toán không có lời giải thuộc một lớp thấp hơn, và không văn bản Hy Lạp nào trong chương này đưa ra một chứng minh như thế.

::: check chk:arch-tools

1. Kiểm tra rằng $\theta = 20^\circ$ thỏa mãn @eq:arch-trisection-cubic với $k = \frac12$, tới bốn chữ số thập phân.
2. $y = x^2$ và $x(4y - 3) = 0$ cắt nhau ở đâu? $k = 0$ cho góc $3\theta$ nào?
3. Bài toán gấp đôi hình lập phương là phẳng, khối hay đường?
:::
