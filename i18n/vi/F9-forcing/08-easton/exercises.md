---
title: "Bài tập"
source: content/F9-forcing/08-easton/exercises.md
source_hash: "14aea214"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $M$ là một mô hình bắc cầu đếm được của ZFC.

::: exercise exr:east-second-value {level=1}
Giả sử $2^{\aleph_0} = \aleph_4$. Trong các bản số $\aleph_3$, $\aleph_4$, $\aleph_5$, $\aleph_\omega$, $\aleph_{\omega + 1}$, $\aleph_{\omega_1}$ và $\aleph_{\omega_2}$, hai luật cho phép những bản số nào cho $2^{\aleph_1}$? Hãy mô tả mọi giá trị được phép.
:::

::: exercise exr:east-omega-one {level=1}
Chỉ ra rằng $2^{\aleph_0} = \aleph_{\omega_1}$ không vi phạm luật nào trong hai luật. Lũy thừa $2^{\aleph_0}$ có thể là một bản số kỳ dị nhỏ hơn hay không? Giá trị nhỏ nhất mà hai luật cho phép cho $2^{\aleph_1}$ là gì?
:::

::: exercise exr:east-cube {level=1}
Giả sử $2^{\aleph_0} = \aleph_2$. Tính $\aleph_2^{\aleph_0}$ và $\aleph_3^{\aleph_0}$ trong ZFC. Với mọi $n \ge 2$, bản số $\aleph_n^{\aleph_0}$ là gì?
:::

::: exercise exr:east-bad-tables {level=1}
Ba trong bốn kế hoạch sau không phải là hàm Easton. Hãy tìm ba kế hoạch đó, và nói luật độ đồng cuối không đúng tại bản số nào.

1. Kế hoạch $E(\aleph_0) = \aleph_2$ và $E(\aleph_1) = \aleph_{\omega_1}$.
2. Kế hoạch $E(\aleph_n) = \aleph_{\omega_n}$ với mọi $n \in \omega$.
3. Kế hoạch $E(\aleph_n) = \aleph_{\omega_{n + 1}}$ với mọi $n \in \omega$.
4. Kế hoạch $E(\aleph_{\omega + 1}) = \aleph_{\omega_5 + \omega}$.
:::

::: exercise exr:east-upper-values {level=2}
Cho $M$, $\kappa$, $\lambda$ và $G$ như trong @thm:east-one.

1. Cho $\kappa = \aleph_2$ và $\lambda = \aleph_{\omega_4}$. Tìm $2^\mu$ trong $M[G]$ với mọi bản số vô hạn $\mu$.
2. Chỉ ra rằng trong $M[G]$, các bản số $\mu$ thỏa mãn $2^\mu \ne \mu^+$ chính là các $\mu$ thỏa mãn $\kappa \le \mu < \lambda$ và $\mu^+ \ne \lambda$.
:::

::: exercise exr:east-equal-powers {level=2}
Giả sử GCH đúng trong $M$. Tìm một poset sao cho $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$ đúng trong mở rộng. Trong mô hình này có một song ánh từ $\mathcal{P}(\omega)$ lên $\mathcal{P}(\omega_1)$ không?
:::

::: exercise exr:east-strict {level=2}
Ta tìm một mô hình có $2^{\aleph_0} < 2^{\aleph_1}$ mà trong đó CH sai.

1. Tìm một mô hình như vậy bằng một hàm Easton có miền xác định gồm hai phần tử.
2. Tìm một mô hình như vậy bằng $\operatorname{Fn}(\lambda \times \omega, 2)$ trên một mô hình của GCH, với một $\lambda$ thích hợp. Bạn có thể dùng những $\lambda$ nào?
:::

::: exercise exr:east-size {level=2}
Giả sử GCH đúng, và cho $E$ là một hàm Easton.

1. Cho $\lambda \in \operatorname{dom}(E)$. Chỉ ra rằng $|\mathbb{P}_E^{\le \lambda}| = E(\lambda)$.
2. Cho $E(\aleph_n) = \aleph_{n + 2}$ với mọi $n \in \omega$. Chỉ ra rằng $|\mathbb{P}_E| = \aleph_{\omega + 1}$.
:::

