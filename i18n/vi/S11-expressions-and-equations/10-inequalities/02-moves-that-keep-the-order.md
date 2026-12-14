---
title: Những bước biến đổi giữ nguyên thứ tự
source: content/S11-expressions-and-equations/10-inequalities/02-moves-that-keep-the-order.md
source_hash: "c7f496a0"
translator: agent
reviewed_by: ""
---

Để giải một phương trình, bạn làm cùng một việc với cả hai vế. Bạn cũng có thể làm như vậy với một bất phương trình, nhưng phải để ý đến dấu. Hãy bắt đầu với câu đúng $2 < 5$. Cộng $3$ vào hai vế, bạn được $5 < 8$, và câu này đúng. @fig:ine-add cho thấy vì sao: cộng $3$ dời cả hai số đi $3$ bước sang phải, nên thứ tự của chúng không đổi.

::: figure fig:ine-add {fig=s11-ine-add width=0.7}
Cộng $3$ dời $2$ đến $5$ và dời $5$ đến $8$. Cả hai số dời một khoảng như nhau theo cùng một hướng, nên số nhỏ hơn vẫn ở bên trái.
:::

## Nhân với một số âm

Bây giờ hãy nhân hai vế của $2 < 5$ với $-1$. Bạn được $-2$ và $-5$. Trên trục số, $-5$ nằm bên trái $-2$, nên $-2 > -5$. Thứ tự đã bị đảo ngược. @fig:ine-mirror cho thấy vì sao. Nhân với $-1$ là lấy đối xứng mọi số qua điểm $0$, như soi gương. Gương đổi bên trái thành bên phải và bên phải thành bên trái.

::: figure fig:ine-mirror {fig=s11-ine-mirror width=0.8}
Nhân với $-1$ đưa $2$ đến $-2$ và $5$ đến $-5$. Trục số được lấy đối xứng qua $0$. Số $5$ nằm bên phải $2$, còn ảnh của nó là $-5$ thì nằm bên trái $-2$.
:::

@fig:ine-moves-table bắt đầu từ $2 < 5$ và làm bảy bước biến đổi. Các hàng mà dấu bị đảo ngược được tô đậm. Đó đúng là các hàng mà bạn nhân hay chia cho một số âm.

::: figure fig:ine-moves-table {fig=s11-ine-moves-table width=0.7}
Bảy bước biến đổi trên hai vế của $2 < 5$. Cộng, trừ, và nhân hay chia cho một số dương thì giữ nguyên dấu. Nhân hay chia cho một số âm thì đảo ngược dấu.
:::

::: proposition prop:ine-moves (Các bước biến đổi bất phương trình)
Cho $a < b$, và cho $c$ là một số.

1. Khi đó $a + c < b + c$ và $a - c < b - c$.
2. Nếu $c > 0$ thì $ac < bc$ và $\frac{a}{c} < \frac{b}{c}$.
3. Nếu $c < 0$ thì $ac > bc$ và $\frac{a}{c} > \frac{b}{c}$.

Các quy tắc ấy cũng đúng với $a \le b$, khi thay $<$ bằng $\le$ và thay $>$ bằng $\ge$.
:::

::: proof
Câu $a < b$ nói rằng $b - a$ là một số dương, vì $b$ nằm bên phải $a$. Ta dùng phép thử này trong từng phần.

Phần 1. Hiệu $(b + c) - (a + c)$ bằng $b - a$. Hiệu này dương, nên $a + c < b + c$. Trừ đi $c$ là cộng với $-c$, nên lý do trên vẫn đúng.

Phần 2. Hiệu $bc - ac$ bằng $(b - a)c$. Đây là tích của hai số dương, nên nó dương. Do đó $ac < bc$.

Phần 3. Lại có $bc - ac = (b - a)c$. Bây giờ $b - a$ dương còn $c$ âm, nên tích là số âm. Do đó $bc < ac$, cũng là $ac > bc$.

Chia cho $c$ là nhân với $\frac{1}{c}$. Số $\frac{1}{c}$ cùng dấu với $c$, nên phép chia theo cùng các quy tắc như phép nhân.
:::

::: lean prop:ine-moves
:::

Chứng minh dùng tính chất phân phối $bc - ac = (b - a)c$ và quy tắc về dấu của một tích. Với $c = -1$, Phần 3 chính là phép soi gương trong @fig:ine-mirror.

Các bước biến đổi này đổi một bất phương trình thành một bất phương trình tương đương, giống như các bước của [[equivalent-equations]] làm với phương trình. Mỗi bước đều có thể làm ngược lại. Cộng $3$ được làm ngược lại bằng trừ $3$. Nhân với $-2$ được làm ngược lại bằng chia cho $-2$, và bước đó đảo dấu trở lại.

::: example ex:ine-moves (Biến đổi một câu đúng)
Bắt đầu từ $-1 < 4$. Làm từng bước và viết câu mới.

Bước 1. Cộng $6$: $5 < 10$. Dấu giữ nguyên.

Bước 2. Nhân $-1 < 4$ với $2$: $-2 < 8$. Số $2$ dương, nên dấu giữ nguyên.

Bước 3. Nhân $-1 < 4$ với $-3$: được $3$ và $-12$. Số $-3$ âm, nên đảo dấu: $3 > -12$. Câu này đúng.
:::

Có một bước không nằm trong danh sách. Bạn không được nhân hai vế với $0$. Từ $2 < 5$ bạn được $0$ và $0$, mà $0 < 0$ thì sai. Nhân với $0$ làm mất thông tin, và bạn không thể làm ngược lại.

::: pitfall pit:ine-negative (Chia cho số âm mà không đảo dấu)
Đây là lỗi thường gặp nhất với bất phương trình. Xét $-3x < 12$. Một người học chia cho $-3$ và viết $x < -4$. Thử $x = 0$: khi đó $-3 \cdot 0 = 0 < 12$ đúng, nên $0$ là một nghiệm. Nhưng $0 < -4$ sai, nên đáp số $x < -4$ sai. Chia cho $-3$ làm đảo dấu. Đáp số đúng là $x > -4$. Khi bạn nhân hay chia cho một số âm, hãy đảo dấu ngay ở bước đó.
:::

::: check chk:ine-moves
1. Từ $3 < 7$, viết câu bạn được khi nhân hai vế với $-2$.
2. Từ $x \ge 4$, viết câu bạn được khi chia hai vế cho $-4$.
3. Giải $-5x > 20$.
4. Trừ $10$ ở hai vế của $-1 < 2$ có làm đảo dấu không?
:::
