---
title: Định lý quỹ đạo-nhóm con ổn định
source: content/A3-groups/04-group-actions/03-act-orbit-stabilizer.md
source_hash: "db73a795"
translator: agent
reviewed_by: ""
---

Cho $D_4$ tác động lên các đỉnh của một hình vuông, với $r = (1\ 2\ 3\ 4)$ và $s = (2\ 4)$. Nhóm con ổn định của đỉnh 1 là $\{e, s\}$. Cả hai phần tử $r$ và $rs$ đều đưa đỉnh 1 tới đỉnh 2, vì $s$ giữ cố định 1. Tương tự, mỗi lớp kề trái của $\{e, s\}$ đưa đỉnh 1 tới một đỉnh, và các lớp kề khác nhau đưa nó tới các đỉnh khác nhau (@fig:act-orbit-stabilizer). Vậy số đỉnh bằng số lớp kề: $4 = 8/2$.

::: figure fig:act-orbit-stabilizer {fig=a3-act-orbit-stabilizer width=0.7}
$D_4$ tác động lên các đỉnh của một hình vuông. Nhóm con ổn định của đỉnh 1 là $\{e, s\}$. Hai phần tử của mỗi lớp kề trái $g\{e, s\}$ đưa đỉnh 1 tới cùng một đỉnh $g(1)$, và bốn lớp kề tương ứng với bốn đỉnh.
:::

## Định lý

