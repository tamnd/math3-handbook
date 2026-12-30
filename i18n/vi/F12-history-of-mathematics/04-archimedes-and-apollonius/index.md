---
title: Archimedes và Apollonius
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/index.md
source_hash: "7247dc32"
translator: agent
reviewed_by: ""
---

Chương 3 kết thúc với một phương pháp chứng minh hai diện tích bằng nhau nhưng không cho một giá trị nào. Archimedes, người mất tại Syracuse năm 212 trước Công nguyên, đã dùng cùng phương pháp đó để tìm các giá trị. Ông chặn tỉ số của chu vi một hình tròn với đường kính của nó, và ông tìm ra diện tích của một mảnh parabol. Một lời tựa của ông kể ông đã đoán ra những kết quả như thế lần đầu như thế nào, và nói rằng một phỏng đoán không phải là một chứng minh. Apollonius sinh tại Perga dưới triều Ptolemy Euergetes, triều đại kéo dài từ năm 247 tới năm 222 trước Công nguyên [@heath1896, p. lxviii]. Ông đã viết lý thuyết về các thiết diện của hình nón. @fig:arch-parabola-segment cho thấy hình vẽ của parabol, và chương này bắt đầu với hình vẽ đó.

::: figure fig:arch-parabola-segment {fig=f12-arch-parabola-segment width=0.5}
Mảnh parabol của $y = x^2$ bị dây cung $Qq$ trên đường thẳng $y = 1$ cắt ra. Tam giác tô màu $QPq$ có diện tích 1. Hai tam giác trong các phần còn lại có tổng diện tích bằng một phần tư diện tích đó. Theo Quadrature of the Parabola, các Mệnh đề 23 và 24 [@heath1897, pp. 249-252].
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chứng minh rằng diện tích một hình tròn bằng tam giác có hai cạnh góc vuông là bán kính và chu vi, và suy ra $3\tfrac{10}{71} < \pi < 3\tfrac17$ từ các đa giác 96 cạnh;
2. chứng minh rằng một mảnh parabol bằng bốn phần ba tam giác của nó, bằng phương pháp vét cạn và bằng đòn bẩy của Method;
3. chia ba một góc bằng đường xoắn ốc và bằng một phép dựng neusis, và nói vì sao không cách nào trong hai cách đó là một phép dựng bằng thước kẻ và compa;
4. suy ra ba tính chất đặc trưng của Apollonius từ một hình nón, và so sánh chúng với các phương trình của các đường cônic;
5. nói những tác phẩm nào còn lại bằng tiếng Hy Lạp, bằng tiếng Ả Rập hay bằng tiếng Latinh, và điều này có ý nghĩa gì cho một khẳng định về những điều Archimedes đã biết.

## Kiến thức cần có

Từ Chương 3 bạn cần [[method-of-exhaustion|phương pháp vét cạn]] (@lem:eucl-x1, @thm:eucl-xii2) và [[application-of-areas|phép áp diện tích]] (@sec:eucl-geometric-algebra). Từ G2 bạn cần [[archimedes-axiom|tiên đề Archimedes]] (@def:hax-archimedes), và từ N1 bạn cần [[geometric-series|chuỗi hình học]] (@prop:ser-geometric) và định lý cơ bản của giải tích (@thm:ftc-second). Các cuốn sách phổ thông cho [[pi-ratio|số pi]], [[parabola|parabol]], thể tích hình cầu (@thm:cone-sphere-volume) và các [[conic-section|đường cônic]] (@def:con-conic). @sec:arch-spiral dẫn A5 về phép chia ba một góc (@thm:rcc-trisection).
