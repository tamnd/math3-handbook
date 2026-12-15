---
title: Các phần và toàn thể
source: content/S9-ratio-and-rate/01-ratio/02-part-and-whole-ratios.md
source_hash: "918677b8"
translator: agent
reviewed_by: ""
---

Mai pha sơn màu xanh lá để sơn một bức tường. Bạn ấy dùng 2 hộp sơn xanh lam cho mỗi 3 hộp sơn vàng. Tỉ số của sơn xanh lam với sơn vàng là $2 : 3$. Nhưng sơn xanh lam chiếm bao nhiêu phần của sơn xanh lá? @fig:rat-paint cho thấy hỗn hợp theo hai cách.

::: figure fig:rat-paint {fig=s9-rat-paint width=1}
Sơn xanh lá pha từ sơn xanh lam và sơn vàng theo tỉ số $2 : 3$. (a) Các thanh: 2 ô xanh lam và 3 ô vàng tạo thành 5 ô sơn xanh lá. (b) Cũng 5 ô đó trên một dải: 2 trong 5 phần bằng nhau là xanh lam.
:::

Hai thanh của hình (a) có tất cả 5 ô bằng nhau. Xếp chúng trên một dải, như ở hình (b), thì dải đó là cả hộp sơn xanh lá. Hai trong 5 phần bằng nhau của nó là xanh lam. Vậy sơn xanh lam bằng $\tfrac{2}{5}$ sơn xanh lá, và sơn vàng bằng $\tfrac{3}{5}$ sơn xanh lá.

## Hai loại tỉ số

Tỉ số $2 : 3$ so sánh một phần của hỗn hợp với phần kia. Tỉ số $2 : 5$ so sánh một phần với cả hỗn hợp. Cả hai đều là tỉ số, và cả hai đều có ích, nhưng chúng nói những điều khác nhau.

::: definition def:rat-part-ratios (Tỉ số phần với phần và tỉ số phần với toàn thể) {lean="none: names for two uses of a ratio in a story, not statements"}
Một toàn thể gồm hai hay nhiều phần. Một **tỉ số phần với phần** so sánh một phần với một phần khác. Một **tỉ số phần với toàn thể** so sánh một phần với toàn thể.
:::

Một tỉ số phần với phần không chứa toàn thể. Một tỉ số phần với toàn thể luôn có toàn thể là số hạng thứ hai. Với sơn, $2 : 3$ là phần với phần, còn $2 : 5$ và $3 : 5$ là phần với toàn thể.

::: example ex:rat-class-ratios (Một nhóm học sinh)
Một nhóm 28 học sinh có 12 bạn nữ và 16 bạn nam, như trong @fig:rat-class.

- Nữ so với nam là $12 : 16$. Đây là một tỉ số phần với phần.
- Nam so với nữ là $16 : 12$. Đây cũng là một tỉ số phần với phần, theo thứ tự ngược lại.
- Nữ so với cả nhóm là $12 : 28$. Đây là một tỉ số phần với toàn thể.
- Nam so với cả nhóm là $16 : 28$. Đây cũng là một tỉ số phần với toàn thể.
:::

::: figure fig:rat-class {fig=s9-rat-class width=0.8}
Một nhóm 28 học sinh: 12 bạn nữ (các thẻ tô đậm) và 16 bạn nam (các vòng tròn). Từ hình vẽ, bạn có thể đọc ra các tỉ số phần với phần như $12 : 16$ và các tỉ số phần với toàn thể như $12 : 28$.
:::

## Từ tỉ số đến phân số

Một tỉ số phần với toàn thể là cùng một phép so sánh với một phân số. Các bạn nữ là 12 trong 28 học sinh, nên các bạn nữ chiếm $\tfrac{12}{28}$ của nhóm. Trong S5 bạn đã học cách viết $\tfrac{12}{28}$ thành $\tfrac{3}{7}$: chia cả tử số và mẫu số cho 4. Vậy các bạn nữ chiếm $\tfrac{3}{7}$ của nhóm.

Một tỉ số phần với phần không phải là một phân số của toàn thể. Tỉ số của nữ với nam là $12 : 16$, nhưng các bạn nữ không chiếm $\tfrac{12}{16}$ của nhóm. Số bạn nữ bằng $\tfrac{12}{16}$ số bạn nam, và đó là một phép so sánh khác. Để có một phân số của toàn thể từ một tỉ số phần với phần, trước hết hãy cộng các số hạng để tìm toàn thể.

::: proposition prop:rat-part-to-whole (Từ các phần đến phân số của toàn thể)
Hai phần của một toàn thể theo tỉ số $a : b$. Khi đó phần thứ nhất bằng $\tfrac{a}{a + b}$ của toàn thể, và phần thứ hai bằng $\tfrac{b}{a + b}$ của toàn thể.
:::

