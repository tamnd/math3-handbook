---
title: "Từ các nhóm hyperbolic đến các đa tạp 3 chiều"
source: content/G17-geometric-group-theory/11-cube-complexes/07-spcc-agol.md
source_hash: "389baa18"
translator: agent
reviewed_by: ""
---

Lớp các nhóm có một nhóm con chỉ số hữu hạn nằm trong một nhóm Artin vuông góc lớn đến đâu? Trong mục này ta phát biểu các định lý mà không chứng minh (@fig:spcc-chain). Cùng nhau, chúng trả lời các câu hỏi về đa tạp $3$ chiều đã mở trong nhiều thập niên. Một đa tạp đóng là đa tạp compact không có biên. Nó là *hyperbolic* nếu nó là một thương $\mathbb{H}^3/G$ theo một nhóm $G$ gồm các phép đẳng cự tác động tự do và riêng. Khi đó $G = \pi_1(M)$ tác động lên $\mathbb{H}^3$ một cách hình học (@cor:qiso-universal-cover). Mỗi tam giác của $\mathbb{H}^3$ nằm trong một mặt phẳng $\mathbb{H}^2$, nên các tam giác của nó mỏng như các tam giác của $\mathbb{H}^2$, và $G$ là một nhóm hyperbolic.

::: figure fig:spcc-chain {fig=g17-spcc-chain width=1.0}
Chuỗi định lý của mục này. Mỗi ô là một tính chất của nhóm hoặc của đa tạp, và mỗi mũi tên là một định lý.
:::

*Bước 1: các mặt.* Cho $M$ là một đa tạp $3$ chiều hyperbolic đóng. Kahn và Markovic đã chứng tỏ rằng có một mặt hyperbolic đóng $S$ và một ánh xạ liên tục $S \to M$ là đơn ánh trên các nhóm cơ bản [@kahnmarkovic2012, Theorem 1.2]. Các mặt của họ gần như phẳng: nhóm của $S$ tác động lên $\mathbb{H}^3$ gần giống như trên một mặt phẳng [@kahnmarkovic2012, Theorem 1.1].

*Bước 2: các khối lập phương.* Mỗi nhóm mặt như vậy cắt $\mathbb{H}^3$ thành hai phần lớn, dọc theo một mặt gần một mặt phẳng. Bergeron và Wise dùng việc các lát cắt này tách hai điểm bất kỳ ở vô cực, và họ đưa các lát cắt vào phép dựng của Sageev ở Mục 11.3.

::: theorem thm:spcc-cubulation (Bergeron và Wise)
Nhóm cơ bản của một đa tạp $3$ chiều hyperbolic đóng tác động tự do và đối compact lên một phức lập phương CAT(0).
:::

Đây là [@bergeronwise2012, Theorem 5.3].

*Bước 3: các phủ đặc biệt.* Định lý tiếp theo là của Agol [@agol2013, Theorem 1.1]. Chứng minh của nó dùng các kết quả của Wise về các nhóm hyperbolic được dựng từ các nhóm nhỏ hơn dọc theo các nhóm con tựa lồi [@wise2021].

::: theorem thm:spcc-agol (Agol)
Cho $G$ là một nhóm hyperbolic tác động riêng và đối compact lên một phức lập phương CAT(0) $X$. Khi đó $G$ có một nhóm con $F$ có chỉ số hữu hạn tác động tự do lên $X$, và $X/F$ là một phức lập phương đặc biệt.
:::

*Bước 4: các hệ quả.* Cho $Y$ là một phức lập phương đặc biệt compact. Nếu $\pi_1(Y) \neq 1$ thì có một toàn cấu từ $\pi_1(Y)$ lên $\mathbb{Z}$ [@haglundwise2008, Theorem 1.5]. Nếu $\pi_1(Y)$ là hyperbolic thì mỗi nhóm con tựa lồi của nó tách được [@haglundwise2008, Theorem 1.3].

::: corollary cor:spcc-betti (Số Betti thứ nhất ảo)
Mỗi đa tạp $3$ chiều hyperbolic đóng $M$ có một phủ hữu hạn $M'$ có số Betti thứ nhất dương.
:::

::: proof
Nhóm $G = \pi_1(M)$ là hyperbolic và vô hạn. Theo @thm:spcc-cubulation và @thm:spcc-agol, có một nhóm con $F$ có chỉ số hữu hạn là nhóm cơ bản của một phức lập phương đặc biệt compact. Nó vô hạn, nên nó có một toàn cấu lên $\mathbb{Z}$. Đặt $M' = \mathbb{H}^3/F$. Đây là một phủ hữu hạn của $M$, và $H_1(M'; \mathbb{Z})$ là abel hóa của $F$. Vậy nó có một thương $\mathbb{Z}$.
:::

Agol đã thu được nhiều hơn. Mỗi đa tạp $3$ chiều đóng phi cầu có một phủ hữu hạn chứa một mặt đóng nhúng có giống dương với nhóm cơ bản đơn ánh [@agol2013, Theorem 9.1]. Mỗi đa tạp $3$ chiều hyperbolic đóng có một phủ hữu hạn là một phân thớ các mặt trên một đường tròn. Mọi nhóm con hữu hạn sinh của nhóm của đa tạp ban đầu đều tách được [@agol2013, Theorem 9.2].

## Các giả thiết

*Hyperbolic.* @thm:spcc-agol sai nếu bỏ từ này. Có các nhóm đơn vô hạn tác động riêng và đối compact lên một tích của các cây, như Agol nhận xét sau định lý của ông. Một nhóm đơn vô hạn không có nhóm con chỉ số hữu hạn nào ngoài chính nó, và nó không hữu hạn thặng dư. Vậy theo @cor:spcc-separable, nó không là nhóm con của bất kỳ $A_\Gamma$ nào.

*Các khối lập phương.* Ta chưa biết có phải mọi nhóm hyperbolic đều hữu hạn thặng dư hay không. Mục 4.8 nói về các văn bản năm 2026 khẳng định rằng có các phản ví dụ, và ta chưa kiểm tra chúng. Theo @thm:spcc-agol, một nhóm như vậy không tác động riêng và đối compact lên phức lập phương CAT(0) nào. Nếu có một tác động như thế thì nhóm này có một nhóm con hữu hạn thặng dư $F$ có chỉ số hữu hạn. Các nhóm con có chỉ số hữu hạn trong $F$ cũng có chỉ số hữu hạn trong $G$, và giao của chúng là $1$, nên $G$ là hữu hạn thặng dư.

::: check chk:spcc-agol
1. Bước nào trong bốn bước dùng việc $M$ có số chiều $3$?
2. Cho $G$ là nhóm hyperbolic, và cho nó tác động riêng và đối compact lên một phức lập phương CAT(0). Vì sao $G$ là hữu hạn thặng dư?
:::
