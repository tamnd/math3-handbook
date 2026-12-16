---
title: "Ghi chú"
source: content/S18-exponentials-and-logarithms/06-number-e/notes.md
source_hash: "280ff7a4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Số $e$ ra đời từ một câu hỏi về tiền. Năm 1683, Jacob Bernoulli ở Basel hỏi một khoản tiền tăng bao nhiêu trong một năm khi tiền lãi được cộng ở mỗi thời điểm. Ông nghiên cứu các số tiền $\left(1 + \frac1n\right)^n$ và chỉ ra rằng chúng luôn nằm giữa 2 và 3. Năm 1690, ông công bố câu hỏi trên tạp chí Acta Eruditorum [@maor1994]. Chứng minh của ông dùng các dấu ngoặc khai triển như trong @prop:enum-expand. Bất đẳng thức của @prop:dbl-bernoulli, mang tên ông, cũng xuất hiện trong công trình của ông về chuỗi, được in cùng cuốn sách Ars conjectandi của ông năm 1713 [@bernoulli1713].

Leonhard Euler đặt chữ cái cho số này. Ông viết $e$ trong một lá thư gửi Christian Goldbach năm 1731, và cuốn Mechanica của ông năm 1736 dùng nó trên bản in. Không ai biết vì sao ông chọn chữ cái này. Năm 1737, Euler chứng minh rằng $e$ không phải là một phân số, bằng một phương pháp dùng liên phân số. Trong cuốn Introductio năm 1748, ông đưa ra chuỗi của @thm:enum-series và nhiều chữ số thập phân của $e$ [@euler1748, Chapter 7]. Ông cũng viết $e^x = \left(1 + \frac{x}{n}\right)^n$ với một $n$ “lớn vô hạn”. @exr:enum-not-fraction cho một chứng minh ngắn hơn bằng chuỗi. Năm 1873, Charles Hermite chứng minh nhiều hơn: $e$ không là nghiệm của bất kỳ đa thức nào với hệ số nguyên (@fig:enum-history).

::: figure fig:enum-history {fig=s18-enum-history width=0.95}
Lịch sử ban đầu của $e$. Các bảng lôgarit của Napier (1614) ẩn chứa số này, và câu hỏi của Bernoulli (1683) tìm thấy nó giữa 2 và 3. Euler đặt tên cho nó (1731), chứng minh rằng nó không phải là một phân số (1737) và đưa ra chuỗi của nó (1748). Hermite chứng minh rằng nó không là nghiệm của một đa thức (1873).
:::

Các lôgarit của John Napier, in năm 1614, có trước số này. Các bảng của ông rất gần với lôgarit cơ số $\frac1e$, nhưng Napier không biết điều đó. Maor kể toàn bộ câu chuyện, từ Napier và Bernoulli tới Euler [@maor1994].

## Kiến thức này dẫn tới đâu

Chương 7 định nghĩa lôgarit, và lôgarit cơ số $e$ là lôgarit tự nhiên $\ln$. Với nó, $b^x = e^{x \ln b}$, nên mọi hàm số mũ đều là hàm mũ tự nhiên với thang của $x$ được thay đổi. Các hệ số góc $0.693$ và $1.099$ của @sec:enum-natural-exp là $\ln 2$ và $\ln 3$. Chương 10 dùng $e^{rt}$ cho sự tăng trưởng và suy giảm trong tự nhiên, và @exr:enum-doubling-time là quy tắc 70 của chương đó.

Chương này xử lý giới hạn của $a_n$ và $s_j$ bằng các khoảng lồng nhau. N1 Giải tích định nghĩa đầy đủ giới hạn và đạo hàm. Nó chứng minh rằng $a_n$ và $s_j$ có cùng giới hạn, rằng $e^x$ là đạo hàm của chính nó, và rằng $e^x \ge 1 + x$ với mọi số thực $x$. Chuỗi của @thm:enum-series là ví dụ đầu tiên về một chuỗi Taylor. Các dấu ngoặc khai triển của @prop:enum-expand là một trường hợp của định lý nhị thức trong S21, và S20 Dãy số và chuỗi nghiên cứu các tổng như $s_j$. Simmons [@simmons1981] và Axler [@axler2012] trình bày $e$ và ghép lãi liên tục cho một giáo trình tiền giải tích.
