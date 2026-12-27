---
title: "Ít bất đẳng thức hơn với nhiều ẩn hơn"
source: content/C7-combinatorial-optimization/06-matching-polytope/08-mpol-extension.md
source_hash: "daf2dabd"
translator: agent
reviewed_by: ""
---

Điều kiện $\lvert x_1 \rvert + \dots + \lvert x_{10} \rvert \le 1$ cần bao nhiêu bất đẳng thức? Nếu chỉ dùng mười ẩn, ta cần một bất đẳng thức cho mỗi cách chọn dấu trong $\pm x_1 \pm \dots \pm x_{10} \le 1$. Có $2^{10} = 1024$ bất đẳng thức như thế, và mỗi bất đẳng thức cho một mặt tối đa. Bây giờ hãy cho phép có thêm ẩn. Viết $x_i = p_i - q_i$ với $p_i, q_i \ge 0$ và $\sum_i (p_i + q_i) = 1$. Mỗi điểm của đa diện lồi có dạng này, và mỗi điểm có dạng này nằm trong đa diện lồi. Vậy 20 bất đẳng thức và một vài phương trình là đủ.

Đa diện lồi này là bóng của một khối trong một không gian có số chiều lớn hơn, và cái bóng có nhiều mặt tối đa hơn hẳn khối ấy. Đa diện cặp ghép hoàn hảo cũng có thể là bóng của một vật nhỏ không?

## Độ phức tạp mở rộng

