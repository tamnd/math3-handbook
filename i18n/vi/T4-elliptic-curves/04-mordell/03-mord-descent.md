---
title: Định lý xuống thang
source: content/T4-elliptic-curves/04-mordell/03-mord-descent.md
source_hash: "11956112"
translator: agent
reviewed_by: ""
---

Phép xuống thang của Fermat dựng các nghiệm ngày càng nhỏ cho đến khi không còn nghiệm nào (@prop:dio-descent). Chứng minh của Mordell chạy nó theo chiều thuận: từ một điểm, nó dựng các điểm có độ cao nhỏ hơn, cho đến khi độ cao rơi xuống dưới một chặn. Lập luận chỉ dùng nhóm và độ cao, nên ta phát biểu nó cho một nhóm abel trừu tượng $\Gamma$.

::: theorem thm:mord-descent (Định lý xuống thang)
Cho $\Gamma$ là một nhóm abel, và cho $h : \Gamma \to \mathbb{R}$ là một hàm với $h(P) \geq 0$ với mọi $P \in \Gamma$. Giả sử các điều sau.

(a) Với mọi số thực $B$, tập $\{P \in \Gamma : h(P) \leq B\}$ hữu hạn.

(b) Với mọi $Q \in \Gamma$, có một số thực $\kappa_Q$ sao cho $h(P + Q) \leq 2h(P) + \kappa_Q$ với mọi $P \in \Gamma$.

(c) Có một số thực $\kappa$ sao cho $h(2P) \geq 4h(P) - \kappa$ với mọi $P \in \Gamma$.

(d) Nhóm thương $\Gamma/2\Gamma$ hữu hạn.

