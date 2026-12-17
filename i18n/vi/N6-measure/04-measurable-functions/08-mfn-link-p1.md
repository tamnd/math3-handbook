---
title: "Liên kết: biến ngẫu nhiên và luật của chúng"
source: content/N6-measure/04-measurable-functions/08-mfn-link-p1.md
source_hash: "1bdd19c1"
translator: agent
reviewed_by: ""
---

P1 đã xây dựng xác suất dựa trên biến ngẫu nhiên, luật của chúng và hàm phân phối của chúng. Mục này đọc ba ý tưởng đó bằng ngôn ngữ của chương này. Các chương sau không phụ thuộc vào nó.

## Biến ngẫu nhiên trong ngôn ngữ độ đo {#sec:mfn-probability link=P1}

### Biến ngẫu nhiên là hàm đo được

Một [[random-variable|biến ngẫu nhiên]] (@def:random-variable) trên một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$ là một ánh xạ đo được $X : \Omega \to \mathbb{R}$ theo nghĩa của @def:mfn-measurable, với $\mathcal{F}$ trên $\Omega$ và các tập Borel trên $\mathbb{R}$. P1 đã chứng minh rằng các nửa đường thẳng là đủ, @prop:rv-halflines. Đây là @prop:mfn-test-sets với các tập $\{X \le x\}$ thay cho các tập $\{f > t\}$.

Các định lý của chương này khi đó cho P1 các quy tắc làm việc của nó. Nếu $X$ và $Y$ là biến ngẫu nhiên thì $X + Y$, $XY$, $\max(X, Y)$ và $g(X)$ với mỗi hàm Borel $g$ cũng vậy, theo @thm:mfn-operations và @prop:mfn-composition. Nếu $X_1, X_2, \dots$ là biến ngẫu nhiên thì $\sup_n X_n$ và $\limsup_n X_n$ là biến ngẫu nhiên có giá trị trong $\overline{\mathbb{R}}$ (@thm:mfn-limits). Tập mà trên đó dãy hội tụ là một biến cố (@exr:mfn-convergence-set), nên xác suất trong định nghĩa [[almost-sure-convergence|hội tụ hầu chắc chắn]] (@def:almost-sure-convergence) có nghĩa.

### Luật là độ đo ảnh

[[distribution|Luật]] của $X$ là $\mu_X(B) = \mathbb{P}(X \in B)$ (@def:distribution). Vì $\{X \in B\} = X^{-1}(B)$,
$$ \mu_X = X_*\mathbb{P} , $$
là ảnh của $\mathbb{P}$ qua $X$. Theo @prop:mfn-image-measure nó là một xác suất trên các tập Borel của $\mathbb{R}$. Theo cùng mệnh đề đó, luật của $g(X)$ với một hàm Borel $g$ là
$$ \mu_{g(X)} = (g \circ X)_*\mathbb{P} = g_*\mu_X . $$
Vậy luật của $g(X)$ chỉ phụ thuộc vào $g$ và luật của $X$, chứ không phụ thuộc vào không gian $\Omega$. Chẳng hạn, cho $U$ phân phối đều trên $[0, 1]$, nên $\mu_U = m$ trên $[0, 1]$. Luật của $U^2$ là ảnh của $m$ qua $x \mapsto x^2$. Đây là độ đo $\nu$ của @fig:mfn-image, với [[density|mật độ]] $\frac{1}{2\sqrt{y}}$ trên $(0, 1]$ (@def:density).

[[distribution-function|Hàm phân phối]] của $X$ là $F_X(x) = \mu_X((-\infty, x])$ (@def:distribution-function). Vậy nó là hàm phân phối của độ đo $\mu_X$, theo nghĩa của Chương 3. Hàm phân phối $\lambda_X$ của @sec:mfn-image là đuôi của $|X|$:
$$ \lambda_X(t) = \mathbb{P}(|X| > t) = 1 - F_{|X|}(t) . $$
Phép biến đổi ngược của P1 (@thm:inverse-transform) là khẳng định $G_*m = \mu_F$ của @sec:mfn-image: hàm phân vị $G$ mang luật đều trên $(0, 1)$ tới luật có hàm phân phối $F$.

### Hội tụ hầu chắc chắn gần như đều

Một không gian xác suất có độ đo hữu hạn, nên định lý Egorov áp dụng được cho nó. Nếu $X_n \to X$ hầu chắc chắn thì với mỗi $\varepsilon > 0$ có một biến cố $A$ với $\mathbb{P}(A) > 1 - \varepsilon$ mà trên đó $X_n \to X$ đều. Khi đó với mỗi $\delta > 0$ có một $N$ với $|X_n - X| < \delta$ trên $A$ với mọi $n \ge N$, nên $\mathbb{P}(|X_n - X| \ge \delta) \le \varepsilon$ với $n \ge N$. Điều này chứng minh lại rằng hội tụ hầu chắc chắn kéo theo hội tụ theo xác suất (@prop:as-implies-probability). Dãy máy chữ của @ex:lln-typewriter không hội tụ tại điểm nào, nên định lý Egorov không nói gì về nó.

::: check chk:mfn-link-p1
1. Cho $U$ phân phối đều trên $[0, 1]$ và $X = 2U$. Viết luật của $X$ dưới dạng một độ đo ảnh và tìm $\mu_X([0, 1])$.
2. Cho $X$ nhận các giá trị $1$ và $-1$, mỗi giá trị với xác suất $\frac12$. Tìm luật của $X^2$.
:::
