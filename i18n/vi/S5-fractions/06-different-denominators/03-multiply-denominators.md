---
title: "Nhân các mẫu số"
source: content/S5-fractions/06-different-denominators/03-multiply-denominators.md
source_hash: "78b06248"
translator: agent
reviewed_by: ""
---

Bây giờ ta trở lại với hai sợi ruy băng của Lan và Kim: $\frac{1}{2} + \frac{1}{3}$. Ở đây 3 không phải là bội của 2, nên ta không thể cắt các phần hai thành các phần ba. Ta cũng không thể cắt các phần ba thành các phần hai. Ta cần một cỡ phần thứ ba vừa khớp với cả hai. Mô hình diện tích tìm ra cỡ đó cho ta.

## Cắt một hình vuông theo hai cách

Hãy vẽ một hình vuông, đó là cái nguyên. Cắt nó bằng một đường từ trên xuống dưới thành 2 cột bằng nhau. Tô màu cột bên trái: đó là $\frac{1}{2}$. Bây giờ cắt chính hình vuông đó bằng các đường nằm ngang thành 3 hàng bằng nhau. Các đường cắt tạo ra $2 \times 3 = 6$ ô bằng nhau, nên mỗi ô là $\frac{1}{6}$ của hình vuông. Hãy nhìn @fig:common-area-halves-thirds.

::: figure fig:common-area-halves-thirds {fig=s5-common-area-halves-thirds width=0.95}
(a) Một nửa là cột bên trái, 3 trong 6 ô. (b) Một phần ba là hàng trên cùng, 2 trong 6 ô. (c) Gộp lại: 3 phần sáu và 2 phần sáu là 5 phần sáu.
:::

Một nửa được tô màu phủ 3 ô, nên $\frac{1}{2} = \frac{3}{6}$. Hàng trên cùng là một phần ba của hình vuông, và nó phủ 2 ô, nên $\frac{1}{3} = \frac{2}{6}$. Bây giờ cả hai phân số đều tính theo phần sáu, và ta có thể đếm:

$$\frac{1}{2} + \frac{1}{3} = \frac{3}{6} + \frac{2}{6} = \frac{5}{6}$$

Sợi ruy băng của Lan và Kim dài $\frac{5}{6}$ m. Độ dài này lớn hơn $\frac{1}{2}$ m, đúng như phải thế. Phần sáu là một [[common-denominator|mẫu số chung]] của phần hai và phần ba: cả phần hai và phần ba đều cắt được thành phần sáu.

## Vì sao tích luôn dùng được

Ở Chương 4, bạn đã dùng chính hình vuông này để so sánh hai phân số. Cách này dùng được với hai mẫu số bất kỳ. Hãy cắt hình vuông thành các cột theo mẫu số thứ nhất và thành các hàng theo mẫu số thứ hai. Các ô là các phần có cỡ mới. Số ô là tích của hai mẫu số. Mỗi cột có số ô bằng số hàng, nên phân số thứ nhất là một số tự nhiên các ô. Mỗi hàng có số ô bằng số cột, nên phân số thứ hai cũng là một số tự nhiên các ô.

::: example ex:common-two-thirds-quarter (Hai phần ba và một phần tư)
Hãy tính $\frac{2}{3} + \frac{1}{4}$. Cắt một hình vuông thành 3 cột và 4 hàng. Có $3 \times 4 = 12$ ô, nên mỗi ô là một phần mười hai. Ở @fig:common-area-proof (a), 2 trong 3 cột được tô màu. Mỗi cột có 4 ô, nên $\frac{2}{3} = \frac{2 \times 4}{3 \times 4} = \frac{8}{12}$. Ở (b), 1 trong 4 hàng được gạch chéo. Mỗi hàng có 3 ô, nên $\frac{1}{4} = \frac{1 \times 3}{4 \times 3} = \frac{3}{12}$. Khi đó $\frac{8}{12} + \frac{3}{12} = \frac{11}{12}$.
:::

