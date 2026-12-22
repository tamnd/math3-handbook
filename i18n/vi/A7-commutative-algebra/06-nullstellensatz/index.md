---
title: "Định lý không điểm Hilbert"
source: content/A7-commutative-algebra/06-nullstellensatz/index.md
source_hash: "d25b7675"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 + y^2 + 1 = 0$ không có nghiệm thực, vì vế trái không nhỏ hơn $1$ tại mọi điểm thực. Thế nhưng đa thức $x^2 + y^2 + 1$ sinh ra một iđêan thực sự của $\mathbb{R}[x, y]$, nên không có phép biến đổi đại số nào với hệ số thực đưa phương trình về $1 = 0$. Trên trường số phức, cùng phương trình ấy có cả một đường cong nghiệm (@fig:nlst-opening). Khi nào một hệ phương trình đa thức có nghiệm, và iđêan sinh bởi các đa thức cho ta biết điều đó bằng cách nào?

::: figure fig:nlst-opening {fig=a7-nlst-opening width=0.85}
Các nghiệm của $x^2 + y^2 + 1 = 0$. Mặt phẳng thực, bên trái, không chứa nghiệm nào. Bên phải là một lát cắt của $\mathbb{C}^2$, gồm các điểm $(s, it)$ với $s$ và $t$ thực. Trên lát cắt này phương trình trở thành $t^2 - s^2 = 1$, một hypebol đi qua $(0, i)$ và $(0, -i)$.
:::

Câu trả lời là Nullstellensatz của Hilbert, tức định lý không điểm. Trên một trường đóng đại số, một hệ $f_1 = \dots = f_m = 0$ chỉ vô nghiệm khi có một tổ hợp $g_1 f_1 + \dots + g_m f_m$ bằng $1$. Một đa thức triệt tiêu tại mọi nghiệm của hệ thì có một lũy thừa nằm trong iđêan. Chứng minh dựa trên một sự kiện về trường, bổ đề Zariski, và sự kiện này cũng dẫn tới số chiều của một đa tạp.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh bổ đề Zariski, và tìm các trường thặng dư của một đại số affine;
- liệt kê các iđêan tối đại của $k[x_1, \dots, x_n]$ trên một trường đóng đại số $k$, và của $\mathbb{R}[x, y]$;
- phát biểu và chứng minh dạng yếu và dạng mạnh của định lý không điểm, và dùng thủ thuật Rabinowitsch;
- chuyển qua lại giữa iđêan căn và đa tạp affine, giữa iđêan nguyên tố và đa tạp bất khả quy, giữa iđêan tối đại và điểm;
- tìm một phép chuẩn hóa Noether của một đại số affine bằng một phép đổi biến, và giải thích vì sao một phép chiếu có thể không hữu hạn;
- tính số chiều của một miền affine như một bậc siêu việt;
- quyết định một vành có phải là vành Jacobson hay không, và mô tả các iđêan tối đại của $\mathbb{Z}[x]$ cùng các trường thặng dư hữu hạn của chúng;
- tìm một chứng chỉ $1 = g_1 f_1 + \dots + g_m f_m$ bằng đại số tuyến tính, và cho biết bậc của nó có thể lớn đến đâu.

## Kiến thức cần có

Từ A4 bạn cần các [[multivariate-polynomial-ring|vành đa thức nhiều biến]] (Chương 5) và các [[affine-variety|đa tạp affine]] cùng [[hilbert-basis-theorem|định lý cơ sở Hilbert]] (Chương 11). Từ A5 bạn cần [[algebraically-closed-field|bao đóng đại số]], [[algebraically-independent|tính độc lập đại số]] và [[transcendence-degree|bậc siêu việt]] (Chương 11). Từ cuốn sách này bạn cần [[prime-spectrum|phổ]] và [[krull-dimension|chiều Krull]] (Chương 1), phép địa phương hóa tại một phần tử (Chương 2), và các [[finite-algebra|đại số hữu hạn]] trên một trường (Chương 3). Bạn cũng cần các [[integral-extension|mở rộng nguyên]] cùng tính nằm trên và tính đi xuống (Chương 5).
