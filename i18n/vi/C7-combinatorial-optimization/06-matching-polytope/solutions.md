---
title: "Lời giải"
source: content/C7-combinatorial-optimization/06-matching-polytope/solutions.md
source_hash: "1d4c42dc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mpol-opening
1. Công thức cho $x_{ab} = \frac12 (1 - \frac13 - \frac13 + \frac13) = \frac13$, và cả sáu giá trị còn lại đều là $\frac13$. Điểm này là tổ hợp lồi của các cặp ghép thứ hai, thứ ba và thứ tư với các trọng số $\frac13$.
2. Chi phí là $3 - (p + q + r)$. Tại góc $(1, 1, 1)$, nó bằng 0. Góc này là cặp ghép hoàn hảo $\{ad, be, cf\}$, nên cả hai giá trị nhỏ nhất đều là 0.
3. Lát cắt gồm cạnh $e$ này. Vậy $x_e \ge 1$, và cùng với phương trình tại một đầu thì $x_e = 1$. Cạnh này nằm trong mỗi cặp ghép hoàn hảo.
4. Tập gồm cả bảy đỉnh là lẻ, và không có cạnh nào rời nó. Bất đẳng thức của nó là $0 \ge 1$. Điều này đúng với các cạnh bất kỳ.
:::

::: answer chk:mpol-bipartite
1. Đó là $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ với các trọng số $\frac12$. Không có ma trận hoán vị $2 \times 2$ nào khác, và chỉ ma trận thứ nhất có số 1 ở vị trí 11. Vậy tổ hợp lồi này là duy nhất.
2. Phép đếm cho ít nhất $16 - 7 = 9$. Một góc là một ma trận hoán vị, và nó có 12 số 0.
3. Các góc là các cặp ghép: cặp ghép rỗng, ba cặp ghép có một cạnh, và $\{12, 34\}$. Viết thành điểm, chúng là 0, ba vectơ đơn vị và $(1, 0, 1)$.
4. Với $\theta \le \frac12$, mọi đỉnh của $A$ nằm trong $C_\theta$, và không có đỉnh nào của $B$, vì $\frac12 > 1 - \theta$ là sai. Với $\theta > \frac12$ thì ngược lại. Vậy hai phía là các phủ xuất hiện, mỗi phủ có hai đỉnh.
:::

::: answer chk:mpol-edmonds
1. Phép quy nạp cần cả $G_1$ và $G_2$ có ít đỉnh hơn $G$. Nếu $U$ chỉ có một đỉnh thì việc co $U$ không thay đổi gì, và $G_2 = G$.
2. Không. Nó là trung điểm của hai cặp ghép hoàn hảo của chu trình. Không có giá trị nào bằng 0, và không có tập lẻ nào với $3 \le \lvert U \rvert \le 1$. Vậy ta ở Trường hợp 3, nhưng trường hợp này cần một góc: bốn phương trình chỉ có hạng 3.
3. Hai tam giác không có cạnh nào giữa chúng, với $\frac12$ trên mỗi cạnh.
4. Trong Trường hợp 2, với điểm $x^1$: các bất đẳng thức của nó là các bất đẳng thức của các tập con lẻ của $U$. Trong Trường hợp 3, các chu trình lẻ bị loại bởi một bất đẳng thức như thế.
:::

::: answer chk:mpol-matching
1. Giả sử tam giác là $a, b, c$. Bất đẳng thức là $x_{ab} + x_{ac} + x_{bc} \le 1$. Cạnh thứ tư không xuất hiện trong đó.
2. Lấy $z_V = 1$ và mọi số khác bằng 0. Mỗi cạnh nằm trong $V$, và giá trị là $\frac{5 - 1}{2} = 2$. Có một cặp ghép có hai cạnh.
3. Không. Khi đó $\lvert W \rvert = 2 \lvert A \rvert$ là số chẵn.
4. Lấy $z_U = 1$ cho cả hai tam giác, hoặc $z_V = 1$. Trong cả hai trường hợp, giá trị là 2, và có một cặp ghép có hai cạnh. Không có $y_v$ nào dương, nên $A$ rỗng. Đồ thị có một thành phần với năm đỉnh, và công thức cho $\frac{5 + 0 - 1}{2} = 2$.
:::

::: answer chk:mpol-facets
1. $K_8$ có $7 \cdot 5 \cdot 3 = 105$ cặp ghép hoàn hảo, và 15 trong số đó chứa cạnh 12. Vậy có 90 cặp ghép trên mặt tối đa này.
2. Các phần là $\{1\}$, $\{2, 3\}$, $\{4, 5\}$ và $\{6\}$. Cặp ghép $\{12, 34, 56\}$ chỉ có 34 trong $\delta(U)$ và có cả ba cạnh trong $\delta(W)$.
3. Có ba mặt tối đa: $x_{12} \ge 0$, $x_{23} \ge 0$ và $x_{12} + x_{23} \le 1$. Mặt cuối cùng thuộc về đỉnh 2, và hai đỉnh kề của nó không kề nhau.
4. Đa diện lồi này là một điểm, có số chiều 0, nhưng $\binom22 - 2 = -1$. Hai đỉnh có cùng một phương trình. Chứng minh cần ba đỉnh để thấy rằng các phương trình độc lập.
:::

