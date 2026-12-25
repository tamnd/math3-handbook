---
title: "Giả thuyết Schanuel"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/08-dlwt-schanuel.md
source_hash: "c10fe82c"
translator: agent
reviewed_by: ""
---

Các số $e$ và $\pi$ có độc lập đại số hay không? Định lý của chương này xét các số mũ đại số. Với $e^{i\pi} = -1$, số mũ siêu việt còn giá trị là số đại số. Schanuel đề xuất một phát biểu duy nhất cho mọi số mũ. Phát biểu này nói rằng không có hệ thức nào khác ngoài những hệ thức suy ra từ $e^{z+w} = e^ze^w$.

::: remark rem:dlwt-schanuel (Phát biểu của giả thuyết)
**Giả thuyết Schanuel** là phát biểu sau đây. Cho $z_1, \dots, z_n$ là các số phức độc lập tuyến tính trên $\mathbb{Q}$. Khi đó ít nhất $n$ trong $2n$ số $z_1, \dots, z_n, e^{z_1}, \dots, e^{z_n}$ độc lập đại số trên $\mathbb{Q}$.
:::

Lang đưa giả thuyết này vào cuốn sách năm 1966 của ông [@lang1966, Chapter III]. Hai trường hợp đã được biết, và cả hai đều là kết quả của chương này. Nếu mọi $z_i$ là số đại số, thì đó là @thm:dlwt-independence. Với $n = 1$, giả thuyết nói rằng $z$ và $e^z$ không thể cùng là số đại số khi $z \neq 0$, và đây là @prop:dlwt-graph.

Tình trạng vào ngày 2026-12-24 cần được nói cẩn thận. Một bản thảo đề ngày 9 tháng 12 năm 2026 tuyên bố có một chứng minh của toàn bộ giả thuyết [@openai2026j]. Bản thảo đi kèm một chứng minh trong Lean. Các kiểm tra độc lập đối với chứng minh Lean đã thành công [@sutherland2026schanuel]. Chúng cho thấy rằng phát biểu hình thức suy ra từ các tiên đề thông thường. Vào ngày đó, ta không tìm thấy bản trình bày nào của chứng minh đã qua phản biện. Vì vậy, ta xem phát biểu này là một giả thuyết, và không điều gì mà quyển sách này chứng minh phụ thuộc vào nó. Các kết quả dưới đây có nó làm giả thiết.

## Những gì sẽ suy ra

::: proposition prop:dlwt-conditional (Các hệ quả của giả thuyết) {lean="none: a conditional statement"}
Giả sử giả thuyết Schanuel đúng.

1. Các số $e$ và $\pi$ độc lập đại số trên $\mathbb{Q}$.
2. Năm số $e$, $\pi$, $e^\pi$, $\log2$ và $2^{\sqrt2}$ độc lập đại số trên $\mathbb{Q}$.
:::

Công việc là chọn các $z_i$ và chứng tỏ rằng chúng độc lập tuyến tính. Sau đó ta đếm. Ta dùng sự kiện sau: $m$ số độc lập đại số nếu một trường đại số trên trường sinh bởi chúng chứa $m$ số độc lập đại số (@thm:aclo-degree-invariant).

::: proof
(1) Lấy $z_1 = 1$ và $z_2 = i\pi$. Một số là số thực và số kia thì không, và cả hai đều khác không, nên chúng độc lập tuyến tính trên $\mathbb{Q}$. Hai trong các số $1$, $i\pi$, $e$, $-1$ độc lập đại số. Cả bốn số đều đại số trên $\mathbb{Q}(e, \pi)$. Vậy $e$ và $\pi$ độc lập đại số.

(2) Trước hết lấy $z_1 = \log2$ và $z_2 = i\pi$. Như trong phần 1, hai trong các số $\log2$, $i\pi$, $2$, $-1$ độc lập đại số, nên $\log2$ và $\pi$ cũng vậy. Khi đó chúng cũng độc lập đại số trên $\overline{\mathbb{Q}}$.

Bây giờ lấy năm số $1$, $i\pi$, $\pi$, $\log2$, $\sqrt2\log2$. Giả sử một tổ hợp với hệ số hữu tỉ bằng không. Phần ảo cho thấy rằng hệ số của $i\pi$ là $0$. Phần còn lại có dạng $a + b\pi + (c + d\sqrt2)\log2 = 0$. Đây là một hệ thức đa thức giữa $\pi$ và $\log2$ với hệ số đại số. Vậy $a = b = 0$ và $c + d\sqrt2 = 0$, do đó $c = d = 0$. Năm số này độc lập tuyến tính. Các giá trị của hàm mũ tại chúng là $e$, $-1$, $e^\pi$, $2$, $2^{\sqrt2}$. Cả mười số đều đại số trên $\mathbb{Q}(e, \pi, e^\pi, \log2, 2^{\sqrt2})$, và năm trong số chúng độc lập đại số. Vậy năm phần tử sinh cũng độc lập đại số.
:::

@fig:dlwt-map so sánh điều này với những gì đã có chứng minh được công bố. Mỗi số trong năm số đều siêu việt, theo chương này hoặc theo Chương 5. Nesterenko chứng minh vào năm 1996 rằng $\pi$ và $e^\pi$ độc lập đại số [@nesterenko1996].

::: figure fig:dlwt-map {fig=t8-dlwt-map width=0.85}
Năm số. Các ô tô nền: siêu việt theo chương này. Các ô rỗng: siêu việt theo Chương 5. Đường liền nối cặp số độc lập đại số theo một định lý đã được công bố. Các đường nét đứt ứng với các cặp độc lập đại số nếu giả thuyết Schanuel đúng.
:::

::: example ex:dlwt-sum-product (Tổng và tích của $e$ và $\pi$)
Các số $e$ và $\pi$ là các nghiệm của $x^2 - (e + \pi)x + e\pi$. Nếu $e + \pi$ và $e\pi$ cùng là số đại số, thì các nghiệm cũng là số đại số (@prop:aclo-qbar-closed). Vậy ít nhất một trong hai số $e + \pi$ và $e\pi$ siêu việt, và chứng minh này không nói số nào. Nếu giả thuyết Schanuel đúng, thì cả hai đều siêu việt, vì $e$ và $\pi$ không thỏa mãn phương trình đa thức nào. Vào ngày 2026-12-24, ta không biết chứng minh nào đã qua phản biện rằng $e + \pi$ là số vô tỉ.
:::

::: check chk:dlwt-schanuel
1. Giả thuyết nói gì với $z_1 = 1$ và $z_2 = \sqrt2$, và điều này đã được biết chưa?
2. Tại sao các $z_i$ phải độc lập tuyến tính? Hãy thử $z_1 = i\pi$, $z_2 = 2i\pi$.
3. Giả sử giả thuyết đúng. Chứng tỏ rằng $\log\pi$ siêu việt. (Dùng $z_1 = i\pi$, $z_2 = \log\pi$.)
:::
