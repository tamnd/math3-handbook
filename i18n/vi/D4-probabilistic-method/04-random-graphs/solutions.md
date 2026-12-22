---
title: Lời giải
source: content/D4-probabilistic-method/04-random-graphs/solutions.md
source_hash: "b7c54395"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gnp-opening
1. Có $N = 6$ cặp, nên $G(4, 1/2)$ không có cạnh nào với xác suất $2^{-6} = 1/64$. Đồ thị $G(4, 3)$ có phân phối đều trên $\binom{6}{3} = 20$ đồ thị có 3 cạnh, và 4 trong số đó là tam giác, nên xác suất là $1/5$.
2. Không, nó là tính chất giảm. Phần 1 không cần tính đơn điệu, nên nó áp dụng được. Phần 2 dành cho các tính chất tăng. Chứng minh của nó, với vai trò của hai phía đổi cho nhau, cho cùng phát biểu đối với các tính chất giảm với $p = (m + \omega \sqrt{m})/N$.
3. Các bước nhảy có phân phối hình học: hai cặp bị bỏ qua và cặp thứ ba được chọn với xác suất $(1/2)^2 \cdot (1/2) = 1/8$.
:::

::: answer chk:gnp-monotone
1. “Có một đỉnh bậc 0” là tính chất giảm: bỏ cạnh đi thì một đỉnh cô lập vẫn cô lập. “Có một đỉnh bậc đúng 1” không tăng cũng không giảm. Đồ thị rỗng không có tính chất này, một cạnh cho ra nó, và $K_n$ không có nó với $n \ge 3$.
2. Biến cố là mỗi cặp trong 3 cặp có $1/2 < U_e \le 3/4$, nên xác suất của nó là $(1/4)^3 = 1/64$.
3. Ở đây $\omega = 5$ và $k = 5$, nên $\mathbb{P}_{0.05}(Q) \ge 1 - 2^{-5} = 31/32 \approx 0.969$.
:::

::: answer chk:gnp-subgraphs
1. Các đồ thị con của $P_4$ có nhiều cạnh nhất so với số đỉnh của chúng là các đường đi, với các tỉ số $1/2$, $2/3$ và $3/4$. Vậy $m(P_4) = 3/4$ và ngưỡng là $n^{-4/3}$.
2. Đồ thị $K_{2,3}$ có $d = 6/5$. Một đồ thị con trên 4 đỉnh có nhiều nhất 4 cạnh, là chu trình độ dài 4, với tỉ số 1, và ít đỉnh hơn thì cho tỉ số nhỏ hơn. Một đồ thị con thực sự trên cả 5 đỉnh có ít cạnh hơn. Vậy $K_{2,3}$ cân bằng ngặt, và ngưỡng của nó là $n^{-5/6}$.
3. Ta có $m(K_4) = 3/2$, nên ngưỡng là $n^{-2/3}$, và $n^{-1/2}$ nằm rất xa phía trên ngưỡng này: có, whp. Còn $m(K_5) = 2$, nên $p = n^{-1/2}$ nằm đúng tại ngưỡng. Theo @rem:gnp-poisson-copies với $c = 1$ và $a_{K_5} = 120$, xác suất có một $K_5$ dần tới $1 - e^{-1/120} \approx 0.0083$. Vậy câu trả lời là không.
:::

::: answer chk:gnp-connectivity
1. Ở đây $c = 2$, và giới hạn là $e^{-e^{-2}} \approx 0.873$.
2. Theo @eq:gnp-isolated-moment với $r = 2$, $\mathbb{E}[X^{\underline{2}}] = n(n - 1)(1 - p)^{2n - 3}$. Tại $p = \ln n / n$, đại lượng này bằng $n^2 e^{-2 \ln n + o(1)}$, và dần tới 1.
3. Với $q = 1 - p$: $C_2 = 1 - q = p$, và $C_3 = 1 - q^2 - 2 C_2 q^2 = 1 - q^2 (1 + 2p) = 3p^2 - 2p^3$.
:::