::: exercise exr:east-constant {level=2}
1. Giả sử GCH đúng trong $M$. Tìm một mở rộng có cùng các bản số mà trong đó $2^{\aleph_n} = \aleph_{\omega + 1}$ với mọi $n \in \omega$. Tìm $2^{\aleph_{\omega + 1}}$ trong mở rộng này.
2. Chỉ ra trong ZFC: nếu $2^{\aleph_n} = \aleph_{\omega + 1}$ với mọi $n \in \omega$, thì $2^{\aleph_\omega} = \aleph_{\omega + 1}$.
:::

::: exercise exr:east-strong-limit {level=2}
Cho $\kappa$ là một bản số giới hạn mạnh có độ đồng cuối $\omega_1$, và giả sử $2^\mu = \mu^+$ với mọi $\mu < \kappa$ vô hạn. Chỉ ra rằng $\kappa^{\aleph_1} = 2^\kappa = \kappa^+$ và $\kappa^{\aleph_0} = \kappa$.
:::

::: exercise exr:east-konig-check {level=2}
Theo @thm:cof-power-cof, ta có $\kappa^{\operatorname{cf}(\kappa)} > \kappa$. Hãy chỉ ra trực tiếp từ các bước của @alg:east-calculator rằng câu trả lời của thuật toán thỏa mãn bất đẳng thức này với mỗi bảng vượt qua bước 1. Với $\kappa = \aleph_\alpha$, cho $\aleph_\beta = \operatorname{cf}(\aleph_\alpha)$, và chỉ ra rằng câu trả lời lớn hơn $\alpha$.
:::

::: exercise exr:east-gimel {level=2}
*Hàm gimel* cho ứng mỗi bản số vô hạn $\kappa$ với $\kappa^{\operatorname{cf}(\kappa)}$. Chỉ ra trong ZFC rằng hàm này xác định hàm continuum:

1. Nếu $\kappa$ là chính quy, thì $2^\kappa = \kappa^{\operatorname{cf}(\kappa)}$.
2. Cho $\kappa$ là kỳ dị và $\rho = 2^{<\kappa}$. Nếu $2^\mu = \rho$ với một $\mu < \kappa$ nào đó, thì $2^\kappa = \rho$. Nếu không, thì $2^\kappa = \rho^{\operatorname{cf}(\rho)}$.
:::

::: exercise exr:east-count-lists {level=2 compute=true}
Đếm các danh sách gồm bốn chỉ số từ 1 đến 6 thỏa mãn hai luật tại $\aleph_0, \aleph_1, \aleph_2, \aleph_3$.

1. Viết một chương trình kiểm tra tất cả $6^4$ danh sách.
2. Tìm số này bằng tay. Cho $a_n(v)$ là số các danh sách tốt cho $\aleph_0, \dots, \aleph_n$ có chỉ số cuối cùng là $v$. Bạn tính $a_{n + 1}(v)$ từ các số $a_n(u)$ như thế nào?
:::

::: exercise exr:east-inaccessible {level=3}
Giả sử GCH đúng trong $M$, và cho $\theta$ là bản số không đạt tới được đầu tiên của $M$.

1. Tìm một mở rộng có cùng các bản số mà trong đó $\theta$ là bản số không đạt tới được đầu tiên và là bản số vô hạn nhỏ nhất mà tại đó GCH không đúng.
2. Cho $E(\kappa) = \kappa^{++}$ với mọi $\kappa < \theta$ chính quy, và cho $G$ là một bộ lọc generic trên $\mathbb{P}_E^M$ đối với $M$. Bản số $\theta$ có còn là không đạt tới được trong $M[G]$ không? Tìm $2^\theta$.
:::

::: exercise exr:east-class-countable {level=3}
Cho $\mathbb{P}$ là lớp mọi hàm hữu hạn $p$ trong $M$ thỏa mãn $\operatorname{dom}(p) \subseteq \mathrm{Ord}^M \times \omega$ và $p(\alpha, n) < \alpha$ với mọi $(\alpha, n) \in \operatorname{dom}(p)$. Thứ tự là $\supseteq$. Cho $G$ là một bộ lọc trên $\mathbb{P}$ gặp mỗi lớp con trù mật của $\mathbb{P}$ định nghĩa được trong $M$ với tham số, và cho $M[G]$ là tập các giá trị của mọi tên.

