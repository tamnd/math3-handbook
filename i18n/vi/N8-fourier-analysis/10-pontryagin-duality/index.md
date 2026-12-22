---
title: "Nhóm abel compact địa phương và đối ngẫu Pontryagin"
source: content/N8-fourier-analysis/10-pontryagin-duality/index.md
source_hash: "292a0fd1"
translator: agent
reviewed_by: ""
---

Đến đây sách đã dùng bốn biến đổi Fourier: trên đường tròn, trên $\mathbb{Z}$, trên đường thẳng, và trên nhóm hữu hạn $\mathbb{Z}/N\mathbb{Z}$. @fig:pont-opening cho thấy bốn nhóm, mỗi nhóm với một trong các sóng của nó. Mỗi sóng biến một tổng trong nhóm thành một tích các số phức.

::: figure fig:pont-opening {fig=n8-pont-opening width=0.95}
Phần thực của một sóng trên mỗi nhóm trong bốn nhóm. Trên bên trái: $\cos 2\pi x \xi$ trên $\mathbb{R}$ với $\xi = \frac34$. Trên bên phải: $\cos 3\theta$ trên đường tròn, với $-\pi \le \theta \le \pi$. Dưới bên trái: $\cos n\theta$ trên $\mathbb{Z}$ với $\theta = \frac{\pi}{5}$. Dưới bên phải: $\cos \frac{2\pi jk}{8}$ trên $\mathbb{Z}/8\mathbb{Z}$ với $k = 3$.
:::

Chương này xét cả bốn nhóm cùng một lúc. Khung chung là một nhóm $G$ với một tôpô trong đó mỗi điểm có một lân cận compact, và độ đo bất biến của N6 thay cho $dx$. Các sóng của $G$ lập thành một nhóm thứ hai cùng loại, đối ngẫu của nó, và biến đổi của các hàm trên $G$ được xác định trên nhóm này. Tính đối ngẫu nói rằng đối ngẫu của đối ngẫu lại là $G$. Vậy bốn biến đổi đi thành từng cặp: đường tròn với $\mathbb{Z}$, đường thẳng với chính nó, và $\mathbb{Z}/N\mathbb{Z}$ với chính nó.

## Mục tiêu

Sau chương này, bạn có thể:

- nhận ra các nhóm abel compact địa phương, và tính toán với các độ đo Haar của chúng;
- tìm các đặc trưng của đường thẳng, đường tròn, các số nguyên, các nhóm hữu hạn và các tích của chúng;
- giải thích biến đổi Fourier trên một nhóm như vậy là biến đổi Gelfand của $L^1(G)$;
- quyết định một hàm có xác định dương hay không, và chứng minh định lý Bochner trên $\mathbb{R}^n$;
- chọn thừa số của độ đo trên nhóm đối ngẫu sao cho công thức nghịch đảo và định lý Plancherel đúng;
- chứng minh đối ngẫu Pontryagin cho các tích của $\mathbb{R}^n$, đường tròn, $\mathbb{Z}$ và các nhóm hữu hạn, và phát biểu nó trong trường hợp tổng quát.

## Kiến thức cần có

Từ G1, bạn cần nhóm tôpô (@def:spq-topological-group), không gian compact địa phương (@def:tcpt-locally-compact) và tôpô compact-mở (@def:fsp-compact-open). Từ N6, bạn cần định lý Riesz (@thm:rmk-riesz) và độ đo Haar (@def:rmk-haar, @thm:rmk-haar). Từ N7, bạn cần định lý Banach-Alaoglu (@thm:wtop-alaoglu) và đại số Banach (@def:gelf-banach-algebra).

Từ sách này, bạn cần các định lý về nghịch đảo và định lý Plancherel (@thm:fser-absolute-convergence, @thm:ltwo-riesz-fischer, @thm:ftr-inversion, @thm:plch-plancherel) và định lý Herglotz (@thm:ltwo-herglotz). Chúng tôi nhắc lại những gì dùng đến của Chương 9.
