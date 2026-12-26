---
title: Tính chia hết
source: content/F1-proofs/08-integers/02-divisibility.md
source_hash: "bf2b270e"
translator: agent
reviewed_by: ""
---

Một người thợ làm bánh xếp 12 chiếc bánh mì vào các túi, mỗi túi số bánh như nhau, không thừa chiếc nào. Cô có thể dùng túi 1, 2, 3, 4, 6 hoặc 12 chiếc, nhưng không dùng được túi 5 chiếc, vì hai túi 5 chiếc thì thừa 2 chiếc, còn ba túi thì cần 15 chiếc. Các số dùng được là các số $d$ với $12 = d \cdot k$, trong đó $k$ là một số tự nhiên chỉ số túi. Mục này làm cho ý tưởng đó trở nên chính xác với mọi số nguyên, kể cả số âm, và chứng minh các quy tắc mà ta dùng trong phần còn lại của chương.

## Ước và bội

::: definition def:divides (Tính chia hết)
Cho $a$ và $b$ là các số nguyên. Ta nói $a$ **chia hết** $b$, và viết $a \mid b$, nếu có một số nguyên $k$ với $b = ak$. Khi đó $a$ là một **ước** của $b$, và $b$ là một **bội** của $a$. Nếu $a$ không chia hết $b$, ta viết $a \nmid b$.
:::

::: lean def:divides
:::

Để chứng minh $a \mid b$, bạn tìm số nguyên $k$. Để chứng minh $a \nmid b$, bạn chỉ ra rằng không có số nguyên $k$ nào thỏa mãn. Một vài ví dụ:

- $3 \mid 12$, vì $12 = 3 \cdot 4$. Ngoài ra $-3 \mid 12$, vì $12 = (-3)(-4)$, và $3 \mid -12$.
- $5 \nmid 12$. Nếu $12 = 5k$ thì $k$ nằm giữa 2 và 3, vì $5 \cdot 2 < 12 < 5 \cdot 3$, mà không có số nguyên nào nằm giữa 2 và 3 (@ex:int-between).
- $a \mid 0$ với mỗi số nguyên $a$, vì $0 = a \cdot 0$. Vậy mỗi số nguyên, kể cả 0, đều chia hết 0.
- $0 \mid b$ chỉ khi $b = 0$, vì $0 \cdot k = 0$ với mỗi $k$.
- $1 \mid b$ và $-1 \mid b$ với mỗi $b$, vì $b = 1 \cdot b = (-1)(-b)$.
- $a \mid b$ khi và chỉ khi $-a \mid b$, khi và chỉ khi $a \mid -b$. Vậy dấu không ảnh hưởng đến tính chia hết, và ta thường có thể giả sử $a, b \geq 0$.

Các số nguyên chẵn ở Chương 3 (@def:even) là các bội của 2. Các ước của 12 là $\pm 1, \pm 2, \pm 3, \pm 4, \pm 6$ và $\pm 12$, tất cả mười hai ước, và các ước dương chính là các cỡ túi của người thợ làm bánh.

::: pitfall pit:div-bar-not-slash
Ký hiệu $a \mid b$ là một mệnh đề, đúng hoặc sai. Phân số $a / b$ là một số. Vậy $3 \mid 12$ đúng, $12 \mid 3$ sai, và $12 / 3 = 4$. Đừng viết “$3 \mid 12 = 4$”, vì cách viết đó trộn lẫn hai thứ. Hãy để ý thứ tự: trong $a \mid b$, ước đứng trước, còn trong $b / a$ nó đứng sau. Cũng hãy để ý rằng “$a \mid b$” có nghĩa khi $a = 0$, còn “$b / 0$” thì không.
:::

## Các quy tắc chia hết

Ta chứng minh các quy tắc từ định nghĩa. Mọi chứng minh đều theo một khuôn mẫu: viết mỗi giả thiết $a \mid b$ thành một đẳng thức $b = ak$ và đặt tên cho $k$, tính toán, rồi tìm số nguyên mà kết luận cần.

::: proposition prop:divides-rules (Các quy tắc chia hết)
Với mọi số nguyên $a$, $b$, $c$, $x$ và $y$:

1. $a \mid a$;
2. nếu $a \mid b$ và $b \mid c$ thì $a \mid c$;
3. nếu $a \mid b$ và $a \mid c$ thì $a \mid bx + cy$;
4. nếu $a \mid b$ và $b \neq 0$ thì $\lvert a \rvert \leq \lvert b \rvert$;
5. nếu $a \mid b$ và $b \mid a$ thì $a = b$ hoặc $a = -b$.
:::

