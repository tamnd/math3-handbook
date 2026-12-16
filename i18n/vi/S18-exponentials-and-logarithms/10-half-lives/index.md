---
title: "Chu kỳ bán rã và thời gian nhân đôi"
source: content/S18-exponentials-and-logarithms/10-half-lives/index.md
source_hash: "e3617ac4"
translator: agent
reviewed_by: ""
---

Một tách cà phê có khoảng 100 mg cafein. Cơ thể đào thải cafein chậm. Ở nhiều người lớn, một nửa lượng cafein mất đi sau 5 giờ, và một nửa phần còn lại mất đi sau 5 giờ nữa. Bạn uống tách cà phê lúc 8:00. Lúc 13:00 còn khoảng 50 mg trong cơ thể bạn, lúc 18:00 khoảng 25 mg, và lúc 23:00 khoảng 12,5 mg (@fig:hlf-opening).

::: figure fig:hlf-opening {fig=s18-hlf-opening width=0.8}
Lượng cafein của một tách cà phê trong cơ thể, với chu kỳ bán rã 5 giờ. Cứ mỗi 5 giờ lượng cafein giảm còn một nửa: 100; 50; 25; 12,5 và 6,25 mg. Trong 5 giờ đầu cơ thể đào thải 50 mg, còn từ 23:00 đến 4:00 nó chỉ đào thải 6,25 mg.
:::

Khi nào chỉ còn 10 mg, tức là một phần mười tách cà phê? Đồ thị cho biết: sau 15 giờ và trước 20 giờ. Nhưng chính xác là khi nào? Và vì sao các bước 5 giờ bằng nhau ở lúc đầu cũng như lúc cuối, khi cơ thể đào thải 50 mg trong bước thứ nhất và khoảng 6 mg trong bước thứ tư? Trong chương này ta trả lời cả hai câu hỏi. Câu trả lời cho câu hỏi thứ nhất là $5 \log_2 10 \approx 16.6$ giờ, vào khoảng 0:36 đêm hôm sau.

::: note {for=teachers}
@sec:hlf-doubling-time và @sec:hlf-half-life là phần cốt lõi của chương. Cả hai chứng minh đều đến từ $b^{t + s} = b^t b^s$, và học sinh cần thấy rằng thời điểm bắt đầu $t$ biến mất. @sec:hlf-rule-of-70 chứng minh quy tắc 70 bằng các chặn của $\ln(1 + r)$, và nó lấy $e^x > 1 + x$ từ N1 Giải tích. @sec:hlf-dating áp dụng chu kỳ bán rã vào phương pháp định tuổi bằng cacbon. @sec:hlf-semi-log cần một tiết học với giấy nửa lôgarit hoặc một bảng tính. Các con xúc xắc của @ex:hlf-dice là một thí nghiệm tốt cho lớp học.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chứng minh rằng một mô hình hàm mũ nhân đôi, hoặc giảm một nửa, trong cùng một khoảng thời gian từ mọi thời điểm bắt đầu, và tính khoảng thời gian này bằng lôgarit;
2. viết một mô hình dưới dạng $a \cdot 2^{t/T}$ hoặc $a \left(\frac12\right)^{t/H}$, và tìm $T$ hoặc $H$ từ hai lần đo;
3. dùng quy tắc 70, giải thích vì sao nó đúng, và cho một chặn của sai số của nó;
4. tìm tuổi của một mẫu vật từ tỉ lệ cacbon-14 của nó;
5. vẽ dữ liệu trên một đồ thị nửa lôgarit, quyết định một mô hình hàm mũ có khớp hay không, và đọc mô hình từ một đường thẳng.

## Kiến thức cần có

Từ Chương 1 bạn cần sự tăng và giảm theo một hệ số, và từ Chương 4 bạn cần mô hình hàm mũ $Q(t) = a \cdot b^t$ cùng đồ thị của nó. Từ Chương 6 bạn cần số $e$ và ghép lãi liên tục. Từ Chương 7 bạn cần lôgarit (@def:logd-log): $\log_b x$ là số mũ $y$ với $b^y = x$, $\log$ là lôgarit thập phân và $\ln$ là lôgarit tự nhiên. Từ Chương 8 bạn cần các quy tắc lôgarit và công thức đổi cơ số (@thm:logl-change), và từ Chương 9 bạn cần nghiệm của $a \cdot b^x = c$ (@thm:xeq-solve).
