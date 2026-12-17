---
title: "Một dãy số đi về đâu? Giới hạn của dãy số"
source: content/S24-precalculus/08-sequence-limits/index.md
source_hash: "6963a7bc"
translator: agent
reviewed_by: ""
---

Đặt máy tính ở chế độ radian, gõ 1, rồi bấm nút cÃ´sin hết lần này đến lần khác. Màn hình hiện 0.5403, rồi 0.8576, 0.6543, 0.7935, 0.7014, 0.7640, 0.7221, 0.7504, và cứ thế. Các số nhảy lên nhảy xuống, nhưng các bước nhảy ngắn dần. Sau khoảng năm mươi lần bấm, màn hình hiện 0.739085133 và đứng yên ở đó. Điều này có xảy ra với mọi số xuất phát không? Có một con số ở cuối không, và làm sao ta biết được nó, khi ta không bao giờ bấm nút được vô hạn lần?

::: figure fig:sql-opening {fig=s24-sql-opening width=0.9}
Các số $x_0 = 1$ và $x_{n+1} = \cos x_n$ với $n = 0, 1, \dots, 24$. Chúng nhảy qua lại đường nét đứt tại $0.739\ldots$, số duy nhất có $\cos x = x$, và tiến sát vào nó.
:::

@fig:sql-opening biểu diễn 25 số đầu tiên bằng các chấm. Những nút khác chơi cùng trò chơi này với một kết cục khác. Bấm nút căn bậc hai bắt đầu từ 100 cho 10, 3.162, 1.778, 1.334, và các số tiến sát về 1. Bấm nút bình phương bắt đầu từ 1.1 cho 1.21, 1.4641, 2.1436, 4.5950, 21.114, và chẳng bao lâu màn hình bị tràn số. Trong S20 ta đã gặp dãy số, và đã thấy các tổng riêng của một số chuỗi ổn định gần một số. Chương này đặt ra câu hỏi tổng quát: một dãy số đi về đâu khi các số hạng của nó kéo dài mãi mãi? Ta cho câu trả lời một ý nghĩa chính xác, đó là giới hạn, và ta học các quy tắc tính giới hạn mà không cần bảng số. Với chúng, ta trả lời câu hỏi về chiếc máy tính, và ta thấy vì sao số $e$ của S18 và số $\pi$ là các giới hạn.

::: note {for=teachers}
@sec:sql-tables xem dãy số như các chấm, xét các công thức truy hồi cùng hình mạng nhện của chúng, và phương pháp Heron tính căn bậc hai. @sec:sql-tends định nghĩa giới hạn bằng một dung sai $\varepsilon$ và một chỉ số $N$, như với tổng của một chuỗi trong S20, và chứng minh rằng giới hạn là duy nhất và một dãy hội tụ thì bị chặn. @sec:sql-rules chứng minh các quy tắc cho tổng, tích và thương, và định lý kẹp. @sec:sql-growth định nghĩa cụm từ “dần tới vô cực”, xếp hạng các dãy $\log_2 n$, $n^k$, $b^n$, $n!$ và $n^n$ theo tốc độ, và chứng minh rằng một dãy tăng có cận trên thì có giới hạn. Chứng minh này thừa nhận tính đầy đủ của tập số thực, như S18 đã làm. @sec:sql-e xem $e$ và $\pi$ như các giới hạn và chứng minh rằng $e$ là số vô tỉ. Những sai lầm thường gặp là nghĩ rằng “tiến gần hơn” nghĩa là “có giới hạn”, áp dụng các quy tắc khi giới hạn không tồn tại, và tin vào một bảng các số hạng đầu. Hãy dành thời gian cho định nghĩa: học sinh nên chơi trò chơi $\varepsilon$ và $N$ với các con số trước khi gặp nó bằng chữ. Máy tính bỏ túi hoặc bảng tính hữu ích suốt chương.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. đọc một dãy số từ một công thức, một công thức truy hồi hoặc một hình vẽ các chấm, và vẽ hình mạng nhện của một công thức truy hồi;
2. phát biểu định nghĩa giới hạn của dãy số, và với một dung sai cho trước, tìm một chỉ số mà từ đó mọi số hạng đều nằm trong dung sai ấy;
3. tính giới hạn của tổng, tích, thương và các biểu thức hữu tỉ theo $n$ bằng các quy tắc, và dùng định lý kẹp khi một dãy nằm giữa hai dãy khác;
4. quyết định một dãy có dần tới vô cực hay không, và so sánh tốc độ của $\log_2 n$, $n^k$, $b^n$, $n!$ và $n^n$;
5. dùng định lý về dãy tăng bị chặn, và giải thích vì sao $\left(1 + \frac1n\right)^n$ dần tới $e$, vì sao $n\sin\frac{\pi}{n}$ dần tới $\pi$, và vì sao $e$ là số vô tỉ.

## Kiến thức cần có

Từ S12, bạn cần [[square-root|căn bậc hai]]. Từ S18, bạn cần [[compound-interest|lãi kép]], [[number-e|số $e$]] với hai hàng $\left(1 + \frac1n\right)^n$ và $\left(1 + \frac1n\right)^{n+1}$ và chuỗi của nó @thm:enum-series, [[logarithm|lôgarit]], bất đẳng thức Bernoulli @prop:dbl-bernoulli và tính đầy đủ của tập số thực @rem:rexp-complete. Từ S19, bạn cần [[radian|radian]]. Từ S20, bạn cần [[number-sequence|dãy số]], [[recursive-rule|công thức truy hồi]], [[mathematical-induction|quy nạp]], [[geometric-sequence|cấp số nhân]] với @thm:gsq-size, và [[sum-of-infinite-series|tổng của một chuỗi]] từ @def:inf-sum. Từ cuốn sách này, bạn cần các bất phương trình chứa giá trị tuyệt đối của @sec:ieq-absolute, bất đẳng thức tam giác @thm:ieq-triangle, và định lý kẹp cho $\frac{\sin x}{x}$ trong @thm:nfo-sinc.
