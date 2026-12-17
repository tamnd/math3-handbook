---
title: Hình vuông gấp đôi
source: content/S12-geometry-and-transformations/08-root-two/01-irr-doubled-square.md
source_hash: "c6c9c265"
translator: agent
reviewed_by: ""
---

Khoảng 2400 năm trước, nhà văn Hy Lạp Plato viết một cuộc đối thoại tên là *Meno*. Trong đó, Socrates vẽ trên cát một hình vuông có cạnh 2 bộ. Diện tích của nó là 4 bộ vuông. Ông hỏi một cậu bé giúp việc: cạnh của một hình vuông có diện tích gấp đôi, 8 bộ vuông, dài bao nhiêu? @fig:irr-meno vẽ ba lần thử trong cuộc đối thoại.

::: figure fig:irr-meno {fig=s12-irr-meno width=0.95}
(a) Một hình vuông có cạnh 2 có diện tích 4. (b) Nếu bạn gấp đôi cạnh, diện tích là 16, lớn gấp bốn lần. (c) Hình vuông dựng trên các đường chéo của bốn hình vuông như vậy bằng một nửa hình vuông lớn, nên diện tích của nó là 8.
:::

Đầu tiên cậu bé gấp đôi cạnh. Nhưng một hình vuông có cạnh 4 có diện tích 16, lớn gấp bốn lần chứ không phải gấp đôi. Rồi cậu thử cạnh 3, nhưng $3^2 = 9$, lại quá lớn. Câu trả lời của Socrates là hình vuông trong (c). Các cạnh của nó là đường chéo của bốn hình vuông nhỏ. Mỗi đường chéo cắt một hình vuông nhỏ thành hai tam giác bằng nhau, và hình vuông nằm nghiêng chứa một nửa của mỗi hình vuông nhỏ. Vậy diện tích của nó là $4 \cdot 2 = 8$.

## Đường chéo của hình vuông đơn vị

Làm tương tự với một hình vuông cạnh 1. @fig:irr-diagonal vẽ bốn hình vuông như vậy, và hình vuông dựng trên các đường chéo của chúng.

::: figure fig:irr-diagonal {fig=s12-irr-diagonal width=0.45}
Bốn hình vuông cạnh 1 ghép thành một hình vuông có diện tích 4. Hình vuông nằm nghiêng dựng trên bốn đường chéo chứa bốn nửa hình vuông, nên diện tích của nó là 2, và cạnh $d$ của nó là đường chéo của một hình vuông nhỏ.
:::

::: proposition prop:irr-diagonal (Đường chéo của hình vuông đơn vị)
Đường chéo của một hình vuông có cạnh 1 có độ dài $\sqrt{2}$.
:::

::: proof
Gọi $d$ là độ dài đường chéo. Hình vuông nằm nghiêng trong @fig:irr-diagonal có cạnh $d$, nên diện tích của nó là $d^2$. Nó chứa bốn tam giác, và mỗi tam giác là một nửa của một hình vuông có diện tích 1. Vậy $d^2 = 4 \cdot \frac{1}{2} = 2$. Ngoài ra $d > 0$, vì nó là một độ dài. Theo @thm:sqr-one-root, số $d \ge 0$ duy nhất thỏa mãn $d^2 = 2$ là $\sqrt{2}$. Vậy $d = \sqrt{2}$.
:::

Tương tự, một hình vuông có cạnh $s$ có đường chéo dài $\sqrt{2} \cdot s$. Chứng minh giống hệt, với bốn tam giác có diện tích $\frac{1}{2} s^2$, nên $d^2 = 2s^2$ và $d = \sqrt{2s^2} = \sqrt{2} \cdot s$ theo @thm:sqr-product.

## Căn của 2 lớn bao nhiêu?

Kẹp $\sqrt{2}$ như trong @sec:sqr-between. Vì $1^2 = 1 < 2 < 4 = 2^2$, căn nằm giữa 1 và 2. Sau đó
$$
1.4^2 = 1.96 < 2 < 2.25 = 1.5^2, \qquad 1.41^2 = 1.9881 < 2 < 2.0164 = 1.42^2 .
$$
Vậy $1.41 < \sqrt{2} < 1.42$, như cây thước trên viên gạch lát nền đã cho thấy. Máy tính cho $\sqrt{2} \approx 1.41421356$.

::: example ex:irr-paper (Một tờ giấy)
Một tờ giấy A4 rộng 210 mm và dài 297 mm, và $297 \div 210 \approx 1.414$. Vậy cạnh dài xấp xỉ $\sqrt{2}$ lần cạnh ngắn. Gấp đôi tờ giấy theo chiều ngang cạnh dài, như trong @fig:irr-paper. Một nửa là một tờ A5, 148 mm nhân 210 mm, và $210 \div 148 \approx 1.419$. Nó có hình dạng gần như giống hệt. Các khổ A dùng tỉ số $\sqrt{2}$ vì lý do này. Nếu cạnh dài bằng $\sqrt{2}$ lần cạnh ngắn, thì với cạnh ngắn bằng 1, một nửa tờ có các cạnh $\frac{\sqrt{2}}{2}$ và $1$. Tỉ số của nó là $1 \div \frac{\sqrt{2}}{2} = \frac{2}{\sqrt{2}} = \sqrt{2}$, vẫn như cũ.
:::

::: figure fig:irr-paper {fig=s12-irr-paper width=0.45}
Một tờ A4 gấp đôi cho hai tờ A5, và một tờ A5 gấp đôi cho hai tờ A6. Mỗi tờ có cùng hình dạng: cạnh dài của nó xấp xỉ $\sqrt{2}$ lần cạnh ngắn.
:::

::: check chk:irr-diagonal
1. Đường chéo của một hình vuông có cạnh 5 cm dài bao nhiêu? Hãy cho giá trị chính xác và một giá trị có một chữ số thập phân.
2. Một hình vuông có diện tích 8. Cạnh của nó là bao nhiêu? Hãy so sánh kết quả với @fig:irr-meno.
3. Kẹp $\sqrt{2}$ giữa hai số có ba chữ số thập phân.
:::
