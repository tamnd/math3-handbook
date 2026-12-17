---
title: Thu gọn các hạng tử đồng dạng
source: content/S11-expressions-and-equations/03-like-terms/02-collecting-like-terms.md
source_hash: "a274980d"
translator: agent
reviewed_by: ""
---

Các thẻ ở @fig:lik-opening là một cách để nhìn thấy một biểu thức. Ta dùng chúng trong suốt chương này, nên ta đặt cho chúng một cái tên.

::: definition def:lik-tiles (Thẻ đại số) {lean="none: a picture for expressions, not a statement"}
**Thẻ đại số** là những mảnh phẳng thay cho các hạng tử của một biểu thức. Một ô vuông nhỏ thay cho $1$. Một thẻ dài thay cho $x$: chiều dài của nó không phải là một số tự nhiên lần ô vuông nhỏ, vì $x$ có thể là bất kỳ số nào. Một hình vuông lớn thay cho $x^2$. Một thẻ trắng có viền nét đứt thay cho số đối của thẻ màu cùng hình dạng.
:::

@fig:lik-tile-set vẽ mỗi loại thẻ. Một **thẻ đại số** là hình vẽ của một số. Bạn có thể xếp thẻ trên bàn, vẽ chúng, hoặc cắt chúng từ bìa cứng.

::: figure fig:lik-tile-set {fig=s11-lik-tile-set width=0.8}
Sáu loại thẻ đại số. Các thẻ màu là $1$, $x$ và $x^2$; mỗi thẻ trắng nét đứt là số đối của thẻ màu cùng hình dạng.
:::

## Gộp các loại giống nhau

Xếp các thẻ của $2x + 3$ và của $3x + 1$, như @fig:lik-collect. Sau đó gộp các thẻ dài lại với nhau và các ô vuông nhỏ lại với nhau. Có $5$ thẻ dài và $4$ ô vuông nhỏ, nên $2x + 3 + 3x + 1 = 5x + 4$.

::: figure fig:lik-collect {fig=s11-lik-collect width=0.9}
Các thẻ của $2x + 3$ và $3x + 1$, được phân loại theo hình dạng: năm thẻ $x$ và bốn thẻ đơn vị, nên tổng là $5x + 4$.
:::

Các hạng tử $2x$ và $3x$ gộp được với nhau vì chúng cùng loại. Các hạng tử $3$ và $1$ cũng cùng loại.

::: definition def:lik-like-terms (Hạng tử đồng dạng) {lean="none: a word of school algebra; Lean collects terms with ring_nf"}
Hai hạng tử là **hạng tử đồng dạng** khi chúng có cùng các chữ với cùng số mũ. Chỉ có hệ số của chúng là có thể khác nhau. Các hạng tử tự do đồng dạng với nhau.
:::

::: example ex:lik-like (Đồng dạng hay không)
- $3x$ và $-5x$ là hạng tử đồng dạng.
- $4ab$ và $ba$ là hạng tử đồng dạng, vì $ba = ab$.
- $7$ và $-2$ là hạng tử đồng dạng: cả hai đều là hạng tử tự do.
- $2x$ và $2x^2$ không phải là hạng tử đồng dạng: số mũ của $x$ khác nhau.
- $3x$ và $3y$ không phải là hạng tử đồng dạng: các chữ khác nhau.
:::

Thu gọn các hạng tử đồng dạng là cộng chúng lại thành một hạng tử. Hãy đếm các thẻ: hai thẻ $x$ và ba thẻ $x$ được năm thẻ $x$. Vậy bạn cộng các hệ số và giữ nguyên phần chữ: $2x + 3x = 5x$. Nói bằng lời, $x + x$ rồi đến $x + x + x$ là $x + x + x + x + x$, tức là $5x$ với mọi số $x$. @fig:lik-value-table kiểm tra với một vài số.

::: figure fig:lik-value-table {fig=s11-lik-value-table width=0.65}
Bảng giá trị của $2x + 3x$ và của $5x$. Ở mỗi cột, hai giá trị bằng nhau, đúng như khi đếm thẻ.
:::

## Cặp triệt tiêu

Một thẻ màu và một thẻ trắng cùng hình dạng tạo thành $x + (-x) = 0$ hoặc $1 + (-1) = 0$. Ta gọi chúng là một cặp triệt tiêu. Bạn có thể bỏ đi một cặp triệt tiêu, hoặc thêm vào một cặp, mà giá trị không thay đổi.

::: example ex:lik-zero-pairs (Thu gọn với các hạng tử âm)
Thu gọn các hạng tử đồng dạng của $3x + 2 - x - 5$.

Bước 1. Đọc biểu thức thành một tổng: $3x + 2 + (-x) + (-5)$.

Bước 2. Xếp các thẻ: ba thẻ $x$, một thẻ $-x$, hai thẻ đơn vị và năm thẻ $-1$, như @fig:lik-zero-pairs.

Bước 3. Khoanh các cặp triệt tiêu: một cặp $x$ và $-x$, hai cặp $1$ và $-1$.

Bước 4. Đếm các thẻ còn lại: hai thẻ $x$ và ba thẻ $-1$.

Vậy $3x + 2 - x - 5 = 2x - 3$. Tính bằng hệ số: $3 - 1 = 2$ và $2 - 5 = -3$.
:::

::: figure fig:lik-zero-pairs {fig=s11-lik-zero-pairs width=0.6}
Các thẻ của $3x + 2 - x - 5$. Mỗi vòng khoanh chứa một cặp triệt tiêu. Sau khi bỏ các vòng khoanh đi, còn lại hai thẻ $x$ và ba thẻ $-1$: $2x - 3$.
:::

Các hạng tử không đồng dạng thì vẫn để riêng. Biểu thức $2x + 3y$ đã ngắn nhất có thể: một thẻ $x$ và một thẻ $y$ có hình dạng khác nhau, và không có thẻ nào thay cho tổng của chúng.

::: pitfall pit:lik-5xy (2x + 3y không phải là 5xy)
Bạn không thể cộng các hạng tử không đồng dạng. Với $x = 2$ và $y = 1$, giá trị của $2x + 3y$ là $4 + 3 = 7$, còn $5xy$ là $5 \cdot 2 \cdot 1 = 10$. Chỉ cần một cặp số làm hai giá trị khác nhau là đủ chứng tỏ hai biểu thức không như nhau.
:::

::: pitfall pit:lik-x-plus-x (x + x là 2x, không phải x bình phương)
Cộng $x$ với $x$ được hai số như thế, tức là $2x$. Nhân $x$ với $x$ được $x^2$. @fig:lik-x-plus-x cho thấy đây là hai hình dạng khác nhau, và với $x = 3$, các giá trị $6$ và $9$ khác nhau.
:::

::: figure fig:lik-x-plus-x {fig=s11-lik-x-plus-x width=0.5}
Hai thẻ $x$ đặt cạnh nhau tạo thành $2x$. Hình vuông $x^2$ có hình dạng khác và, với hầu hết các số, có giá trị khác: với $x = 3$, chúng bằng $6$ và $9$.
:::

::: check chk:lik-collect
1. Thu gọn các hạng tử đồng dạng: $4a + 7 + 2a - 3$.
2. Thu gọn các hạng tử đồng dạng: $5x - 8x + 1$.
3. Bạn có thể thu gọn $3m + 3n$ không? Vì sao?
4. $y + y + y$ bằng $3y$ hay bằng $y^3$?
:::
