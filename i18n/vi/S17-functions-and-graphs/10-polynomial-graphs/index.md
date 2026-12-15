---
title: "Đồ thị của đa thức: hai đầu, nghiệm và dấu"
source: content/S17-functions-and-graphs/10-polynomial-graphs/index.md
source_hash: "5adb36df"
translator: agent
reviewed_by: ""
---

Một tấm bìa 30 cm nhân 20 cm trở thành một cái hộp không nắp. Ta cắt ở mỗi góc một hình vuông cạnh $x$ cm rồi gấp bốn mép lên. Đáy hộp có kích thước $30 - 2x$ nhân $20 - 2x$, và chiều cao là $x$. Vậy thể tích tính bằng xentimét khối là
$$ V(x) = x(30 - 2x)(20 - 2x) = 4x^3 - 100x^2 + 600x. $$
Vết cắt phải thỏa mãn $0 < x < 10$, vì cạnh ngắn hơn dài 20 cm. @fig:pgr-opening cho thấy tấm bìa và đồ thị của $V$. Với vết cắt nhỏ, hộp rất dẹt, còn với vết cắt gần 10, đáy hộp rất hẹp. Ở đâu đó giữa hai trường hợp này, thể tích lớn nhất.

::: figure fig:pgr-opening {fig=s17-pgr-opening width=1}
(a) Tấm bìa với bốn hình vuông cạnh $x$ ở các góc và các đường gấp. (b) Đồ thị của $V(x) = x(30 - 2x)(20 - 2x)$ với $0 \le x \le 10$. Nó bắt đầu từ 0, đi lên tới một đỉnh khoảng 1056 gần $x = 3.9$, rồi đi xuống về 0 tại $x = 10$.
:::

Hàm số $V$ là một đa thức bậc 3. Trong chương này ta học cách vẽ đồ thị của mọi đa thức mà ta phân tích được thành nhân tử, không cần một bảng nhiều giá trị. Bốn sự kiện là đủ cho một hình vẽ tốt. Hạng tử cao nhất quyết định hai đầu của đồ thị. Các nghiệm là các điểm trên trục $x$. Bội của một nghiệm quyết định đồ thị cắt trục hay chỉ tiếp xúc với trục. Giữa hai nghiệm liền nhau, dấu không đổi. Ở cuối chương ta đi theo chiều ngược lại: từ một đồ thị tới công thức của nó.

::: note {for=teachers}
Mục 1 chứng minh rằng hạng tử cao nhất quyết định hai đầu, với một cận cụ thể mà vượt quá nó các hạng tử còn lại là nhỏ. Mục 2 định nghĩa bội của một nghiệm, chứng minh rằng bội được xác định duy nhất và tổng các bội không vượt quá bậc. Mục này cũng chứng minh rằng một đa thức giữ nguyên dấu gần một số mà tại đó nó khác 0. Mục 3 chứng minh rằng một tích của các nhân tử bậc nhất và các tam thức bậc hai vô nghiệm giữ nguyên dấu giữa hai nghiệm liền nhau, và phát biểu định lý giá trị trung gian của N1. Mục 4 gộp các sự kiện lại thành một phương pháp vẽ phác, và dùng các nghiệm kép của $p(x) - c$ để tìm chính xác một số đỉnh và đáy. Mục 5 đọc công thức từ một đồ thị và quay lại với cái hộp. Từ “điểm đổi chiều” chỉ được dùng cho hình vẽ; lý thuyết chính xác về nó cần đạo hàm của N1.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm dáng điệu ở hai đầu của một đa thức từ hạng tử cao nhất của nó, kể cả khi đa thức ở dạng tích;
2. tìm bội của một nghiệm, và cho biết tại đó đồ thị cắt hay tiếp xúc với trục $x$;
3. lập bảng xét dấu của một đa thức đã phân tích thành nhân tử;
4. vẽ phác đồ thị của một đa thức từ các nhân tử, giao điểm với trục $y$ và hai đầu của nó;
5. tìm công thức của một đa thức từ đồ thị của nó, và dùng đồ thị trong những bài toán như bài toán cái hộp.

## Kiến thức cần có

Từ S15 bạn cần đa thức, bậc và hệ số cao nhất của nó (@def:poly-polynomial, @def:poly-degree), biệt thức (@def:qf-discriminant) và phương pháp hoàn thành bình phương (@prop:cs-general-form). Từ Chương 3 bạn cần các đa thức chẵn và lẻ (@prop:eo-polynomial). Từ Chương 7 đến Chương 9 bạn cần phép chia cho $x - a$ (@thm:pdiv-synthetic), định lý về nghiệm và nhân tử (@thm:rft-factor), cận trên của số nghiệm (@thm:rft-at-most-n) và định lý về nghiệm hữu tỉ (@thm:rrt-rational-root).
