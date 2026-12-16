---
title: "Giải phương trình mũ"
source: content/S18-exponentials-and-logarithms/09-exponential-equations/index.md
source_hash: "e83a6427"
translator: agent
reviewed_by: ""
---

Một đám vi khuẩn nuôi cấy có 3 nghìn tế bào lúc giữa trưa, và số tế bào tăng gấp đôi mỗi giờ. Sau $x$ giờ nó có $3 \cdot 2^x$ nghìn tế bào. Khi nào nó đạt 50 nghìn? Ta phải giải phương trình $3 \cdot 2^x = 50$. Sau 4 giờ có 48 nghìn tế bào, và sau 5 giờ có 96 nghìn, nên câu trả lời nằm giữa 4 và 5. Nhưng chính xác là ở đâu? Và làm sao tìm ra nó bằng bút chì, máy tính bỏ túi và một lý do cho mỗi bước?

::: figure fig:xeq-opening {fig=s18-xeq-opening width=0.8}
Đồ thị của $y = 3 \cdot 2^x$ và đường thẳng $y = 50$. Chúng cắt nhau tại một điểm, tại $x = \log_2 \frac{50}{3} \approx 4.059$. Các điểm tại $x = 4$ và $x = 5$ nằm dưới và trên đường thẳng.
:::

Một phương trình có ẩn nằm ở số mũ là một phương trình mũ. Trong chương này ta giải những phương trình như vậy theo ba cách. Khi cả hai vế là lũy thừa của cùng một cơ số, ta so sánh các số mũ. Khi không phải vậy, ta lấy lôgarit. Khi phương trình ẩn chứa một phương trình bậc hai, ta đặt $u = b^x$. Sau đó ta chuyển sang các phương trình chứa lôgarit, nơi có thể xuất hiện nghiệm thừa, và sang các bất phương trình, nơi chiều của bất đẳng thức có thể bị đổi.

::: note {for=teachers}
@sec:xeq-same-base giải các phương trình có một cơ số bằng cách so sánh các số mũ; mục này chỉ cần biết $b^x$ là đơn ánh. @sec:xeq-take-logs chứng minh rằng $a \cdot b^x = c$ có đúng một nghiệm khi $\frac{c}{a} > 0$, và cho nghiệm đó dưới dạng một lôgarit; đây là cột mốc của cả cuốn sách, nên hãy dành đủ thời gian cho nó. @sec:xeq-quadratic đặt $u = b^x$ và loại các nghiệm $u \le 0$. @sec:xeq-log-equations giải các phương trình chứa lôgarit và cho thấy vì sao các quy tắc lôgarit có thể đưa vào nghiệm thừa: hãy yêu cầu học sinh viết điều kiện xác định trước và thử lại từng đáp số ở cuối. @sec:xeq-inequalities giải các bất phương trình; lỗi hay gặp nhất là chia cho một lôgarit âm như $\log 0.8$ mà vẫn giữ chiều của dấu.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. giải một phương trình như $4^{x + 1} = 8^x$ bằng cách viết cả hai vế dưới dạng lũy thừa của cùng một cơ số;
2. giải mọi phương trình $a \cdot b^x = c$, cho đáp số chính xác bằng một lôgarit và đáp số thập phân, và nói được khi nào phương trình vô nghiệm;
3. giải các phương trình như $4^x - 6 \cdot 2^x + 8 = 0$ bằng cách đặt $u = 2^x$;
4. giải các phương trình chứa lôgarit, tìm điều kiện xác định của chúng, và loại các nghiệm thừa;
5. giải các bất phương trình như $0.8^n < 0.01$, và đổi chiều dấu khi cơ số nhỏ hơn 1.

## Kiến thức cần có

Từ Chương 4 bạn cần [[exp-function|hàm số mũ]] và dáng điệu của nó: nó là đơn ánh và nhận mỗi giá trị dương đúng một lần (@thm:expf-shape và @thm:expf-range). Từ Chương 7 bạn cần [[logarithm|lôgarit]] (@def:logd-log), và từ Chương 8 bạn cần [[laws-of-logarithms|các quy tắc lôgarit]] và [[change-of-base|đổi cơ số]]. Từ S15 bạn cần [[zero-product-property|tính chất tích bằng không]] và [[quadratic-formula|công thức nghiệm]]. Từ S11 bạn cần [[equivalent-equations|phương trình tương đương]] và các quy tắc giải [[linear-inequality|bất phương trình bậc nhất]].
