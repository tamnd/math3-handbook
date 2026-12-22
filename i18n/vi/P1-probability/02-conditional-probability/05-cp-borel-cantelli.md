---
title: Các bổ đề của Borel và Cantelli
source: content/P1-probability/02-conditional-probability/05-cp-borel-cantelli.md
source_hash: "6aa91d29"
translator: agent
reviewed_by: ""
---

Xét hai trò chơi với vô hạn lần tung. Trong trò chơi thứ nhất, lần tung thứ $n$ dùng một đồng xu ra mặt ngửa với xác suất $1/n^2$. Trong trò chơi thứ hai, lần tung thứ $n$ dùng một đồng xu với xác suất $1/n$. Các lần tung độc lập. Trong cả hai trò chơi, khả năng ra mặt ngửa dần tới $0$. Mặt ngửa có ngừng xuất hiện sau một thời gian không, hay chúng cứ xuất hiện mãi?

@fig:cp-borel-cantelli vẽ hai mươi lượt chơi của mỗi trò chơi, đến lần tung thứ 200. Trong trò chơi thứ nhất, mặt ngửa xuất hiện sớm rồi ngừng hẳn. Trong trò chơi thứ hai, mặt ngửa thưa dần nhưng không ngừng. Hai bổ đề của mục này chứng minh rằng điều đó xảy ra với xác suất 1. Sự khác biệt nằm ở hai chuỗi: $\sum 1/n^2$ hội tụ, còn $\sum 1/n$ phân kỳ (N1, Chương 4).

::: figure fig:cp-borel-cantelli {fig=p1-borel-cantelli width=1}
Hai mươi lượt chơi của mỗi trò chơi, mỗi lượt trên một hàng, với một chấm tại mỗi mặt ngửa trong 200 lần tung đầu. (a) $\mathbb{P}(\text{ngửa ở lần tung } n) = 1/n^2$: tổng các xác suất hữu hạn, và trong mỗi lượt, mặt ngửa ngừng xuất hiện sau vài lần tung. (b) $\mathbb{P}(\text{ngửa ở lần tung } n) = 1/n$: tổng vô hạn, và mặt ngửa cứ xuất hiện mãi.
:::

## Vô hạn lần {#sec:cp-infinitely-often}

Cho $A_1, A_2, \dots$ là các biến cố. Ta cần biến cố “vô hạn biến cố $A_n$ xảy ra”. Một kết cục $\omega$ nằm trong vô hạn tập $A_n$ khi và chỉ khi với mỗi $m$, nó nằm trong một tập $A_n$ nào đó với $n \ge m$: không có chỉ số $n$ cuối cùng nào với $\omega \in A_n$. Nhờ đó, lời nói được chuyển thành hợp và giao.

::: definition def:limsup-events (Giới hạn trên của dãy biến cố)
Cho $A_1, A_2, \dots$ là các biến cố. **Giới hạn trên của dãy biến cố** $A_n$ là
$$\limsup_{n \to \infty} A_n = \bigcap_{m=1}^{\infty} \bigcup_{n=m}^{\infty} A_n.$$
:::

::: lean def:limsup-events
:::

::: proposition prop:cp-limsup-infinitely-often (Giới hạn trên là “vô hạn lần”)
Một kết cục $\omega$ nằm trong $\limsup_n A_n$ khi và chỉ khi $\omega \in A_n$ với vô hạn chỉ số $n$. Vì vậy ta đọc $\limsup_n A_n$ là “$A_n$ xảy ra vô hạn lần”.
:::

::: proof
Nếu $\omega$ nằm trong $A_n$ với vô hạn chỉ số $n$, thì với mỗi $m$, một trong các chỉ số $n$ đó lớn hơn hoặc bằng $m$, nên $\omega \in \bigcup_{n \ge m} A_n$ với mọi $m$, và $\omega$ nằm trong giao. Nếu $\omega$ chỉ nằm trong $A_n$ với hữu hạn chỉ số $n$, gọi $N$ là một số lớn hơn mọi chỉ số đó. Khi đó $\omega \notin \bigcup_{n \ge N} A_n$, nên $\omega$ không nằm trong giao.
:::

::: lean prop:cp-limsup-infinitely-often
:::

Tập $\limsup A_n$ là một biến cố, vì một $\sigma$-đại số đóng với hợp đếm được và giao đếm được. Các hợp $U_m = \bigcup_{n \ge m} A_n$ co lại khi $m$ tăng, và giao của chúng là $\limsup A_n$. Do đó, theo tính liên tục từ trên của xác suất (Chương 1),
$$\mathbb{P}\big(\limsup_{n \to \infty} A_n\big) = \lim_{m \to \infty} \mathbb{P}(U_m).$$
Phần bù của $\limsup A_n$ là biến cố chỉ có hữu hạn biến cố $A_n$ xảy ra: $\bigcup_{m} \bigcap_{n \ge m} A_n^c$, “kể từ một chỉ số $m$ nào đó trở đi, không biến cố $A_n$ nào xảy ra”.

