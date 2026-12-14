---
title: Hạng tử và hệ số
source: content/S11-expressions-and-equations/03-like-terms/01-terms-and-coefficients.md
source_hash: "bbfc3d42"
translator: agent
reviewed_by: ""
---

Leo lát sàn bằng 5 tấm ván hình vuông, mỗi tấm có cạnh $x$ đề-xi-mét. Bạn ấy cắt khỏi các tấm ván 3 dải, mỗi dải dài $x$ và rộng $1$, rồi thêm một mảnh nhỏ có diện tích 7 đề-xi-mét vuông. Diện tích mà bạn ấy lát được là $5x^2 - 3x + 7$ đề-xi-mét vuông. Biểu thức này có ba phần, và @fig:lik-terms đánh dấu chúng.

::: figure fig:lik-terms {fig=s11-lik-terms width=0.6}
Biểu thức $5x^2 - 3x + 7$ có ba hạng tử. Dấu đứng trước một hạng tử thuộc về hạng tử đó: hạng tử thứ hai là $-3x$, với hệ số $-3$. Hạng tử cuối cùng không có chữ.
:::

Ta có thể đọc mỗi dấu trừ là “cộng với số đối”: $5x^2 - 3x + 7 = 5x^2 + (-3x) + 7$. Khi đó biểu thức là tổng của ba phần, và mỗi phần có tên riêng.

::: definition def:lik-term (Hạng tử, hệ số, hạng tử tự do) {lean="none: words for the parts of an expression, not a statement"}
Khi một biểu thức được viết dưới dạng một tổng, mỗi phần được cộng là một **hạng tử**. Trong một hạng tử là một số nhân với các chữ, số đó là **hệ số** của hạng tử. Một hạng tử không có chữ là **hạng tử tự do**.
:::

::: example ex:lik-terms (Hạng tử và hệ số)
Gọi tên các hạng tử, các hệ số và hạng tử tự do.

- $4a + b - 9$ có các hạng tử $4a$, $b$ và $-9$. Hệ số của $4a$ là $4$. Hệ số của $b$ là $1$, vì $b = 1 \cdot b$. Hạng tử tự do là $-9$.
- $7 - x$ có các hạng tử $7$ và $-x$. Hệ số của $-x$ là $-1$, vì $-x = (-1) \cdot x$.
- $\frac{x}{2} + 3xy$ có các hạng tử $\frac{x}{2}$ và $3xy$. Hệ số của $\frac{x}{2}$ là $\frac{1}{2}$, vì $\frac{x}{2} = \frac{1}{2} \cdot x$. Hệ số của $3xy$ là $3$. Biểu thức không có hạng tử tự do, nên ta có thể nói hạng tử tự do là $0$.
:::

Từ “hạng tử” dùng cho các phần của một tổng. Trong một tích, các phần là thừa số. Biểu thức $2 \cdot x \cdot y$ là một hạng tử với các thừa số $2$, $x$ và $y$; nó không có hạng tử nào khác. Biểu thức $3(x + 2)$ cũng là một hạng tử: nó là $3$ nhân với một dấu ngoặc. Bên trong dấu ngoặc có hai hạng tử, $x$ và $2$. Ở @sec:distributive-law, bạn học cách viết $3(x + 2)$ thành tổng của hai hạng tử.

::: pitfall pit:lik-sign-belongs (Dấu thuộc về hạng tử đứng sau nó)
Trong $7 - 3x$, hệ số của $x$ là $-3$, không phải $3$. Nếu bạn làm mất dấu, bạn làm mất nghĩa: với $x = 2$, biểu thức $7 - 3x$ bằng $1$, còn $7 + 3x$ bằng $13$. Khi bạn chuyển hoặc chép lại một hạng tử, hãy mang theo dấu của nó.
:::

::: check chk:lik-terms
1. Viết các hạng tử của $6m - 2n + 1$.
2. Hệ số của $y$ trong $8 - y$ là bao nhiêu?
3. Hạng tử tự do của $3x^2 + x$ là gì?
4. $5(a - b)$ có bao nhiêu hạng tử?
:::
