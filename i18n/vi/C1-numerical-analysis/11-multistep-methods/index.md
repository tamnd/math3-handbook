---
title: "Phương pháp đa bước tuyến tính và định lý tương đương của Dahlquist"
source: content/C1-numerical-analysis/11-multistep-methods/index.md
source_hash: "c92016dd"
translator: agent
reviewed_by: ""
---

Phương pháp hiện 2 bước
$$ y_{n + 2} + 4 y_{n + 1} - 5 y_n = h (4 f_{n + 1} + 2 f_n) $$
có bậc 3, hơn phương pháp Adams-Bashforth bậc 2 một bậc, và chi phí như nhau, một lần tính $f$ cho mỗi bước. Chạy cả hai trên $y' = y$, $y(0) = 1$ đến $t = 1$, với giá trị khởi đầu $y_1$ lấy từ một bước Runge-Kutta. @fig:lmm-opening cho thấy các sai số. Với $h = 0.025$, phương pháp bậc hai có sai số $6.8 \cdot 10^{-4}$ tại $t = 1$. Phương pháp bậc ba có các sai số $2.8$, $1.6 \cdot 10^{6}$ và $9.3 \cdot 10^{18}$ với $h = 0.1$, $0.05$ và $0.025$. Sai số của nó tăng khi bước giảm.

::: figure fig:lmm-opening {fig=c1-lmm-opening width=0.8}
Sai số trên $[0, 1]$ đối với $y' = y$, $y(0) = 1$ của phương pháp hiện 2 bước bậc 3 ở trên với $h = 0.1$, $0.05$ và $0.025$ (màu nhấn), và của phương pháp Adams-Bashforth bậc 2 với $h = 0.025$ (màu đen). Thang đo là thang lôgarit. Mỗi lần chia đôi bước lại làm phương pháp bậc 3 tệ hơn; tại $t = 1$, sai số của nó lên tới $9.3 \cdot 10^{18}$.
:::

Một phương pháp đa bước tính giá trị tiếp theo từ một vài giá trị trước đó. Điều này tiết kiệm các lần tính $f$, nhưng phương pháp giờ là một hệ thức truy hồi cấp $k$, và một hệ thức truy hồi có thể có những nghiệm tăng. Phương pháp bậc 3 ở trên có một nghiệm như vậy, các lũy thừa của $-5$, và mỗi sai số làm tròn cũng như mỗi sai số địa phương đều khởi động một bản sao của nó. Vì vậy sai số địa phương nhỏ là chưa đủ. Phương pháp còn phải có tính ổn định không: các nghiệm của một đa thức dựng từ các hệ số của nó phải nằm trong đĩa đơn vị đóng. Năm 1956, Dahlquist chứng minh rằng tính nhất quán cùng với tính ổn định không tương đương với sự hội tụ, và rằng tính ổn định không giới hạn bậc. Hai định lý này là trọng tâm của chương.

Trước hết, chúng ta xây dựng các phương pháp Adams từ phép nội suy và ghép chúng thành cặp dự báo và hiệu chỉnh. Sau đó, chúng ta nghiên cứu phương pháp đa bước tuyến tính tổng quát: bậc của nó tính từ các hệ số, các công thức vi phân lùi, tính nhất quán, nghiệm của các phương trình sai phân tuyến tính và tính ổn định không. Chúng ta chứng minh đầy đủ định lý tương đương, và chứng minh rào cản về bậc khi $k$ nhỏ. Chương kết thúc với bài toán Kepler, nơi các phương pháp Adams cạnh tranh với cặp Runge-Kutta của Chương 10.

Các chương trình nằm trong `examples/C1/multistep/`, và các chương trình vẽ hình nằm trong `figs/C1/`. Chương 12 tiếp tục với các bài toán cứng, nơi các công thức vi phân lùi của chương này là những phương pháp được ưu tiên.

## Mục tiêu

Học xong chương này, bạn có thể:

- suy ra các hệ số của các công thức Adams-Bashforth, Adams-Moulton và các công thức vi phân lùi từ một đa thức nội suy;
- chạy một cặp dự báo và hiệu chỉnh và ước lượng sai số địa phương của nó bằng mẹo Milne;
- tính bậc và hằng số sai số của một phương pháp đa bước tuyến tính từ các hệ số của nó;
- kiểm tra tính nhất quán và điều kiện nghiệm từ hai đa thức đặc trưng;
- giải một phương trình sai phân tuyến tính hệ số hằng, kể cả khi có nghiệm bội;
- chứng minh rằng một phương pháp đa bước tuyến tính hội tụ khi và chỉ khi nó nhất quán và có tính ổn định không, và rằng sai số toàn cục của nó có cỡ $h^{p}$;
- phát biểu rào cản Dahlquist thứ nhất và chứng minh nó khi $k \le 2$;
- đánh giá khi nào một chương trình đa bước thắng một chương trình Runge-Kutta.

## Kiến thức cần có

Từ Chương 10, bạn cần [[initial-value-problem|bài toán giá trị ban đầu]] ở dạng @eq:osm-ivp với [[lipschitz-condition|điều kiện Lipschitz]], [[local-truncation-error|sai số chặt cụt địa phương]], [[order-of-a-method|bậc]] và [[consistent-method|tính nhất quán]] của các phương pháp một bước (@sec:osm-one-step), [[discrete-gronwall-lemma|bổ đề Gronwall rời rạc]] (@lem:osm-discrete-gronwall), [[classical-runge-kutta-method|phương pháp Runge-Kutta cổ điển]] và cặp Dormand-Prince (@sec:osm-step-control). Bạn cũng cần [[implicit-euler-method|phương pháp Euler ẩn]] và [[trapezoidal-method|phương pháp hình thang]] cùng với cách giải chúng bằng phép lặp điểm bất động và phương pháp Newton (@sec:osm-implicit). Từ Chương 3, bạn cần phép nội suy đa thức ở [[lagrange-basis|dạng Lagrange]] (@eq:itp-lagrange) và sai số của nó (@thm:itp-error). Từ A2, bạn cần [[companion-matrix|ma trận đồng hành]] (@def:rcf-companion) và [[jordan-form|dạng Jordan]] (@thm:jor-existence). Từ N1, bạn cần định lý Taylor và [[uniform-continuity|tính liên tục đều]].
