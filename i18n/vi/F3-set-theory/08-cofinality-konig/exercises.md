---
title: Bài tập
source: content/F3-set-theory/08-cofinality-konig/exercises.md
source_hash: "b109dfe6"
translator: agent
reviewed_by: ""
---

::: exercise exr:cof-small-ordinals {level=1}
Hãy tìm độ đồng cuối của mỗi số thứ tự: $0$, $7$, $\omega + 3$, $\omega \cdot 2$, $\omega^2$, $\omega^\omega + \omega$, $\omega_1 + \omega$ và $\omega_1 \cdot 2$.
:::

::: exercise exr:cof-which-regular {level=1}
Hãy cho biết bản số nào sau đây là chính quy, và cho độ đồng cuối của mỗi bản số: $\aleph_0$, $\aleph_5$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega \cdot 2}$, $\aleph_{\omega_1}$ và $\aleph_{\omega_1 + 1}$.
:::

::: exercise exr:cof-cofinal-subsets {level=1}
Tập con nào sau đây của $\omega + \omega$ là đồng cuối: $\{\omega\}$, tập các số chẵn, $\{\omega + n^2 : n < \omega\}$, $\{\omega + 1\}$ và $(\omega + \omega) \setminus \omega$?
:::

::: exercise exr:cof-finite-sums {level=1}
1. Hãy tính $\sum_i \kappa_i$ và $\prod_i \lambda_i$ với $\kappa = (1, 2, 3)$ và $\lambda = (2, 3, 4)$, và với $\kappa = (0, 0, 0)$ và $\lambda = (1, 1, 1)$.
2. Với $\kappa = \lambda = (2, 2)$, hãy so sánh $\sum_i \kappa_i$ với $\prod_i \lambda_i$.
3. Với $\kappa_n = \lambda_n = 1$ và $n < \omega$, hãy so sánh $\sum_n \kappa_n$ với $\prod_n \lambda_n$. Giả thiết nào của định lý König không thỏa trong phần 2 và phần 3?
:::

::: exercise exr:cof-cof-cof {level=2}
Hãy chứng minh phần 2 của @prop:cof-cof-cof: $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$. Hãy hợp thành một ánh xạ đồng cuối tăng ngặt từ $\operatorname{cf} \alpha$ vào $\alpha$ với một ánh xạ như thế từ $\operatorname{cf} \operatorname{cf} \alpha$ vào $\operatorname{cf} \alpha$.
:::

::: exercise exr:cof-aleph-indices {level=2}
Hãy tìm $\operatorname{cf} \omega_{\omega + \omega}$, $\operatorname{cf} \omega_{\omega_1}$, $\operatorname{cf} \omega_{\omega_\omega}$ và $\operatorname{cf} \omega_{\omega_1 + 1}$.
:::

::: exercise exr:cof-konig-finite {level=2}
Hãy chứng minh định lý König cho các họ hữu hạn các số tự nhiên bằng quy nạp theo số chỉ số: nếu $\kappa_i < \lambda_i$ với $i < n$ thì $\sum_{i < n} \kappa_i < \prod_{i < n} \lambda_i$.
:::

::: exercise exr:cof-omega1-omega {level=2}
Hãy tìm $\operatorname{cf} (\omega_1 \cdot \omega)$ và $\operatorname{cf} (\omega \cdot \omega_1)$. Trước hết hãy viết mỗi tích dưới dạng một cận trên nhỏ nhất.
:::

::: exercise exr:cof-compute {level=2 compute=true}
1. Hãy dùng `Cof` và `Seq` của @alg:cof-ordinal để tìm độ đồng cuối và các số hạng $\alpha[0], \dots, \alpha[3]$ cho $\omega^2 \cdot 3$, $\omega^3 + \omega$, $\omega^5$ và $\omega^\omega$.
2. Hãy chứng minh rằng một số thứ tự $0 < \alpha < \omega^\omega$ có độ đồng cuối $\omega$ đúng khi số hạng cuối của dạng chuẩn của nó có số mũ dương.
:::

::: exercise exr:cof-strong-limits {level=2}
1. Hãy chỉ ra rằng $\aleph_1$ không phải là một bản số giới hạn mạnh.
2. Hãy chỉ ra rằng $\beth_\omega$ là một bản số giới hạn mạnh kỳ dị.
3. Hãy chỉ ra rằng dưới $\mathsf{GCH}$, $\aleph_\omega$ là một bản số giới hạn mạnh.
:::

