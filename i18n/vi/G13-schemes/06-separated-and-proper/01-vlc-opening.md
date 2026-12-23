---
title: "Giới hạn"
source: content/G13-schemes/06-separated-and-proper/01-vlc-opening.md
source_hash: "e9623d3f"
translator: agent
reviewed_by: ""
---

## Một điểm chuyển động là một cấu xạ

Cho $k$ là một trường. Một điểm chuyển động trên đường thẳng afin là một hàm của thời gian $t$, chẳng hạn $t \mapsto t^2$ hoặc $t \mapsto 1/t$. Ta chỉ quan tâm đến các thời điểm gần $0$. Vì vậy ta lấy các hàm là thương của các đa thức, và cho phép một cực điểm tại $0$. Đây là các phần tử của trường $K = k(t)$. Các hàm không có cực điểm tại $0$ tạo thành vành $R = k[t]_{(t)}$. Nó là một [[discrete-valuation-ring|vành định giá rời rạc]] với trường các thương $K$.

Một điểm chuyển động với tọa độ $\varphi \in K$ là đồng cấu $k[x] \to K$, $x \mapsto \varphi$. Theo ngôn ngữ của các lược đồ, đó là một cấu xạ $a : \operatorname{Spec} K \to \mathbb{A}^1_k$. Lược đồ $\operatorname{Spec} R$ có hai điểm. Điểm tổng quát mang $\operatorname{Spec} K$, và điểm đóng là thời điểm $t = 0$. Vậy $\operatorname{Spec} R$ là $\operatorname{Spec} K$ cùng với thời điểm $0$.

Điều này cho một dạng chính xác của câu hỏi. Cho $X$ là một $k$-lược đồ và $a : \operatorname{Spec} K \to X$ là một $k$-cấu xạ. Có một $k$-cấu xạ $c : \operatorname{Spec} R \to X$ nào mà hợp thành với $\operatorname{Spec} K \to \operatorname{Spec} R$ là $a$ không? Nếu có một cấu xạ như vậy thì ta gọi ảnh của điểm đóng là một *giới hạn* của $a$. Không có khoảng cách nào trong định nghĩa này. Thông tin duy nhất về “gần $0$” là vành $R$, tức là việc biết những hàm nào có cực điểm.

## Hai, không có và một

::: example ex:vlc-three-schemes (Một chuyển động trong bốn lược đồ)
Cho $a$ là điểm với tọa độ $t$.

1. *Đường thẳng afin.* Một cấu xạ $\operatorname{Spec} R \to \mathbb{A}^1_k$ là một phần tử của $R$. Vì $t \in R$, có một thác triển $c$, và giá trị của nó tại $t = 0$ là gốc tọa độ. Điểm với tọa độ $1/t$ không có giới hạn trong $\mathbb{A}^1_k$, vì $1/t \notin R$.
2. *Đường thẳng bỏ đi gốc tọa độ.* Nó là $\operatorname{Spec} k[x, x^{-1}]$. Một cấu xạ từ $\operatorname{Spec} R$ là một phần tử khả nghịch của $R$. Phần tử $t$ không khả nghịch, nên $a$ không có giới hạn.
3. *Đường thẳng có hai gốc.* Nó có hai mảnh $U_1$ và $U_2$, cả hai đẳng cấu với đường thẳng afin (@ex:schm-two-origins). Một cấu xạ $c$ từ phổ của một vành địa phương có ảnh nằm trong một mảnh afin (@eq:schm-local-in-affine). Trong mỗi mảnh có một thác triển của $a$, theo phần 1. Trong $U_1$ giới hạn là gốc thứ nhất $o_1$, và trong $U_2$ nó là gốc thứ hai $o_2$. Vậy $a$ có hai giới hạn.
4. *Đường thẳng xạ ảnh.* Theo @thm:schm-local-points, một cấu xạ $\operatorname{Spec} R \to \mathbb{P}^1$ là một cặp $(b_0, b_1)$ gồm các phần tử của $R$, sai khác các phần tử khả nghịch của $R$. Trong cặp phải có một phần tử khả nghịch. Các chuyển động $(1 : t)$ và $(1 : 1/t)$ đều được cho bởi các cặp như vậy, vì $(1 : 1/t) = (t : 1)$. Tại $t = 0$ ta đọc ra các giới hạn $(1 : 0)$ và $(0 : 1)$.
:::