::: answer chk:mpol-t-join
1. Đường đi qua $a$ có trọng số $\frac23$ và đường đi qua $b$ có trọng số $\frac13$.
2. Với $c \ge 0$, độ dài của một đường đi ngắn nhất từ $s$ đến $t$ là giá trị nhỏ nhất của $cx$ trên mọi $x \ge 0$ có $x(\delta(U)) \ge 1$ với mỗi tập $U$ chứa $s$ mà không chứa $t$. Một $T$-nối với $T = \{s, t\}$ chứa một đường đi như thế.
3. Khi và chỉ khi số lá là chẵn. Khi đó mỗi $T$-lát cắt chứa một cạnh, vì cây liên thông. Nếu số này lẻ thì không có $T$-nối nào, và hệ không có nghiệm.
4. Hệ của @thm:mpol-edmonds cho các cặp ghép hoàn hảo.
:::

::: answer chk:mpol-separation
1. Đường đi từ 0 đến 5 trong cây có các cạnh 01, 12, 24 và 45, và bốn cạnh này chia $T$ thành hai phần lẻ. Các nhãn của chúng là 10, 4, 8, 4. Một lát cắt nhỏ nhất có khả năng thông qua 4, tính theo phần mười, chẳng hạn với tập $\{0, 1\}$.
2. Một cây Gomory-Hu được dựng từ các lát cắt nhỏ nhất giữa hai đỉnh, và các luồng chỉ tìm được chúng khi không có khả năng thông qua nào âm. Một điểm có một giá trị âm bị tách ra bởi $x_e \ge 0$.
3. Có: khi đó mỗi lát cắt có giá trị ít nhất là 1. Chiều ngược lại sai. Cặp ghép hoàn hảo $\{12, 34\}$ của $K_4$ có giá trị 0 trên lát cắt của $\{1, 2\}$, nên cây của nó có một nhãn 0.
4. Cây có $n - 1$ cạnh và ít nhất hai lá. Cạnh tại một lá có lát cắt của một đỉnh, với giá trị 1. Vậy nhiều nhất $n - 3$ cạnh có thể cho một lát cắt bị vi phạm.
:::

::: answer chk:mpol-extension
1. Góc $j$ cách cạnh đối diện một khoảng bằng 1 và cách hai cạnh kia một khoảng bằng 0. Vậy $S$ là ma trận đơn vị có ba hàng, sai khác thứ tự. Hạng của nó là 3, nên hạng không âm của nó cũng là 3.
2. Dùng 15 cặp ghép hoàn hảo: $x = \sum_M \lambda_M \chi^M$, $\sum_M \lambda_M = 1$, và $\lambda_M \ge 0$. Đó là 15 bất đẳng thức.
3. Nhiều nhất là 6, số mặt của nó. Với tám góc, mỗi hàng trong hai hàng này có phần tử 1 ở chỗ hàng kia có 0.
4. Các điểm $(1, 1, 0)$ và $(0, 2, 1)$.
:::

::: answer chk:mpol-computing
1. Nó là một góc của bài toán quy hoạch, và nó nằm trong $\operatorname{PM}(G)$. Một tổ hợp lồi của từ hai cặp ghép hoàn hảo trở lên không phải là một góc.
2. Khi bỏ hàng 1 và cột 2, chỉ còn lại $B_{21} = 8$. Vậy số cần xét là $4 \cdot 8 / 4 = 8$. Nó chẵn, nên 12 không nằm trong cặp ghép nhẹ nhất.
3. Khi đó $\det B = 4 - 4 = 0$. Hai cặp ghép có cùng trọng số, và các số hạng của chúng triệt tiêu nhau.
4. Không. Sau vòng cuối cùng, mọi bất đẳng thức lát cắt lẻ đều đúng, nên điểm này là một góc của $\operatorname{PM}(G)$.
:::

## Bài tập

::: solution exr:mpol-quarter
Lấy bốn phép quay: $P_k$ có các số 1 ở các vị trí $(i, j)$ với $j - i \equiv k \pmod 4$, cho $k = 0, 1, 2, 3$. Mỗi vị trí thuộc về đúng một ma trận trong số đó, nên ma trận đã cho là $\frac14 (P_0 + P_1 + P_2 + P_3)$. Một tổ hợp lồi của ba ma trận hoán vị có nhiều nhất $3 \cdot 4 = 12$ phần tử dương, mà ta cần 16.
:::

::: solution exr:mpol-fractional-triangle
Tại một góc có ba ràng buộc độc lập chặt (@prop:cvxs-extreme-active). Nếu cả ba tổng đều bằng 1 thì $x = (\frac12, \frac12, \frac12)$. Nếu không, có một $x_i = 0$, chẳng hạn $x_3 = 0$. Phần còn lại là $x_1, x_2 \ge 0$, $x_1 + x_2 \le 1$ và $x_1, x_2 \le 1$. Đây là một tam giác có các góc $(0, 0)$, $(1, 0)$ và $(0, 1)$. Một góc của $P$ có $x_3 = 0$ là một góc của tam giác này. Vậy ngoài điểm trên, các ứng viên chỉ còn là 0 và ba vectơ đơn vị. Cả năm điểm đều nằm trong $P$, và tại mỗi điểm có ba ràng buộc độc lập chặt.
:::

