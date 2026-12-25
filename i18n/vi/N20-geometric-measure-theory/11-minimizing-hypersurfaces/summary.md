---
title: "Tóm tắt"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/summary.md
source_hash: "28473b98"
translator: agent
reviewed_by: ""
---

- Một tập cực tiểu hóa có chu vi nhỏ nhất trong mọi tập khác nó chỉ trong một tập compact (@def:mnsr-minimizer). Một nhát cắt cho thấy rằng một góc, một chữ thập và một dải rộng không phải là các tập cực tiểu hóa.
- Trong một hình cầu nhỏ quanh một điểm biên, $E$, phần bù của nó và chu vi có các cận từ hai phía (@prop:mnsr-density). Giới hạn của các tập cực tiểu hóa là các tập cực tiểu hóa, còn các chu vi và các biên hội tụ (@thm:mnsr-compactness).
- Một biên Lipschitz là trơn và thỏa mãn phương trình mặt cực tiểu (@thm:mnsr-lipschitz-smooth). Miền ở dưới mỗi nghiệm là một tập cực tiểu hóa (@thm:mnsr-graph-minimizes).
- Độ dôi có định hướng nhỏ trong một hình cầu cho một đồ thị trơn (@thm:mnsr-epsilon). Vậy tập kỳ dị là đóng và có độ đo không đối với $\mathcal{H}^{n-1}$ (@cor:mnsr-reduced-regular).
- Thương $r^{1-n} P(E; B(x, r))$ không giảm, và các phép phóng to cho các nón cực tiểu hóa (@thm:mnsr-cones). Một điểm là chính quy khi và chỉ khi một nón phóng to là một nửa không gian, hoặc mật độ là $1$ (@cor:mnsr-regular-cone).
- Nếu $\mathbb{R}^k$ không có nón cực tiểu hóa kỳ dị nào với $k < N$ thì tập kỳ dị có số chiều không quá $n - N$ khi $n \ge N$ (@thm:mnsr-dimension-reduction).
- Hai tập cực tiểu hóa $E \subset F$ chạm nhau tại một điểm chính quy cho cả hai thì trùng nhau ở gần điểm đó (@prop:mnsr-maximum-principle). Các nón cực tiểu hóa trong $\mathbb{R}^2$ và $\mathbb{R}^3$ là các nửa không gian (@prop:mnsr-cones-low).
- Một ràng buộc về thể tích hoặc một vật cản cho một tập gần cực tiểu hóa (@prop:mnsr-volume, @prop:mnsr-obstacle).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P(E; U)$ | chu vi của $E$ trong $U$ | @sec:mnsr-minimizers |
| $\partial^* E$, $\nu_E$ | biên rút gọn của $E$ và pháp tuyến ngoài của nó | @sec:mnsr-minimizers |
| $\operatorname{reg}(E)$ | các điểm mà ở gần chúng, biên của $E$ là trơn và $E$ là một phía của nó | @sec:mnsr-epsilon |
| $\operatorname{sing}(E)$ | các điểm biên còn lại trong $U$ | @sec:mnsr-epsilon |
| $\mathbf{e}(E; x, r, \nu)$ | độ dôi có định hướng trong $B(x, r)$ đối với hướng $\nu$ | @sec:mnsr-epsilon |
| $E_{x,r}$ | tập $E$, phóng to tại $x$ theo hệ số $1/r$ | @sec:mnsr-cones |
| $\Theta(E, x)$, $\Theta_\infty(E)$ | mật độ của biên tại $x$, và mật độ tại vô cực | @sec:mnsr-cones |
