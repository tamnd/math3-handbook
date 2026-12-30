---
title: "Các định hướng không có đỉnh hút và cây khung"
source: content/D15-randomized-algorithms/08-algorithmic-local-lemma/07-alll-sink-free.md
source_hash: "6c9f5a12"
translator: agent
reviewed_by: ""
---

Mục này đưa ra hai thể hiện cực biên. Thể hiện thứ nhất đến từ các định hướng của một đồ thị, và thể hiện thứ hai là phép bóc chu trình của D15 Chương 5.

## Các định hướng không có đỉnh hút

Cho $G$ là một đồ thị đơn hữu hạn có $n$ đỉnh và $m$ cạnh, và không có đỉnh cô lập. Một [[graph-orientation|định hướng]] gán cho mỗi cạnh một trong hai hướng của nó. Một đỉnh $v$ là một đỉnh hút nếu mọi cạnh tại $v$ đều chỉ vào $v$. Một **định hướng không có đỉnh hút** là một định hướng không có đỉnh hút nào. Với mỗi cạnh $e$, gọi $X_e$ là một đồng xu cân đối chọn hướng của cạnh đó. Với mỗi đỉnh $v$, gọi $A_v$ là biến cố $v$ là một đỉnh hút. Biến cố này phụ thuộc vào $d(v)$ đồng xu tại $v$, và $\mathbb{P}(A_v) = 2^{-d(v)}$.

::: proposition prop:alll-sink-free-extremal (Các đỉnh hút tạo thành một thể hiện cực biên) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Các biến cố $A_v$ tạo thành một thể hiện cực biên, và đồ thị phụ thuộc của nó là $G$.
:::

::: proof
Các biến của $A_v$ là các cạnh tại $v$. Vì $G$ là đồ thị đơn, các biến cố $A_u$ và $A_v$ với $u \ne v$ có chung một biến khi và chỉ khi $uv$ là một cạnh, và khi đó chúng chỉ có chung $X_{uv}$. Vậy đồ thị của @lem:lll-variables là $G$, và $G$ là một đồ thị phụ thuộc. Cho $uv$ là một cạnh. Nếu $A_u$ xảy ra, cạnh $uv$ chỉ vào $u$, nên $v$ có một cạnh đi ra và không phải là đỉnh hút. Vậy $A_u \cap A_v = \emptyset$, và thể hiện là cực biên.
:::

Với thể hiện này, @alg:alll-prs có một dạng ngắn. Guo, Jerrum và Liu đưa ra nó dưới tên Thuật toán 3 của họ, và ghi công nó cho Cohn, Pemantle và Propp [@guojerrumliu2019].

::: algorithm alg:alll-sink-popping (Bóc đỉnh hút) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Đầu vào: một đồ thị đơn hữu hạn không có đỉnh cô lập và có một định hướng không có đỉnh hút. Đầu ra: một định hướng không có đỉnh hút.

1. Định hướng mỗi cạnh bằng một đồng xu cân đối, một cách độc lập.
2. Chừng nào còn một đỉnh hút, định hướng lại mọi cạnh tại mọi đỉnh hút, bằng các đồng xu mới. Mỗi lần đi qua bước này là một lượt.
3. Trả về định hướng.
:::

Đây là một thuật toán Las Vegas. Một đồ thị có một định hướng không có đỉnh hút khi và chỉ khi không thành phần liên thông nào của nó là cây (@exr:alll-tree-free).

::: corollary cor:alll-sink-free (Các định hướng không có đỉnh hút phân phối đều) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Cho $G$ như trên, gọi $Z_0 > 0$ là số định hướng không có đỉnh hút của nó, và gọi $Z_1$ là số định hướng có đúng một đỉnh hút. Khi đó @alg:alll-sink-popping trả về mỗi định hướng không có đỉnh hút với xác suất $1/Z_0$. Số lượt $L$ của nó có $\mathbb{E}\,L \le 2^m/Z_0$, và số đỉnh hút được lấy mẫu lại trung bình đúng bằng $Z_1/Z_0$.
:::

