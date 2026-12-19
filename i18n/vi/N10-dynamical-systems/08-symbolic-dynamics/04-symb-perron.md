---
title: Tốc độ tăng và định lý Perron và Frobenius
source: content/N10-dynamical-systems/08-symbolic-dynamics/04-symb-perron.md
source_hash: "c24359b3"
translator: agent
reviewed_by: ""
---

Phép dịch đầy đủ trên $N$ ký hiệu có $N^n$ từ độ dài $n$. Một dịch con kiểu hữu hạn có ít từ hơn, và các phép đếm của @sec:symb-sft cho biết có bao nhiêu: phép dịch tỉ lệ vàng có $F_{n+2}$ từ, số này tăng như $\varphi^n$. Mục này tìm tốc độ tăng với mọi ma trận bất khả quy, đó là nghiệm Perron (A2, @thm:man-perron-frobenius), và đọc ra từ ma trận liệu phép dịch có trộn các điểm của nó hay không.

## Tốc độ tăng

::: theorem thm:symb-growth (Tốc độ tăng của số từ)
Cho $A$ là một ma trận bất khả quy gồm các số $0$ và $1$, và cho $\lambda$ là nghiệm Perron của nó, tức là giá trị riêng $r$ của @thm:man-perron-frobenius. Có các hằng số $0 < c \le C$ với
$$ c\, \lambda^n \le W_n \le C\, \lambda^n $$ {#eq:symb-growth}
với mọi $n \ge 1$, trong đó $W_n$ là số từ được phép độ dài $n$ trong $\Sigma_A$. Nói riêng, $\frac1n \log W_n \to \log \lambda$. Nếu $A$ nguyên thủy, thì cũng có $\operatorname{tr} A^n / \lambda^n \to 1$.
:::

::: proof
Theo @thm:man-perron-frobenius có một vectơ $x > 0$ với $Ax = \lambda x$. Gọi $m$ và $M$ là phần tử nhỏ nhất và lớn nhất của nó, và gọi $\mathbf 1$ là vectơ gồm các số $1$. Khi đó $m \mathbf 1 \le x \le M \mathbf 1$ theo từng phần tử. Ma trận $A^{n-1}$ có các phần tử không âm, nên nó giữ nguyên các bất đẳng thức này, và $A^{n-1} x = \lambda^{n-1} x$. Cộng các phần tử lại,
$$ m\, W_n \le \mathbf 1^{\mathsf T} A^{n-1} x = \lambda^{n-1}\, \mathbf 1^{\mathsf T} x \le M\, W_n , $$
vì $W_n = \mathbf 1^{\mathsf T} A^{n-1} \mathbf 1$. Vậy @eq:symb-growth đúng với $c = \mathbf 1^{\mathsf T} x / (M \lambda)$ và $C = \mathbf 1^{\mathsf T} x / (m \lambda)$. Lấy lôgarit và chia cho $n$ ta được giới hạn.

Nếu $A$ nguyên thủy, giá trị riêng $\lambda$ là đơn và các giá trị riêng khác $\lambda_2, \ldots, \lambda_N$ có $|\lambda_k| < \lambda$, theo @thm:man-perron-frobenius. Vết là tổng các giá trị riêng tính cả bội, nên $\operatorname{tr} A^n = \lambda^n + \sum_{k \ge 2} \lambda_k^n$, và tổng chia cho $\lambda^n$ dần tới $0$.
:::

Số $\log \lambda$ đo tốc độ nhân lên của các lựa chọn: sau $n$ ký hiệu có khoảng $\lambda^n$ cách tiếp tục có thể. Chương 10 gọi nó là entropy tô pô của phép dịch của $\Sigma_A$. Với phép dịch tỉ lệ vàng, $\lambda = \varphi$ và $W_n = F_{n+2}$, gần với $\varphi^{n+2}/\sqrt5$. Với ma trận $B$ của @eq:symb-matrix-b, $\lambda = 1.4656$, nghiệm thực của $t^3 - t^2 - 1$. @fig:symb-growth so sánh ba tốc độ.

::: figure fig:symb-growth {fig=n10-symb-growth panels=1 width=0.8}
Số $W_n$ các từ được phép độ dài $n$, với $n = 1, \ldots, 16$, trên thang lôgarit. Chúng được vẽ cho phép dịch đầy đủ trên hai ký hiệu ($W_n = 2^n$), phép dịch tỉ lệ vàng ($W_n = F_{n+2}$, với $W_{16} = 2584$) và phép dịch của ma trận $B$ ($W_{16} = 872$). Các đường nét đứt có hệ số góc $\log \lambda$ với $\lambda = 2$, $\varphi = 1.6180$ và $1.4656$, các nghiệm Perron. Các con số lấy từ @alg:symb-count và khớp với một phép tìm kiếm trên mọi từ với $n \le 10$.
:::

Tốc độ tăng không thay đổi qua phép liên hợp. Nếu $h$ là một phép liên hợp từ phép dịch của $\Sigma_A$ tới phép dịch của $\Sigma_{A'}$, thì $h$ biến các điểm với $\sigma^n(s) = s$ một đối một lên các điểm như vậy của $\Sigma_{A'}$. Vậy $\operatorname{tr} A^n = \operatorname{tr} A'^n$ với mọi $n$, và với các ma trận nguyên thủy thì các nghiệm Perron bằng nhau. Vậy phép dịch đầy đủ trên hai ký hiệu, phép dịch tỉ lệ vàng và phép dịch của $B$ là ba hệ khác nhau.

## Phép dịch bắc cầu và phép dịch trộn

Phép dịch trộn các điểm của $\Sigma_A$ tốt đến mức nào? Có hai tính chất đo điều đó, với một ánh xạ liên tục $f$ của một không gian mêtric $X$.

::: definition def:symb-transitive (Ánh xạ bắc cầu và ánh xạ trộn)
Ánh xạ $f$ là **bắc cầu tô pô** nếu với mọi hai tập mở khác rỗng $U$ và $V$ của $X$ có một $n \ge 1$ với $f^n(U) \cap V \ne \emptyset$. Nó là **trộn tô pô** nếu với mọi hai tập mở khác rỗng $U$ và $V$ có một $n_0$ với $f^n(U) \cap V \ne \emptyset$ với mọi $n \ge n_0$.
:::

Một ánh xạ trộn thì bắc cầu. Một ánh xạ có một quỹ đạo trù mật, trên một không gian không có điểm cô lập, thì bắc cầu. Ở đó một quỹ đạo trù mật đi vào mỗi tập mở $V$ vô hạn lần, vì $V$ bỏ đi $k$ điểm đầu tiên của quỹ đạo vẫn mở và khác rỗng. Vậy nếu quỹ đạo của $x$ gặp $U$ tại thời điểm $k$, nó gặp $V$ tại một thời điểm $m > k$ nào đó về sau, và $f^{m-k}(U) \cap V$ chứa $f^m(x)$. Vậy phép dịch đầy đủ bắc cầu theo @prop:symb-dense-orbit. Nó cũng trộn: nếu $U \supseteq [u]$ và $V \supseteq [v]$, thì dãy $u\, w\, v\, 000\ldots$ nằm trong $U$ và được $\sigma^{|u| + |w|}$ biến vào $V$ với mọi từ $w$, nên mọi $n \ge |u|$ đều thỏa.

::: theorem thm:symb-transitive (Dịch con bắc cầu và dịch con trộn)
Cho $A$ là một ma trận gồm các số $0$ và $1$ có một số $1$ trong mọi hàng và mọi cột.

1. Phép dịch của $\Sigma_A$ là bắc cầu tô pô khi và chỉ khi $A$ bất khả quy.
2. Phép dịch của $\Sigma_A$ là trộn tô pô khi và chỉ khi $A$ nguyên thủy.
:::

::: proof
Ta chứng minh rằng điều kiện trên ma trận là đủ; các chiều ngược lại là @exr:symb-transitive-proof. Cho $U$ và $V$ là các tập mở khác rỗng của $\Sigma_A$. Theo @prop:symb-cylinders chúng chứa các tập $[u] \cap \Sigma_A$ và $[v] \cap \Sigma_A$, cả hai khác rỗng, với các từ được phép $u = u_0 \ldots u_{k-1}$ và $v$. Chọn một điểm $t \in [v] \cap \Sigma_A$.

Cho $A$ bất khả quy. Có một đường đi độ dài $\ell \ge 1$ nào đó từ $u_{k-1}$ tới $v_0$, chẳng hạn $u_{k-1}, p_1, \ldots, p_{\ell - 1}, v_0$. Dãy $s = u_0 \ldots u_{k-1} p_1 \ldots p_{\ell - 1} t$ được phép, nó nằm trong $U$, và $\sigma^{k - 1 + \ell}(s) = t \in V$. Vậy phép dịch bắc cầu.

Cho $A$ nguyên thủy, với $A^m > 0$. Khi đó $A^n > 0$ với mọi $n \ge m$: phần tử $(A^{n+1})_{ij} = \sum_q A_{iq} (A^n)_{qj}$ dương, vì hàng $i$ của $A$ có một số $1$. Vậy có các đường đi mọi độ dài $\ell \ge m$ từ $u_{k-1}$ tới $v_0$, và cách dựng trên cho $\sigma^n(U) \cap V \ne \emptyset$ với mọi $n \ge k - 1 + m$. Vậy phép dịch trộn.
:::

Cả hai ví dụ của @fig:symb-graphs đều trộn. Ma trận $\begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$ bất khả quy và không nguyên thủy: $\Sigma_A$ gồm hai điểm $\overline{01}$ và $\overline{10}$, mà phép dịch hoán đổi cho nhau, nên nó bắc cầu và không trộn. Tổng quát, cho $p$ là ước chung lớn nhất của độ dài các đường đi khép kín tại một đỉnh $i$ của một đồ thị bất khả quy. Số này như nhau với mọi đỉnh. Giả sử có các đường đi độ dài $a$ từ $i$ tới $j$ và độ dài $b$ từ $j$ tới $i$. Một đường đi khép kín độ dài $c$ tại $j$ cho các đường đi khép kín độ dài $a + b$ và $a + b + c$ tại $i$, nên $p$ chia hết $c$. Một ma trận bất khả quy không nguyên thủy có $p \ge 2$, và phép dịch của nó chỉ quay về một tập trụ $[i]$ tại các bội của $p$.

::: check chk:symb-perron
1. Tìm nghiệm Perron của $\begin{bmatrix} 1 & 1 \\ 1 & 1 \end{bmatrix}$ và số từ độ dài $n$ của phép dịch của nó.
2. Phép dịch của $\Sigma_A$ với $A = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ có bắc cầu không? Mô tả $\Sigma_A$.
3. Phép dịch tỉ lệ vàng có $W_{20} = F_{22} = 17711$ từ độ dài $20$. Hãy ước lượng $W_{21}$ từ @thm:symb-growth.
:::
