---
title: Tóm tắt
source: content/D4-probabilistic-method/08-correlation-inequalities/summary.md
source_hash: "27353cbe"
translator: agent
reviewed_by: ""
---

- Một tập trên gồm các tập con của $[n]$ chứa mọi tập cha của mỗi tập thuộc nó, và một tập dưới chứa mọi tập con của mỗi tập thuộc nó.
- Bất đẳng thức Harris: theo một độ đo tích $\mu_p$, hai hàm tăng, hoặc hai hàm giảm, thỏa mãn $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$. Một hàm tăng và một hàm giảm thỏa mãn bất đẳng thức ngược lại.
- Hai tập trên hoặc hai tập dưới gồm các tập con của $[n]$ thỏa mãn $2^n \, |\mathcal{A} \cap \mathcal{B}| \ge |\mathcal{A}| \, |\mathcal{B}|$, và hợp của $k$ họ giao nhau có nhiều nhất $2^n - 2^{n-k}$ tập.
- Định lý bốn hàm: nếu $\alpha(S) \, \beta(T) \le \gamma(S \cup T) \, \delta(S \cap T)$ với mọi $S, T$ thì $\alpha(\mathcal{A}) \, \beta(\mathcal{B}) \le \gamma(\mathcal{A} \vee \mathcal{B}) \, \delta(\mathcal{A} \wedge \mathcal{B})$. Khi cả bốn hàm bằng $1$, định lý cho $|\mathcal{A}| \, |\mathcal{B}| \le |\mathcal{A} \vee \mathcal{B}| \, |\mathcal{A} \wedge \mathcal{B}|$.
- Bất đẳng thức FKG mở rộng bất đẳng thức Harris cho các độ đo log-siêu môđula, chẳng hạn mô hình Ising với tương tác dương; nó có thể sai khi không có điều kiện này, như trong $G(3, 2)$. Bất đẳng thức Holley so sánh hai độ đo.
- Theo bất đẳng thức van den Berg-Kesten, xác suất để hai biến cố tăng xảy ra trên những tập điểm rời nhau nhiều nhất bằng tích các xác suất của chúng.
- Các cạnh của một cây khung ngẫu nhiên đều tương quan âm, còn các cạnh của một cặp ghép hoàn hảo ngẫu nhiên không có tương quan mang dấu cố định.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu_p$ | độ đo tích trên các tập con của $[n]$ với các xác suất $p_i$ | @sec:corr-opening |
| $\mathcal{A} \vee \mathcal{B}$ | họ các hợp $S \cup T$ với $S \in \mathcal{A}$, $T \in \mathcal{B}$ | @sec:corr-four-functions |
| $\mathcal{A} \wedge \mathcal{B}$ | họ các giao $S \cap T$ với $S \in \mathcal{A}$, $T \in \mathcal{B}$ | @sec:corr-four-functions |
| $\square$ | sự xảy ra rời nhau của hai họ tập hợp | @sec:corr-bk |
