---
title: "Sáu hàm mũ"
source: content/T8-diophantine-approximation/05-gelfond-schneider/08-dgsc-six.md
source_hash: "79cc5e2d"
translator: agent
reviewed_by: ""
---

Với những số thực $t$ nào thì $2^t$, $3^t$ và $5^t$ đều là số nguyên? Các số nguyên dương và $0$ có tính chất này. Còn số nào khác không? Một trong ba điều kiện là không đủ: với $t = \log_23$, số $2^t = 3$ là số nguyên. Định lý Gelfond-Schneider không quyết định được câu hỏi này, vì nó chỉ nói về $t$ đại số.

::: theorem thm:dgsc-six (Định lý sáu hàm mũ, phát biểu mà không chứng minh) {lean="none: not in Mathlib"}
Cho $x_1, x_2$ là các số phức độc lập tuyến tính trên $\mathbb{Q}$, và cho $y_1, y_2, y_3$ là các số phức độc lập tuyến tính trên $\mathbb{Q}$. Khi đó ít nhất một trong sáu số $e^{x_iy_j}$ siêu việt.
:::

Siegel đã biết **định lý sáu hàm mũ**. Lang [@lang1966] và Ramachandra [@ramachandra1968] công bố các chứng minh. Ta không dùng nó trong chứng minh nào về sau. Phương pháp là phương pháp của @sec:dgsc-proof: một hàm phụ trợ có nhiều không điểm, và điểm đầu tiên mà tại đó hàm khác không. @exr:dgsc-six-proof hướng dẫn từng bước một chứng minh.

::: proposition prop:dgsc-three-primes (Ba lũy thừa) {lean="none: it rests on a stated theorem"}
Theo định lý sáu hàm mũ: nếu $t$ là một số thực và $2^t$, $3^t$, $5^t$ là số nguyên, thì $t$ là số nguyên.
:::

::: proof
Giả sử $t$ vô tỉ. Khi đó $x_1 = 1$ và $x_2 = t$ độc lập tuyến tính trên $\mathbb{Q}$. Các số $y_j = \log2, \log3, \log5$ độc lập tuyến tính trên $\mathbb{Q}$, vì $2^a3^b5^c = 1$ với $a, b, c$ nguyên cho $a = b = c = 0$. Sáu số $e^{x_iy_j}$ là $2, 3, 5, 2^t, 3^t, 5^t$. Chúng là số nguyên, trái với @thm:dgsc-six.

Vậy $t = p/q$ là một phân số tối giản với $q \geq 1$. Số nguyên $N = 2^t$ thỏa mãn $N^q = 2^p$. Vậy $N = 2^j$ với $jq = p$, và $q$ là ước của $p$. Do đó $q = 1$.
:::

@fig:dgsc-exponentials cho thấy các số này dưới dạng một bảng có hai hàng và ba cột.

::: figure fig:dgsc-exponentials {fig=t8-dgsc-exponentials width=0.75}
Sáu số $e^{x_iy_j}$ với $x = (1, t)$ và $y = (\log2, \log3, \log5)$. Theo định lý, chúng không thể cùng là số đại số nếu $t$ vô tỉ. Khung nét đứt chứa bốn số của giả thuyết dưới đây.
:::

## Bốn hàm mũ

Hai lũy thừa có đủ không? Chứng minh cần dạng $2 \times 3$: số không điểm phải thắng độ tăng của hàm, và với dạng $2 \times 2$ thì hai đại lượng này ngang nhau.

::: remark rem:dgsc-four (Giả thuyết bốn hàm mũ)
Giả thuyết này nói: nếu $x_1, x_2$ độc lập tuyến tính trên $\mathbb{Q}$ và $y_1, y_2$ độc lập tuyến tính trên $\mathbb{Q}$, thì ít nhất một trong bốn số $e^{x_iy_j}$ siêu việt. Từ đó sẽ suy ra rằng $t$ là số nguyên nếu $2^t$ và $3^t$ là số nguyên. Alaoglu và Erdős gặp câu hỏi này với hai số nguyên tố vào năm 1944 [@alaoglu1944].
:::

Tình trạng vào ngày 2026-12-24 là như sau. Trong các tài liệu đã qua phản biện mà ta biết, giả thuyết này còn mở. Nó sẽ suy ra từ giả thuyết Schanuel (@rem:dlwt-schanuel). Một bản thảo đề ngày 9 tháng 12 năm 2026 tuyên bố có chứng minh của giả thuyết Schanuel và của giả thuyết bốn hàm mũ [@openai2026j]. Bản thảo đi kèm một chứng minh trong Lean, và các kiểm tra độc lập đối với chứng minh Lean đã thành công [@sutherland2026schanuel]. Vào ngày đó, ta không tìm thấy bản trình bày nào đã qua phản biện. Vì vậy, ta xem phát biểu này là một giả thuyết, và không chứng minh nào trong quyển sách này phụ thuộc vào nó.

::: check chk:dgsc-six
1. Dùng định lý, chứng tỏ rằng $2^\pi$, $3^\pi$ và $5^\pi$ không cùng là số đại số.
2. Cho $t = \log_23$, nên $2^t = 3$. Định lý nói gì về $3^t$ và $5^t$?
3. Vì sao các $y_j$ phải độc lập tuyến tính? Hãy thử $x = (1, \log_23)$ và $y = (\log2, 2\log2, 3\log2)$.
:::
