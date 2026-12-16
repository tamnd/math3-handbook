---
title: "Góc đặc biệt và giá trị chính xác"
source: content/S19-trigonometry/02-special-angles/index.md
source_hash: "47ce6230"
translator: agent
reviewed_by: ""
---

Mỗi bộ dụng cụ vẽ có hai cái ê ke (@fig:spa-opening). Một cái có các góc $45^\circ$, $45^\circ$ và $90^\circ$. Cái kia có các góc $30^\circ$, $60^\circ$ và $90^\circ$. Với hai tam giác này, bạn có thể vẽ những góc thường gặp nhất mà không cần thước đo góc. Chúng cũng là hai tam giác đặc biệt của S16, và các cạnh của chúng được biết chính xác.

::: figure fig:spa-opening {fig=s19-spa-opening width=0.8}
Hai cái ê ke của một bộ dụng cụ vẽ. Một cái là nửa hình vuông, có hai góc $45^\circ$. Cái kia là nửa tam giác đều, có các góc $30^\circ$ và $60^\circ$.
:::

Máy tính cầm tay cho $\sin 60^\circ \approx 0.8660$. Đây là một số thập phân với bốn chữ số, và các chữ số sau chúng bị mất. Trong chương này, ta tìm được $\sin 60^\circ = \frac{\sqrt3}{2}$, là số chính xác. Giá trị chính xác cho phép ta tính toán mà không có sai số làm tròn, kiểm tra công thức, và thấy những quy luật mà số thập phân che khuất. Ta tìm chúng trước hết cho $30^\circ$, $45^\circ$ và $60^\circ$, sau đó cho $15^\circ$ và $22.5^\circ$, và cuối cùng cho $18^\circ$, $36^\circ$, $54^\circ$ và $72^\circ$ nhờ ngũ giác đều.

::: note {for=teachers}
Mục 1 đọc các tỉ số của $30^\circ$, $45^\circ$ và $60^\circ$ từ hai tam giác đặc biệt của S16, và đưa ra bảng mà học sinh học thuộc. Mục 2 tính toán với các giá trị này: trục căn thức ở mẫu, giải tam giác một cách chính xác, và tìm một góc từ một tỉ số chính xác. Mục 3 chia đôi các góc $30^\circ$ và $45^\circ$ bằng một tam giác cân, cho ta $\tan 15^\circ = 2 - \sqrt3$ và $\tan 22.5^\circ = \sqrt2 - 1$. Mục 4 dùng tam giác cân có góc ở đỉnh $36^\circ$ và công thức nghiệm của phương trình bậc hai để tìm $\cos 36^\circ = \frac{1 + \sqrt5}{4}$. Mục 3 và Mục 4 chỉ dùng tam giác đồng dạng và định lý Pythagore. Chương 10 lại tìm được các giá trị này từ công thức góc chia đôi. Học sinh có ít thời gian hơn có thể học Mục 1 và Mục 2 rồi chuyển sang Chương 3.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. tìm sin, côsin và tang của $30^\circ$, $45^\circ$ và $60^\circ$ từ hai tam giác đặc biệt, và nhớ lại chúng theo một quy luật;
2. tính toán với giá trị chính xác, trục căn thức ở mẫu, và giải một tam giác vuông không cần máy tính cầm tay khi các góc của nó là góc đặc biệt;
3. tìm một góc nhọn từ giá trị chính xác của một tỉ số của nó;
4. tìm các tỉ số chính xác của $15^\circ$, $75^\circ$ và $22.5^\circ$ bằng một tam giác cân;
5. tìm các tỉ số chính xác của $18^\circ$, $36^\circ$, $54^\circ$ và $72^\circ$ bằng tam giác vàng, và liên hệ chúng với ngũ giác đều.

## Trước khi bắt đầu

Từ Chương 1, bạn cần định nghĩa của ba tỉ số (@def:rtt-trig), các tính chất cơ bản của chúng (@prop:rtt-basic), quy tắc cho góc phụ nhau (@prop:rtt-complement) và @cor:rtt-one-angle. Từ S16, bạn cần hai tam giác đặc biệt (@prop:pyt-special), các góc ở đáy của tam giác cân (@thm:cgr-base-angles và @thm:iso-converse) và trường hợp g.g (@thm:smr-aa). Từ S15, bạn cần căn bậc hai, [[rationalize-denominator|trục căn thức ở mẫu]] (@def:surd-rationalize) và công thức nghiệm của phương trình bậc hai (@thm:qf-formula).
