---
title: "Bài tập"
source: content/D5-coding-theory/12-expander-codes/exercises.md
source_hash: "c0a6e232"
translator: agent
reviewed_by: ""
---

::: exercise exr:expc-extended-tanner {level=1}
Thêm một bit chẵn lẻ vào mã của @ex:expc-seven, và thêm một phép kiểm tra trên cả tám vị trí vào ba phép kiểm tra của nó. Hãy tìm các bậc trong đồ thị Tanner của mã $[8, 4, 4]$ này. Hãy chứng tỏ rằng không có đồ thị $(2, 4)$-chính quy nào với 8 vị trí cho mã này.
:::

::: exercise exr:expc-rate-36 {level=1}
Một đồ thị $(3, 6)$-chính quy với 1200 vị trí có bao nhiêu phép kiểm tra, và @prop:expc-ldpc-rate nói gì về số chiều của mã của nó? Hãy trả lời cùng các câu hỏi đó cho một đồ thị $(4, 8)$-chính quy.
:::

::: exercise exr:expc-no-unique {level=1}
Trong đồ thị của @ex:expc-seven, hãy tìm một tập khác rỗng nhỏ nhất gồm các vị trí không có láng giềng duy nhất. Sau đó hãy tìm một tập như vậy mà không phải là tập các chữ cái 1 của một từ mã. Vì sao điều này không mâu thuẫn với chứng minh của @thm:expc-distance?
:::

::: exercise exr:expc-flip-seven {level=1}
Hãy chạy @alg:expc-flip trên đồ thị của @ex:expc-seven. Từ toàn số 0 được gửi đi, và một chữ cái đến nơi bị sai, ở vị trí 7. Hãy lặp lại điều này cho vị trí 3. Thuật toán sửa được những lỗi đơn nào? Hãy so sánh với bộ giải mã hội chứng của mã $[7, 4, 3]$.
:::

::: exercise exr:expc-irregular {level=2}
Trong một đồ thị Tanner có ít nhất một cạnh, gọi $\bar{c}$ là bậc trung bình của các vị trí và $\bar{d}$ là bậc trung bình của các phép kiểm tra. Hãy chứng minh rằng mã có tốc độ ít nhất là $1 - \bar{c}/\bar{d}$. Một nửa số vị trí có bậc 2 và một nửa có bậc 3, và mọi phép kiểm tra có bậc 5. Cận là bao nhiêu?
:::

::: exercise exr:expc-one-or-two {level=2}
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$, và $S$ là một tập khác rỗng gồm nhiều nhất $\gamma n$ vị trí. Hãy chứng minh rằng có nhiều hơn $(3\alpha - 1)c|S|/2$ phép kiểm tra có một hoặc hai cạnh tới $S$. Với những $\alpha$ nào thì điều này nói được điều gì đó mà @thm:expc-unique không nói được?
:::

::: exercise exr:expc-inner-checks {level=2}
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với các phép kiểm tra có bậc đúng bằng $d$. Tại mỗi phép kiểm tra, ta đòi hỏi $d$ chữ cái, theo một thứ tự cố định nào đó, tạo thành một từ của một mã trong có khoảng cách tối thiểu $d_0 \ge 2$. Hãy chứng minh: nếu $\alpha \ge 1/d_0$ thì mỗi từ khác không của mã này có trọng số lớn hơn $\gamma n$. Phát biểu nào của chương là trường hợp $d_0 = 2$?
:::

::: exercise exr:expc-greedy {level=2}
Một chương trình lật bit không có hàng đợi. Sau mỗi lần lật, nó duyệt qua mọi vị trí để tìm vị trí sẵn sàng tiếp theo. Hãy chặn số phép toán của nó với $c$ và $d$ cố định. Sau đó hãy mô tả một chương trình luôn lật một vị trí có số phép kiểm tra không thỏa lớn nhất, mà vẫn chỉ cần $O(n)$ phép toán.
:::

::: exercise exr:expc-lean {level=2 lean=true}
Trong Lean 4 với Mathlib, cho `G` là một đồ thị $d$-chính quy trên một kiểu đỉnh hữu hạn khác rỗng. Hãy phát biểu và chứng minh rằng $d$ là một trị riêng của ma trận kề trên $\mathbb{R}$. Hãy dùng `SimpleGraph.IsRegularOfDegree.mem_spectrum_adjMatrix`. Sau đó hãy chứng minh trực tiếp rằng vectơ toàn số 1 là một vectơ riêng.
:::

::: exercise exr:expc-compute {level=2 compute=true}
Hãy dựng một đồ thị $(5, 10)$-chính quy ngẫu nhiên với 1000 vị trí, hạt giống 1, bằng @alg:expc-random-graph. Với mỗi số lỗi đến 60, hãy chạy @alg:expc-flip trên 1000 từ có các vị trí lỗi ngẫu nhiên. Hãy vẽ tỉ lệ các từ được sửa đúng. Trong mỗi lần chạy, hãy kiểm tra rằng số lần lật nhiều nhất bằng số phép kiểm tra không thỏa lúc bắt đầu. Sau đó hãy so sánh các đồ thị chính quy với $c = 3, 4, 6, 7$ và $d = 2c$.
:::

