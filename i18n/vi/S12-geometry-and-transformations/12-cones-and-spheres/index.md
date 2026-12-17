---
title: Hình nón và hình cầu
source: content/S12-geometry-and-transformations/12-cones-and-spheres/index.md
source_hash: "b994ada9"
translator: agent
reviewed_by: ""
---

Ở một hội chợ, Minh bán nước hoa quả trong hai loại cốc giấy. Một loại là cốc tròn có đáy phẳng. Loại kia là một hình nón dựng ngược mũi trong một cái giá đỡ. Cả hai cốc đều rộng 6 cm ở miệng và cao 9 cm, như trong @fig:cone-opening.

::: figure fig:cone-opening {fig=s12-cone-opening width=0.6}
Hai cốc giấy có cùng chiều rộng 6 cm và cùng chiều cao 9 cm. Cốc hình nón dựng ngược mũi. Cốc tròn có đáy phẳng.
:::

Minh rót nước của một cốc tròn sang các cốc hình nón. Bạn ấy rót đầy được bao nhiêu cốc hình nón? Nhìn từ bên cạnh, cốc hình nón trông lớn bằng cốc tròn, nên có người đoán là “một”. Người khác đoán là “hai”, vì cốc hình nón hẹp ở phía dưới. Trong chương này, bạn sẽ tìm ra câu trả lời chính xác, và thấy vì sao nó là một số tự nhiên.

Ở Chương 11, bạn đã tìm thể tích của hình lăng trụ và của hình trụ: diện tích đáy nhân chiều cao. Hình chóp và hình nón cũng có đáy, nhưng chúng hẹp dần lên đến một điểm. Hình cầu thì hoàn toàn không có đáy. Trong chương này, bạn tìm thể tích của ba vật thể này bằng nguyên lý Cavalieri. Sau đó bạn tìm diện tích mặt cong của hình nón và của hình cầu. Trên đường đi, bạn gặp hai phát hiện cổ của Archimedes, người tự hào về một trong hai phát hiện đến mức muốn khắc nó lên mộ của mình.

::: note {for=teachers}
Chương này mở rộng Chương 11 từ hình lăng trụ và hình trụ sang hình chóp, hình nón và hình cầu. Quy tắc $V = \frac{1}{3}Bh$ cho hình chóp được làm cho dễ tin bằng cát và bằng ba hình chóp ghép thành một hình lập phương. Sau đó nó được chứng minh như ở Euclid: một hình lăng trụ tam giác được cắt thành ba hình chóp có thể tích bằng nhau, và nguyên lý Cavalieri mang kết quả đến mọi hình chóp và đến hình nón. Sự thật rằng một vết cắt song song với đáy là một bản sao thu nhỏ của đáy được giải thích bằng hệ số phóng của S9; một chứng minh đầy đủ dùng các hình đồng dạng của Chương 6. Thể tích hình cầu đi theo ý tưởng của Archimedes: một nửa hình cầu và một hình trụ bị khoét đi một hình nón có các vết cắt với diện tích bằng nhau. Bước này dùng định lý Pythagore của Chương 9 (@thm:pyth-theorem). Diện tích $4\pi r^2$ của mặt cầu được tìm từ thể tích bằng các hình chóp mỏng, đây là một lập luận dễ tin, không phải một chứng minh. Hãy để ý ba lỗi thường gặp. Học sinh quên thừa số $\frac{1}{3}$, lẫn lộn chiều cao của hình nón với đường sinh của nó, và bình phương bán kính của hình cầu ở chỗ phải lập phương. Jacobs [@jacobs2003] và sách giáo khoa lớp 7 của Nhật Bản [@kodaira1992] trình bày cùng các vật thể này.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- gọi tên đáy, đỉnh và chiều cao của một hình chóp và của một hình nón;
- giải thích vì sao một hình chóp có thể tích $V = \frac{1}{3}Bh$, và dùng quy tắc này;
- tìm thể tích $V = \frac{1}{3}\pi r^2 h$ của một hình nón, và một chiều cao hay một bán kính còn thiếu;
- tìm đường sinh của một hình nón, vẽ hình khai triển của nó, và tìm diện tích toàn phần của nó;
- giải thích Archimedes đã tìm ra thể tích $V = \frac{4}{3}\pi r^3$ của hình cầu như thế nào, và tìm thể tích của hình cầu và nửa hình cầu;
- tìm diện tích $4\pi r^2$ của mặt cầu, và tìm bán kính của một hình cầu từ thể tích của nó bằng căn bậc ba.

## Những gì bạn cần

Từ Chương 11, bạn cần các [[cross-section|mặt cắt]] của một vật thể, [[volume-of-prism|thể tích hình lăng trụ]], [[cavalieri-principle|nguyên lý Cavalieri]] và [[volume-of-cylinder|thể tích hình trụ]] $\pi r^2 h$. Từ S1 và S7, bạn cần các vật thể [[pyramid|hình chóp]], [[cone|hình nón]] và [[sphere|hình cầu]], [[net|hình khai triển]] của một vật thể và [[surface-area-of-solid|diện tích toàn phần]] của nó. Từ S7, Chương 8 và 9, bạn cần [[circumference|chu vi]] $2\pi r$, diện tích $\pi r^2$ của một hình tròn, và diện tích của một [[sector|hình quạt]]. Từ S9, bạn cần [[scale-factor|hệ số phóng]]: một bản sao với hệ số phóng $k$ có diện tích gấp $k \times k$ lần. Từ Chương 7, bạn cần [[square-root|căn bậc hai]] và [[cube-root|căn bậc ba]]. Bạn cũng cần định lý Pythagore, $a^2 + b^2 = c^2$ cho một tam giác vuông có hai cạnh góc vuông $a$ và $b$ và cạnh dài $c$. Chương 9 chứng minh nó (@thm:pyth-theorem).