Khi đó $\Gamma$ hữu hạn sinh. Nếu $Q_1, \dots, Q_n$ là các đại diện của các lớp kề của $2\Gamma$, thì $\Gamma$ được sinh bởi $Q_1, \dots, Q_n$ và tập hữu hạn $S = \{R \in \Gamma : h(R) \leq \kappa + \kappa'\}$, trong đó $\kappa' = \max_i \kappa_{-Q_i}$.
:::

Đây là **định lý xuống thang**. Các hằng số có thể mang dấu bất kỳ. Chứng minh cho thấy $S$ khác rỗng, nên thực ra $\kappa + \kappa' \geq 0$.

::: proof
Cố định $P \in \Gamma$, và đặt $B = \kappa + \kappa'$. Chứng minh là một thuật toán viết $P$ theo các $Q_i$ và theo $S$.

1. Đặt $P_0 = P$ và $j = 0$.
2. Nếu $h(P_j) \leq B$, dừng.
3. Tìm lớp kề của $2\Gamma$ chứa $P_j$, chẳng hạn $P_j \in Q_{i_j} + 2\Gamma$. Chọn $P_{j+1}$ với $P_j = Q_{i_j} + 2P_{j+1}$.
4. Tăng $j$ thêm 1 và quay lại bước 2.

Mỗi bước làm độ cao nhỏ đi. Theo (c) rồi (b) với $Q = -Q_{i_j}$,
$$ 4h(P_{j+1}) \leq h(2P_{j+1}) + \kappa = h(P_j - Q_{i_j}) + \kappa \leq 2h(P_j) + \kappa' + \kappa . $$
Vậy $h(P_{j+1}) \leq \tfrac12 h(P_j) + \tfrac14 B$. Ở bước 3 ta có $h(P_j) > B$, nên $\tfrac14 B < \tfrac14 h(P_j)$ và
$$ h(P_{j+1}) < \tfrac34 h(P_j) . $$
Vậy các độ cao $h(P_j)$ giảm ngặt chừng nào thuật toán còn chạy. Khi đó các điểm $P_j$ đôi một khác nhau, và chúng nằm trong tập $\{R : h(R) \leq h(P)\}$, tập này hữu hạn theo (a). Vậy thuật toán dừng tại một $m$ nào đó, với $h(P_m) \leq B$, tức là $P_m \in S$.

Bây giờ đi ngược lên chuỗi. Thế mỗi đẳng thức $P_j = Q_{i_j} + 2P_{j+1}$ vào đẳng thức trước nó cho
$$ P = Q_{i_0} + 2Q_{i_1} + 4Q_{i_2} + \dots + 2^{m-1}Q_{i_{m-1}} + 2^mP_m . $$
Vậy $P$ nằm trong nhóm con sinh bởi các $Q_i$ và bởi $S$. Vì $P$ bất kỳ, chúng sinh ra $\Gamma$. Tập $S$ hữu hạn theo (a), nên $\Gamma$ hữu hạn sinh.
:::

Chứng minh mang tính kiến thiết khi đã biết các lớp kề của $2\Gamma$. Tìm $P_{j+1}$ với $2P_{j+1} = P_j - Q_{i_j}$ nghĩa là chia đôi một điểm, mà trên một đường cong thì đó là giải một phương trình bậc 4 cho $x(P_{j+1})$.

## Một phép xuống thang trên đường cong có chuẩn dẫn 37

Trên $y^2 + y = x^3 - x$, cho $\Gamma = \mathbb{Z}P$ là nhóm con sinh bởi $P = (0, 0)$, với độ cao ngây thơ. Nó là nhóm cyclic vô hạn, như @sec:mord-statement đã chứng tỏ, và các bổ đề về độ cao của @sec:mord-height-lemmas cho nó (b) và (c). Các lớp kề của $2\Gamma$ là $2\Gamma$ và $P + 2\Gamma$, với các đại diện $O$ và $P$. Bắt đầu phép xuống thang tại $20P$, có độ cao $20.34$ (@fig:mord-descent).

- $20P = O + 2 \cdot 10P$, nên $P_1 = 10P$, có độ cao $5.08$.
- $10P = O + 2 \cdot 5P$, nên $P_2 = 5P$, có độ cao $1.39$.
- $5P = P + 2 \cdot 2P$, nên $P_3 = 2P$, có độ cao 0.

Ở mỗi bước, độ cao giảm khoảng 4 lần, như (c) dự đoán. Chứng minh dừng ngay khi độ cao không quá $\kappa + \kappa'$. Ta chưa tính các hằng số này cho đường cong này, nên hình vẽ chạy phép chia đôi xuống đến độ cao 0.

::: figure fig:mord-descent {fig=t4-mord-descent width=0.9}
Phép xuống thang từ $20P$ trên $y^2 + y = x^3 - x$, với $P = (0, 0)$. Mỗi bước trừ đi một đại diện lớp kề, $O$ hoặc $P$, rồi chia đôi. Các độ cao giảm từ $20.34$ xuống $5.08$, $1.39$ và 0.
:::

## Vì sao cần từng giả thiết

Bỏ (a), (c) hoặc (d) thì định lý không còn đúng. Trong mỗi ví dụ dưới đây, nhóm không hữu hạn sinh, và đúng một giả thiết không thỏa.

- Nhóm $(\mathbb{Q}, +)$ với $h = 0$ có (b) và (c), và $\mathbb{Q}/2\mathbb{Q} = 0$. Tính chất (a) không thỏa.
- Nhóm $(\mathbb{Q}, +)$ với độ cao $h$ của @def:mord-height có (a) và (d), và (b) đúng vì $H(x + y) \leq 2H(x)H(y)$. Tính chất (c) không thỏa, vì $h(2x) \leq h(x) + \log 2$.
- Nhóm $\mathbb{Z}^{\infty}$ gồm các dãy hữu hạn $v = (v_1, v_2, \dots)$ các số nguyên, với $h(v) = \sum_{i \geq 1} i v_i^2$, có (a), (b) và (c). Ở đây $h(2v) = 4h(v)$, nhưng $\Gamma/2\Gamma$ vô hạn.

Với $E(\mathbb{Q})$, các tính chất (a) đến (c) đến từ độ cao ngây thơ. Tính chất (a) là @prop:mord-finite-height, còn (b) và (c) là các bổ đề về độ cao của mục sau. Tính chất (d) cần phần số học của @sec:mord-weak và @sec:mord-general.

::: check chk:mord-descent
1. Chạy phép xuống thang trong $\Gamma = \mathbb{Z}$ với $h(n) = n^2$ và các đại diện 0 và 1, bắt đầu từ 13.
2. Trong cùng bối cảnh đó, chứng tỏ rằng (b) đúng với $\kappa_Q = 2Q^2$ và (c) đúng với $\kappa = 0$.
3. Trong chứng minh, vì sao chặn $h(P_{j+1}) < \tfrac34 h(P_j)$ cần $h(P_j) > B$?
:::
