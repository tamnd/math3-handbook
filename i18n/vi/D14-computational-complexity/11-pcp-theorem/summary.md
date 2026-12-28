---
title: "Tóm tắt"
source: content/D14-computational-complexity/11-pcp-theorem/summary.md
source_hash: "8fa5013b"
translator: agent
reviewed_by: ""
---

- Một tập thuộc $\mathrm{PCP}(r, q)$ nếu tập đó có một bộ kiểm chứng chạy trong thời gian đa thức với $r(n)$ đồng xu và đọc $q(n)$ bit của một chứng minh. Với mỗi từ thuộc tập, có một chứng minh mà bộ kiểm chứng luôn chấp nhận. Với mỗi từ khác, bộ kiểm chứng bác bỏ mỗi chứng minh với xác suất ít nhất là $\frac12$ (@def:pcpg-verifier).
- Bao hàm $\mathrm{NP} \subseteq \mathrm{PCP}(O(\log n), O(1))$ đúng khi và chỉ khi có các hằng số $q \geq 1$ và $0 < \varepsilon < 1$ sao cho việc phân biệt $\mathrm{val}(I) = 1$ với $\mathrm{val}(I) \leq 1 - \varepsilon$ là $\mathrm{NP}$-khó, đối với các ràng buộc trên $q$ bit (@thm:pcpg-equivalence).
- Một đồ thị ràng buộc có ít nhất một cạnh và không có khuyên có thể biến đổi thành $130$-chính quy với $\lambda \leq 122 + 5 \sqrt 2$ và $65$ khuyên được thỏa mãn tại mỗi đỉnh. Giá trị không thỏa mãn giảm nhiều nhất $4200$ lần, và giá trị $0$ vẫn là $0$ (@lem:pcpg-degree, @lem:pcpg-expanderize).
- Cho $G$ là một đồ thị ràng buộc $d$-chính quy với $\lambda(G) \leq \lambda < d$ và ít nhất một khuyên tại mỗi đỉnh, trong đó mỗi chữ cái thỏa mãn ràng buộc của mỗi khuyên. Khi đó $\mathrm{UNSAT}(G^t) \geq \beta \sqrt t \min(\mathrm{UNSAT}(G), \frac1t)$ với mọi $t \geq 1$, trong đó $\beta > 0$ chỉ phụ thuộc vào $d$, $\lambda$, số khuyên và kích thước của bảng chữ cái (@thm:pcpg-powering).
- Nếu phép kiểm tra tính tuyến tính bác bỏ $f$ với xác suất $\delta$, thì $1 - 2 \delta = \sum_\alpha \hat f(\alpha)^3$, và có một hàm tuyến tính khác với $f$ trên nhiều nhất tỉ lệ $\delta$ các điểm (@thm:pcpg-blr).
- Mỗi tập trong $\mathrm{NP}$ có một bộ kiểm chứng với số đồng xu là đa thức và $112$ câu hỏi (@thm:pcpg-exponential). Một lần chạy trên một hệ phương trình bậc hai đọc $8$ bit và bác bỏ mỗi chứng minh với xác suất ít nhất là $\frac{1}{20}$ nếu hệ không có nghiệm (@lem:pcpg-long-proof).
- Có một bộ kiểm tra phép gán với $10$ bit và độ mạnh $\frac{1}{20}$ cho mọi mạch (@lem:pcpg-tester). Nhờ bộ kiểm tra này, một bảng chữ cái có nhiều nhất $2^h$ chữ cái trở thành một bảng có $1024$ chữ cái. Giá trị không thỏa mãn giảm nhiều nhất $1600$ lần, và số cạnh tăng lên với một thừa số chỉ phụ thuộc vào $h$ (@thm:pcpg-composition).
- Một vòng biến một đồ thị ràng buộc $G$ trên $\{0,1\}^{10}$ có ít nhất một cạnh và không có khuyên thành một đồ thị cùng loại có nhiều nhất $K |E|$ cạnh. Giá trị không thỏa mãn của đồ thị mới ít nhất là $\min(2 \, \mathrm{UNSAT}(G), \gamma)$, và giá trị $0$ vẫn là $0$ (@thm:pcpg-round).
- Ta có $\mathrm{NP} = \mathrm{PCP}(O(\log n), O(1))$ (@thm:pcpg-main).
- Có một số $\varepsilon > 0$ sao cho việc phân biệt các công thức $3$-CNF thỏa được với những công thức mà mỗi phép gán vi phạm ít nhất tỉ lệ $\varepsilon$ các mệnh đề tuyển là $\mathrm{NP}$-khó. Kết quả này đúng với các mệnh đề tuyển có đúng ba literal trên ba biến khác nhau (@cor:pcpg-max-three-sat).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{PCP}(r, q)$ | các tập có một bộ kiểm chứng với $r$ đồng xu và $q$ câu hỏi | @sec:pcpg-verifiers |
| $\mathrm{val}(I)$ | tỉ lệ lớn nhất các ràng buộc của $I$ mà một phép gán thỏa mãn | @sec:pcpg-verifiers |
| $G = (V, E, \Sigma, C)$ | một đồ thị ràng buộc với bảng chữ cái $\Sigma$ và các ràng buộc $C$ | @sec:pcpg-constraint-graphs |
| $\mathrm{UNSAT}(G)$ | tỉ lệ nhỏ nhất các cạnh của $G$ mà một phép gán vi phạm | @sec:pcpg-constraint-graphs |
| $\lambda(G)$ | giá trị tuyệt đối lớn nhất của một trị riêng của $G$ khác với trị riêng thứ nhất | @sec:pcpg-constraint-graphs |
| $G^t$ | lũy thừa của $G$, với một cạnh cho mỗi hành trình gồm $t$ bước | @sec:pcpg-powering |
| $\beta$, $\kappa$ | các hằng số của phép khuếch đại khoảng cách | @sec:pcpg-powering |
| $\mathrm{dist}(f)$ | khoảng cách từ $f$ tới một hàm tuyến tính gần nhất | @sec:pcpg-linearity |
| $\chi_\alpha$ | hàm $(-1)^{\alpha \cdot x}$ của $x$ | @sec:pcpg-linearity |
| $\hat f(\alpha)$ | hệ số Fourier của $f$ tại $\alpha$ | @sec:pcpg-linearity |
| $\Sigma_0$ | bảng chữ cái $\{0, 1\}^{10}$ | @sec:pcpg-testers |
| $H(a)$ | từ dài của chữ cái $a$ | @sec:pcpg-composition |
| $\gamma$, $K$ | mức của giá trị không thỏa mãn mà tại đó các vòng dừng lại, và thừa số tăng kích thước trong một vòng | @sec:pcpg-proof |