::: proof
Theo @prop:alll-sink-free-extremal, thể hiện là cực biên, và @alg:alll-sink-popping là @alg:alll-prs cho thể hiện đó. Các đồng xu cho phân phối đều $\mu$ trên $2^m$ định hướng, và $q = \mu(\text{không có đỉnh hút}) = Z_0/2^m > 0$. Vậy @thm:alll-prs-extremal cho phân phối $\mu(\,\cdot \mid \text{không có đỉnh hút})$, phân phối đều trên các định hướng không có đỉnh hút, và $\mathbb{E}\,L \le 1/q = 2^m/Z_0$. Trong @sec:alll-prs chúng ta đã thấy rằng $q_I = \mu(\operatorname{occ} = I)$ với một thể hiện cực biên. Vậy $q_\emptyset = Z_0/2^m$, và $q_v$ là số định hướng trong đó $v$ là đỉnh hút duy nhất, chia cho $2^m$. Tổng các $q_v$ là $Z_1/2^m$, và @thm:alll-prs-time cho giá trị trung bình $Z_1/Z_0$.
:::

Đây là Định lý 15 của Guo, Jerrum và Liu. Định lý 16 của họ chứng minh $Z_1/Z_0 \le n(n - 1)$ với một đồ thị liên thông không phải là cây. Với một đồ thị mà mỗi đỉnh có bậc $3$, @thm:alll-kolipaka-szegedy cho cận $p/(p_c - p) = 27/5$ cho mỗi đỉnh, với $p = 1/8$ và $p_c = 4/27$ [@guojerrumliu2019]. @fig:alll-sink-free vẽ một đỉnh hút của $K_4$, và một cạnh đổi hướng để bỏ đỉnh hút đó.

::: figure fig:alll-sink-free {fig=d15-alll-sink-free width=0.7}
Hai định hướng của $K_4$. Bên trái, đỉnh $3$ ở tâm là một đỉnh hút, được vẽ thành một vòng tròn. Bên phải, cạnh giữa $2$ và $3$, được tô màu, chỉ theo hướng ngược lại, và không có đỉnh hút nào.
:::

::: example ex:alll-k4 (Bóc đỉnh hút trên $K_4$ và $C_4$)
Đồ thị $K_4$ có $64$ định hướng. Một chương trình liệt kê chúng tìm được $Z_0 = 32$ định hướng không có đỉnh hút và $8$ định hướng trong đó một đỉnh cho trước là đỉnh hút duy nhất, nên $Z_1 = 32$. Hai đỉnh bất kỳ đều là láng giềng, nên mỗi lúc có nhiều nhất một đỉnh hút, và mỗi lượt lấy mẫu lại một đỉnh hút. Vậy số lượt trung bình đúng bằng $Z_1/Z_0 = 1$, so với cận $4 \cdot \frac{27}{5} = \frac{108}{5}$ của @thm:alll-kolipaka-szegedy.

Chúng tôi chạy @alg:alll-sink-popping $10^5$ lần với bộ sinh `rand.NewPCG(2026, 8)` của Go. Cả $32$ định hướng không có đỉnh hút đều xuất hiện, mỗi định hướng từ $2989$ đến $3224$ lần, và thống kê $\chi^2$ so với phân phối đều là $29.5$ với $31$ bậc tự do. Số lượt trung bình là $0.9981 \pm 0.0088$, một khoảng tin cậy $95\%$ chứa $1$.

Chu trình $C_4$ có $Z_0 = 2$ trong $16$ định hướng và $Z_1 = 12$, nên số đỉnh hút được lấy mẫu lại trung bình là $6$. Với $C_4$, chương trình `TestPRSLaw` tính số lượt trung bình chính xác, $27/5$, và phân phối chính xác của đầu ra trên $K_4$ và $C_4$, là phân phối đều. Với $C_4$, ta có $p = \frac{1}{4} = p_c$, nên @thm:alll-kolipaka-szegedy không cho cận nào.
:::