::: solution exr:mpol-five-cycle
Bất đẳng thức là $x_1 + \dots + x_5 \le 2$. Góc có $\frac12$ trên mỗi cạnh có tổng $\frac52$. Trên mặt này có năm cặp ghép có hai cạnh. Đánh số các cạnh dọc theo chu trình. Các cặp ghép là $\{i, i + 2\}$, với các số lấy theo modulo 5. Giả sử $a_i + a_{i+2} = \beta$ đúng với mọi cặp ghép này. Khi đó $a_{i+4} = \beta - a_{i+2} = a_i$ với mỗi $i$. Các bước dài 4 theo modulo 5 đi tới mọi cạnh, nên mọi $a_i$ bằng nhau. Do đó chỉ các bội của bất đẳng thức bông hoa là chặt trên mặt này, và nó là một mặt tối đa.
:::

::: solution exr:mpol-square-slack
Với các cạnh và các góc theo thứ tự,
$$ S = \begin{pmatrix} 0 & 0 & 1 & 1 \\ 1 & 0 & 0 & 1 \\ 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 \end{pmatrix} . $$
Hàng thứ nhất và hàng thứ ba có tổng $(1, 1, 1, 1)$, và hàng thứ hai với hàng thứ tư cũng vậy. Vậy hạng nhiều nhất là 3, và ba hàng đầu độc lập. Theo @thm:mpol-yannakakis, hạng không âm là độ phức tạp mở rộng của hình vuông. Nó nhiều nhất là 4, số cạnh của hình vuông. Nếu nó nhiều nhất là 3 thì theo lập luận của Mục 6.8, hình vuông sẽ là bóng của một đa diện lồi có nhiều nhất ba bất đẳng thức, ngoài các phương trình. Một đa diện lồi như thế có số chiều nhiều nhất là 2 và có nhiều nhất ba góc, nhưng hình vuông có bốn góc.
:::

::: solution exr:mpol-neighbors
Mỗi đỉnh có một cạnh của $M$ và một cạnh của $N$. Vậy $M \cup N$ gồm các cạnh chung và các chu trình có các cạnh nằm xen kẽ trong $M$ và trong $N$. Vì $M \ne N$, có ít nhất một chu trình.

Giả sử có đúng một chu trình $C$. Cho mỗi cạnh của $M \cup N$ chi phí 0 và mọi cạnh khác chi phí 1. Các cặp ghép hoàn hảo có chi phí 0 nằm trong $M \cup N$. Chúng chứa các cạnh chung và một trong hai cặp ghép hoàn hảo của $C$. Vậy chúng là $M$ và $N$. Các điểm của $\operatorname{PM}(G)$ có $cx = 0$ tạo thành một mặt, và mặt này là bao lồi của hai cặp ghép ấy.

Giả sử có hai chu trình $C$ và $D$ hoặc nhiều hơn. Khi đó $M' = M \mathbin{\triangle} C$ và $N' = N \mathbin{\triangle} C$ là các cặp ghép hoàn hảo, và $\chi^{M'} + \chi^{N'} = \chi^M + \chi^N$. Chúng khác $M$ và $N$ vì có $D$. Nếu đoạn thẳng là một mặt thì nó sẽ chứa $\chi^{M'}$, vì trung điểm của $\chi^{M'}$ và $\chi^{N'}$ nằm trên nó. Nhưng $\chi^{M'}$ là một góc của đa diện lồi, và các góc duy nhất của đoạn thẳng là hai đầu của nó.
:::

::: solution exr:mpol-birkhoff-count
Một ma trận ngẫu nhiên kép được xác định khi ta biết khối gồm $n - 1$ hàng đầu và $n - 1$ cột đầu của nó: cột cuối suy ra từ các hàng, và hàng cuối suy ra từ các cột. Vậy ánh xạ chỉ giữ lại khối $(n-1) \times (n-1)$ là đơn ánh trên $D_n$, và nó giữ nguyên các tổ hợp lồi. Theo @thm:cvxs-caratheodory, khối của một ma trận $A \in D_n$ là một tổ hợp lồi của nhiều nhất $(n-1)^2 + 1$ khối của các ma trận hoán vị. Cùng tổ hợp lồi ấy của các ma trận hoán vị đầy đủ là một ma trận ngẫu nhiên kép có cùng khối với $A$, nên nó là $A$.
:::

::: solution exr:mpol-regular
Đặt $x_e = \frac1r$. Khi đó $x \ge 0$, và $x(\delta(v)) = 1$ với mỗi $v$. Với mỗi tập lẻ $U$, ta có $x(\delta(U)) = \lvert \delta(U) \rvert / r \ge 1$. Theo @thm:mpol-edmonds, $x$ là một tổ hợp lồi của các cặp ghép hoàn hảo. Với mỗi cạnh $e$, các trọng số của các cặp ghép chứa $e$ có tổng $x_e = \frac1r > 0$. Vậy ít nhất một cặp ghép hoàn hảo chứa $e$. (Số đỉnh phải chẵn: với một số lẻ, lát cắt của $V$ là rỗng.)
:::

::: solution exr:mpol-cubic
Ba cạnh tại mỗi đỉnh cho $3n = 2m$, nên $n$ chẵn. Giả sử $U$ lẻ. Các bậc trong $U$ có tổng $3 \lvert U \rvert = 2 \lvert E[U] \rvert + \lvert \delta(U) \rvert$. Vậy $\lvert \delta(U) \rvert$ lẻ. Nó không thể là 1, vì nếu nó bằng 1 thì cạnh duy nhất của lát cắt sẽ là một cầu. Vậy nó ít nhất là 3. Bây giờ @exr:mpol-regular với $r = 3$ cho điều phải chứng minh, với điểm $x_e = \frac13$. Đồ thị được phép có các cạnh song song.
:::

