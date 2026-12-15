---
title: Định lý cơ bản của giải tích
source: content/N1-calculus/11-fundamental-theorem-calculus/index.md
source_hash: "6b141414"
translator: agent
reviewed_by: ""
---

Chương 7 định nghĩa đạo hàm là giới hạn của tỉ sai phân, còn Chương 10 định nghĩa tích phân là một số nằm giữa các tổng dưới và các tổng trên. Hai định nghĩa này không có gì chung. Một định nghĩa nói về hệ số góc tại một điểm, định nghĩa kia nói về diện tích trên một khoảng. Định lý cơ bản của giải tích nói rằng hai phép toán này triệt tiêu lẫn nhau. Điều này giải thích quy tắc ở trường phổ thông: để tính tích phân của $x^2$ từ 0 đến 1, hãy tìm một hàm có đạo hàm là $x^2$, chẳng hạn $x^3/3$, rồi lấy độ thay đổi $\tfrac13 - 0$.

::: figure fig:ftc-area-function {fig=n1-area-function width=1}
(a) Diện tích $F(x)$ dưới đồ thị của $f(t) = 0.7 + 0.9t - 0.2t^2$ từ $a = 0.5$ đến $x = 2.2$, và dải nhạt mà $F$ có thêm khi $x$ dời đến $x + h$ với $h = 0.6$. (b) Hàm tích phân $F$, với $F(a) = 0$. Giá trị của nó tại $x$ và $x + h$ là $F(x) \approx 2.554$ và $F(x + h) \approx 3.570$.
:::

@fig:ftc-area-function cho thấy ý tưởng. Cho đầu mút trên $x$ của khoảng di chuyển. Khi đó diện tích $F(x)$ dưới đồ thị từ $a$ đến $x$ là một hàm của $x$. Khi $x$ dời đi một đoạn $h$, diện tích tăng thêm một dải mỏng có bề rộng $h$ và chiều cao xấp xỉ $f(x)$. Vậy tốc độ biến thiên của $F$ là $f$: $F' = f$. Ta làm cho điều này chính xác bằng ε và δ, và ta chứng minh cả hai dạng của định lý. Dạng thứ nhất nói rằng $F' = f$ tại mỗi điểm mà $f$ liên tục. Dạng thứ hai nói rằng $\int_a^b G' = G(b) - G(a)$ với mỗi hàm khả vi $G$ có đạo hàm khả tích. Từ dạng thứ hai ta có hai công cụ tính toán chính: tích phân từng phần và đổi biến. Chương kết thúc với hàm $\ell(x) = \int_1^x dt/t$. Với tích phân và các quy tắc của chương này, ta chứng minh rằng hàm này biến tích thành tổng, như một lôgarit. Chương 16 chứng tỏ rằng nó chính là lôgarit.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng hàm tích phân $x \mapsto \int_a^x f$ liên tục, và khả vi với đạo hàm $f(x)$ tại mỗi điểm mà $f$ liên tục;
- tính tích phân bằng nguyên hàm, và giải thích vì sao hai nguyên hàm trên một khoảng sai khác nhau một hằng số;
- lấy đạo hàm của tích phân có cận phụ thuộc vào $x$;
- tính tích phân từng phần và tích phân bằng đổi biến, và phát biểu các điều kiện để mỗi quy tắc đúng;
- chứng minh các quy tắc của lôgarit cho $\ell(x) = \int_1^x dt/t$, và chặn $\ell(2)$ bằng các tổng.

## Kiến thức cần có

Bạn cần đạo hàm ở Chương 7: định nghĩa (@def:derivative) với đạo hàm một phía tại các đầu mút của một khoảng (@def:differentiable-on), và sự kiện một hàm khả vi thì liên tục (@thm:differentiable-continuous). Bạn cũng cần quy tắc tổng, tích và thương (@thm:derivative-rules) và quy tắc dây chuyền (@thm:chain-rule). Từ Chương 8, bạn cần định lý giá trị trung bình (@thm:mean-value) và hệ quả của nó: một hàm có đạo hàm bằng 0 trên một khoảng là hàm hằng (@prop:zero-derivative-constant). Từ Chương 10, bạn cần tích phân (@def:riemann-integral), tính khả tích của hàm liên tục (@thm:continuous-integrable), các tính chất của tích phân (@thm:integral-properties) cùng quy ước về hướng (@eq:ri-additivity-any-order), và các chặn @eq:ri-integral-bounds.
