---
title: "Liên kết: giới hạn của các kỳ vọng"
source: content/N6-measure/06-convergence-theorems/08-mct-link-p1.md
source_hash: "9bd924bb"
translator: agent
reviewed_by: ""
---

P1 đã dùng nhiều giới hạn của các kỳ vọng và chỉ chứng minh một số trong đó cho các biến rời rạc. Mục này chứng minh chúng trong trường hợp tổng quát bằng các định lý của chương này. Các chương sau không phụ thuộc vào mục này.

## Các định lý hội tụ cho kỳ vọng {#sec:mct-probability link=P1}

### Ba định lý trong ngôn ngữ của P1

Kỳ vọng của P1 (@def:expectation-general) là tích phân trên một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$, nên chương này áp dụng cho nó với $\mu = \mathbb{P}$. Cho $X_1, X_2, \dots$ và $X$ là các biến ngẫu nhiên với $X_n \to X$ hầu chắc chắn.

- Nếu $0 \le X_1 \le X_2 \le \cdots$, thì $\mathbb{E}[X_n] \to \mathbb{E}[X]$ trong $[0, \infty]$ (@thm:mct-monotone).
- Nếu $X_n \ge 0$, thì $\mathbb{E}[X] \le \liminf_n \mathbb{E}[X_n]$ (@thm:mct-fatou).
- Nếu $|X_n| \le Y$ với $\mathbb{E}[Y] < \infty$, thì $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@thm:mct-dominated).

Vì $\mathbb{P}(\Omega) = 1$, một hằng số là khả tích. Vậy các biến bị chặn không cần gì thêm: nếu $|X_n| \le c$ với mọi $n$, thì $\mathbb{E}[X_n] \to \mathbb{E}[X]$ (@cor:mct-bounded). Và định lý Vitali (@thm:mct-vitali) áp dụng được mà không cần điều kiện nào trên không gian. Chẳng hạn, nếu $\mathbb{E}[X_n^2] \le C$ với mọi $n$, thì các $X_n$ khả tích đều, và $\mathbb{E}[X_n] \to \mathbb{E}[X]$.

### Công thức đuôi

Với một biến ngẫu nhiên $N$ nhận giá trị trong $\{0, 1, 2, \dots\}$, mỗi giá trị $k$ là số các $i \ge 1$ với $i \le k$. Vậy $N = \sum_{i \ge 1} \mathbf{1}_{\{N \ge i\}}$, và @prop:mct-series cho phần 1 của @prop:tail-formula trong một dòng:
$$ \mathbb{E}[N] = \sum_{i=1}^{\infty} \mathbb{P}(N \ge i) . $$

### Đẳng thức Wald trong trường hợp tổng quát

P1 đã chứng minh đẳng thức Wald (@thm:wald-identity) cho các số hạng rời rạc, và phát biểu dạng của Wald với một thời điểm dừng. Đây là một chứng minh cho cả hai mà không cần điều kiện nào trên luật của các số hạng.

::: example ex:mct-wald
Cho $X_1, X_2, \dots$ độc lập cùng một luật và $\mathbb{E}[|X_1|] < \infty$, với trung bình $m = \mathbb{E}[X_1]$. Cho $N$ nhận giá trị trong $\{0, 1, 2, \dots\}$ với $\mathbb{E}[N] < \infty$. Giả sử, với mỗi $i$, biến cố $\{N \ge i\}$ độc lập với $X_i$. Điều này đúng nếu $N$ độc lập với dãy, và cũng đúng nếu $N$ là một thời điểm dừng, vì khi đó $\{N \ge i\}$ được quyết định bởi $X_1, \dots, X_{i-1}$. Cho
$$ S = X_1 + \cdots + X_N = \sum_{i=1}^{\infty} X_i \mathbf{1}_{\{N \ge i\}} . $$
Với mỗi $\omega$, mọi số hạng sau $N(\omega)$ số hạng đầu đều bằng không. Trước hết lấy giá trị tuyệt đối. Cho $T = \sum_i |X_i| \mathbf{1}_{\{N \ge i\}}$. Theo @prop:mct-series, tính độc lập (@thm:expectation-product-independent) và công thức đuôi,
$$ \mathbb{E}[T] = \sum_{i=1}^{\infty} \mathbb{E}[|X_i|] \, \mathbb{P}(N \ge i) = \mathbb{E}[|X_1|] \, \mathbb{E}[N] < \infty . $$
Vậy $T$ là một hàm bao khả tích của các tổng riêng $\sum_{i \le n} X_i \mathbf{1}_{\{N \ge i\}}$, các tổng này dần tới $S$. Theo @thm:mct-dominated, hoặc trực tiếp theo @cor:mct-series-signed,
$$ \mathbb{E}[S] = \sum_{i=1}^{\infty} \mathbb{E}[X_i] \, \mathbb{P}(N \ge i) = m \, \mathbb{E}[N] . $$
:::

Điều này hoàn tất chứng minh mà P1 để lại cho @exr:ce-wald-proof, không cần chặn trên của $N$ và không cần điều kiện về dấu của các $X_i$.

### Quy tắc tháp cho một điều kiện rời rạc

Chứng minh của @thm:wald-identity cũng dùng quy tắc tháp (@thm:tower-rule) cho một $N$ rời rạc và một tổng $S$ không nhất thiết rời rạc. Với tích phân tổng quát, điều này chỉ là thêm một chuỗi. Cho $N$ nhận các giá trị $n$ với $\mathbb{P}(N = n) > 0$, và cho $\mathbb{E}[|S|] < \infty$. Các biến cố $\{N = n\}$ rời nhau với hợp là $\Omega$, nên $S = \sum_n S \mathbf{1}_{\{N = n\}}$, và $\sum_n \mathbb{E}[|S| \mathbf{1}_{\{N = n\}}] = \mathbb{E}[|S|] < \infty$. Theo @cor:mct-series-signed,
$$ \mathbb{E}[S] = \sum_n \mathbb{E}[S \mathbf{1}_{\{N = n\}}] = \sum_n \mathbb{E}[S \mid N = n] \, \mathbb{P}(N = n) , $$
trong đó $\mathbb{E}[S \mid N = n] = \mathbb{E}[S \mathbf{1}_{\{N = n\}}] / \mathbb{P}(N = n)$. Đây là quy tắc tháp.

::: check chk:mct-link-p1
1. Cho $X_n = X \mathbf{1}_{\{|X| \le n\}}$ với một $X$ khả tích. Định lý nào cho $\mathbb{E}[X_n] \to \mathbb{E}[X]$?
2. Gieo một con xúc xắc cân đối cho tới khi được mặt 6 lần đầu tiên. Dùng @ex:mct-wald để tìm trung bình của tổng các lần gieo.
3. Vì sao phản ví dụ của P1, trong đó $N$ đọc $X_2$ để quyết định có dừng sau $X_1$ hay không, không thỏa điều kiện của @ex:mct-wald?
:::
