---
title: "Định lý nhân tử của Marcinkiewicz"
source: content/N13-harmonic-analysis/06-multipliers/04-hml-marcinkiewicz.md
source_hash: "2522c5b7"
translator: agent
reviewed_by: ""
---

Một ký hiệu có biến phân vô hạn vẫn có thể là một nhân tử nếu biến phân được trải ra trên các quãng tám. Trong mỗi quãng tám ta dùng lập luận của mục trước, và các mảnh cắt sắc của Littlewood và Paley nối các quãng tám lại. Các mảnh gần như độc lập với nhau, nên các hằng số của các quãng tám không cộng dồn.

::: theorem thm:hml-marcinkiewicz (Marcinkiewicz) {lean="none: new; Mathlib has no Littlewood-Paley theory"}
Cho $1 < p < \infty$. Cho $m$ là một hàm trên $\mathbb{R}$ và $A \ge 0$ sao cho $|m| \le A$, và sao cho biến phân của $m$ trên mỗi khoảng trong các khoảng $[2^j, 2^{j+1}]$ và $[-2^{j+1}, -2^j]$, $j \in \mathbb{Z}$, không quá $A$. Khi đó $m \in \mathcal{M}_p(\mathbb{R})$ và
$$ \lVert m \rVert_{\mathcal{M}_p} \le C_p A , $$ {#eq:hml-marcinkiewicz}
ở đó $C_p$ chỉ phụ thuộc vào $p$.
:::

Đây là **định lý nhân tử Marcinkiewicz**. @fig:hml-variation cho thấy một ký hiệu thỏa mãn định lý, dù biến phân của nó trên $[0, 1]$ là vô hạn. Trong chứng minh ta viết $m$ trên một quãng tám thành một tổng các phép cắt tại các điểm $t_i$, với các hệ số $\delta_i$. Tổng của các $|\delta_i|$ không quá $A$, nhưng số các hệ số không bị chặn. Ta dùng bất đẳng thức Cauchy-Schwarz với các trọng số $|\delta_i|$, để chỉ có tổng đó xuất hiện.

::: figure fig:hml-variation {fig=n13-hml-variation width=0.9}
Ký hiệu $m(\xi) = 2 - 2^{-j} \xi$ với $2^j \le \xi < 2^{j+1}$, $j \in \mathbb{Z}$. Trong mỗi quãng tám nó giảm từ $1$ xuống $0$ rồi nhảy lên $1$. Vậy biến phân của nó trên $[2^j, 2^{j+1}]$ là $2$, và trên $[2^{-k}, 1]$ là $2k$.
:::

::: proof
*Chuẩn bị.* Hàm $m$ là tổng của $m 1_{(0, \infty)}$ và $m 1_{(-\infty, 0)}$ hầu khắp nơi, và phép phản xạ $\xi \mapsto -\xi$ không thay đổi các chuẩn theo quy tắc 4. Vậy ta có thể giả sử $m(\xi) = 0$ với $\xi \le 0$. Với một khoảng $I$ gọi $S_I$ là toán tử có ký hiệu $1_I$. Đặt $I_j = [2^j, 2^{j+1})$.

*Các ký hiệu đơn giản.* Cho $k \ge 1$. Với $|j| \le k$ chia $I_j$ bằng các điểm $t_{j,i} = 2^j (1 + i 2^{-k})$, $0 \le i \le 2^k$, thành $2^k$ phần bằng nhau. Đặt $m_k(\xi) = m(t_{j,i})$ với $t_{j,i} \le \xi < t_{j,i+1}$, và $m_k = 0$ ở ngoài các $I_j$ này. Như trong chứng minh của @prop:hml-bounded-variation, $m_k \to m$ hầu khắp nơi. Theo quy tắc 5 chỉ cần chặn $\lVert m_k \rVert_{\mathcal{M}_p}$ bởi $C_p A$ với $C_p$ không phụ thuộc vào $k$.

*Một quãng tám.* Đặt $\delta_{j,0} = m(2^j)$ và $J_{j,0} = I_j$. Với $1 \le i < 2^k$ đặt $\delta_{j,i} = m(t_{j,i}) - m(t_{j,i-1})$ và $J_{j,i} = [t_{j,i}, 2^{j+1})$. Trên $I_j$ ta có
$$ m_k = \sum_i \delta_{j,i} \, 1_{J_{j,i}} , \qquad \sum_i |\delta_{j,i}| \le |m(2^j)| + A \le 2A . $$ {#eq:hml-steps}
Cho $f \in L^2 \cap L^p$, $f_j = S_{I_j} f$ và $g_j = S_{I_j} T_{m_k} f$. Vì $J_{j,i} \subset I_j$, ta có $g_j = \sum_i \delta_{j,i} S_{J_{j,i}} f_j$. Theo bất đẳng thức Cauchy-Schwarz
$$ |g_j|^2 \le \Big( \sum_i |\delta_{j,i}| \Big) \sum_i |\delta_{j,i}| \, |S_{J_{j,i}} f_j|^2 \le 2A \sum_i \big| S_{J_{j,i}} \big( |\delta_{j,i}|^{1/2} f_j \big) \big|^2 . $$ {#eq:hml-weights}

*Mọi quãng tám.* Các cặp $(j, i)$ tạo thành một danh sách hữu hạn. Dùng @lem:hlp-intervals cho các khoảng $J_{j,i}$ và các hàm $|\delta_{j,i}|^{1/2} f_j$ ta được
$$ \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p \le (2A)^{1/2} C \Big\lVert \Big( \sum_j \sum_i |\delta_{j,i}| \, |f_j|^2 \Big)^{1/2} \Big\rVert_p \le 2AC \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p , $$
ở đó $C$ chỉ phụ thuộc vào $p$. Ký hiệu $m_k$ là một tổng hữu hạn các phép cắt, nên $T_{m_k} f \in L^2 \cap L^p$ theo @prop:hml-polygon. Đặt $F = S_{(0, \infty)} f$. Với các toán tử $D_j$ của @thm:hlp-sharp ta có $D_j F = f_j$ và $D_j T_{m_k} f = g_j$ với $|j| \le k$, và $D_j T_{m_k} f = 0$ với $|j| > k$. Cận trên của định lý đó cho $F$, cận dưới của nó cho $T_{m_k} f$ và @prop:hml-polygon cho $F$ cho ta
$$ \lVert T_{m_k} f \rVert_p \le C \Big\lVert \Big( \sum_j |g_j|^2 \Big)^{1/2} \Big\rVert_p \le CA \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p \le CA \lVert F \rVert_p \le CA \lVert f \rVert_p . $$
Không hằng số nào phụ thuộc vào $k$.
:::

Nếu $m$ có đạo hàm liên tục với $\xi \ne 0$, thì biến phân của nó trên $[2^j, 2^{j+1}]$ là $\int_{2^j}^{2^{j+1}} |m'| \, d\xi$. Vậy điều kiện đúng nếu
$$ |m(\xi)| \le A , \qquad |\xi \, m'(\xi)| \le A \qquad (\xi \ne 0) , $$ {#eq:hml-line-condition}
vì khi đó tích phân không quá $A \log 2$.

::: example ex:hml-marcinkiewicz (Bốn ký hiệu trên đường thẳng)
1. *Các dấu.* Cho $m = \varepsilon_j$ với $2^j \le |\xi| < 2^{j+1}$, với các $\varepsilon_j \in \{1, -1\}$ bất kỳ. Biến phân trên một quãng tám đóng không quá $2$, do bước nhảy ở đầu mút của nó. Vậy mọi ký hiệu này có chuẩn dưới cùng một hằng số $C_p$.
2. *Các lũy thừa ảo.* Cho $m(\xi) = |\xi|^{is}$ với $s \in \mathbb{R}$. Khi đó $|m| = 1$ và $|\xi m'(\xi)| = |s|$. Vậy chuẩn không quá $C_p (1 + |s|)$.
3. *Các phép cắt trơn.* Cho $m(\xi) = \frac{1}{1 + \xi^2}$. Biến phân trên $\mathbb{R}$ là $2$, nên @prop:hml-bounded-variation là đủ.
4. *Một hàm chirp.* Cho $m(\xi) = e^{i\xi^2}$. Khi đó $|\xi m'(\xi)| = 2\xi^2$, và hàm này không bị chặn. Định lý không nói gì, và theo @prop:hml-chirp ký hiệu không phải là một nhân tử với $p \ne 2$.
:::

Điều kiện này không phải là điều kiện cần: ký hiệu $e^{i|\xi|}$ của @ex:hml-wave không thỏa mãn nó. Nhưng cũng như chuẩn, nó bất biến qua các phép co giãn. Một cận cho $|m|$ và $|m'|$ thì không bất biến, và không đủ. Theo quy tắc 4 nó sẽ cho cùng một cận với mọi hàm trơn $m$ có $|m| \le 1$ và $m'$ bị chặn. Vậy cận đó đúng với $\chi(\xi / R) e^{i\xi^2}$, với một phép cắt trơn $0 \le \chi \le 1$, $\chi(0) = 1$. Với $p \ne 2$, quy tắc 5 khi $R \to \infty$ mâu thuẫn với @prop:hml-chirp.

::: check chk:hml-marcinkiewicz
1. Hàm $m(\xi) = \sin(\log |\xi|)$ có thỏa mãn điều kiện của định lý không? Còn hàm $m(\xi) = \sin \xi$?
2. Chứng minh dùng ở đâu việc số các điểm $t_{j,i}$ không xuất hiện trong cận?
3. Với những $a \in \mathbb{R}$ nào thì hàm $m(\xi) = |\xi|^a$ với $|\xi| \le 1$, $m(\xi) = 1$ với $|\xi| > 1$, thỏa mãn điều kiện?
:::
