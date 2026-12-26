---
title: "Các cận cho ta điều gì"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/08-dbak-uses.md
source_hash: "347fc22b"
translator: agent
reviewed_by: ""
---

Những câu hỏi nào khác trở thành các phép tính hữu hạn? Trong mỗi ví dụ của mục này, một nghiệm làm cho một dạng tuyến tính của các lôgarit nhỏ, và cận dưới giới hạn độ lớn của nghiệm. Các kết quả lớn được phát biểu mà không chứng minh, cùng với dạng tuyến tính mà mỗi kết quả dùng.

## Ước nguyên tố của các giá trị của đa thức

Các số $n = 1, 2, 3, 8$ có tính chất là $n(n + 1)$ chỉ có các ước nguyên tố $2$ và $3$. Còn số nào khác không?

::: proposition prop:dbak-smooth (Hai số kề nhau với các ước nguyên tố nhỏ) {lean="none: rests on the stated quantitative theorem"}
Ta giả thiết @thm:dbak-quantitative. Cho $p_1, \dots, p_s$ là các số nguyên tố. Chỉ có hữu hạn $n \geq 1$ sao cho mọi ước nguyên tố của $n(n + 1)$ nằm trong các số đó, và chúng bị chặn bởi một số có thể tính được.
:::

::: proof
Cho $n \geq 2$. Ta có $\frac{n+1}n = p_1^{b_1}\cdots p_s^{b_s}$ với các số nguyên $b_i$. Vì $p_i^{\lvert b_i\rvert} \leq n + 1$, ta được $\lvert b_i\rvert \leq B$ với $B = 2\log(n + 1)$, và $B \geq 2$. Cho $\Lambda = b_1\log p_1 + \dots + b_s\log p_s = \log(1 + \frac1n)$. Khi đó $0 < \Lambda < \frac1n$. Theo @eq:dbak-quantitative, $\frac1n > B^{-C}$, nên $\log n < C\log(2\log(n + 1))$. Điều này sai với mọi $n$ lớn hơn một cận chỉ phụ thuộc vào $C$.
:::

Đây là một trường hợp của một sự kiện tổng quát.

