---
title: Tập các số thực không đếm được
source: content/N1-calculus/01-real-numbers/07-reals-uncountable.md
source_hash: "e49ae178"
translator: agent
reviewed_by: ""
---

F1, Chương 10 gọi một tập là đếm được khi nó hữu hạn hoặc các phần tử của nó có thể liệt kê thành một dãy $x_1, x_2, x_3, \dots$ trong đó mỗi phần tử đều xuất hiện. Tập các số tự nhiên, tập các số nguyên và tập các số hữu tỉ đều đếm được; F1 liệt kê các số hữu tỉ theo một đường zíc zắc qua một lưới các phân số. Tập các số thực thì không đếm được. Georg Cantor chứng minh điều này năm 1874 bằng các khoảng lồng nhau [@cantor1874], mười bảy năm trước lập luận đường chéo nổi tiếng hơn của ông vào năm 1891. Ta đi theo ý tưởng của chứng minh đầu tiên của ông.

::: theorem thm:reals-uncountable (Tập các số thực không đếm được)
Với mỗi dãy số thực $x_1, x_2, x_3, \dots$ có một số thực trong $[0, 1]$ không phải là số hạng của dãy. Vậy $[0, 1]$ và $\mathbb{R}$ không đếm được.
:::

::: proof
Ta dựng các khoảng đóng lồng nhau $I_0 \supseteq I_1 \supseteq I_2 \supseteq \dots$ sao cho $I_n$ có độ dài $3^{-n}$ và $x_n \notin I_n$. Đặt $I_0 = [0, 1]$. Giả sử đã dựng được $I_{n-1} = [a, b]$. Chia nó thành ba phần ba đóng,
$$ [a, a + h], \quad [a + h, a + 2h], \quad [a + 2h, b], \qquad h = (b - a)/3 . $$
Hai phần ba kề nhau chỉ có chung một điểm, còn phần ba đầu và phần ba cuối không giao nhau, nên điểm $x_n$ nằm trong nhiều nhất hai phần ba. Gọi $I_n$ là phần ba bên trái nhất không chứa $x_n$.

Các khoảng $I_n$ lồng nhau, đóng và bị chặn, và $3^{-n} < 1/n$ với $n \ge 1$, nên theo @cor:reals-one-over-n độ dài của chúng trở nên nhỏ hơn mọi $\varepsilon > 0$. Theo @prop:reals-nested-intervals, chúng có đúng một điểm chung $y$, và $y \in [0, 1]$. Với mỗi $n$, $y \in I_n$ và $x_n \notin I_n$, nên $y \neq x_n$. Vậy $y$ không phải là số hạng của dãy.

Không dãy nào liệt kê hết $[0, 1]$, và $[0, 1]$ là tập vô hạn, nên $[0, 1]$ không đếm được. Một tập con của một tập đếm được thì đếm được (F1, Chương 10), nên $\mathbb{R}$ cũng không đếm được.
:::

::: lean thm:reals-uncountable
:::

::: example ex:reals-uncountable-run (Chứng minh trên một danh sách)
Cho danh sách bắt đầu bằng $0.2$, $0.5$, $0.35$, $0.39$. Khi đó $x_1 = 0.2$ nằm trong $[0, \tfrac13]$, nên $I_1 = [\tfrac13, \tfrac23]$. Tiếp theo, $x_2 = 0.5$ nằm trong phần ba giữa $[\tfrac49, \tfrac59]$ của $I_1$, nên $I_2 = [\tfrac13, \tfrac49]$, phần ba bên trái nhất. Tiếp theo, $x_3 = 0.35$ nằm trong phần ba đầu $[\tfrac{9}{27}, \tfrac{10}{27}]$ của $I_2$, nên $I_3 = [\tfrac{10}{27}, \tfrac{11}{27}] \approx [0.3704, 0.4074]$. Cuối cùng, $x_4 = 0.39$ nằm trong phần ba thứ hai của $I_3$, nên $I_4 = [\tfrac{30}{81}, \tfrac{31}{81}] \approx [0.3704, 0.3827]$. Số $y$ mà cả danh sách tạo ra nằm trong $I_4$, nên nó khác cả bốn số hạng. @fig:reals-uncountable-thirds vẽ bốn bước này.
:::

::: figure fig:reals-uncountable-thirds {fig=n1-uncountable-thirds width=1}
Lập luận của Cantor trên danh sách $x_1 = 0.2$, $x_2 = 0.5$, $x_3 = 0.35$, $x_4 = 0.39$. Mỗi hàng vẽ một khoảng, phóng to và chia thành ba phần ba. Phần ba được giữ lại, tô màu, là phần ba bên trái nhất không chứa điểm của danh sách (chấm đặc), và hàng tiếp theo phóng to nó. Các phần ba được giữ lại tiến dần tới một số khác mọi $x_n$.
:::

Chứng minh dùng tính đầy đủ thông qua @prop:reals-nested-intervals, và nó cần tính đầy đủ: nếu chạy trong $\mathbb{Q}$ với một danh sách mọi số hữu tỉ, cùng cách dựng đó cho các khoảng lồng nhau không có điểm chung hữu tỉ nào. Đó không phải là mâu thuẫn. Nó chỉ cho thấy một lần nữa rằng các khoảng lồng nhau trong $\mathbb{Q}$ có thể có giao rỗng.

F1, Chương 10 dùng lập luận đường chéo để chứng minh rằng tập các dãy gồm các chữ số 0 và 1 không đếm được. Cùng ý tưởng đó dùng được cho khai triển thập phân. Từ một danh sách các số trong $[0, 1]$, dựng một số có chữ số thập phân thứ $n$ khác chữ số thập phân thứ $n$ của $x_n$. Tránh các chữ số 0 và 9, để không gặp rắc rối với $0.999\dots = 1$ của @sec:nested-intervals. @exr:reals-diagonal yêu cầu viết chi tiết.

Vì $\mathbb{Q}$ đếm được còn $\mathbb{R}$ thì không, tập các số vô tỉ không đếm được. Nếu chúng lập thành một dãy, ta có thể trộn dãy đó với một danh sách của $\mathbb{Q}$, lần lượt lấy các số hạng từ hai danh sách. Khi đó ta liệt kê được toàn bộ $\mathbb{R}$. Vậy theo nghĩa đếm, hầu hết các số thực là số vô tỉ, dù mỗi khoảng đều chứa số hữu tỉ.

::: check chk:reals-uncountable
1. Tiếp tục @ex:reals-uncountable-run với $x_5 = 0.38$. $I_5$ là phần ba nào của $I_4$?
2. Vì sao điểm $x_n$ có thể nằm trong hai phần ba, nhưng không nằm trong cả ba?
3. Tập tất cả các nghiệm thực của các phương trình $x^2 = q$ với $q \in \mathbb{Q}$, $q \ge 0$, có đếm được không?
:::
