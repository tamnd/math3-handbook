---
title: Các quy tắc lôgarit
source: content/S18-exponentials-and-logarithms/08-laws-of-logarithms/index.md
source_hash: "7fb578f9"
translator: agent
reviewed_by: ""
---

Hãy nhân 512 với 4096. Với giấy và bút chì, việc này mất vài phút. Bây giờ hãy nhìn bảng các lũy thừa của 2 trong @fig:logl-opening. Số 512 là $2^9$, và 4096 là $2^{12}$. Cộng các số mũ: $9 + 12 = 21$. Trong bảng, $2^{21} = 2\,097\,152$. Vậy $512 \cdot 4096 = 2\,097\,152$, và ta không hề nhân. Ta đã cộng hai số nhỏ và tra bảng hai lần.

::: figure fig:logl-opening {fig=s18-logl-opening width=1}
Nhân bằng cách cộng. Hàng trên cho các số mũ $n$, và hàng dưới cho các lũy thừa $2^n$. Để nhân 512 với 4096, hãy tìm các số mũ 9 và 12 của chúng, cộng chúng lại, và đọc lũy thừa ở dưới $9 + 12 = 21$.
:::

Mẹo này dùng được cho các lũy thừa của 2. Nó có dùng được cho mọi cặp số, chẳng hạn $3.7 \cdot 52.9$, không? Có, nếu ta biết số mũ của mọi số dương, và số mũ đó chính là lôgarit của số ấy. Trong chương này ta chứng minh ba quy tắc biến tích thành tổng, thương thành hiệu và lũy thừa thành tích. Chúng là các quy tắc tính lũy thừa đọc theo chiều ngược lại. Ta chuyển một lôgarit từ cơ số này sang cơ số khác, và liệt kê những lỗi mà học sinh hay mắc. Cuối cùng, ta xem các bảng lôgarit và thước trượt đã làm các phép tính của khoa học trong 350 năm như thế nào.

::: note {for=teachers}
@sec:logl-product chứng minh quy tắc tích từ $b^x b^y = b^{x + y}$. @sec:logl-quotient-power chứng minh quy tắc thương và quy tắc lũy thừa theo cùng cách đó, và gom ba quy tắc lại. @sec:logl-change-base chứng minh công thức đổi cơ số và cho thấy mọi đồ thị lôgarit đều là ảnh của một đồ thị qua phép co giãn theo phương thẳng đứng. @sec:logl-pitfalls nói về các lỗi: $\log(a + b)$, $(\log a)^2$ và $\frac{\log a}{\log b}$. Hãy yêu cầu học sinh thử mỗi khẳng định với hai số trước khi tin nó. @sec:logl-tables là lịch sử và học sinh có thể tự đọc, nhưng thước trượt đáng để dành một tiết học: học sinh có thể tự làm một chiếc từ hai dải giấy kẻ ô.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. phát biểu và chứng minh quy tắc tích, quy tắc thương và quy tắc lũy thừa cho lôgarit;
2. khai triển một lôgarit như $\log_2 \frac{8x^3}{\sqrt{y}}$ thành một tổng, và gộp một tổng các lôgarit thành một lôgarit;
3. chuyển một lôgarit từ cơ số này sang cơ số khác, và tính $\log_b x$ bằng máy tính bỏ túi với mọi cơ số $b$;
4. chỉ ra lỗi trong một quy tắc sai như $\log(a + b) = \log a + \log b$, bằng một phản ví dụ;
5. giải thích một bảng lôgarit và một thước trượt nhân hai số bằng cách cộng như thế nào.

## Kiến thức cần có

Từ Chương 3 bạn cần các quy tắc tính lũy thừa với số mũ thực (@thm:rexp-laws). Từ Chương 7 bạn cần [[logarithm|lôgarit]]: với $b > 0$, $b \ne 1$ và $x > 0$, số $\log_b x$ là số mũ $y$ sao cho $b^y = x$. Vậy
$$ b^{\log_b x} = x \quad \text{với } x > 0, \qquad \log_b b^y = y \quad \text{với mọi số thực } y. $$
Bạn cũng cần [[common-logarithm|lôgarit thập phân]] $\log x = \log_{10} x$ và [[natural-log|lôgarit tự nhiên]] $\ln x = \log_e x$, cùng với điều sau: hai lôgarit bằng nhau thì hai số dưới dấu lôgarit bằng nhau, tức là nếu $\log_b x = \log_b y$ thì $x = y$.
