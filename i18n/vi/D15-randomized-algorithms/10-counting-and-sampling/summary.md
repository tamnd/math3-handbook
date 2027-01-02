---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/10-counting-and-sampling/summary.md
source_hash: "363f6a2a"
translator: agent
reviewed_by: ""
---

- Một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ cho một ước lượng nằm trong phạm vi thừa số $1 \pm \varepsilon$ với xác suất ít nhất là $\frac34$, trong thời gian đa thức theo $|x|$ và $1/\varepsilon$. Trung vị của một số lẻ lần chạy, số này ít nhất là $8\ln(1/\delta)$, làm giảm xác suất thất bại xuống $\delta$ (@def:cntg-fpras). Một bộ lấy mẫu gần đều thời gian đa thức đầy đủ cho một phân phối cách phân phối đều không quá $\delta$, trong thời gian đa thức theo $|x|$ và $\ln(1/\delta)$ (@def:cntg-fpaus).
- Một bài toán là tự quy dẫn nếu các nghiệm của nó tách thành các nghiệm của một vài đầu vào nhỏ hơn, cho đến các lá có nhiều nhất một nghiệm (@def:cntg-self-reducible). Các cặp ghép, các phép gán thỏa mãn và các cách tô màu là các ví dụ.
- Với các đồ thị $G_i$ gồm $i$ cạnh đầu tiên, mỗi tỉ số $|\mathcal{M}(G_{i-1})|/|\mathcal{M}(G_i)|$ nằm trong $[\frac12, 1]$, và $|\mathcal{M}(G)|$ là nghịch đảo của tích của chúng (@prop:cntg-matching-ratios).
- Một tích của $\ell$ ước lượng độc lập, mỗi ước lượng có phương sai tương đối không quá $c/s$, có phương sai tương đối không quá $(1 + c/s)^\ell - 1$, và số này không quá $\varepsilon^2/8$ khi $s \ge 16c\ell/\varepsilon^2$ (@thm:cntg-product-estimator, @cor:cntg-median-product).
- Một bộ lấy mẫu cách phân phối đều không quá $\varepsilon/(6\ell)$ dịch chuyển mỗi tỉ số không nhỏ hơn $\frac12$ theo một thừa số nằm trong $1 \pm \varepsilon/(3\ell)$ (@lem:cntg-biased-ratios). Với $\lceil 1152\ell/\varepsilon^2 \rceil$ mẫu cho mỗi tỉ số, tích của các tỉ lệ cho một đầu bất kỳ của dãy trong phạm vi $1 \pm \varepsilon$ (@thm:cntg-jvv-counting).
- Karp và Luby: rút một cặp gồm một tập và một phần tử của nó, và đếm cặp đó nếu tập là tập đầu tiên chứa phần tử. Tỉ lệ các lần trúng ít nhất là $1/m$, nên $\lceil 4m/\varepsilon^2 \rceil$ lần thử ước lượng được kích thước của một hợp của $m$ tập, chẳng hạn tập các nghiệm của một công thức ở dạng chuẩn tuyển (@alg:cntg-karp-luby, @thm:cntg-karp-luby).
- Với một bộ đếm, hãy đi xuống cây tự quy dẫn theo các tỉ lệ ước lượng và chấp nhận lá với xác suất $\beta/\tilde p$. Đầu ra cách phân phối đều không quá $\delta$, trong thời gian đa thức theo $|x|$ và $\ln(1/\delta)$ (@alg:cntg-jvv-sampler, @thm:cntg-jvv-sampling). Vậy với các bài toán tự quy dẫn, đếm và lấy mẫu khó như nhau.
- Thêm một cạnh vào một đồ thị có bậc lớn nhất không quá $\Delta$ giữ lại ít nhất tỉ lệ $(q - \Delta)/(q - \Delta + 1)$ của các cách tô màu bằng $q$ màu của nó (@prop:cntg-colouring-ratios). Cùng với động lực học Glauber, điều này cho một sơ đồ xấp xỉ cho số cách tô màu bằng $q$ màu khi $q > 2\Delta$ (@thm:cntg-colourings).
- Các cặp ghép hoàn hảo của các đồ thị phẳng dễ đếm chính xác. Nếu việc quyết định là NP-đầy đủ thì không có sơ đồ nào trừ khi RP $=$ NP, và các tập độc lập khó đếm gần đúng dù việc quyết định là tầm thường. Thể tích của một vật thể lồi có một sơ đồ dùng các bước đi ngẫu nhiên. Tính đến ngày 2026-12-31, hai bản thảo về các bảng có tổng biên cho trước chưa được phản biện (@sec:cntg-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{M}(G)$ | tập các cặp ghép của đồ thị $G$, kể cả cặp ghép rỗng | @sec:cntg-opening |
| $\Omega(x)$, $f(x)$ | tập các nghiệm của đầu vào $x$, và kích thước $f(x) = \lvert \Omega(x) \rvert$ của nó | @sec:cntg-schemes |
| $\bot$ | đầu ra của một bộ lấy mẫu thất bại; nó không phải là một nghiệm | @sec:cntg-schemes |
| $G_i$ | đồ thị có các đỉnh của $G$ và $i$ cạnh đầu tiên $e_1, \dots, e_i$ của nó | @sec:cntg-schemes |
| $\rho_i$ | tỉ số kích thước của hai tập kề nhau của một dãy, ít nhất là $\frac12$ | @sec:cntg-schemes |
| $X_i$ | tỉ lệ các mẫu cho tỉ số thứ $i$ nằm trong tập nhỏ hơn | @sec:cntg-product |
| $Y$ | tích $X_1 \cdots X_\ell$ của các tỉ số ước lượng | @sec:cntg-product |
| $\mu_i$ | trung bình $\mathbb{E} X_i$, bằng $\rho_i$ với các mẫu chính xác | @sec:cntg-product |
| $W$ | tổng $\lvert S_1 \rvert + \dots + \lvert S_m \rvert$ các kích thước của các tập của một hợp | @sec:cntg-karp-luby |
| $\hat C(y)$ | kết quả của một lần gọi bộ đếm tại nút $y$, là một trung vị của các lần chạy | @sec:cntg-jvv-sampling |
| $\tilde{p}$ | xác suất ước lượng của một đường đi của cây tự quy dẫn | @sec:cntg-jvv-sampling |
| $\beta$ | mức chấp nhận của bộ lấy mẫu của Jerrum, Valiant và Vazirani | @sec:cntg-jvv-sampling |
| $\Omega_q(H)$ | tập các cách tô màu đúng bằng $q$ màu của đồ thị $H$ | @sec:cntg-colourings |
