---
title: Định lý Lusin
source: content/N6-measure/04-measurable-functions/06-mfn-lusin.md
source_hash: "6c295d9b"
translator: agent
reviewed_by: ""
---

Một hàm đo được có thể gián đoạn tại mọi điểm. Định lý Lusin nói rằng nó vẫn liên tục trên một tập đóng có phần bù với độ đo nhỏ. Đây là khẳng định thứ hai, sau định lý Egorov, rằng các hàm đo được gần như đẹp.

## Một trường hợp cụ thể

Hàm Dirichlet $\mathbf{1}_{\mathbb{Q}}$ gián đoạn tại mỗi điểm của $\mathbb{R}$. Liệt kê các số hữu tỉ thành $q_1, q_2, \dots$, cố định $\varepsilon > 0$, và đặt $U = \bigcup_k (q_k - \varepsilon 2^{-k-1}, q_k + \varepsilon 2^{-k-1})$. Tập mở này chứa $\mathbb{Q}$, và $m(U) \le \sum_k \varepsilon 2^{-k} = \varepsilon$. Tập $F = \mathbb{R} \setminus U$ đóng và không chứa số hữu tỉ nào, nên $\mathbf{1}_{\mathbb{Q}} = 0$ trên $F$. Thu hẹp của $\mathbf{1}_{\mathbb{Q}}$ lên $F$ là hằng số $0$, một hàm liên tục trên $F$.

Thu hẹp liên tục khi xem như một hàm trên $F$. Điều này không làm cho $\mathbf{1}_{\mathbb{Q}}$ liên tục tại các điểm của $F$, vì gần mỗi điểm của $F$ đều có các số hữu tỉ nằm trong $U$.

@fig:mfn-lusin minh họa định lý cho một hàm có hai bước nhảy. Bỏ đi các khoảng mở nhỏ quanh các bước nhảy. Trên tập đóng còn lại, hàm liên tục, và có một hàm liên tục trên toàn $[0, 1]$ trùng với nó ở đó.

::: figure fig:mfn-lusin {fig=n6-mfn-lusin width=0.8}
Hàm bậc thang $f = \frac12 \mathbf{1}_{[1/3, 2/3)} + \mathbf{1}_{[2/3, 1]}$ trên $[0, 1]$ với các khoảng mở nhỏ có độ dài $0.06$ quanh các bước nhảy của nó, được tô bóng. Trên tập đóng $F$ còn lại, $f$ liên tục, được vẽ nét đậm. Hàm nét đứt $g$ liên tục trên $[0, 1]$, bằng $f$ trên $F$, và tuyến tính qua hai khe hở.
:::

## Định lý

::: theorem thm:mfn-lusin (Lusin)
Cho $f : \mathbb{R} \to \mathbb{R}$ đo được Lebesgue và cho $\varepsilon > 0$. Có một tập đóng $F \subseteq \mathbb{R}$ với $m(\mathbb{R} \setminus F) < \varepsilon$ sao cho thu hẹp của $f$ lên $F$ liên tục. Cũng có một hàm liên tục $g : \mathbb{R} \to \mathbb{R}$ với $g = f$ trên $F$.
:::

::: proof
Bước 1: hàm đơn giản. Cho $f = \sum_{i=1}^k a_i \mathbf{1}_{A_i}$ ở dạng chuẩn. Theo khẳng định 4 của @thm:omeas-regularity có các tập đóng $F_i \subseteq A_i$ với $m(A_i \setminus F_i) < \varepsilon / k$. Đặt $F = F_1 \cup \dots \cup F_k$, một tập đóng. Phần bù của nó là hợp của các tập $A_i \setminus F_i$, nên $m(\mathbb{R} \setminus F) < \varepsilon$. Các tập $F_i$ rời nhau và đóng. Vậy mỗi $F_i$ mở trong $F$, vì phần bù của nó trong $F$ là tập đóng $\bigcup_{j \ne i} F_j$. Hàm $f$ không đổi trên mỗi $F_i$, nên $f$ liên tục trên $F$.

Bước 2: thu hẹp. Đặt $h = \arctan \circ f$, một hàm đo được có giá trị trong $(-\frac{\pi}{2}, \frac{\pi}{2})$. Áp dụng @thm:mfn-simple-approx cho $h + \frac{\pi}{2}$, vốn bị chặn bởi $\pi$. Điều này cho các hàm đơn giản $\psi_n$ với $\psi_n \to h$ đều trên $\mathbb{R}$. Theo bước 1 có các tập đóng $G_n$ với $m(\mathbb{R} \setminus G_n) < \varepsilon 2^{-n}$ mà trên đó $\psi_n$ liên tục. Đặt $F = \bigcap_n G_n$, một tập đóng với $m(\mathbb{R} \setminus F) < \sum_n \varepsilon 2^{-n} = \varepsilon$. Trên $F$ mỗi $\psi_n$ liên tục, và $\psi_n \to h$ đều. Giới hạn đều của các hàm liên tục là liên tục, nên $h$ liên tục trên $F$, và $f = \tan \circ h$ cũng vậy.

Bước 3: mở rộng. Đường thẳng thực là một không gian mêtric, nên nó chuẩn tắc, và $F$ đóng. Theo @thm:ury-tietze-unbounded, hàm liên tục $f|_F$ có một mở rộng liên tục $g : \mathbb{R} \to \mathbb{R}$.
:::

Trên $\mathbb{R}$, bước 3 không cần một định lý tổng quát nào. Phần bù của $F$ là một hợp đếm được của các khoảng mở rời nhau, và ta có thể nối các giá trị của $f$ tại hai đầu của mỗi khoảng bị chặn bằng một đoạn thẳng, như trong @fig:mfn-lusin. Trên một khoảng không bị chặn ta dùng một hằng số. Cùng chứng minh này đúng trên $\mathbb{R}^n$ khi độ đo Lebesgue ở đó có tính chính quy của @thm:omeas-regularity.

Định lý Lusin cùng với định lý Egorov cho ba nguyên lý mà J. E. Littlewood đã phát biểu: mọi tập đo được gần như là một hợp hữu hạn các khoảng (Chương 3), mọi hàm đo được gần như liên tục, và mọi dãy hội tụ các hàm đo được gần như hội tụ đều.

::: check chk:mfn-lusin
1. Cho $f = \mathbf{1}_{[0, 1]}$ trên $\mathbb{R}$. Tìm một tập đóng $F$ với $m(\mathbb{R} \setminus F) < 0.01$ mà trên đó $f$ liên tục, và một hàm liên tục $g$ với $g = f$ trên $F$.
2. Trong định lý, ta có thể đòi $m(\mathbb{R} \setminus F) = 0$ không? Hãy xét $f = \mathbf{1}_{[0, \infty)}$.
:::