::: theorem thm:dbak-largest-prime (Shorey và Tijdeman, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Cho $f \in \mathbb{Z}[x]$ có ít nhất hai nghiệm phức khác nhau. Có các số $c > 0$ và $n_0$ tính được, chỉ phụ thuộc vào $f$, sao cho với mỗi số nguyên $n \geq n_0$, ước nguyên tố lớn nhất của $f(n)$ ít nhất bằng $c\log\log n$.
:::

Kết quả này lấy từ [@shoreytijdeman1976]. Phải loại trừ một đa thức như $x^2$, vì giá trị của nó tại một lũy thừa của $2$ lại là một lũy thừa của $2$.

## Một số mũ nhỏ hơn bậc

Định lý Liouville (@thm:aclo-liouville) cho $\lvert\alpha - \frac pq\rvert > cq^{-d}$ với một số đại số $\alpha$ bậc $d \geq 2$, và có thể tính được $c$. Số mũ có thể nhỏ hơn không, với một hằng số vẫn tính được? Các dạng tuyến tính của các lôgarit cho điều này với $d \geq 3$. Có các số $c > 0$ và $\kappa < d$ tính được, phụ thuộc vào $\alpha$, với $\lvert\alpha - \frac pq\rvert > cq^{-\kappa}$ với mọi phân số. Con đường đi qua phương trình $F(x, y) = m$ với một dạng $F$ bậc $d$. Ta so sánh hai nhân tử tuyến tính của nó, và thương của chúng là một số cố định nhân với một tích các lũy thừa của những phần tử khả nghịch. Lôgarit của tích này là dạng tuyến tính. Chương 10 làm điều này trong Mục 10.2. Định lý của Chương 9 có số mũ tốt nhất, nhưng không có hằng số.

## Số lớp bằng một

::: remark rem:dbak-class-number-one (Chín trường)
Có đúng chín trường bậc hai ảo có số lớp bằng một (@thm:qfld-class-number-one, phát biểu mà không chứng minh). Năm 1948, Gelfond và Linnik thấy rằng một cận dưới tính được cho một dạng của ba lôgarit sẽ chỉ để lại hữu hạn trường. Vì vậy bài báo năm 1966 của Baker cho một lời giải. Chứng minh năm 1967 của Stark [@stark1967] dùng một cách khác, và chứng minh đầu tiên là của Heegner [@heegner1952]. Năm 1971, Baker chỉ dùng hai lôgarit [@masser2021]. Nếu $\mathbb{Q}(\sqrt{-D})$ có số lớp bằng một và $D$ lớn, thì một công thức giải tích cho
$$ \Bigl\lvert h_D\log\frac{5 + \sqrt{21}}2 - \frac{32}{21}\pi\sqrt D\Bigr\rvert < e^{-\pi\sqrt D/100} , $$ {#eq:dbak-class-number}
trong đó số nguyên $h_D$ là số lớp của $\mathbb{Q}(\sqrt{-21D})$. Vì $\pi = -i\log(-1)$, vế trái là một dạng tuyến tính của các lôgarit của $\frac{5+\sqrt{21}}2$ và $-1$ với các hệ số đại số. Nó khác $0$, theo định lý của Gelfond và Schneider. Một cận loại @eq:dbak-first-bound lớn hơn vế phải rất nhiều khi $D$ lớn. Vậy $D$ bị chặn.
:::

## Phương trình Catalan

Năm 1844, Catalan khẳng định rằng $8$ và $9$ là hai lũy thừa liên tiếp duy nhất [@catalan1844].

::: theorem thm:dbak-tijdeman (Tijdeman, phát biểu mà không chứng minh) {lean="none: not in the pinned Mathlib"}
Có một số $C$ tính được sao cho mọi số nguyên $x, y, p, q \geq 2$ với $x^p - y^q = 1$ đều nhỏ hơn $C$.
:::

Kết quả này lấy từ [@tijdeman1976]. Dạng tuyến tính nào được dùng? Chỉ cần xét các số nguyên tố $p \neq q$, và trường hợp chính là cả hai đều lẻ. Theo một định lý của Cassels, $p$ chia hết $y$ và $q$ chia hết $x$. Các số $x - 1$ và $\frac{x^p-1}{x-1}$ có tích $y^q$ và ước chung lớn nhất $p$, và $p^2$ không chia hết số thứ hai. Vậy $x - 1 = p^{q-1}r^q$ với một số nguyên $r$, và tương tự $y + 1 = q^{p-1}s^p$. Bây giờ $x^p$ và $y^q$ gần như bằng nhau, nên $(x - 1)^p$ và $(y + 1)^q$ gần nhau. Do đó
$$ \Lambda = p(q - 1)\log p - q(p - 1)\log q + pq\log\frac rs $$ {#eq:dbak-catalan}
nhỏ. Dạng này có ba lôgarit, các hệ số không quá $pq$, và chỉ có độ cao cuối cùng là không nhỏ. Các cận dưới cho những dạng loại này chặn $p$ và $q$, và với $p$ và $q$ cố định, một định lý khác của Baker chặn $x$ và $y$. Mihăilescu chứng minh trọn vẹn khẳng định của Catalan năm 2004 bằng các trường chia đường tròn [@mihailescu2004]. Một bản thảo của OpenAI, đề ngày 14 tháng 12 năm 2026, tuyên bố điều tương tự cho các số hữu tỉ khác 0: hai lũy thừa mang dấu cộng hoặc trừ, với số mũ nguyên ít nhất là 2 và không cùng bằng 2, chỉ có tổng bằng 1 khi đó là $9 - 8 = 1$ [@openai2026db]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó.

::: check chk:dbak-uses
1. Tìm mọi $n \leq 100$ sao cho $n(n + 1)$ chỉ có các ước nguyên tố $2$ và $3$.
2. Vì sao @thm:dbak-largest-prime cần hai nghiệm khác nhau?
3. Với $3^2 - 2^3 = 1$, các số nguyên tố là $p = 2$ và $q = 3$. Tính chia hết nào trong hai tính chia hết của Cassels đúng ở đây?
:::
