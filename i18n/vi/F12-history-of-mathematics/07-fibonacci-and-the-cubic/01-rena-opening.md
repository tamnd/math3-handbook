---
title: Một nghiệm che giấu một số nguyên
source: content/F12-history-of-mathematics/07-fibonacci-and-the-cubic/01-rena-opening.md
source_hash: "af85c560"
translator: agent
reviewed_by: ""
---

Chương XI trong Ars Magna của Cardano bàn về lập phương và các vật bằng một số, theo cách nói hiện đại là $x^3 + px = q$ với $p, q > 0$. Quy tắc của chương này đi kèm một ví dụ. Ở tờ 30r của ấn bản năm 1545, chúng tôi đọc được “Exemplum. cubus & 6 positiones, aequantur 20” [@cardano1545, fol. 30r]. Nghĩa là, một lập phương và sáu ẩn bằng 20. Viết bằng các chữ cái của chúng ta, đó là
$$ x^3 + 6x = 20 . $$ {#eq:rena-six-twenty}
Một *positio* hay *res*, tức là một vật, là ẩn $x$. Đáp số đứng ở cuối ví dụ, viết bằng các ký hiệu của Cardano: “R v: cub: R 108 p: 10 m: R v: cubica R 108 m: 10” [@cardano1545, fol. 30r]. Ở đây R là một căn, “R v: cub:” là căn bậc ba của toàn bộ phần đứng sau, p: là cộng và m: là trừ. Vậy bản in cho
$$ x = \sqrt[3]{\sqrt{108} + 10} - \sqrt[3]{\sqrt{108} - 10} . $$ {#eq:rena-six-twenty-root}

## Các con số

Hãy lấy một máy tính. Căn bậc hai của 108 là $10.3923048454$, nên hai căn bậc ba được lấy từ $20.3923048454$ và từ $0.3923048454$. Chúng là $\sqrt[3]{20.3923048454} = 2.7320508076$ và $\sqrt[3]{0.3923048454} = 0.7320508076$. Hiệu của chúng là $2.0000000000$ tới mười chữ số thập phân. Và $2$ là một nghiệm: $8 + 12 = 20$.

Vậy một quy tắc cho phương trình bậc ba cho ra một số nguyên dưới một dạng che giấu nó. Phần mở đầu của cuốn sách này đã hứa một lời giải thích. Đây là lời giải thích đó, trong một dòng. Số $1 + \sqrt 3$ có lập phương
$$ (1 + \sqrt 3)^3 = 1 + 3\sqrt 3 + 9 + 3\sqrt 3 = 10 + 6\sqrt 3 = 10 + \sqrt{108}, $$
và theo cùng cách đó $(\sqrt 3 - 1)^3 = 6\sqrt 3 - 10 = \sqrt{108} - 10$. Vậy hai căn bậc ba là $\sqrt 3 + 1$ và $\sqrt 3 - 1$, và hiệu của chúng đúng bằng 2.

Quy tắc không thể biết điều này. Nó làm việc với hai số $\sqrt{108} \pm 10$, và nó không bao giờ hỏi căn bậc ba của chúng có đơn giản hay không. Một phương trình bậc ba có nghiệm nguyên vẫn có thể cần căn bậc ba của các số vô tỉ trong quy tắc. Phép chia cho thấy 2 là nghiệm thực duy nhất của @eq:rena-six-twenty: $x^3 + 6x - 20 = (x - 2)(x^2 + 2x + 10)$, và $x^2 + 2x + 10 = (x + 1)^2 + 9$ không bao giờ bằng 0 với $x$ thực.

## Các câu hỏi của chương

Vì sao quy tắc có dạng này, và ai đã tìm ra nó? Một quy tắc loại này là một dãy bước với căn bậc hai và căn bậc ba. Quy tắc cho phương trình bậc hai ở Chương 6 là một dãy bước với một căn bậc hai. Rất lâu trước Cardano, Fibonacci đã đem một phương trình bậc ba ra thử với các đường vô tỉ của Euclid (@sec:rena-fibonacci). Del Ferro, Tartaglia và Cardano đã tìm ra quy tắc và tranh cãi về nó (@sec:rena-priority). Chứng minh của quy tắc là phép cắt một hình lập phương (@sec:rena-cardano). Khi phương trình bậc ba có ba nghiệm thực, quy tắc lấy căn bậc hai của một số âm (@sec:rena-imaginary), và Bombelli đã làm cho những số như vậy dùng được (@sec:rena-bombelli). Ferrari biến phương trình bậc bốn thành một phương trình bậc ba (@sec:rena-ferrari). Viète viết các đại lượng bằng chữ cái, và phương pháp góc mang tên ông tìm ra ba nghiệm thực (@sec:rena-viete). Mục cuối so sánh các ký hiệu của những cuốn sách này (@sec:rena-notation).

::: check chk:rena-opening

1. Tính $(\sqrt 3 - 1)^3$ bằng tay và kiểm tra rằng nó bằng $\sqrt{108} - 10$.
2. Chia $x^3 + 6x - 20$ cho $x - 2$, và chỉ ra rằng thương không có nghiệm thực.
3. Viết “R v: cub: R 108 p: 10” bằng các ký hiệu của chúng ta.
:::
