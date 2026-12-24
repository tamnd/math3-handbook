---
title: Tóm tắt
source: content/G5-algebraic-topology/01-homotopy/summary.md
source_hash: "f8ed7111"
translator: agent
reviewed_by: ""
---

- Các đồng luân trên một không gian thương đến từ các đồng luân ở tầng trên tôn trọng phép dán (@cor:htpy-quotient-homotopy).
- Đồng luân là một quan hệ tương đương tôn trọng phép hợp thành (@thm:htpy-equivalence-relation, @prop:htpy-composition), và một ánh xạ từ $S^n$ đồng luân không khi và chỉ khi nó mở rộng được lên $D^{n+1}$ (@prop:htpy-nullhomotopic-extends).
- $\mathbb{R}^n \setminus \{ 0 \} \simeq S^{n-1}$, dải Möbius $\simeq S^1$, và các chữ cái in hoa rơi vào ba kiểu đồng luân (@prop:htpy-punctured-space, @ex:htpy-mobius, @ex:htpy-letters).
- Một phép co rút biến dạng cho một tương đương đồng luân (@lem:htpy-deformation-equivalence); xuyến và chai Klein bị thủng là $\simeq S^1 \vee S^1$, và không gian cái lược cho thấy điểm được giữ cố định là quan trọng (@ex:htpy-punctured-torus, @prop:htpy-comb-no-retraction).
- Mỗi ánh xạ là một tương đương đồng luân sau một phép bao hàm, qua trụ ánh xạ của nó (@thm:htpy-mapping-cylinder); các nón co rút được và $S(S^n) \cong S^{n+1}$ (@prop:htpy-cone-contractible, @prop:htpy-suspension-sphere).
- Co một không gian con co rút được có tính chất mở rộng đồng luân là một tương đương đồng luân (@thm:htpy-collapse), nên một đồ thị liên thông là một tổng nêm của $E - V + 1$ đường tròn (@prop:htpy-graph-wedge).
- Bỏ các điểm đập rút gọn một không gian $T_0$ hữu hạn về lõi của nó, và hai không gian $T_0$ hữu hạn có cùng kiểu đồng luân khi và chỉ khi các lõi của chúng đồng phôi (@thm:htpy-stong, @alg:htpy-core).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | đoạn đơn vị $[0, 1]$ | @sec:htpy-examples |
| $H_t$ | ánh xạ $x \mapsto H(x, t)$ của một đồng luân $H$ | @sec:htpy-examples |
| $f \simeq g$ | các ánh xạ $f$ và $g$ đồng luân với nhau | @sec:htpy-classes |
| $[X, Y]$ | tập các lớp đồng luân của các ánh xạ từ $X$ vào $Y$ | @sec:htpy-classes |
| $X \simeq Y$ | các không gian $X$ và $Y$ có cùng kiểu đồng luân | @sec:htpy-equivalence |
| $\Theta$ | đồ thị theta | @sec:htpy-retraction |
| $M_f$ | trụ ánh xạ của một ánh xạ $f$ | @sec:htpy-cylinder |
| $[x, s]$ | điểm của $M_f$ đến từ $(x, s)$ | @sec:htpy-cylinder |
| $C X$ | nón trên $X$ | @sec:htpy-cylinder |
| $S X$ | phép treo của $X$ | @sec:htpy-cylinder |
| $U_x$ | tập mở nhỏ nhất chứa một điểm $x$ của một không gian hữu hạn | @sec:htpy-finite |
| $x \le y$ | thứ tự của một không gian hữu hạn: $x \in U_y$ | @sec:htpy-finite |
| $\hat{U}_x$ | các điểm dưới $x$ trong một không gian hữu hạn | @sec:htpy-finite |
| $\hat{F}_x$ | các điểm trên $x$ trong một không gian hữu hạn | @sec:htpy-finite |
| $\mathcal{X}(K)$ | không gian mặt của một phức đơn hình $K$ | @sec:htpy-finite |