::: theorem thm:act-orbit-stabilizer (Định lý quỹ đạo-nhóm con ổn định)
Cho một nhóm $G$ tác động lên một tập $X$ và cho $x \in X$. Ánh xạ
$$ g G_x \mapsto g \cdot x $$
là một song ánh xác định tốt từ tập các lớp kề trái của nhóm con ổn định $G_x$ tới quỹ đạo $G \cdot x$. Vậy $|G \cdot x| = [G : G_x]$, và nếu $G$ hữu hạn thì
$$ |G| = |G \cdot x| \cdot |G_x| . $$ {#eq:act-orbit-stabilizer}
:::

::: proof
Với $g, h \in G$,
$$ g \cdot x = h \cdot x \iff (h^{-1}g) \cdot x = x \iff h^{-1}g \in G_x \iff gG_x = hG_x . $$
Đọc từ phải sang trái, điều này nói rằng ánh xạ xác định tốt: hai tên của cùng một lớp kề cho cùng một điểm. Đọc từ trái sang phải, nó nói rằng ánh xạ là đơn ánh. Nó là toàn ánh theo định nghĩa của quỹ đạo. Vậy quỹ đạo có số điểm bằng số lớp kề trái của $G_x$, tức là chỉ số $[G : G_x]$ (@def:cos-index). Với $G$ hữu hạn, định lý Lagrange (@thm:cos-lagrange) cho $|G| = [G : G_x] \cdot |G_x|$.
:::

::: lean thm:act-orbit-stabilizer
:::

::: corollary cor:act-orbit-divides (Kích thước quỹ đạo chia hết cấp)
Nếu một nhóm hữu hạn $G$ tác động lên một tập thì kích thước của mọi quỹ đạo đều chia hết $|G|$.
:::

::: lean cor:act-orbit-divides
:::

Vậy $S_4$, có cấp 24, không có quỹ đạo nào kích thước 5 trên bất kỳ tập nào. Một nhóm cấp 15 tác động lên một tập 7 điểm chỉ có các quỹ đạo kích thước 1, 3 và 5. Vì 7 không phải là một tổng của các số 3 và 5, tác động giữ cố định ít nhất một điểm.

## Đếm các phép đối xứng

Định lý đếm một nhóm các phép đối xứng từ một quỹ đạo và một nhóm con ổn định. Ta thừa nhận hai sự kiện. Các phép quay của mỗi khối dưới đây mang một mặt bất kỳ tới một mặt bất kỳ khác. Và các phép quay giữ nguyên chỗ một mặt là các phép quay quanh trục đi qua tâm của mặt đó. G2 chứng minh các sự kiện này.

::: example ex:act-solids (Các phép quay của các khối đa diện đều)
1. Tứ diện đều có 4 mặt, mỗi mặt là một tam giác. Các phép quay giữ cố định một mặt là 3 phép quay một góc là bội của $2\pi/3$ quanh trục của mặt đó. Vậy tứ diện có $4 \cdot 3 = 12$ phép quay.
2. Hình lập phương có 6 mặt, mỗi mặt là một hình vuông, và 4 phép quay giữ cố định một mặt: $6 \cdot 4 = 24$ phép quay (@fig:act-opening).
3. Khối mười hai mặt đều có 12 mặt, mỗi mặt là một ngũ giác đều, và 5 phép quay giữ cố định một mặt: $12 \cdot 5 = 60$ phép quay.
:::

Các quỹ đạo khác cho cùng các số đếm, và đó là một phép kiểm tra. Hình lập phương có 8 đỉnh, và 3 phép quay giữ cố định một đỉnh, các phép quay quanh đường chéo dài đi qua đỉnh đó: $8 \cdot 3 = 24$. Nó có 12 cạnh, và 2 phép quay giữ cố định một cạnh, phép đồng nhất và phép quay nửa vòng quanh trục đi qua trung điểm của cạnh đó: $12 \cdot 2 = 24$. Khối mười hai mặt đều có 20 đỉnh với 3 phép quay mỗi đỉnh và 30 cạnh với 2 phép quay mỗi cạnh: $20 \cdot 3 = 30 \cdot 2 = 60$.

Các trục cũng phân loại 24 phép quay theo kiểu (@fig:act-cube-axes). Danh sách này cho phép ta tìm ra nhóm. Các phép quay hoán vị 4 đường chéo dài của hình lập phương, nên có một đồng cấu từ nhóm các phép quay tới $S_4$.

::: figure fig:act-cube-axes {fig=a3-act-cube-axes width=0.95}
Các trục của các phép quay của một hình lập phương. Đi qua tâm của hai mặt đối diện: 3 trục, mỗi trục có 3 phép quay khác phép đồng nhất. Đi qua hai đỉnh đối diện: 4 trục, mỗi trục có 2 phép quay. Đi qua trung điểm của hai cạnh đối diện: 6 trục, mỗi trục có 1 phép quay. Cùng với phép đồng nhất, $1 + 9 + 8 + 6 = 24$.
:::

::: example ex:act-cube-s4 (Các phép quay của hình lập phương tạo thành $S_4$)
Ta kiểm tra rằng không có phép quay nào khác phép đồng nhất giữ cố định cả bốn đường chéo. Một phép quay một phần tư vòng quanh trục qua mặt di chuyển bốn đường chéo theo một chu trình độ dài 4. Một phép quay nửa vòng quanh trục qua mặt đổi chỗ chúng theo hai cặp. Một phép quay quanh một đường chéo dài giữ cố định đường chéo đó và di chuyển ba đường chéo còn lại theo một chu trình độ dài 3. Một phép quay nửa vòng quanh trục qua cạnh giữ cố định hai đường chéo vuông góc với trục của nó và đổi chỗ hai đường chéo còn lại. Vậy tác động lên các đường chéo là trung thành, và nhóm các phép quay đẳng cấu với một nhóm con cấp 24 của $S_4$, tức là toàn bộ $S_4$.
:::

Các kiểu phép quay tương ứng với các lớp của @fig:act-classes-s4 trong @sec:act-class-equation. Có 6 phép quay một phần tư vòng và 6 chu trình độ dài 4, 3 phép quay nửa vòng quanh trục qua mặt và 3 tích của hai chuyển vị, 8 phép quay quanh trục qua đỉnh và 8 chu trình độ dài 3, 6 phép quay nửa vòng quanh trục qua cạnh và 6 chuyển vị. Phép thử `TestCubeDiagonals` của gói `orbit` dựng 24 phép quay như các hoán vị của các đỉnh và kiểm tra rằng chúng cho 24 hoán vị khác nhau của các đường chéo.

::: check chk:act-orbit-stabilizer
1. Một nhóm cấp 12 tác động bắc cầu lên một tập 4 điểm. Cấp của một nhóm con ổn định là bao nhiêu?
2. Các phép quay của hình lập phương tác động lên 3 trục đi qua tâm của các cặp mặt đối diện. Hãy tìm quỹ đạo và nhóm con ổn định của trục thẳng đứng, và kiểm tra @eq:act-orbit-stabilizer.
3. Một nhóm cấp 8 có thể tác động bắc cầu lên một tập 6 điểm không?
:::
