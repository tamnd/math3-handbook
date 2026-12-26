---
title: Ứng dụng
source: content/T1-elementary-number-theory/04-reciprocity/07-rcp-applications.md
source_hash: "90bac125"
translator: agent
reviewed_by: ""
---

Nhiều câu hỏi về số nguyên tố hỏi số nguyên tố nào chia hết các giá trị của một đa thức. Với các đa thức bậc hai, luật thuận nghịch trả lời chúng bằng một đồng dư.

## Ước nguyên tố của các đa thức bậc hai

::: proposition prop:rcp-primes-n2-plus-1 (Ước nguyên tố của n² + 1, n² − 2 và n² + n + 1) {lean="none: thư viện này chỉ có phần về n² + 1, chưa có hai phần còn lại"}
Cho $p$ là một số nguyên tố lẻ.

1. $p$ chia hết $n^2 + 1$ với một số nguyên $n$ nào đó khi và chỉ khi $p \equiv 1 \pmod 4$.
2. $p$ chia hết $n^2 - 2$ với một $n$ nào đó khi và chỉ khi $p \equiv \pm 1 \pmod 8$.
3. $p$ chia hết $n^2 + n + 1$ với một $n$ nào đó khi và chỉ khi $p = 3$ hoặc $p \equiv 1 \pmod 3$.
:::

::: proof
Phần 1 và 2 phát biểu lại @thm:qres-supplements: $p \mid n^2 - a$ với một $n$ nào đó khi và chỉ khi $\left(\frac{a}{p}\right) \neq -1$. Với phần 3, $3 \mid 1^2 + 1 + 1$. Với $p > 3$, $4(n^2 + n + 1) = (2n + 1)^2 + 3$, và $2n + 1$ chạy qua mọi lớp modulo $p$ khi $n$ chạy qua mọi lớp. Vậy $p$ chia hết một giá trị khi và chỉ khi $\left(\frac{-3}{p}\right) = 1$. Theo dạng ngắn của luật, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, và ký hiệu này bằng 1 khi và chỉ khi $p \equiv 1 \pmod 3$.
:::

Vậy các số $n^2 + n + 1$, tức là $3, 7, 13, 21, 31, 43, 57, 73, 91, \dots$, chỉ có các thừa số nguyên tố là 3 và các số nguyên tố $\equiv 1 \pmod 3$: $21 = 3 \cdot 7$, $57 = 3 \cdot 19$, $91 = 7 \cdot 13$. Lập luận của Euclid khi đó cho vô hạn số nguyên tố $\equiv 1 \pmod 3$: một thừa số nguyên tố của $(3P)^2 + 3P + 1$, với $P$ là tích các số nguyên tố như vậy đã biết, là một số nguyên tố mới.

Theo @sec:rcp-statement, điều tương tự đúng với mọi $x^2 - a$: việc $p \nmid 2a$ có chia hết một giá trị hay không chỉ phụ thuộc vào $p$ modulo $4|a|$. Với một đa thức bậc 3 trở lên, nói chung không có quy tắc như vậy. Ví dụ, không có điều kiện đồng dư nào trên $p$ quyết định được $x^3 \equiv 2 \pmod p$ có ba nghiệm hay không. Gauss phát hiện rằng với $p \equiv 1 \pmod 3$, điều này xảy ra khi và chỉ khi $p = a^2 + 27 b^2$. Những câu hỏi loại này dẫn đến lý thuyết trường lớp.

## Số nguyên tố có dạng x² + 3y²

Fermat khẳng định rằng các số nguyên tố lẻ có dạng $x^2 + y^2$ là các số $\equiv 1 \pmod 4$, và Chương 6 chứng minh điều đó. Ông cũng đưa ra các khẳng định tương tự cho $x^2 + 2y^2$ và $x^2 + 3y^2$. Với dạng thứ hai, một số nguyên tố $p$ có dạng $x^2 + 3y^2$ khi và chỉ khi $p = 3$ hoặc $p \equiv 1 \pmod 3$. Một chiều suy ra từ luật.

Cho $p = x^2 + 3y^2$ với $p \neq 3$. Nếu $p \mid y$, thì $p \mid x$, và $p^2$ chia hết $x^2 + 3y^2 = p$, điều này sai. Vậy $y$ là phần tử khả nghịch modulo $p$, và $(x y^{-1})^2 \equiv -3$. Do đó $\left(\frac{-3}{p}\right) = 1$, và $p \equiv 1 \pmod 3$ theo phần 3 ở trên. Với chiều ngược lại, một căn bậc hai của $-3$ modulo $p$ và bổ đề Thue cho $x^2 + 3y^2 = p$ bằng phương pháp của Chương 6. Ví dụ, $7 = 2^2 + 3$, $13 = 1 + 3 \cdot 2^2$, $19 = 4^2 + 3$ và $31 = 2^2 + 3 \cdot 3^2$.

## Phép thử Pépin

Các số Fermat $F_m = 2^{2^m} + 1$ là $3, 5, 17, 257, 65537$ với $m = 0, \dots, 4$, đều là số nguyên tố, và Fermat tin rằng mọi số Fermat đều nguyên tố. Euler tìm ra $F_5 = 641 \cdot 6700417$. Năm 1877, Pépin đưa ra một phép thử chỉ cần một lũy thừa [@pepin1877].

Cho $m \geq 1$ và giả sử $F = F_m$ là số nguyên tố. Khi đó $F \equiv 1 \pmod 4$, và $F \equiv 2 \pmod 3$, vì $2^{2^m} = 4^{2^{m-1}} \equiv 1 \pmod 3$. Theo luật, $\left(\frac{3}{F}\right) = \left(\frac{F}{3}\right) = \left(\frac{2}{3}\right) = -1$, và tiêu chuẩn Euler cho
$$
3^{(F-1)/2} \equiv -1 \pmod F.
$$
Chương 11 chứng minh chiều ngược lại: nếu đồng dư này đúng, thì $F$ là số nguyên tố. Vậy một lũy thừa, gồm $2^m - 1$ lần bình phương 3 modulo $F$, quyết định $F_m$ có nguyên tố hay không. Selfridge và Hurwitz dùng phép thử này để chứng minh rằng $F_{14}$ là hợp số vào đầu những năm 1960, và mãi đến năm 2010 người ta mới tìm được một thừa số của nó. Phép thử này vẫn được dùng cho các số Fermat chưa có thừa số nào được biết.

::: check chk:rcp-applications
1. Những số nguyên tố lẻ nào dưới 40 chia hết một giá trị nào đó của $n^2 + n + 1$?
2. Hãy viết 37 và 43 dưới dạng $x^2 + 3y^2$.
3. Hãy kiểm tra đồng dư Pépin với $F_1 = 5$ và $F_2 = 17$.
:::
