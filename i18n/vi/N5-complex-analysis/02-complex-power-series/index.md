---
title: Chuỗi lũy thừa và hàm mũ phức
source: content/N5-complex-analysis/02-complex-power-series/index.md
source_hash: "282aeb56"
translator: agent
reviewed_by: ""
---

Chuỗi $1 + z + z^2/2! + \cdots$ của hàm mũ có nghĩa với mọi số phức $z$. @fig:cps-opening vẽ ảnh của đường tròn đơn vị qua các tổng riêng của chuỗi này. Các tổng riêng về sau tiến gần tới ảnh của đường tròn qua $e^z$.

::: figure fig:cps-opening {fig=n5-cps-opening width=0.65}
Ảnh của đường tròn đơn vị $|z| = 1$ qua các tổng riêng $s_n(z) = \sum_{k=0}^{n} z^k/k!$ với $n = 1, 2, 3, 5$, và qua $e^z$ (màu đậm). Trên đường tròn, khoảng cách lớn nhất từ $s_n(z)$ tới $e^z$ là $e - s_n(1)$, lần lượt bằng $0.718$, $0.218$, $0.052$ và $0.0016$ với bốn giá trị này của $n$.
:::

Một chuỗi lũy thừa hội tụ trên một đĩa, và tổng của nó có đạo hàm phức ở đó. Công thức Euler $e^{iy} = \cos y + i \sin y$ suy ra từ các chuỗi của hàm mũ, hàm sin và hàm côsin. Hàm mũ có chu kỳ $2\pi i$, nên hàm ngược của nó, hàm lôgarit, đòi hỏi một sự lựa chọn. Một lựa chọn liên tục tồn tại trên mặt phẳng bị cắt dọc một tia, nhưng không tồn tại trên mặt phẳng bỏ đi $0$. Mục cuối chứng minh rằng tổng của một chuỗi lũy thừa là giải tích trong đĩa của nó. Chương 4 chứng minh điều ngược lại: mọi hàm chỉnh hình đều giải tích.

## Mục tiêu

Sau chương này bạn có thể:

- tìm bán kính hội tụ của một chuỗi lũy thừa, và xét chuỗi trên đường tròn hội tụ của nó;
- lấy đạo hàm từng số hạng của một chuỗi lũy thừa, và tìm các hệ số của nó từ các đạo hàm của tổng;
- tính toán với hàm mũ, sin, côsin và lũy thừa phức, và vẽ ảnh của các đường thẳng và hình chữ nhật qua chúng;
- chọn một nhánh của lôgarit trên một miền, và giải thích vì sao không có lôgarit liên tục nào trên mặt phẳng bỏ đi $0$;
- tính $e^z$ với $|z|$ lớn bằng cách chia đôi rồi bình phương, kèm một cận cho sai số;
- dời tâm của một chuỗi lũy thừa, và chứng minh rằng tổng của nó là giải tích trong đĩa hội tụ.

## Kiến thức cần có

Từ N1 bạn cần chuỗi lũy thừa, các hàm sơ cấp và tích Cauchy (@thm:cauchy-hadamard, @thm:binomial-series, @def:exp, @def:log, @thm:cauchy-product). Từ N3 bạn cần hội tụ đều và tiêu chuẩn M (@thm:nsp-uniform-limit, @prop:nsp-m-test), và từ Chương 1 bạn cần đạo hàm phức, hàm chỉnh hình, miền và acgumen chính (@def:hol-complex-differentiable, @def:hol-holomorphic, @def:hol-region, @def:hol-argument).