::: solution exr:mpol-half-integral
Giả sử $x$ là một góc. Hãy xét đồ thị $G^+$ gồm các cạnh có $x_e > 0$, và một thành phần của $G^+$ có $k$ đỉnh và $l$ cạnh. Mọi giá trị của nó đều dương, nên các ràng buộc chặt xác định chúng là $k$ phương trình của các đỉnh của nó. Các phương trình này phải có hạng $l$ (@prop:cvxs-extreme-active). Vậy $l \le k$. Nếu thành phần này là đồ thị hai phía thì các phương trình của nó phụ thuộc nhau: tổng của phía này bằng tổng của phía kia. Khi đó $l \le k - 1$, và nó là một cây. Nếu nó không phải là đồ thị hai phía thì nó liên thông và chứa một chu trình, nên $l = k$.

Nếu một đỉnh của thành phần này chỉ có một cạnh $uv$ trong $G^+$ thì $x_{uv} = 1$. Vậy $u$ và $v$ không có cạnh nào khác trong $G^+$, và thành phần này là cạnh ấy. Nếu mỗi đỉnh có ít nhất hai cạnh thì $2l \ge 2k$. Vậy $l = k$, mỗi đỉnh có đúng hai cạnh, và thành phần này là một chu trình. Nó không phải là đồ thị hai phía, nên độ dài của nó lẻ. Dọc theo chu trình, các giá trị là $t, 1 - t, t, \dots$, và vì độ dài lẻ nên $t = 1 - t = \frac12$.
:::

::: solution exr:mpol-two-forms
1. Cộng các phương trình của các đỉnh trong $U$. Mỗi cạnh bên trong $U$ được đếm hai lần và mỗi cạnh của lát cắt một lần: $\lvert U \rvert = 2 x(E[U]) + x(\delta(U))$. Vậy $x(\delta(U)) \ge 1$ tương đương với $2 x(E[U]) \le \lvert U \rvert - 1$.
2. Bây giờ chỉ có $2 x(E[U]) + x(\delta(U)) \le \lvert U \rvert$. Vậy $x(\delta(U)) \ge 1$ kéo theo bất đẳng thức bông hoa. Chiều ngược lại sai: $x = 0$ thỏa mỗi bất đẳng thức bông hoa, nhưng không thỏa bất đẳng thức lát cắt lẻ nào.
:::

::: solution exr:mpol-edge-cover
1. Cho $F$ là một phủ cạnh. Các cạnh của $F$ gặp $U$ phủ các đỉnh của $U$, và mỗi cạnh phủ nhiều nhất hai đỉnh trong số đó. Vậy có ít nhất $\lvert U \rvert / 2$ cạnh như thế, và vì $\lvert U \rvert$ lẻ nên có ít nhất $(\lvert U \rvert + 1)/2$ cạnh. Các cạnh này nằm trong $E[U]$ hoặc trong $\delta(U)$. Các bất đẳng thức vẫn đúng với các tổ hợp lồi.
2. Các điểm nguyên của hệ là các vectơ của các phủ cạnh, nên theo @cor:pldy-right-system, chỉ cần chứng minh rằng mỗi góc $x$ là một điểm nguyên. Gọi $F$ là tập các cạnh có $0 < x_e < 1$, và giả sử $F$ khác rỗng. Nếu $F$ chứa một chu trình thì độ dài của chu trình là chẵn, và ta có thể lần lượt cộng $\varepsilon$ và $-\varepsilon$, như trong @thm:mpol-bipartite. Nếu không, lấy một đường đi dài nhất trong $F$. Đầu mút $u$ của nó có đúng một cạnh trong $F$, nên $x(\delta(u))$ không phải là số nguyên, và nó lớn hơn 1. Điều tương tự đúng tại đầu mút kia. Vậy ta có thể lần lượt cộng $\varepsilon$ và $-\varepsilon$ dọc theo đường đi, với dấu nào cũng được. Trong cả hai trường hợp, $x$ là trung điểm của hai nghiệm khác, nên không phải là một góc.
3. Với tam giác, hệ là $0 \le x_i \le 1$, $x_i + x_j \ge 1$ với mỗi cặp, và $x_1 + x_2 + x_3 \ge 2$ từ $U = V$. Các điều kiện cho các cặp suy ra từ điều kiện cuối cùng và $x_k \le 1$. Đặt $y_i = 1 - x_i$. Hệ trở thành $y \ge 0$ và $y_1 + y_2 + y_3 \le 1$, vì khi đó cũng có $y_i \le 1$. Các góc của nó là 0 và các vectơ đơn vị. Vậy các góc $x$ là tập gồm cả ba cạnh và ba tập gồm hai cạnh, và đó là mọi phủ cạnh. Nếu không có tập $V$ thì điểm $(\frac12, \frac12, \frac12)$ là một góc.
:::

::: solution exr:mpol-rank-side
Nếu $S = TW$ với $r$ cột trong $T$ thì hạng của $S$ nhiều nhất là $r$. Điều này cho bất đẳng thức thứ nhất. Với bất đẳng thức thứ hai, viết $S = S \cdot I_q$ và $S = I_p \cdot S$ với các ma trận đơn vị. Mọi thừa số đều không âm. Trong @thm:mpol-yannakakis, các hàng ứng với các bất đẳng thức và các cột ứng với các điểm. Lấy một hàng cho mỗi mặt tối đa và một cột cho mỗi góc. Khi đó $\operatorname{xc}(P)$ nhiều nhất bằng số mặt tối đa và nhiều nhất bằng số góc. (Với một đa diện lồi có số chiều dương, mỗi bất đẳng thức của một mặt tối đa đều chặt tại một điểm nào đó, như định lý đòi hỏi. Một phương trình cho hai hàng có các phần tử 0.)
:::

