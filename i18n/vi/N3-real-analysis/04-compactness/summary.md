---
title: Tóm tắt
source: content/N3-real-analysis/04-compactness/summary.md
source_hash: "67756810"
translator: agent
reviewed_by: ""
---

- Một phủ mở của một tập là một họ các tập mở có hợp chứa tập đó, và một tập là compact khi mỗi phủ mở có một phủ con hữu hạn (@def:cpt-compact). Các tập hữu hạn là compact, còn $(0, 1]$ và $\mathbb{N}$ với mêtric rời rạc thì không. Một tập compact là đóng và bị chặn (@prop:cpt-closed-bounded), một tập con đóng của một tập compact là compact (@prop:cpt-closed-subset), và tính compact không phụ thuộc vào không gian bao quanh tập (@prop:cpt-intrinsic).
- Một tập là compact theo dãy khi mỗi dãy trong nó có một dãy con hội tụ trong nó (@def:cpt-sequentially-compact). Các tập con đóng bị chặn của $\mathbb{R}^m$ có tính chất này (@prop:cpt-rm-sequential), và mỗi không gian compact theo dãy là đầy đủ (@prop:cpt-sequential-complete).
- Một tập là hoàn toàn bị chặn khi nó có một $\varepsilon$-lưới hữu hạn với mỗi $\varepsilon > 0$ (@def:cpt-totally-bounded). Các tập bị chặn của $\mathbb{R}^m$ là hoàn toàn bị chặn, còn hình cầu đóng đơn vị của $\ell^2$ thì không (@ex:cpt-l2-ball-not-tb). Phương pháp tham lam @alg:cpt-greedy-net tìm một $\varepsilon$-lưới của một tập hữu hạn với không quá $N(A, \varepsilon/2)$ điểm (@prop:cpt-greedy-net).
- Mỗi phủ mở của một tập compact theo dãy có một số Lebesgue (@thm:cpt-lebesgue-number). Nhờ đó, một tập của một không gian mêtric là compact khi và chỉ khi nó compact theo dãy, và khi và chỉ khi nó đầy đủ và hoàn toàn bị chặn (@thm:cpt-sequential-equivalence). Trong một không gian đầy đủ, các tập compact là các tập đóng hoàn toàn bị chặn (@cor:cpt-closed-totally-bounded), và mỗi không gian compact là khả li (@prop:cpt-separable).
- Một tập con của $\mathbb{R}^m$ là compact khi và chỉ khi nó đóng và bị chặn (@thm:cpt-heine-borel), với một chứng minh thứ hai bằng phép chia đôi. Trong $\ell^2$, hình cầu đóng đơn vị đóng, bị chặn và không compact (@prop:cpt-l2-ball), trong khi khối lập phương Hilbert là compact (@prop:cpt-hilbert-cube) vì các phần đuôi của nó nhỏ với mọi điểm của nó cùng một lúc.
- Một không gian mêtric là compact khi và chỉ khi mỗi họ các tập đóng có tính chất giao hữu hạn đều có giao khác rỗng (@prop:cpt-fip). Vậy các tập compact khác rỗng lồng nhau có một điểm chung (@cor:cpt-nested-compact). Tích của hai không gian compact là compact (@prop:cpt-product-two). Lập luận đường chéo chỉ ra rằng một tích đếm được các không gian compact với mêtric @eq:cpt-product-metric là compact (@thm:cpt-countable-product).
- Tập Cantor $C$ là phần còn lại của $[0, 1]$ khi ta bỏ các khoảng mở một phần ba ở giữa lặp đi lặp lại (@def:cpt-cantor-set). Các điểm của nó là các số có chữ số tam phân 0 và 2 (@prop:cpt-cantor-digits). Nó compact, không có điểm cô lập, không chứa khoảng nào và không đếm được (@thm:cpt-cantor-set). Số chiều đếm hộp của nó là $\log 2 / \log 3$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N(A, \varepsilon)$ | số phủ, cỡ nhỏ nhất của một $\varepsilon$-lưới của $A$ với các điểm thuộc $A$ | @sec:cpt-totally-bounded |
| $H$ | khối lập phương Hilbert, các dãy $x$ với $0 \le x_n \le 1/n$, với mêtric của $\ell^2$ | @sec:cpt-heine-borel |
| $C$ | tập Cantor, các điểm của [0, 1] có chữ số tam phân 0 và 2 | @sec:cpt-cantor-set |
