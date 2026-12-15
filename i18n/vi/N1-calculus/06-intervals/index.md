---
title: Hàm liên tục trên khoảng
source: content/N1-calculus/06-intervals/index.md
source_hash: "ff30096d"
translator: agent
reviewed_by: ""
---

Ở trường phổ thông, ta tìm nghiệm của một phương trình nhờ một lần đổi dấu. Đa thức $x^3 - x - 1$ bằng $-1$ tại $x = 1$ và bằng $5$ tại $x = 2$, nên “đồ thị phải cắt trục hoành” ở đâu đó giữa 1 và 2. Tương tự, một hàm liên tục trên một khoảng đóng “có giá trị lớn nhất”, và cách làm ở phổ thông tìm giá trị đó bằng cách cho đạo hàm bằng không. @fig:int-ivt vẽ hình ảnh thứ nhất: một đồ thị bắt đầu ở dưới một đường thẳng nằm ngang, kết thúc ở trên đường thẳng đó, và cắt nó trên đường đi.

::: figure fig:int-ivt {fig=n1-ivt width=0.8}
Một hàm liên tục trên $[a, b]$ với $f(a) < y < f(b)$. Đồ thị cắt đường mức ở độ cao $y$ tại ba điểm $c_1$, $c_2$ và $c_3$. Định lý giá trị trung gian bảo đảm có ít nhất một điểm như vậy; định lý không nói có bao nhiêu điểm, cũng không nói chúng nằm ở đâu.
:::

Chương 5 đã làm chính xác khái niệm “liên tục” tại từng điểm một. Chương này chứng minh những gì tính liên tục trên cả một khoảng mang lại, và mỗi chứng minh đều dùng tính đầy đủ của $\mathbb{R}$ từ Chương 1. Định lý giá trị trung gian đến trước, với một chứng minh bằng chia đôi, đồng thời cũng là một thuật toán. Định lý này cho ta nghiệm của các đa thức bậc lẻ và các điểm bất động. Tiếp theo là định lý giá trị lớn nhất nhỏ nhất, chứng minh qua định lý Bolzano-Weierstrass của Chương 3. Sau đó, tính liên tục đều đòi hỏi một $\delta$ dùng được cho mọi điểm cùng một lúc. Chương kết thúc với hàm ngược của một hàm liên tục tăng ngặt, và hàm ngược này cũng liên tục; từ đó ta có tính liên tục của căn bậc $n$, và ở Chương 16 là tính liên tục của hàm lôgarit.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh một phương trình có nghiệm trong một khoảng cho trước, và tìm nghiệm đó với độ chính xác cho trước bằng phương pháp chia đôi, với một chặn đã được chứng minh cho sai số và cho số bước;
- chứng minh rằng mỗi đa thức bậc lẻ có một nghiệm thực, và mỗi ánh xạ liên tục từ $[a, b]$ vào chính nó có một điểm bất động;
- phát biểu định lý giá trị lớn nhất nhỏ nhất, và chỉ ra bằng ví dụ rằng mỗi giả thiết của nó đều cần thiết;
- xác định một hàm có liên tục đều hay không, bằng một $\delta$ dùng được cho mọi điểm, hoặc bằng hai dãy chứng tỏ rằng không có $\delta$ như vậy;
- chứng minh rằng một hàm liên tục và đơn ánh trên một khoảng thì đơn điệu ngặt, và hàm ngược của nó liên tục.

## Kiến thức cần có

Bạn cần khái niệm liên tục tại một điểm (@def:continuous-at), dạng của nó theo dãy (@cor:cont-sequential), và sự kiện một hàm liên tục giữ nguyên dấu gần một điểm (@prop:cont-sign), tất cả đều ở Chương 5. Từ Chương 1, bạn cần khoảng (@def:reals-interval), tính chất khoảng lồng nhau (@prop:reals-nested-intervals), cận trên đúng (@def:reals-supremum) và tính chất xấp xỉ của nó (@prop:reals-sup-approx). Từ Chương 2 và Chương 3, bạn cần giới hạn của dãy (@def:sequence-limit), sự kiện giới hạn bảo toàn bất đẳng thức không ngặt (@prop:limit-preserves-le), và định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass). Hàm đơn ánh và hàm ngược là những khái niệm của F1, Chương 5. Các hàm $\exp$, $\ln$ và $\sin$ chỉ xuất hiện trong ví dụ và bài tập; Chương 16 định nghĩa chúng.