::: example ex:alll-cube (Hình lập phương)
Gọi $Q_3$ là đồ thị của hình lập phương $\{0, 1\}^3$, có $8$ đỉnh và $12$ cạnh. Trong $4096$ định hướng của nó, $Z_0 = 962$ định hướng không có đỉnh hút và $Z_1 = 8 \cdot 279 = 2232$ định hướng có đúng một đỉnh hút (@exr:alll-cube-exact). Vậy số đỉnh hút được lấy mẫu lại trung bình là $2232/962 = 1116/481 \approx 2.320$, so với cận $8 \cdot \frac{27}{5} = \frac{216}{5}$. Trong $10^5$ lần chạy với bộ sinh `rand.NewPCG(2026, 8)`, cả $962$ định hướng đều xuất hiện, mỗi định hướng từ $76$ đến $134$ lần, với $\chi^2 = 1008.3$ với $961$ bậc tự do. Số lượt trung bình là $1.9049 \pm 0.0122$, và số đỉnh hút được lấy mẫu lại trung bình là $2.3184 \pm 0.0152$, khoảng này chứa $1116/481$. @fig:alll-prs vẽ một lần chạy.
:::

::: figure fig:alll-prs {fig=d15-alll-prs width=1.0}
Một lần chạy bóc đỉnh hút trên hình lập phương, với bộ sinh `rand.NewPCG(2026, 13)`. Lượt $0$ có các đỉnh hút $3$ và $4$, được vẽ thành các vòng tròn, và sáu cạnh tại chúng, được tô màu, nhận hướng mới. Lượt $1$ có đỉnh hút $6$, và ba cạnh của nó nhận hướng mới. Lượt $2$ không có đỉnh hút nào.
:::

## Bóc chu trình

Cho $G$ là một đồ thị đơn liên thông hữu hạn có $n \ge 2$ đỉnh và một gốc $r$. Với mỗi $x \ne r$, gọi $Y_x$ là một láng giềng ngẫu nhiên đều của $x$, tất cả đều độc lập, và vẽ mũi tên $x \to Y_x$. Một chu trình mũi tên là một danh sách $x_1, \dots, x_k$ gồm $k \ge 2$ đỉnh khác nhau, đều khác $r$, với $Y_{x_i} = x_{i+1}$ khi $i < k$ và $Y_{x_k} = x_1$. Với mỗi danh sách $C$ như vậy trong $G$, sai khác một phép quay vòng, gọi $A_C$ là biến cố các mũi tên của $C$ có mặt.

::: proposition prop:alll-wilson-prs (Bóc chu trình là lấy mẫu loại bỏ từng phần) {lean="none: planned for Math3/D15/Ch08AlgorithmicLLL.lean"}
Trong khung cảnh này:

1. Các biến cố $A_C$ tạo thành một thể hiện cực biên.
2. Không biến cố nào xảy ra khi và chỉ khi các mũi tên tạo thành một cây khung với mọi đường đi đều hướng về $r$. Vậy @alg:alll-prs trả về một cây khung phân phối đều.
3. Lấy các chồng mũi tên của @sec:rwg-wilson, và cho mỗi lượt của @alg:alll-prs lấy mũi tên kế tiếp tại mỗi đỉnh từ chồng của đỉnh đó. Khi đó @alg:alll-prs và @alg:rwg-wilson của Wilson dừng với xác suất $1$, bóc cùng các chu trình có màu và trả về cùng một cây.
:::

::: proof