::: exercise exr:expc-cycles {level=3}
1. Cho mọi vị trí của một đồ thị $G$ có bậc $c \ge 2$, và cho $G$ có một chu trình đi qua $s$ vị trí. Hãy chứng minh rằng các vị trí này có nhiều nhất $(c - 1)s$ láng giềng.
2. Cho $G$ là $(c, d)$-chính quy với $c \ge 3$, $d \ge 2$ và $n$ vị trí, và đặt $b = (c - 1)(d - 1)$. Hãy chứng minh rằng $G$ có một chu trình đi qua nhiều nhất $2(1 + \log_b n)$ vị trí.
3. Hãy suy ra rằng với $c \ge 3$, $d \ge 2$, $\gamma > 0$ và $\alpha \ge 1 - 1/c$ cố định, không có đồ thị $(c, d)$-chính quy nào với $n$ lớn là đồ thị giãn nở hai phía $(c, \gamma, \alpha)$.
:::

::: exercise exr:expc-larger-radius {level=3}
Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, \alpha)$ với $\alpha \ge 3/4$, và đặt $k = \lfloor \gamma n \rfloor$. Hãy chứng minh rằng thuật toán lật bit sửa được mọi mẫu gồm nhiều nhất $(2\alpha - 1)k$ lỗi. Hãy so sánh kết quả này với một nửa cận khoảng cách của @thm:expc-distance khi $\alpha$ gần 1.
:::

::: exercise exr:expc-independent {level=3}
Cho $G$ là một đồ thị $d$-chính quy trên $N \ge 2$ đỉnh với $d \ge 1$, và $\lambda$ như trong @eq:expc-lambda.

1. Từ @lem:expc-mixing, hãy suy ra rằng một [[independent-set|tập độc lập]] có nhiều nhất $\lambda N/d$ đỉnh.
2. Hãy giữ lại tọa độ đầu tiên trong chứng minh của bổ đề, và cải thiện cận thành $\lambda N/(d + \lambda)$.
3. Hãy chứng tỏ rằng cận của phần 2 đạt được với $K_N$ và với chu trình $C_4$.
:::

::: exercise exr:expc-bipartite-edges {level=3}
Cho $G$ là một đồ thị hai phía $d$-chính quy với $N$ đỉnh ở mỗi phía, và $\lambda \ge 0$ là trị riêng lớn thứ hai của nó. Đặt các chữ cái lên $n = Nd$ cạnh của nó, với một mã trong có khoảng cách tương đối $\delta_0$ tại mỗi đỉnh.

1. Cho $S$ là một tập các đỉnh bên trái và $T$ là một tập các đỉnh bên phải. Hãy chứng minh rằng $e(S, T) \le d|S||T|/N + \lambda\sqrt{|S||T|}$.
2. Hãy chứng minh rằng mỗi từ mã khác không có trọng số ít nhất là $n\delta_0(\delta_0 - \lambda/d)$.
:::

::: exercise exr:expc-peel {level=3}
Cho mọi vị trí của một đồ thị có bậc $c$, và cho $S$ là một tập gồm $r \ge 2$ vị trí với độ hao hụt $\ell = c|S| - |N(S)|$.

1. Hãy chứng minh rằng có một $i \in S$ sao cho $S \setminus \{i\}$ có độ hao hụt ít nhất là $\ell - \lfloor 2\ell/r \rfloor$.
2. Hãy chứng minh rằng @alg:expc-expansion tìm được mọi tập kích thước $s$ có độ hao hụt ít nhất là $\ell_s$.
3. Trong một đồ thị với $c = 5$, ta muốn tìm mọi tập gồm 4 vị trí có nhiều nhất 13 láng giềng. Thuật toán dùng những độ hao hụt $\ell_3, \ell_2, \ell_1$ nào?
:::

::: exercise exr:expc-paper {level=4 source=sipserspielman1996}
Sipser và Spielman cũng đưa ra một bộ giải mã song song. Một vòng lật mọi vị trí sẵn sàng cùng một lúc. Cho $G$ là một đồ thị giãn nở hai phía $(c, \gamma, 3/4 + \varepsilon)$ với $0 < \varepsilon < 1/4$, và đặt $k = \lfloor \gamma n \rfloor$. Gọi $V$ là tập $v \ge 1$ vị trí sai trước một vòng.

1. Gọi $A \subseteq V$ là các vị trí sai không được lật, với $a = |A|$. Hãy chứng minh rằng $|N(V)| \le cv - ca/4$.
2. Gọi $B$ là các vị trí đúng được lật, với $b = |B|$. Hãy chứng minh rằng $|N(V \cup B)| \le |N(V)| + cb/2$.
3. Cho $v \le (1/2 + 2\varepsilon)k$. Hãy chứng minh rằng $v + b \le k$, rồi chứng minh rằng sau vòng đó có ít hơn $(1 - 4\varepsilon)v$ vị trí sai.
4. Bao nhiêu vòng là đủ? Hãy tìm thuật toán song song trong bài báo, và so sánh các giả thiết cùng tỉ lệ lỗi của nó với của bạn.
:::