::: answer chk:gnp-sparse
1. Ta có $\alpha(1/2) = 0.193$ và $\alpha(0.9) = 0.00536$. Với $\ln 10^6 = 13.8$, định lý cho phép các thành phần có tới khoảng $71.5 K'$ và $2577 K'$ đỉnh, với mọi hằng số $K' > 1$.
2. Với $k = 2$, @eq:gnp-tree-components cho $n c e^{-2c}/2$. Các cạnh cô lập có trung bình $\binom{n}{2} \frac{c}{n} (1 - c/n)^{2n - 4} \sim \frac{n}{2} c \, e^{-2c}$, trùng với giá trị trên.
3. Theo @prop:gnp-cycles-poisson, số chu trình độ dài 4 có phân phối giới hạn là phân phối Poisson với trung bình $2^4/8 = 2$, nên giới hạn là $e^{-2} \approx 0.135$.
:::

::: answer chk:gnp-giant
1. Ta có $\beta_1 = 1 - e^{-2} = 0.8647$, $\beta_2 = 1 - e^{-1.7293} = 0.8226$, $\beta_3 = 1 - e^{-1.6452} = 0.8070$. Các giá trị lặp giảm dần tới $\beta(2) = 0.7968$.
2. Với $c \le 1$, $1 - e^{-c\beta} < c\beta \le \beta$ với $\beta > 0$, nên 0 là nghiệm duy nhất. Với $c = 1/2$, nghiệm duy nhất trong $[0, 1]$ là $\beta = 0$.
3. Ta có $\beta(3) = 0.9405$, nên khoảng $(1 - 0.9405) \cdot 10^6 \approx 59\,500$ đỉnh nằm ngoài thành phần khổng lồ. Khoảng $10^6 e^{-3} \approx 49\,800$ đỉnh trong số đó là cô lập, theo giới hạn Poisson của các bậc.
:::

