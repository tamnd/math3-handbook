---
title: "Trường số và số nguyên đại số"
source: content/T2-algebraic-number-theory/01-number-fields/index.md
source_hash: "a368f787"
translator: agent
reviewed_by: ""
---

Những số chính phương nào kém một lập phương đúng 26 đơn vị? Một phép tìm kiếm cho $1 = 27 - 26$ và $42849 = 207^2 = 35^3 - 26$ (@fig:nfld-opening). Để giải thích chúng, hãy viết $y^2 + 26 = (y + \sqrt{-26})(y - \sqrt{-26})$ và làm việc với các số $a + b\sqrt{-26}$. Khi đó phương pháp đã giải $y^2 + 2 = x^3$ trong T1 tìm được một trong hai số chính phương và bỏ sót số kia. Vậy trước khi phân tích, ta phải biết những số nào của một trường như $\mathbb{Q}(\sqrt{-26})$ đáng được gọi là số nguyên.

::: figure fig:nfld-opening {fig=t2-nfld-opening width=0.95}
Bên trái: đường cong $y = \sqrt{x^3 - 26}$ với $3 \leq x \leq 38$ và hai điểm của nó có tọa độ nguyên. Bên phải: khoảng cách từ $\sqrt{x^3 - 26}$ đến số nguyên gần nhất với mỗi số nguyên $x$ trong khoảng này. Khoảng cách đó bằng $0$ chỉ tại $x = 3$ và tại $x = 35$.
:::

Chương này đặt ra các đối tượng của cuốn sách. Một trường số $K$ là một mở rộng hữu hạn của $\mathbb{Q}$, và các số nguyên của nó là những phần tử là nghiệm của các đa thức monic có hệ số nguyên. Chúng tạo thành một vành $\mathcal{O}_K$, một dàn có hạng $[K : \mathbb{Q}]$. Ta nhìn một trường số qua mọi phép nhúng của nó vào $\mathbb{C}$ cùng một lúc. Cách nhìn này cho mỗi số nguyên một độ lớn, cho biết chỉ có hữu hạn số nguyên với một độ lớn cho trước, và cho một chứng minh rằng một số nguyên không có liên hợp lớn nào là $0$ hoặc một căn của đơn vị.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán trong một trường số bằng các đa thức theo một phần tử nguyên thủy, và tìm nghịch đảo và đa thức tối tiểu;
- quyết định một phần tử của một trường số có phải là số nguyên hay không, bằng đa thức tối tiểu của nó;
- viết ra mọi phép nhúng của một trường số vào $\mathbb{C}$, ký số của nó, và các liên hợp của một phần tử;
- chứng minh rằng vành các số nguyên có một cơ sở nguyên, và cho một cơ sở như vậy với mỗi trường bậc hai;
- liệt kê mọi số nguyên đại số có bậc cho trước mà các liên hợp bị chặn, và chứng minh định lý Kronecker;
- tìm các căn của đơn vị trong một trường số có bậc nhỏ.

## Kiến thức cần có

Từ A5 bạn cần các mở rộng hữu hạn, [[element-minimal-polynomial|đa thức tối tiểu]] và [[field-trace|vết của mở rộng]] (Chương 1), và các [[elementary-symmetric-polynomial|đa thức đối xứng sơ cấp]] cùng với [[resultant|kết thức]] (Chương 2). Bạn cũng cần các mở rộng tách được với [[primitive-element-theorem|định lý phần tử nguyên thủy]] (Chương 4) và các trường chia đường tròn (Chương 7). Từ A7 bạn cần các [[integral-element|phần tử nguyên]] và [[integral-closure|bao đóng nguyên]] (Chương 5), và từ A4 các môđun con của môđun tự do (Chương 9). Từ T1 bạn cần phương trình $y^2 = x^3 - 2$ (Chương 9).