1. Các biến của $A_C$ là các $Y_x$ với $x$ nằm trên $C$. Cho $C \ne C'$ có chung một đỉnh $x$. Nếu cả hai biến cố đều xảy ra, hãy đi theo các mũi tên từ $x$: mỗi đỉnh có một mũi tên đi ra, nên cả hai chu trình là cùng một danh sách xuất phát từ $x$, và $C = C'$. Vậy $A_C \cap A_{C'} = \emptyset$.
2. Đi theo các mũi tên từ một đỉnh bất kỳ. Đường đi hoặc tới $r$, đỉnh không có mũi tên, hoặc quay về một đỉnh của chính nó, và khi đó khép lại một chu trình mũi tên. Vậy khi không có chu trình nào, mọi đỉnh đều có một đường đi tới $r$, và $n - 1$ mũi tên tạo thành một đồ thị liên thông trên $n$ đỉnh, tức là một [[spanning-tree|cây khung]]. Một cây không có chu trình, nên chiều ngược lại cũng đúng. Mỗi cây khung có đúng một định hướng về phía $r$, và định hướng đó có xác suất $\prod_{x \ne r} d(x)^{-1}$, như nhau với mọi cây. Vậy $q > 0$, và theo @thm:alll-prs-extremal, đầu ra phân phối đều trên các cây khung.
3. Mỗi đỉnh có một mũi tên đi ra, nên các chu trình đang hiện của một lượt không có đỉnh chung. Bóc chúng lần lượt từng chu trình là một dãy các lần bóc, vì một lần bóc chỉ thay đổi các mũi tên trên cùng tại các đỉnh của chính nó. Vậy các lượt của @alg:alll-prs tạo thành một dãy các lần bóc, và các phần tử của chồng mà nó đọc là độc lập và mới, đúng như @alg:alll-prs đòi hỏi. Thuật toán Wilson cũng là một dãy các lần bóc, và nó kết thúc với xác suất $1$, như @sec:rwg-wilson chỉ ra. Khi nó kết thúc, @lem:rwg-popping nói rằng mọi dãy các lần bóc đều bóc đúng các chu trình có màu đó, mỗi chu trình một lần, rồi làm hiện ra cùng một cây. Vậy các lượt cũng dừng, với cùng các chu trình và cùng cây đó.
:::

Vậy @prop:alll-wilson-prs cho một chứng minh thứ hai của phần đầu của @thm:rwg-wilson: cây của Wilson là cây của @alg:alll-prs trên cùng các chồng, và cây đó phân phối đều.

::: example ex:alll-popping (Bóc chu trình trên bốn đỉnh)
Lấy các đỉnh $0, 1, 2, 3$, các cạnh $01$, $03$, $12$, $13$, $23$ và gốc $0$. Các chồng, phần tử trên cùng viết trước, là $(2, 3, 0)$ tại $1$, $(1, 1, 3)$ tại $2$ và $(2, 0)$ tại $3$; mỗi phần tử là đỉnh mà mũi tên chỉ tới.

1. Lượt $0$ làm hiện ra $1 \to 2$, $2 \to 1$ và $3 \to 2$. Chu trình $1, 2$ bị bóc.
2. Lượt $1$ làm hiện ra $1 \to 3$, $2 \to 1$ và $3 \to 2$. Chu trình $1, 3, 2$ bị bóc.
3. Lượt $2$ làm hiện ra $1 \to 0$, $2 \to 3$ và $3 \to 0$, một cây khung.

Thuật toán Wilson trên cùng các chồng, xuất phát từ $1$ rồi từ $2$, cho cùng cây đó. Nó cũng bóc hai mũi tên tại $1$, hai tại $2$ và một tại $3$. Đồ thị có $8$ cây khung trong số $3 \cdot 2 \cdot 3 = 18$ cách chọn các mũi tên, nên $q = 4/9$. @fig:alll-popping vẽ ba lượt.
:::

::: figure fig:alll-popping {fig=d15-alll-popping width=1.0}
Các lượt của @ex:alll-popping, với gốc $0$ được vẽ thành một vòng tròn. Các đường màu xám là các cạnh của đồ thị, và các mũi tên là các mũi tên trên cùng của các chồng. Các mũi tên của chu trình bị bóc được tô màu.
:::

Chương trình `TestPoppingTrees` kiểm tra phần 2 trên cả $208$ đồ thị có không quá $6$ đỉnh, sai khác một phép đẳng cấu, với mọi gốc. Số cách chọn các mũi tên không có chu trình bằng số cây khung trong định lý ma trận-cây (@thm:gmx-matrix-tree). Với không quá $4$ đỉnh, chương trình còn kiểm tra rằng phân phối chính xác của đầu ra là phân phối đều. Chương trình `TestWilsonIsPRS` kiểm tra phần 3 trong $1194$ lần chạy trên các đồ thị liên thông ngẫu nhiên có từ $2$ đến $7$ đỉnh, lấy từ `rand.NewPCG(2026, 87)`. Mỗi lần, hai thuật toán cho cùng một cây và cùng các lần bóc.

::: check chk:alll-sink-free

1. @alg:alll-sink-popping làm gì trên đường đi ba đỉnh?
:::
