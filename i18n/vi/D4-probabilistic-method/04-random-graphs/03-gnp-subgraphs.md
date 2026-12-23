---
title: Ngưỡng của các đồ thị con
source: content/D4-probabilistic-method/04-random-graphs/03-gnp-subgraphs.md
source_hash: "8b83c767"
translator: agent
reviewed_by: ""
---

Số tam giác trung bình trong $G(n, p)$ xấp xỉ $n^3 p^3 / 6$, và Chương 3 đã tìm ngưỡng $n^{-2/3}$ của $K_4$ bằng phương sai. Với một đồ thị tổng quát $H$, trung bình có thể gây hiểu lầm, và đại lượng đúng là mật độ của phần dày nhất của $H$.

## Mật độ và đồ thị cân bằng

Một đồ thị $H$ có $v_H$ đỉnh và $e_H$ cạnh.

::: definition def:gnp-max-density (Mật độ cực đại)
Cho $H$ là một đồ thị với $v_H \ge 1$. *Mật độ* của nó là $d(H) = e_H / v_H$, và *mật độ cực đại* của nó là
$$ m(H) = \max \Big\{ \frac{e_{H'}}{v_{H'}} : H' \subseteq H, \ v_{H'} \ge 1 \Big\} . $$ {#eq:gnp-max-density}
:::

::: lean def:gnp-max-density
:::

Vậy $m(H) \ge d(H)$, và $m(H)$ là giá trị lớn nhất của $e_H(S)/\lvert S \rvert$ trên các tập đỉnh khác rỗng $S$, trong đó $e_H(S)$ là số cạnh nằm trong $S$.

::: definition def:gnp-balanced (Đồ thị cân bằng và đồ thị cân bằng ngặt)
Cho $H$ là một đồ thị có ít nhất một cạnh.

1. $H$ là một **đồ thị cân bằng** nếu $m(H) = d(H)$, tức là không có đồ thị con nào dày hơn $H$.
2. $H$ là một **đồ thị cân bằng ngặt** nếu $d(H') < d(H)$ với mọi đồ thị con $H' \ne H$ có $v_{H'} \ge 1$.
:::

::: lean def:gnp-balanced
:::

::: example ex:gnp-balanced-families (Cây, chu trình và đồ thị đầy đủ)
Cả ba họ sau đều cân bằng ngặt.

1. Một cây $T$ có $k \ge 2$ đỉnh có $d(T) = (k - 1)/k$. Một đồ thị con thực sự có $j < k$ đỉnh có nhiều nhất $j - 1$ cạnh, và $(j - 1)/j < (k - 1)/k$; với $j = k$, nó có ít cạnh hơn.
2. Một chu trình $C_k$ có $d(C_k) = 1$. Một đồ thị con thực sự có $j$ đỉnh là một rừng, có mật độ nhiều nhất là $(j - 1)/j < 1$.
3. $K_k$ với $k \ge 2$ có $d(K_k) = (k - 1)/2$. Một đồ thị con có $j < k$ đỉnh có mật độ nhiều nhất là $(j - 1)/2 < (k - 1)/2$; với $j = k$, một đồ thị con thực sự có ít cạnh hơn.
:::

## Ngưỡng của một đồ thị con

Một bản sao của $H$ là một đồ thị con đẳng cấu với $H$. Nếu $H$ có $a_H$ tự đẳng cấu thì mỗi bản sao trong $K_n$ đến từ $a_H$ đơn ánh $V(H) \to [n]$, nên $K_n$ chứa
$$ N_H = \frac{n^{\underline{v_H}}}{a_H} $$
bản sao, với $n^{\underline{v}} = n (n - 1) \cdots (n - v + 1)$. Với $n \ge 2 v_H$, mỗi thừa số ít nhất là $n/2$, và $a_H \le v_H!$, nên
$$ \frac{n^{v_H}}{2^{v_H} \, v_H!} \le N_H \le n^{v_H} . $$ {#eq:gnp-copies-count}
Gọi $X_H$ là số bản sao của $H$ trong $G(n, p)$. Khi đó $\mathbb{E} X_H = N_H \, p^{e_H}$.

::: theorem thm:gnp-subgraph-threshold (Ngưỡng của một đồ thị con) {lean="none: first and second moments of subgraph counts in `G(n, p)`; the proof is long"}
Cho $H$ là một đồ thị có ít nhất một cạnh, và đặt $m = m(H)$. Khi đó $n^{-1/m}$ là một hàm ngưỡng cho tính chất $G(n, p)$ chứa một bản sao của $H$:

1. nếu $p \, n^{1/m} \to 0$ thì $\mathbb{P}(X_H > 0) \to 0$;
2. nếu $p \, n^{1/m} \to \infty$ thì $\mathbb{P}(X_H > 0) \to 1$.
:::

::: proof
Ở đây $p \, n^{1/m} \to 0$ hoặc $\infty$ đúng khi $n p^m$ cũng vậy.

Phần 1, mômen bậc nhất. Cho $H' \subseteq H$ có $e_{H'} = m \, v_{H'}$. Một bản sao của $H$ chứa một bản sao của $H'$, nên theo @thm:markov-inequality và @eq:gnp-copies-count,
$$ \mathbb{P}(X_H > 0) \le \mathbb{P}(X_{H'} > 0) \le \mathbb{E} X_{H'} \le n^{v_{H'}} p^{e_{H'}} = (n p^m)^{v_{H'}} \to 0 . $$

Phần 2, mômen bậc hai. Viết $X_H = \sum_A I_A$, với tổng lấy trên các bản sao $A$ của $H$ trong $K_n$. Nếu $A$ và $B$ không có cạnh chung thì $I_A$ và $I_B$ độc lập. Trong trường hợp ngược lại, hiệp phương sai của chúng nhiều nhất là $\mathbb{E}[I_A I_B]$. Gọi $K$ là đồ thị các cạnh chung, ta có
$$ \operatorname{Var} X_H \le \sum_{A, B \text{ có cạnh chung}} \mathbb{E}[I_A I_B] = \sum_{A, B \text{ có cạnh chung}} p^{2 e_H - e_K} . $$
Gọi $s \ge 2$ là số đỉnh chung. $K$ là một đồ thị con của $H$ trên nhiều nhất $s$ đỉnh, nên $e_K \le m s$ và $p^{-e_K} \le p^{-ms}$.

Với $v = v_H$, có $N_H$ cách chọn $A$, rồi nhiều nhất $\binom{v}{s} n^{v - s}$ tập đỉnh cho $B$, mỗi tập có nhiều nhất $v!$ bản sao. Theo @thm:chebyshev-inequality,
$$ \mathbb{P}(X_H = 0) \le \frac{\operatorname{Var} X_H}{(\mathbb{E} X_H)^2} \le \sum_{s = 2}^{v} \frac{N_H \binom{v}{s} n^{v - s} v! \, p^{2 e_H - ms}}{N_H^2 \, p^{2 e_H}} = \sum_{s = 2}^{v} \binom{v}{s} \frac{v! \, n^{v - s}}{N_H \, p^{ms}} . $$
Với $n \ge 2v$, @eq:gnp-copies-count cho $N_H \ge n^v / (2^v v!)$, và tổng không vượt quá
$$ \sum_{s = 2}^{v} \binom{v}{s} \, 2^v (v!)^2 \, (n p^m)^{-s} \to 0 , $$
vì $v$ cố định và $n p^m \to \infty$.
:::

Với một đồ thị cân bằng, ngưỡng $n^{-v_H / e_H}$ là nơi $\mathbb{E} X_H$ chuyển từ 0 lên vô cùng. Vậy một chu trình xuất hiện tại $1/n$, một cây có $k$ đỉnh xuất hiện tại $n^{-k/(k - 1)}$, và $K_k$ xuất hiện tại $n^{-2/(k - 1)}$.

::: example ex:gnp-unbalanced (Một đồ thị không cân bằng)
Cho $H$ là đồ thị của @fig:gnp-density. Khi đó $d(H) = 4/3$ và $m(H) = 3/2$, nên ngưỡng là $n^{-2/3}$, tức ngưỡng của $K_4$ nằm trong nó. Tại $p = n^{-0.7}$, số bản sao trung bình của $H$ có bậc $n^6 p^8 = n^{0.4} \to \infty$. Nhưng số bản sao trung bình của $K_4$ có bậc $n^4 p^6 = n^{-0.2} \to 0$, nên whp không có bản sao nào của $H$. Một $K_4$ hiếm hoi mang theo khoảng $(np)^2 = n^{0.6}$ đường đi treo.
:::

::: figure fig:gnp-density {fig=d4-gnp-density width=1}
(a) $H$ là $K_4$ cùng với một đường đi gồm hai cạnh. (b) Các điểm $(\lvert S \rvert, e_H(S))$ ứng với các tập đỉnh $S$, cùng các đường thẳng có hệ số góc $d(H) = 4/3$ và $m(H) = 3/2$; không có điểm nào nằm phía trên đường thẳng thứ hai.
:::

::: pitfall pit:gnp-mean-count (Trung bình lớn không bảo đảm có bản sao)
$\mathbb{E} X \to \infty$ không kéo theo $\mathbb{P}(X > 0) \to 1$: một biến cố nhỏ có thể mang một số đếm khổng lồ. Trước khi dùng trung bình để xác định một ngưỡng, bạn hãy kiểm tra rằng không có đồ thị con nào dày hơn toàn bộ đồ thị.
:::

## Tại ngưỡng

::: remark rem:gnp-poisson-copies (Giới hạn Poisson tại ngưỡng)
Cho $H$ cân bằng ngặt, với $v = v_H$ và $e = e_H$, và cho $p = c \, n^{-v/e}$ với một hằng số $c > 0$. Khi đó $\mathbb{E} X_H \to \lambda = c^e / a_H$, và $X_H$ hội tụ theo phân phối tới phân phối Poisson với trung bình $\lambda$. Chứng minh dùng @prop:gnp-factorial-moments, như @prop:gnp-cycles-poisson đã làm với các chu trình; ta không trình bày nó ở đây. Nếu $H$ không cân bằng ngặt thì giới hạn không nhất thiết là phân phối Poisson.
:::

Với một $H$ cân bằng ngặt, các bản sao chồng lên nhau rất hiếm, nên các bản sao hành xử như những biến cố hiếm độc lập.

::: check chk:gnp-subgraphs
1. Tìm $m(H)$ và ngưỡng của đường đi $P_4$ có 4 đỉnh và 3 cạnh.
2. $K_{2,3}$ có cân bằng ngặt không? Tìm ngưỡng xuất hiện của nó.
3. Tại $p = n^{-1/2}$, $G(n, p)$ có chứa một $K_4$ whp không? Nó có chứa một $K_5$ không?
:::