::: exercise exr:cof-successor-countable {level=3}
Hãy chứng minh rằng $\aleph_1$ là chính quy với tiên đề chọn đếm được thay cho tiên đề chọn. Hãy dùng @prop:cho-countable-union, và cho biết chứng minh thực hiện vô hạn lần chọn ở đâu.
:::

::: exercise exr:cof-aleph-omega-power {level=3}
1. Hãy chỉ ra rằng $\sum_{n < \omega} \aleph_n = \aleph_\omega$.
2. Hãy áp dụng định lý König cho $\kappa_n = \aleph_n < \lambda_n = \aleph_{n + 1}$, và suy ra rằng $\aleph_\omega < \aleph_\omega^{\aleph_0}$.
3. Hãy so sánh chứng minh này với chứng minh của @thm:cof-power-cof.
:::

::: exercise exr:cof-continuum-values {level=3}
Hãy chứng minh rằng $2^{\aleph_0} \ne \aleph_{\omega + \omega}$. Sau đó hãy tìm mọi số thứ tự $\alpha$ mà các kết quả của chương này chứng minh được $2^{\aleph_0} \ne \aleph_\alpha$.
:::

::: exercise exr:cof-hausdorff-powers {level=3}
1. Hãy dùng @thm:cof-hausdorff để chứng minh rằng $\aleph_n^{\aleph_0} = \aleph_n \cdot 2^{\aleph_0}$ với mỗi $n < \omega$.
2. Hãy suy ra rằng $\aleph_n^{\aleph_0} = 2^{\aleph_0}$ khi $\aleph_n \le 2^{\aleph_0}$.
3. Dưới $\mathsf{GCH}$, hãy đối chiếu phần 1 với @prop:cof-gch-powers.
:::

::: exercise exr:cof-two-to-aleph-omega {level=3}
Hãy chứng minh rằng $\operatorname{cf} 2^{\aleph_\omega} > \aleph_\omega$. Hãy suy ra rằng $2^{\aleph_\omega} \ne \aleph_{\omega \cdot 2}$ và $2^{\aleph_\omega} \ne \aleph_{\omega_1}$.
:::

::: exercise exr:cof-konig-paper {level=4 source=konig1905}
Tại hội nghị năm 1904, König đã phát biểu một dạng yếu hơn của @thm:cof-konig: nếu $\kappa_0 < \kappa_1 < \kappa_2 < \dots$ là các bản số khác không thì $\sum_n \kappa_n < \prod_n \kappa_n$. Hãy suy ra dạng này từ @thm:cof-konig, và cho biết chứng minh cần $\kappa_0 \ne 0$ ở đâu. Hãy dùng nó để chứng minh $\aleph_\omega < \aleph_\omega^{\aleph_0}$. Sau đó hãy đọc bài báo năm 1905 của König, và so sánh lập luận của nó với chứng minh của @thm:cof-konig.
:::

::: exercise exr:cof-hausdorff-paper {level=4 source=hausdorff1908}
Hausdorff đã nghiên cứu độ đồng cuối của các thứ tự tuyến tính, không chỉ của các số thứ tự. Với một thứ tự tuyến tính $L$, gọi $\operatorname{cf} L$ là kiểu thứ tự nhỏ nhất của một tập con đồng cuối được sắp thứ tự tốt của $L$.

1. Hãy chứng minh bằng tiên đề chọn rằng mỗi thứ tự tuyến tính có một tập con đồng cuối được sắp thứ tự tốt.
2. Hãy chứng minh rằng $\operatorname{cf} L$ là $0$, $1$ hoặc một bản số chính quy.
3. Hãy tìm $\operatorname{cf} \mathbb{Q}$, $\operatorname{cf} \mathbb{R}$, và độ đồng cuối của thứ tự gồm $\mathbb{Q}$ theo sau là $\omega_1$.
:::

::: exercise exr:cof-easton-paper {level=4 source=easton1970}
1. Hãy chứng minh trong ZFC rằng hàm $\kappa \mapsto 2^\kappa$ thỏa hai điều kiện của @rem:cof-easton.
2. Cách chọn nào sau đây của $2^{\aleph_0}$ và $2^{\aleph_1}$ thỏa cả hai điều kiện: $(\aleph_2, \aleph_2)$; $(\aleph_3, \aleph_2)$; $(\aleph_{\omega_1}, \aleph_{\omega_1})$; $(\aleph_{\omega_1}, \aleph_{\omega_1 + 1})$?
:::
