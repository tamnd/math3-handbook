---
title: Định lý mở rộng
source: content/P4-stochastic-processes/01-kolmogorov-extension/04-kext-extension.md
source_hash: "6e3f115e"
translator: agent
reviewed_by: ""
---

Sau đây là định lý chính. Không gian trạng thái là một không gian Ba Lan $S$ (@def:cplt-polish) với các tập Borel $\mathcal{B}(S)$ của nó, và tập chỉ số là tùy ý.

::: theorem thm:kext-extension (Định lý mở rộng Kolmogorov)
Cho $S$ là một không gian Ba Lan, $T$ là một tập khác rỗng, và $(\mu_J)$ là một họ xạ ảnh các xác suất trên các không gian $(S^J, \mathcal{B}(S)^{\otimes J})$. Ở đây $J \subseteq T$ chạy qua các tập hữu hạn khác rỗng. Khi đó có đúng một xác suất $\mu$ trên $(S^T, \mathcal{B}(S)^{\otimes T})$ sao cho
$$ \mu \circ \pi_J^{-1} = \mu_J \qquad \text{với mỗi tập hữu hạn khác rỗng } J \subseteq T . $$ {#eq:kext-extension}
:::

::: lean thm:kext-extension
:::

Đây là **định lý mở rộng Kolmogorov**. Với $S = \mathbb{R}$ và $T = \mathbb{N}$, nó là @thm:indep-kolmogorov-extension, vì một dãy tương thích $\nu_n$ trên $\mathbb{R}^n$ cho một họ xạ ảnh theo @eq:kext-permute và @eq:kext-remove.

Kế hoạch chứng minh là kế hoạch của N6 cho độ đo Lebesgue. Các trụ đo được tạo thành một đại số $\mathcal{A}$, theo @prop:kext-cylinder-product. Trên $\mathcal{A}$, công thức
$$ \mu_0\big(\pi_J^{-1}(B)\big) = \mu_J(B) $$ {#eq:kext-mu0}
xác định một hàm. Ta chứng tỏ rằng $\mu_0$ là một tiền độ đo (@def:omeas-premeasure), rồi N6 mở rộng nó. Bước khó là tính cộng tính đếm được, và tại đó tôpô của $S$ tham gia qua các tập compact.

## Các tập compact mang khối lượng

::: lemma lem:kext-ulam (Bổ đề Ulam)
Cho $\mu$ là một xác suất trên các tập Borel của một không gian Ba Lan $S$. Với mỗi tập Borel $B$ và mỗi $\varepsilon > 0$, có một tập compact $K \subseteq B$ với $\mu(B \setminus K) < \varepsilon$.
:::

::: proof
Cố định một mêtric đầy đủ $d$ trên $S$ và một dãy trù mật $(x_i)$. Trước hết ta tìm một tập compact $K_0$ với $\mu(S \setminus K_0) \le \varepsilon$. Với mỗi $n$, các hình cầu đóng $\bar{B}(x_i, 1/n)$ phủ $S$. Theo tính liên tục từ dưới của $\mu$ (@thm:salg-continuity), có một $k_n$ sao cho
$$ \mu\Big( \bigcup_{i \le k_n} \bar{B}(x_i, 1/n) \Big) > 1 - \varepsilon 2^{-n} . $$
Gọi $K_0$ là giao theo $n$ của các hợp hữu hạn này. Tập này đóng, và với mỗi $n$ có hữu hạn hình cầu bán kính $1/n$ phủ nó, nên nó hoàn toàn bị chặn. Vì $S$ đầy đủ, $K_0$ là compact (@cor:cpt-closed-totally-bounded), và $\mu(S \setminus K_0) \le \sum_n \varepsilon 2^{-n} = \varepsilon$.

Tiếp theo, gọi $\mathcal{G}$ là họ các tập Borel $B$ sao cho với mỗi $\varepsilon > 0$ có một tập đóng $F$ và một tập mở $G$ với $F \subseteq B \subseteq G$ và $\mu(G \setminus F) < \varepsilon$. Mỗi tập đóng $F$ thuộc $\mathcal{G}$, vì các tập mở $G_n = \{x : d(x, F) < 1/n\}$ giảm về $F$. Nếu $F \subseteq B \subseteq G$ thì $S \setminus G \subseteq S \setminus B \subseteq S \setminus F$, nên $\mathcal{G}$ đóng với phép lấy phần bù. Cho $B_k \in \mathcal{G}$, với $F_k \subseteq B_k \subseteq G_k$ và $\mu(G_k \setminus F_k) < \varepsilon 2^{-k-1}$, và đặt $G = \bigcup_k G_k$. Với $N$ đủ lớn, tập đóng $F = F_1 \cup \cdots \cup F_N$ thỏa mãn $\mu(G \setminus F) < \varepsilon$. Vậy $\mathcal{G}$ là một σ-đại số chứa các tập đóng, nên nó là σ-đại số Borel. Khi đó với một tập Borel $B$, ta lấy một tập $F$ như vậy. Tập $K = F \cap K_0$ là compact, $K \subseteq B$, và $\mu(B \setminus K) \le \mu(B \setminus F) + \mu(S \setminus K_0) < 2 \varepsilon$.
:::

::: lean lem:kext-ulam
:::

Với $J$ hữu hạn, tích $S^J$ lại là không gian Ba Lan, với mêtric $\max_{t \in J} d(x_t, y_t)$. Vậy bổ đề Ulam áp dụng được cho mỗi $\mu_J$. Bổ đề thứ hai nói rằng các tập trụ có đáy compact không thể co về tập rỗng khi mỗi phần hữu hạn đều khác rỗng.

::: lemma lem:kext-compact-class (Các tập trụ có đáy compact)
Cho $J_1 \subseteq J_2 \subseteq \cdots$ là các tập con hữu hạn của $T$, cho $K_n \subseteq S^{J_n}$ là compact, và đặt $C_n = \pi_{J_n}^{-1}(K_n)$. Nếu $C_1 \cap \cdots \cap C_n$ khác rỗng với mỗi $n$ thì $\bigcap_n C_n$ khác rỗng.
:::

::: proof
Chọn $x^n \in C_1 \cap \cdots \cap C_n$. Với $k \le n$, thu hẹp $x^n|_{J_k}$ nằm trong không gian mêtric compact $K_k$. Vậy với $k = 1$, một dãy con của $(x^n|_{J_1})$ hội tụ, một dãy con tiếp theo hội tụ trên $J_2$, và cứ thế. Dãy đường chéo $(x^{n_i})$ hội tụ trên mỗi $J_k$ đến một điểm $y_k \in K_k$, vì $K_k$ đóng. Các giới hạn khớp nhau: $y_{k+1}|_{J_k} = y_k$. Cố định một điểm $s_0 \in S$, và đặt $y(t) = y_k(t)$ với $t \in J_k$ và $y(t) = s_0$ với $t$ nằm ngoài $\bigcup_k J_k$. Khi đó $y|_{J_k} = y_k \in K_k$, nên $y \in C_k$ với mỗi $k$.
:::

::: lean lem:kext-compact-class
:::

@fig:kext-compact cho thấy cả hai bổ đề hoạt động.

::: figure fig:kext-compact {fig=p4-kext-compact width=1.0 panels=2}
Các tập compact của chứng minh. (a) Một đáy $B$ trong mặt phẳng $S^J$ với $J = \{t_1, t_2\}$, và một tập compact $K \subseteq B$ mang toàn bộ khối lượng của nó trừ một lượng $\varepsilon$. (b) Các cửa sổ compact tại các thời điểm $t_1, t_2, t_3, t_4$ của các tập trụ giảm dần $C_1 \cap \cdots \cap C_n$. Hình cũng vẽ các quỹ đạo $x^n$ trong chúng, và một quỹ đạo giới hạn $y$ đi qua mọi cửa sổ.
:::

## Chứng minh

::: proof (Chứng minh @thm:kext-extension)
*Bước 1: hàm $\mu_0$.* Giả sử $\pi_J^{-1}(B) = \pi_K^{-1}(C)$, và đặt $L = J \cup K$. Theo @eq:kext-proj-compose, cả hai tập đều là $\pi_L^{-1}$ của $\pi_{LJ}^{-1}(B)$ và của $\pi_{LK}^{-1}(C)$. Ánh xạ $\pi_L$ là toàn ánh, nên hai tập con này của $S^L$ bằng nhau. Theo @eq:kext-projective, $\mu_J(B) = \mu_L(\pi_{LJ}^{-1}(B)) = \mu_L(\pi_{LK}^{-1}(C)) = \mu_K(C)$, nên @eq:kext-mu0 xác định tốt. Hai tập trụ rời nhau là các tập trụ trên cùng một tập $L$ với các đáy rời nhau, nên $\mu_0$ cộng tính. Ngoài ra $\mu_0(S^T) = 1$.

*Bước 2: tính liên tục tại tập rỗng.* Cho $A_n \in \mathcal{A}$ giảm dần, với $\mu_0(A_n) \ge \varepsilon > 0$ với mỗi $n$. Ta chứng tỏ rằng $\bigcap_n A_n$ khác rỗng. Viết $A_n = \pi_{J_n}^{-1}(B_n)$. Ta có thể lấy $J_1 \subseteq J_2 \subseteq \cdots$, vì có thể thay $J_n$ bởi $J_1 \cup \cdots \cup J_n$. Theo @lem:kext-ulam trên $S^{J_n}$, có một tập compact $K_n \subseteq B_n$ với $\mu_{J_n}(B_n \setminus K_n) < \varepsilon 2^{-n-1}$. Đặt $C_n = \pi_{J_n}^{-1}(K_n)$ và $D_n = C_1 \cap \cdots \cap C_n$. Vì $A_n \subseteq A_k$ với $k \le n$,
$$ \mu_0(A_n \setminus D_n) \le \sum_{k \le n} \mu_0(A_k \setminus C_k) = \sum_{k \le n} \mu_{J_k}(B_k \setminus K_k) < \frac{\varepsilon}{2} . $$
Vậy $\mu_0(D_n) > \varepsilon / 2$, và $D_n$ khác rỗng. Theo @lem:kext-compact-class, $\bigcap_n C_n$ khác rỗng, và nó nằm trong $\bigcap_n A_n$.

*Bước 3: tính cộng tính đếm được.* Cho $A \in \mathcal{A}$ là hợp rời của $A_1, A_2, \ldots \in \mathcal{A}$. Các tập $R_n = A \setminus (A_1 \cup \cdots \cup A_n)$ thuộc $\mathcal{A}$, và chúng giảm về tập rỗng. Theo Bước 2, $\mu_0(R_n) \to 0$. Theo tính cộng tính, $\mu_0(A) - \sum_{j \le n} \mu_0(A_j) = \mu_0(R_n)$, nên $\mu_0(A) = \sum_j \mu_0(A_j)$. Vậy $\mu_0$ là một tiền độ đo.

*Bước 4: mở rộng và tính duy nhất.* Theo @thm:omeas-extension, $\mu_0$ mở rộng thành một độ đo $\mu$ trên $\sigma(\mathcal{A})$. σ-đại số này là $\mathcal{B}(S)^{\otimes T}$, theo @prop:kext-cylinder-product. Khi đó $\mu(S^T) = 1$, và @eq:kext-extension chính là @eq:kext-mu0. Hai xác suất thỏa mãn @eq:kext-extension trùng nhau trên đại số $\mathcal{A}$, nên chúng bằng nhau theo @thm:pspace-law-unique.
:::

Tôpô chỉ tham gia qua hai bổ đề. Nếu không có điều kiện nào trên không gian trạng thái thì định lý có thể sai (@exr:kext-doob1953). Khi các phân phối đến từ các hạch, định lý Ionescu-Tulcea hoàn toàn không cần tôpô (@sec:kext-ionescu).

::: check chk:kext-extension
1. Với một tập hữu hạn $S$ cùng mêtric rời rạc, những tập con nào của $S^J$ là compact? Khi đó bổ đề Ulam nói gì?
2. Cho các tọa độ độc lập và có phân phối chuẩn tắc, và đặt $A_n = \{\omega \in \mathbb{R}^{\mathbb{N}} : \omega(k) > 0 \text{ với } k \le n\}$. Hãy tìm $\mu_0(A_n)$ và $\bigcap_n A_n$. Vì sao điều này không mâu thuẫn với bước thứ hai của chứng minh?
3. Chứng minh dùng việc $\pi_L$ là toàn ánh ở đâu? Điều gì xảy ra nếu $S$ rỗng?
:::
