---
title: "Sơ đồ xấp xỉ và bộ lấy mẫu"
source: content/D15-randomized-algorithms/10-counting-and-sampling/02-cntg-schemes.md
source_hash: "2090d305"
translator: agent
reviewed_by: ""
---

Một *bài toán đếm* cho mỗi đầu vào $x$ một tập hữu hạn $\Omega(x)$, tập các nghiệm, và hỏi giá trị $f(x) = |\Omega(x)|$. Đầu vào là một xâu, chẳng hạn mã của một đồ thị, và $|x|$ là độ dài của nó. Với các cặp ghép, $x$ là một đồ thị $G$ và $\Omega(x) = \mathcal{M}(G)$. Một *bài toán lấy mẫu* hỏi một phần tử ngẫu nhiên của $\Omega(x)$ có phân phối đều, hay có một phân phối gần với phân phối đều.

## Sơ đồ xấp xỉ

::: definition def:cntg-fpras (Sơ đồ xấp xỉ) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Một *sơ đồ xấp xỉ ngẫu nhiên* cho $f$ là một thuật toán ngẫu nhiên hóa nhận một đầu vào $x$ và một số $\varepsilon \in (0, 1]$, và cho ra một số $Z$ với
$$
\mathbb{P}\big((1 - \varepsilon) f(x) \le Z \le (1 + \varepsilon) f(x)\big)
    \ge \tfrac34 .
$$
Nó là một *sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ* nếu thời gian chạy của nó bị chặn bởi một đa thức theo $|x|$ và $1/\varepsilon$.
:::

Đây là sơ đồ xấp xỉ của D14 Chương 7. Chương đó viết độ chính xác dưới dạng $1/e$ với một số nguyên $e$; hai dạng cho cùng một lớp hàm. Nếu $f(x) = 0$ thì sơ đồ phải cho ra $0$ với xác suất ít nhất là $\frac34$. Cận $\frac34$ không quan trọng. Hãy chạy sơ đồ $2k + 1$ lần, với các bit ngẫu nhiên độc lập, và cho ra trung vị $M$ của các đầu ra. Nếu $2k + 1 \ge 8 \ln(1/\delta)$ thì
$$
\mathbb{P}\big((1 - \varepsilon) f(x) \le M \le (1 + \varepsilon) f(x)\big)
    \ge 1 - \delta ,
$$
theo mẹo trung vị (@prop:bins-median-trick) với $\theta = f(x)$ và sai số $\varepsilon f(x)$. Vậy cái giá của một xác suất thất bại nhỏ là một thừa số $O(\ln(1/\delta))$ về thời gian. Chúng ta nói rằng một thuật toán cho một ước lượng $(\varepsilon, \delta)$ của $f(x)$ nếu đầu ra của nó nằm trong $[(1 - \varepsilon) f(x), (1 + \varepsilon) f(x)]$ với xác suất ít nhất là $1 - \delta$.

::: pitfall pit:cntg-additive (Một sai số cộng là không đủ)
Với một công thức có $n$ biến, ước lượng Monte Carlo đơn giản (@def:monte-carlo-estimator) rút $N$ phép gán đều và cho ra $2^n$ nhân với tỉ lệ các phép gán thỏa mãn công thức. Sai số của nó vào khoảng $2^n/\sqrt{N}$ (@thm:monte-carlo-error). Đây là một sai số nhỏ so với $2^n$, nhưng không nhỏ so với $f(x)$ khi $f(x)$ nhỏ. Với công thức $x_1 \wedge \dots \wedge x_n$, có một nghiệm, ước lượng bằng $0$ với xác suất $(1 - 2^{-n})^N$. Xác suất này gần $1$ trừ khi $N$ có cỡ $2^n$ (@exr:cntg-plain-monte-carlo).
:::

## Bộ lấy mẫu gần đều

Chúng ta đo khoảng cách từ một phân phối đến phân phối đều bằng khoảng cách biến phân toàn phần (@def:total-variation). Một bộ lấy mẫu có thể thất bại, và khi đó nó cho ra một ký hiệu $\bot$ không phải là một nghiệm. Vậy phân phối $\nu$ của nó là một phân phối trên $\Omega(x) \cup \{\bot\}$, và chúng ta so sánh nó với phân phối đều $u$ trên $\Omega(x)$, được xem như một phân phối trên cùng tập đó.

