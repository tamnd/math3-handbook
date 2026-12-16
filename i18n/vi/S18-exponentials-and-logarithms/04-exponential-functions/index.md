---
title: "Hàm số mũ và đồ thị"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/index.md
source_hash: "689f88ae"
translator: agent
reviewed_by: ""
---

Hãy vẽ các đường cong $y = x^2$ và $y = 2^x$ trên cùng một hệ trục. Tại $x = 2$ cả hai đều cho 4, và tại $x = 4$ cả hai đều cho 16. Giữa hai điểm này parabol cao hơn, và ở bên trái hai đường cong cắt nhau lần thứ ba. Đường cong nào cao hơn ở rất xa về bên phải? Đường cong $y = 2^x$ có bao giờ chạm trục $x$ ở bên trái không? Và làm sao ta phân biệt một đường cong hàm mũ với một parabol khi ta chỉ thấy vài điểm của nó?

::: figure fig:expf-opening {fig=s18-expf-opening width=0.85}
Các đường cong $y = x^2$ và $y = 2^x$ với $-2.5 \le x \le 5$. Chúng cắt nhau tại khoảng $x = -0.767$, tại $x = 2$ và tại $x = 4$. Ở bên trái đường cong $2^x$ chạy sát trục $x$.
:::

Chương 3 đã cho $b^x$ một nghĩa với mọi cơ số $b > 0$ và mọi số mũ thực $x$. Vậy $x \mapsto b^x$ là một hàm số trên tập tất cả các số thực. Trong chương này ta nghiên cứu nó như một hàm số, với các công cụ của S17: tập xác định và tập giá trị, đồ thị, các phép dịch chuyển và hàm ngược của nó. Ta chứng minh rằng đồ thị không bao giờ chạm trục, rằng nó đạt tới mọi chiều cao dương đúng một lần, và rằng rốt cuộc nó vượt mọi parabol. Ta cũng khớp các đường cong hàm mũ với dữ liệu.

::: note {for=teachers}
@sec:expf-definition định nghĩa hàm số mũ và biến các điểm của Chương 1 thành một đường cong. @sec:expf-properties chứng minh hình dạng của đồ thị. Chứng minh rằng tập giá trị là tập tất cả các số dương chia đôi một khoảng lần này đến lần khác và dùng tính đầy đủ của tập số thực từ Chương 3; nó chuẩn bị cho lôgarit của Chương 7. @sec:expf-moving cho thấy một phép tịnh tiến của $b^x$ là một phép co giãn và mọi cơ số cho cùng một hình dạng; lỗi hay gặp về tiệm cận là lỗi phổ biến nhất ở đây. @sec:expf-two-points khớp $a \cdot b^x$ qua hai điểm và so sánh mô hình tuyến tính với mô hình hàm mũ. @sec:expf-vs-powers chứng minh $2^x > x^2$ với $x \ge 5$ và rằng mọi hàm số mũ với cơ số lớn hơn 1 vượt mọi lũy thừa. Phần về trục số thực trong @sec:expf-vs-powers có thể bỏ qua khi đọc lần đầu.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. nhận ra một hàm số mũ, và vẽ đồ thị của nó từ một bảng giá trị;
2. phát biểu và chứng minh tập xác định, tập giá trị, thứ tự và tiệm cận của $y = b^x$, với $b > 1$ và với $0 < b < 1$;
3. dịch chuyển đồ thị của $y = b^x$, cùng với tiệm cận mới, tập giá trị và các giao điểm với hai trục;
4. tìm đường cong $y = a \cdot b^x$ đi qua hai điểm, và chọn giữa một mô hình tuyến tính và một mô hình hàm mũ;
5. chứng minh rằng $2^n > n^2$ với $n \ge 5$, và rằng mọi hàm số mũ với cơ số lớn hơn 1 vượt mọi lũy thừa của $x$.

## Kiến thức cần có

Từ Chương 1 bạn cần [[growth-factor]], [[initial-value]], bất đẳng thức Bernoulli (@prop:dbl-bernoulli) và cuộc đua của @prop:dbl-wins. Từ Chương 2 bạn cần [[rational-exponent|số mũ phân số]], chẳng hạn $2^{3/2} = 2\sqrt{2}$. Từ Chương 3 bạn cần [[real-exponent|số mũ thực]], các quy tắc của chúng (@thm:rexp-laws) và quy tắc thứ tự (@prop:rexp-order-real). Từ S17 bạn cần [[function-domain|tập xác định]] và [[function-range|tập giá trị]] của một hàm số (Chương 1), các phép dịch chuyển đồ thị (Chương 2), đơn ánh (Chương 6) và tiệm cận (Chương 11).
