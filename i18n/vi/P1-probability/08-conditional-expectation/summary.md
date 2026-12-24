---
title: Tóm tắt
source: content/P1-probability/08-conditional-expectation/summary.md
source_hash: "f426c85d"
translator: agent
reviewed_by: ""
---

- Với $X$ rời rạc và $p_X(x) > 0$, hàm khối xác suất có điều kiện là $p_{Y \mid X}(y \mid x) = p_{X,Y}(x, y) / p_X(x)$, một hàng của bảng đồng thời chia cho tổng của nó (@def:conditional-pmf). Nó là một hàm khối xác suất theo $y$ (@prop:ce-conditional-pmf).
- Với một cặp có mật độ đồng thời và $f_X(x) > 0$, mật độ có điều kiện là $f_{Y \mid X}(y \mid x) = f_{X,Y}(x, y) / f_X(x)$, một lát cắt của mật độ đồng thời được đổi tỉ lệ cho diện tích bằng 1 (@def:conditional-density).
- Kỳ vọng của phân phối có điều kiện là $\mathbb{E}[Y \mid X = x]$ (@def:conditional-expectation-value, @def:ce-value-density). Như một hàm của $x$, nó là hàm hồi quy, và các trung bình theo ngăn của dữ liệu ước lượng nó.
- Kỳ vọng có điều kiện $\mathbb{E}[Y \mid X] = g(X)$ là một biến ngẫu nhiên, một hàm của $X$ (@def:conditional-expectation). Quy tắc tháp nói rằng $\mathbb{E}[\mathbb{E}[Y \mid X]] = \mathbb{E}[Y]$, và tổng quát hơn $\mathbb{E}[h(X) Y] = \mathbb{E}[h(X) \, \mathbb{E}[Y \mid X]]$ (@thm:tower-rule).
- Phương sai có điều kiện là $\operatorname{Var}(Y \mid X) = \mathbb{E}[Y^2 \mid X] - \mathbb{E}[Y \mid X]^2$ (@def:conditional-variance), và $\operatorname{Var}(Y) = \mathbb{E}[\operatorname{Var}(Y \mid X)] + \operatorname{Var}(\mathbb{E}[Y \mid X])$: độ phân tán bên trong các nhóm cộng với độ phân tán giữa các nhóm (@thm:total-variance).
- Trong mọi hàm $h(X)$, kỳ vọng có điều kiện có sai số bình phương trung bình $\mathbb{E}[(Y - h(X))^2]$ nhỏ nhất (@thm:best-predictor). Nó là phép chiếu trực giao của $Y$ lên các hàm của $X$. Với phân phối chuẩn hai chiều, $\mathbb{E}[Y \mid X = x] = \rho x$ theo đơn vị chuẩn, đó là sự hồi quy về trung bình.
- Tổng quát, $\mathbb{E}[Y \mid X]$ là hàm $g(X)$ với $\mathbb{E}[Y \mathbf{1}_{\{X \in B\}}] = \mathbb{E}[g(X) \mathbf{1}_{\{X \in B\}}]$ với mọi tập Borel $B$ (@def:ce-general). Nó tồn tại và duy nhất sai khác một biến cố có xác suất 0 (@thm:conditional-expectation-exists). Nghịch lý Borel và Kolmogorov cho thấy việc lấy điều kiện theo một biến cố có xác suất 0 phụ thuộc vào biến mà ta quan sát.
- Với một số ngẫu nhiên $N$ các số hạng độc lập có kỳ vọng $\mu$ và phương sai $\sigma^2$, độc lập với $N$, tổng $S$ có $\mathbb{E}[S] = \mathbb{E}[N] \mu$ và $\operatorname{Var}(S) = \mathbb{E}[N] \sigma^2 + \mu^2 \operatorname{Var}(N)$ (@thm:wald-identity). Công thức kỳ vọng cũng đúng khi $N$ là một thời điểm dừng có kỳ vọng hữu hạn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p_{Y \mid X}(y \mid x)$ | hàm khối xác suất có điều kiện của $Y$ khi biết $X = x$ | @sec:ce-discrete |
| $f_{Y \mid X}(y \mid x)$ | mật độ có điều kiện của $Y$ khi biết $X = x$ | @sec:ce-densities |
| $\mathbb{E}[Y \mid X]$ | kỳ vọng có điều kiện của $Y$ khi biết $X$ | @sec:ce-tower |
| $\operatorname{Var}(Y \mid X)$ | phương sai có điều kiện của $Y$ khi biết $X$ | @sec:ce-variance |
