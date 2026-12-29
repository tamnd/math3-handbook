---
title: "Những gì đã biết"
source: content/D13-posets-lattices-matroids/02-linear-extensions/08-lnx-known.md
source_hash: "805462c4"
translator: agent
reviewed_by: ""
---

Mục này nêu các kết quả về giả thuyết mà không chứng minh. Mục kết thúc bằng các tuyên bố của năm 2026, mỗi tuyên bố kèm ngày của nó. Không kết quả nào trong số này được dùng trong một chứng minh của cuốn sách này.

Năm 1984, J. Kahn và M. Saks chứng minh một cận dưới cho $\delta(P)$ bằng các bất đẳng thức hình học [@kahnsaks1984]. G. Brightwell, S. Felsner và W. T. Trotter nâng cận này lên năm 1995 [@brightwellfelsnertrotter1995]. Năm 1991, J. Kahn và N. Linial đưa ra một chứng minh dễ hơn cho cận yếu hơn $1/(2e) \approx 0.1839$ [@kahnlinial1991; @chanpak2025, Section 13]. Chứng minh này dùng bất đẳng thức Brunn-Minkowski, và @exr:lnx-centroid đi theo một bước của nó. Bảng liệt kê hai cận tốt nhất và một số lớp tập sắp thứ tự mà giả thuyết đã được chứng minh cho chúng.

| Phát biểu | Năm | Nguồn |
| --- | --- | --- |
| $\delta(P) \ge 3/11 \approx 0.2727$ với mỗi tập sắp thứ tự hữu hạn không phải là xích | 1984 | [@kahnsaks1984] |
| $\delta(P) \ge (5 - \sqrt{5})/10 \approx 0.2764$ với mỗi tập sắp thứ tự hữu hạn không phải là xích | 1995 | [@brightwellfelsnertrotter1995] |
| giả thuyết cho các tập sắp thứ tự có độ rộng $2$ (@thm:lnx-width-two) | 1984 | [@linial1984] |
| giả thuyết cho các nửa thứ tự | 1989 | [@brightwell1989] |
| giả thuyết cho các tập sắp thứ tự có nhiều nhất $14$ phần tử, bằng máy tính | 2026, chưa được bình duyệt | [@gupta2026] |

@fig:lnx-constants đặt hai cận lên một đường thẳng. Cả hai đều nhỏ hơn $1/3$, và khoảng cách còn lại vẫn vào khoảng $0.057$. Năm 1999 G. Brightwell công bố một bài báo với nhan đề “Balanced pairs in partial orders” [@brightwell1999]. Bản thảo [@aireschanpakpanova2026, Section 1] liệt kê thêm các lớp mà giả thuyết đã được chứng minh cho chúng. Trong số đó có các tập sắp thứ tự có đồ thị phủ là một rừng (2019). Một lớp khác là các tập sắp thứ tự không chứa N (2012). Trong một tập sắp thứ tự không chứa N, không có bốn phần tử $a, b, c, d$ nào sao cho $c$ phủ $a$ và $b$, $d$ phủ $b$, và không có hai phần tử nào khác trong bốn phần tử đó so sánh được. Điều kiện là về quan hệ phủ, nên một tập sắp thứ tự không chứa N vẫn có thể chứa các quan hệ của một chữ $N$ như vậy.

::: figure fig:lnx-constants {fig=d13-lnx-constants width=0.85}
Các cận dưới đã được chứng minh của $\delta(P)$ trên đoạn thẳng từ $0$ đến $1/2$, cho các tập sắp thứ tự không phải là xích: $3/11$ từ năm 1984 và $(5 - \sqrt{5})/10$ từ năm 1995. Giá trị theo giả thuyết $1/3$ nằm bên phải cả hai. Giá trị $1/2$ là lớn nhất có thể.
:::

Một nửa thứ tự là một tập sắp thứ tự thuộc một loại đặc biệt: có thể gán cho các phần tử của nó các số $f(x)$ sao cho $x < y$ khi và chỉ khi $f(x) + 1 < f(y)$. Một số đối xứng của một tập sắp thứ tự cũng cho cận $1/3$, và @exr:lnx-automorphism chứng minh một trường hợp như vậy.

Việc đếm nói chung là khó. G. Brightwell và P. Winkler chứng minh năm 1991 rằng việc tính $e(P)$ là #P-đầy đủ [@brightwellwinkler1991]. Do đó một thuật toán tính $e(P)$ trong thời gian đa thức theo $n$ sẽ đếm được các nghiệm của mỗi bài toán thuộc #P trong thời gian đa thức, và người ta chưa biết thuật toán nào như vậy. Bảng của @alg:lnx-count dùng được khi số tập dưới nhỏ, chẳng hạn khi độ rộng nhỏ.

