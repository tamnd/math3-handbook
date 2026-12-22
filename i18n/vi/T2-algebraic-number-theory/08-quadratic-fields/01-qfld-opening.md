---
title: "Các số nguyên tố x² + ny²"
source: content/T2-algebraic-number-theory/08-quadratic-fields/01-qfld-opening.md
source_hash: "9c72fd5e"
translator: agent
reviewed_by: ""
---

Định lý Fermat nói những số nguyên tố nào là tổng của hai bình phương. Câu hỏi cho $x^2 + ny^2$ trông như một thay đổi nhỏ, nhưng với $n = 5$ thì có điều mới xảy ra.

## Hai dạng cho một trường

Cho $p$ là một số nguyên tố không chia hết $20$. Nếu $p = x^2 + 5y^2$ thì $p$ không chia hết $y$, và $-5 \equiv (x/y)^2 \pmod p$. Vậy $-5$ là một bình phương modulo $p$. Điều ngược lại không đúng. Ta có $2^2 \equiv -5 \pmod 3$ và $3^2 \equiv -5 \pmod 7$, nhưng $x^2 + 5y^2$ không bao giờ bằng $3$ hay $7$.

Các iđêan giải thích điều còn thiếu. Khi $-5$ là một bình phương modulo $p$ thì $(p) = \mathfrak{p}\mathfrak{p}'$ trong $\mathbb{Z}[\sqrt{-5}]$, với $\operatorname{N}\mathfrak{p} = p$. Nếu $\mathfrak{p}$ có một phần tử sinh $x + y\sqrt{-5}$ thì $p = x^2 + 5y^2$. Các số nguyên tố khác là những số mà $\mathfrak{p}$ không phải iđêan chính. Với chúng ta dùng việc $\operatorname{Cl}(\mathbb{Q}(\sqrt{-5}))$ có hai lớp (@prop:dede-class-z-sqrt-5). Iđêan $\mathfrak{p}_2 = \mathbb{Z}2 + \mathbb{Z}(1 + \sqrt{-5})$ nằm trong lớp kia. Vậy $\mathfrak{p}\mathfrak{p}_2 = (\xi)$ với một phần tử $\xi = 2x + (1 + \sqrt{-5})y$ của $\mathfrak{p}_2$, và
$$ 2p = \operatorname{N}(\xi) = (2x + y)^2 + 5y^2 = 4x^2 + 4xy + 6y^2 . $$
Do đó $p = 2x^2 + 2xy + 3y^2$. Đây là dạng thứ hai ở phần mở đầu. Nó là chuẩn trên iđêan $\mathfrak{p}_2$, chia cho chuẩn của $\mathfrak{p}_2$.

Vậy mỗi số nguyên tố $p \nmid 20$ mà $-5$ là một bình phương thì có đúng một trong hai dạng. Nó không thể có cả hai, vì $\mathfrak{p}$ hoặc là iđêan chính hoặc không, và phép tính có thể đọc ngược lại. Bước này là @lem:qfld-values ở dưới. Cùng lập luận đó cho mọi iđêan giải thích vì sao trong @fig:idfn-classes không số nào là chuẩn trong cả hai lớp, cho tới chặn ở đó.

## Một đồng dư thấy được gì

Hai loại số nguyên tố cũng khác nhau modulo $20$. Nếu $p = x^2 + 5y^2$ là lẻ thì một trong hai số $x$ và $y$ là chẵn, nên $p \equiv 1 \pmod 4$. Modulo $5$ ta có $p \equiv x^2 \equiv \pm 1$. Kết hợp lại, $p \equiv 1$ hoặc $9 \pmod{20}$. Nếu $p = 2x^2 + 2xy + 3y^2$ là lẻ thì $y$ lẻ, và
$$ 2p = (2x + y)^2 + 5y^2 \equiv 1 + 5 = 6 \pmod 8 , $$
nên $p \equiv 3 \pmod 4$. Modulo $5$ thì số $2p$ là một bình phương, nên $p \equiv \pm 2$. Kết hợp lại, $p \equiv 3$ hoặc $7 \pmod{20}$.

Vậy với $n = 5$, một đồng dư modulo $20$ quyết định giữa hai dạng. Với $n = 14$ thì điều này thất bại. Các số nguyên tố $23 = 3^2 + 14 \cdot 1^2$ và $79 = 2 \cdot 6^2 + 7 \cdot 1^2$ đều bằng $23$ modulo $56$. Số thứ nhất là $x^2 + 14y^2$ còn số thứ hai thì không. Chương này giải thích cả hai sự kiện.

Kế hoạch có ba bước. @sec:qfld-character trả lời câu hỏi $p$ có phân rã hay không, bằng một đặc trưng modulo $\lvert d \rvert$. @sec:qfld-forms liệt kê các lớp iđêan dưới dạng các dạng rút gọn. @sec:qfld-genus tìm xem một đồng dư thấy được bao nhiêu của lớp. Câu trả lời là: lớp, sai khác các bình phương.

::: check chk:qfld-opening
1. Viết $61$ và $109$ dưới dạng $x^2 + 5y^2$, và $43$ và $67$ dưới dạng $2x^2 + 2xy + 3y^2$.
2. Các số nguyên tố $2$ và $5$ chia hết $20$. Chúng có dạng nào trong hai dạng?
3. Cho $p$ và $q$ là các số nguyên tố có dạng $2x^2 + 2xy + 3y^2$. Dùng các lớp iđêan để chứng tỏ rằng $pq = x^2 + 5y^2$ có nghiệm, và tìm một nghiệm với $p = 3$, $q = 7$.
:::
