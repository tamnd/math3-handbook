---
title: "Tóm tắt"
source: content/F13-proof-theory/11-predicativity/summary.md
source_hash: "9ef23d62"
translator: agent
reviewed_by: ""
---

- Hàm $\varphi_{\alpha}$ liệt kê các điểm bất động chung của mọi $\varphi_{\gamma}$ với $\gamma < \alpha$, và $\varphi_0(\beta) = \omega^{\beta}$. Tất cả các hàm này đều là hàm chuẩn tắc (@thm:pdic-veblen-normal). Để so sánh hai giá trị, trước hết ta so sánh các chỉ số (@prop:pdic-compare).
- Số $\Gamma_0$ là số thứ tự $\alpha$ nhỏ nhất với $\varphi_{\alpha}(0) = \alpha$. Ở dưới nó, các tổng và các giá trị của $\varphi$ không dẫn ra ngoài (@prop:pdic-gamma-closed).
- Mỗi số thứ tự dưới $\Gamma_0$ có một dạng chuẩn duy nhất, và dạng này là một mã hữu hạn (@thm:pdic-normal-form). Một chương trình so sánh hai mã (@alg:pdic-compare).
- Trên $\mathsf{RCA}_0$, mệnh đề “nếu $X$ là một thứ tự tốt thì $\omega^X$ cũng là một thứ tự tốt” tương đương với $\mathsf{ACA}_0$ (@thm:pdic-girard-hirst). Một lũy thừa tốn một bước nhảy.
- Giải tích phân tầng xếp các tập hợp vào các tầng. Các trường hợp riêng của $\forall X^{\beta} F$ có hạng nhỏ hơn hạng của chính công thức ấy (@lem:pdic-instance-rank).
- Việc hạ các hạng cắt từ $\beta + \omega^{\gamma}$ xuống $\beta$ đổi chiều cao $\alpha$ thành $\varphi_{\gamma}(\alpha)$ (@thm:pdic-predicative-elimination).
- Vậy từ các số thứ tự dưới $\Gamma_0$, ta chỉ đạt tới các số thứ tự dưới $\Gamma_0$ (@thm:pdic-gamma-upper). Việc $\Gamma_0$ là giới hạn chính xác là một định lý về một số hệ nhất định (@thm:pdic-gamma-lower). Việc toán học có tính vị từ kết thúc ở đó là một luận đề, và luận đề ấy còn được tranh cãi.
- Trong vô hạn cây hữu hạn có một cây nhúng được vào một cây đứng sau nó (@thm:pdic-kruskal). Điều này kéo theo rằng $\Gamma_0$ được sắp thứ tự tốt (@thm:pdic-kruskal-gamma).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi_{\alpha}(\beta)$ | các hàm Veblen; $\varphi_1(\beta) = \varepsilon_{\beta}$ | @sec:pdic-veblen |
| $\Gamma_0$ | số thứ tự $\alpha$ nhỏ nhất với $\varphi_{\alpha}(0) = \alpha$ | @sec:pdic-veblen |
| $\omega^X$, $\varepsilon_X$ | các thứ tự dựng từ một thứ tự tuyến tính $X$ | @sec:pdic-girard-hirst |
| $X^{\beta}$, $\forall X^{\beta}$ | biến cho các tập ở những tầng dưới $\beta$ | @sec:pdic-ramified |
| $\mathsf{RA}_{\alpha}$ | hệ của giải tích phân tầng với các biến $X^{\beta}$ cho $\beta \le \alpha$ | @sec:pdic-gamma |
| $\mathrm{TI}_{\sqsubset}(X)$ | phép quy nạp dọc theo $\sqsubset$ cho tập $X$ | @sec:pdic-gamma |
| $h(T)$ | số thứ tự của cây $T$ | @sec:pdic-kruskal |
