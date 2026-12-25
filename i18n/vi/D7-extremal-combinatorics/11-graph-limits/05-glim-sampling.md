---
title: "Mẫu và sự hội tụ"
source: content/D7-extremal-combinatorics/11-graph-limits/05-glim-sampling.md
source_hash: "2c3366a0"
translator: agent
reviewed_by: ""
---

## Đồ thị ngẫu nhiên từ một graphon

Ta đã đi từ các đồ thị đến các graphon. Đường quay lại là một lựa chọn ngẫu nhiên.

::: definition def:glim-random-graph (Đồ thị W-ngẫu nhiên)
Cho $W$ là một graphon. Chọn các điểm độc lập $x_1, x_2, \dots$ có phân phối đều trên $[0, 1]$. Khi biết các điểm này, nối mỗi cặp $i < j$ với xác suất $W(x_i, x_j)$, trong đó mọi lựa chọn đều độc lập. Đồ thị thu được trên các đỉnh $1, \dots, n$ là **đồ thị W-ngẫu nhiên** $\mathbb{G}(n, W)$.
:::

Với hằng số $W = p$, đây là [[binomial-random-graph|đồ thị ngẫu nhiên nhị thức]] $G(n, p)$. Các đồ thị $\mathbb{G}(1, W), \mathbb{G}(2, W), \dots$ lớn thêm một đỉnh ở mỗi bước, nên chúng được định nghĩa trên cùng một không gian xác suất, và ta có thể nói về sự hội tụ hầu chắc chắn. Ta có thể lấy các biến $z_{ij}$ có phân phối đều trên $[0, 1)$, độc lập với nhau và với các điểm, và cho $ij$ là một cạnh nếu $z_{ij} < W(x_i, x_j)$. Theo @prop:fub-independent-sequences, tồn tại vô hạn đếm được biến độc lập có phân phối đều. @fig:glim-samples cho thấy các mẫu từ $W(x, y) = xy$.

::: figure fig:glim-samples {fig=d7-glim-samples width=1}
Các mẫu từ graphon $W(x, y) = xy$ với 20, 80 và 320 điểm, và chính $W$. Trong mỗi mẫu, các đỉnh được xếp theo thứ tự của các điểm $x_i$. Hình ứng với 320 điểm được vẽ với 40 hàng, và độ xám của một ô là tỉ lệ các cạnh trong 64 phần tử của ma trận.
:::

