---
title: "Bài tập"
source: content/D12-algorithms/09-network-flows/exercises.md
source_hash: "58c1884f"
translator: agent
reviewed_by: ""
---

::: exercise exr:flw-check-flow {level=1}
Lấy mạng của @fig:flw-opening. Hàm nào trong hai hàm dưới đây là một luồng? Với hàm là luồng, cho giá trị của nó. Với hàm còn lại, nêu mỗi điều kiện của @def:flw-flow không thỏa mãn, và ở đâu.

1. $sa \mapsto 5$, $sb \mapsto 8$, $ba \mapsto 2$, $ac \mapsto 4$, $ad \mapsto 3$, $bd \mapsto 6$, $dc \mapsto 3$, $ce \mapsto 7$, $df \mapsto 6$, $ef \mapsto 1$, $et \mapsto 6$, $ft \mapsto 7$.
2. Luồng của hình, với luồng trên $ad$ và $bd$ đổi thành 2 và 7.
:::

::: exercise exr:flw-cut-capacities {level=1}
Liệt kê mọi lát cắt của mạng của @fig:flw-residual và khả năng thông qua của chúng. Với luồng có giá trị 2 trong hình, tính luồng ròng qua mỗi lát cắt và kiểm tra @lem:flw-cut-flow. Những lát cắt nào là lát cắt cực tiểu?
:::

::: exercise exr:flw-ford-fulkerson-hand {level=1}
Chạy @alg:flw-edmonds-karp trên mạng của @fig:flw-opening từ luồng không. Cho phép tìm kiếm duyệt các láng giềng ra của mỗi đỉnh theo thứ tự bảng chữ cái. Cho mỗi đường tăng và khả năng thông qua thặng dư của nó, luồng cuối cùng, và lát cắt cực tiểu của @alg:flw-min-cut.
:::

::: exercise exr:flw-min-cut-from-flow {level=2}
Cho $f$ là một luồng cực đại, cho $S_f$ là tập các đỉnh mà $s$ tới được trong $N_f$, và cho $T_f$ là tập các đỉnh tới được $t$ trong $N_f$.

1. Chứng minh rằng $S_f \subseteq S$ với mỗi lát cắt cực tiểu $(S, T)$. Suy ra rằng $S_f$ như nhau với mọi luồng cực đại.
2. Chứng minh rằng $(V \setminus T_f, T_f)$ là một lát cắt cực tiểu, và $T_f \subseteq T$ với mỗi lát cắt cực tiểu $(S, T)$.
3. Chứng minh rằng lát cắt cực tiểu là duy nhất khi và chỉ khi $S_f \cup T_f = V$.
:::

::: exercise exr:flw-vertex-capacities {level=2}
Giả sử mỗi đỉnh $v \ne s, t$ cũng có một khả năng thông qua $c(v)$, một cận cho luồng đi qua nó. Quy bài toán về một mạng thông thường bằng cách tách mỗi đỉnh thành hai. Sau đó chứng minh định lý Menger cho các đỉnh, với một đồ thị $G$ không có cung $(s, t)$. Số lớn nhất các đường đi từ $s$ tới $t$ không có đỉnh trong chung bằng số ít nhất các đỉnh khác $s$ và $t$ mà việc bỏ chúng không để lại đường đi nào từ $s$ tới $t$.
:::

::: exercise exr:flw-multi-source {level=2}
Một mạng có nhiều đỉnh phát $s_1, \dots, s_k$ và nhiều đỉnh thu $t_1, \dots, t_l$. Một luồng tuân theo điều kiện bảo toàn tại mọi đỉnh khác, và giá trị của nó là tổng luồng ra ròng của các đỉnh phát. Quy bài toán luồng cực đại về trường hợp một đỉnh phát và một đỉnh thu. Bạn xử lý thế nào một cận cho lượng mà mỗi đỉnh phát có thể cung cấp?
:::

::: exercise exr:flw-decomposition {level=2}
Cho $f$ là một luồng trong một mạng không có cung nào đi vào $s$ và không có cung nào đi ra khỏi $t$. Chứng minh rằng $f$ là tổng của nhiều nhất $m$ luồng, mỗi luồng gửi một lượng không đổi dọc theo một đường đi từ $s$ tới $t$ hoặc quanh một chu trình. Tổng các lượng trên các đường đi bằng $|f|$. Chứng minh rằng một luồng nguyên $f$ tách thành các phần nguyên.
:::

::: exercise exr:flw-konig-matrix {level=2}
Trong một ma trận gồm các số không và số một, một đường là một hàng hoặc một cột. Chứng minh bằng @prop:flw-konig rằng số ít nhất các đường phủ mọi số một bằng số lớn nhất các số một mà không có hai số nào nằm trên một đường. Tìm cả hai số cho ma trận có các hàng $1100$, $1000$, $0111$, $1000$.
:::

::: exercise exr:flw-distances-to-t {level=3}
Cho $\bar d_f(v)$ là khoảng cách từ $v$ tới $t$ trong $N_f$. Chứng minh rằng một lần tăng luồng của @alg:flw-edmonds-karp không bao giờ làm giảm $\bar d_f(v)$, với mọi đỉnh $v$. Điều chỉnh chứng minh của @lem:flw-distances, và nêu chỗ nó dùng việc đường tăng là một đường đi ngắn nhất.
:::