::: definition def:mpol-extension-complexity (Mô tả mở rộng, độ phức tạp mở rộng) {lean="none: không có trong Mathlib"}
Cho $P \subseteq \mathbb{R}^d$ là một đa diện lồi. Một **mô tả mở rộng** (extended formulation) của $P$ là một hệ
$$ Cx + Dy = e, \qquad Fx + Gy \le h $$ {#eq:mpol-extended-system}
với các ẩn $x \in \mathbb{R}^d$ và $y \in \mathbb{R}^k$, sao cho $P$ là tập mọi $x$ mà có một $y$ cùng với $x$ thỏa hệ. *Cỡ* của nó là số bất đẳng thức của nó. Cỡ nhỏ nhất của một mô tả mở rộng của $P$ là **độ phức tạp mở rộng** $\operatorname{xc}(P)$.
:::

Các mặt tối đa của $P$ cùng với các phương trình của bao afin của nó là một mô tả mở rộng không có $y$ nào. Các trọng số của một tổ hợp lồi cũng là một mô tả mở rộng: nếu $v_1, \dots, v_q$ là các góc của $P$, hãy lấy $x = \sum_j \lambda_j v_j$, $\sum_j \lambda_j = 1$ và $\lambda \ge 0$. Vậy $\operatorname{xc}(P)$ nhiều nhất bằng số mặt tối đa, và nhiều nhất bằng số góc.

## Bảng các độ hở

Cho $P = \{x : Ax \le b\}$ là một đa diện lồi, với $a_1, \dots, a_p$ là các hàng của $A$, và giả sử $P$ cũng là bao lồi của các điểm $v_1, \dots, v_q$. *Ma trận độ hở* (slack matrix) $S$ có các phần tử $S_{ij} = b_i - a_i v_j \ge 0$. Chúng cho biết điểm $v_j$ còn cách dấu bằng trong hàng $i$ bao xa. *Hạng không âm* (nonnegative rank) $\operatorname{rk}_+(S)$ là số $r$ nhỏ nhất mà $S = TW$ với các ma trận không âm $T$ có $r$ cột và $W$ có $r$ hàng. Một cột của $T$ nhân với hàng có cùng số thứ tự của $W$ là một ma trận hạng 1. Vậy $\operatorname{rk}_+(S)$ cũng là số ma trận ít nhất khi ta viết $S$ thành tổng của các ma trận không âm hạng 1.

::: theorem thm:mpol-yannakakis (Yannakakis) {lean="none: không có trong Mathlib; một ví dụ được các phép thử Go kiểm tra"}
Cho $P = \{x : Ax \le b\}$ là bao lồi của $v_1, \dots, v_q$ với $q \ge 1$, và giả sử mỗi hàng của $Ax \le b$ chặt tại một điểm nào đó của $P$. Khi đó $\operatorname{xc}(P) = \operatorname{rk}_+(S)$.
:::

::: proof
*Từ một cách phân tích đến một mô tả.* Giả sử $S = TW$ với $r = \operatorname{rk}_+(S)$. Hãy xét hệ
$$ Ax + Ty = b, \qquad y \ge 0 $$ {#eq:mpol-factor-system}
có $r$ bất đẳng thức. Nếu $(x, y)$ là một nghiệm thì $Ax = b - Ty \le b$, nên $x \in P$. Với điểm $v_j$, lấy $y$ là cột $j$ của $W$. Khi đó $Ty$ là cột $j$ của $S$, tức là $b - Av_j$. Vậy $(v_j, y)$ là một nghiệm. Tập mọi $x$ thuộc về một nghiệm là lồi, chứa mỗi $v_j$ và nằm trong $P$. Vậy nó là $P$, và $\operatorname{xc}(P) \le r$.

*Từ một mô tả đến một cách phân tích.* Giả sử @eq:mpol-extended-system là một mô tả mở rộng của $P$ có $r$ bất đẳng thức. Bất đẳng thức $a_i x \le b_i$ đúng với mỗi nghiệm $(x, y)$ của nó. Theo @cor:pldy-valid, nó là một tổ hợp của hệ: có một hàng $t_i \ge 0$ và một hàng $u_i$ có dấu tùy ý sao cho
$$ u_i C + t_i F = a_i, \qquad u_i D + t_i G = 0, \qquad u_i e + t_i h \le b_i . $$
Lấy một nghiệm $(x, y)$ cho một điểm $x \in P$ mà tại đó hàng $i$ chặt. Khi đó $b_i = a_i x = u_i (Cx + Dy) + t_i (Fx + Gy) \le u_i e + t_i h$. Vậy bất đẳng thức cuối cùng ở trên là một đẳng thức.

Với mỗi $j$, chọn $y_j$ sao cho $(v_j, y_j)$ là một nghiệm, và đặt $w_j = h - F v_j - G y_j \ge 0$. Khi đó
$$ t_i w_j = t_i h - (a_i - u_i C) v_j + u_i D y_j = t_i h + u_i e - a_i v_j = b_i - a_i v_j = S_{ij} . $$
Vậy $S$ là tích của ma trận có các hàng $t_i$ và ma trận có các cột $w_j$. Cả hai đều không âm, và $r$ là số cột của ma trận thứ nhất, cũng là số hàng của ma trận thứ hai. Do đó $\operatorname{rk}_+(S) \le \operatorname{xc}(P)$.
:::

Vế trái của định lý không phụ thuộc vào hệ và các điểm. Vậy việc thêm các hàng hợp lệ và chặt tại một điểm nào đó của $P$, hoặc thêm các điểm của $P$, không làm thay đổi hạng không âm.

::: pitfall pit:mpol-loose-row (Một hàng không bao giờ chặt)
Hãy mô tả điểm $P = \{0\}$ trong $\mathbb{R}^1$ bằng $x \le 0$, $-x \le 0$ và $x \le 1$. Hàng thứ ba không bao giờ chặt. Ma trận độ hở có một cột với các phần tử 0, 0, 1 và hạng không âm 1. Nhưng phương trình $x = 0$ mô tả $P$ mà không cần bất đẳng thức nào, nên $\operatorname{xc}(P) = 0$.
:::

## Một hình lục giác với năm bất đẳng thức

Đánh số các góc của một hình lục giác đều là $0, \dots, 5$. Gọi cạnh $i$ là cạnh nối các góc $i$ và $i + 1$, và chọn đơn vị sao cho hai góc tiếp theo cách cạnh này một khoảng bằng 1. Hai góc đối diện cách nó một khoảng bằng 2. Vậy hàng thứ nhất của $S$ là $(0, 0, 1, 2, 2, 1)$, và mỗi hàng tiếp theo được dịch đi một vị trí. Ma trận $S$ có phải là tổng của ít hơn sáu ma trận không âm hạng 1 không?

```go file=examples/C7/matchpoly/hexagon.go region=hexagon
w = [][]int{ // the five sides of the roof, at the corners 0 to 5
    {0, 1, 0, 0, 1, 0}, // the bottom
    {0, 0, 1, 1, 0, 0}, // the two slopes
    {1, 0, 0, 0, 0, 1},
    {0, 0, 0, 1, 2, 1}, // the two triangles
    {1, 2, 1, 0, 0, 0},
}
t = [][]int{ // each side of the hexagon as a sum of sides of the roof
    {0, 1, 0, 1, 0},
    {0, 0, 1, 1, 0},
    {1, 0, 2, 0, 0},
    {0, 0, 1, 0, 1},
    {0, 1, 0, 0, 1},
    {1, 2, 0, 0, 0},
}
```

Các ma trận `t` và `w` có tích là $S$. Hãy tính tay để kiểm tra hàng thứ nhất: $(0, 0, 1, 1, 0, 0) + (0, 0, 0, 1, 2, 1) = (0, 0, 1, 2, 2, 1)$. Theo định lý, năm bất đẳng thức là đủ. Chúng mô tả khối nào? Hãy kéo giãn hình lục giác để có các tọa độ $(s, t)$ với $\lvert s \rvert \le 1$ và $\lvert s \rvert + \lvert t \rvert \le 2$, và lấy
$$ z \ge 0, \qquad z \le 1 - s, \qquad z \le 1 + s, \qquad t \le 1 + z, \qquad -t \le 1 + z . $$ {#eq:mpol-roof}
Đây là một mái nhà trên một hình chữ nhật, như trong @fig:mpol-extension. Với $s$ cho trước, $z$ lớn nhất là $1 - \lvert s \rvert$, và nó cho phép mọi $t$ có $\lvert t \rvert \le 2 - \lvert s \rvert$. Vậy bóng của mái nhà trên mặt phẳng của $s$ và $t$ là hình lục giác.

::: figure fig:mpol-extension {fig=c7-mpol-extension width=0.8}
Một hình lục giác là bóng của một khối có năm mặt. Khối này là một mái nhà: một hình chữ nhật ở đáy, hai mái dốc gặp nhau ở nóc, và hai tam giác nghiêng ra ngoài. Các đường nét chấm đi từ các góc của mái nhà đến các góc của bóng.
:::

Bốn bất đẳng thức là không đủ. Nếu đủ thì ma trận $S$ sẽ có một cách phân tích với $r \le 4$. Chọn $r$ nhỏ nhất, để không có cột nào của $T$ bằng 0. Khi đó các nghiệm của @eq:mpol-factor-system tạo thành một tập bị chặn $Q$. Thật vậy, nếu $Q$ không bị chặn theo một hướng $(d, g) \ne 0$, thì $g \ge 0$ và $Ad = -Tg \le 0$. Vì $P$ bị chặn, $d = 0$, và khi đó $Tg = 0$ cho $g = 0$. Vậy $Q$ là một đa diện lồi có nhiều nhất bốn bất đẳng thức, ngoài các phương trình. Nếu đa diện lồi này có số chiều 2 và nhiều nhất bốn cạnh thì nó có nhiều nhất bốn góc. Nếu số chiều là 3, mỗi góc nằm trên ba trong số nhiều nhất bốn mặt phẳng, nên có bốn cách chọn. Nếu số chiều là 4 hoặc hơn, sẽ chỉ có một góc. Nhưng mỗi góc của hình lục giác là ảnh của một góc của $Q$, và có sáu góc. Vậy một hình lục giác đều có độ phức tạp mở rộng 5.

## Bóng nhỏ và bóng lớn

Với các đa diện lồi của cuốn sách này, người ta đã biết những gì?

- *Cây khung.* Hệ của @thm:spst-tree-polytope có một bất đẳng thức cho mỗi tập đỉnh. Kipp Martin tìm được một mô tả mở rộng có $O(n^3)$ bất đẳng thức [@martin1991]. Đó là @exr:mpol-tree-extension.
- *Cặp ghép hoàn hảo.* Thomas Rothvoss chứng minh rằng $\operatorname{xc}(\operatorname{PM}(K_n)) = 2^{\Omega(n)}$ với $n$ chẵn [@rothvoss2017]. Vậy không có bài toán quy hoạch tuyến tính nhỏ nào có bóng là các cặp ghép hoàn hảo.
- *Lộ trình và lát cắt.* Fiorini, Massar, Pokutta, Tiwary và de Wolf chứng minh hai cận [@fiorini2015]. Bao lồi của mọi lát cắt của $K_n$ có độ phức tạp mở rộng $2^{\Omega(n)}$, và bao lồi của mọi lộ trình qua $n$ thành phố có độ phức tạp mở rộng ít nhất là $2^{\Omega(\sqrt n)}$. Công trình của Rothvoss cho $2^{\Omega(n)}$ cả với các lộ trình.

Ta phát biểu ba cận dưới này mà không chứng minh và không dùng chúng ở đâu cả. Với các cặp ghép, có một thuật toán nhanh, và có một phép tìm kiếm nhanh các bất đẳng thức bị vi phạm. Vậy một cận dưới của $\operatorname{xc}$ không nói gì về thời gian mà một bài toán cần. Nó chỉ loại trừ một phương pháp: một bài toán quy hoạch tuyến tính duy nhất có cỡ đa thức và có bóng là $\operatorname{PM}(K_n)$.

::: check chk:mpol-extension
1. Viết ma trận độ hở của một tam giác, trong đó khoảng cách từ mỗi góc đến cạnh đối diện là 1. Hạng không âm của nó là bao nhiêu?
2. $\operatorname{PM}(K_6)$ có 25 mặt tối đa. Tìm một mô tả mở rộng có ít bất đẳng thức hơn.
3. Độ phức tạp mở rộng của một hình lập phương trong $\mathbb{R}^3$ nhiều nhất là bao nhiêu? Ma trận độ hở trông như thế nào ở hai hàng $x_1 \ge 0$ và $x_1 \le 1$?
4. Trong @eq:mpol-roof, điểm $(s, t, z)$ nào nằm ngay phía trên góc $(1, 1)$? Điểm nào nằm ngay phía trên góc $(0, 2)$?
:::
