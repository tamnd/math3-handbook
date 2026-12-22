---
title: "Bất đẳng thức của John và Nirenberg"
source: content/N13-harmonic-analysis/07-bmo/03-hbm-john-nirenberg.md
source_hash: "cf743d7a"
translator: agent
reviewed_by: ""
---

Nếu trung bình của $|f - f_Q|$ trên $Q$ không quá $1$, bất đẳng thức Markov chặn phần của $Q$ có $|f - f_Q| > \alpha$ bởi $\frac1\alpha |Q|$. Nhưng một hàm của BMO còn thỏa mãn một cận như vậy trên mọi hình lập phương bên trong $Q$. Vì thế phần này giảm theo hàm mũ, như với lôgarit trong @eq:hbm-log-levels.

Với một hình lập phương $Q$, các con của nó là $2^n$ hình lập phương cạnh $\frac12 \ell(Q)$ mà ta chia nó thành. Gọi $\mathcal{D}(Q)$ là họ gồm $Q$, các con của nó, các con của chúng, và cứ thế tiếp tục. Nếu $Q$ là một hình lập phương nhị phân, đây là các hình lập phương nhị phân nằm trong $Q$.

::: theorem thm:hbm-john-nirenberg (Bất đẳng thức John-Nirenberg) {lean="none: the dyadic case is new and can go to the Lean file of the volume; Mathlib has no BMO"}
Cho $Q$ là một hình lập phương, cho $f \in L^1(Q)$, và cho $A > 0$ là một số có $\frac{1}{|R|} \int_R |f - f_R| \, dx \le A$ với mọi $R \in \mathcal{D}(Q)$. Khi đó với mọi $\alpha > 0$
$$ |\{ x \in Q : |f(x) - f_Q| > \alpha \}| \le e \, \exp\Big( - \frac{\alpha}{2^n e A} \Big) \, |Q| . $$ {#eq:hbm-john-nirenberg}
Nói riêng, ta có thể lấy $A = \lVert f \rVert_{\mathrm{BMO}}$ với mọi hình lập phương $Q$, và $A = \lVert f \rVert_{\mathrm{BMO}_d}$ với mọi hình lập phương nhị phân $Q$, nếu các số này hữu hạn và khác $0$.
:::

Đây là **bất đẳng thức John-Nirenberg**. Ý tưởng là chọn các hình lập phương dừng nhiều lần liên tiếp. Cho $A = 1$. Đi xuống từ $Q$ cho đến khi trung bình của $|f - f_Q|$ lớn hơn $e$. Các hình lập phương dừng $Q_j$ chiếm không quá tỉ phần $\frac1e$ của $Q$, và từ $Q$ đến $Q_j$ trung bình của $f$ dời đi không quá $2^n e$. Trong mỗi $Q_j$ bài toán bắt đầu lại (@fig:hbm-john-nirenberg). Vậy với mỗi bước có độ dài $2^n e$ theo $\alpha$ ta mất thừa số $\frac1e$.

::: figure fig:hbm-john-nirenberg {fig=n13-hbm-john-nirenberg width=0.95}
Hai thế hệ đầu tiên của các hình lập phương dừng trong hình vuông đơn vị $Q$. Hàm là một bội của $\log |x - p| + \log |x - q|$ với $A = 1$. Để dễ nhìn hơn, độ cao là $1.4$ thay cho $e$, nên mỗi thế hệ chiếm không quá tỉ phần $\frac{1}{1.4}$ của thế hệ trước. Trái: các hình $Q_j$ trong $Q$. Phải: các hình của thế hệ thứ hai trong các hình $Q_j$.
:::

::: proof
Chia $f$ cho $A$. Vậy ta có thể giả sử $A = 1$. Với $\alpha \ge 0$ gọi $F(\alpha)$ là cận trên đúng của $|R|^{-1} \, |\{ x \in R : |f(x) - f_R| > \alpha \}|$ trên $R \in \mathcal{D}(Q)$. Khi đó $F(\alpha) \le 1$. Ta chứng minh rằng
$$ F(\alpha) \le \frac1e \, F(\alpha - 2^n e) \qquad (\alpha \ge 2^n e) . $$ {#eq:hbm-jn-step}

*Các hình lập phương dừng.* Cố định $R \in \mathcal{D}(Q)$. Gọi $R_1, R_2, \dots$ là các hình lập phương tối đại trong $\mathcal{D}(R)$ mà trên đó trung bình của $|f - f_R|$ lớn hơn $e$. Chúng rời nhau sai khác các tập có độ đo không. Hình $R$ không nằm trong số đó, vì trung bình của nó không quá $1$. Vậy cha của $R_j$ cũng nằm trong $\mathcal{D}(R)$, và trung bình của cha không quá $e$. Do đó trung bình của $|f - f_R|$ trên $R_j$ lớn hơn $e$ và không quá $2^n e$. Cận thứ nhất cho
$$ \sum_j |R_j| \le \frac1e \int_R |f - f_R| \, dx \le \frac1e |R| . $$ {#eq:hbm-jn-measure}
Cận thứ hai cho $|f_{R_j} - f_R| \le 2^n e$. Như trong @eq:hmx-stopping-outside, $|f - f_R| \le e$ hầu khắp nơi trên $R$ ở ngoài các hình $R_j$.

*Bước.* Cho $\alpha \ge 2^n e$. Vì $\alpha \ge e$, hầu hết mọi $x \in R$ có $|f(x) - f_R| > \alpha$ nằm trong một $R_j$ nào đó. Ở đó $|f(x) - f_{R_j}| > \alpha - 2^n e$. Vì $R_j \in \mathcal{D}(Q)$, điều này đúng trên một phần của $R_j$ có độ đo không quá $F(\alpha - 2^n e) |R_j|$. Tổng theo $j$ và @eq:hbm-jn-measure cho
$$ |\{ x \in R : |f(x) - f_R| > \alpha \}| \le F(\alpha - 2^n e) \sum_j |R_j| \le \frac1e \, F(\alpha - 2^n e) \, |R| . $$
Chia cho $|R|$ và lấy cận trên đúng theo $R$.

*Kết thúc.* Cho $\alpha > 0$, và gọi $k \ge 0$ là phần nguyên của $\frac{\alpha}{2^n e}$. Ta dùng @eq:hbm-jn-step $k$ lần rồi dùng $F \le 1$. Vì $k > \frac{\alpha}{2^n e} - 1$, ta được $F(\alpha) \le e^{-k} \le e \, \exp(-\frac{\alpha}{2^n e})$. Với $R = Q$ đây là khẳng định.
:::

Vì sao lấy độ cao $e$? Với một độ cao $s > 1$ chứng minh cho tốc độ giảm $\frac{\log s}{2^n s}$, và tốc độ này lớn nhất với $s = e$.

## Mọi số mũ đều tương đương

::: corollary cor:hbm-lp-norms (Các số mũ và các hàm mũ) {lean="none: new; Mathlib has no BMO"}
Cho $f \in \mathrm{BMO}(\mathbb{R}^n)$.

1. Với $1 \le p < \infty$ và $C_p = 2^n e \, (e \, \Gamma(p + 1))^{1/p}$
$$ \lVert f \rVert_{\mathrm{BMO}} \le \sup_Q \Big( \frac{1}{|Q|} \int_Q |f - f_Q|^p \, dx \Big)^{1/p} \le C_p \, \lVert f \rVert_{\mathrm{BMO}} . $$ {#eq:hbm-lp-norms}
2. Cho $\lVert f \rVert_{\mathrm{BMO}} > 0$. Với $0 < c < \frac{1}{2^n e \lVert f \rVert_{\mathrm{BMO}}}$ và mỗi hình lập phương $Q$, với $a = 2^n e \, c \, \lVert f \rVert_{\mathrm{BMO}} < 1$,
$$ \frac{1}{|Q|} \int_Q e^{c |f - f_Q|} \, dx \le 1 + \frac{e a}{1 - a} . $$ {#eq:hbm-exponential}
Vậy $e^{c|f|}$ khả tích trên mỗi hình lập phương.
:::

::: proof
Cho $\lVert f \rVert_{\mathrm{BMO}} > 0$, đặt $b = 2^n e \lVert f \rVert_{\mathrm{BMO}}$, và gọi $d(\alpha)$ là tỉ phần của $Q$ mà trên đó $|f - f_Q| > \alpha$. Theo @eq:hmx-layer-cake và @thm:hbm-john-nirenberg
$$ \frac{1}{|Q|} \int_Q |f - f_Q|^p \, dx = \int_0^\infty p \alpha^{p-1} d(\alpha) \, d\alpha \le e \int_0^\infty p \alpha^{p-1} e^{-\alpha/b} \, d\alpha = e \, \Gamma(p + 1) \, b^p . $$
Đây là nửa bên phải của phần 1. Nửa bên trái là bất đẳng thức Hölder. Tương tự, với $t = e^{c \alpha} - 1$, trung bình của $e^{c|f - f_Q|} - 1$ là
$$ \int_0^\infty c \, e^{c \alpha} d(\alpha) \, d\alpha \le e c \int_0^\infty e^{(c - 1/b) \alpha} \, d\alpha = \frac{e c}{1/b - c} = \frac{e a}{1 - a} . $$
Cuối cùng $e^{c|f|} \le e^{c|f_Q|} e^{c|f - f_Q|}$.
:::

Chiều đảo của phần 2 cũng đúng. Nếu các trung bình của $e^{c|f - f_Q|}$ có cùng một cận $K$ với một $c > 0$ nào đó, thì $c \, |f - f_Q| \le e^{c|f - f_Q|}$ cho $\lVert f \rVert_{\mathrm{BMO}} \le \frac Kc$. Lôgarit cho thấy rằng không thể có cận nào tốt hơn một cận hàm mũ. Trong N11, Mục 7.7, cùng cách chọn hình lập phương này cho một cận giống như @eq:hbm-exponential cho một bước trong chứng minh bất đẳng thức Harnack.

Cận này gần với các tỉ phần thật đến mức nào? @fig:hbm-decay so sánh nó với ba hàm.

::: figure fig:hbm-decay {fig=n13-hbm-decay width=0.95}
Tỉ phần của $[0, 1)$ mà trên đó $|f - f_Q| > \alpha$, theo thang lôgarit, với $Q = [0, 1)$ và ba hàm có $\lVert f \rVert_{\mathrm{BMO}_d} = 1$ trên $\mathcal{D}(Q)$. Hàm thứ nhất là một bội của $\log x$. Hàm thứ hai là một bội của biến đổi Hilbert tuần hoàn của một hàm có các giá trị ngẫu nhiên $1$ và $-1$ trên $64$ khoảng bằng nhau. Hàm thứ ba là một bội của một tổng ngẫu nhiên các hàm Haar. Đường thẳng là cận @eq:hbm-john-nirenberg.
:::

Với $f = \log x$ trên $(0, 1)$ ta có thể lấy $A = \frac2e$. Đây là dao động trung bình trên các khoảng $(0, 2^{-j})$. Trên mỗi khoảng khác của $\mathcal{D}(Q)$ hàm biến thiên không quá $\log 2$, nên dao động trung bình của nó không quá $\frac12 \log 2 < \frac2e$. Cận giảm với tốc độ $\frac{1}{2eA} = \frac14$, còn tốc độ thật là $1$.

::: check chk:hbm-john-nirenberg
1. Cho $n = 1$ và $\lVert f \rVert_{\mathrm{BMO}} = 1$. Với những $\alpha$ nào thì @eq:hbm-john-nirenberg cho ta biết một điều gì đó?
2. Chứng minh dùng cận của dao động trung bình trên các hình lập phương nhỏ ở đâu?
3. Tính trung bình của $|\log x + 1|^2$ trên $(0, 1)$, và so sánh nó với $(\frac2e)^2$.
:::
