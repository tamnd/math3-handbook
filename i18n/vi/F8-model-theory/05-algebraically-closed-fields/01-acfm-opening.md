---
title: "Một câu hỏi, mọi trường"
source: content/F8-model-theory/05-algebraically-closed-fields/01-acfm-opening.md
source_hash: "17c45f13"
translator: agent
reviewed_by: ""
---

Khi nào hai đa thức bậc hai monic có một nghiệm chung? Câu trả lời là một phương trình đa thức theo bốn hệ số. Mục này tìm phương trình ấy bằng tay, rồi xét xem những câu hỏi nào khác có câu trả lời thuộc loại này.

## Ngôn ngữ

Ta làm việc trong ngôn ngữ $\mathcal{L}_{\mathrm{ring}} = \{0, 1, +, -, \cdot\}$ của F2, trong đó $-$ là phép toán một ngôi. Một trường là một mô hình của các tiên đề trường $F$. Câu $\alpha_n$ nói rằng mỗi đa thức monic bậc $n$ có một nghiệm, và $\chi_n$ nói rằng $1 + \dots + 1 = 0$ với $n$ số hạng. Như trong F2 và Chương 1, $\operatorname{ACF}$ là lý thuyết các trường đóng đại số, tức là tập các hệ quả của $F \cup \{\alpha_n : n \geq 1\}$. Với một số nguyên tố $p$, lý thuyết $\operatorname{ACF}_p$ thêm $\chi_p$, và $\operatorname{ACF}_0$ thêm $\neg \chi_n$ với mọi $n \geq 1$. Lý thuyết $\operatorname{ACF}$ không đầy đủ, vì cả $\chi_2$ lẫn $\neg \chi_2$ đều không phải là hệ quả của lý thuyết này.

Một cấu trúc con của một trường chứa $0$ và $1$ và đóng đối với $+$, $-$ và $\cdot$. Vậy cấu trúc con ấy là một vành con, và một vành con của một trường là một miền nguyên. Với một trường $K$, ta viết $\overline{K}$ cho một bao đóng đại số, như trong A5, và $\mathbb{F}_p$ cho trường có $p$ phần tử.

Trong mỗi trường, một *hạng thức* $t(x, y)$ với các biến $x$ và $y$ nhận giá trị của một đa thức theo $x$ có các hệ số là đa thức theo $y$ với hệ số nguyên. Vậy trong mỗi trường, một công thức nguyên tử $t_1 = t_2$ tương đương với $g(x, y) = 0$, trong đó $g = t_1 - t_2$ thuộc $\mathbb{Z}[y][x]$. Từ đây về sau, ta dùng điều này mà không nhắc lại.

## Hai đa thức bậc hai

Cho $f = x^2 + ax + b$ và $g = x^2 + cx + d$ với các hệ số trong một trường $K$. Đặt
$$ R(a, b, c, d) = (b - d)^2 - (a - c)(bc - ad) . $$
Khai triển ra, ta được đa thức ở phần mở đầu,
$$ R = a^2 d - abc - acd + b^2 + bc^2 - 2bd + d^2 . $$

::: proposition prop:acfm-common-root (Nghiệm chung của hai đa thức bậc hai)
Cho $K$ là một trường và $a, b, c, d \in K$.

1. Nếu $f$ và $g$ có một nghiệm chung trong $K$, thì $R(a, b, c, d) = 0$.
2. Nếu $R(a, b, c, d) = 0$, thì $f$ và $g$ có một nghiệm chung trong $K$, hoặc $f = g$ và $f$ không có nghiệm trong $K$.
3. Nếu $K$ đóng đại số, thì $f$ và $g$ có một nghiệm chung trong $K$ khi và chỉ khi $R(a, b, c, d) = 0$.
:::

::: proof
Một nghiệm chung $r$ của $f$ và $g$ là một nghiệm của
$$ f - g = (a - c) x + (b - d) . $$
*Trường hợp $a \neq c$.* Khi đó $f - g$ có đúng một nghiệm, $r_0 = (d - b) / (a - c)$. Vậy $f$ và $g$ có một nghiệm chung khi và chỉ khi $f(r_0) = 0$. Ta tính
$$ (a - c)^2 f(r_0) = (d - b)^2 + a (d - b)(a - c) + b (a - c)^2 . $$
Hiệu giữa $R$ và vế phải là
$$ -(a - c) \bigl( bc - ad + a(d - b) + b(a - c) \bigr) = -(a - c) \cdot 0 = 0 . $$
Vậy $(a - c)^2 f(r_0) = R$, và vì $a - c \neq 0$, nghiệm chung tồn tại khi và chỉ khi $R = 0$.

