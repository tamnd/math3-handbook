---
title: Phương pháp mômen bậc hai
source: content/D4-probabilistic-method/03-second-moment/index.md
source_hash: "344bdda1"
translator: agent
reviewed_by: ""
---

Giả sử số bản sao trung bình của $K_4$ trong một đồ thị ngẫu nhiên là lớn. Khi đó đồ thị có một bản sao của $K_4$ với xác suất gần 1 hay không? @sec:fmm-limits đã chỉ ra rằng một trung bình lớn không quyết định được điều này, vì một số đếm có thể rất lớn trên một biến cố hiếm.

@fig:smm-opening cho thấy $X$ trong 1000 mẫu của $G(100, p)$. Với trung bình $2.51$, khoảng một đồ thị trong mười đồ thị không có $K_4$. Với trung bình $28.59$, mọi đồ thị đều có một bản sao.

::: figure fig:smm-opening {fig=d4-smm-opening width=1}
Số $X$ các bản sao của $K_4$ trong 1000 mẫu của $G(100, p)$. (a) Với $p = 2 \cdot 100^{-2/3}$, trung bình là $2.51$ và 105 mẫu có $X = 0$. (b) Với $p = 3 \cdot 100^{-2/3}$, trung bình là $28.59$, các số đếm nằm giữa 5 và 66, và không mẫu nào có $X = 0$. Các đường nét đứt đánh dấu các trung bình (Python, hạt giống 3).
:::

Bất đẳng thức Chebyshev chặn xác suất để $X$ ở xa trung bình của nó, và 0 ở cách trung bình một khoảng $\mathbb{E} X$. Vậy $\mathbb{P}(X = 0) \le \operatorname{Var} X / (\mathbb{E} X)^2$. Khi phương sai nhỏ so với bình phương của trung bình, số đếm dương với xác suất cao. Chương này áp dụng điều đó cho các ước nguyên tố, các tổng tập con phân biệt, ngưỡng của $K_4$ và số clique của $G(n, 1/2)$, và chỉ ra nơi phương pháp thất bại.

## Mục tiêu

Sau chương này, bạn có thể:

- chặn $\mathbb{P}(X = 0)$ bởi $\operatorname{Var} X / (\mathbb{E} X)^2$, và chặn phương sai của một số đếm bằng tổng $\Delta$;
- dùng bất đẳng thức của Paley và Zygmund cho một biến $X \ge 0$;
- chứng minh rằng hầu hết các số nguyên $n \le N$ có khoảng $\ln \ln N$ ước nguyên tố;
- chứng minh rằng một tập $k$ số nguyên trong $[n]$ có các tổng tập con phân biệt thỏa mãn $k \le \log_2 n + \frac12 \log_2 \log_2 n + O(1)$;
- chứng minh rằng $n^{-2/3}$ là ngưỡng cho một bản sao của $K_4$ trong $G(n, p)$;
- chứng minh rằng số clique của $G(n, 1/2)$ nhận một trong hai giá trị whp;
- đưa ra một đồ thị $H$ mà số bản sao trung bình của nó dần tới vô cùng trong khi xác suất có một bản sao dần tới 0.

## Kiến thức cần có

Từ Chương 1, bạn cần phương pháp mômen bậc nhất (@eq:fmm-first-moment) và trung bình của một số đếm (@eq:fmm-mean-count). Từ P1, bạn cần [[variance|phương sai]] và [[covariance|hiệp phương sai]] (@def:variance, @def:covariance). Bạn cũng cần phương sai của một tổng (@thm:variance-of-sum), bất đẳng thức Chebyshev (@thm:chebyshev-inequality) và bất đẳng thức của Cauchy và Schwarz (@thm:cauchy-schwarz-expectation). Từ P3, bạn cần tính chất: các biến [[pairwise-independent|độc lập từng đôi]] có phương sai cộng tính (@prop:indep-variance-pairwise). Từ D1, bạn cần [[clique|các clique]] (@def:col-clique-independent), [[derangement|các hoán vị không điểm bất động]] (@thm:derangement-count), và từ F1, [[prime-factorization|phân tích ra thừa số nguyên tố]] của một số nguyên. @sec:smm-k4 và @sec:smm-clique dùng đồ thị ngẫu nhiên $G(n, p)$ của phần mở đầu.