## Bổ đề thứ nhất {#sec:cp-first-lemma}

::: theorem thm:borel-cantelli-first (Bổ đề thứ nhất của Borel và Cantelli)
Cho $A_1, A_2, \dots$ là các biến cố với $\sum_{n=1}^{\infty} \mathbb{P}(A_n) < \infty$. Khi đó $\mathbb{P}(\limsup_n A_n) = 0$: với xác suất 1, chỉ có hữu hạn biến cố $A_n$ xảy ra.
:::

::: proof
Với mỗi $m$, biến cố $\limsup_n A_n$ nằm trong $U_m = \bigcup_{n \ge m} A_n$. Theo tính đơn điệu và cận hợp cho một họ đếm được các biến cố (Chương 1),
$$\mathbb{P}\big(\limsup_n A_n\big) \le \mathbb{P}(U_m) \le \sum_{n=m}^{\infty} \mathbb{P}(A_n).$$
Vế phải là phần dư của một chuỗi hội tụ, nên nó dần tới $0$ khi $m \to \infty$ (N1, Chương 4). Vế trái không phụ thuộc vào $m$, nên nó bằng $0$.
:::

::: lean thm:borel-cantelli-first
:::

Bổ đề thứ nhất không cần tính độc lập. Trong trò chơi thứ nhất, $\sum 1/n^2 = \pi^2/6$ hữu hạn, nên với xác suất 1 chỉ có hữu hạn mặt ngửa xuất hiện.

::: example ex:cp-long-runs (Những loạt mặt ngửa dài)
Tung một đồng xu cân đối mãi mãi. Gọi $A_n$ là biến cố “$n$ lần tung $n, n+1, \dots, 2n-1$ đều ra mặt ngửa”. Khi đó $\mathbb{P}(A_n) = 2^{-n}$, và $\sum 2^{-n} = 1$. Theo bổ đề thứ nhất, với xác suất 1 chỉ có hữu hạn biến cố $A_n$ xảy ra. Các đoạn lần tung chồng lên nhau, nên các biến cố không độc lập, và bổ đề không đòi hỏi chúng độc lập.
:::

## Bổ đề thứ hai {#sec:cp-second-lemma}

Nếu không có tính độc lập, mệnh đề đảo của bổ đề thứ nhất sai. Lấy một biến cố $A$ với $\mathbb{P}(A) = 1/2$ và đặt $A_n = A$ với mọi $n$. Khi đó $\sum \mathbb{P}(A_n) = \infty$, nhưng $\limsup A_n = A$ có xác suất $1/2$, không phải $1$. Khi có tính độc lập, mệnh đề đảo đúng. Trong chứng minh, ta dùng bất đẳng thức
$$1 - x \le e^{-x} \quad \text{với mọi số thực } x.$$
Để chứng minh nó, đặt $g(x) = e^{-x} - 1 + x$. Khi đó $g(0) = 0$ và $g'(x) = 1 - e^{-x}$, đạo hàm này âm với $x < 0$ và dương với $x > 0$. Vậy $g$ giảm xuống giá trị $0$ tại $x = 0$ rồi tăng sau đó, và $g(x) \ge 0$ với mọi $x$.

::: theorem thm:borel-cantelli-second (Bổ đề thứ hai của Borel và Cantelli)
Cho $A_1, A_2, \dots$ là các biến cố độc lập toàn phần với $\sum_{n=1}^{\infty} \mathbb{P}(A_n) = \infty$. Khi đó $\mathbb{P}(\limsup_n A_n) = 1$: với xác suất 1, có vô hạn biến cố $A_n$ xảy ra.
:::

::: proof
Ta chứng minh rằng phần bù $\bigcup_{m} \bigcap_{n \ge m} A_n^c$ có xác suất $0$. Theo cận hợp, chỉ cần chứng minh $\mathbb{P}\big(\bigcap_{n \ge m} A_n^c\big) = 0$ với mỗi $m$.