Trong phần 4 giới hạn là duy nhất. Cho $(b_0, b_1)$ và $(\lambda b_0, \lambda b_1)$ là hai cặp như vậy của cùng một điểm, với $\lambda \in K^\times$. Cặp thứ nhất có một phần tử khả nghịch $b_i$, nên $\lambda = \lambda b_i/b_i$ nằm trong $R$. Do đối xứng, $1/\lambda$ nằm trong $R$. Vậy $\lambda$ là một phần tử khả nghịch của $R$, và hai cặp có cùng một giá trị tại $t = 0$.

::: pitfall pit:vlc-limit-topology
Một giới hạn theo nghĩa này không phải là một giới hạn trong tôpô Zariski. Trong tôpô Zariski của $\mathbb{A}^1_{\mathbb{C}}$, dãy $1, 2, 3, \dots$ hội tụ đến mọi điểm. Ở đây từ giới hạn gắn với một cấu xạ từ $\operatorname{Spec} K$ và một vành $R$, chứ không gắn với một dãy các điểm.
:::

## Cùng câu hỏi ấy cho các số

Thay $k[t]_{(t)}$ bằng $\mathbb{Z}_{(p)}$ với một số nguyên tố $p$. Đây là vành các phân số không có $p$ trong mẫu số. Trường các thương của nó là $\mathbb{Q}$, và trường thặng dư của nó là $\mathbb{F}_p$. Một điểm hữu tỉ $\operatorname{Spec}\mathbb{Q} \to \mathbb{A}^1_{\mathbb{Z}}$ là một số hữu tỉ. “Giá trị tại thời điểm $0$” bây giờ là số dư của nó modulo $p$.

Số $3/5$ có số dư modulo $2$, $3$ và $7$, và không có số dư modulo $5$. Trên đường thẳng xạ ảnh, nó là điểm $(5 : 3)$. Modulo $5$, điểm này là $(0 : 1)$, tức là điểm ở vô cực. Bạn đã thấy đường đi này trên mọi số nguyên tố trong hình đầu tiên của Chương 3 (@fig:schm-opening). Ở cuối @sec:schm-projective-points, đường đi của một điểm của $\mathbb{P}^n$ chạy trên toàn bộ $\operatorname{Spec}\mathbb{Z}$. Đây là tính chất mà bây giờ ta nghiên cứu.

## Hai câu hỏi

Với một cấu xạ $X \to S$ và một vành như $R$, ta có hai câu hỏi.

- Một điểm chuyển động có *nhiều nhất một* giới hạn không? Câu trả lời là không khi có các điểm của $X$ bị nhân đôi. Điều này dẫn đến các cấu xạ tách (@sec:vlc-separated đến @sec:vlc-valuative-separated).
- Một điểm chuyển động có *ít nhất một* giới hạn không? Câu trả lời là không khi có các điểm của $X$ bị thiếu. Điều này dẫn đến các cấu xạ riêng (@sec:vlc-proper đến @sec:vlc-curves).

Các vành định giá rời rạc không đủ cho mọi lược đồ. Trong trường hợp tổng quát, ta cần các vành $R$ với trường các thương $K$ sao cho với mỗi $\varphi \in K^\times$, một trong hai phần tử $\varphi$ và $1/\varphi$ nằm trong $R$. Đây là các [[valuation-ring|vành định giá]] (@def:dede-valuation-ring). Với chúng, mỗi $\varphi$ có một giá trị tại điểm đóng, hoặc $1/\varphi$ có giá trị $0$ ở đó.

::: check chk:vlc-opening
1. Trong các chuyển động $t^2 + 1$, $(t + 1)/t$ và $t/(t + t^2)$ trên $\mathbb{A}^1_k$, những chuyển động nào có giới hạn? Tìm giới hạn đó.
2. Cho $X$ là mặt phẳng bỏ đi gốc tọa độ. Chuyển động $(t, t^2)$ có giới hạn trong $X$ không? Còn chuyển động $(t, 1 + t)$ thì sao?
3. Dán hai bản sao của $\mathbb{A}^1_k$ dọc theo $\mathbb{A}^1_k \setminus \{0\}$ bằng $u = 1/t$. Bạn được lược đồ nào? Vì sao ở đó chuyển động $t$ có một giới hạn, mặc dù đường thẳng có hai gốc có cùng các mảnh?
4. Với những số nguyên tố $p$ nào thì $7/12$ có giới hạn trong $\mathbb{A}^1_{\mathbb{Z}}$? Tìm giới hạn với $p = 5$.
:::
