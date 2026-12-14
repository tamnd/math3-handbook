---
title: Mũi tên và danh sách
source: content/A1-linear-algebra/01-vectors/01-arrows-and-lists.md
source_hash: "61a322f3"
translator: agent
reviewed_by: ""
---

Một con tàu rời cảng, đi 3 kilômét về phía đông và 2 kilômét về phía bắc. Đặt cảng tại gốc tọa độ của một lưới ô vuông, mỗi ô ứng với một kilômét. Chuyến đi là mũi tên từ $(0, 0)$ đến $(3, 2)$ trên @fig:vectors-opening. Một con tàu khác rời một điểm cách cảng 4 kilômét về phía đông và đi đúng chuyến như vậy. Mũi tên của nó bắt đầu tại $(4, 0)$ và kết thúc tại $(7, 2)$. Nó có điểm xuất phát khác, nhưng cùng độ dài, cùng hướng, và được mô tả bởi cùng hai số: 3 về phía đông, 2 về phía bắc.

Vậy một chuyến đi được xác định bởi hai số, và mũi tên là hình vẽ của hai số đó. Ta viết chúng thành một cột:

$$ \mathbf{v} = \begin{bmatrix} 3 \\ 2 \end{bmatrix}. $$

Cột là đối tượng để ta tính toán. Mũi tên là đối tượng để ta nhìn. Phần còn lại của chương này đi qua đi lại giữa hai đối tượng đó.

::: definition def:vector (Vectơ)
Cho $n$ là một số nguyên dương. Một **vectơ** có $n$ thành phần là một danh sách $n$ số thực $v_1, \dots, v_n$, viết thành một cột. Số $v_i$ là thành phần thứ $i$ của vectơ. Hai vectơ có $n$ thành phần bằng nhau khi các thành phần của chúng bằng nhau ở từng vị trí. Tập hợp mọi vectơ có $n$ thành phần là $\mathbb{R}^n$.
:::

Trong thư viện Lean của cuốn sách này, một vectơ có $n$ thành phần là một hàm số từ $n$ vị trí $0, 1, \dots, n - 1$ vào tập số thực. Lean đánh số các vị trí từ 0, còn sách đánh số từ 1.

::: lean def:vector
:::

Trong chương này, vectơ được ký hiệu bằng chữ in đậm, $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$, còn số được ký hiệu bằng chữ thường. Trong văn bản, để tiết kiệm chỗ, ta viết cột $\mathbf{v}$ ở trên thành $\mathbf{v} = (3, 2)$. Dấu ngoặc tròn vẫn có nghĩa là một cột.

## Hai cách nhìn

Với $n = 2$, vectơ $\mathbf{v} = (v_1, v_2)$ có một hình vẽ: mũi tên từ gốc tọa độ đến điểm có tọa độ $(v_1, v_2)$. Thành phần thứ nhất cho biết mũi tên đi bao xa theo trục $x$, thành phần thứ hai cho biết nó đi bao xa theo trục $y$. Mỗi điểm của mặt phẳng là ngọn của đúng một mũi tên như vậy, nên các vectơ của $\mathbb{R}^2$ và các điểm của mặt phẳng tương ứng một đối một. Với $n = 3$, điều tương tự đúng trong không gian với ba trục, và @fig:arrow-in-space trong @sec:dot-length-angle vẽ mũi tên của $(1, 2, 2)$.

Một mũi tên cũng có thể bắt đầu tại một điểm khác gốc tọa độ. Mũi tên từ $P = (p_1, p_2)$ đến $Q = (q_1, q_2)$ đi $q_1 - p_1$ theo trục $x$ và $q_2 - p_2$ theo trục $y$, nên nó là hình vẽ của vectơ $(q_1 - p_1, q_2 - p_2)$. Hai mũi tên cùng độ dài và cùng hướng cho cùng hai hiệu số, nên chúng là hình vẽ của cùng một vectơ. Đó là lý do mọi mũi tên màu xám trên @fig:vectors-opening đều biểu diễn $\mathbf{v}$.

::: example ex:arrow-between-points (Mũi tên nối hai điểm)
Mũi tên từ $P = (1, 2)$ đến $Q = (4, 4)$ đi $4 - 1 = 3$ về phía đông và $4 - 2 = 2$ về phía bắc. Nó biểu diễn vectơ $(3, 2)$, chính là vectơ của mũi tên từ gốc tọa độ đến $(3, 2)$. Mũi tên từ $Q$ quay về $P$ biểu diễn $(-3, -2)$, một vectơ khác: nó có cùng độ dài nhưng ngược hướng.
:::

::: example ex:vectors-in-space (Vectơ có ba thành phần)
Vectơ $\mathbf{a} = (1, 2, 2)$ trong $\mathbb{R}^3$ là mũi tên từ gốc tọa độ đến điểm cách 1 đơn vị theo trục $x$, 2 đơn vị theo trục $y$ và 2 đơn vị lên trên. Hai vectơ $(1, 2, 2)$ và $(2, 1, 2)$ có cùng các thành phần nhưng theo thứ tự khác, và chúng không bằng nhau: mũi tên của chúng chỉ đến hai điểm khác nhau.
:::

Hai vectơ $(3, 2)$ và $(3, 2, 0)$ cũng không bằng nhau, và thậm chí không so sánh được với nhau: vectơ thứ nhất thuộc $\mathbb{R}^2$, vectơ thứ hai thuộc $\mathbb{R}^3$. Một vectơ luôn đi kèm với số thành phần của nó. Tương tự, dòng “táo 4, bánh mì 1” trong một bảng chưa phải là vectơ cho đến khi ta quy định thành phần nào ứng với cái gì. Danh sách $(4, 1)$ cùng quy tắc “thành phần thứ 1 đếm táo, thành phần thứ 2 đếm bánh mì” là một vectơ. @sec:r-n dùng những vectơ như vậy cho dữ liệu.

::: pitfall
Điểm và vectơ không phải là một, dù mỗi vectơ của $\mathbb{R}^2$ ứng với một điểm. Điểm $(3, 2)$ là một vị trí; vectơ $(3, 2)$ là một bước đi, và nó có thể bắt đầu ở bất kỳ đâu. Khi bạn vẽ một vectơ không xuất phát từ gốc tọa độ, hãy kiểm tra rằng ngọn trừ gốc cho đúng các thành phần của nó.
:::

::: pitfall
Thứ tự các thành phần là quan trọng. $(2, 1)$ là 2 về phía đông và 1 về phía bắc; $(1, 2)$ là 1 về phía đông và 2 về phía bắc. Hãy đọc các thành phần của một cột từ trên xuống dưới, và ghép chúng với các trục theo thứ tự $x$, $y$, $z$.
:::

::: check chk:arrows-and-lists
1. Mũi tên từ $(2, -1)$ đến $(5, 3)$ biểu diễn vectơ nào?
2. Một mũi tên biểu diễn vectơ $(4, -2)$ và bắt đầu tại $(1, 1)$. Nó kết thúc ở đâu?
3. Hai vectơ $(0, 0)$ và $(0, 0, 0)$ có bằng nhau không?
:::
