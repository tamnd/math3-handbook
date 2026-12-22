---
title: "Một quy luật chính xác"
source: content/N13-harmonic-analysis/03-hilbert-transform/04-hht-stein-weiss.md
source_hash: "0334fd30"
translator: agent
reviewed_by: ""
---

Với một khối $E$ có độ dài $1$ ta có thể giải chính xác $|H 1_E(x)| > \alpha$. Với $k = e^{\pi \alpha}$ điều kiện là $|x| > k |x - 1|$ hoặc $|x| < \frac1k |x - 1|$. Tập thứ nhất là khoảng từ $\frac{k}{k + 1}$ đến $\frac{k}{k - 1}$, có độ dài $\frac{2k}{k^2 - 1} = \frac{1}{\sinh \pi \alpha}$. Tập thứ hai là ảnh gương của nó qua $\frac12$. Vậy độ đo là $\frac{2}{\sinh \pi \alpha}$. Stein và Weiss phát hiện rằng mỗi tập có độ đo $1$ đều cho cùng con số đó.

::: theorem thm:hht-stein-weiss (Stein-Weiss) {lean="none: Mathlib has no Hilbert transform"}
Cho $E \subseteq \mathbb{R}$ là một tập đo được có độ đo hữu hạn, và cho $\alpha > 0$. Khi đó
$$ |\{ x : |H 1_E(x)| > \alpha \}| = \frac{2 |E|}{\sinh \pi \alpha} . $$ {#eq:hht-stein-weiss}
:::

@fig:hht-stein-weiss so sánh ba tập. Với một hợp hữu hạn các khoảng, tập này được cho bởi các nghiệm của hai đa thức. Chỉ có tổng các nghiệm là quan trọng, và ta đọc nó từ các hệ số.

::: proof
*Bước 1: các hợp hữu hạn.* Cho $E$ là hợp của các khoảng $(a_i, b_i)$, $1 \le i \le n$, với $a_1 < b_1 < a_2 < \dots < b_n$. Khi đó $H 1_E = \frac1\pi \log |R|$ với
$$ R(x) = \prod_{i=1}^n \frac{x - a_i}{x - b_i} = 1 + \sum_{i=1}^n \frac{c_i}{x - b_i} , \qquad c_i = (b_i - a_i) \prod_{j \ne i} \frac{b_i - a_j}{b_i - b_j} . $$ {#eq:hht-rational}
Trong mỗi thừa số với $j \ne i$ hai hiệu có cùng dấu, nên $c_i > 0$. Do đó $R$ giảm trên mỗi khoảng giữa các cực điểm, và $R \to 1$ khi $x \to \pm \infty$. Đặt $k = e^{\pi \alpha} > 1$.

*Tập $R > k$.* Đặt $b_{n+1} = \infty$. Trên $(b_i, b_{i+1})$ hàm $R$ giảm từ $\infty$ xuống $-\infty$, hoặc xuống $1$ với $i = n$. Trên $(-\infty, b_1)$ nó nhỏ hơn $1$. Vậy $\{R > k\}$ là hợp của các khoảng $(b_i, r_i)$, trong đó $r_i$ là nghiệm duy nhất của $R = k$ trong $(b_i, b_{i+1})$. Các số $r_i$, gồm $n$ số, là tất cả các nghiệm của đa thức
$$ k \prod_i (x - b_i) - \prod_i (x - a_i) = (k - 1) x^n - \Big( k \sum_i b_i - \sum_i a_i \Big) x^{n-1} + \cdots . $$
Vậy $\sum r_i = \frac{1}{k-1} \big( k \sum b_i - \sum a_i \big)$, và
$$ |\{ R > k \}| = \sum_i (r_i - b_i) = \frac{1}{k - 1} \sum_i (b_i - a_i) = \frac{|E|}{k - 1} . $$ {#eq:hht-outside}

*Tập $R < -k$.* Đặt $b_0 = -\infty$. Tương tự, tập này là hợp của các khoảng $(s_i, b_i)$, trong đó $s_i$ là nghiệm duy nhất của $R = -k$ trong $(b_{i-1}, b_i)$. Các $s_i$ là các nghiệm của $k \prod (x - b_i) + \prod (x - a_i)$. Vậy $\sum s_i = \frac{1}{k + 1} \big( k \sum b_i + \sum a_i \big)$, và $|\{ R < -k \}| = \frac{|E|}{k + 1}$.

Gộp lại, $|\{ H 1_E > \alpha \}| = |E| \big( \frac{1}{k-1} + \frac{1}{k+1} \big) = \frac{|E|}{\sinh \pi \alpha}$. Theo @eq:hht-symmetry tập $\{ H 1_E < -\alpha \}$ là ảnh gương của $\{ H 1_{-E} > \alpha \}$, và $|-E| = |E|$. Vậy nó có cùng độ đo.

*Bước 2: mọi tập.* Cho $|E| < \infty$ và $n \ge 1$. Theo @exr:omeas-finite-union có một hợp hữu hạn $E_n$ các khoảng với $|E \mathbin{\triangle} E_n| \le \frac1n$. Ta có thể thay đổi hữu hạn điểm để $E_n$ có dạng của Bước 1. Hàm $u_n = 1_E - 1_{E_n}$ thỏa mãn $\lVert H u_n \rVert_2^2 = \lVert u_n \rVert_2^2 \le \frac1n$. Với $0 < \delta < \alpha$ bất đẳng thức tam giác cho
$$ |\{ |H 1_{E_n}| > \alpha + \delta \}| - \frac{1}{n \delta^2} \le |\{ |H 1_E| > \alpha \}| \le |\{ |H 1_{E_n}| > \alpha - \delta \}| + \frac{1}{n \delta^2} , $$
vì $|\{ |H u_n| > \delta \}| \le \frac{1}{n \delta^2}$. Ta thay quy luật cho $E_n$ vào và cho $n \to \infty$, với $|E_n| \to |E|$. Vậy độ đo nằm giữa $\frac{2 |E|}{\sinh \pi (\alpha + \delta)}$ và $\frac{2 |E|}{\sinh \pi (\alpha - \delta)}$. Bây giờ cho $\delta \to 0$.
:::

::: example ex:hht-law (Một khoảng có độ dài 1)
Độ đo là $\frac{2}{\sinh (\pi / 2)} = 0.86907$ với $\alpha = \frac12$ và $\frac{2}{\sinh \pi} = 0.17318$ với $\alpha = 1$. Với $E = [0, 1] \cup [2, 3]$ và $\alpha = \frac12$ nó là $2 \cdot 0.86907 = 1.73815$, như với một khoảng có độ dài $2$. Hàm $R$ âm ở trong $E$ và dương ở ngoài. Vì thế, theo chứng minh, phần ở trong $E$ có độ đo $\frac{2|E|}{e^{\pi \alpha} + 1}$, và phần ở ngoài có độ đo $\frac{2|E|}{e^{\pi \alpha} - 1}$. Ảnh gương cho cùng cách chia đó với $H 1_E < -\alpha$.
:::

::: figure fig:hht-stein-weiss {fig=n13-hht-stein-weiss width=0.95}
Ba tập $E$ có độ đo $1$ (thanh mảnh) với một, ba và tám khoảng, và dưới mỗi tập là tập mà trên đó $|H 1_E| > \frac12$ (thanh đậm). Quanh mỗi đầu mút của $E$ có một thanh đậm. Tổng độ dài của các thanh đậm là $0.86907$ ở mỗi hàng.
:::

## Các hệ quả

Theo @eq:hmx-power, quy luật này cho mọi chuẩn của $H 1_E$ (@exr:hht-growth). Nó cũng là một cận kiểu yếu hạn chế $(q, q)$ với mỗi $q \ge 1$, vì $\alpha^q / \sinh \pi \alpha$ bị chặn với $\alpha > 0$:
$$ \lVert H 1_E \rVert_{q, \infty} \le C_q |E|^{1/q} , \qquad C_q = \sup_{\alpha > 0} \alpha \Big( \frac{2}{\sinh \pi \alpha} \Big)^{1/q} . $$ {#eq:hht-restricted}
Cho $1 < p < \infty$, và chọn $q_0$ và $q_1$ với $1 < q_0 < p < q_1 < \infty$. Khi đó @thm:hip-restricted cho $\lVert Hf \rVert_p \le C \lVert f \rVert_p$ với $f \in S(\mathbb{R})$. Đây là chứng minh thứ ba của @thm:hht-riesz. Nó chỉ dùng các hàm chỉ thị.

Quy luật này trả lời câu hỏi về hàm mũ đối với các hàm chỉ thị. Cho $0 < |E| < \infty$, $c > 0$ và cho $B$ là một tập bị chặn. Như trong @eq:hmx-power,
$$ \int_B e^{c |H 1_E|} \, dx = |B| + c \int_0^\infty e^{c \alpha} \, |\{ x \in B : |H 1_E(x)| > \alpha \}| \, d\alpha \le |B| + c \int_0^\infty e^{c \alpha} \min \Big( |B| , \frac{2 |E|}{\sinh \pi \alpha} \Big) \, d\alpha . $$
Tích phân cuối hữu hạn với $c < \pi$. Với một khối và $c = \pi$, vế trái vô hạn nếu $B$ chứa một đầu mút của khối ở phần trong của nó.

::: check chk:hht-stein-weiss
1. Với $\alpha$ nào thì độ đo trong @eq:hht-stein-weiss bằng $|E|$?
2. Cho $E$ và $F$ là hai tập rời nhau có độ đo $1$. Độ đo của $\{ |H 1_E + H 1_F| > \alpha \}$ là bao nhiêu?
3. Vì sao quy luật này không đúng cho $|H(2 \cdot 1_E)|$ ở cùng dạng đó? Khi đó quy luật là gì?
:::