::: figure fig:common-area-proof {fig=s5-common-area-proof width=0.95}
(a) Một hình vuông gồm 3 cột và 4 hàng, với 2 cột được tô màu: $\frac{2}{3} = \frac{8}{12}$. (b) Cùng hình vuông đó với 1 hàng được gạch chéo: $\frac{1}{4} = \frac{3}{12}$. (c) Gộp lại: 8 phần mười hai và 3 phần mười hai là 11 phần mười hai.
:::

::: proposition prop:common-add-unlike (Cộng bằng tích các mẫu số)
Cho $\frac{a}{b}$ và $\frac{c}{d}$ là hai phân số. Khi đó
$$\frac{a}{b} + \frac{c}{d} = \frac{a \times d + c \times b}{b \times d}$$
Ví dụ, $\frac{2}{3} + \frac{1}{4} = \frac{2 \times 4 + 1 \times 3}{3 \times 4} = \frac{11}{12}$.
:::

::: proof (Vì sao lại như vậy)
Cắt một hình vuông thành $b$ cột và $d$ hàng, như ở @fig:common-area-proof. Có $b \times d$ ô bằng nhau, nên mỗi ô là $\frac{1}{b \times d}$ của hình vuông. Phân số $\frac{a}{b}$ là $a$ cột. Mỗi cột có $d$ ô, nên $\frac{a}{b}$ là $a \times d$ ô. Phân số $\frac{c}{d}$ là $c$ hàng. Mỗi hàng có $b$ ô, nên $\frac{c}{d}$ là $c \times b$ ô. Bây giờ cả hai phân số đều được đếm bằng các ô cùng một cỡ. Gộp lại chúng là $a \times d + c \times b$ ô, và mỗi ô là $\frac{1}{b \times d}$. Đây chính là phân số trong mệnh đề.
:::

Bạn không cần học thuộc công thức. Hãy nhớ hình vuông: các cột cho một phân số, các hàng cho phân số kia, rồi đếm các ô.

::: example ex:common-half-fifth (Một phần hai và một phần năm)
Hãy tính $\frac{1}{2} + \frac{1}{5}$. Tích của hai mẫu số là $2 \times 5 = 10$. Vậy ta đếm theo phần mười: $\frac{1}{2} = \frac{5}{10}$ và $\frac{1}{5} = \frac{2}{10}$. Tổng là $\frac{7}{10}$. Với công thức: $\frac{1 \times 5 + 1 \times 2}{2 \times 5} = \frac{7}{10}$.
:::

::: example ex:common-more-than-one (Một tổng lớn hơn 1)
Hãy tính $\frac{1}{2} + \frac{2}{3}$. Ta đếm theo phần sáu: $\frac{1}{2} = \frac{3}{6}$ và $\frac{2}{3} = \frac{4}{6}$. Tổng là $\frac{7}{6}$. Đó là một cái nguyên, $\frac{6}{6}$, và thêm một phần sáu. Ở mục đầu tiên ta đã thấy tổng này phải lớn hơn 1, và đúng là như vậy. Ở Chương 7 bạn học cách viết $\frac{7}{6}$ thành $1\frac{1}{6}$.
:::

::: pitfall pit:common-cells-not-columns (Đếm ô, không đếm cột)
Trong $\frac{1}{2} + \frac{1}{3}$, một nửa là 1 cột và một phần ba là 1 hàng. Đừng nói rằng tổng là “2 dải”. Cột và hàng không có cùng cỡ. Hãy đếm các ô: 3 ô và 2 ô, vậy là 5 trong 6 ô.
:::

::: check chk:multiply-denominators
1. Hãy vẽ một hình vuông để tính $\frac{1}{3} + \frac{1}{5}$. Hình vuông có bao nhiêu ô? Tổng là bao nhiêu?
2. Hãy dùng công thức để tính $\frac{3}{4} + \frac{1}{5}$.
3. Hãy tính $\frac{2}{5} + \frac{1}{3}$. Tổng có nhỏ hơn 1 không?
:::
