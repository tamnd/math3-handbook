---
title: "Ba phiếu dưới dạng một đa thức"
source: content/D9-boolean-functions/01-fourier-expansion/01-wcub-opening.md
source_hash: "ee82fc5d"
translator: agent
reviewed_by: ""
---

Ba người bỏ phiếu trả lời một câu hỏi bằng có hoặc không, và đa số quyết định. Ta viết mỗi phiếu thành một dấu: $-1$ cho có, tức là “đúng”, và $1$ cho không, tức là “sai”. Kết quả là dấu của tổng $x_1 + x_2 + x_3$, và tổng này không bao giờ bằng $0$. Ta gọi hàm này là $\mathrm{Maj}_3$. @fig:wcub-majority cho thấy tám giá trị của nó tại các đỉnh của một hình lập phương.

Hàm này có một công thức ngắn, không phải chia trường hợp:

$$ \mathrm{Maj}_3(x_1, x_2, x_3) = \frac{1}{2} x_1 + \frac{1}{2} x_2 + \frac{1}{2} x_3 - \frac{1}{2} x_1 x_2 x_3 . $$ {#eq:wcub-maj3}

Hãy kiểm tra công thức tại hai đầu vào. Tại $(1, 1, 1)$, vế phải bằng $\frac{3}{2} - \frac{1}{2} = 1$, và ba phiếu “không” cho “không”. Tại $(-1, 1, 1)$, vế phải bằng $\frac{1}{2} + \frac{1}{2} = 1$, vì số hạng đầu là $-\frac{1}{2}$ và số hạng cuối là $+\frac{1}{2}$. Một phiếu “có” thì thua.

Hai phép kiểm tra này đủ cho cả tám đầu vào. Hai vế của @eq:wcub-maj3 không đổi khi ta hoán vị ba biến. Hai vế đổi dấu khi ta đổi dấu cả ba biến, vì mỗi số hạng có một số lẻ thừa số. Điểm $(1, 1, 1)$ và điểm đối của nó là các đầu vào có ba phiếu giống nhau. Điểm $(-1, 1, 1)$, các hoán vị của nó và các điểm đối của chúng là sáu đầu vào còn lại.

Công thức này là một đa thức trong đó không biến nào có số mũ lớn hơn 1. Bốn hệ số của nó là $\frac{1}{2}, \frac{1}{2}, \frac{1}{2}$ và $-\frac{1}{2}$, và bình phương của chúng có tổng $4 \cdot \frac{1}{4} = 1$.

Điều này đặt ra vài câu hỏi. Có phải mỗi hàm của các dấu đều có một đa thức như vậy, và chỉ có một? Tổng các bình phương bằng 1 có phải do ngẫu nhiên? Các hệ số nói gì về hàm, chẳng hạn về quyền lực của một người bỏ phiếu? Chương này trả lời hai câu hỏi đầu cho mọi hàm trên $\{-1, 1\}^n$ và bắt đầu trả lời câu hỏi thứ ba.

@sec:wcub-cube và @sec:wcub-expansion dựng hình lập phương và chứng minh rằng đa thức tồn tại và là duy nhất. @sec:wcub-parseval giải thích tổng các bình phương, và @sec:wcub-restrictions bàn về các trung bình và các phiếu cố định. @sec:wcub-catalogue tính các ví dụ chuẩn. @sec:wcub-transform tính nhanh các hệ số và chứng minh một nguyên lý bất định, còn @sec:wcub-group nhìn hình lập phương như một nhóm.

::: check chk:wcub-opening

1. Tính vế phải của @eq:wcub-maj3 tại $(-1, -1, 1)$ và tại $(-1, -1, -1)$.
2. Đa thức $x_1 x_2 x_3$ là hàm đa số của ba bit, là hàm chẵn lẻ (hàm này bằng $-1$ khi có một số lẻ đầu vào bằng $-1$), hay không phải hàm nào trong hai hàm đó? Đếm các đầu vào mà tại đó nó bằng $\mathrm{Maj}_3$.
3. Đa thức nào cùng dạng cho quy tắc “kết quả là phiếu của người bỏ phiếu thứ nhất”? Tổng các bình phương của các hệ số của nó là bao nhiêu?
:::