::: exercise exr:flw-menger-undirected {level=3}
Chứng minh định lý Menger cho các cạnh trong một đồ thị vô hướng: số lớn nhất các đường đi từ $s$ tới $t$ đôi một không có cạnh chung bằng số ít nhất các cạnh mà việc bỏ chúng làm $s$ mất liên thông với $t$. Thay mỗi cạnh $uv$ bằng hai cung $(u, v)$ và $(v, u)$, và giải thích cần làm gì với một luồng dùng cả hai cung.
:::

::: exercise exr:flw-lower-bounds {level=3}
Bây giờ mỗi cung còn có một cận dưới $\ell(u, v) \le c(u, v)$, và một lưu thông phải thỏa mãn $\ell(u, v) \le f(u, v) \le c(u, v)$ ngoài các nhu cầu. Quy bài toán này về một lưu thông có nhu cầu không có cận dưới (@def:flw-circulation). Sau đó quyết định xem có tồn tại một luồng từ $s$ tới $t$ với các cận dưới hay không, bằng cách thêm một cung $(t, s)$.
:::

::: exercise exr:flw-elimination {level=3}
Trong mạng cho bài toán loại đội ở @sec:flw-applications, giả sử luồng cực đại nhỏ hơn số trận còn lại giữa các đội khác. Cho $R$ là tập các đội trong $S$ với một lát cắt cực tiểu $(S, T)$. Chứng minh rằng các đội của $R$, tính cả hiện tại và các trận giữa chúng với nhau, có tổng cộng nhiều hơn $|R| W$ trận thắng, nên một đội nào đó của $R$ kết thúc trên $W$. Áp dụng điều này cho bốn đội $A, B, C, D$ với $18, 17, 17, 15$ trận thắng. Còn một trận giữa $A$ và $B$, một trận giữa $A$ và $C$, hai trận giữa $B$ và $C$, và một trận giữa $D$ và mỗi đội khác. $D$ có bị loại không?
:::

::: exercise exr:flw-hall-deficiency {level=3}
Cho $G$ là một đồ thị hai phía với các phần $U$ và $W$. Từ lát cắt cực tiểu trong chứng minh của @prop:flw-hall, chứng minh rằng kích thước lớn nhất của một cặp ghép là
$$|U| - \max_{X \subseteq U} \bigl( |X| - |N(X)| \bigr).$$
Kiểm tra công thức trên @fig:flw-matching.
:::

::: exercise exr:flw-ford-paper {level=4 source=ford1956}
Ford và Fulkerson [@ford1956] xem một luồng như một tổng các luồng dọc theo các đường đi từ $s$ tới $t$. Giả sử không cung nào đi vào $s$ và không cung nào rời $t$. Chứng minh rằng tổng lớn nhất của các luồng đường đi như vậy, trong giới hạn các khả năng thông qua, bằng giá trị lớn nhất của một luồng theo nghĩa của @def:flw-flow. Sau đó tìm trong bài báo xem ai đã đặt bài toán cho các tác giả.
:::

::: exercise exr:flw-elias-paper {level=4 source=elias1956}
Elias, Feinstein và Shannon [@elias1956] phát biểu định lý cho một lát cắt là một tập cung mà việc bỏ chúng không để lại đường đi nào từ đỉnh phát tới đỉnh thu. Chứng minh rằng mỗi tập như vậy mà tối tiểu theo quan hệ bao hàm là tập các cung thuận của một lát cắt $s$-$t$ $(S, T)$. Suy ra rằng giá trị nhỏ nhất của họ bằng giá trị nhỏ nhất của @def:flw-cut khi mọi khả năng thông qua đều dương.
:::

::: exercise exr:flw-edmonds-karp-paper {level=4 source=edmonds1972}
Edmonds và Karp [@edmonds1972] cũng nghiên cứu quy tắc tăng luồng dọc theo một đường đi có khả năng thông qua thặng dư lớn nhất. Với các khả năng thông qua nguyên và một giá trị lớn nhất $|f^*|$, chứng minh rằng một đường đi như vậy có khả năng thông qua thặng dư ít nhất là $(|f^*| - |f|)/(2m)$. Suy ra rằng quy tắc này thực hiện $O(m \log |f^*|)$ lần tăng luồng, và đưa ra một cách tìm một đường đi như vậy.
:::

::: exercise exr:flw-history {level=4 source=schrijver2002}
Đọc bài tường thuật của Schrijver [@schrijver2002]. Harris và Ross đã nghiên cứu mạng nào, cho ai, và họ muốn tìm gì? Bài toán vận tải hỏi gì, và nó liên hệ thế nào với luồng? Cho các thời điểm của các chứng minh đầu tiên của định lý luồng cực đại lát cắt cực tiểu.
:::

::: exercise exr:flw-dinitz-paper {level=4 source=dinitz2006}
Dinitz [@dinitz2006] mô tả thuật toán năm 1970 của ông bằng các mạng phân tầng. Chứng minh khẳng định của @sec:flw-edmonds-karp rằng sau mỗi pha của @alg:flw-dinitz, khoảng cách $d_f(t)$ tăng, nên có nhiều nhất $n - 1$ pha.
:::

::: exercise exr:flw-random-compute {level=2 compute=true}
Dựng các mạng ngẫu nhiên có $n = 250, 500, 1000, 2000$ đỉnh, trong đó mỗi đỉnh có cung tới năm đỉnh ngẫu nhiên, với các khả năng thông qua ngẫu nhiên từ 1 tới 100. Lấy đỉnh phát 0 và đỉnh thu $n - 1$. Chạy `EdmondsKarp` và `Dinitz`, và đếm số lần tăng luồng, số pha và số đường đi. So sánh chúng với cận $nm$ của @thm:flw-edmonds-karp và cận $n - 1$ cho số pha.
:::
