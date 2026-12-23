---
title: "Trường địa phương có đặc số dương"
source: content/T5-local-fields/10-positive-characteristic/index.md
source_hash: "d8177190"
translator: agent
reviewed_by: ""
---

Một số nguyên và một đa thức trên một trường hữu hạn có những tính chất giống nhau. Cả hai đều có phép chia có dư, đều phân tích được một cách duy nhất thành các nhân tử bất khả quy, và đều cho các vành thặng dư hữu hạn. Các trường phân thức $\mathbb{Q}$ và $\mathbb{F}_q(t)$ có các chỗ, và các bổ sung đầy đủ tại các chỗ này là các trường địa phương. Trong @fig:lpos-opening, hai cột được đặt cạnh nhau.

::: figure fig:lpos-opening {fig=t5-lpos-opening width=0.95}
Các chỗ của $\mathbb{Q}$ và của $\mathbb{F}_3(t)$ cùng với các bổ sung đầy đủ. Thanh nằm trên một chỗ cho biết số phần tử của trường thặng dư. Trường $\mathbb{Q}$ có một chỗ cho mỗi số trong danh sách $2, 3, 5, 7, \dots$ và một chỗ không có trường thặng dư. Trường $\mathbb{F}_3(t)$ có bốn chỗ với $3$ phần tử, ba chỗ với $9$ phần tử, và mọi chỗ của nó đều cùng một loại.
:::

Cho đến nay, chữ $K$ được dùng cho cả hai loại trường địa phương, và phần lớn các chứng minh không phân biệt hai loại này. Chương này nói về sự khác biệt giữa chúng. Ở cột bên phải, nhiều câu hỏi trở nên dễ hơn. Hàm zeta là một phân thức chỉ có một cực điểm, và luật thuận nghịch suy ra từ một tích trên các nghiệm chỉ trong mười dòng. Ở đó, giả thuyết Riemann là một định lý. Nhưng cũng có những điều mới. Một trường như $\mathbb{F}_2((t))$ có vô số mở rộng bậc hai, và một trong số đó không tách được.

@sec:lpos-c2 và @sec:lpos-terjanian đặt một câu hỏi về các phương trình có nhiều ẩn. Trên $\mathbb{F}_q((t))$, mỗi dạng bậc $d$ có nhiều hơn $d^2$ biến đều có một nghiệm không tầm thường. Emil Artin dự đoán rằng điều này cũng đúng với $\mathbb{Q}_p$. Với $d = 2$ ông đã đúng, còn với $d = 4$ thì không. Ta sẽ đưa ra một dạng chứng minh điều đó.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các chỗ của $\mathbb{F}_q(t)$ phân rã hoặc phân nhánh trong một mở rộng bậc hai;
- đưa một phương trình $y^p - y = a$ trên $\mathbb{F}_q((t))$ về dạng rút gọn, và đọc ra sự phân nhánh từ dạng đó;
- chứng minh luật thuận nghịch cho đa thức, và dùng nó để tính các ký hiệu;
- tính hàm L của một mở rộng bậc hai của $\mathbb{F}_q(t)$;
- xây dựng các mở rộng của $\mathbb{F}_q(t)$ từ các nghiệm của các đa thức Carlitz;
- đếm số biến để xác định xem một dạng trên một trường hữu hạn hoặc trên $\mathbb{F}_q((t))$ có nhất thiết có một nghiệm không tầm thường hay không.

## Kiến thức cần có

Từ Chương 1, bạn cần các chỗ của $\mathbb{F}_q(t)$ (@thm:labs-rational-places), và từ Chương 4 là các bổ sung đầy đủ (@ex:lcdv-completion-function-field). Từ Chương 5, bạn cần các chỗ của một mở rộng (@thm:lext-tensor), và từ Chương 6 là các đa thức Eisenstein (@thm:lunr-eisenstein). @sec:lpos-artin-schreier dùng các nhóm phân nhánh của Chương 7 và công thức Hilbert của Chương 8. Từ A5, bạn cần các mở rộng $y^p - y = a$ (@prop:kumm-artin-schreier) và kết thức (@def:splf-resultant).

Trong chương này, $q$ là một lũy thừa của một số nguyên tố $p$, $A = \mathbb{F}_q[t]$ và $F = \mathbb{F}_q(t)$. Với $a \in A$, $a \neq 0$, ta viết $\lvert a \rvert = q^{\deg a}$. Đây là số phần tử của $A/(a)$. Một đa thức là *monic* nếu hệ số cao nhất của nó bằng 1. Các chữ $P$ và $Q$ chỉ các đa thức bất khả quy monic trong $A$, còn $F_P$ và $F_\infty$ là các bổ sung đầy đủ của $F$.