::: answer chk:gnp-beyond
1. Biến cố $A_z$ chỉ phụ thuộc vào các cặp $\{z, x\}$ với $x \in U \cup W$. Với các $z$ khác nhau, các tập cặp này rời nhau, và các biến chỉ thị cạnh độc lập.
2. Chứng minh cho $z = 2^3 + 2^1 = 10$. Nhân chứng nhỏ nhất cũng là 10: các số từ 3 tới 9 đều có chữ số 1 ở vị trí 1 hoặc 4, hoặc có chữ số 0 ở vị trí 2.
3. Giới hạn là 0. Với mỗi hằng số $c'$, $(\ln n + c)/n$ nằm dưới $(\ln n + \ln \ln n + c')/n$ khi $n$ đủ lớn. Theo @prop:gnp-monotone-coupling và @prop:gnp-hamilton, giới hạn trên không vượt quá $e^{-e^{-c'}}$, và giá trị này dần tới 0 khi $c' \to -\infty$.
:::

## Bài tập

::: solution exr:gnp-isolated-mean
Trung bình là $n (1 - p)^{n - 1}$. Lôgarit của nó là $\ln n + (n - 1) \ln(1 - p) = \ln n - (n - 1)p + O(np^2) = O((\ln n)^2 / n)$, dần tới 0. Vậy trung bình dần tới 1. Nó bằng $0.940$ với $n = 100$ và $0.983$ với $n = 1000$.
:::

::: solution exr:gnp-pendant-triangle
Đồ thị $H$ có 4 đỉnh và 4 cạnh, nên $d(H) = 1$. Tam giác có tỉ số 1, và mọi đồ thị con khác có tỉ số nhỏ hơn, nên $m(H) = 1$. Vậy $H$ cân bằng, nhưng không cân bằng ngặt, vì tam giác có cùng mật độ. Ngưỡng là $n^{-1/m(H)} = 1/n$.
:::

::: solution exr:gnp-beta-two
Phép lặp bắt đầu từ 1 cho $0.8647, 0.8226, 0.8070, 0.8009, \dots$, và ổn định tại $\beta(2) = 0.797$. Vậy khoảng $0.797 \cdot 10^5 \approx 79\,700$ đỉnh nằm trong thành phần khổng lồ.
:::

::: solution exr:gnp-union-coupling
Nếu $p = 1$ thì $p' = 1$ và cả hai đồ thị đều đầy đủ. Nếu không, $r = 1 - (1 - p')/(1 - p)$ nằm trong $[0, 1]$. Một cặp không là cạnh của hợp khi và chỉ khi nó không là cạnh của đồ thị nào trong hai đồ thị, điều này có xác suất $(1 - p)(1 - r) = 1 - p'$. Các cặp khác nhau độc lập, nên hợp có phân phối của $G(n, p')$. Hợp chứa $G(n, p)$, nên một tính chất tăng $Q$ đúng với $G(n, p)$ thì đúng với hợp, và $\mathbb{P}_p(Q) \le \mathbb{P}_{p'}(Q)$.
:::

::: solution exr:gnp-bt-decreasing
Nếu $G \in Q^c$ và $G \subseteq G'$ thì $G' \notin Q$, vì nếu không thì $G \in Q$ do $Q$ giảm. Vậy $Q^c$ tăng, và nó không tầm thường vì $Q$ không tầm thường. Cho $p^*$ là một ngưỡng của $Q^c$ theo @thm:gnp-bollobas-thomason. Vì $\mathbb{P}_p(Q) = 1 - \mathbb{P}_p(Q^c)$, ta có $\mathbb{P}_p(Q) \to 1$ khi $p / p^* \to 0$, và $\mathbb{P}_p(Q) \to 0$ khi $p / p^* \to \infty$.
:::

::: solution exr:gnp-edges-poisson
Số cạnh $X$ có phân phối nhị thức với $N$ phép thử, nên $\mathbb{E}[X^{\underline{r}}] = N^{\underline{r}} p^r$. Ở đây $Np = a(1 - 1/n) \to a$, và $N^{\underline{r}} / N^r \to 1$, nên $\mathbb{E}[X^{\underline{r}}] \to a^r$ với mỗi $r$. Khi đó @prop:gnp-factorial-moments cho giới hạn Poisson với trung bình $a$.
:::

::: solution exr:gnp-degree-one
Một đỉnh có bậc 1 với xác suất $(n - 1) p (1 - p)^{n - 2}$. Ở đây $(n - 1)p = (1 + o(1)) \ln n$ và $(1 - p)^{n - 2} = e^{-np + o(1)} = (1 + o(1)) \, e^{-c} / (n \ln n)$. Vậy trung bình là $(1 + o(1)) \, n \ln n \, e^{-c} / (n \ln n) \to e^{-c}$. Trung bình của số đỉnh cô lập là $n (1 - p)^{n - 1} = (1 + o(1)) \, e^{-c} / \ln n \to 0$.
:::

::: solution exr:gnp-gilbert-small
Hệ thức truy hồi với $n = 4$ có các số hạng $k = 1, 2, 3$:
$$ C_4 = 1 - q^3 - 3 C_2 q^4 - 3 C_3 q^3 = 1 - q^3 - 3p q^4 - 3(3p^2 - 2p^3) q^3 . $$
Tại $p = 1/2$, giá trị này là $1 - 1/8 - 3/32 - 3/16 = 19/32$. Trong 64 đồ thị trên 4 đỉnh được gán nhãn, có 16 cây. Cả 15 đồ thị có 4 cạnh đều liên thông, vì 3 đỉnh chứa nhiều nhất 3 cạnh và hai cặp đỉnh chứa nhiều nhất 2 cạnh. Cùng với 6 đồ thị có 5 cạnh và $K_4$, có $16 + 15 + 6 + 1 = 38$ đồ thị liên thông, và $38/64 = 19/32$.
:::

::: solution exr:gnp-cycles-mean
Có $n^{\underline{k}} / (2k)$ chu trình độ dài $k$ có thể có, mỗi chu trình xuất hiện với xác suất $p^k$. Vậy trung bình của số chu trình độ dài $k$ không vượt quá $c^k / (2k)$, và trung bình của số mọi chu trình không vượt quá $\sum_{k \ge 3} c^k / (2k) \le \sum_{k \ge 1} c^k / (2k) = \frac{1}{2} \ln \frac{1}{1 - c}$. Với $c = 1/2$, cận này là $0.347$. Nó không tăng theo $n$, vì xác suất $c^k / n^k$ của một chu trình bù trừ với $n^k$ cách chọn các đỉnh của nó, và chuỗi theo $k$ hội tụ với $c < 1$.
:::

::: solution exr:gnp-components-count
Đoạn văn sau chứng minh của @thm:gnp-connectivity nói rằng whp không có thành phần nào có số đỉnh nằm giữa 2 và $n/2$. Trên biến cố này, mỗi thành phần là một đỉnh cô lập hoặc có nhiều hơn $n/2$ đỉnh, và có nhiều nhất một thành phần lớn. Whp có ít hơn $n$ đỉnh cô lập, nên thành phần lớn tồn tại và $K = X + 1$, với $X$ là số đỉnh cô lập. Theo @thm:gnp-isolated-poisson, $K - 1$ hội tụ theo phân phối tới phân phối Poisson với trung bình $e^{-c}$.
:::

::: solution exr:gnp-star-threshold
Tính chất $X \ge 1$ là tăng. Một đỉnh có bậc ít nhất 3 với xác suất không vượt quá $\binom{n - 1}{3} p^3 \le (np)^3/6$, nên $\mathbb{E} X \le (n^{4/3} p)^3 / 6 \to 0$ khi $n^{4/3} p \to 0$, và bất đẳng thức Markov cho $\mathbb{P}(X \ge 1) \to 0$.

Bây giờ cho $n^{4/3} p \to \infty$. Theo tính đơn điệu, ta có thể giảm $p$ sao cho cũng có $np \to 0$. Khi đó một đỉnh có bậc ít nhất 3 với xác suất $(1 + o(1))(np)^3/6$, nên $\mu = \mathbb{E} X \sim n (np)^3 / 6 \to \infty$. Viết $X = \sum_v I_v$. Với $u \ne v$, các biến chỉ thị $I_u$ và $I_v$ độc lập khi biết cặp $\{u, v\}$. Cho $a_1$ và $a_0$ lần lượt là xác suất để một số đếm nhị thức với $n - 2$ phép thử ít nhất là 2 và ít nhất là 3. Khi đó
$$ \operatorname{Cov}(I_u, I_v) = p(1 - p)(a_1 - a_0)^2 \le p \, a_1^2 \le p (np)^4 . $$
Vậy $\operatorname{Var} X \le \mu + n^2 p (np)^4$, và $\operatorname{Var} X / \mu^2 \le 1/\mu + 36 / (n^2 p) \to 0$, vì $n^2 p \ge n^{4/3} p$. Bất đẳng thức Chebyshev cho $\mathbb{P}(X = 0) \to 0$. Ngưỡng $n^{-4/3}$ là $n^{-1/m}$ với $m(K_{1,3}) = 3/4$, đúng như @thm:gnp-subgraph-threshold dự đoán.
:::

::: solution exr:gnp-unicyclic
Một đồ thị liên thông trên $k$ đỉnh với $k$ cạnh là một cây khung cộng thêm một cặp nữa, nên có nhiều nhất $k^{k - 2} \binom{k}{2} \le k^k / 2$ đồ thị như vậy. Một tập $k$ đỉnh là một thành phần như vậy chỉ khi một trong các đồ thị này xuất hiện và $k(n - k)$ cặp đi ra ngoài đều vắng mặt. Với $\binom{n}{k} \le n^k / k!$ và $k! \ge (k/e)^k$, trung bình của số thành phần như vậy không vượt quá
$$ \frac{n^k e^k}{k^k} \cdot \frac{k^k}{2} \cdot \frac{c^k}{n^k} \, e^{-ck} e^{ck^2/n} = \frac{1}{2} \big( c e^{1 - c} \big)^k e^{ck^2/n} . $$
Với $k \le \ln^2 n$, thừa số cuối không vượt quá 2 khi $n$ lớn. Vậy trung bình của số đỉnh trong các thành phần này không vượt quá $\sum_{k \ge 3} k (c e^{1 - c})^k$, là hữu hạn vì $c e^{1 - c} < 1$ với $c \ne 1$.
:::

::: solution exr:gnp-rado-universal
1. Cho $F$ có các đỉnh $x_1, \dots, x_k$. Gửi $x_1$ tới một đỉnh bất kỳ. Khi $x_1, \dots, x_j$ đã được gửi đi, cho $U$ là tập ảnh của các láng giềng của $x_{j + 1}$ trong số chúng, và $W$ là tập ảnh của các đỉnh còn lại. Một nhân chứng $z$ cho $(U, W)$ là một đỉnh mới và có đúng các quan hệ kề cần có, nên ta gửi $x_{j + 1}$ tới $z$. Ảnh cảm sinh một bản sao của $F$.
2. Cho $S$ hữu hạn, và cho $U$, $W$ là các tập hữu hạn rời nhau nằm ngoài $S$. Một nhân chứng trong $R$ cho $(U, W \cup S)$ nằm ngoài $S$ và là một nhân chứng trong $R - S$.
3. Một nhân chứng trong $R$ cho $(W, U)$ kề, trong đồ thị bù, với mọi đỉnh của $U$ và không kề với đỉnh nào của $W$. Vậy đồ thị bù là một đồ thị Rado, và theo @prop:gnp-rado nó đẳng cấu với $R$.
:::

::: solution exr:gnp-sprinkling
Theo @exr:gnp-union-coupling, hợp có phân phối của $G(n, c/n)$. Cố định đồ thị $G_1 = G(n, p_1)$ có tính chất đã giả sử, và cho $L \ge 2 n^{2/3}$ là số đỉnh trong các thành phần lớn của nó; nếu $L < 2n^{2/3}$ thì có nhiều nhất một thành phần lớn. Có nhiều nhất $L / n^{2/3}$ thành phần lớn, nên có nhiều nhất $2^{L / n^{2/3}}$ cách chia chúng thành hai nhóm khác rỗng $A$ và $B$. Mỗi nhóm có ít nhất $n^{2/3}$ đỉnh, nên $\lvert A \rvert \lvert B \rvert \ge n^{2/3} (L - n^{2/3}) \ge n^{2/3} L / 2$. Các cặp giữa hai nhóm không là cạnh của $G_1$, và $G(n, p_2)$ độc lập với $G_1$. Vậy xác suất để không cặp nào giữa $A$ và $B$ là cạnh của $G(n, p_2)$ không vượt quá $\exp(-p_2 n^{2/3} L / 2) = \exp(-L n^{-1/3} / (2 \ln n))$. Theo cận hợp trên các cách chia, các thành phần lớn vẫn tách rời với xác suất không vượt quá
$$ \exp\Big( \frac{L}{n^{2/3}} \Big( \ln 2 - \frac{n^{1/3}}{2 \ln n} \Big) \Big) \le \exp\Big( 2 \ln 2 - \frac{n^{1/3}}{\ln n} \Big) \to 0 . $$
Nếu không có cách chia nào vẫn tách rời, các cạnh của $G(n, p_2)$ nối mọi thành phần lớn thành một.
:::

::: hint exr:gnp-evolution
Erdős và Rényi chứng minh rằng với $m \sim cn$ và $c > 1/2$, thành phần lớn nhất của $G(n, m)$ có khoảng $G(c) \, n$ đỉnh, với $1 - G(c) = \frac{1}{2c} \sum_{k \ge 1} \frac{k^{k - 1}}{k!} (2c e^{-2c})^k$. Trong $G(n, p)$, điều này ứng với $p \approx 2c/n$, và @prop:gnp-models chuyển phát biểu sang. Tổng là tỉ lệ các đỉnh nằm trong các thành phần cây, lấy từ @eq:gnp-tree-components với $2c$ thay cho $c$. Với $t = 2c(1 - \beta)$, ta kiểm tra được $t e^{-t} = 2c \, e^{-2c}$, và điều này cho $G(c) = \beta(2c)$. Phương pháp của họ đếm các cây và các thành phần có một chu trình, như ở @sec:gnp-sparse, và chứng minh rằng các đỉnh còn lại tạo thành một thành phần. Quá trình khám phá tìm ra thành phần khổng lồ một cách trực tiếp, và cho tính duy nhất bằng hai lần chạy.
:::

::: hint exr:gnp-bt-paper
Bài báo làm việc với một tập hữu hạn $X$ gồm $M$ phần tử và một họ tăng không tầm thường $\mathcal{A}$ các tập con của $X$. Tập con ngẫu nhiên $X_p$ lấy mỗi phần tử với xác suất $p$, một cách độc lập, và xác suất $\mathbb{P}(X_p \in \mathcal{A})$ có một ngưỡng. Chứng minh là lập luận lấy hợp của các bản sao độc lập, như trong @lem:gnp-union. Với đồ thị, $X$ là tập $N$ cặp của $[n]$, $X_p$ là tập cạnh của $G(n, p)$, và $\mathcal{A}$ là tập các tập cạnh của các đồ thị thuộc $Q$. Không cần tính đóng dưới phép đẳng cấu.
:::

::: solution exr:gnp-connected-compute
Với bộ sinh `rand.NewPCG(2026, 2)` và `Scan(1000, ps, 1000, Connected, rng)` cho lần lượt ba giá trị của $p$, chương trình cho các tỉ lệ sau.

| $c$ | ước lượng | $e^{-e^{-c}}$ |
| --- | --- | --- |
| $-1$ | 0.057 | 0.066 |
| $0$ | 0.372 | 0.368 |
| $1$ | 0.688 | 0.692 |

Sai số chuẩn của các ước lượng vào khoảng $0.008$, $0.015$ và $0.015$, nên các chênh lệch nằm trong mức nhiễu của 1000 mẫu. Phép thử `TestConnectedScan` in ra các giá trị này và kiểm tra rằng mỗi giá trị nằm trong khoảng cách 0.05 quanh giới hạn.
:::

::: solution exr:gnp-lean-apply
Ký hiệu `G(V, p)` là độ đo `binomialRandom V p` trên `SimpleGraph V`, được định nghĩa từ tập ngẫu nhiên các cặp `setBer(Sym2.diagSetᶜ, p)`. Bổ đề `binomialRandom_apply` viết xác suất của một tập `S` bằng tích của một phân phối Bernoulli cho mỗi cặp `e : Sym2 V`. Phân phối `Ber(¬ e.IsDiag, False, p)` cho giá trị `¬ e.IsDiag` với xác suất `p` và `False` trong trường hợp còn lại. Vậy một cặp chéo không bao giờ là cạnh, và mọi cặp khác là cạnh với xác suất `p`, một cách độc lập, như trong @def:gnp-model.

```lean
import Mathlib.Probability.Combinatorics.BinomialRandomGraph.Defs

open MeasureTheory ProbabilityTheory unitInterval SimpleGraph

variable {V : Type*} [Finite V] (p : I)

/-- The probability of a set of graphs, by `binomialRandom_apply`. -/
example [Countable V] (S : Set (SimpleGraph V)) :
    G(V, p) S = Measure.infinitePi (fun e : Sym2 V ↦ Ber(¬ e.IsDiag, False, p))
      ((fun G e ↦ e ∈ G.edgeSet) '' S) :=
  binomialRandom_apply p S
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
