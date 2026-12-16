---
title: "Gauss đã cộng 1 + 2 + ... + 100 như thế nào?"
source: content/S20-sequences-and-series/03-gauss-sum/index.md
source_hash: "76448820"
translator: agent
reviewed_by: ""
---

Một thầy giáo yêu cầu cả lớp cộng tất cả các số tự nhiên từ 1 đến 100. Phần lớn học sinh bắt đầu bằng $1 + 2 = 3$, rồi $3 + 3 = 6$, rồi $6 + 4 = 10$, và các em cần 99 phép cộng. Một câu chuyện kể rằng một cậu bé, Carl Friedrich Gauss, đã viết ra đáp số 5050 sau vài giây. Làm thế nào bạn có thể tìm tổng nhanh như vậy?

::: figure fig:gau-opening {fig=s20-gau-opening width=1}
Các số từ 1 đến 100 xếp thành một hàng. Số đầu tiên và số cuối cùng tạo thành một cặp, số thứ hai và số kề cuối tạo thành một cặp, và cứ thế. Mỗi cặp trong 50 cặp đều có tổng 101.
:::

Mẹo nằm ở @fig:gau-opening. Đừng cộng các số theo thứ tự của chúng. Hãy cộng chúng theo từng cặp từ hai đầu: $1 + 100 = 101$, $2 + 99 = 101$, $3 + 98 = 101$, và cứ thế, đến $50 + 51 = 101$. Có 50 cặp, nên tổng là $50 \cdot 101 = 5050$. Trong chương này ta làm cho mẹo này dùng được cho mọi cấp số cộng. Ta dùng nó cho ghế trong nhà hát, cho một hòn đá rơi và cho các cái bắt tay, và ta dùng nó theo chiều ngược lại để tìm cần bao nhiêu số hạng để được một tổng.

::: note {for=teachers}
@sec:gau-story kể câu chuyện ở trường của Gauss theo nguồn cổ nhất của nó, và biến mẹo ghép cặp thành phương pháp hai hàng, phương pháp này cũng dùng được khi số số hạng là số lẻ. @sec:gau-triangular chứng minh công thức $\frac{n(n + 1)}{2}$ cho các số tam giác của S8 bằng đại số và bằng hình vẽ. @sec:gau-arith-series định nghĩa tổng $n$ số hạng đầu của một dãy số và chứng minh hai công thức cho tổng của cấp số cộng. Mục này cũng chỉ ra rằng các tổng của một cấp số cộng tuân theo một quy tắc bậc hai. @sec:gau-odd cộng các số lẻ và các số chẵn. @sec:gau-backwards tìm số số hạng từ tổng, bằng một phương trình bậc hai. Lỗi thường gặp của chương là đếm sai số số hạng lệch một: hãy yêu cầu học sinh nói to số số hạng trước khi các em dùng một công thức.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. cộng các số tự nhiên từ 1 đến $n$, bằng một hình vẽ và bằng một công thức;
2. tìm tổng $n$ số hạng đầu của một cấp số cộng, từ số hạng đầu và số hạng cuối hoặc từ số hạng đầu và bước của nó;
3. đếm các số hạng của một cấp số cộng mà không bị lệch một;
4. cộng các số lẻ và các số chẵn, và giải thích kết quả bằng hình vẽ;
5. tìm số số hạng cho một tổng đã biết, bằng một phương trình bậc hai.

## Kiến thức cần có

Từ S8, Chương 2, bạn cần các [[triangle-number|số tam giác]] và các [[square-number|số chính phương]]. Từ S15, bạn cần giải một [[quadratic-equation|phương trình bậc hai]], với [[quadratic-formula|công thức nghiệm]] khi nó không phân tích được thành nhân tử. Từ Chương 2, bạn cần các [[arithmetic-sequence|cấp số cộng]], [[common-difference|công sai]] $d$ của chúng và công thức $a_n = a_1 + (n - 1)d$ cho các số hạng của chúng.
