---
title: "Tóm tắt"
source: content/P5-information-theory/01-entropy-chain-rule/summary.md
source_hash: "c23b2a3b"
translator: agent
reviewed_by: ""
---

- Entropy $H(X) = \sum p(x) \log(1/p(x))$ là độ bất ngờ trung bình, tính bằng bit. Entropy chỉ phụ thuộc vào các xác suất (@def:entr-entropy).
- Bất đẳng thức Gibbs: ta có $\sum p \log(1/p) \le \sum p \log(1/q)$ nếu $q \ge 0$ có tổng không vượt quá 1. Khi vế trái hữu hạn, dấu bằng chỉ xảy ra khi $q = p$ (@lem:entr-gibbs).
- Trên một bảng chữ cái hữu hạn, $0 \le H(X) \le \log |\mathcal{X}|$. Cận dưới đạt được tại các phân phối tập trung tại một chữ cái, và cận trên đạt được tại phân phối đều (@thm:entr-bounds). Trên một bảng chữ cái đếm được, $H$ có thể bằng $\infty$.
- Quy tắc dây chuyền: $H(X, Y) = H(X) + H(Y \mid X)$, và quy tắc cũng có dạng cho $n$ biến và dạng có điều kiện (@thm:entr-chain-rule).
- Ta có $H(X \mid Y) \le H(X)$, và dấu bằng xảy ra khi và chỉ khi hai biến độc lập (@thm:entr-conditioning). Một giá trị riêng lẻ của $Y$ vẫn có thể làm tăng entropy.
- Ta có $H(X_1, \ldots, X_n) \le \sum H(X_i)$ (@cor:entr-subadditivity), và $H(f(X)) \le H(X)$ (@prop:entr-functions).
- Các điều kiện về tên gọi, tính liên tục, nhiều lựa chọn hơn và quy tắc nhóm xác định công thức sai khác một nhân tử $c > 0$ (@thm:entr-uniqueness).
- Một hỗn hợp có entropy ít nhất bằng trung bình của các entropy (@thm:entr-concave), và lớn hơn trung bình đó không quá $h(\lambda)$ (@prop:entr-mixing).
- Số lần tung trung bình nhỏ nhất của một đồng xu cân đối để tạo ra một chữ cái có phân phối $p$ nằm trong $[H(p), H(p) + 2)$ khi $H(p)$ hữu hạn (@thm:entr-coins).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{X}$ | một bảng chữ cái, tức là một tập hữu hạn không rỗng gồm các chữ cái | @sec:entr-variables |
| $p(x)$, $p(y \mid x)$ | phân phối của $X$, và phân phối có điều kiện của $Y$ khi biết $X = x$ | @sec:entr-variables |
| $x^n$, $x_i^j$ | từ $x_1 \ldots x_n$, và phần của nó từ vị trí $i$ đến vị trí $j$ | @sec:entr-variables |
| $H(X)$, $H(p)$ | entropy của một biến hoặc của một phân phối, tính bằng bit | @sec:entr-entropy |
| $h(p)$ | hàm entropy nhị phân của một số $p$ trong $[0, 1]$ | @sec:entr-entropy |
| $H(X, Y)$ | entropy đồng thời | @sec:entr-chain-rule |
| $H(Y \mid X)$ | entropy có điều kiện của $Y$ khi biết $X$ | @sec:entr-chain-rule |
