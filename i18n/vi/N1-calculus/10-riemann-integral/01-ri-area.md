---
title: Diện tích dưới một đồ thị
source: content/N1-calculus/10-riemann-integral/01-ri-area.md
source_hash: "82119ea9"
translator: agent
reviewed_by: ""
---

Ta biết diện tích của một hình chữ nhật: chiều rộng nhân chiều cao. Một hình tam giác là một nửa hình chữ nhật, và một đa giác là hợp của các hình tam giác, nên đa giác cũng có diện tích. Miền dưới đồ thị của $x^2$ trên $[0, 1]$ ở @fig:ri-area-problem có một cạnh cong, và không có tập hữu hạn hình tam giác nào lấp đầy được nó. Ta không cố định nghĩa ngay diện tích của miền này. Trước hết ta tìm những số quá nhỏ và những số quá lớn.

Chia $[0, 1]$ thành $n$ đoạn con có độ rộng $1/n$, bởi các điểm $0, \tfrac1n, \tfrac2n, \dots, 1$. Trên đoạn con $[\tfrac{k-1}{n}, \tfrac{k}{n}]$, hàm $x^2$ tăng, nên giá trị nhỏ nhất của nó là $(\tfrac{k-1}{n})^2$ và giá trị lớn nhất là $(\tfrac kn)^2$. Một hình chữ nhật có chiều cao thứ nhất nằm trong miền, và một hình chữ nhật có chiều cao thứ hai chứa phần miền nằm trên đoạn con đó. Với $n = 4$, các hình chữ nhật trong có tổng diện tích
$$ \frac14 \Big( 0 + \frac1{16} + \frac4{16} + \frac9{16} \Big) = \frac{14}{64} = 0.21875 , $$
và các hình chữ nhật ngoài có tổng diện tích
$$ \frac14 \Big( \frac1{16} + \frac4{16} + \frac9{16} + \frac{16}{16} \Big) = \frac{30}{64} = 0.46875 . $$
Nếu miền có diện tích, thì diện tích đó nằm giữa hai số này. Với $n = 10$, hai số là $0.285$ và $0.385$, và khoảng giữa chúng ngắn hơn.

::: example ex:ri-squares (Diện tích trong và diện tích ngoài của $x^2$)
Với $n$ tổng quát, diện tích trong là
$$ L_n = \frac1n \sum_{k=1}^{n} \Big( \frac{k-1}{n} \Big)^2 = \frac{1}{n^3} \sum_{j=0}^{n-1} j^2 = \frac{(n-1)n(2n-1)}{6n^3} , $$
theo công thức $1^2 + 2^2 + \dots + m^2 = m(m+1)(2m+1)/6$, được chứng minh bằng quy nạp ở F1, Chương 7. Tương tự, diện tích ngoài là
$$ U_n = \frac{1}{n^3} \sum_{k=1}^{n} k^2 = \frac{n(n+1)(2n+1)}{6n^3} . $$
Hai tổng chỉ khác nhau ở số hạng đầu và số hạng cuối, nên $U_n - L_n = \frac{1}{n^3}(n^2 - 0) = \frac1n$. Khai triển ra: $L_n = \frac13 - \frac{1}{2n} + \frac{1}{6n^2}$ và $U_n = \frac13 + \frac{1}{2n} + \frac{1}{6n^2}$. Vậy $L_n < \tfrac13 < U_n$ với mọi $n$.
:::

Số $\tfrac13$ nằm giữa mọi diện tích trong và mọi diện tích ngoài. Nó là số duy nhất như vậy. Nếu một số $A$ cũng nằm giữa $L_n$ và $U_n$ với mọi $n$, thì $|A - \tfrac13| \le U_n - L_n = \frac1n$ với mọi $n$, và tính chất Archimedes (@cor:reals-one-over-n) cho $A = \tfrac13$. Chương này định nghĩa diện tích đúng theo cách đó: diện tích dưới đồ thị là số duy nhất nằm giữa mọi bậc thang trong và mọi bậc thang ngoài, khi có đúng một số như vậy. Giá trị $\tfrac13$ ở phổ thông là đúng, và bây giờ ta biết vì sao.

