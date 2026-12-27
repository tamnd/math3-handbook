---
title: Nhóm con của nhóm tự do
source: content/A3-groups/11-free-groups/05-pres-nielsen-schreier.md
source_hash: "843387c4"
translator: agent
reviewed_by: ""
---

Trong $F_2$, các từ có độ dài chẵn tạo thành một nhóm con $H$ có chỉ số 2. Nó được sinh bởi các tích $xy$ của hai chữ cái, nhưng các tích này thỏa những hệ thức như $(ab)(b^{-1}a) = a^2$. Ta chứng tỏ rằng $H$ là tự do trên ba phần tử, và rằng mọi nhóm con có chỉ số hữu hạn trong một nhóm tự do đều tự do, với một hạng được xác định bởi chỉ số.

## Đồ thị Schreier

Cho $H$ là một nhóm con của $F_k = F(S)$, với $S = \{a_1, \dots, a_k\}$. Đồ thị Schreier của $H$ có một đỉnh cho mỗi lớp kề phải $Hg$, và một mũi tên mang nhãn $x$ từ $Hg$ tới $Hgx$ với mỗi $x \in S$. Với $H = \{1\}$, nó là đồ thị Cayley. Tại mỗi đỉnh có đúng một mũi tên của mỗi nhãn đi ra và đúng một mũi tên đi vào, vì phép nhân bên phải với $x$ là một song ánh trên các lớp kề.

Như vậy một từ $w$ và một đỉnh xuất phát xác định một đường đi: đi theo mũi tên mang nhãn $x$ với một chữ cái $x \in S$, và đi ngược chiều mũi tên mang nhãn $x$ với chữ cái $x^{-1}$. Đường đi của $w$ từ $H$ kết thúc ở $Hw$, và nó quay về $H$ đúng khi $w \in H$. Một lần quay đầu là một bước đi dọc một mũi tên, tiếp theo là bước đi ngược lại dọc cùng mũi tên đó. Đường đi của $w$ có một lần quay đầu đúng khi $w$ chứa một cặp $x x^{-1}$ nào đó. Do đó xóa một lần quay đầu khỏi một đường đi là một phép rút gọn sơ cấp của từ của nó, và một đường đi không có lần quay đầu nào đọc ra một từ rút gọn.

Khi $H$ có chỉ số $n$, đồ thị có $n$ đỉnh và $nk$ mũi tên. Nó liên thông, vì mọi lớp kề $Hg$ đều đạt tới được từ $H$ bằng đường đi của $g$. Một cây khung là một tập gồm $n - 1$ mũi tên nối tất cả $n$ đỉnh mà không tạo chu trình, khi bỏ qua chiều của mũi tên. Bạn tìm một cây khung bằng cách lấy từng mũi tên một và giữ lại mỗi mũi tên đạt tới một đỉnh mới. Với mỗi đỉnh $v$, gọi $t_v$ là từ đọc dọc theo đường đi trong cây từ $H$ tới $v$. Cây không có chu trình, nên đường đi này không có lần quay đầu nào, và $t_H = 1$.

## Một ví dụ có chỉ số 3

Cho $F_2$ tác động lên các điểm $1, 2, 3$ từ bên phải, trong đó $a$ đổi chỗ 1 và 2, $b$ đổi chỗ 2 và 3, và một từ tác động lần lượt từng chữ cái từ trái sang phải. Gọi $H$ là nhóm con ổn định của 1. Quỹ đạo của 1 có ba điểm, nên $[F_2 : H] = 3$ theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer). Các lớp kề là $H$, $Ha$ và $Hab$, vì $a$ đưa 1 tới 2 và $ab$ đưa 1 tới 3. @fig:pres-schreier-graph vẽ đồ thị Schreier với cây $H \xrightarrow{a} Ha \xrightarrow{b} Hab$, nên $t_H = 1$, $t_{Ha} = a$ và $t_{Hab} = ab$.