::: definition def:cntg-fpaus (Bộ lấy mẫu gần đều) {lean="none: planned for Math3/D15/Ch10Counting.lean, with the law of the output as a PMF"}
Một **bộ lấy mẫu gần đều** cho $\Omega$ là một thuật toán ngẫu nhiên hóa nhận một đầu vào $x$ và một số $\delta \in (0, 1)$, gọi là dung sai, và cho ra một phần tử của $\Omega(x) \cup \{\bot\}$ có phân phối $\nu$ thỏa mãn $d_{TV}(\nu, u) \le \delta$ khi $\Omega(x) \ne \emptyset$. Khi $\Omega(x) = \emptyset$, nó cho ra $\bot$. Nó là một **bộ lấy mẫu gần đều thời gian đa thức đầy đủ** nếu thời gian chạy của nó bị chặn bởi một đa thức theo $|x|$ và $\ln(1/\delta)$.
:::

Hai định nghĩa khác nhau ở cách thời gian tăng theo độ chính xác: như một đa thức theo $1/\varepsilon$ với việc đếm, nhưng theo $\ln(1/\delta)$ với việc lấy mẫu. Jerrum nhấn mạnh rằng điều này là có chủ ý [@jerrum2003, Remarks 3.2]. Sai số tương đối của một số đếm chỉ có thể được làm nhỏ hơn với một cái giá cao: với các mẫu độc lập, sai số của một trung bình giảm như $1/\sqrt{N}$. Ngược lại, một phân phối có thể được đưa đến gần phân phối đều với một cái giá thấp: một xích Markov tiến đến phân phối dừng của nó với một tốc độ mũ.

::: example ex:cntg-glauber-sampler (Động lực học Glauber là một bộ lấy mẫu gần đều)
Cho $G$ có $n$ đỉnh và bậc lớn nhất $\Delta \ge 1$, và cho $q > 2\Delta$. Hãy tìm một cách tô màu đúng bằng phương pháp tham lam, chạy động lực học Glauber từ cách tô màu đó trong
$$
T(\delta) = \Big\lceil \frac{q - \Delta}{q - 2\Delta} \, n \big(\ln n
    + \ln \tfrac1\delta\big) \Big\rceil
$$
bước, và cho ra trạng thái. Theo @thm:mcmc-colourings, phân phối của đầu ra cách phân phối đều trên các cách tô màu đúng bằng $q$ màu không quá $\delta$. Mỗi bước tốn $O(q)$, và $(q - \Delta)/(q - 2\Delta) \le \Delta + 1$. Vậy đây là một bộ lấy mẫu gần đều thời gian đa thức đầy đủ. Nó là một thuật toán Monte Carlo: nó luôn dừng sau $T(\delta)$ bước, và đầu ra của nó gần đều nhưng không đều chính xác.
:::

## Bài toán tự quy dẫn

Mối liên hệ giữa đếm và lấy mẫu cần thêm một tính chất: các nghiệm của một đầu vào phải tách thành các nghiệm của một vài đầu vào nhỏ hơn của cùng bài toán.

::: definition def:cntg-self-reducible (Bài toán đếm tự quy dẫn) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Một bài toán đếm $\Omega$ là **tự quy dẫn** nếu có các đa thức $d$ và $k$ và một thuật toán thời gian đa thức làm việc sau cho mỗi đầu vào $x$ và mỗi đầu vào $y$ mà nó đi đến từ $x$. Hoặc nó nói rằng $y$ là một [[leaf|lá]] và cho tập $\Omega(y)$, là tập có nhiều nhất một phần tử. Hoặc nó cho các đầu vào $y_1, \dots, y_j$ với $1 \le j \le k(|x|)$, gọi là *các con* của $y$, có độ dài không quá $|x|$, và một song ánh tính được trong thời gian đa thức, từ hợp rời của các tập $\Omega(y_1), \dots, \Omega(y_j)$ lên $\Omega(y)$. Mỗi đường đi qua các con từ $x$ đến một lá sau nhiều nhất $d(|x|)$ bước.
:::

