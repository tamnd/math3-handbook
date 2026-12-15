---
title: "Phân tích đa thức thành nhân tử: làm ngược phép nhân"
source: content/S15-polynomials-and-quadratic-equations/05-factoring/index.md
source_hash: "c3971d63"
translator: agent
reviewed_by: ""
---

Lấy một tấm hình vuông cạnh $x$, năm dải $x$ nhân 1, và sáu hình vuông đơn vị. Tổng diện tích của chúng là $x^2 + 5x + 6$. Bạn có thể ghép cả mười hai tấm thành một hình chữ nhật, không có chỗ hở và không có chỗ chồng lên nhau không? Các cạnh của hình chữ nhật là bao nhiêu?

::: figure fig:fac-opening {fig=s15-fac-opening width=0.9}
(a) Các tấm của $x^2 + 5x + 6$: một hình vuông $x^2$, năm dải $x$ và sáu hình vuông đơn vị. (b) Cũng các tấm đó trong một hình chữ nhật. Các cạnh của nó là $x + 2$ và $x + 3$, nên $x^2 + 5x + 6 = (x + 2)(x + 3)$.
:::

Sau vài lần thử, các tấm vừa khít (@fig:fac-opening). Hình vuông nằm ở một góc, ba dải nằm dọc theo một cạnh và hai dải dọc theo cạnh kia, và sáu hình vuông đơn vị lấp đầy góc còn lại. Hình chữ nhật có các cạnh $x + 2$ và $x + 3$. Vậy
$$ x^2 + 5x + 6 = (x + 2)(x + 3). $$
Ở Chương 3, ta đi từ vế phải sang vế trái: ta đã nhân. Bây giờ ta đi ngược lại, từ một đa thức đến một tích. Đây là *phân tích thành nhân tử*. Việc này khó hơn phép nhân, cũng như việc tìm ra $391 = 17 \cdot 23$ khó hơn việc kiểm tra nó.

Vì sao ta muốn có các tích? Một tích cho biết nhiều hơn một tổng. Từ $(x + 2)(x + 3)$ ta thấy ngay rằng giá trị bằng 0 tại $x = -2$ và tại $x = -3$, và Chương 6 dùng điều này để giải phương trình. Một tích cũng dễ rút gọn hơn trong một phân thức, và nó cho biết các cạnh của một hình chữ nhật có diện tích cho trước.

::: note {for=teachers}
Chương này đảo ngược các hằng đẳng thức của Chương 3 và Chương 4. Mục 1 đặt nhân tử chung và nhóm các hạng tử. Mục 2 phân tích $x^2 + bx + c$ bằng quy tắc "tích bằng $c$, tổng bằng $b$", và chứng minh quy tắc đó. Mục 3 mở rộng quy tắc cho $ax^2 + bx + c$ bằng cách tách hạng tử ở giữa, cùng với một chứng minh rằng phương pháp này tìm được một cách phân tích với các số nguyên mỗi khi có một cách như vậy. Mục 4 đọc các hằng đẳng thức đáng nhớ theo chiều ngược lại, và Mục 5 đưa mọi phương pháp vào một kế hoạch. Các tấm đáng để dành một tiết học: một học sinh đã ghép $x^2 + 5x + 6$ thành một hình chữ nhật sẽ hiểu vì sao tổng và tích quan trọng. Phân tích thành nhân tử là một cuộc tìm kiếm, nên hãy dành thời gian cho việc thử và sai, và yêu cầu kiểm tra bằng khai triển sau mỗi đáp số. Trên tập số nguyên, $x^2 + x + 1$ không phân tích được; Chương 8 đưa ra một phép thử cho mọi tam thức.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. đặt nhân tử chung lớn nhất của các hạng tử của một đa thức ra ngoài, và phân tích thành nhân tử bằng cách nhóm hạng tử;
2. phân tích $x^2 + bx + c$ bằng cách tìm hai số có tổng $b$ và tích $c$, và chứng minh vì sao cách này đúng;
3. phân tích $ax^2 + bx + c$ bằng cách tách hạng tử ở giữa;
4. nhận ra một hiệu hai bình phương, một tam thức chính phương và một tổng hoặc hiệu hai lập phương, và phân tích chúng;
5. theo một kế hoạch để phân tích hoàn toàn một đa thức, và chứng minh rằng một số tam thức không phân tích được với các số nguyên.

## Kiến thức cần có

Bạn cần phép nhân đa thức ở Chương 3 và các hằng đẳng thức đáng nhớ ở Chương 4: $(a \pm b)^2 = a^2 \pm 2ab + b^2$, $(a + b)(a - b) = a^2 - b^2$ và $a^3 \pm b^3 = (a \pm b)\left(a^2 \mp ab + b^2\right)$. Từ các năm trước, bạn cần tính chất phân phối, các ước của một số tự nhiên và ước chung lớn nhất của hai số tự nhiên.