::: proof
1. $a = a \cdot 1$.
2. Đặt $b = ak$ và $c = bl$ với các số nguyên $k$ và $l$. Khi đó $c = (ak)l = a(kl)$, và $kl$ là một số nguyên.
3. Đặt $b = ak$ và $c = al$. Khi đó $bx + cy = akx + aly = a(kx + ly)$, và $kx + ly$ là một số nguyên.
4. Đặt $b = ak$. Vì $b \neq 0$, nên cả $a \neq 0$ và $k \neq 0$, do đó $\lvert a \rvert > 0$ và $\lvert k \rvert \geq 1$. Nhân $1 \leq \lvert k \rvert$ với $\lvert a \rvert$ (@prop:int-order-rules, phần 3): $\lvert a \rvert \leq \lvert a \rvert \lvert k \rvert = \lvert b \rvert$.
5. Nếu $b = 0$ thì $a = bl = 0$ với một $l$ nào đó, nên $a = b$. Nếu $b \neq 0$ thì $a \neq 0$, vì $0$ chỉ chia hết $0$. Theo phần 4, $\lvert a \rvert \leq \lvert b \rvert$ và $\lvert b \rvert \leq \lvert a \rvert$. Vậy $\lvert a \rvert = \lvert b \rvert$, và $a = \pm b$.
:::

::: lean prop:divides-rules
:::

Phần 3 là quy tắc ta dùng nhiều nhất. Một biểu thức $bx + cy$ với các số nguyên $x$ và $y$ là một tổ hợp nguyên của $b$ và $c$, và quy tắc nói rằng: một ước chung của $b$ và $c$ chia hết mọi tổ hợp nguyên của chúng. Hai trường hợp riêng là $a \mid b + c$ và $a \mid b - c$. Phần 4 nói rằng một số nguyên khác 0 chỉ có hữu hạn ước, tất cả đều nằm giữa $-\lvert b \rvert$ và $\lvert b \rvert$. Trên các số nguyên dương, các phần 1, 2 và 5 nói rằng quan hệ chia hết có tính phản xạ, bắc cầu và phản đối xứng: đó là thứ tự bộ phận ở @ex:rel-divides-order.

::: example ex:div-consecutive (Các số nguyên liên tiếp)
Cho $n$ là một số nguyên, và cho $d$ là một số nguyên dương với $d \mid n$ và $d \mid n + 1$. Theo phần 3 với $x = -1$ và $y = 1$, $d$ chia hết $(n + 1) - n = 1$. Theo phần 4, $d \leq 1$, nên $d = 1$. Hai số nguyên liên tiếp không có ước dương chung nào ngoài 1.
:::

::: example ex:div-combination (Một tổ hợp nguyên)
Giả sử $7 \mid 2n + 3$. Hỏi 7 có chia hết $5n + 4$ không? Hãy tìm một tổ hợp khử được $n$: $5(2n + 3) - 2(5n + 4) = 15 - 8 = 7$. Vậy $2(5n + 4) = 5(2n + 3) - 7$, và 7 chia hết vế phải theo phần 3. Vậy $7 \mid 2(5n + 4)$. Để kết luận $7 \mid 5n + 4$, ta cần giản ước thừa số 2. Bước đó cần một sự kiện về 7 và 2 mà ta chứng minh ở @sec:bezout (@lem:div-coprime-divides). Lúc này, hãy kiểm tra một trường hợp: $n = 2$ cho $2n + 3 = 7$ và $5n + 4 = 14$.
:::

::: example ex:div-not-rule (Một quy tắc sai)
Có đúng là nếu $a \mid bc$ thì $a \mid b$ hoặc $a \mid c$ không? Không: $6 \mid 4 \cdot 9 = 36$, nhưng $6 \nmid 4$ và $6 \nmid 9$. Chương 9 chứng minh rằng quy tắc này đúng khi $a$ là số nguyên tố. Một phản ví dụ là đủ để chỉ ra một quy tắc sai.
:::

::: check chk:div-divides
1. $-4 \mid 20$ có đúng không? $20 \mid -4$ có đúng không? $0 \mid 0$ có đúng không? Hãy nêu lý do cho mỗi câu trả lời.
2. Hãy liệt kê các ước dương của 18 và của 30, và các ước dương chung của chúng.
3. Hãy chứng minh rằng nếu $a \mid b$ thì $a^2 \mid b^2$.
4. Hãy tìm các số nguyên $a$, $b$ và $c$ với $a \mid b + c$, nhưng $a \nmid b$ và $a \nmid c$.
:::