Các giá trị kỳ vọng đúng ngay từ đầu. Cho $F$ là một đồ thị có các đỉnh $1, \dots, n$. Khi các điểm được cố định, xác suất để mọi cạnh của $F$ có mặt là $\prod_{ij \in E(F)} W(x_i, x_j)$. Do đó
$$ \mathbb{P}\big( F \subseteq \mathbb{G}(n, W) \big) = t(F, W) . $$ {#eq:glim-sample-density}

## Các mẫu hội tụ

::: lemma lem:glim-pair-average (Trung bình trên các cặp)
Cho $h \colon [0, 1]^2 \to [0, 1]$ là một hàm Borel đối xứng, và cho $x_1, x_2, \dots$ là các điểm độc lập có phân phối đều. Khi đó hầu chắc chắn $\displaystyle A_n = \frac{1}{n^2} \sum_{1 \le i, j \le n, \, i \ne j} h(x_i, x_j) \to \int_{[0, 1]^2} h$.
:::

::: proof
Đặt $I = \int h$. Khi đó $\mathbb{E}[A_n] = (1 - \frac{1}{n}) I$. Hai số hạng $h(x_i, x_j)$ và $h(x_k, x_l)$ độc lập nếu hai cặp không có chỉ số chung. Có không quá $4 n^3$ cặp số hạng có chỉ số chung, và mỗi hiệp phương sai không vượt quá 1. Do đó $\operatorname{Var}(A_n) \le \frac{4}{n}$. Theo bất đẳng thức Chebyshev (@thm:chebyshev-inequality), ta có $\mathbb{P}(\lvert A_{m^2} - \mathbb{E}[A_{m^2}] \rvert \ge \eta) \le \frac{4}{\eta^2 m^2}$. Tổng theo $m$ là hữu hạn, nên theo @thm:borel-cantelli-first, ta có $A_{m^2} \to I$ hầu chắc chắn. Tổng $n^2 A_n$ không giảm theo $n$. Với $m^2 \le n \le (m+1)^2$, điều này cho
$$ \frac{m^4}{(m+1)^4} A_{m^2} \le A_n \le \frac{(m+1)^4}{m^4} A_{(m+1)^2} , $$
và cả hai vế ngoài đều tiến tới $I$.
:::

::: theorem thm:glim-sampling (Các mẫu hội tụ)
Cho $W$ là một graphon. Khi đó hầu chắc chắn $\delta_\square(\mathbb{G}(n, W), W) \to 0$ khi $n \to \infty$.
:::

::: proof
Kế hoạch: trước hết, thay các cạnh ngẫu nhiên bằng các số $W(x_i, x_j)$, với một cận đuôi cho mọi cặp tập. Sau đó thay $W$ bằng một hàm bậc thang và dùng cùng các điểm cho cả hai hàm. Với một hàm bậc thang, ma trận các giá trị là một hàm bậc thang có các khối gần như cũ.

Với một graphon $V$, gọi $M_n^V$ là hàm bậc thang trên các khối $I_i \times I_j$ có cạnh dài $\frac{1}{n}$, với giá trị $V(x_i, x_j)$ khi $i \ne j$ và 0 khi $i = j$. Đặt $G_n = \mathbb{G}(n, W)$.

*(a) Từ các cạnh đến các giá trị.* Ta chứng minh rằng hầu chắc chắn $\lVert W_{G_n} - M_n^W \rVert_\square \to 0$. Cố định các điểm $x_i$. Với $X, Y \subseteq \{1, \dots, n\}$, gọi $Z_{X,Y}$ là tổng theo $i \in X$ và $j \in Y$ của các hiệu giữa hai ma trận. Mỗi cặp $i < j$ xuất hiện trong tổng này 0, 1 hoặc 2 lần. Do đó $Z_{X,Y}$ là tổng của không quá $\frac{n^2}{2}$ số hạng độc lập có giá trị trung bình 0, và mỗi số hạng nằm trong một khoảng có độ dài không vượt quá 2. Theo @thm:hoeffding, với $\eta > 0$, ta có
$$ \mathbb{P}\big( \lvert Z_{X,Y} \rvert \ge \eta n^2 \big) \le 2 \exp \Big( - \frac{2 \eta^2 n^4}{4 \cdot n^2 / 2} \Big) = 2 e^{-\eta^2 n^2} . $$ {#eq:glim-sample-tail}
Có $4^n$ cặp $(X, Y)$. Theo @eq:glim-cut-steps, xác suất để $\lVert W_{G_n} - M_n^W \rVert_\square \ge \eta$ không vượt quá $2 \cdot 4^n e^{-\eta^2 n^2}$. Cận này đúng với mọi cách chọn các điểm, nên nó cũng đúng khi bỏ điều kiện. Tổng theo $n$ là hữu hạn, và @thm:borel-cantelli-first cho khẳng định, với $\eta = 1, \frac{1}{2}, \frac{1}{3}, \dots$

*(b) Hàm bậc thang.* Cho $V$ là một graphon và là một hàm bậc thang ứng với các khoảng $J_1, \dots, J_k$. Ta chứng minh rằng hầu chắc chắn $\delta_\square(M_n^V, V) \to 0$. Lớp của $M_n^V$ không thay đổi nếu ta sắp xếp các đỉnh theo khoảng chứa điểm của chúng. Sau đó, $M_n^V$ có các giá trị của $V$ trên các khối $J_i' \times J_j'$, trừ trên các ô đường chéo, những ô này có tổng diện tích $\frac{1}{n}$. Ở đây $J_1', \dots, J_k'$ là các khoảng liên tiếp, và độ dài của $J_i'$ là tỉ lệ các điểm trong $x_1, \dots, x_n$ thuộc $J_i$. Gọi $b_i$ và $b_i'$ là các đầu mút phải của $J_i$ và $J_i'$. Một điểm $x$ thuộc $J_i$ và thuộc $J_{i'}'$ với $i \ne i'$ nằm giữa $b_l$ và $b_l'$ với một $l < k$ nào đó. Do đó
$$ \delta_\square(M_n^V, V) \le \frac{1}{n} + 2 \sum_{l=1}^{k-1} \lvert b_l - b_l' \rvert . $$
Theo @thm:strong-law, tỉ lệ $b_l'$ các điểm nằm bên trái $b_l$ hầu chắc chắn tiến tới $b_l$.

*(c) Mọi graphon.* Cho $\varepsilon > 0$. Có một graphon $V$ là hàm bậc thang thỏa mãn $\lVert W - V \rVert_1 \le \varepsilon$. Để thấy điều này, lấy một tổng $s$ của hữu hạn hàm $c_i \mathbf{1}_{B_i}$ với các hình chữ nhật $B_i$ sao cho $\lVert W - s \rVert_1 \le \varepsilon$ (@thm:lsp-dense). Thay $s(x, y)$ bằng $\frac{1}{2} (s(x, y) + s(y, x))$, rồi thay các giá trị nhỏ hơn 0 bằng 0 và các giá trị lớn hơn 1 bằng 1. Không phép thay nào làm tăng khoảng cách đến $W$. Các cạnh của các hình chữ nhật chia $[0, 1]$ thành hữu hạn khoảng.

Với cùng các điểm cho $W$ và $V$, ta có
$$ \lVert M_n^W - M_n^V \rVert_1 = \frac{1}{n^2} \sum_{i \ne j} \lvert W(x_i, x_j) - V(x_i, x_j) \rvert . $$
Theo @lem:glim-pair-average, đại lượng này hầu chắc chắn tiến tới $\lVert W - V \rVert_1 \le \varepsilon$. Bất đẳng thức tam giác cho
$$ \delta_\square(G_n, W) \le \lVert W_{G_n} - M_n^W \rVert_\square + \lVert M_n^W - M_n^V \rVert_1 + \delta_\square(M_n^V, V) + \lVert V - W \rVert_1 , $$
nên hầu chắc chắn $\limsup_n \delta_\square(G_n, W) \le 2 \varepsilon$. Ta dùng điều này với $\varepsilon = 1, \frac{1}{2}, \frac{1}{3}, \dots$ và được định lý.
:::

Do đó mỗi graphon là giới hạn của một dãy đồ thị. Từ sự hội tụ hầu chắc chắn suy ra $\mathbb{P}(\delta_\square(\mathbb{G}(n, W), W) > \varepsilon) \to 0$ với mỗi $\varepsilon > 0$, và dạng yếu hơn này thường là đủ. Chứng minh tiếp theo chỉ cần dạng này.

## Hai kiểu hội tụ là một

::: theorem thm:glim-equivalence (Các mật độ và khoảng cách lát cắt)
1. Cho $U$ và $W$ là các graphon thỏa mãn $t(H, U) = t(H, W)$ với mọi đồ thị $H$. Khi đó $\delta_\square(U, W) = 0$.
2. Với các graphon $W_1, W_2, \dots$, các phát biểu sau tương đương:

(a) với mọi đồ thị $H$, các số $t(H, W_n)$ hội tụ;

(b) có một graphon $W$ thỏa mãn $\delta_\square(W_n, W) \to 0$.

Nếu các phát biểu này đúng, thì $t(H, W_n) \to t(H, W)$ với mọi đồ thị $H$, và $W$ là duy nhất, sai khác quan hệ tương đương.
:::

::: proof
*Phần 1.* Cho $F$ là một đồ thị trên các đỉnh $1, \dots, n$. Xác suất để $\mathbb{G}(n, W) = F$ là tích phân của tích các $W(x_i, x_j)$ theo các cạnh và các $1 - W(x_i, x_j)$ theo các cặp còn lại. Nếu ta khai triển tích này, ta được một tổng các số hạng $\pm t(F', W)$ với các đồ thị $F' \supseteq F$ trên cùng các đỉnh. Do đó $\mathbb{G}(n, U)$ và $\mathbb{G}(n, W)$ có cùng phân phối. Cho $\varepsilon > 0$. Theo @thm:glim-sampling, có một số $n$ thỏa mãn
$$ \mathbb{P}\big( \delta_\square(\mathbb{G}(n, U), U) > \varepsilon \big) < \frac{1}{2} \quad \text{và} \quad \mathbb{P}\big( \delta_\square(\mathbb{G}(n, W), W) > \varepsilon \big) < \frac{1}{2} . $$
Trong cận thứ nhất, ta có thể thay $\mathbb{G}(n, U)$ bằng $\mathbb{G}(n, W)$. Do đó có một đồ thị $F$ thỏa mãn $\delta_\square(F, U) \le \varepsilon$ và $\delta_\square(F, W) \le \varepsilon$. Từ đó $\delta_\square(U, W) \le 2 \varepsilon$ với mỗi $\varepsilon > 0$.

*Phần 2.* Theo @thm:glim-counting, từ (b) suy ra (a) và $t(H, W_n) \to t(H, W)$. Nếu (b) đúng với $W$ và với $W'$, thì $\delta_\square(W, W') = 0$ theo bất đẳng thức tam giác.

Bây giờ giả sử (a) đúng. Theo @thm:glim-compactness, một dãy con hội tụ đến một graphon $W$. Theo @thm:glim-counting, các mật độ $t(H, W)$ là giới hạn của các số $t(H, W_n)$. Giả sử $\delta_\square(W_n, W)$ không tiến tới 0. Khi đó có một số $\varepsilon > 0$ và một dãy con mà mọi phần tử của nó thỏa mãn $\delta_\square(W_n, W) \ge \varepsilon$. Theo tính compact, một phần của dãy con này hội tụ đến một graphon $W'$ thỏa mãn $\delta_\square(W', W) \ge \varepsilon$. Nhưng $W'$ có cùng các mật độ với $W$, mâu thuẫn với Phần 1.
:::