Ba bản thảo năm 2026 đưa ra các tuyên bố về giả thuyết. Vào ngày 29 tháng 12 năm 2026, chưa bản thảo nào trong số đó được bình duyệt, và chương này không dùng bản thảo nào trong số đó trong một chứng minh.

- Ngày 27 tháng 7 năm 2026, A. Gupta thông báo một phép kiểm tra bằng máy tính giả thuyết phân hoạch vàng của Peczarski cho các tập sắp thứ tự có nhiều nhất $14$ phần tử [@gupta2026]. Giả thuyết đó kéo theo giả thuyết $1/3$-$2/3$ [@gupta2026, Section 1.3]. Phiên bản ngày 30 tháng 7 năm 2026 bổ sung các hằng số cân bằng của tất cả $1338193159771$ tập sắp thứ tự có $14$ phần tử, sai khác một phép đẳng cấu. Giá trị nhỏ nhất lớn hơn $1/3$ là $37/106$, và đúng $128$ lớp có giá trị $1/3$.
- Ngày 25 tháng 9 năm 2026, M. Aires, S. H. Chan, I. Pak và G. Panova tuyên bố một cận $(5 - \sqrt{5})/10 + \varepsilon$ với một số $\varepsilon > 0$ nhỏ nào đó [@aireschanpakpanova2026]. Phần tóm tắt gọi đây là kết quả tổng quát đầu tiên hướng tới giả thuyết trong hơn ba mươi năm.
- Ngày 16 tháng 12 năm 2026, A. Aguilera tuyên bố một chứng minh của giả thuyết cùng với các trường hợp xảy ra đẳng thức [@aguilera2026]. Tuyên bố là $\delta(P) = 1/3$ khi và chỉ khi $P$ không phải là xích và là một tổng thứ tự của các phần tử đơn lẻ và các bản sao của $2 + 1$, và $\delta(P) > 1/3 + 10^{-8}$ với mỗi tập sắp thứ tự khác không phải là xích. Điều này nói nhiều hơn giả thuyết. Phần tóm tắt nói rằng “một chứng minh hình thức trong Lean bao gồm các phép tính hữu hạn”. Bài báo trích dẫn một chứng minh khác cũng được tuyên bố vào tháng 12 năm 2026 trên trang Hexagon, và ta chỉ biết tuyên bố thứ hai này qua trích dẫn đó.

Cùng ngày với cận ở trên, 25 tháng 9 năm 2026, M. Aires tuyên bố một chứng minh của một giả thuyết của Kahn và Saks [@aires2026]. Tuyên bố là một độ rộng đủ lớn buộc $\delta(P)$ gần $1/2$ tùy ý.

Số $128$ khớp với tuyên bố của A. Aguilera ở trên. Phần tóm tắt của A. Gupta cũng nói rằng mỗi lớp trong $128$ lớp là một tổng thứ tự như vậy. Một tổng thứ tự của các phần tử đơn lẻ và các bản sao của $2 + 1$ có $14$ phần tử là một dãy các phần có kích thước $1$ và $3$ với tổng bằng $14$. Có $129$ dãy như vậy, và một trong số đó là xích. Có thể đọc ra dãy từ tập sắp thứ tự, nên các dãy khác nhau cho các tập sắp thứ tự không đẳng cấu với nhau. @exr:lnx-sums-of-two-one chứng minh rằng $128$ tập sắp thứ tự còn lại có $\delta = 1/3$.

Tiếp theo là gì? @cor:lnx-intersection nói rằng một tập sắp thứ tự là giao của tất cả các mở rộng tuyến tính của nó. Chương 3 hỏi cần ít nhất bao nhiêu mở rộng tuyến tính là đủ. Số nhỏ nhất này là số chiều của tập sắp thứ tự.

::: check chk:lnx-known

1. Số nào lớn hơn, $3/11$ hay $(5 - \sqrt{5})/10$? Tính cả hai số với bốn chữ số thập phân.
2. Xét một tổng thứ tự của các phần tử đơn lẻ và các bản sao của $2 + 1$, trong đó có ít nhất một bản sao của $2 + 1$. Vì sao tổng đó chỉ ra rằng không thể nâng hằng số $1/3$ của giả thuyết lên?
3. Đếm các dãy gồm các phần $1$ và $3$ với tổng bằng $7$. Có bao nhiêu tập sắp thứ tự có $7$ phần tử có dạng nêu trong câu hỏi thứ hai?
:::
