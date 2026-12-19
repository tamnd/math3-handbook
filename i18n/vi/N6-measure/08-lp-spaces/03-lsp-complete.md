---
title: "Tính đầy đủ"
source: content/N6-measure/08-lp-spaces/03-lsp-complete.md
source_hash: "904bbe8f"
translator: agent
reviewed_by: ""
---

N3 đã chỉ ra rằng các hàm liên tục trên $[0, 1]$ không đầy đủ với khoảng cách $\int |f - g|$ (@prop:cmpl-l1-incomplete). Các dãy Cauchy của chúng cần những giới hạn không liên tục, và tích phân Lebesgue cung cấp các giới hạn đó. Ý tưởng của chứng minh là chuyển sang một dãy con hội tụ nhanh, và chặn mọi số hạng của nó bằng một hàm.

## Một dãy Cauchy nhanh

Cho $h_1, h_2, \dots$ là các hàm trong $L^1$ với $\lVert h_{k+1} - h_k \rVert_1 \le 2^{-k}$. Khi đó $h_k = h_1 + \sum_{j < k} (h_{j+1} - h_j)$, và mọi $|h_k|$ nằm dưới hàm bao
$$ G = |h_1| + \sum_{j=1}^{\infty} |h_{j+1} - h_j| . $$ {#eq:lsp-envelope}
Theo @prop:mct-series, $\int G \le \int |h_1| + \sum_j 2^{-j} < \infty$. Vậy $G$ hữu hạn hầu khắp nơi, và tại nơi nó hữu hạn chuỗi hội tụ tuyệt đối. @fig:lsp-fast-cauchy cho thấy một dãy như vậy.

::: figure fig:lsp-fast-cauchy {fig=n6-lsp-fast-cauchy width=0.95}
Trái: các hàm bậc thang $h_1, \dots, h_4$, trong đó $h_{k+1} - h_k = \pm \mathbf{1}_{I_k}$ với các khoảng $|I_k| = 2^{-k-1}$, với dấu đan xen. Mỗi bước làm $h_k$ thay đổi $1$ trên một khoảng ngắn hơn. Phải: hàm bao $G_4 = |h_1| + \sum_{j < 4} |h_{j+1} - h_j|$ (nét đứt) nằm trên $|h_4|$.
:::

## Định lý Riesz-Fischer

::: theorem thm:lsp-riesz-fischer (Định lý Riesz-Fischer)
Cho $1 \le p \le \infty$. Khi đó $L^p(\mu)$ đầy đủ, nên nó là một không gian Banach (@def:nsp-banach-space). Nếu $\lVert f_n - f \rVert_p \to 0$, thì một dãy con của $(f_n)$ hội tụ về $f$ hầu khắp nơi.
:::

::: proof
Cho $p < \infty$, và cho $(f_n)$ là một dãy Cauchy trong $L^p$. Chọn $n_1 < n_2 < \cdots$ với $\lVert f_m - f_n \rVert_p \le 2^{-k}$ khi $m, n \ge n_k$, và đặt $h_k = f_{n_k}$. Cho $G$ như trong @eq:lsp-envelope, và cho $G_K = |h_1| + \sum_{j < K} |h_{j+1} - h_j|$ là các tổng riêng của nó, như trong @fig:lsp-fast-cauchy. Theo bất đẳng thức Minkowski, $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + 1$. Vì $G_K^p \uparrow G^p$, định lý hội tụ đơn điệu cho $\lVert G \rVert_p \le \lVert h_1 \rVert_p + 1 < \infty$. Vậy $G < \infty$ hầu khắp nơi.

Tại nơi $G$ hữu hạn, chuỗi $h_1 + \sum_j (h_{j+1} - h_j)$ hội tụ tuyệt đối, nên $h_k(x)$ có một giới hạn $f(x)$. Đặt $f = 0$ trên tập không nơi $G = \infty$. Khi đó $f$ đo được (@thm:mfn-limits), và $|f| \le G$ vì mỗi $|h_k| \le G$. Vậy $f \in L^p$, và $|h_k - f|^p \le (2G)^p$, một hàm khả tích. Theo định lý hội tụ bị trội, $\lVert h_k - f \rVert_p \to 0$. Cuối cùng, với $n \ge n_k$,
$$ \lVert f_n - f \rVert_p \le \lVert f_n - h_k \rVert_p + \lVert h_k - f \rVert_p \le 2^{-k} + \lVert h_k - f \rVert_p , $$
nên $f_n \to f$ trong $L^p$. Nếu ngay từ đầu $f_n \to f$ trong $L^p$, thì $(f_n)$ là một dãy Cauchy, và dãy con $(h_k)$ ở trên hội tụ hầu khắp nơi về một giới hạn bằng $f$ trong $L^p$, nghĩa là bằng $f$ hầu khắp nơi.

Cho $p = \infty$. Các tập $\{|f_n| > \lVert f_n \rVert_\infty\}$ và $\{|f_m - f_n| > \lVert f_m - f_n \rVert_\infty\}$ là tập không, và hợp $N$ của chúng cũng vậy. Ngoài $N$ dãy là một dãy Cauchy đều, nên nó hội tụ đều về một hàm bị chặn $f$. Đặt $f = 0$ trên $N$. Khi đó $f$ đo được (@thm:mfn-limits), và $\lVert f_n - f \rVert_\infty \le \sup_{x \notin N} |f_n(x) - f(x)| \to 0$. Nếu ngay từ đầu $f_n \to f$ trong $L^\infty$, thì $|f_n - f| \le \lVert f_n - f \rVert_\infty$ hầu khắp nơi với mỗi $n$, nên cả dãy hội tụ về $f$ hầu khắp nơi.
:::

Dãy con là cần thiết. @sec:lsp-modes đưa ra một dãy với $\lVert f_n \rVert_p \to 0$ không hội tụ tại điểm nào. Với độ đo đếm trên $\mathbb{N}$ định lý nói rằng mỗi $\ell^p$ đầy đủ, điều mà N3 đã chứng minh cho $\ell^2$ (@prop:cmpl-l2-complete).

Trong @sec:lsp-dense ta dùng định lý này cùng với tính trù mật của các hàm bậc thang để chứng minh @thm:leb-l1-complete của N3.

::: check chk:lsp-complete
1. Cho $h_k = \sum_{j < k} 2^{-j} \mathbf{1}_{[0, 2^{-j}]}$ trên $[0, 1]$, với $h_1 = 0$. Tìm $\lVert h_{k+1} - h_k \rVert_1$ và hàm bao $G$.
2. Trong chứng minh, vì sao $\lVert G_K \rVert_p \le \lVert h_1 \rVert_p + 1$?
3. Một dãy Cauchy đều gồm các hàm bị chặn có là một dãy Cauchy trong $L^\infty$ không?
:::
