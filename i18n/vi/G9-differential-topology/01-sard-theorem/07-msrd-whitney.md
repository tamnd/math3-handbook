---
title: "Mọi đa tạp là một tập đóng trong một không gian Euclid"
source: content/G9-differential-topology/01-sard-theorem/07-msrd-whitney.md
source_hash: "08307511"
translator: agent
reviewed_by: ""
---

G4 đã nhúng mỗi đa tạp compact $n$ chiều vào $\mathbb{R}^{2n+1}$ (@thm:pou-whitney). Một đa tạp không compact có thể quay trở lại gần chính nó.

::: example ex:msrd-closed-curves (Ba đường cong)
1. Ánh xạ $t \mapsto (t, \sin t)$ là một phép nhúng của $\mathbb{R}$ vào mặt phẳng, và ảnh là tập đóng.
2. Đường xoắn ốc $t \mapsto (e^t\cos t, e^t\sin t)$ là một phép dìm đơn ánh. Khi $t \to -\infty$ nó tiến tới gốc tọa độ, nên ảnh không phải là tập đóng. Ánh xạ này không phải là ánh xạ riêng: nghịch ảnh của đĩa đơn vị đóng là $(-\infty, 0]$.
3. Khi thêm một tọa độ, đường xoắn ốc trở thành $t \mapsto (e^t\cos t, e^t\sin t, t)$. Đây là một ánh xạ riêng, và ảnh của nó đóng trong $\mathbb{R}^3$.
:::

Một phép dìm đơn ánh và là ánh xạ riêng thì là một phép nhúng có ảnh đóng (@thm:sie-proper-embedding). Ta gọi nó là một **phép nhúng Whitney đóng** nếu không gian đích là một không gian Euclid. Đường cong thứ ba cho thấy cách biến một ánh xạ thành ánh xạ riêng: ta thêm một [[exhaustion-function|hàm vét cạn]] làm tọa độ. Sau đó ta hạ số chiều bằng các phép chiếu.

## Các phép chiếu

Với một vectơ đơn vị $a \in S^{N-1}$, gọi $\pi_a(x) = x - (x \cdot a)a$ là phép chiếu của $\mathbb{R}^N$ lên siêu phẳng $a^\perp \cong \mathbb{R}^{N-1}$. "Hầu hết mọi hướng" nghĩa là mọi $a$ nằm ngoài một tập có độ đo không trong $S^{N-1}$.

::: lemma lem:msrd-projection (Phép chiếu theo hầu hết mọi hướng) {lean="none: Mathlib có phép nhúng của một đa tạp compact vào một không gian Euclid nào đó, nhưng không có phép chiếu xuống số chiều thấp hơn"}
Cho $M$ là một đa tạp trơn $n$ chiều và $F \colon M \to \mathbb{R}^N$ là một phép dìm.

1. Nếu $N \geq 2n + 1$ thì với hầu hết mọi hướng $a$, ánh xạ $\pi_a \circ F$ là một phép dìm.
2. Nếu $N \geq 2n + 2$ và $F$ là đơn ánh thì với hầu hết mọi hướng $a$, ánh xạ $\pi_a \circ F$ là một phép dìm đơn ánh.
3. Cho $F$ là ánh xạ riêng, và giả sử mọi điểm của $F(M)$ cách một đường thẳng $\mathbb{R}e$ với $|e| = 1$ một khoảng không vượt quá $R$. Nếu $a \neq \pm e$ thì $\pi_a \circ F$ là ánh xạ riêng, và các điểm thuộc ảnh của nó cách đường thẳng sinh bởi $\pi_a(e)$ một khoảng không vượt quá $R$.
:::