1. Chỉ ra rằng mỗi số thứ tự của $M[G]$ là đếm được trong $M[G]$.
2. Với một số thứ tự $\beta$ của $M$, cho $G_\beta$ là tập mọi $p \in G$ thỏa mãn $\operatorname{dom}(p) \subseteq \beta \times \omega$. Chỉ ra rằng $M[G_\beta]$ là một mô hình của ZFC, và rằng $M[G]$ là hợp của các mô hình này.
3. Chỉ ra rằng $\mathcal{P}(\omega)$ không tồn tại trong $M[G]$. Vậy tiên đề tập lũy thừa không đúng.
:::

::: exercise exr:east-silver-two {level=3}
Giả sử $2^{\aleph_\alpha} = \aleph_{\alpha + 2}$ với mọi $\alpha < \omega_1$. Chỉ ra rằng $2^{\aleph_{\omega_1}} \le \aleph_{\omega_1 + 2}$. Trước hết hãy chứng minh một bổ đề giống như @lem:east-next-values cho các tập $A_\alpha$ có lực lượng không vượt quá $\kappa_\alpha^{++}$.
:::

::: exercise exr:east-increasing {level=4 source=shelah1994}
Cho $\Pi$ là tập mọi hàm $f$ trên $\omega$ thỏa mãn $f(n) < \omega_n$ với mọi $n$. Với $f, g \in \Pi$, ta viết $f <^* g$ nếu $f(n) < g(n)$ với mọi $n$, trừ một số hữu hạn $n$.

1. Cho $B \subseteq \Pi$ với $|B| \le \aleph_\omega$. Tìm một $g \in \Pi$ thỏa mãn $f <^* g$ với mọi $f \in B$.
2. Xây dựng một dãy $(f_\xi)_{\xi < \omega_{\omega + 1}}$ trong $\Pi$ thỏa mãn $f_\eta <^* f_\xi$ với mọi $\eta < \xi$.
3. Giả sử $2^{\aleph_\omega} = \aleph_{\omega + 1}$. Chỉ ra rằng ta có thể chọn dãy này sao cho mỗi $h \in \Pi$ thỏa mãn $h <^* f_\xi$ với một $\xi$ nào đó.
4. Chứng minh của chúng tôi cho phần 3 dùng giả thiết về $2^{\aleph_\omega}$. Shelah đã chứng minh trong ZFC rằng có một tập vô hạn $A \subseteq \omega$ sao cho tích của các $\omega_n$ với $n \in A$ có một dãy có độ dài $\omega_{\omega + 1}$ với cả hai tính chất trên. Hãy đọc về kết quả này trong nguồn đã dẫn. Cho $C$ là một tập các hàm trong tích này sao cho mỗi hàm của tích đứng trước một phần tử nào đó của $C$ theo quan hệ $<^*$. Dùng định lý của Shelah để chỉ ra $|C| \ge \aleph_{\omega + 1}$.
:::

::: exercise exr:east-lean {level=2 lean=true}
Chứng minh hai luật của @prop:east-laws trong Lean với sự trợ giúp của Mathlib. Sau đó chứng minh $2^{\aleph_0} \ne \aleph_\omega$ từ luật thứ hai.
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao $2^{\aleph_0}$ có thể là $\aleph_{\omega + 1}$ mà không thể là $\aleph_\omega$.
- Hai người thợ cùng xây một ngôi nhà, và một người phá hủy phần việc của người kia. Bổ đề Easton nói gì về hai poset?
- *Dạy lại.* Dùng bảng của @ex:east-table để cho thấy một giá trị tại $\aleph_1$ làm thay đổi các giá trị tại các bản số lớn hơn như thế nào.
- GCH có phải là một quy tắc tự nhiên không? Mô hình nào trong chương này có vẻ tự nhiên đối với bạn, và vì sao?
- Dự án: viết một bảng dài hơn cho chương trình, với một giá trị kỳ dị và một bước nhảy, và dự đoán câu trả lời của chương trình cho mười lũy thừa trước khi chạy chương trình.
