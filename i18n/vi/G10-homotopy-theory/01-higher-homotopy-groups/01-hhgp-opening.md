---
title: "Một ánh xạ mà đồng điều không thấy"
source: content/G10-homotopy-theory/01-higher-homotopy-groups/01-hhgp-opening.md
source_hash: "21c378ba"
translator: agent
reviewed_by: ""
---

Cho $S^3 = \{ (z, w) \in \mathbb{C}^2 : |z|^2 + |w|^2 = 1 \}$, và đồng nhất $\mathbb{C}P^1$ với $S^2$. Ánh xạ Hopf là
$$ \eta \colon S^3 \to S^2 , \qquad \eta(z, w) = [z : w] . $$ {#eq:hhgp-hopf-map}
Các thớ của nó là những đường tròn. Mỗi thớ là $\{ (\lambda z, \lambda w) : |\lambda| = 1 \}$, và @fig:hhgp-opening-fibres ở đầu chương vẽ hai thớ sau một phép chiếu nổi xuống $\mathbb{R}^3$. Hai đường tròn này móc vào nhau một lần.

## Đồng điều nói gì

Đồng điều không thấy $\eta$. Các nhóm rút gọn $\tilde{H}_k(S^3)$ bằng $0$ trừ khi $k = 3$, và $\tilde{H}_k(S^2)$ bằng $0$ trừ khi $k = 2$ (@thm:exc-spheres). Vậy với mỗi $k$, một trong hai nhóm bằng $0$, và $\eta_* \colon \tilde{H}_k(S^3) \to \tilde{H}_k(S^2)$ là ánh xạ không. Một ánh xạ hằng cũng cảm sinh ánh xạ không trên mọi nhóm rút gọn. Đồng điều không phân biệt được $\eta$ với một ánh xạ hằng.

Đối đồng điều cùng với tích cup thì phân biệt được. Trong G5 bạn đã gắn một ô $4$ chiều vào $S^2$ bằng $\eta$ và nhận được $\mathbb{C}P^2$. Bình phương của một phần tử sinh của $H^2(\mathbb{C}P^2)$ sinh ra $H^4$, nên $\eta$ có bất biến Hopf bằng $\pm 1$, và $\eta$ không đồng luân không (@thm:cup-hopf-map).

Vậy một ánh xạ từ $S^3$ vào $S^2$ mang thông tin mà không nhóm đồng điều nào ghi lại. Một ánh xạ từ một mặt cầu là một đầu dò để thử. Hai đầu dò có thể như nhau sai khác đồng luân, hoặc không, và chương này biến các đầu dò thành các nhóm.

## Hai trường hợp nhỏ mà bạn đã biết

Bạn đã biết hai trường hợp.

1. Với $n = 1$, các lớp đồng luân bảo toàn điểm gốc của các ánh xạ $S^1 \to X$ lập thành nhóm cơ bản $\pi_1(X, x_0)$ của G5 (@thm:fgrp-group).
2. Các lớp của các ánh xạ $S^n \to S^n$ có một bậc (@def:cell-degree). Ánh xạ $z \mapsto z^k$ của $S^1$ có bậc $k$, và mỗi số nguyên là một bậc.

Đây là trường hợp thứ ba, và nó mới. Theo xấp xỉ tế bào, mỗi ánh xạ $S^1 \to S^2$ đều đồng luân không (@cor:cell-spheres-homotopy). Các ánh xạ $S^3 \to S^2$ thì khác. Theo kết quả ở trên, $\eta$ không đồng luân không. Về sau trong chương này, ta tìm được vô hạn lớp các ánh xạ $S^3 \to S^2$, vì bất biến Hopf nhận vô hạn giá trị trên chúng.

## Các câu hỏi của chương

Các thớ của $\eta$ móc vào nhau một lần. Với các ánh xạ $(z, w) \mapsto [z^a : w^b]$, hai thớ trên các điểm $[c : 1]$ với $c \ne 0$ móc vào nhau $a b$ lần, sai khác dấu, như Mục 1.9 chỉ ra bằng một chương trình. Từ đó có ba câu hỏi.

1. Các lớp của các ánh xạ $S^n \to X$ có lập thành một nhóm, như với $n = 1$, hay không?
2. Các nhóm này phụ thuộc vào điểm gốc như thế nào, và chúng biến đổi ra sao qua các tích, các phép phủ và các phép toán của lý thuyết đồng luân?
3. Ta có thể tính được nhóm nào trong số đó mà đồng điều chưa cho sẵn không?

Mục 1.2 và Mục 1.3 trả lời câu hỏi thứ nhất: các lớp lập thành một nhóm $\pi_n(X, x_0)$, là nhóm abel với $n \ge 2$, và $\pi_1$ tác động lên nó. Các Mục 1.4 đến 1.7 trả lời câu hỏi thứ hai. Mục 1.8 trả lời câu hỏi thứ ba trong một trường hợp: bất biến Hopf là một đồng cấu $\pi_3(S^2) \to \mathbb{Z}$, và nó gửi lớp $\eta$ thành $\pm 1$. Vậy $\pi_3(S^2)$ chứa một bản sao của $\mathbb{Z}$. Chương 2 và Chương 3 chỉ ra rằng bản sao đó là toàn bộ $\pi_3(S^2)$.

::: check chk:hhgp-opening
1. Tại sao $\eta_* \colon H_3(S^3) \to H_3(S^2)$ là ánh xạ không, mặc dù $\eta$ là toàn ánh?
2. Chỉ ra rằng thớ của $\eta$ trên $[0 : 1]$ là đường tròn $\{ (0, \lambda) : |\lambda| = 1 \}$, và tìm thớ trên $[1 : 1]$.
3. Dùng @cor:cell-spheres-homotopy để chỉ ra rằng mỗi ánh xạ $S^2 \to S^3$ đều đồng luân không.
:::
