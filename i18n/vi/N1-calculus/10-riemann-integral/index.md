---
title: Tích phân Riemann
source: content/N1-calculus/10-riemann-integral/index.md
source_hash: "f93e9fe3"
translator: agent
reviewed_by: ""
---

Ở trường phổ thông, tích phân của $x^2$ từ 0 đến 1 bằng $\tfrac13$, và quy tắc tính cho ta kết quả trong một dòng: một nguyên hàm của $x^2$ là $x^3/3$, và $\tfrac13 - 0 = \tfrac13$. Quy tắc này trả lời một câu hỏi mà nó không bao giờ đặt ra: “diện tích dưới đồ thị” là số nào, và vì sao một số như vậy tồn tại? @fig:ri-area-problem vẽ miền đó. Các cạnh của miền không thẳng, nên không có công thức nào cho hình chữ nhật hay hình tam giác cho ta diện tích của nó.

::: figure fig:ri-area-problem {fig=n1-area-problem width=1}
(a) Miền nằm giữa đồ thị của một hàm dương $f$ và trục $x$, trên $[a, b]$. Diện tích $A$ của miền là số mà chương này định nghĩa. (b) Với một hàm đổi dấu, tích phân tính các miền nằm trên trục với dấu $+$ và miền nằm dưới trục với dấu $-$.
:::

Chương này định nghĩa tích phân mà không dùng đạo hàm. Ý tưởng này đã có từ lâu: Archimedes tìm diện tích của một hình viên phân parabol bằng cách kẹp nó giữa các hình ghép từ những tam giác. Ta kẹp miền giữa hai bậc thang gồm các hình chữ nhật, một bậc thang nằm trong và một bậc thang nằm ngoài. Khi hai bậc thang có thể gần nhau tùy ý, có đúng một số nằm giữa mọi diện tích trong và mọi diện tích ngoài, và số đó là tích phân. Đây là định nghĩa của Darboux, và ở mỗi bước, các chứng minh đều dùng tính đầy đủ của $\mathbb{R}$ từ Chương 1. Ta chứng minh rằng hàm đơn điệu và hàm liên tục thì khả tích, chứng minh các quy tắc của tích phân, và chỉ ra rằng các tổng của Riemann, với một giá trị của $f$ trên mỗi đoạn con, cho cùng một tích phân. Chương kết thúc với một hàm không có tích phân. Sau đó Chương 11 nối tích phân với đạo hàm của Chương 7.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính tổng dưới và tổng trên của một hàm ứng với một phân hoạch, và dùng chúng để tìm một tích phân từ định nghĩa, như với $x$ và $x^2$;
- chứng minh một hàm bị chặn là khả tích bằng tiêu chuẩn Riemann, qua một phân hoạch có tổng trên và tổng dưới chênh nhau ít hơn $\varepsilon$;
- chứng minh rằng mọi hàm đơn điệu và mọi hàm liên tục trên $[a, b]$ đều khả tích;
- dùng tính tuyến tính, tính cộng tính theo khoảng, thứ tự của các tích phân và định lý giá trị trung bình của tích phân để tính và để ước lượng tích phân;
- tính một giới hạn của tổng như một tích phân nhờ tổng Riemann, và chỉ ra rằng hàm Dirichlet không có tích phân.

## Kiến thức cần có

Bạn cần cận trên đúng và cận dưới đúng (@def:reals-supremum) cùng tính chất xấp xỉ (@prop:reals-sup-approx), tính chất Archimedes (@thm:reals-archimedean) và tính trù mật của các số hữu tỉ (@thm:reals-rationals-dense), tất cả đều ở Chương 1. Từ Chương 5, bạn cần tính liên tục (@def:continuous-on), và từ Chương 6, bạn cần định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value), định lý giá trị trung gian (@thm:intermediate-value) và định lý Heine-Cantor (@thm:heine-cantor). Các tổng với $\sum$ và các chứng minh bằng quy nạp là những gì có ở F1, Chương 7. Chương này không dùng đạo hàm.