*Trường hợp $a = c$ và $b \neq d$.* Khi đó $f - g$ là hằng số $b - d \neq 0$, nên không có nghiệm chung. Và $R = (b - d)^2 \neq 0$.

*Trường hợp $a = c$ và $b = d$.* Khi đó $f = g$ và $R = 0$. Một nghiệm chung là một nghiệm của $f$.

Ba trường hợp này cho ta phần 1 và phần 2. Trong một trường đóng đại số, đa thức $f$ của trường hợp cuối cùng có một nghiệm, và từ đó ta được phần 3.
:::

Chỉ trường hợp cuối cùng dùng giả thiết $K$ đóng đại số. Trong $\mathbb{R}$, các đa thức $f = g = x^2 + 1$ cho ta $R = 0$, nhưng chúng không có nghiệm chung trong $\mathbb{R}$.

::: example ex:acfm-resultant (Các đa thức ở phần mở đầu)
Lấy $a = -3$, $b = 2$, $c = -1$ và $d = -2$, nên $f = x^2 - 3x + 2$ và $g = x^2 - x - 2$. Khi đó $b - d = 4$, $a - c = -2$ và $bc - ad = -2 - 6 = -8$. Vậy
$$ R = 16 - (-2)(-8) = 16 - 16 = 0 . $$
Trường hợp $a \neq c$ của chứng minh cho ta nghiệm $r_0 = (d - b)/(a - c) = (-4)/(-2) = 2$. Quả thật $f = (x - 1)(x - 2)$ và $g = (x - 2)(x + 1)$.
:::

Đa thức $R$ là kết thức $\operatorname{Res}(f, g)$ của A5 (@def:splf-resultant). Nếu $\alpha_1$ và $\alpha_2$ là các nghiệm của $f$ trong $\overline{K}$, thì $\operatorname{Res}(f, g) = g(\alpha_1) g(\alpha_2)$, và A5 tính kết thức này như định thức của một ma trận $4 \times 4$. Khi khai triển định thức này, ta được $R$. Chứng minh của ta không cần đến các nghiệm, và phần 2 cho biết $R = 0$ có nghĩa gì trong một trường không đóng đại số.

## Câu hỏi tổng quát từ ví dụ

Công thức
$$ \exists x \, (x^2 + a x + b = 0 \wedge x^2 + c x + d = 0) $$
có một lượng từ. Phần 3 nói rằng trong mỗi trường đóng đại số, công thức này tương đương với công thức $R(a, b, c, d) = 0$, và công thức thứ hai không có lượng từ. Sự tương đương này không phụ thuộc vào trường hay đặc số của trường, vì $R$ có hệ số nguyên.

Trong trường $\mathbb{R}$, ý tưởng ấy đã thất bại ngay với một đa thức. Công thức $\exists x \, (x^2 + ax + b = 0)$ nói rằng $a^2 - 4b \geq 0$. Đây là một phát biểu về thứ tự. Trong ngôn ngữ $\mathcal{L}_{\mathrm{ring}}$, ta không thể diễn đạt phát biểu này bằng một công thức không có lượng từ, như Mục 4.1 đã chỉ ra. Chương 6 thêm thứ tự vào và xét các số thực.

Vậy ta đặt ra hai câu hỏi.

1. Có phải mỗi công thức về các trường đóng đại số đều tương đương với một công thức không có lượng từ, với cùng một câu trả lời cho mọi đặc số?
2. Từ một câu trả lời như vậy, ta suy ra được gì trong đại số?

Mục 5.2 trả lời “có” cho câu hỏi thứ nhất, và phần còn lại của chương trả lời câu hỏi thứ hai.

::: check chk:acfm-opening
1. Tính $R$ với $f = x^2 - 1$ và $g = x^2 + x$. Bạn tìm được nghiệm chung nào?
2. Trong $\mathbb{Q}$, tìm $f$ và $g$ sao cho $R = 0$ và không có nghiệm chung nào trong $\mathbb{Q}$.
3. Vì sao công thức $R(a, b, c, d) = 0$ là một công thức của $\mathcal{L}_{\mathrm{ring}}$, mặc dù $R$ có hệ số $-2$?
:::