::: solution exr:mpol-isolation
Cố định trọng số của mọi phần tử khác $e$. Gọi $p$ là trọng số nhỏ nhất của một tập của $\mathcal{F}$ không chứa $e$, và $p'$ là trọng số nhỏ nhất của phần còn lại $A \setminus \{e\}$ của một tập $A \in \mathcal{F}$ chứa $e$. Nếu một trong hai loại tập không tồn tại thì $e$ không bao giờ mập mờ. Nếu không, các tập nhẹ nhất chứa $e$ có trọng số $p' + w_e$ và các tập nhẹ nhất không chứa $e$ có trọng số $p$. Hai trọng số này chỉ bằng nhau khi $w_e = \alpha_e = p - p'$. Ta gọi $e$ là *mập mờ* nếu $w_e = \alpha_e$. Số $\alpha_e$ chỉ phụ thuộc vào các trọng số khác, và $w_e$ độc lập với chúng. Vậy $e$ là mập mờ với xác suất nhiều nhất là $\frac{1}{2m}$.

Nếu hai tập khác nhau $A$ và $B$ đều có trọng số nhỏ nhất thì một trong hai tập có một phần tử $e$ mà tập kia không có. Khi đó một tập nhẹ nhất chứa $e$ và một tập nhẹ nhất không chứa $e$ có cùng trọng số, và $e$ là mập mờ. Vậy xác suất để có từ hai tập nhẹ nhất trở lên không vượt quá tổng của các xác suất trên mọi phần tử, tức là $m \cdot \frac{1}{2m} = \frac12$.
:::

::: solution exr:mpol-join-from-matching
Như trong chứng minh của @thm:mpol-t-join, ta chỉ phải chứng minh rằng một nghiệm $x$ nằm phía trên một tổ hợp lồi của các $T$-nối. Có một số $N$ như thế, vì $x$ có hữu hạn thành phần. Gọi $d(v)$ là số cạnh tại $v$ trong $G$. Một đỉnh không có cạnh nào không nằm trong $T$, vì lát cắt của nó rỗng, và tập $C_v$ của nó là rỗng. Với mọi đỉnh khác, đặt $D = \lvert C_v \rvert$. Số này là $N d(v) \ge 4$, cộng thêm 1 nếu $v \in T$.

1. Cho $M$ là một cặp ghép hoàn hảo của $G'$. Các đỉnh của $C_v$ mà không có bản sao nào của một cạnh trong $M$ phủ thì được ghép với nhau bên trong $C_v$. Vậy số bản sao trong $M$ kết thúc trong $C_v$ có cùng tính chẵn lẻ với $\lvert C_v \rvert$. Vì $N$ chẵn, số này lẻ khi và chỉ khi $v \in T$. Gọi $J$ là tập các cạnh $e$ của $G$ có một số lẻ bản sao trong $M$. Khi đó bậc của $v$ trong $J$ lẻ khi và chỉ khi $v \in T$, nên $J$ là một $T$-nối.
2. Đặt $\varepsilon = \max_e x_e / N \le \frac1{16}$. Các cạnh bên trong $C_v$ phải cho một đầu $p$ của một bản sao của $e$ tổng $b_p = 1 - x_e/N$, và $b_{v^*} = 1$. Mọi số này nằm giữa $1 - \varepsilon$ và 1. Gọi $b$ là trung bình của chúng, và cho cạnh $pq$ giá trị $\alpha + \beta_p + \beta_q$ với
$$ \alpha = \frac{b}{D - 1}, \qquad \beta_p = \frac{b_p - b}{D - 2} . $$
Các số $\beta_p$ có tổng 0. Vậy tổng tại $p$ là $(D - 1) \alpha + (D - 1) \beta_p - \beta_p = b + (b_p - b) = b_p$. Mỗi giá trị ít nhất là $\frac{1 - \varepsilon}{D - 1} - \frac{2 \varepsilon}{D - 2}$. Vì $D \ge 4$, ta có $\frac{1}{D-2} \le \frac{3/2}{D - 1}$, nên giá trị ít nhất là $\frac{1 - 4 \varepsilon}{D - 1} > 0$.
3. Cho $W$ là một tập lẻ của $G'$. Trước hết, giả sử có một $C_v$ có ít nhất hai đỉnh trong $W$ và ít nhất hai đỉnh ở ngoài. Ít nhất $2 (D - 2)$ cạnh của nó nằm trong lát cắt, nên lát cắt có giá trị ít nhất là
$$ \frac{2 (D - 2)(1 - 4 \varepsilon)}{D - 1} \ge \frac43 \cdot \frac34 = 1 . $$
Nếu không, mỗi khi $W$ chia một tập $C_v$ thì một trong hai phía chỉ có một đỉnh $p$ của tập này. Các cạnh của $C_v$ tại $p$ có tổng $b_p \ge 1 - \varepsilon$. Nếu có hai tập bị chia thì lát cắt có giá trị ít nhất là $2 - 2 \varepsilon \ge 1$. Nếu không có tập nào bị chia thì $W$ là hợp của các tập $C_u$ với $u \in U$, trong đó $U \subseteq V$ là một tập nào đó. Tính chẵn lẻ của nó là tính chẵn lẻ của $\lvert U \cap T \rvert$. Vậy số này lẻ, và lát cắt có giá trị $x(\delta(U)) \ge 1$. Cuối cùng, giả sử có đúng một tập $C_v$ bị chia, với một đỉnh $p$ đứng riêng. Nếu cần, hãy thay $W$ bằng phần bù của nó để $p \in W$ và phần còn lại của $C_v$ nằm ngoài. (Lát cắt vẫn như cũ.) Nếu $p = v^*$ thì giá trị ít nhất là $b_p = 1$. Giả sử $p$ là một đầu của một bản sao của $e = uv$. Các cạnh trong $C_v$ cho $1 - x_e / N$. Nếu đầu kia của bản sao này nằm ngoài $W$ thì bản sao này góp thêm $x_e / N$. Nếu đầu kia nằm trong $W$ thì cả $C_u$ nằm trong $W$, và $N - 1$ bản sao khác của $e$ nằm trong lát cắt. Trong cả hai trường hợp, giá trị ít nhất là 1.

