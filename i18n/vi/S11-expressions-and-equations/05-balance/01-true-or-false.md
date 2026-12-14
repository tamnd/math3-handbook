---
title: Đúng hay sai
source: content/S11-expressions-and-equations/05-balance/01-true-or-false.md
source_hash: "b1c02224"
translator: agent
reviewed_by: ""
---

Hãy đọc ba câu sau và quyết định mỗi câu có đúng không.

- $7 + 5 = 12$. Câu này đúng.
- $3 \cdot 4 = 13$. Câu này sai, vì $3 \cdot 4$ bằng $12$.
- $2x + 1 = 7$. Ta chưa thể nói được. Điều đó phụ thuộc vào số $x$.

Câu thứ ba đúng với một số giá trị và sai với những giá trị khác. @fig:bal-true-table thử các số từ $0$ đến $5$. Với mỗi số, ta tính [[value-of-expression|giá trị]] của vế trái, $2x + 1$, và so sánh với vế phải, $7$. Hai vế bằng nhau chỉ ở một cột: $x = 3$.

::: figure fig:bal-true-table {fig=s11-bal-true-table width=0.75}
Hai vế của $2x + 1 = 7$ từ $x = 0$ đến $5$. Câu này đúng ở cột tô đậm, $x = 3$, nơi cả hai vế đều bằng $7$. Ở mọi cột khác, câu này sai.
:::

## Phương trình và nghiệm

::: definition def:bal-equation (Phương trình, ẩn và nghiệm)
Một **phương trình** là một câu nói rằng hai [[expression|biểu thức]] có cùng giá trị. Một chữ trong phương trình mà ta muốn tìm số của nó là một **ẩn**. Một số là một **nghiệm** của phương trình nếu câu đó đúng khi bạn thay số ấy vào ẩn.
:::

::: lean def:bal-equation
:::

Như vậy $3$ là một nghiệm của $2x + 1 = 7$, còn $4$ thì không. Ta cũng nói rằng $3$ **thỏa mãn** phương trình. Giải một phương trình là tìm tất cả các nghiệm của nó.

Khi hai số không bằng nhau, ta viết dấu $\ne$ và đọc là “khác” hoặc “không bằng”. Chẳng hạn, $3 \cdot 4 \ne 13$, và với $x = 4$ hai vế của $2x + 1 = 7$ cho $9 \ne 7$.

::: example ex:bal-equations (Phương trình)
Mỗi dòng là một phương trình với ẩn $x$.

- $x + 4 = 9$. Số $5$ là một nghiệm, vì $5 + 4 = 9$ đúng. Số $4$ không phải là nghiệm, vì $4 + 4 = 8 \ne 9$.
- $10 = 2x$. Số $5$ là một nghiệm. Ẩn có thể nằm ở vế phải của phương trình.
- $x^2 = 9$. Số $3$ là một nghiệm, và $-3$ cũng vậy, vì $(-3)^2 = 9$.
:::

Dòng $2x + 1$ không phải là phương trình. Nó không có dấu “$=$”, nên nó không nói điều gì có thể đúng hay sai. Nó là một biểu thức: một công thức để tạo ra một số. Một phương trình đặt hai biểu thức cạnh nhau và khẳng định rằng giá trị của chúng bằng nhau.

## Thử một số

Để thử xem một số có phải là nghiệm không, hãy tính riêng từng vế, rồi so sánh. Đừng viết hai vế trong cùng một chuỗi.

::: example ex:bal-test (Số này có phải là nghiệm không?)
$4$ có phải là nghiệm của $3x - 2 = x + 6$ không? Còn $3$ thì sao?

Bước 1. Thay $4$ vào vế trái: $3 \cdot (4) - 2 = 10$.

Bước 2. Thay $4$ vào vế phải: $(4) + 6 = 10$.

Bước 3. So sánh: $10 = 10$, nên $4$ là một nghiệm.

Với $3$: vế trái bằng $3 \cdot 3 - 2 = 7$ và vế phải bằng $3 + 6 = 9$. Vì $7 \ne 9$, số $3$ không phải là nghiệm.
:::

## Dấu “=” nói gì

Dấu “$=$” giữa hai biểu thức nói đúng một điều: chúng có cùng giá trị. Đó là một khẳng định có thể đúng hoặc sai. Nó không phải là một lệnh tính toán, và nó không chỉ từ một câu hỏi sang một đáp số.

@fig:bal-equals-chain đọc một chuỗi mà nhiều người học viết để tính $3 + 4 + 2$. Mỗi dấu “$=$” so sánh hai biểu thức ở hai bên của nó. Dấu thứ nhất khẳng định rằng $3 + 4$ và $7 + 2$ bằng nhau, và điều đó sai. Hai dòng viết đúng điều người học muốn nói, và mỗi dấu trong đó đều đúng.

::: figure fig:bal-equals-chain {fig=s11-bal-equals-chain width=0.7}
Dưới mỗi biểu thức là giá trị của nó, và dưới mỗi dấu “$=$” là kết luận các giá trị hai bên có bằng nhau không. Khi viết trên một dòng, dấu thứ nhất sai: $7 \ne 9$. Khi viết thành hai dòng, mọi dấu đều đúng.
:::

::: pitfall pit:bal-answer-is (Dấu “=” không có nghĩa là “kết quả là”)
Nếu bạn đọc “$=$” thành “kết quả là”, bạn sẽ mắc ba loại lỗi. Bạn viết những chuỗi như $3 + 4 = 7 + 2 = 9$, trong đó có một dấu sai. Bạn nghĩ rằng $8 = 3 + 5$ bị viết ngược, nhưng nó đúng: cả hai vế đều bằng $8$. Và bạn điền $12$, “kết quả” của $8 + 4$, vào ô trống trong $8 + 4 = \square + 5$. Ô trống cần số $7$, vì khi đó cả hai vế đều bằng $12$. Hãy đọc mỗi dấu “$=$” là “có cùng giá trị với”, và kiểm tra rằng hai vế bằng nhau.
:::

::: check chk:bal-true-false
1. Câu $15 - 6 = 3 \cdot 3$ có đúng không?
2. $2$ có phải là nghiệm của $5x - 3 = 2x + 3$ không? Còn $1$ thì sao?
3. Số nào điền vào ô trống: $6 + 9 = \square + 10$?
4. $x^2 + 1$ có phải là phương trình không?
:::