Ví dụ trên dùng ba sự kiện mà mọi khái niệm diện tích hợp lý đều phải có. Ta liệt kê chúng, vì tích phân cũng phải có chúng.

1. Một hình chữ nhật có chiều rộng $w$ và chiều cao $h$ có diện tích $wh$.
2. Một miền nằm trong một miền khác có diện tích không lớn hơn.
3. Một miền bị một đường thẳng đứng cắt thành hai phần có diện tích bằng tổng diện tích của hai phần.

Theo sự kiện 1, các bậc thang có diện tích $L_n$ và $U_n$. Sự kiện 2 đặt diện tích của miền vào giữa hai số đó, và sự kiện 3 cho phép ta cộng các hình chữ nhật theo từng đoạn con.

Hai thay đổi biến phép tính này thành một định nghĩa tổng quát. Thứ nhất, hàm không cần đơn điệu. Trên một đoạn con mà $f$ lúc tăng lúc giảm, chiều cao thích hợp cho hình chữ nhật trong là cận dưới đúng của $f$ trên đoạn con đó, và cho hình chữ nhật ngoài là cận trên đúng. Cận dưới đúng không nhất thiết là giá trị tại một đầu mút của đoạn con, và khi $f$ không liên tục thì nó thậm chí không nhất thiết là một giá trị của $f$. Tính đầy đủ của $\mathbb{R}$ bảo đảm cận dưới đúng và cận trên đúng tồn tại khi $f$ bị chặn. Thứ hai, các đoạn con không cần có độ rộng bằng nhau. Một đường cong dốc ở chỗ này và thoải ở chỗ khác sẽ được xấp xỉ tốt hơn nếu ta dùng những đoạn con hẹp ở chỗ nó dốc. Vì vậy ta cho phép mọi cách chia hữu hạn của $[a, b]$.

Một hàm cũng có thể nhận giá trị âm, như ở @fig:ri-area-problem (b). Khi đó các hình chữ nhật của bậc thang có chiều cao âm, và chúng được tính với dấu $-$. Tích phân của một hàm như vậy là một diện tích có dấu: diện tích phía trên trục trừ diện tích phía dưới trục. Với hàm $g(x) = 0.6(x - 1)(x - 2.6)$ trên $[0, 3.4]$ trong hình, hai phần dương và phần âm gộp lại cho $0.68$, một số mà ta sẽ tính ở Chương 11. Các ứng dụng cần đúng diện tích có dấu. Nếu $v(t)$ là vận tốc của một chiếc xe chạy trên một con đường, thì tích phân của $v$ trên một khoảng thời gian là độ thay đổi vị trí. Thời gian xe chạy lùi được tính với dấu $-$.

::: remark rem:ri-why-define (Vì sao cần một định nghĩa)
Ở phổ thông, tích phân được định nghĩa là “độ thay đổi của một nguyên hàm”. Định nghĩa đó giả sử rằng nguyên hàm tồn tại, và nó không cho tích phân một ý nghĩa nào khi hàm không có nguyên hàm, chẳng hạn một hàm bậc thang có bước nhảy. Nó cũng che đi lý do tích phân là một diện tích. Định nghĩa bằng bậc thang dùng được cho mọi hàm bị chặn mà các bậc thang của nó khép lại, và Chương 11 sẽ chứng minh quy tắc ở phổ thông như một định lý: định lý cơ bản của giải tích.
:::

::: check chk:ri-area
1. Tính diện tích trong và diện tích ngoài của $x^2$ trên $[0, 1]$ với $n = 5$ đoạn con bằng nhau, và kiểm tra rằng $U_5 - L_5 = \tfrac15$.
2. Với $f(x) = 1 - x^2$ trên $[0, 1]$, đầu mút nào của mỗi đoạn con cho hình chữ nhật trong? Biểu diễn diện tích trong và diện tích ngoài qua $L_n$ và $U_n$ của @ex:ri-squares.
3. Vì sao lập luận với $|A - \tfrac13| \le \tfrac1n$ chứng tỏ rằng $A = \tfrac13$, chứ không chỉ chứng tỏ rằng $A$ gần $\tfrac13$?
:::