Với trường hợp cuối, lưu ý rằng mọi bản sao của $e$ kết thúc trong $C_u$ và trong $C_v$, và ở phía $v$ chỉ có $p$ nằm trong $W$. Vậy điểm mới $x'$ nằm trong $\operatorname{PM}(G')$, theo @thm:mpol-edmonds. Ở đây $G'$ có một số chẵn đỉnh, vì nếu không thì tập mọi đỉnh sẽ là một hợp của các tập $C_u$, và phần 3 với $U = V$ sẽ cho $0 \ge 1$. Viết $x' = \sum_M \lambda_M \chi^M$, và gọi $J_M$ là $T$-nối của $M$. Tổng của $x'$ trên các bản sao của $e$ là $x_e$, và nó là số trung bình các bản sao của $e$ trong $M$. Số bản sao này ít nhất là 1 với $e \in J_M$. Vậy $\sum_M \lambda_M \chi^{J_M} \le x$.
:::

::: solution exr:mpol-tree-extension
*Mỗi cây có một nghiệm.* Cho $H$ là một cây khung và $x = \chi^H$. Với một đỉnh $k$ và một cạnh $ij$ của $H$, đặt $\lambda_{kij} = 1$ nếu $j$ là đỉnh tiếp theo sau $i$ trên đường đi trong $H$ từ $i$ đến $k$, và $\lambda_{kij} = 0$ nếu không phải. Với các cạnh ngoài $H$, cả hai số bằng 0. Với một cạnh $ij$ của $H$, đúng một trong hai đầu của nó gần $k$ hơn. Vậy $\lambda_{kij} + \lambda_{kji} = 1 = x_{ij}$. Mỗi $i \ne k$ có đúng một đỉnh tiếp theo, và $k$ không có đỉnh nào. Vậy mọi phương trình đều đúng. Tập mọi $x$ thuộc về một nghiệm là lồi, nên nó chứa đa diện cây khung.

*Mỗi nghiệm nằm trong đa diện lồi này.* Cho $(x, \lambda)$ là một nghiệm. Ta kiểm tra hệ của @thm:spst-tree-polytope. Trước hết, $x \ge 0$. Cho $U$ là một tập đỉnh khác rỗng, và chọn $k \in U$. Khi đó
$$ x(E[U]) = \sum_{ij \in E[U]} (\lambda_{kij} + \lambda_{kji}) \le \sum_{i \in U} \sum_j \lambda_{kij} = \lvert U \rvert - 1 . $$
Ở giữa, tổng theo $j$ chạy qua mọi đỉnh kề của $i$, và nó bằng 1 với $i \ne k$ và bằng 0 với $i = k$. Với $U = V$, không có số hạng nào được thêm vào, nên $x(E) = n - 1$.

Các bất đẳng thức là $\lambda \ge 0$. Có $n \cdot 2 \lvert E \rvert \le n^2 (n - 1)$ bất đẳng thức như thế.
:::

::: solution exr:mpol-general-facets
Tổng của hai bất đẳng thức hợp lệ chỉ chặt ở những chỗ cả hai đều chặt. Vậy nếu nó cho một mặt tối đa thì cả hai bất đẳng thức đều chặt trên mặt tối đa này. Khi đó, theo tính duy nhất, mỗi bất đẳng thức là một bội của tổng. Đây là quy tắc trong gợi ý.

1. Điểm 0 và các điểm $\chi^{\{f\}}$ cho $\lvert E \rvert - 1$ cạnh $f \ne e$ nằm trên mặt này, và chúng độc lập afin.
2. *Đủ.* Giả sử $ax = \beta$ đúng với mọi cặp ghép trên mặt này, tức là với mọi cặp ghép phủ $v$. Cặp ghép chỉ gồm một cạnh $f$ tại $v$ cho $a_f = \beta$. Xét một cạnh $g = pq$ không ở tại $v$. Nếu có một đỉnh kề $u$ của $v$ khác $p$ và $q$ thì $\{uv\}$ và $\{uv, g\}$ đều nằm trên mặt này, và $a_g = 0$. Một $u$ như thế tồn tại nếu $v$ có ba đỉnh kề, hoặc có hai đỉnh kề không kề nhau, hoặc nếu $uv$ là một thành phần. Vậy mỗi phương trình của mặt này là một bội của $x(\delta(v)) = 1$, và mặt này là một mặt tối đa.

   *Cần.* Nếu $v$ không có cạnh nào thì mặt này rỗng. Nếu $v$ có một đỉnh kề $p$, và $p$ còn có cạnh khác, thì $x_{vp} \le 1$ là tổng của $x(\delta(p)) \le 1$ và các bất đẳng thức $-x_g \le 0$ cho các cạnh $g$ khác tại $p$. Nếu $v$ có đúng hai đỉnh kề $p$ và $q$ và hai đỉnh này kề nhau thì $x_{vp} + x_{vq} \le 1$ là tổng của bất đẳng thức bông hoa của tam giác và của $-x_{pq} \le 0$. Theo quy tắc, không bất đẳng thức nào trong số đó cho một mặt tối đa.