::: figure fig:pres-schreier-graph {fig=a3-pres-schreier-graph width=0.85}
Đồ thị Schreier của nhóm con ổn định $H$ của điểm 1, với $a = (1\ 2)$ và $b = (2\ 3)$. Các mũi tên nét liền tạo thành một cây khung. Mỗi mũi tên nét đứt nằm ngoài cây và mang phần tử sinh tự do $t_v x t_{v'}^{-1}$ của $H$.
:::

Đồ thị có $3 \cdot 2 = 6$ mũi tên, trong đó 2 mũi tên nằm trong cây. Mỗi mũi tên trong 4 mũi tên còn lại, từ $v$ tới $v'$ với nhãn $x$, cho phần tử $t_v x t_{v'}^{-1}$:
$$ a \cdot a \cdot 1 = a^2, \qquad 1 \cdot b \cdot 1 = b, \qquad ab \cdot b \cdot a^{-1} = a b^2 a^{-1}, \qquad ab \cdot a \cdot (ab)^{-1} = a b a b^{-1} a^{-1} . $$
Mỗi phần tử này giữ cố định điểm 1, nên nó nằm trong $H$. Kết quả tiếp theo chứng tỏ rằng $H$ là tự do trên bốn phần tử này.

## Định lý Nielsen-Schreier

Một nhóm con $H$ của một nhóm là tự do với cơ sở $B \subseteq H$ khi đồng cấu $F(B) \to H$ của @thm:pres-universal, gửi mỗi ký hiệu tới phần tử tương ứng, là một đẳng cấu. Tức là, $B$ sinh ra $H$, và không có từ rút gọn khác rỗng nào theo các ký hiệu của $B$ cho $1$.

::: theorem thm:pres-nielsen-schreier (Định lý Nielsen-Schreier)
Mọi nhóm con của một nhóm tự do đều tự do.
:::

::: lean thm:pres-nielsen-schreier
:::

Schreier đã chứng minh định lý ở mức tổng quát này [@schreier1927], và Nielsen đã chứng minh nó trước đó cho các nhóm con hữu hạn sinh. Ta chứng minh nó cho các nhóm con có chỉ số hữu hạn trong $F_k$, với một cơ sở tường minh.

::: proposition prop:pres-schreier-index (Công thức chỉ số Schreier)
Cho $H$ là một nhóm con có chỉ số $n$ trong $F_k$. Chọn một cây khung của đồ thị Schreier của $H$. Với mỗi mũi tên $e$ nằm ngoài cây, từ $v$ tới $v'$ với nhãn $x$, đặt $\gamma_e = t_v x t_{v'}^{-1}$. Khi đó $H$ là tự do với cơ sở là các $\gamma_e$. Nói riêng, $H$ là tự do có hạng
$$ n(k - 1) + 1 . $$ {#eq:pres-schreier-rank}
:::

::: proof
Có $nk - (n - 1) = n(k - 1) + 1$ mũi tên nằm ngoài cây.

*Các $\gamma_e$ nằm trong $H$.* Đường đi của $t_v$ từ $H$ kết thúc ở $v$, mũi tên $e$ dẫn tới $v'$, và $t_{v'}^{-1}$ dẫn trở về $H$.

*Các $\gamma_e$ sinh ra $H$.* Cho $w = x_1 \cdots x_m \in H$, và gọi $v_0 = H, v_1, \dots, v_m = H$ là các đỉnh trên đường đi của nó. Vì $t_{v_0} = t_{v_m} = 1$, các nhân tử bên trong triệt tiêu trong
$$ w = (t_{v_0} x_1 t_{v_1}^{-1}) (t_{v_1} x_2 t_{v_2}^{-1}) \cdots (t_{v_{m-1}} x_m t_{v_m}^{-1}) . $$
Xét bước đi từ $v_{i-1}$ tới $v_i$. Nếu $x_i \in S$, nó đi dọc một mũi tên $e$ từ $v_{i-1}$ tới $v_i$. Nếu $x_i = s^{-1}$, nó đi ngược chiều một mũi tên $e$ từ $v_i$ tới $v_{i-1}$ với nhãn $s$. Khi $e$ nằm ngoài cây, nhân tử là $\gamma_e$ trong trường hợp thứ nhất và $\gamma_e^{-1}$ trong trường hợp thứ hai. Khi $e$ nằm trong cây, đường đi trong cây tới một đầu của $e$ là đường đi trong cây tới đầu kia nối tiếp bởi $e$, nên nhân tử là $1$. Do đó $w$ là một tích của các $\gamma_e$ và nghịch đảo của chúng.