::: proof
1. Với $n = 0$ mọi ánh xạ đều là phép dìm. Cho $n \geq 1$. Hàm trơn $|dF(v)|^2$ trên phân thớ tiếp xúc $TM$ có giá trị chính quy $1$, vì tại các điểm $v$ có giá trị này, đạo hàm của nó dọc theo tia qua $v$ bằng $2$. Vậy các vectơ với $|dF(v)| = 1$ tạo thành một đa tạp $T^1$ có số chiều $2n - 1$ (@thm:tgt-tangent-bundle, @thm:sie-regular-level-set). Hạt nhân của $\pi_a$ là $\mathbb{R}a$. Vậy $\pi_a \circ F$ là một phép dìm nếu $a$ không nằm trong ảnh của ánh xạ $T^1 \to S^{N-1}$, $v \mapsto dF(v)$. Vì $2n - 1 < N - 1$, ảnh này có độ đo không (@prop:pou-mini-sard).
2. Ánh xạ $\pi_a \circ F$ là đơn ánh nếu $a$ không nằm trong ảnh của
$$ \{ (p, q) \in M \times M : p \neq q \} \to S^{N-1} , \qquad (p, q) \mapsto \frac{F(p) - F(q)}{|F(p) - F(q)|} . $$ {#eq:msrd-secants}
Miền xác định có số chiều $2n < N - 1$. Vậy ảnh có độ đo không.
3. Viết $F(p) = s(p)e + w(p)$ với $w(p) \perp e$ và $|w(p)| \leq R$. Khi đó $\pi_a(F(p)) = s(p)\pi_a(e) + \pi_a(w(p))$, và một phép chiếu không làm tăng độ dài. Từ đó ta được khẳng định về khoảng cách. Ta cũng được $|\pi_a(F(p))| \geq |s(p)| \, |\pi_a(e)| - R$, trong đó $|\pi_a(e)| > 0$ vì $a \neq \pm e$. Vậy nghịch ảnh của một tập compact qua $\pi_a \circ F$ là tập đóng, và $s$ bị chặn trên đó. Khi đó $F$ cũng bị chặn trên đó. Vì $F$ là ánh xạ riêng, nghịch ảnh này compact.
:::

@fig:msrd-projection cho thấy các hướng đối với một nút trong $\mathbb{R}^3$. Ở đây $n = 1$ và $N = 3$, nên phần 1 áp dụng được còn phần 2 thì không. Các cát tuyến lấp đầy một miền của mặt cầu.

::: figure fig:msrd-projection {fig=g9-msrd-projection width=0.95}
(a) Một nút trong không gian. (b) Nửa trước của mặt cầu các hướng. Các đường cong là các hướng của các tiếp tuyến, và các chấm là các hướng của các cát tuyến. Phép chiếu theo hướng của tiếp tuyến không phải là phép dìm, và phép chiếu theo hướng của cát tuyến có điểm kép.
:::

## Định lý

::: theorem thm:msrd-whitney (Định lý nhúng Whitney) {lean="none: Mathlib chỉ có phép nhúng của một đa tạp compact vào một không gian Euclid nào đó (exists_embedding_euclidean_of_compact)"}
Cho $M$ là một đa tạp trơn $n$ chiều, compact hoặc không compact. Khi đó có một phép nhúng trơn của $M$ vào $\mathbb{R}^{2n+1}$ có ảnh đóng, và một phép dìm của $M$ vào $\mathbb{R}^{2n}$.
:::

::: proof
Ta cắt $M$ thành các lớp compact và nhúng từng lớp. Các lớp chẵn và các lớp lẻ được dùng các tọa độ riêng, và một hàm vét cạn là một tọa độ nữa. Cuối cùng ta chiếu.

Cho $M \neq \varnothing$, và cho $\rho \colon M \to [1, \infty)$ là một hàm vét cạn trơn (@prop:pou-exhaustion). Với $j = 1, 2, \dots$, lớp $L_j = \rho^{-1}([j, j+1])$ compact, và các lớp phủ $M$. Gọi $W_j$ là tập mở gồm các điểm với $j - \frac13 < \rho < j + \frac43$.

*Một lớp.* Lấy hữu hạn bản đồ $(U_i, \varphi_i)$ và các tập mở $O_i$ với $\bar{O}_i \subseteq U_i$ sao cho các tập $O_i$ phủ $L_j$. Cho $\beta_i$ là một hàm bướu bằng $1$ trên $\bar{O}_i$ và có giá nằm trong $U_i$. Như trong @eq:pou-compact-embedding, gọi $F_j \colon M \to \mathbb{R}^{N_j}$ là ánh xạ có các thành phần $\beta_i\varphi_i$ và $\beta_i$ với mọi $i$. Gọi $V_j \supseteq L_j$ là hợp của các tập $O_i$. Khi đó $F_j$ là một phép dìm đơn ánh trên $V_j$. Để chứng minh, cho $p, q \in V_j$ với $F_j(p) = F_j(q)$ và $p \in O_i$. Khi đó $\beta_i(q) = \beta_i(p) = 1$, nên $q \in U_i$ và $\varphi_i(q) = \varphi_i(p)$. Do đó $q = p$. Ở gần $p$ thành phần $\beta_i\varphi_i$ bằng $\varphi_i$, nên $dF_j$ là đơn ánh tại $p$.

Nếu $N_j \geq 2n + 2$, ta áp dụng phần 2 của @lem:msrd-projection cho đa tạp $V_j$. Ta lặp lại việc này cho đến khi không gian đích là $\mathbb{R}^{2n+1}$. Nếu $N_j < 2n + 1$, ta thêm các tọa độ bằng $0$. Trong cả hai trường hợp ta được một ánh xạ trơn $G_j \colon M \to \mathbb{R}^{2n+1}$ là một phép dìm đơn ánh trên $V_j$.

*Mọi lớp.* Cho $\chi_j$ là một hàm bướu bằng $1$ trên $\rho^{-1}([j - \frac16, j + \frac76])$ và có giá nằm trong $W_j$ (@prop:pou-cutoff). Giá này compact. Vì vậy ta có thể nhân $G_j$ với một hằng số dương sao cho $|\chi_j G_j| \leq 1$. Hai tập $W_i$ và $W_j$ rời nhau nếu $|i - j| \geq 2$. Do đó các tổng trong
$$ F = \Bigl( \sum_{j \text{ chẵn}} \chi_j G_j , \ \sum_{j \text{ lẻ}} \chi_j G_j , \ \rho \Bigr) \colon M \to \mathbb{R}^{2n+1} \times \mathbb{R}^{2n+1} \times \mathbb{R} $$ {#eq:msrd-layers}
có nhiều nhất một số hạng khác $0$ tại mỗi điểm. Ở gần mỗi điểm, $\rho$ bị chặn, nên ở đó chỉ có hữu hạn số hạng cần tính đến, và $F$ trơn.

*$F$ là một phép dìm đơn ánh.* Cho $F(p) = F(q)$. Khi đó $\rho(p) = \rho(q)$ nằm trong một $[j, j+1]$ nào đó, nên $p, q \in L_j$. Trên $L_j$ ta có $\chi_j = 1$. Các số hạng khác có cùng tính chẵn lẻ bằng $0$ trên $W_j \supseteq L_j$. Vậy một trong hai tổng bằng $G_j$ trên $L_j$. Do đó $G_j(p) = G_j(q)$ và $p = q$. Hàm $\chi_j$ cũng bằng $1$ ở gần $L_j$. Vậy chính tổng đó bằng $G_j$ ở gần $p$, và $dF_p$ là đơn ánh.

*$F$ là ánh xạ riêng.* Một tập compact của không gian đích nằm trong tập mà tọa độ cuối không vượt quá một số $R$ nào đó. Nghịch ảnh của nó là một tập con đóng của tập compact $\rho \leq R$.

*Hạ xuống $2n + 1$.* Hai phần đầu của $F$ có chuẩn không vượt quá $1$. Vậy $F(M)$ cách trục tọa độ cuối không quá $2$. Chừng nào không gian đích còn có số chiều $N \geq 2n + 2$, hầu hết mọi hướng $a$ thỏa mãn cả ba phần của @lem:msrd-projection, vì hai điểm $\pm e$ có độ đo không trong $S^{N-1}$. Ánh xạ mới lại là một phép dìm đơn ánh và là ánh xạ riêng, và ảnh của nó vẫn ở gần một đường thẳng. Ta dừng lại ở $\mathbb{R}^{2n+1}$. Theo @thm:sie-proper-embedding, ánh xạ cuối cùng là một phép nhúng có ảnh đóng. Thêm một phép chiếu nữa, theo phần 1, cho một phép dìm vào $\mathbb{R}^{2n}$.
:::

Chứng minh này bao gồm cả trường hợp $n = 0$ và các đa tạp có vô số thành phần liên thông. Nếu không có điều kiện $a \neq \pm e$ thì tính chất thứ ba có thể không còn đúng: trục cuối trong $\mathbb{R}^3$ là ảnh của ánh xạ riêng $t \mapsto (0, 0, t)$, và phép chiếu của nó dọc theo chính nó là một điểm. Đường cong thứ ba trong @ex:msrd-closed-curves không ở gần trục này, nhưng nó cũng mất tính chất đó: phép chiếu của nó dọc theo trục cuối là đường xoắn ốc, và đó không phải là ánh xạ riêng.

Chương 2 dùng định lý này để thay các ánh xạ liên tục bằng các ánh xạ trơn. Số $2n + 1$ không phải là số tốt nhất có thể. Whitney chứng minh rằng mỗi đa tạp trơn $n$ chiều với $n \geq 1$ nhúng được vào $\mathbb{R}^{2n}$ [@whitney1944]. Để làm điều đó, ông loại bỏ các điểm kép của một phép dìm, và Mục 9.4 chứng minh thủ thuật đứng sau bước này.

::: check chk:msrd-whitney
1. Hãy chứng tỏ rằng ảnh của một phép nhúng trơn $F \colon M \to \mathbb{R}^N$ là tập đóng khi và chỉ khi $F$ là ánh xạ riêng.
2. Từ phép bao hàm vào $\mathbb{R}^2$ và một hàm vét cạn, bạn được phép nhúng đóng nào của đĩa đơn vị mở vào $\mathbb{R}^3$?
3. Vì sao hai họ lớp là đủ? Nếu chỉ dùng một họ thì điều gì sẽ hỏng?
4. Chứng minh của @thm:msrd-whitney dùng tiên đề đếm được thứ hai của $M$ ở chỗ nào?
:::