Một dãy đồ thị $G_n$ được gọi là *hội tụ* nếu các số $t(H, G_n)$ hội tụ với mọi đồ thị $H$. Theo định lý này, với $W_n = W_{G_n}$, khi đó dãy có một graphon giới hạn, và theo tính compact, mọi dãy đồ thị đều có một dãy con hội tụ. Ta có thể tự do chọn dùng mặt nào trong hai mặt này. Các mật độ dễ tính, còn khoảng cách lát cắt thuận tiện cho các ước lượng với các tập.

@fig:glim-triangle cho thấy điều này với hai số. Ánh xạ $W \mapsto (t(K_2, W), t(K_3, W))$ liên tục trên một không gian compact, nên ảnh của ánh xạ này là một tập đóng trong mặt phẳng. Các điểm ứng với các đồ thị tiến đến điểm ứng với giới hạn của chúng.

::: figure fig:glim-triangle {fig=d7-glim-triangle width=1}
Mật độ cạnh và mật độ tam giác. (a) Các chấm nhỏ màu xám là các điểm $(t(K_2, G), t(K_3, G))$ của mọi đồ thị có từ 2 đến 6 đỉnh. Đường cong ở trên là $t^{3/2}$, một cận cho mọi graphon nhờ dùng hai lần bất đẳng thức Cauchy-Schwarz. (b) Phần nằm trong khung của hình (a), quanh mật độ cạnh $\frac{1}{2}$, không vẽ các chấm xám và đường cong. Các chấm đen thuộc ba dãy của @fig:glim-opening với 10, 20, 40, 80 và 160 đỉnh. Các vòng tròn đỏ là các điểm giới hạn $(\frac{1}{2}, \frac{1}{4})$, $(\frac{1}{2}, \frac{1}{6})$ và $(\frac{1}{2}, \frac{1}{8})$, từ trên xuống dưới.
:::

::: check chk:glim-sampling
1. Xác suất để $\mathbb{G}(3, W)$ là một tam giác là bao nhiêu, với $W(x, y) = xy$? Giá trị kỳ vọng của số cạnh của $\mathbb{G}(n, W)$ là bao nhiêu?
2. Cho $W$ là graphon $W_{K_2}$. Mô tả đồ thị $\mathbb{G}(n, W)$.
3. Cho $G_n$ là hợp rời của hai đồ thị đầy đủ, mỗi đồ thị có $n$ đỉnh, với $n$ chẵn, và là đồ thị hai phía đầy đủ $K_{n,n}$ với $n$ lẻ. Dãy này có hội tụ không?
:::