Các đầu vào đi đến được từ $x$ tạo thành *cây tự quy dẫn* của $x$. Độ sâu của nó không quá $d = d(|x|)$, và mỗi nút có nhiều nhất $k = k(|x|)$ con. Mỗi nút $y$ thỏa mãn $f(y) = f(y_1) + \dots + f(y_j)$. Vậy các nghiệm của $x$ tương ứng một đối một với các lá có một nghiệm: hãy đi theo các song ánh từ một lá như vậy lên đến gốc. Tên gọi là [[self-reducible-counting-problem|bài toán đếm tự quy dẫn]]. D14 Chương 7 gọi một tính chất có liên quan là tính tự quy dẫn xuống dưới.

::: example ex:cntg-self-reducible (Ba bài toán tự quy dẫn)

1. Các cặp ghép. Một nút là một đồ thị $H$. Nếu $H$ không có đỉnh nào thì nó là một lá có một cặp ghép, là cặp ghép rỗng. Nếu không, cho $v$ là đỉnh nhỏ nhất của $H$. Các con của nó là $H - v$ và các đồ thị $H - v - u$ với các láng giềng $u$ của $v$. Một cặp ghép của $H - v - u$ đi đến chính nó có thêm cạnh $vu$, và một cặp ghép của $H - v$ đi đến chính nó. Độ sâu không quá $n$, và một nút có nhiều nhất $\Delta + 1$ con.
2. Các phép gán thỏa mãn. Một nút là một công thức $\varphi$ theo các biến $x_1, \dots, x_n$ với $i$ biến đầu tiên đã được cố định. Hai con của nó cố định $x_{i+1}$ bằng $0$ và bằng $1$. Một nút có cả $n$ biến đã được cố định là một lá, có một nghiệm nếu $\varphi$ đúng tại đó và không có nghiệm nào nếu $\varphi$ sai.
3. Các cách tô màu. Một nút là một đồ thị với $q$ màu và một số đỉnh đã được tô màu. Các con của nó tô đỉnh chưa tô màu nhỏ nhất bằng từng màu trong $q$ màu. Một nút có mọi đỉnh đã được tô màu là một lá, có một nghiệm nếu cách tô màu là đúng.
:::

::: example ex:cntg-c4-tree (Cây của chu trình có bốn đỉnh)
Cho $C_4$ có các đỉnh $1, 2, 3, 4$ và các cạnh $12, 23, 34, 41$. Nó có $7$ cặp ghép: cặp ghép rỗng, $4$ cạnh đơn, và $\{12, 34\}$ và $\{23, 41\}$. Đỉnh $1$ có các láng giềng $2$ và $4$, nên gốc có ba con: đường đi $2, 3, 4$ có $3$ cặp ghép, cạnh $34$ có $2$ cặp ghép, và cạnh $23$ có $2$ cặp ghép. Thật vậy, $3 + 2 + 2 = 7$. Đường đi $2, 3, 4$ có các con $\{3, 4\}$, với cạnh $34$, và đỉnh đơn $4$. Mỗi nhánh kết thúc tại đồ thị không có đỉnh nào. Cây có $7$ lá, mỗi lá ứng với một cặp ghép, và có độ sâu $4$ (@fig:cntg-tree).
:::

::: figure fig:cntg-tree {fig=d15-cntg-tree width=0.95}
Cây tự quy dẫn của các cặp ghép của $C_4$ trong @ex:cntg-c4-tree. Mỗi nút là đồ thị còn lại, với số cặp ghép của nó; các đỉnh đã bị bỏ được vẽ rỗng. Một bước sang trái bỏ đỉnh nhỏ nhất $v$. Một bước đến một con khác bỏ $v$ và một láng giềng $u$, và thêm cạnh $vu$ vào cặp ghép; cạnh này được viết trên bước đó. $7$ lá là đồ thị không có đỉnh nào, được vẽ bằng các dấu chấm, và cặp ghép dưới mỗi lá là cặp ghép mà đường đi của lá đó dựng nên.
:::

## Dãy các cạnh

Với các cặp ghép, cũng có một dãy các tập lồng nhau. Cho $G$ có các cạnh $e_1, \dots, e_m$ theo một thứ tự cố định, và cho $G_i$ là đồ thị có cùng các đỉnh và các cạnh $e_1, \dots, e_i$. Vậy $G_0$ không có cạnh nào và $G_m = G$. Mỗi cặp ghép của $G_{i-1}$ là một cặp ghép của $G_i$, nên $\mathcal{M}(G_{i-1}) \subseteq \mathcal{M}(G_i)$. Đặt
$$
\rho_i = \frac{|\mathcal{M}(G_{i-1})|}{|\mathcal{M}(G_i)|}
    \qquad (1 \le i \le m).
