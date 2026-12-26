---
title: Phương trình và lịch sử của nó
source: content/T1-elementary-number-theory/08-pell/01-pell-history.md
source_hash: "0071cf3d"
translator: agent
reviewed_by: ""
---

::: definition def:pell-equation (Phương trình Pell)
Cho $d$ là một số nguyên dương không chính phương. **Phương trình Pell** là $x^2 - d y^2 = 1$, cần giải trong các số nguyên $x$ và $y$. Một nghiệm là dương nếu $x > 0$ và $y > 0$.
:::

::: lean def:pell-equation
:::

Các nghiệm tầm thường là $(\pm 1, 0)$. Nếu $d$ là một số chính phương $c^2$, thì $(x - cy)(x + cy) = 1$ chỉ cho phép các nghiệm này. Nếu $d < 0$, thì chỉ có hữu hạn cặp làm cho $x^2 + |d| y^2 = 1$. Vậy trường hợp đáng quan tâm là $d$ dương không chính phương. Khi đó $x^2 - d y^2 = 1$ nói rằng $x/y$ là một phân số gần $\sqrt d$:
$$
\frac{x}{y} - \sqrt d = \frac{1}{y(x + y\sqrt d)} .
$$
Với $d = 2$, nghiệm $(17, 12)$ cho $17/12 = 1.41666\ldots$, trong khi $\sqrt 2 = 1.41421\ldots$. Đây là lý do phương trình gắn với liên phân số của $\sqrt d$.

Các trường hợp nhỏ có thể giải bằng cách thử. Với $d = 3$, nghiệm dương nhỏ nhất là $(2, 1)$, với $d = 7$ nó là $(8, 3)$, và với $d = 13$ nó là $(649, 180)$. Với $d = 61$, cách thử không đi đến đâu: nghiệm dương nhỏ nhất là
$$
x = 1766319049, \qquad y = 226153980 .
$$
@fig:pell-sizes ở phần sau cho thấy độ lớn của nghiệm nhỏ nhất thất thường như thế nào.

## Một lịch sử dài

@fig:pell-history đặt các sự kiện chính lên một trục thời gian. Brahmagupta, trong cuốn Brahmasphutasiddhanta năm 628, tìm ra cách kết hợp hai nghiệm của $x^2 - d y^2 = k$ và $x^2 - d y^2 = k'$ thành một nghiệm cho $kk'$ [@oconnor2002pe]. Với phép hợp thành này, ông giải được nhiều trường hợp, và ông có các quy tắc để hoàn tất công việc khi đã biết một nghiệm với $k = \pm 2$ hoặc $\pm 4$. Năm 1150, Bhaskara II đưa ra phương pháp vòng, chakravala, và giải $x^2 - 61y^2 = 1$ bằng nó [@oconnor2002pe]. Ông dùng nó một cách tự tin, gần như chắc chắn là từ kinh nghiệm, và không có chứng minh rằng nó luôn dừng.

::: figure fig:pell-history {fig=t1-pell-history width=0.95}
Một trục thời gian của phương trình Pell, không theo tỉ lệ. Các năm của Brahmagupta, Bhaskara II và Fermat theo [@oconnor2002pe]; các năm khác theo [@lenstra2002].
:::

Ở châu Âu, phương trình xuất hiện như một lời thách đố. Năm 1657, Fermat đề nghị các nhà toán học Anh giải $x^2 - d y^2 = 1$ trong trường hợp tổng quát, với $d = 61$ và $d = 109$ trong số các ví dụ của ông [@oconnor2002pe; @lenstra2002]. William Brouncker tìm ra một phương pháp mà về thực chất là phương pháp liên phân số của @sec:pell-from-cf. Wallis công bố các lá thư năm 1658. Về sau Euler đặt tên phương trình theo John Pell, người không liên quan gì đến nó; có vẻ ông đã nhầm Pell với Brouncker [@lenstra2002]. Cái tên được giữ lại.

Cả các tác giả Ấn Độ lẫn Brouncker đều không chứng minh rằng nghiệm luôn tồn tại. Lagrange đưa ra chứng minh đầu tiên trong một bài báo viết năm 1768 và in năm 1773 [@lagrange1773a; @lenstra2002]. Chứng minh của ông là lập luận liên phân số của @thm:pell-existence. Trong cùng những năm đó, Lessing tìm thấy một bài thơ Hy Lạp có bài toán đàn gia súc, được gán cho Archimedes, mà đáp số của nó ẩn chứa một phương trình Pell với $d$ có 15 chữ số. @sec:pell-cattle kể câu chuyện đó.

::: check chk:pell-history
1. Tìm nghiệm dương nhỏ nhất của $x^2 - 6y^2 = 1$ bằng cách thử $y = 1, 2, 3$.
2. Vì sao $x^2 - 4y^2 = 1$ chỉ có các nghiệm $(\pm 1, 0)$?
3. Dùng $(17, 12)$ để chặn trên $|17/12 - \sqrt 2|$.
:::
