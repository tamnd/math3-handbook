---
title: "Tóm tắt"
source: content/C5-data-analysis/10-random-projections/summary.md
source_hash: "c3653767"
translator: agent
reviewed_by: ""
---

- Một phép chiếu ngẫu nhiên Gauss là ánh xạ $f(x) = Gx/\sqrt{k}$, trong đó ma trận $G$ cỡ $k \times d$ có các phần tử độc lập có phân phối chuẩn tắc (@def:jll-random-projection, @alg:jll-gaussian). Tính trung bình, nó giữ nguyên mỗi bình phương độ dài.
- Một biến ngẫu nhiên là dưới Gauss với phương sai đại diện $\sigma^2$ khi hàm sinh mômen của nó không vượt quá $e^{\sigma^2 t^2/2}$ (@def:jll-subgaussian). Các biến chuẩn và các biến bị chặn có trung bình 0 là dưới Gauss (@prop:jll-gaussian-bounded). Các đuôi giảm như $2e^{-s^2/(2\sigma^2)}$ (@prop:jll-subgaussian-tail), và phương sai đại diện của các số hạng độc lập cộng lại với nhau (@thm:jll-subgaussian-sum). Bất đẳng thức Hoeffding suy ra từ đó.
- Với $x$ cố định, $\lVert Gx \rVert^2 / \lVert x \rVert^2$ có phân phối $\chi^2(k)$, và $P(\lvert Q/k - 1 \rvert \ge \varepsilon) \le 2 e^{-k(\varepsilon^2/2 - \varepsilon^3/3)/2}$ (@thm:jll-chi-squared). Các ma trận dấu và các ma trận dấu thưa thỏa mãn cùng cận đó (@prop:jll-signs, @alg:jll-signs).
- Bổ đề Johnson-Lindenstrauss: $k \ge 4 \ln n / (\varepsilon^2/2 - \varepsilon^3/3)$ hàng giữ mọi bình phương khoảng cách của $n$ điểm trong phạm vi $1 \pm \varepsilon$ với xác suất ít nhất $1/n$, trong số chiều bất kỳ (@thm:jll-lemma). Nói chung, không ánh xạ nào làm tốt hơn $c \, \varepsilon^{-2} \ln n$ (@prop:jll-lower-bound).
- Tồn tại một $\rho$-lưới của mặt cầu $S^{d-1}$ với nhiều nhất $(1 + 2/\rho)^d$ điểm (@thm:jll-net). Cùng với @lem:jll-net-norm, nó chứng tỏ rằng $m$ hàng Gauss, cỡ $(d + \ln(1/\delta))/\varepsilon^2$, nhúng toàn bộ một không gian con có số chiều $d$ (@def:jll-subspace-embedding, @thm:jll-subspace).
- Phác thảo rồi giải thay $\min \lVert Xb - y \rVert$ bằng $\min \lVert S(Xb - y) \rVert$. Nếu $S$ nhúng không gian cột của $[X \ y]$, thì bình phương phần dư nằm trong phạm vi thừa số $(1 + \varepsilon)/(1 - \varepsilon)$ của bình phương phần dư nhỏ nhất (@def:jll-sketch, @thm:jll-sketch, @alg:jll-sketch-ls). Bản phác thảo cũng cho một bộ tiền điều kiện.
- Bộ tìm ảnh của SVD ngẫu nhiên chiếu các hàng của $A$ một cách ngẫu nhiên. Các láng giềng gần nhất trong không gian đã chiếu là gần nhất sai khác thừa số $(1 + \varepsilon)/(1 - \varepsilon)$, và @alg:jll-knn-recall đo xem nó giữ được bao nhiêu láng giềng gần nhất.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G$ | ma trận chuẩn tắc $k \times d$ của một phép chiếu ngẫu nhiên | @sec:jll-opening |
| $\varepsilon$ | độ méo: các bình phương độ dài nằm trong phạm vi các thừa số $1 \pm \varepsilon$ | @sec:jll-opening |
| $\operatorname{subG}(\sigma^2)$ | các biến ngẫu nhiên dưới Gauss với phương sai đại diện $\sigma^2$ | @sec:jll-subgaussian |
| $\chi^2(k)$ | phân phối khi bình phương với $k$ bậc tự do | @sec:jll-norm |
| $S$ | một ma trận phác thảo, ngẫu nhiên với $m$ hàng và $n$ cột | @sec:jll-subspace |
