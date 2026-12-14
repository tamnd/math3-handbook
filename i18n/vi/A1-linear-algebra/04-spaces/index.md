---
title: Không gian vectơ và không gian con
source: content/A1-linear-algebra/04-spaces/index.md
source_hash: "511e2506"
translator: agent
reviewed_by: ""
---

Các mũi tên trong mặt phẳng cộng với nhau theo quy tắc nối đuôi. Hai hàm số cộng với nhau theo từng điểm: giá trị của $f + g$ tại $x$ là $f(x) + g(x)$. Hai dãy số vô hạn cộng với nhau theo từng số hạng. Đó là ba loại đối tượng khác nhau, nhưng @fig:spaces-opening cho thấy phép cộng trông giống nhau trong cả ba hình, và phép nhân với một số cũng vậy. Trong Chương 1 ta đã chứng minh tám quy tắc cho các vectơ của $\mathbb{R}^n$. Các hàm số và các dãy số cũng tuân theo đúng tám quy tắc đó, với cùng những chứng minh.

::: figure fig:spaces-opening {fig=a1-spaces-opening width=0.95}
Ba loại vectơ. (a) Hai mũi tên $\mathbf{u}$, $\mathbf{v}$ và tổng của chúng. (b) Các hàm số $f(x) = x$, $g(x) = 1 - x^2$ và tổng $f + g$ của chúng, cộng tại từng điểm $x$. (c) Các dãy $a_k = k/2$ và $b_k = (-1)^k$ với $k = 0, \dots, 5$ và tổng của chúng, cộng theo từng số hạng.
:::

Chương này lấy tám quy tắc đó làm định nghĩa. Không gian vectơ là một tập hợp bất kỳ có phép cộng và phép nhân với số tuân theo tám quy tắc ấy. Khi đó mọi điều ta chứng minh từ các quy tắc đều đúng ngay cho mũi tên, cho danh sách số, cho ma trận, cho đa thức, cho hàm số và cho dãy số. Không gian con là một phần của không gian vectơ mà tự nó cũng là một không gian vectơ. Hai không gian con của một ma trận, không gian cột và không gian null, đặt tên cho các câu hỏi của Chương 2. Hệ $A\mathbf{x} = \mathbf{b}$ có nghiệm khi $\mathbf{b}$ thuộc không gian cột, còn không gian null cho biết hệ có bao nhiêu nghiệm. Mục cuối cho phép các số được lấy từ những hệ thống số khác, và xây dựng một mã sửa lỗi chỉ với hai số 0 và 1.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu tám quy tắc của không gian vectơ, và từ đó chứng minh $0\mathbf{v} = \mathbf{0}$ và $(-1)\mathbf{v} = -\mathbf{v}$;
- nêu ví dụ về không gian vectơ gồm các danh sách số, ma trận, đa thức, hàm số và dãy số;
- dùng phép thử không gian con để quyết định một tập con có là không gian con hay không, hoặc chỉ ra bằng một ví dụ rằng nó không phải;
- mô tả bao tuyến tính của một danh sách vectơ như không gian con nhỏ nhất chứa chúng;
- tìm không gian null và không gian cột của một ma trận, và kiểm tra một vectơ có thuộc không gian cột hay không;
- lập tổng và giao của hai không gian con, và quyết định một tổng có là tổng trực tiếp hay không;
- tính toán trong trường có hai phần tử, và mã hóa, kiểm tra, sửa các từ của mã Hamming.

## Kiến thức cần có

Bạn cần [[vector|vectơ]], [[linear-combination|tổ hợp tuyến tính]] và [[span|bao tuyến tính]] của Chương 1 cùng tám quy tắc của phép toán vectơ (@prop:vector-arithmetic). Từ Chương 2 bạn cần [[homogeneous-system|hệ thuần nhất]], [[reduced-echelon-form|dạng bậc thang rút gọn]] và [[special-solution|nghiệm đặc biệt]], và từ Chương 3 cần [[matrix|ma trận]] cùng [[transpose|ma trận chuyển vị]]. Từ tập sách đi kèm về chứng minh, chương này dùng [[set>|tập hợp]], [[function>|hàm số]], và các chứng minh rằng một đối tượng là duy nhất.
