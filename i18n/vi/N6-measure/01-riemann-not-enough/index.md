---
title: "Vì sao tích phân Riemann chưa đủ"
source: content/N6-measure/01-riemann-not-enough/index.md
source_hash: "1cb0772f"
translator: agent
reviewed_by: ""
---

Có hai cách cộng diện tích dưới một đồ thị. @fig:riem-opening vẽ cả hai cách cho cùng một hàm trên $[0, 1]$. Riemann cắt miền xác định thành những mẩu ngắn và dựng một cột trên mỗi mẩu. Lebesgue cắt miền giá trị thành những lớp mỏng, và với mỗi lớp ông hỏi tập các $x$ mà đồ thị chạm tới lớp đó lớn đến đâu. Ở khung bên phải, tập nơi $0.6 \le f < 0.8$ đã là hợp của ba khoảng, và với một hàm kém hiền hơn nó có thể là một tập mà không danh sách khoảng nào mô tả được. Để cộng các lớp lại, ta phải biết kích thước của những tập như thế. Tập sách này xây dựng khái niệm kích thước đó và tích phân đi kèm với nó.

::: figure fig:riem-opening {fig=n6-riem-opening width=0.95}
Hàm $f(x) = \frac12 + \frac14 \sin 2\pi x + 0.17 \sin(6\pi x + \frac12)$ trên $[0, 1]$. Trái: Riemann cắt miền xác định thành mười mẩu và dựng trên mỗi mẩu một cột cao bằng giá trị của $f$ tại đầu mút trái. Phải: Lebesgue cắt miền giá trị tại các mức $0.2$, $0.4$, $0.6$ và $0.8$. Trong mỗi lớp, các hình chữ nhật tô đậm đứng trên tập nơi $f$ chạm tới đỉnh của lớp. Các vạch đậm trên trục là tập $\{0.6 \le f < 0.8\}$, gồm ba khoảng.
:::

Tích phân Riemann của N1 yếu trước các giới hạn. N3 đã sửa chữa các giới hạn trên một khoảng, nhưng nó chỉ đo được các khoảng.

Chương này bắt đầu từ những giới hạn mà tích phân Riemann đánh mất (@sec:riem-limits, @sec:riem-n3). Việc cắt miền giá trị (@sec:riem-slicing) dẫn tới một danh sách mong muốn cho một độ dài trên mọi tập con của $\mathbb{R}$ (@sec:riem-length), và tập Vitali (@sec:riem-vitali) cùng nghịch lý Banach-Tarski (@sec:riem-paradoxes) cho thấy danh sách đó không thể đáp ứng được. Lối thoát là chỉ đo một số tập, và @sec:riem-plan vạch ra con đường tới định lý vi phân của Lebesgue.

## Mục tiêu

Sau chương này bạn có thể:

- đưa ra những giới hạn của các hàm khả tích Riemann mà không khả tích Riemann;
- chứng minh rằng một tập số thực đếm được có độ đo không;
- tính một tổng Lebesgue từ kích thước của các tập mức;
- phát biểu danh sách mong muốn cho một độ dài trên mọi tập con của $\mathbb{R}$;
- dựng một tập Vitali và chứng minh rằng không có độ dài nào thỏa mãn danh sách mong muốn trên mọi tập con;
- phát biểu nghịch lý Banach-Tarski và vẽ nhóm tự do nằm phía sau nó.

## Kiến thức cần có

Từ N1 bạn cần tích phân Riemann (@def:riemann-integrable, @thm:riemann-criterion), hàm Dirichlet (@prop:ri-dirichlet) và tích phân của một giới hạn đều (@thm:uniform-limit-integral). Từ N3 bạn cần các tập có độ đo không (@def:leb-measure-zero, @prop:leb-countable-union, @thm:leb-interval-not-null), tiêu chuẩn Lebesgue (@thm:leb-criterion), tập Cantor béo (@prop:leb-fat-cantor), khoảng cách $d_1$ và tính không đầy đủ của nó (@eq:leb-d1, @prop:leb-l1-not-complete), và tích phân Riesz (@def:leb-integral). Từ F1 bạn cần các tập đếm được (@def:countable, @thm:rationals-countable) và các lớp tương đương, và từ F3 bạn cần tiên đề chọn (@def:zfc-choice).
