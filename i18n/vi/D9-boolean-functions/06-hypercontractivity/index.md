---
title: "Tính siêu co"
source: content/D9-boolean-functions/06-hypercontractivity/index.md
source_hash: "55904ac5"
translator: agent
reviewed_by: ""
---

Một hàm bậc thấp trên hình lập phương không thể dồn khối lượng của nó vào một vài điểm. Chương này phát biểu chính xác điều đó. Mômen bậc bốn của một hàm bậc $k$ không vượt quá $9^k$ lần bình phương của mômen bậc hai của nó. Toán tử nhiễu $T_\rho$ ánh xạ chuẩn $\lVert \cdot \rVert_p$ vào chuẩn lớn hơn $\lVert \cdot \rVert_q$ khi $\rho^2 \le (p - 1)/(q - 1)$. Các chứng minh xử lý từng bit một. Từ chúng suy ra các cận cho đuôi của đa thức, tính nở của các tập nhỏ dưới nhiễu (small-set expansion) và một cận cho trọng lượng Fourier ở các mức thấp của một tập nhỏ. Ứng dụng cuối cùng là định lý Friedgut-Kalai-Naor về các hàm có gần như toàn bộ trọng lượng ở mức $1$.

::: figure fig:hypc-region {fig=d9-hypc-region width=0.85}
Các cặp $(p, q)$ với $1 < p \le q$ mà với chúng $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ đúng với mọi $f$. Với mỗi $\rho$, các cặp này nằm trên hoặc dưới đường thẳng $q = 1 + (p - 1)/\rho^2$. Các chấm đánh dấu các cặp $(2, 4)$ và $(\frac{4}{3}, 2)$ của @sec:hypc-two-four, cả hai đều nằm trên đường thẳng của $\rho = 1/\sqrt{3}$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh bổ đề Bonami, $\mathbb{E}[f^4] \le 9^k \, \mathbb{E}[f^2]^2$ với $f$ có bậc không quá $k$, và chỉ ra rằng một hàm $f \ne 0$ như vậy có $\lvert f \rvert > \frac{1}{2} \lVert f \rVert_2$ với xác suất ít nhất $\frac{9}{16} \cdot 9^{-k}$;
- chứng minh bất đẳng thức hai điểm với mọi $1 < p < q < \infty$, và bất đẳng thức siêu co $\lVert T_\rho f \rVert_q \le \lVert f \rVert_p$ trên $n$ bit với $0 \le \rho \le \sqrt{(p - 1)/(q - 1)}$, và chỉ ra rằng miền của $\rho$ là chính xác;
- chặn các chuẩn và các đuôi của một đa thức bậc $k$, độ ổn định với nhiễu của một tập nhỏ, và trọng lượng Fourier của nó ở các mức không quá $k$;
- chứng minh rằng một hàm Boole với $W^1[f] \ge 1 - \varepsilon$ trùng với $x_i$ hoặc $-x_i$, với một $i$ nào đó, trừ trên một tập có xác suất không vượt quá $14 \varepsilon$;
- mở rộng bổ đề Bonami cho các tọa độ độc lập không có phân phối đều, với hằng số $9/\lambda$.

## Kiến thức cần có

Bạn cần Chương 1: khai triển Fourier (@thm:wcub-expansion), đẳng thức Parseval (@thm:wcub-parseval) và các [[fourier-weight|trọng lượng]] $W^k[f]$ (@def:wcub-weight). Bạn cần [[fourier-degree|bậc]] của Chương 3 (@def:dsen-degree) và @lem:dsen-nonzero của nó, và [[noise-operator|toán tử nhiễu]] cùng độ ổn định với nhiễu của Chương 4 (@def:nstb-noise-operator, @prop:nstb-noise-operator, @prop:nstb-stability). @sec:hypc-fkn dùng @prop:nstb-robust, cận của Chương 4 cho các quy tắc bỏ phiếu có ít vòng quẩn. Về giải tích, bạn cần [[lp-norm|các chuẩn $L^p$]] của N6 (@def:lsp-norm), cùng các bất đẳng thức Hölder (@thm:lsp-holder) và Minkowski (@thm:lsp-minkowski). Từ N1, bạn cần chuỗi nhị thức (@thm:binomial-series). Về xác suất, bạn cần bất đẳng thức Markov (@thm:markov-inequality) và bất đẳng thức Cauchy-Schwarz (@thm:cauchy-schwarz-expectation).