3. Giả sử mặt tối đa là mặt của $x(E[U]) \le k$ với $k = \frac12(\lvert U \rvert - 1)$. Giả sử có một $p \in U$ mà đồ thị $G[U] - p$ không có cặp ghép hoàn hảo. Mỗi cặp ghép trên mặt này có $k$ cạnh trong $E[U]$, và các cạnh ấy chỉ bỏ sót một đỉnh của $U$. Đỉnh này không bao giờ là $p$. Vậy $x(\delta(p)) \le 1$ chặt trên mặt tối đa, và hai bất đẳng thức này chỉ sai khác nhau một thừa số. Khi đó mặt tối đa được cho bởi một đỉnh, trái với giả thiết. Vậy $G[U]$ là tới hạn nhân tử.

   Một đồ thị tới hạn nhân tử là liên thông. Thật vậy, giả sử nó có từ hai thành phần trở lên. Xóa một đỉnh nằm ngoài một thành phần $K$. Phần còn lại có một cặp ghép hoàn hảo, nên $\lvert K \rvert$ chẵn. Điều này đúng với mỗi thành phần, nhưng $\lvert U \rvert$ lẻ. Bây giờ giả sử $G[U] - p$ không liên thông. Nó có một cặp ghép hoàn hảo, nên có thể chia các đỉnh của nó thành hai tập chẵn khác rỗng $A$ và $B$ không có cạnh nào giữa chúng. Các cạnh của $E[U]$ là các cạnh của $E[A \cup \{p\}]$ và các cạnh của $E[B \cup \{p\}]$, và cả hai tập đều khác rỗng. Các số cũng khớp, vì $\frac12 \lvert A \rvert + \frac12 \lvert B \rvert = k$. Vậy bất đẳng thức này là tổng của các bất đẳng thức bông hoa của $A \cup \{p\}$ và $B \cup \{p\}$, và nó không cho mặt tối đa nào.
4. Giả sử $f \notin E[U]$. Nhiều nhất một đầu của $f$ nằm trong $U$. Lấy một cặp ghép hoàn hảo $N$ của $H - p$, trong đó $p$ là đầu này, hoặc là một đỉnh bất kỳ của $U$. Khi đó $N$ và $N \cup \{f\}$ đều nằm trên mặt này, nên $a_f = 0$. Với khẳng định thứ hai, giả sử $N$ là một cặp ghép có $k$ cạnh trong $H$, bỏ sót $x$ và chứa $pz$. Khi đó $N' = (N \setminus \{pz\}) \cup \{px\}$ cũng là một cặp ghép có $k$ cạnh. Từ $a\chi^N = a\chi^{N'}$, ta được $a_{pz} = a_{px}$.
5. Gọi $H'$ là đồ thị có được từ $H$ khi $p$ được tách thành $p'$ và $p''$. Các cạnh tại $p$ có cùng một giá trị $a_1$ đi về $p'$, và mọi cạnh khác đi về $p''$. Cả hai đỉnh đều có cạnh, và $H - p$ liên thông, nên $H'$ liên thông. Nó có $\lvert U \rvert + 1$ đỉnh, một số chẵn.

   *$H'$ không có cặp ghép hoàn hảo.* Nếu có một cặp ghép như thế, với các cạnh $p'x$ và $p''z$, thì khi bỏ $p'x$ đi, nó sẽ là một cặp ghép của $H$ có $k$ cạnh, bỏ sót $x$ và chứa $pz$. Theo phần 4, các cạnh $px$ và $pz$ sẽ có cùng giá trị.

   *Mỗi đỉnh của $H'$ bị bỏ sót bởi một cặp ghép nào đó có $k$ cạnh.* Một cặp ghép hoàn hảo của $H - p$ bỏ sót $p'$ và $p''$. Với $v \ne p$, một cặp ghép hoàn hảo của $H - v$ là một cặp ghép của $H'$ bỏ sót $v$ và một trong hai đỉnh $p'$ và $p''$.

   Vậy $\nu(H') = k$, và một cặp ghép lớn nhất để lại đúng hai đỉnh tự do trong $\lvert U \rvert + 1$ đỉnh của $H'$. Theo @thm:gmat-tutte-berge, có một tập $S$ các đỉnh của $H'$ với $\operatorname{odd}(H' - S) = \lvert S \rvert + 2$. Nếu $S$ chứa một đỉnh $v$, hãy lấy một cặp ghép có $k$ cạnh bỏ sót $v$. Mỗi thành phần lẻ của $H' - S$ có một đỉnh tự do hoặc được ghép với một đỉnh của $S$. Nhiều nhất $\lvert S \rvert - 1$ thành phần có một bạn cặp như thế, nên có ít nhất ba đỉnh tự do. Nhưng chỉ có hai đỉnh tự do. Vậy $S$ rỗng, và $H'$ có hai thành phần lẻ. Điều này mâu thuẫn với việc $H'$ liên thông.

   Do đó, tại mỗi đỉnh, mọi cạnh của $H$ có cùng giá trị. Vì $H$ liên thông, mọi cạnh của nó có cùng giá trị $a_1$. Cùng với phần 4, phương trình $ax = \beta$ là một bội của $x(E[U]) = k$. Vậy mặt này là một mặt tối đa, và theo các tổng trong các phần 1, 2, 3 và hệ của @thm:mpol-matching-polytope, không có mặt tối đa nào khác.
