---
title: Tóm tắt
source: content/D4-probabilistic-method/09-janson/summary.md
source_hash: "c812647d"
translator: agent
reviewed_by: ""
---

- Cho $R$ là một tập con ngẫu nhiên của một tập hữu hạn, $A_i$ là biến cố $B_i \subseteq R$, và $\mu$, $\Delta$ là trung bình và tổng trên các cặp có thứ tự phụ thuộc. Khi đó $\prod_i (1 - \mathbb{P}(A_i)) \le \mathbb{P}(\text{không có } A_i) \le e^{-\mu + \Delta/2}$. Cận dưới là bất đẳng thức Harris, và cận trên là bất đẳng thức Janson.
- Nếu $\Delta \ge \mu > 0$ thì dạng mở rộng cho $\mathbb{P}(\text{không có } A_i) \le e^{-\mu^2/(2\Delta)}$. Gộp hai dạng lại, ta được cận $\exp(-\frac12 \min(\mu, \mu^2/\Delta))$ với mọi $\mu > 0$.
- Xác suất để $G(n, p)$ không có tam giác bằng $e^{-(1 + o(1))\mu}$ khi $p n^{1/2} \to 0$ và $p > 0$, và không quá $e^{-n^2 p/36}$ khi $3(n - 3)p^2 \ge 1$.
- Sàng Brun chặn $\mathbb{P}(X = 0)$ bằng các tổng riêng đan dấu của $S_r = \mathbb{E}\binom{X}{r}$. Nếu $S_r \to \lambda^r/r!$ với mọi $r$ thì $X$ hội tụ theo phân phối tới phân phối Poisson với trung bình $\lambda$. Điều này cho các giới hạn Poisson của số bản sao của một đồ thị cân bằng ngặt tại ngưỡng của nó và của số đỉnh cô lập của $G(n, (\ln n + c)/n)$.
- Với mọi $n$ đủ lớn, $\mathbb{P}(\omega(G(n, 1/2)) < k_0 - 3) \le \exp(-n^2/(6(2\log_2 n + 1)^8))$. Mômen bậc hai của Chương 3 chỉ cho một cận giảm như một lũy thừa của $n$.
- Định lý Bollobás: whp $\chi(G(n, 1/2)) = (1 + o(1))\, n/(2\log_2 n)$. Cận trên lấy ra một tập độc lập có kích thước gần $2\log_2 n$ từ mọi tập gồm $n/\log_2^2 n$ đỉnh, nhờ đuôi dưới và cận hợp.
- Một tập con ngẫu nhiên của $[n]$ với mật độ $p$ không chứa cấp số cộng $3$ số hạng nào với xác suất $e^{-\Theta(p^3 n^2)}$ khi $p \le 1/(3\sqrt{n})$, và $e^{-\Theta(np)}$ khi $1/(3\sqrt{n}) \le p \le 1/2$.
- Bất đẳng thức Janson chặn đuôi dưới của một số đếm. Đuôi trên của số tam giác hành xử theo một cách khác. Với $p = n^{-a}$ và $0 < a < 1$, bậc $n^2 p^2 \ln n$ của số mũ của nó được tìm ra năm 2012.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $i \sim j$ | hai tập $B_i$ và $B_j$ giao nhau, với $i \ne j$ | @sec:jsn-opening |
| $\mu$ | tổng các xác suất của các biến cố $A_i$ | @sec:jsn-opening |
| $\Delta$ | tổng của $\mathbb{P}(A_i \cap A_j)$ trên các cặp có thứ tự với $i \sim j$ | @sec:jsn-opening |
| $S_r$ | trung bình của hệ số nhị thức $X$ chọn $r$ | @sec:jsn-poisson |
| $\omega(G)$ | số clique của một đồ thị $G$ | @sec:jsn-clique |
| $\alpha(G)$ | số độc lập của một đồ thị $G$ | @sec:jsn-clique |
| $\chi(G)$ | sắc số của một đồ thị $G$ | @sec:jsn-chromatic |
