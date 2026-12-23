---
title: "Tóm tắt"
source: content/T5-local-fields/01-absolute-values/summary.md
source_hash: "cb78b68a"
translator: agent
reviewed_by: ""
---

- Trên một trường đặc số $p > 0$, mọi giá trị tuyệt đối đều là phi Archimedes, và một mở rộng đại số của một trường hữu hạn chỉ có giá trị tuyệt đối tầm thường (@prop:labs-characteristic-p). Một chỗ là một lớp các giá trị tuyệt đối không tầm thường tương đương với nhau (@def:labs-place).
- Trong một trường có giá trị tuyệt đối phi Archimedes, mỗi điểm của một đĩa là một tâm, hai đĩa lồng nhau hoặc rời nhau, và mọi đĩa đều vừa mở vừa đóng (@prop:labs-discs). Các đĩa của $\mathbb{Z}_p$ là các nút của một cây.
- Với $v(x) = -\log_c \lvert x \rvert$, các độ lớn trở thành các cấp. Đĩa đơn vị là một vành định giá, và nó xác định chỗ (@prop:labs-same-ring). Nhóm giá trị là rời rạc hoặc trù mật (@prop:labs-value-group).
- Hữu hạn chỗ khác nhau thì độc lập với nhau: có một phần tử gần các phần tử cho trước tại tất cả các chỗ đó (@thm:labs-weak-approximation). Với $\mathbb{Q}$, @alg:labs-approximate tìm ra phần tử này.
- Các chỗ của $k(t)$ tầm thường trên $k$ là $\infty$ và các đa thức bất khả quy có hệ số cao nhất 1 (@thm:labs-rational-places). Tổng các cấp với các bậc làm trọng số bằng $0$ (@prop:labs-product-formula), và @alg:labs-orders tính các cấp này.
- Với mọi bán kính $r > 0$, độ lớn của hạng tử lớn nhất là một chuẩn có tính nhân trên $K[x]$ (@thm:labs-gauss-norm). Kết quả này bao hàm bổ đề Gauss.
- Một trường đầy đủ với một giá trị tuyệt đối Archimedes là $\mathbb{R}$ hoặc $\mathbb{C}$ (@thm:labs-archimedean). Vậy mọi giá trị tuyệt đối Archimedes đều đến từ một phép nhúng vào $\mathbb{C}$ (@cor:labs-archimedean-embedding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $k((t))$ | trường các chuỗi Laurent trên $k$ | @sec:labs-definition |
| $D(a, r)$ | đĩa đóng $\lvert x - a \rvert \leq r$ | @sec:labs-geometry |
| $D^{-}(a, r)$ | đĩa mở $\lvert x - a \rvert < r$ | @sec:labs-geometry |
| $v(x)$ | định giá $-\log_c \lvert x \rvert$ | @sec:labs-valuation |
| $v_K$ | định giá của $K$ với nhóm giá trị $\mathbb{Z}$ | @sec:labs-valuation |
| $\mathcal{O}_K$ | vành định giá $\lvert x \rvert \leq 1$ | @sec:labs-valuation |
| $\mathfrak{m}_K$ | iđêan tối đại $\lvert x \rvert < 1$ | @sec:labs-valuation |
| $k$ | trường thặng dư $\mathcal{O}_K/\mathfrak{m}_K$ của một trường có giá trị tuyệt đối $K$ | @sec:labs-valuation |
| $\operatorname{ord}_P(f)$ | số mũ của $P$ trong $f$ | @sec:labs-rational-functions |
| $\operatorname{ord}_\infty(f)$ | bậc của mẫu số trừ bậc của tử số | @sec:labs-rational-functions |
| $\lVert g \rVert_r$ | chuẩn Gauss với bán kính $r$ | @sec:labs-gauss-norm |
| $\lVert g \rVert$ | chuẩn Gauss với $r = 1$ | @sec:labs-gauss-norm |
