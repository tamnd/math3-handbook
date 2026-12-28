---
title: "Tóm tắt"
source: content/D14-computational-complexity/12-hardness-of-approximation/summary.md
source_hash: "baf81cef"
translator: agent
reviewed_by: ""
---

- Bài toán cái túi có một sơ đồ với thời gian là một đa thức theo độ dài của đầu vào và theo $1/\varepsilon$ (@prop:inap-knapsack). Bài toán người du lịch với các khoảng cách tùy ý không có tỉ số $\rho(n)$ nào tính được trong thời gian đa thức theo $n$, nếu $\mathrm{P} \neq \mathrm{NP}$ (@prop:inap-tsp).
- Nếu $\mathrm{Gap}_{c, s}(P)$ là $\mathrm{NP}$-khó và $\mathrm{P} \neq \mathrm{NP}$, thì không thuật toán xấp xỉ nào cho $P$ có tỉ số $\rho$ với $s \leq \rho c$ (cực đại hóa) hoặc $s \geq \rho c$ (cực tiểu hóa) (@lem:inap-gap).
- Các bài toán sau là APX-khó: MAX-3SAT với ít lần xuất hiện của mỗi biến, tập độc lập và phủ đỉnh với bậc bị chặn, và MAX-CUT. Vậy các bài toán này không có sơ đồ nếu $\mathrm{P} \neq \mathrm{NP}$ (@thm:inap-apx-hard, @lem:inap-l-reduction).
- Xét một bước ngẫu nhiên có độ dài $t$, bắt đầu tại một đỉnh ngẫu nhiên có phân phối đều của một đồ thị $d$-chính quy với $\lambda(G) \leq \lambda \leq d$. Với một tập chứa tỉ lệ $\mu$ các đỉnh, xác suất để bước ngẫu nhiên này luôn ở trong tập đó nhiều nhất là $\mu(\mu + \frac{\lambda}{d}(1 - \mu))^t$ (@lem:inap-expander-walk).
- Với một $\delta > 0$ nào đó, không thuật toán xấp xỉ nào tìm được các clique với tỉ số $N^{-\delta}$ trong các đồ thị có $N$ đỉnh, nếu $\mathrm{P} \neq \mathrm{NP}$ (@thm:inap-clique).
- Theo định lý Raz, với mỗi $\eta$ sao cho $0 < \eta < 1$, có các bảng chữ cái cố định sao cho việc phân biệt các thể hiện của bài toán phủ nhãn có giá trị $1$ với các thể hiện có giá trị nhiều nhất là $\eta$ là $\mathrm{NP}$-khó (@cor:inap-label-cover). Vậy phủ tập hợp không có tỉ số hằng số nào nếu $\mathrm{P} \neq \mathrm{NP}$ (@cor:inap-set-cover).
- Theo định lý Håstad, các tỉ số sau là không thể đạt được với mỗi $\varepsilon > 0$, nếu $\mathrm{P} \neq \mathrm{NP}$: $\frac78 + \varepsilon$ cho MAX-3SAT, $\frac76 - \varepsilon$ cho phủ đỉnh và $\frac{16}{17} + \varepsilon$ cho MAX-CUT với các cạnh song song (@cor:inap-hastad).
- Cho các trọng số $w_{ij} \geq 0$ và $\varepsilon \in (0, \frac12)$ là các số hữu tỉ. Theo kết quả @eq:inap-accuracy về các bài toán quy hoạch nửa xác định, một thuật toán với các bit ngẫu nhiên và thời gian đa thức tìm được một lát cắt có trọng số trung bình ít nhất là $(\alpha - \varepsilon)\, \mathrm{maxcut}(G)$. Ở đây $\alpha = 0.878567\dots$ (@thm:inap-goemans-williamson).
- Nếu giả thuyết trò chơi duy nhất đúng, thì tỉ số $\alpha + \varepsilon$ là $\mathrm{NP}$-khó đối với MAX-CUT với mỗi $\varepsilon > 0$ (@thm:inap-kkmo).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{opt}(x)$ | giá trị tốt nhất của một nghiệm chấp nhận được của $x$ | @sec:inap-ratios |
| $\rho$ | tỉ số xấp xỉ | @sec:inap-ratios |
| $\varepsilon_0$ | tỉ lệ các mệnh đề tuyển bị vi phạm trong các thể hiện “không” của MAX-3SAT | @sec:inap-gaps |
| $\mathrm{Gap}_{c, s}(P)$ | bài toán khoảng cách với các cận $c$ và $s$ | @sec:inap-gaps |
| $\Gamma$, $\mathrm{val}(\Gamma)$ | một thể hiện của bài toán phủ nhãn và giá trị của nó | @sec:inap-label-cover |
| $\Gamma^k$ | trò chơi với $k$ câu hỏi cùng một lúc | @sec:inap-label-cover |
| $\mathrm{sdp}(G)$ | giá trị lớn nhất của bài toán quy hoạch với các vectơ | @sec:inap-goemans-williamson |
| $\alpha$ | tỉ số $0.878567\dots$ của mặt phẳng ngẫu nhiên | @sec:inap-goemans-williamson |