$$
Vì $|\mathcal{M}(G_0)| = 1$, tích này thu gọn lại:
$$
\rho_1 \rho_2 \cdots \rho_m = \frac{|\mathcal{M}(G_0)|}{|\mathcal{M}(G_m)|}
    = \frac{1}{|\mathcal{M}(G)|} .
$$ {#eq:cntg-telescope}

::: proposition prop:cntg-matching-ratios (Các tỉ số cho các cặp ghép) {lean="none: planned for Math3/D15/Ch10Counting.lean"}
Với $1 \le i \le m$, ta có $\frac12 \le \rho_i \le 1$. Trong cây của @ex:cntg-self-reducible, con $H - v$ của một nút $H$ có ít nhất một nửa số cặp ghép của $H$.
:::

::: proof
Các cặp ghép của $G_i$ không chứa $e_i$ là các cặp ghép của $G_{i-1}$. Cho $B$ là tập các cặp ghép của $G_i$ chứa $e_i$. Ánh xạ $M \mapsto M \setminus \{e_i\}$ gửi $B$ vào $\mathcal{M}(G_{i-1})$, vì một tập con của một cặp ghép là một cặp ghép, và nó không chứa $e_i$. Ánh xạ này là đơn ánh, vì $M = (M \setminus \{e_i\}) \cup \{e_i\}$. Vậy $|B| \le |\mathcal{M}(G_{i-1})|$ và
$$
|\mathcal{M}(G_i)| = |\mathcal{M}(G_{i-1})| + |B|
    \le 2 \, |\mathcal{M}(G_{i-1})| .
$$
Điều này cho $\rho_i \ge \frac12$, và $\rho_i \le 1$ đúng vì $\mathcal{M}(G_{i-1}) \subseteq \mathcal{M}(G_i)$. Với cây, các cặp ghép của $H$ để $v$ đứng một mình là các cặp ghép của $H - v$. Một cặp ghép phủ $v$ chứa một cạnh $vu$, và ánh xạ bỏ cạnh này là một đơn ánh vào $\mathcal{M}(H - v)$, theo cùng lập luận.
:::

::: example ex:cntg-c4-chain (Dãy của chu trình có bốn đỉnh)
Lấy $C_4$ với các cạnh theo thứ tự $12, 23, 34, 41$. Khi đó $G_1$ là một cạnh có $2$ cặp ghép, $G_2$ là đường đi $1, 2, 3$ có $3$ cặp ghép, $G_3$ là đường đi $1, 2, 3, 4$ có $5$ cặp ghép, và $G_4 = C_4$ có $7$ cặp ghép. Các tỉ số là $\frac12, \frac23, \frac35, \frac57$, tất cả đều nằm trong $[\frac12, 1]$, và tích của chúng là $\frac17$. @fig:cntg-telescope cho thấy dãy của $K_4$ theo cùng cách đó.
:::

::: figure fig:cntg-telescope {fig=d15-cntg-telescope width=0.95}
Dãy $G_0, G_1, \dots, G_6$ cho $K_4$, với các cạnh được thêm vào theo thứ tự $12, 13, 14, 23, 24, 34$. Dưới mỗi đồ thị là số cặp ghép của nó, và trên mỗi mũi tên là tỉ số $\rho_i$. Tích của các tỉ số là $\frac{1}{10}$.
:::

Dãy các cạnh có $m$ bước và cây có độ sâu $n$, và cả hai đều có các tỉ lệ ít nhất là $\frac12$. Dãy thì đơn giản hơn, vì một mẫu đều của $\mathcal{M}(G_i)$ là tất cả những gì chúng ta cần để ước lượng $\rho_i$: chúng ta đếm tỉ lệ các mẫu không chứa $e_i$.

::: check chk:cntg-schemes

1. Một sơ đồ cho ra $Z = 9$ với một số đếm $f(x) = 10$. Với những $\varepsilon$ nào thì đầu ra này nằm trong khoảng của @def:cntg-fpras?
2. Gốc của cây trong @ex:cntg-c4-tree có ba con. Con $C_4 - 1$ có tỉ lệ nào của $7$ cặp ghép?
:::
