---
title: "Chuẩn, vết và biệt thức"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/index.md
source_hash: "9dd82515"
translator: agent
reviewed_by: ""
---

Các số $1$, $\theta$ và $\theta^2$ với $\theta = \sqrt[3]{10}$ là các số nguyên của trường $\mathbb{Q}(\theta)$. Có phải mọi số nguyên của trường này đều là một tổ hợp $r + s\theta + t\theta^2$ với $r, s, t$ trong $\mathbb{Z}$? Câu trả lời là không. Số $(1 + \theta + \theta^2)/3$ cũng là một số nguyên của trường, và nó nằm bên trong hộp có các cạnh $1$, $\theta$ và $\theta^2$ (@fig:nrmd-opening). Với $\sqrt[3]{2}$ câu trả lời cho cùng câu hỏi đó là có. Làm thế nào để phát hiện rằng còn thiếu một số nguyên, và làm thế nào để chứng minh rằng không thiếu số nào?

::: figure fig:nrmd-opening {fig=t2-nrmd-opening width=0.32}
Trường $\mathbb{Q}(\theta)$ với $\theta = \sqrt[3]{10}$, vẽ trong không gian bằng phép nhúng thực và phép nhúng phức của nó. Hộp lớn có các cạnh $1$, $\theta$ và $\theta^2$. Hộp tô đậm có các cạnh $1$, $\theta$ và $b = (1 + \theta + \theta^2)/3$. Nó có cùng đáy và một phần ba chiều cao, nên thể tích của nó bằng một phần ba.
:::

Câu trả lời của chương này là một số nguyên, đó là biệt thức. Sai khác một thừa số hằng, nó là bình phương của một thể tích, và có thể tính nó từ vết của các tích, chỉ với các số nguyên. Nếu một danh sách các số nguyên bỏ sót một phần của vành $\mathcal{O}_K$, thì một số chính phương lớn hơn $1$ chia hết biệt thức của danh sách. Vậy biệt thức cho biết phải tìm ở đâu, và phép tìm kiếm là hữu hạn. Ở cuối chương, ta có một cơ sở của $\mathcal{O}_K$ và một số $d_K$ thuộc về trường chứ không thuộc về cơ sở.

## Mục tiêu

Sau chương này, bạn có thể:

- viết chuẩn và vết của một trường số bằng các phép nhúng của nó, và tìm các phần tử khả nghịch của $\mathcal{O}_K$ từ chuẩn của chúng;
- tính biệt thức của một cơ sở theo ba cách: từ các vết, từ các phép nhúng, và từ đạo hàm của một đa thức;
- phát biểu hệ thức giữa biệt thức của một thứ tự, chỉ số của nó và biệt thức $d_K$ của trường, và dùng hệ thức đó để chứng minh rằng $\mathbb{Z}[a]$ là toàn bộ vành các số nguyên;
- tìm một cơ sở nguyên của một trường số cho trước, bằng tay với các trường nhỏ và bằng một chương trình với các trường khác;
- cho vành các số nguyên của mọi trường $\mathbb{Q}(\sqrt[3]{m})$ và của trường các căn bậc $p$ của đơn vị;
- chứng minh rằng $d_K$ có dấu $(-1)^{r_2}$ và bằng $0$ hoặc $1$ modulo $4$;
- tìm các số nguyên của trường hợp thành của hai trường có biệt thức nguyên tố cùng nhau.

## Kiến thức cần có

Từ Chương 1 bạn cần các [[number-field|trường số]] và [[ring-of-integers|vành các số nguyên]] của chúng, $n$ phép nhúng của một trường bậc $n$ vào $\mathbb{C}$, và các số $r_1$ và $r_2$. Bạn cũng cần định lý nói rằng $\mathcal{O}_K$ có một [[integral-basis|cơ sở nguyên]] gồm $n$ phần tử (@thm:nfld-integral-basis). Từ A5 bạn cần [[field-norm|chuẩn]] và [[field-trace|vết]] của một mở rộng trường (A5, @def:fext-norm-trace), và [[polynomial-discriminant|biệt thức của một đa thức]] (A5, @def:cgal-discriminant). @sec:nrmd-stickelberger, @sec:nrmd-composite và một bài tập dùng các [[galois-extension|mở rộng Galois]].

Từ A7 chỉ dùng Chương 5: các [[integral-element|phần tử nguyên]], dạng vết, và vành các số nguyên của các trường bậc hai (A7, @prop:intx-quadratic). Từ A4 bạn cần các [[eisenstein-criterion|đa thức Eisenstein]] (A4, @thm:irrt-eisenstein) và các cơ sở xếp chồng của một nhóm con của $\mathbb{Z}^n$ (A4, @prop:snf-stacked). Thể tích của một hộp, tức giá trị tuyệt đối của một [[determinant|định thức]], đến từ A1.
