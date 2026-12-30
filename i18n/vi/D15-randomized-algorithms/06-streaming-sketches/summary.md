---
title: "Tóm tắt"
source: content/D15-randomized-algorithms/06-streaming-sketches/summary.md
source_hash: "c676f107"
translator: agent
reviewed_by: ""
---

- Một thuật toán luồng dữ liệu đọc một luồng một lần và giữ một trạng thái $s$ bit. Các mômen tần số $F_k = \sum_i f_i^k$ đo luồng đó: $F_0$ đếm số phần tử phân biệt, $F_1$ là độ dài, và $F_2$ đo mức chênh lệch của các số đếm (@sec:skch-model).
- Một thuật toán tất định cần $n$ bit cho $F_0$ chính xác, và $0.188\lfloor n/2 \rfloor$ bit cho $F_0$ trong phạm vi thừa số $1.1$ (@prop:skch-deterministic-lower). Vì vậy các bản phác thảo của chương dùng các bit ngẫu nhiên và chấp nhận một sai số.
- Bản phác thảo AMS $Z = \sum_i s_i f_i$ với các dấu độc lập 4-bộ có $\mathbb{E}Z^2 = F_2$ và $\mathrm{Var}(Z^2) \le 2F_2^2$; tính độc lập 4-bộ chỉ được dùng ở các số hạng có bốn chỉ số khác nhau (@lem:skch-ams-moments).
- Một trung bình của $\lceil 16/\varepsilon^2 \rceil$ bản sao có sai số không quá $\varepsilon F_2$ với xác suất ít nhất là $7/8$, và trung vị của $8\ln(1/\delta)$ trung bình thất bại với xác suất nhiều nhất là $\delta$ (@thm:skch-ams).
- Count-Min với chiều rộng $\lceil e/\varepsilon \rceil$ và độ sâu $\lceil \ln(1/\delta) \rceil$ không bao giờ ước lượng thiếu, và nó ước lượng $f_i$ thừa hơn $\varepsilon F_1$ với xác suất nhiều nhất là $\delta$ (@thm:skch-count-min).
- Count Sketch thêm các dấu độc lập từng đôi và lấy một trung vị. Với một phần tử cố định, sai số của nó nhiều nhất là $\varepsilon\|f\|_2$ với xác suất ít nhất là $1 - \delta$, và nó cho phép xóa (@prop:skch-count-sketch).
- Misra-Gries với $k$ bộ đếm là tất định và cho $f_x - N/(k+1) \le \hat f_x \le f_x$ với mọi phần tử (@prop:skch-misra-gries). Nó liệt kê mọi phần tử có $f_x > N/(k+1)$, nhưng có thể cả các phần tử khác.
- Với phép băm ngẫu nhiên hoàn toàn, giá trị băm nhỏ thứ $k$ có phân phối $\operatorname{Beta}(k, F_0 - k + 1)$, và $(k-1)/V_{(k)}$ là một ước lượng không chệch của $F_0$ (@prop:skch-kmv-mean). Với $k = \lceil 4/\varepsilon^2 \rceil + 2$ và một trung vị, nó có sai số không quá $\varepsilon F_0$ với xác suất ít nhất là $1 - \delta$ (@thm:skch-kmv). Tính độc lập từng đôi là đủ cho ước lượng $k/V_{(k)}$ với $k \ge 8/\varepsilon^2$.
- Bộ đếm Morris giữ $X \approx \log_2 n$ và báo $2^X - 1$, với trung bình $n$ và phương sai $n(n-1)/2$. Nó dùng $\log_2\log_2 n + O(1)$ bit với xác suất ít nhất là $1 - 1/n$ (@prop:skch-morris).
- Các mômen bậc cao $F_k$, $k > 5$, cần $\Omega(n^{1-5/k})$ bit ngay cả khi có tính ngẫu nhiên, và $F_0$ có một thuật toán với $O(\varepsilon^{-2} + \log n)$ bit (@sec:skch-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n$ | số phần tử có thể có, $[n] = \{1, \dots, n\}$ | @sec:skch-model |
| $N$ | độ dài của một luồng | @sec:skch-model |
| $a_j$, $c_j$ | phần tử và lượng thay đổi của lần cập nhật $j$ | @sec:skch-model |
| $f$ | vectơ tần số | @sec:skch-model |
| $f_i$ | số đếm của phần tử $i$ | @sec:skch-model |
| $F_k$ | mômen tần số $\sum_i f_i^k$; $F_0$ đếm các phần tử có $f_i \ne 0$ | @sec:skch-model |
| $F_\infty$ | số đếm lớn nhất $\max_i \lvert f_i \rvert$ | @sec:skch-model |
| $\lVert f \rVert_2$ | chuẩn $\sqrt{F_2}$ | @sec:skch-model |
| $s$ | số bit của trạng thái | @sec:skch-model |
| $H(\alpha)$ | entropy nhị phân $-\alpha\log_2\alpha - (1-\alpha)\log_2(1-\alpha)$ | @sec:skch-model |
| $\varepsilon$, $\delta$ | sai số tương đối hoặc sai số cộng, và xác suất thất bại | @sec:skch-ams |
| $s_i$ | dấu ngẫu nhiên của phần tử $i$ | @sec:skch-ams |
| $Z$ | bộ đếm AMS $\sum_i s_i f_i$ | @sec:skch-ams |
| $\ell$, $g$ | số bản sao trong một trung bình và số các trung bình | @sec:skch-ams |
| $u$ | số bit của một phần tử của trường $F$, $q = 2^u$ | @sec:skch-ams |
| $w$, $d$ | chiều rộng và độ sâu của một bảng Count-Min hoặc Count Sketch | @sec:skch-count-min |
| $h_r$ | hàm băm của hàng $r$ | @sec:skch-count-min |
| $\hat f_i$ | ước lượng của $f_i$ | @sec:skch-count-min |
| $k$ | số bộ đếm của Misra-Gries, hoặc số giá trị mà bản phác thảo $k$ giá trị nhỏ nhất giữ | @sec:skch-misra-gries |
| $V_{(k)}$ | giá trị băm nhỏ thứ $k$ của các phần tử phân biệt | @sec:skch-distinct |
| $X_n$ | trạng thái của bộ đếm Morris sau $n$ phần tử | @sec:skch-morris |
