---
title: Martingale phơi bày và bất đẳng thức hiệu bị chặn
source: content/D4-probabilistic-method/07-exposure-martingales/index.md
source_hash: "9aa35291"
translator: agent
reviewed_by: ""
---

Lấy một đồ thị ngẫu nhiên $G(n, p)$ với $p = n^{-0.9}$ và tô màu nó bằng ít màu nhất có thể. Với $n = 400$, bậc trung bình nhỏ hơn 2, và mỗi mẫu cần 2 hoặc 3 màu. Khi $n$ tăng, sắc số nhận bao nhiêu giá trị? P3 đã chứng minh rằng nó luôn cách trung bình của nó không quá khoảng $\sqrt{n}$, và ở đây điều đó không nói lên gì. Chương này chỉ ra rằng whp nó nhận một trong bốn giá trị.

::: figure fig:expo-opening {fig=d4-expo-opening width=1}
Phân phối của sắc số $\chi$ của $G(n, n^{-0.9})$ với $n = 50, 100, 200, 400$, từ 1000 mẫu cho mỗi $n$ (hạt giống 7). Mỗi mẫu có $\chi = 2$ hoặc $\chi = 3$. Tỉ lệ mẫu có $\chi = 3$ là 0.629, 0.892, 0.992 và 1.000.
:::

Công cụ là một martingale làm lộ đồ thị từng cạnh hoặc từng đỉnh một. Các bước của nó bị chặn khi hàm thay đổi ít lúc ta đổi một cạnh hoặc một đỉnh. Khi đó bất đẳng thức Azuma-Hoeffding cho một đuôi có dạng $e^{-c t^2}$.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng martingale phơi bày cạnh và martingale phơi bày đỉnh của một hàm của $G(n, p)$, và chặn các bước của chúng;
- chứng minh bất đẳng thức hiệu bị chặn và dùng nó cho các hàm của đồ thị ngẫu nhiên;
- chứng minh rằng whp sắc số của $G(n, n^{-\alpha})$ nhận một trong bốn giá trị khi $\alpha > 5/6$;
- chặn số độc lập của $G(n, 1/2)$ và các lân cận của những tập lớn trong hình lập phương;
- chứng minh bất đẳng thức Talagrand trên các không gian tích hữu hạn, và dùng nó cho các hàm có chứng nhận;
- chỉ ra rằng dãy con tăng dài nhất của một hoán vị ngẫu nhiên cách trung vị của nó không quá $O(n^{1/4})$.

## Kiến thức cần có

Từ P1, bạn cần [[conditional-expectation|kỳ vọng có điều kiện]] (@def:conditional-expectation), [[independent-random-variables|các biến ngẫu nhiên độc lập]] (@def:independent-random-variables), [[median|trung vị]] và bất đẳng thức Markov (@thm:markov-inequality). Cũng từ P1, bạn cần cận hợp (@thm:union-bound), bổ đề Hoeffding (@lem:lln-hoeffding-lemma) và bất đẳng thức Hoeffding (@thm:hoeffding). Từ P3, bạn cần [[filtration|bộ lọc]] (@def:mart-filtration), [[martingale|martingale]] (@def:mart-martingale), martingale Doob của @prop:mart-examples và [[azuma-hoeffding-inequality|bất đẳng thức Azuma-Hoeffding]] (@prop:mart-azuma). Từ N3, bạn cần [[hamming-distance|khoảng cách Hamming]] (@def:ms-hamming-distance). Từ N6, bạn cần [[product-measure|độ đo tích]] (@def:fub-product-measure) và [[holder-inequality|bất đẳng thức Hölder]] (@thm:lsp-holder). Từ D1, bạn cần [[chromatic-number|sắc số]] (@def:chromatic-number), [[independent-set|tập độc lập]] và [[clique|clique]] (@def:col-clique-independent), [[longest-increasing-subsequence|dãy con tăng dài nhất]], @thm:erdos-szekeres và @alg:patience-sorting. Từ Chương 3, bạn cần @thm:smm-clique-two-point. Từ Chương 4, bạn cần [[binomial-random-graph|đồ thị ngẫu nhiên nhị thức]] (@def:gnp-model).
