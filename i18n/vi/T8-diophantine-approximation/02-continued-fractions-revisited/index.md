---
title: "Trở lại với liên phân số"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/index.md
source_hash: "21059790"
translator: agent
reviewed_by: ""
---

Từ các thương riêng của một số, ta có thể đọc ra các phân số xấp xỉ số đó tốt đến mức nào không? Trong @fig:dcfr-tails, hai số có cùng các thương riêng từ một chỗ nào đó trở đi. Các thương riêng đầu tiên của chúng khác nhau, nhưng về lâu dài các phân số tốt nhất của chúng có cùng chất lượng.

::: figure fig:dcfr-tails {fig=t8-dcfr-tails width=0.8}
Các thương riêng của $\sqrt2$ và của $\frac{3+\sqrt2}{7}$. Sau một phép dịch ba chỗ, hai danh sách trùng nhau.
:::

T1 đã tìm ra các phân số tốt nhất. Chương này đo chúng, trước hết bằng một hằng số rồi bằng một số mũ, và tìm mọi thương riêng của $e$ bằng các tích phân nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng các ma trận nguyên để xác định hai số có cùng phần đuôi hay không;
- tính hằng số xấp xỉ của một số bậc hai từ chu kỳ của nó;
- tìm hai hằng số nhỏ nhất trong phổ Lagrange, và liệt kê các số Markov bằng một cây;
- chứng minh liên phân số của $e$ bằng các tích phân;
- tính số mũ vô tỉ của một số từ các thương riêng của nó;
- tìm các cung giữa các bội đầu tiên của một số trên một đường tròn.

## Kiến thức cần có

Bạn cần Chương 7 của T1, với các chữ cái của chương đó: $a_n$ cho các [[partial-quotient|thương riêng]], $p_n/q_n$ cho các [[cf-convergent|phân số hội tụ]] và $x_n$ cho các thương đầy đủ. Ta dùng sai số chính xác (@thm:cfr-error), các xấp xỉ tốt nhất (@thm:cfr-best-approximation) và tiêu chuẩn Legendre (@thm:cfr-legendre-criterion). Từ Chương 8 của T1, bạn cần phương trình Pell, và từ N3, bạn cần giới hạn dưới và giới hạn trên. Không cần Chương 1 của quyển này.