:::

::: solution exr:mpol-forty-points
Với `Points(40, seed)` và `Cheapest` của gói `matchpoly`, chúng tôi tìm được:

| hạt giống | giá trị đầu tiên | giá trị cuối cùng | số vòng | số bất đẳng thức mỗi vòng | số cạnh có $\frac12$ trong vòng 1 |
| ---: | ---: | ---: | ---: | --- | ---: |
| 10 | 2101.5 | 2238 | 3 | 4, 2, 0 | 12 |
| 11 | 1839.5 | 2046 | 5 | 4, 2, 2, 2, 0 | 12 |
| 12 | 2216.5 | 2254 | 2 | 4, 0 | 12 |
| 13 | 1973.5 | 2029 | 3 | 4, 1, 0 | 12 |
| 14 | 1950 | 1973 | 2 | 2, 0 | 6 |
| 15 | 2010.5 | 2091 | 4 | 2, 2, 2, 0 | 6 |
| 19 | 2203 | 2203 | 1 | 0 | 0 |
| 20 | 1828.5 | 1945 | 3 | 4, 3, 0 | 12 |

Giá trị đầu tiên thấp hơn giá trị cuối cùng tới khoảng 10 phần trăm. Trong vòng thứ nhất, các cạnh có $\frac12$ tạo thành một số chẵn chu trình lẻ, theo @exr:mpol-half-integral. Ở đây có 6 hoặc 12 cạnh trong các tam giác, tức là hai hoặc bốn tam giác. Mỗi tam giác có một tập đỉnh lẻ với lát cắt 0, và phép tìm kiếm tìm thấy các tập này trước tiên. Số vòng phụ thuộc vào các điểm, và ở đây chúng tôi không chặn nó.
:::

::: solution exr:mpol-lean-birkhoff
Mathlib viết ma trận này thành $\sum_\sigma w_\sigma P_\sigma$ với các trọng số $w_\sigma \ge 0$ có tổng 1. Vậy chi phí của nó là trung bình của các chi phí của các hoán vị. Nếu mọi chi phí này đều lớn hơn trung bình thì trung bình sẽ lớn hơn chính nó.

```lean
import Mathlib

open Finset

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- The corners of the polytope of the doubly stochastic matrices. -/
example : Set.extremePoints ℝ (doublyStochastic ℝ n : Set (Matrix n n ℝ))
    = {σ.permMatrix ℝ | σ : Equiv.Perm n} :=
  extremePoints_doublyStochastic

/-- The cost of a permutation matrix is the cost of the permutation. -/
theorem cost_permMatrix (c : Matrix n n ℝ) (σ : Equiv.Perm n) :
    ∑ i, ∑ j, c i j * σ.permMatrix ℝ i j = ∑ i, c i (σ i) := by
  refine sum_congr rfl fun i _ => ?_
  simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Equiv.toPEquiv_apply]

/-- Some plan with one job for each person costs at most as much as the table `M`. -/
theorem exists_perm_cost_le (c M : Matrix n n ℝ) (hM : M ∈ doublyStochastic ℝ n) :
    ∃ σ : Equiv.Perm n, ∑ i, c i (σ i) ≤ ∑ i, ∑ j, c i j * M i j := by
  obtain ⟨w, hw, hw1, rfl⟩ := exists_eq_sum_perm_of_mem_doublyStochastic hM
  have key : ∑ i, ∑ j, c i j * (∑ σ, w σ • σ.permMatrix ℝ) i j
      = ∑ σ, w σ * ∑ i, c i (σ i) := by
    simp_rw [← cost_permMatrix, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, mul_sum]
    rw [sum_congr rfl fun i _ => sum_comm, sum_comm]
    exact sum_congr rfl fun σ _ => sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
  rw [key]
  by_contra! h
  set K := ∑ σ, w σ * ∑ i, c i (σ i)
  have h1 : ∑ σ, w σ * K < ∑ σ, w σ * ∑ i, c i (σ i) := by
    obtain ⟨σ, hσ⟩ : ∃ σ, 0 < w σ := by
      by_contra! h0
      have : ∑ σ, w σ ≤ 0 := sum_nonpos fun σ _ => h0 σ
      linarith
    exact sum_lt_sum (fun σ _ => mul_le_mul_of_nonneg_left (h σ).le (hw σ))
      ⟨σ, mem_univ σ, mul_lt_mul_of_pos_left (h σ) hσ⟩
  rw [← sum_mul, hw1, one_mul] at h1
  exact lt_irrefl _ h1
```

Chương trình này biên dịch được với Mathlib của cuốn sách này. Nó chỉ dùng ba tiên đề thông thường.
:::