::: proof
Vẽ phần thứ nhất thành $a$ ô bằng nhau và phần thứ hai thành $b$ ô cùng cỡ. Hai phần gộp lại tạo thành toàn thể, nên toàn thể là $a + b$ ô bằng nhau. Phần thứ nhất là $a$ trong $a + b$ ô bằng nhau này, và đó là phân số $\tfrac{a}{a + b}$ của toàn thể. Tương tự, phần thứ hai là $b$ trong $a + b$ ô, và đó là $\tfrac{b}{a + b}$ của toàn thể.
:::

Hai phân số có tổng bằng 1, vì $\tfrac{a}{a + b} + \tfrac{b}{a + b} = \tfrac{a + b}{a + b} = 1$. Hai phần gộp lại là toàn thể.

::: example ex:rat-fruit-drink (Một loại nước hoa quả)
Một loại nước uống có nước cam và nước xoài theo tỉ số $3 : 5$. Nước xoài chiếm bao nhiêu phần của nước uống? Trong 2 lít nước uống có bao nhiêu nước xoài?

Bước 1. Tìm số ô của toàn thể. Các phần là 3 ô và 5 ô, nên toàn thể là $3 + 5 = 8$ ô.

Bước 2. Viết phân số. Nước xoài là 5 trong 8 ô, nên nó chiếm $\tfrac{5}{8}$ của nước uống.

Bước 3. Tìm phân số của lượng đó. 2 lít là 2000 mL, và $\tfrac{1}{8}$ của 2000 mL là 250 mL. Vậy $\tfrac{5}{8}$ của 2000 mL là $5 \times 250 = 1250$ mL.

Bước 4. Trả lời và thử lại. Có 1250 mL nước xoài, tức là 1.25 lít. Nước cam là $3 \times 250 = 750$ mL, và $1250 + 750 = 2000$ mL.
:::

## Chiều ngược lại: từ toàn thể đến các phần

Bạn có thể đi ngược từ một tỉ số phần với toàn thể về một tỉ số phần với phần. Trong một hộp 20 cái bút, 15 cái màu xanh và những cái còn lại màu đỏ. Bút xanh so với tất cả là $15 : 20$. Số bút đỏ là $20 - 15 = 5$, nên bút xanh so với bút đỏ là $15 : 5$, cũng là phép so sánh như $3 : 1$. Phần thứ hai là toàn thể bớt đi phần thứ nhất.

::: example ex:rat-from-whole (Những hạt giống nảy mầm)
Leo gieo 40 hạt giống, và 30 hạt nảy mầm. Viết tỉ số của số hạt nảy mầm với số hạt không nảy mầm.

Bước 1. Tìm phần kia. Toàn thể là 40 hạt và một phần là 30 hạt, nên có $40 - 30 = 10$ hạt không nảy mầm.

Bước 2. Viết tỉ số phần với phần theo thứ tự của câu hỏi: $30 : 10$, cũng như $3 : 1$.

Bước 3. Trả lời bằng lời. Cứ 3 hạt nảy mầm thì có 1 hạt không nảy mầm.
:::

::: pitfall pit:rat-part-as-fraction (Tỉ số phần với phần không phải là phân số của toàn thể)
Sơn có màu xanh lam và màu vàng theo tỉ số $2 : 3$. Leo nói: “Vậy $\tfrac{2}{3}$ số sơn là xanh lam.” Điều này sai. Xanh lam là 2 ô trong 5 ô, không phải trong 3 ô, nên xanh lam chiếm $\tfrac{2}{5}$ số sơn. Hãy kiểm tra lời khẳng định: nếu xanh lam chiếm $\tfrac{2}{3}$ số sơn, thì vàng là $\tfrac{1}{3}$ còn lại, và sơn xanh lam sẽ nhiều gấp đôi sơn vàng. Nhưng tỉ số $2 : 3$ nói rằng sơn xanh lam ít hơn sơn vàng. Trước khi viết một phân số, hãy hỏi: toàn thể là gì, và nó có bao nhiêu ô?
:::

::: check chk:rat-part-whole
1. Một túi có 5 viên kẹo đỏ và 7 viên kẹo xanh. Viết tỉ số của kẹo đỏ với kẹo xanh, của kẹo đỏ với tất cả và của kẹo xanh với tất cả.
2. Một hỗn hợp hạt có hạnh nhân và lạc theo tỉ số $1 : 4$. Hạnh nhân chiếm bao nhiêu phần của hỗn hợp?
3. Trong một lớp, $\tfrac{3}{5}$ số học sinh đi bộ đến trường và các bạn còn lại đi xe buýt. Viết tỉ số của số bạn đi bộ với số bạn đi xe buýt.
:::