*Không có hệ thức.* Cho $\gamma_{e_1}^{\epsilon_1} \cdots \gamma_{e_m}^{\epsilon_m}$ là một từ rút gọn khác rỗng theo các ký hiệu, nên $m \geq 1$, và không bao giờ có $e_{i+1} = e_i$ đi cùng với $\epsilon_{i+1} = -\epsilon_i$. Giá trị của nó trong $F_k$ là từ của một đường đi khép kín từ $H$. Đường đi lần lượt băng qua $e_1, \dots, e_m$, theo các chiều $\epsilon_i$, và giữa hai lần băng qua, nó đi theo các đường đi trong cây qua $H$. Hãy xóa các lần quay đầu bên trong mỗi đoạn giữa hai lần băng qua. Một đường đi trong một cây không có lần quay đầu nào là đường đi giữa hai đầu của nó, nên mỗi đoạn trở thành đường đi trong cây $P_i$ từ điểm cuối của lần băng qua thứ $i$ tới điểm đầu của lần tiếp theo. Đường đi $P_0 e_1 P_1 \cdots e_m P_m$ không có lần quay đầu nào. Không có lần nào bên trong một $P_i$, không có lần nào giữa một mũi tên trong cây và một mũi tên ngoài cây, và không có lần nào giữa $e_i$ và $e_{i+1}$ khi $P_i$ rỗng, theo điều kiện trên từ. Vậy từ của nó là dạng rút gọn của $\gamma_{e_1}^{\epsilon_1} \cdots \gamma_{e_m}^{\epsilon_m}$, và nó chứa các chữ cái của $m \geq 1$ lần băng qua. Do đó tích không bằng $1$.
:::

Với ví dụ có chỉ số 3, @eq:pres-schreier-rank cho $3(2 - 1) + 1 = 4$, đó là bốn phần tử sinh đã tìm ở trên. @fig:pres-rank-formula vẽ hạng theo chỉ số.

::: figure fig:pres-rank-formula {fig=a3-pres-rank-formula width=0.65}
Hạng $n(k - 1) + 1$ của một nhóm con có chỉ số $n$ trong $F_k$, với $k = 2, 3, 4$ và $n = 1, \dots, 6$. Các điểm của mỗi $k$ nằm trên một đường thẳng đi qua hạng 1 tại $n = 0$.
:::

Công thức có một hệ quả đáng ngạc nhiên. Một nhóm con của $F_2$ có chỉ số $n$ là tự do có hạng $n + 1$, nên $F_2$ chứa một bản sao của $F_m$ với mọi $m \geq 2$. Một nhóm con có thể cần nhiều phần tử sinh hơn cả nhóm lớn. Với $\mathbb{Z}^k$ điều này không thể xảy ra: các nhóm con của nó có hạng nhiều nhất là $k$ (@thm:fab-subgroup-free). Nhóm con hoán tử của $F_2$ có chỉ số vô hạn, và nó là tự do có hạng vô hạn (@exr:pres-commutator-infinite).

Chứng minh chỉ dùng tính hữu hạn để đếm các mũi tên. Một nhóm con có chỉ số vô hạn trong $F_k$ có một đồ thị Schreier đếm được, và một phép tìm kiếm theo chiều rộng từ $H$ vẫn tìm được một cây khung. Với cây đó, cùng chứng minh ấy chứng tỏ rằng nhóm con là tự do. Kệ tôpô xem đồ thị Schreier như một không gian phủ của một bó đường tròn, và điều đó cho một chứng minh thứ hai.

::: check chk:pres-nielsen-schreier
1. Hạng của một nhóm con có chỉ số 5 trong $F_3$ là bao nhiêu?
2. $F_2$ có thể có một nhóm con có chỉ số hữu hạn là tự do có hạng 4 không? Có hạng $10$ không? Những hạng nào xảy ra?
3. Trong @fig:pres-schreier-graph, thay vào đó hãy chọn cây gồm mũi tên $a$ từ $H$ tới $Ha$ và mũi tên $b$ từ $Hab$ tới $Ha$. Tìm bốn phần tử sinh tự do.
:::
