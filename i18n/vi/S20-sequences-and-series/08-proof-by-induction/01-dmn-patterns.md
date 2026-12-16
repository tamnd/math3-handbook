---
title: "Những quy luật sai"
source: content/S20-sequences-and-series/08-proof-by-induction/01-dmn-patterns.md
source_hash: "c08119c5"
translator: agent
reviewed_by: ""
---

Một quy luật đúng trong nhiều trường hợp gợi ra một phỏng đoán: nó đúng trong mọi trường hợp. Chương 1 đã cho thấy rằng các số hạng đầu của một dãy số không bao giờ xác định được quy tắc (@pit:npt-few-terms). Sau đây là hai quy luật nổi tiếng đúng trong một thời gian dài rồi sai.

## Bốn mươi số nguyên tố liên tiếp

Thay $n = 0, 1, 2, \dots$ vào biểu thức $p(n) = n^2 + n + 41$:
$$ 41,\ 43,\ 47,\ 53,\ 61,\ 71,\ 83,\ 97,\ 113,\ 131,\ \dots $$
Mỗi số trong các số này đều là một [[prime-number|số nguyên tố]]. Trong một bức thư năm 1772, Euler viết cùng các số này dưới dạng $41 - x + x^2$ và nhận xét rằng biểu thức cho một số nguyên tố với mỗi $x$ từ 0 đến 40 [@euler1772]. Theo dạng của chúng ta, $p(n)$ là số nguyên tố với mọi $n$ từ 0 đến 39. Đó là 40 số nguyên tố liên tiếp. Biểu thức có cho một số nguyên tố với mọi $n$ không?

::: proposition prop:dmn-forty (Quy luật số nguyên tố sai tại 40)
Số $p(40) = 40^2 + 40 + 41$ không phải là số nguyên tố.
:::

::: proof
Cộng hai số hạng cuối: $40^2 + 40 + 41 = 40^2 + 81 = 40^2 + 2 \cdot 40 + 1 = (40 + 1)^2 = 41^2$. Vậy $p(40) = 1681 = 41 \cdot 41$, không phải là số nguyên tố.
:::

@fig:dmn-euler cho thấy các giá trị với $n = 0$ đến $49$. 40 giá trị đầu là số nguyên tố. Sau đó, quy luật bị phá vỡ ngày càng thường xuyên hơn: $p(41) = 41 \cdot 43$ không phải là số nguyên tố, và $p(44)$ và $p(49)$ cũng vậy. Một bảng 40 dòng hoàn toàn không cho một chứng minh, vì dòng thứ bốn mươi mốt là một [[counterexample|phản ví dụ]].

::: figure fig:dmn-euler {fig=s20-dmn-euler width=0.85}
Các giá trị của $n^2 + n + 41$ với $n = 0$ đến $49$, mỗi $n$ ứng với một ô vuông. Một ô nhạt là một số nguyên tố và một ô đậm thì không. 40 ô đầu tiên đều nhạt. Các ô ứng với $n = 40, 41, 44$ và $49$ là ô đậm.
:::

## Các số Fermat

Các số $2^1 + 1$, $2^2 + 1$, $2^4 + 1$, $2^8 + 1$, $2^{16} + 1$, với các lũy thừa của 2 làm số mũ, là
$$ 3,\ 5,\ 17,\ 257,\ 65\,537. $$
Cả năm số đều là số nguyên tố. Fermat đoán rằng mọi số $2^{2^k} + 1$ đều là số nguyên tố, và sau đó Euler đã tìm ra ước 641 của số tiếp theo, $2^{32} + 1$ [@oconnor2018p; @euler1738]. Bài báo của Euler không nói ông đã tìm ra ước đó như thế nào. Khi đã biết ước, việc kiểm tra không khó.

::: proposition prop:dmn-641 (Ước của Euler)
Số $2^{32} + 1 = 4\,294\,967\,297$ chia hết cho 641.
:::

::: proof
Số 641 có hai dạng: $641 = 5 \cdot 2^7 + 1 = 640 + 1$ và $641 = 5^4 + 2^4$. Từ dạng thứ hai, $2^4 = 641 - 5^4$. Vậy
$$ 2^{32} = 2^4 \cdot 2^{28} = 641 \cdot 2^{28} - 5^4 \cdot 2^{28} = 641 \cdot 2^{28} - (5 \cdot 2^7)^4 = 641 \cdot 2^{28} - 640^4. $$
Khi đó $2^{32} + 1 = 641 \cdot 2^{28} - (640^4 - 1)$. Theo phân tích thành nhân tử của hiệu hai bình phương, $640^4 - 1 = (640^2 - 1)(640^2 + 1) = 639 \cdot 641 \cdot (640^2 + 1)$. Cả hai phần đều là bội của 641, nên hiệu của chúng $2^{32} + 1$ cũng là bội của 641.
:::

Ước còn lại là $6\,700\,417$, và $641 \cdot 6\,700\,417 = 4\,294\,967\,297$. Năm trường hợp khớp, và trường hợp thứ sáu đã phá vỡ phỏng đoán.

## Một bảng không phải là một chứng minh

Bây giờ hãy xét một quy luật không sai. Tổng của các số lẻ đầu tiên là
$$ 1 = 1^2,\quad 1 + 3 = 2^2,\quad 1 + 3 + 5 = 3^2,\quad 1 + 3 + 5 + 7 = 4^2. $$
Chương 3 đã chứng minh rằng tổng của $n$ số lẻ đầu tiên là $n^2$ (@prop:gau-odd), bằng một hình vẽ và bằng công thức tổng của cấp số cộng. Một bảng một triệu dòng cũng không chứng minh được điều đó. Các hình tròn của @fig:npt-circles ở Chương 1 sai ở dòng thứ sáu, các số Fermat sai ở số thứ sáu, và các số nguyên tố của Euler sai ở dòng thứ bốn mươi mốt. Không bảng nào cho ta biết rằng dòng tiếp theo cũng khớp.

Một chứng minh phải xử lý mọi số tự nhiên trong hữu hạn bước. Mục tiếp theo đưa ra một phương pháp cho nhiều mệnh đề có dạng “với mọi số tự nhiên $n$”.

::: check chk:dmn-patterns
1. Tính $p(n) = n^2 + n + 41$ với $n = 10$ và $n = 11$.
2. Chứng minh rằng $p(41)$ chia hết cho 41.
3. Tính $2^{2^k} + 1$ với $k = 0, 1, 2, 3$.
4. Lan nói: “$n^2 - n + 11$ là số nguyên tố với mọi số tự nhiên $n \ge 1$.” Tìm một phản ví dụ.
:::
