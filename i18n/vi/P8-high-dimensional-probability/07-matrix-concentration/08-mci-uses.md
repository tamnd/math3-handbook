---
title: "Ba ứng dụng"
source: content/P8-high-dimensional-probability/07-matrix-concentration/08-mci-uses.md
source_hash: "8b403008"
translator: agent
reviewed_by: ""
---

Trong mỗi ứng dụng, ma trận mà ta quan sát được là một tổng các ma trận độc lập, và kỳ vọng của tổng này là ma trận mà ta muốn tìm.

*Một đồ thị ngẫu nhiên.* Xét một đồ thị ngẫu nhiên trên $n$ đỉnh, trong đó mỗi cạnh $\{i, j\}$ xuất hiện với xác suất $p_{ij}$, độc lập với các cạnh khác, và cho $A$ là [[adjacency-matrix|ma trận kề]]. Với $G(n, p)$, mọi $p_{ij}$ bằng $p$, và kỳ vọng của bậc là $d = (n - 1)p$.

::: proposition prop:mci-graph (Ma trận kề gần với kỳ vọng của nó) {lean="none: dựa trên bất đẳng thức Bernstein cho ma trận"}
Cho $d > 0$ là giá trị lớn nhất của kỳ vọng của các bậc, $d = \max_i \sum_j p_{ij}$, và cho $0 < \delta \le 1$. Khi đó
$$ \mathbb{P}\big( \lVert A - \mathbb{E} A \rVert \ge \delta d \big) \le 2n \, e^{-3 \delta^2 d/8} . $$ {#eq:mci-graph}
Vậy nếu $d \ge \frac{16}{3} \delta^{-2} \log n$ thì $\lVert A - \mathbb{E} A \rVert < \delta d$ với xác suất ít nhất là $1 - \frac2n$.
:::

::: proof
Với $i < j$, đặt $B_{ij} = e_i e_j^{\mathsf T} + e_j e_i^{\mathsf T}$, và gọi $a_{ij}$ là các phần tử của $A$. Các ma trận $X_{ij} = (a_{ij} - p_{ij}) B_{ij}$ độc lập và có kỳ vọng $0$, tổng của chúng là $A - \mathbb{E} A$, và $\lVert X_{ij} \rVert \le 1$. Vì $B_{ij}^2 = e_i e_i^{\mathsf T} + e_j e_j^{\mathsf T}$, ma trận $\sum_{i<j} \mathbb{E} X_{ij}^2$ là ma trận đường chéo với các phần tử $\sum_j p_{ij} (1 - p_{ij}) \le d$. Vậy $\sigma^2 \le d$. Nếu $\sigma = 0$ thì $A = \mathbb{E} A$ hầu chắc chắn. Nếu không, @thm:mci-bernstein với $t = \delta d$ cho số mũ $-\frac{\delta^2 d}{2(1 + \delta/3)} \le -\frac38 \delta^2 d$.
:::

Cần có một cận dưới nào đó cho $d$. Theo @prop:sgv-degrees, với $d$ cố định và với mỗi số nguyên $k \ge 0$, xác suất để $G(n, p)$ có một đỉnh $i$ bậc $k$ tiến tới $1$. Khi đó $\lVert A \rVert \ge \lvert A e_i \rvert = \sqrt k$, trong khi $\lVert \mathbb{E} A \rVert = d$. Vậy $\lVert A - \mathbb{E} A \rVert \ge \sqrt k - d$, và số này lớn hơn $\delta d$ khi $k$ đủ lớn. Trong mô phỏng của @fig:mci-graph, cận lớn gấp từ $2$ đến $2.4$ lần trung bình.

::: figure fig:mci-graph {fig=p8-mci-graph width=0.85}
Các chấm: trung bình của $\lVert A - \mathbb{E} A \rVert / d$ trên $20$ đồ thị ngẫu nhiên $G(400, p)$ cho mỗi chấm, theo kỳ vọng $d$ của bậc trên một trục có thang lôgarit. Đường nét liền là $2/\sqrt d$. Đường nét đứt là cận @eq:mci-expectation với $\sigma^2 = d$ và $M = 1$, chia cho $d$. Đường này bị cắt ở phía trên.
:::

*Một tích được lấy mẫu.* Cho $B$ là một ma trận $m \times K$ có các cột $b_k$ và $C$ là một ma trận $K \times n$ có các hàng $c_k^{\mathsf T}$, cả hai đều khác $0$. Khi đó $BC = \sum_k b_k c_k^{\mathsf T}$. Khi $K$ lớn, ta lấy một mẫu ngẫu nhiên trong $K$ số hạng này, trong đó các vectơ dài có xác suất lớn hơn,
$$ p_k = \frac12 \Big( \frac{\lvert b_k \rvert^2}{\lVert B \rVert_F^2} + \frac{\lvert c_k \rvert^2}{\lVert C \rVert_F^2} \Big) . $$ {#eq:mci-sampling}

::: proposition prop:mci-product (Tính một tích từ một mẫu) {lean="none: dựa trên bất đẳng thức Bernstein cho ma trận"}
Cho $J_1, \ldots, J_N$ độc lập sao cho $\mathbb{P}(J_i = k) = p_k$, và đặt $P = \frac1N \sum_{i \le N} b_{J_i} c_{J_i}^{\mathsf T} / p_{J_i}$. Gọi $r$ là số lớn hơn trong hai số $r(BB^{\mathsf T})$ và $r(CC^{\mathsf T})$, và đặt $L = \log(m + n)$. Khi đó $\mathbb{E} P = BC$ và
$$ \mathbb{E} \lVert P - BC \rVert \le \Big( \sqrt{\frac{4rL}{N}} + \frac{2rL}{3N} \Big) \lVert B \rVert \lVert C \rVert . $$ {#eq:mci-product}
:::

::: proof
Đặt $Z = b_J c_J^{\mathsf T}/p_J$. Kỳ vọng của $Z$ là $\sum_{p_k > 0} b_k c_k^{\mathsf T} = BC$. Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $p_k \ge \lvert b_k \rvert \lvert c_k \rvert / (\lVert B \rVert_F \lVert C \rVert_F)$, nên $\lVert Z \rVert \le \lVert B \rVert_F \lVert C \rVert_F \le r \lVert B \rVert \lVert C \rVert$. Tiếp theo, $p_k \ge \lvert c_k \rvert^2/(2 \lVert C \rVert_F^2)$ cho
$$ \mathbb{E} ZZ^{\mathsf T} = \sum_{p_k > 0} \frac{\lvert c_k \rvert^2}{p_k} b_k b_k^{\mathsf T} \preceq 2 \lVert C \rVert_F^2 \, BB^{\mathsf T} , $$
và ma trận này có chuẩn không vượt quá $2r \lVert B \rVert^2 \lVert C \rVert^2$. Ma trận $\mathbb{E} Z^{\mathsf T} Z$ có cùng cận này. Các ma trận $X_i = \frac1N (Z_i - BC)$ thỏa mãn $\lVert X_i \rVert \le \frac{2r}{N} \lVert B \rVert \lVert C \rVert$ và $\mathbb{E} X_i X_i^{\mathsf T} \preceq \frac{1}{N^2} \mathbb{E} ZZ^{\mathsf T}$. Vậy $\sigma^2 \le \frac{2r}{N} \lVert B \rVert^2 \lVert C \rVert^2$ trong @cor:mci-rectangular.
:::

Vậy với $0 < \eta \le 1$, nếu $N$ ít nhất bằng một hằng số tuyệt đối nhân với $r \log(m + n)/\eta^2$ thì kỳ vọng của sai số không vượt quá $\eta \lVert B \rVert \lVert C \rVert$. Số $K$ không xuất hiện.

::: example ex:mci-columns (Một mẫu gồm $1000$ cột)
Cho $B$ có $100$ hàng, $C = B^{\mathsf T}$, và cho hạng hữu hiệu của $BB^{\mathsf T}$ bằng $5$. Với $N = 1000$ và $L = \log 200$, cận bằng $0.3255 + 0.0177 = 0.3432$ lần $\lVert B \rVert^2$.
:::

@fig:mci-product vẽ sai số của các mẫu như vậy khi $N$ tăng.

::: figure fig:mci-product {fig=p8-mci-product width=0.85}
Sai số $\lVert P - BB^{\mathsf T} \rVert / \lVert B \rVert^2$ theo $N$, cả hai trục dùng thang lôgarit, với một ma trận $B$ cỡ $100 \times 2000$ có hạng hữu hiệu $5$. Các chấm: trung bình trên $20$ mẫu. Nét đứt: cận @eq:mci-product.
:::

Cận lớn gấp từ $3.8$ đến $4.4$ lần các trung bình này.

*Một bảng thiếu một số phần tử.* Cho $A$ là một ma trận $m \times n$ có hạng $r \ge 1$ với các phần tử $\lvert a_{ij} \rvert \le a$. Ở đây $r$ là hạng chứ không phải hạng hữu hiệu. Ta quan sát được mỗi phần tử với xác suất $q$, độc lập với các phần tử khác. Cho $Y$ là ma trận có phần tử $a_{ij}/q$ tại các vị trí quan sát được và $0$ tại các vị trí khác. Khi đó $\mathbb{E} Y = A$. Gọi $\hat A$ là tổng của $r$ số hạng đầu trong [[svd|phân tích giá trị kỳ dị]] của $Y$.

::: proposition prop:mci-completion (Tìm một ma trận hạng thấp từ một số phần tử) {lean="none: dựa trên bất đẳng thức Bernstein cho ma trận"}
Cho $0 < q \le 1$ và $n \ge m$, và đặt $L = \log(m + n)$. Khi đó
$$ \mathbb{E} \lVert \hat A - A \rVert_F \le 2 \sqrt{2r} \, a \Big( \sqrt{\frac{2nL}{q}} + \frac{L}{3q} \Big) . $$ {#eq:mci-completion}
:::

::: proof
Các ma trận $X_{ij} = (y_{ij} - a_{ij}) e_i e_j^{\mathsf T}$ độc lập, có kỳ vọng $0$ và có tổng $Y - A$. Chuẩn của chúng không vượt quá $a/q$. Kỳ vọng của $(y_{ij} - a_{ij})^2$ là $a_{ij}^2 (\frac1q - 1) \le a^2/q$. Vậy kỳ vọng của $\sum X_{ij} X_{ij}^{\mathsf T}$ và kỳ vọng của $\sum X_{ij}^{\mathsf T} X_{ij}$ là các ma trận đường chéo với các phần tử không vượt quá $na^2/q$. Theo @cor:mci-rectangular, $\mathbb{E} \lVert Y - A \rVert$ không vượt quá số $a(\cdots)$ trong @eq:mci-completion. Theo @thm:eckart-young, trong các ma trận có hạng không quá $r$, $\hat A$ là một ma trận gần $Y$ nhất, nên $\lVert \hat A - A \rVert \le \lVert \hat A - Y \rVert + \lVert Y - A \rVert \le 2 \lVert Y - A \rVert$. Ma trận $Y$ chỉ nhận hữu hạn giá trị, nên $\hat A$ là một ma trận ngẫu nhiên với mọi cách chọn phân tích. Hạng của $\hat A - A$ không vượt quá $2r$, nên chuẩn Frobenius của ma trận này không vượt quá $\sqrt{2r}$ lần chuẩn của nó.
:::

Với $m = n$, ta chia cho $n$. Khi $nq \ge L$, căn bậc hai của trung bình các bình phương sai số của các phần tử có kỳ vọng không vượt quá $Ca \sqrt{rL/(nq)}$. Số này nhỏ so với $a$ khi kỳ vọng $qn^2$ của số phần tử quan sát được lớn so với $rn \log n$. Một ma trận hạng $r$ có khoảng $2rn$ tham số tự do. Mệnh đề không cho phép khôi phục chính xác $A$. Từ một ít phần tử, không phương pháp nào tìm được $A = e_1 e_1^{\mathsf T}$, và các kết quả khôi phục chính xác có những giả thiết loại trừ một ma trận như vậy [@candes2009].

::: check chk:mci-uses
1. Với $G(n, \frac12)$, @thm:mci-bernstein có $M$ và $\sigma^2$ bằng bao nhiêu, và $\lVert \mathbb{E} A \rVert$ là gì?
2. Vì sao việc cận @eq:mci-product không chứa $K$ không phải là một thiếu sót?
3. $Y$ và $\hat A$ là gì khi $q = 1$? Hãy so sánh với cận.
:::
