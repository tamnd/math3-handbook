---
title: Tóm tắt
source: content/N5-complex-analysis/10-riemann-mapping/summary.md
source_hash: "db9f9786"
translator: agent
reviewed_by: ""
---

- Một dãy vét cạn của miền $U$ bởi các tập compact cho một mêtric trên $C(U)$ mà sự hội tụ theo nó là sự hội tụ đều địa phương (@def:rmt-exhaustion, @prop:rmt-metric). Không gian này đầy đủ, và $H(U)$ đóng trong nó (@thm:rmt-complete).
- Một họ là bị chặn địa phương nếu nó bị chặn trên mỗi tập compact, và là chuẩn tắc nếu mọi dãy có một dãy con hội tụ đều địa phương (@def:rmt-locally-bounded, @def:rmt-normal-family). Theo các ước lượng Cauchy, một họ bị chặn địa phương là đồng liên tục trên các tập compact (@prop:rmt-equicontinuous).
- Định lý Montel: một họ bị chặn địa phương trong $H(U)$ là chuẩn tắc (@thm:rmt-montel). Chiều ngược lại cũng đúng.
- Trên một miền đơn liên, một hàm đơn ánh không có không điểm có một căn bậc hai đơn ánh có ảnh rời với tập đối của ảnh đó (@prop:rmt-square-root). Giới hạn đều địa phương của các ánh xạ đơn ánh là đơn ánh hoặc hằng (@thm:rmt-injective-limit).
- Định lý ánh xạ Riemann: một miền đơn liên $U \ne \mathbb{C}$ có đúng một ánh xạ bảo giác lên $\mathbb{D}$ với $f(a) = 0$ và $f'(a) > 0$ (@thm:rmt-riemann-mapping, @thm:rmt-uniqueness). Vậy có hai lớp miền đơn liên (@cor:rmt-two-classes).
- Chứng minh lấy ánh xạ đơn ánh vào đĩa có $|f'(a)|$ lớn nhất. Nó tồn tại theo định lý Montel, và nó là toàn ánh, vì một căn bậc hai và hai ánh xạ của đĩa sẽ làm $|f'(a)|$ lớn hơn (@prop:rmt-extremal, @prop:rmt-onto, @eq:rmt-koebe-derivative).
- Với một miền, các điều kiện sau là tương đương (@thm:rmt-simply-connected). Miền đó đơn liên; chỉ số của mỗi đường cong đóng đối với mỗi điểm bên ngoài bằng $0$; mọi hàm chỉnh hình có nguyên hàm; mọi hàm không có không điểm có lôgarit, hoặc có căn bậc hai.
- Ánh xạ của một miền Jordan thác triển thành một phép đồng phôi giữa các bao đóng (@thm:rmt-caratheodory). Hàm Koebe ánh xạ $\mathbb{D}$ lên $\mathbb{C} \setminus (-\infty, -\frac14]$ (@def:rmt-koebe-function). Mọi ảnh đơn diệp chuẩn hóa đều chứa $D(0, \frac14)$ (@thm:rmt-koebe-quarter). Vậy bán kính bảo giác nằm giữa $d$ và $4d$ (@cor:rmt-conformal-radius).
- Phép lặp Koebe lặp lại bước căn bậc hai tại điểm biên gần nhất. Nó hội tụ tới ánh xạ Riemann, và bổ đề Schwarz cho các cận hai phía của $f'(a)$ tại mỗi bước (@alg:rmt-koebe, @prop:rmt-koebe-bracket, @thm:rmt-koebe-converges).
