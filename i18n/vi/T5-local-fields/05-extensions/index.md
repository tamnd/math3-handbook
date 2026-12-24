---
title: "Mở rộng của các trường địa phương"
source: content/T5-local-fields/05-extensions/index.md
source_hash: "0bb200e7"
translator: agent
reviewed_by: ""
---

Đối với giá trị tuyệt đối $2$-adic, $\sqrt2$ có độ lớn bao nhiêu? Vì $\sqrt2 \cdot \sqrt2 = 2$ nên chỉ có một câu trả lời khả dĩ, $\lvert \sqrt2 \rvert = \lvert 2 \rvert^{1/2} = 2^{-1/2}$. Vậy $\sqrt2$ nằm giữa các mức của $\mathbb{Q}_2$. @fig:lext-opening cho thấy các mức của $\mathbb{Q}_2$ và của $\mathbb{Q}_2(\sqrt2)$.

::: figure fig:lext-opening {fig=t5-lext-opening width=0.95}
Các mức $v = 0, 1, 2, 3$ của $\mathbb{Q}_2$ và các mức $v = 0, \frac12, 1, \dots, 3$ của $\mathbb{Q}_2(\sqrt2)$, trong đó $\lvert x \rvert = 2^{-v(x)}$. Trên mỗi mức của trường lớn hơn có ghi một vài phần tử nằm ở mức đó. Phần tử $1 + \sqrt2$ có mức $0$, và $2 + \sqrt2$ có mức $\frac12$.
:::

Trong chương này, ta thác triển một giá trị tuyệt đối từ một trường $K$ lên một mở rộng hữu hạn $L$. Nếu $K$ đầy đủ thì có đúng một cách làm điều đó, và một công thức cho ta kết quả: $\lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n}$. Khi đó hai con số mô tả mở rộng. Số thứ nhất đếm các mức mới, và số thứ hai đếm các lớp thặng dư mới. Đối với một định giá rời rạc, tích của chúng bằng bậc của mở rộng.

Nếu $K$ không đầy đủ thì có thể có nhiều cách thác triển. Mỗi cách cho một bổ sung đầy đủ của $L$, và đó là một mở rộng của bổ sung đầy đủ của $K$. Vì thế lý thuyết địa phương trả lời một câu hỏi toàn cục: những chỗ nào của $L$ nằm trên một chỗ của $K$?

Ở cuối chương, ta chuyển sang bao đóng đại số của $\mathbb{Q}_p$. Trường này không đầy đủ. Bổ sung đầy đủ $\mathbb{C}_p$ của nó là một trường đóng đại số, và đây là trường $p$-adic tương ứng với $\mathbb{C}$.

## Mục tiêu

Sau chương này bạn có thể:

- tính giá trị tuyệt đối của một phần tử đại số từ đa thức tối tiểu của nó, và giải thích vì sao chỉ có một cách thác triển;
- tìm chỉ số phân nhánh, bậc thặng dư và một cơ sở của vành $\mathcal{O}_L$;
- đọc định giá của các nghiệm của một đa thức từ đa giác Newton của nó, và phân tích đa thức đó trên $K$;
- dùng bổ đề Krasner để chứng tỏ hai đa thức cho cùng một trường;
- tìm mọi chỗ của một mở rộng tách được hữu hạn nằm trên một chỗ cho trước, bậc của chúng, và tác động của nhóm Galois lên chúng;
- giải thích vì sao $\bar{\mathbb{Q}}_p$ không đầy đủ, và vì sao $\mathbb{C}_p$ đóng đại số.

## Kiến thức cần có

Từ Chương 1, bạn cần các chỗ và định lý xấp xỉ yếu (@thm:labs-weak-approximation). Từ Chương 2, bạn cần bổ sung đầy đủ cùng với nhóm giá trị và trường thặng dư của nó (@prop:lcmp-invariants), và cận $ef \leq n$ (@lem:lcmp-ef-bound). Từ Chương 3, bạn cần hệ quả của bổ đề Hensel về các đa thức bất khả quy (@cor:lhen-ends). Từ Chương 4, bạn cần cơ sở của một vành lớn hơn (@prop:lcdv-larger-ring). Từ A5, bạn cần [[field-norm|chuẩn]] và [[field-trace|vết]] của một mở rộng hữu hạn (@def:fext-norm-trace), các mở rộng tách được và định lý chính của lý thuyết Galois.

Một mở rộng của một trường có giá trị tuyệt đối $K$ là một trường $L$ chứa $K$, cùng với một giá trị tuyệt đối trên $L$ nhận các giá trị đã cho trên $K$. Ta nói rằng giá trị tuyệt đối của $L$ *thác triển* giá trị tuyệt đối của $K$. Nếu các giá trị tuyệt đối là phi Archimedes thì $k$ và $\ell$ là các trường thặng dư của $K$ và $L$. Ta viết $v(x) = -\log_c\lvert x \rvert$ với một $c > 1$ cố định, và $v(0) = \infty$. Nếu định giá của $K$ là rời rạc, ta chọn $c$ sao cho $v = v_K$ trên $K$.