Cố định $m$, và cho $N \ge m$. Theo @prop:cp-independent-complements, các biến cố $A_n^c$ độc lập toàn phần, nên
$$\mathbb{P}\Big(\bigcap_{n=m}^{N} A_n^c\Big) = \prod_{n=m}^{N} \big(1 - \mathbb{P}(A_n)\big) \le \prod_{n=m}^{N} e^{-\mathbb{P}(A_n)} = \exp\Big(-\sum_{n=m}^{N} \mathbb{P}(A_n)\Big).$$
Chuỗi phân kỳ, nên các tổng riêng của nó từ $m$ đến $N$ dần tới $\infty$ khi $N \to \infty$, và vế phải dần tới $0$. Các biến cố $\bigcap_{n=m}^{N} A_n^c$ co lại khi $N$ tăng, và giao của chúng là $\bigcap_{n \ge m} A_n^c$. Theo tính liên tục từ trên của xác suất, $\mathbb{P}\big(\bigcap_{n \ge m} A_n^c\big) = \lim_{N} \mathbb{P}\big(\bigcap_{n=m}^{N} A_n^c\big) = 0$.
:::

::: lean thm:borel-cantelli-second
:::

Trong trò chơi thứ hai, các lần tung độc lập và $\sum 1/n = \infty$, nên với xác suất 1 có vô hạn mặt ngửa xuất hiện. Gộp hai bổ đề lại, ta được một quy tắc rõ ràng cho các biến cố độc lập: vô hạn biến cố trong số đó xảy ra với xác suất $0$ hoặc $1$, tùy theo $\sum \mathbb{P}(A_n)$ hữu hạn hay vô hạn.

::: example ex:cp-monkey (Con khỉ gõ bàn phím)
Một con khỉ gõ mãi mãi trên một bàn phím có 26 phím. Mỗi lần gõ trúng mỗi phím với xác suất $1/26$, độc lập với các lần gõ khác. Từ MATH có xuất hiện trong văn bản không, và xuất hiện bao nhiêu lần?

Cắt văn bản thành các khối bốn chữ cái: các chữ cái 1 đến 4, các chữ cái 5 đến 8, và cứ thế tiếp tục. Gọi $A_k$ là biến cố “khối thứ $k$ là từ MATH”. Các khối dùng những tập lần gõ rời nhau, nên các biến cố $A_k$ độc lập toàn phần (ta chứng minh điều này trong @exr:cp-blocks), và $\mathbb{P}(A_k) = 26^{-4} = 1/456976$ với mọi $k$. Tổng của các số dương bằng nhau này là vô hạn. Theo bổ đề thứ hai, với xác suất 1 từ MATH lấp đầy vô hạn khối. @fig:cp-infinite-monkey vẽ cách cắt thành các khối. Từ này cũng có thể xuất hiện vắt qua hai khối; những vị trí thêm đó chỉ làm số lần xuất hiện tăng lên.
:::

::: figure fig:cp-infinite-monkey {fig=p1-infinite-monkey width=1}
Một văn bản ngẫu nhiên được cắt thành các khối bốn chữ cái. Các biến cố “khối thứ $k$ là từ MATH” dùng những chữ cái rời nhau, nên chúng độc lập, mỗi biến cố có xác suất $26^{-4}$. Tổng các xác suất của chúng là vô hạn, và bổ đề thứ hai nói rằng MATH lấp đầy vô hạn khối.
:::

Lập luận này dùng được cho mọi từ hữu hạn, chẳng hạn toàn bộ văn bản của một cuốn sách, miễn là các lần gõ phím độc lập và mỗi phím có xác suất dương. Thời gian chờ rất dài. Với MATH, nó vào khoảng $26^4$, gần nửa triệu chữ cái; với một cuốn sách, nó dài hơn tuổi của vũ trụ rất nhiều. Nhưng với xác suất 1, từ đó sẽ xuất hiện, và xuất hiện lại.

::: pitfall
Bổ đề thứ hai cần tính độc lập. Một lỗi thường gặp là áp dụng nó cho các biến cố không độc lập, chẳng hạn $A_n = \{U < 1/n\}$ với một điểm đều $U$ trong $[0, 1]$. Ở đây $\sum \mathbb{P}(A_n) = \sum 1/n = \infty$, nhưng một kết cục với $U > 0$ chỉ nằm trong hữu hạn tập $A_n$, và $\mathbb{P}(U = 0) = 0$. Vậy $\mathbb{P}(\limsup A_n) = 0$.
:::

::: check chk:cp-borel-cantelli
1. Các biến cố độc lập có $\mathbb{P}(A_n) = 1/n^{3/2}$. Có vô hạn biến cố trong số đó xảy ra không?
2. Các biến cố độc lập có $\mathbb{P}(A_n) = 1/\sqrt{n}$. Có vô hạn biến cố trong số đó xảy ra không? Nếu các biến cố không độc lập thì sao?
3. Viết biến cố “mọi biến cố $A_n$ đều xảy ra, trừ hữu hạn biến cố” bằng hợp và giao.
:::
