---
title: "Lời giải"
source: content/F9-forcing/08-easton/solutions.md
source_hash: "7c390283"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:east-opening
1. Đó là danh sách thứ nhất và danh sách thứ tư. Trong $(1, 3, 2, 5)$, các giá trị giảm tại một chỗ. Trong $(1, 2, \omega, \omega + 1)$, giá trị tại $\aleph_2$ có độ đồng cuối $\aleph_0$. Trong danh sách thứ tư, $\operatorname{cf}(\aleph_{\omega_2}) = \aleph_2 > \aleph_1$, và hai giá trị tiếp theo là chính quy và đủ lớn.
2. Độ đồng cuối của $\aleph_{\omega_1 \cdot 2}$ là $\aleph_1$. Vậy hai luật không loại trừ bản số này đối với $2^{\aleph_0}$, còn luật độ đồng cuối loại trừ nó đối với $2^{\aleph_1}$.
3. Theo luật thứ tự, $2^{\aleph_0} \le \aleph_5$. Vậy lũy thừa này là một trong các bản số $\aleph_1, \dots, \aleph_5$. Hai luật không loại trừ bản số nào trong số đó.
4. Lấy $\kappa = \aleph_0$ và $\lambda = \aleph_1$ với $2^{\aleph_0} = 2^{\aleph_1}$. Luật tại $\aleph_0$ cho độ đồng cuối ít nhất là $\aleph_1$, và luật tại $\aleph_1$ cho độ đồng cuối ít nhất là $\aleph_2$. Chẳng hạn, giá trị chung không phải là $\aleph_{\omega_1}$.
:::

::: answer chk:east-one
1. Ta có $\operatorname{cf}(\lambda) = \aleph_1$. Vậy $2^{\aleph_0} = \aleph_{\omega_1}$, $2^{\aleph_1} = \aleph_{\omega_1 + 1}$ và $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.
2. Mỗi phản xích có lực lượng không vượt quá $\kappa$, và $\kappa \le \mu$.
3. Theo @thm:pcar-add-subsets, các bản số được bảo toàn, và $2^{\aleph_1} \ge \aleph_\omega$. Luật độ đồng cuối loại trừ $\aleph_\omega$, nên $2^{\aleph_1} \ge \aleph_{\omega + 1}$. Trong $M$, poset này có nhiều nhất $\aleph_\omega^{\aleph_1} = \aleph_{\omega + 1}$ phần tử, và $\aleph_{\omega + 1}^{\aleph_1} = \aleph_{\omega + 1}$ theo @prop:cof-gch-powers. Vậy @prop:pcar-power-bound cho $2^{\aleph_1} \le \aleph_{\omega + 1}$.
:::

::: answer chk:east-two
1. Chỉ có $\omega_3$. Trong $M[G_0]$, ta có $2^{<\omega_2} = 2^{\aleph_1} = \aleph_3$. Poset này là $\omega_2$-đóng, nên $\omega_1$ và $\omega_2$ vẫn là bản số. Hàng đầu tiên của nó liệt kê tất cả $\aleph_3$ hàm thuộc $2^{\omega_1}$ trong $\omega_2$ bước, nên $\omega_3$ có lực lượng mới là $\aleph_2$. Điều kiện $\omega_4$-xích bảo toàn các bản số còn lại.
2. Ta có $2^{\aleph_2} = \aleph_3$. Như trong chứng minh, ta dùng chặn trên trong $M[G_0]$, lần này với $\omega_4$. Trong mô hình đó, $\aleph_5^{\aleph_4} = 2^{\aleph_4} = \aleph_5$. Vậy $\mathcal{P}(\omega_4)$ có nhiều nhất $|\omega_5|$ phần tử trong mô hình xấu, và $\omega_5$ là bản số không đếm được thứ ba của mô hình này.
3. Hai bước là đủ: trước hết là $\operatorname{Fn}(\omega_4 \times \omega_1, 2, \omega_1)$, rồi đến $\operatorname{Fn}(\omega_2 \times \omega, 2)$. Sau bước thứ nhất, $2^{\aleph_1} = 2^{\aleph_2} = \aleph_4$. Trong bước thứ hai, các phép đếm cho $\aleph_2^{\aleph_0} = \aleph_2$ và $\aleph_2^{\aleph_1} = \aleph_2^{\aleph_2} = \aleph_4$.
4. Ta có $\aleph_7^{\aleph_1} = \aleph_7 \cdot \aleph_6 \cdot \aleph_5^{\aleph_1} = \aleph_7$, vì $\aleph_5^{\aleph_1} = (2^{\aleph_1})^{\aleph_1} = \aleph_5$.
:::

::: answer chk:east-lemma
1. Trong phần “một giá trị”, phép đệ quy không nhất thiết dừng ở một bước đếm được $\zeta$. Phản xích gồm các tọa độ thứ nhất có thể có lực lượng $\aleph_1$, và khi đó $\mathbb{Q}$ không nhất thiết có một cận dưới cho các tọa độ thứ hai.
2. Có. Theo phần 2 của bổ đề, một ánh xạ từ $\omega$ lên $\omega_1^M$ trong $M[G \times H]$ sẽ thuộc $M[G]$. Tính chất ccc của $\mathbb{P}$ loại trừ khả năng này.
3. Có. Cho $\lambda = \aleph_0$, và lấy một hàng của hàm generic của $\mathbb{P}_1$. Hàng này là một hàm từ $\omega_1$ vào 2, thuộc $M[H]$ và không thuộc $M$. Nếu hàm này thuộc $M[G]$, thì nó thuộc $M[G] \cap M[H] = M$, theo @thm:pcar-product.
4. Ta không bao giờ dùng một cận dưới của toàn bộ dãy. Tại mỗi bước $\xi < \lambda^+$, ta dùng một cận dưới của các điều kiện trước đó. Với hai chỉ số $\eta < \xi$, chỉ cần điều kiện $q_\xi$ là đủ.
:::

::: answer chk:east-product
1. Nếu không kể sự khác nhau giữa trường hợp $p(\kappa)$ không xác định và trường hợp $p(\kappa) = \emptyset$, thì một điều kiện là một cặp thuộc $\mathbb{P}_0 \times \mathbb{P}_1$. Các giá là hữu hạn, nên mọi giá đều được phép.
2. Không hàm nào trong hai hàm là hàm Easton. Độ đồng cuối của $\aleph_\omega$ là $\aleph_0$. Độ đồng cuối của $\aleph_{\omega_n}$ là $\aleph_n$, trong khi nó phải lớn hơn $\aleph_n$.
3. Poset này có các tọa độ $\aleph_0$ và $\aleph_1$, với các poset $\operatorname{Fn}(\omega_2 \times \omega, 2)$ và $\operatorname{Fn}(\omega_3 \times \omega_1, 2, \omega_1)$. Nó có điều kiện $\aleph_2$-xích.
4. Poset $\operatorname{Fn}(E(\lambda) \times \lambda, 2, \lambda)$ không phải là $\lambda^+$-đóng. Với $\xi < \lambda$, cho $p_\xi$ có giá trị 0 tại mọi $(0, \eta)$ với $\eta < \xi$. Dãy có độ dài $\lambda$ này không có cận dưới, vì một cận dưới sẽ có $\lambda$ phần tử.
:::

::: answer chk:east-theorem
1. Ta có $2^{\aleph_1} = \aleph_2$, vì $\aleph_2$ lớn hơn $\aleph_1$, chính quy và không nhỏ hơn $E(\aleph_0)$. Với $\aleph_3$, ta cần một bản số không nhỏ hơn $\aleph_{\omega_3}$ có độ đồng cuối lớn hơn $\aleph_3$. Bản số nhỏ nhất như vậy là $\aleph_{\omega_3 + 1}$. Lũy thừa $2^{\aleph_4}$ cũng là bản số này.
2. Đó là đẳng thức $\nu = E(\kappa)$ với $\kappa \in \operatorname{dom}(E)$. Đẳng thức này dùng $E(\kappa) \ge E(\mu)$ với $\mu \le \kappa$.
3. Có, chẳng hạn với $\theta = |\mathbb{P}_E|^+$, nếu $\mathbb{P}_E$ vô hạn. Một $\theta$ lớn như vậy không giúp ta bảo toàn các bản số nhỏ hơn.
4. Poset này là $\aleph_{\omega + 1}$-đóng. Vậy theo @thm:pcar-closed, không $\aleph_n$ nào có thêm tập con mới, và không bản số nào từ $\aleph_{\omega + 1}$ trở xuống bị mất.
:::

::: answer chk:east-class
1. Giá trị của một tên $\tau$ có hạng không vượt quá hạng của $\tau$, và hạng này là một số thứ tự của $M$. Tập $g$ chứa các cặp $(n, \beta)$ với mọi số thứ tự $\beta$ của $M$. Vậy hạng của $g$ lớn hơn mỗi số thứ tự của $M$.
2. Ngay bước 1 đã không thực hiện được. Tập $G \cap \operatorname{Fn}(\omega, \alpha)$ không phải là một bộ lọc generic trên $\operatorname{Fn}(\omega, \alpha)$, vì có một $n$ với $g(n) \ge \alpha$, và không phần tử nào của $G \cap \operatorname{Fn}(\omega, \alpha)$ quyết định giá trị tại $n$. Ta không thể cắt poset này thành một tập và một lớp đóng.
3. Mỗi điều kiện là một phần tử của $M$, nên nó là một tập trong $M$. Một hàm có miền xác định là một lớp thực sự của $M$ không phải là phần tử của $M$.
:::

::: answer chk:east-singular
1. Mọi $2^{\aleph_n}$ đều là $\aleph_{\omega + 3}$. Đây là một bản số chính quy lớn hơn $\aleph_\omega$. Vậy $2^{\aleph_\omega} = \aleph_{\omega + 3}$.
2. Ở đây $\rho = \aleph_{\omega_1}$ có độ đồng cuối $\aleph_1$. Vậy $2^{\aleph_{\omega_1}} = \aleph_{\omega_1 + 1}$.
3. Chứng minh dùng tính liên tục để tìm $r(\alpha) < \alpha$ thỏa mãn $f(\alpha) < \kappa_{r(\alpha)}$. Muốn vậy, $\kappa_\alpha$ phải là cận trên nhỏ nhất của các $\kappa_\beta$ trước đó.
4. Không. Trong một dãy tăng liên tục với cận trên nhỏ nhất $\aleph_{\omega_1}$, các bản số $\kappa_\alpha$ với $\alpha$ giới hạn là bản số giới hạn. Vậy các chỗ mà $\kappa_\alpha$ là bản số kế tiếp không tạo thành một tập dừng.
:::

::: answer chk:east-computing
1. Bản số $\aleph_\omega$ là kỳ dị. Cận trên nhỏ nhất của các $2^{\aleph_n}$ là $\aleph_{\omega + 1}$, nên $\sigma = \omega + 1$. Độ đồng cuối của $\aleph_\sigma$ lớn hơn $\aleph_\omega$, nên $\pi = \omega + 1$. Vì $3 \le \omega + 1$, đáp số là $\aleph_{\omega + 1}$.
2. Đó là $\aleph_0$ và $\aleph_3$.
3. Đó là luật thứ tự. Quy tắc thứ nhất cho $2^{\aleph_3} = \aleph_6$, và $\aleph_5 < \aleph_6$.
4. Chỉ với $\alpha = 0$ và $\alpha = \omega$. Các giá trị là $\aleph_1$ và $\aleph_{\omega + 1}$. Với $1 \le n < \omega$, bước 4 cho $\aleph_n^{\aleph_0} = \aleph_n$ nếu $n \ge 2$, và bước 3 cho $\aleph_1^{\aleph_0} = 2^{\aleph_0} = \aleph_1$.
:::

## Bài tập

::: solution exr:east-second-value
Hai luật đòi hỏi một giá trị không nhỏ hơn $\aleph_4$ có độ đồng cuối ít nhất là $\aleph_2$. Các bản số $\aleph_4$, $\aleph_5$ và $\aleph_{\omega + 1}$ là chính quy và đủ lớn, và $\operatorname{cf}(\aleph_{\omega_2}) = \aleph_2$. Vậy bốn bản số này được phép. Bản số $\aleph_3$ quá nhỏ, còn $\aleph_\omega$ và $\aleph_{\omega_1}$ có các độ đồng cuối $\aleph_0$ và $\aleph_1$. Nói chung, các giá trị được phép là các bản số $\nu \ge \aleph_4$ với $\operatorname{cf}(\nu) \ge \aleph_2$.
:::

::: solution exr:east-omega-one
Ta có $\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1 > \aleph_0$, nên luật độ đồng cuối đúng tại $\aleph_0$, và luật thứ tự không nói gì về một giá trị duy nhất. Cho $\aleph_\alpha$ là kỳ dị với $\alpha < \omega_1$. Khi đó $\alpha$ là một số thứ tự giới hạn đếm được, nên $\operatorname{cf}(\aleph_\alpha) = \operatorname{cf}(\alpha) = \omega$. Vậy $2^{\aleph_0}$ không thể là một bản số kỳ dị nhỏ hơn. Đối với $2^{\aleph_1}$, hai luật đòi hỏi một bản số không nhỏ hơn $\aleph_{\omega_1}$ có độ đồng cuối ít nhất là $\aleph_2$. Bản số nhỏ nhất như vậy là $\aleph_{\omega_1 + 1}$.
:::

::: solution exr:east-cube
Ta có $\aleph_2^{\aleph_0} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_2$. Công thức Hausdorff cho $\aleph_3^{\aleph_0} = \aleph_3 \cdot \aleph_2^{\aleph_0} = \aleph_3$. Bằng cách tương tự, $\aleph_{n + 1}^{\aleph_0} = \aleph_{n + 1} \cdot \aleph_n^{\aleph_0}$. Bằng quy nạp, ta được $\aleph_n^{\aleph_0} = \aleph_n$ với mọi $n \ge 2$.
:::

::: solution exr:east-bad-tables
Các kế hoạch 1, 2 và 4 không phải là hàm Easton.

1. Luật độ đồng cuối không đúng tại $\aleph_1$, vì $\operatorname{cf}(\aleph_{\omega_1}) = \aleph_1$.
2. Ta có $\operatorname{cf}(\aleph_{\omega_n}) = \aleph_n$, nên kế hoạch này vi phạm luật này tại mọi $\aleph_n$. Với $n = 0$, giá trị là $\aleph_\omega$.
3. Ta có $\operatorname{cf}(\aleph_{\omega_{n + 1}}) = \aleph_{n + 1} > \aleph_n$, và các giá trị tăng. Vậy đây là một hàm Easton.
4. Ta có $\operatorname{cf}(\aleph_{\omega_5 + \omega}) = \aleph_0$, nên luật này không đúng tại $\aleph_{\omega + 1}$.
:::

::: solution exr:east-upper-values
1. Ta có $\operatorname{cf}(\lambda) = \aleph_4$, $2^{\aleph_0} = \aleph_1$ và $2^{\aleph_1} = \aleph_2$. Với $\mu = \aleph_2$ và $\mu = \aleph_3$, độ đồng cuối của $\lambda$ lớn hơn $\mu$, nên $2^\mu = \aleph_{\omega_4}$. Với $\aleph_4 \le \mu < \aleph_{\omega_4}$, ta có $2^\mu = \aleph_{\omega_4 + 1}$. Với $\mu \ge \aleph_{\omega_4}$, ta có $2^\mu = \mu^+$, và với $\mu = \aleph_{\omega_4}$ thì giá trị này cũng là $\aleph_{\omega_4 + 1}$.
2. Với $\mu < \kappa$ và với $\mu \ge \lambda$, định lý cho $2^\mu = \mu^+$. Cho $\kappa \le \mu < \lambda$. Nếu $\mu^+ = \lambda$, thì $\lambda$ là chính quy và $\operatorname{cf}(\lambda) > \mu$. Vậy $2^\mu = \lambda = \mu^+$. Nếu $\mu^+ \ne \lambda$, thì $\mu^+ < \lambda \le 2^\mu$.
:::

::: solution exr:east-equal-powers
Lấy $\operatorname{Fn}(\omega_2 \times \omega, 2)$, tức là trường hợp $\kappa = \aleph_0$ và $\lambda = \aleph_2$ của @thm:east-one. Độ đồng cuối của $\aleph_2$ lớn hơn $\aleph_0$ và $\aleph_1$. Vậy $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$. Có một song ánh như vậy, vì cả hai tập đều có lực lượng $\aleph_2$ trong mô hình này.
:::

::: solution exr:east-strict
1. Cho $E(\aleph_0) = \aleph_2$ và $E(\aleph_1) = \aleph_3$. Đây là một hàm Easton. Theo @thm:east-easton, có một mô hình với $2^{\aleph_0} = \aleph_2 < \aleph_3 = 2^{\aleph_1}$.
2. Theo @thm:east-one với $\kappa = \aleph_0$, ta cần $\operatorname{cf}(\lambda) > \aleph_0$, và khi đó $2^{\aleph_0} = \lambda$. Với $\lambda = \aleph_1$, CH đúng. Với $\lambda > \aleph_1$, ta có $2^{\aleph_1} = \lambda$ nếu $\operatorname{cf}(\lambda) > \aleph_1$, và $2^{\aleph_1} = \lambda^+$ nếu $\operatorname{cf}(\lambda) = \aleph_1$. Vậy ta phải dùng các bản số $\lambda > \aleph_1$ có độ đồng cuối $\aleph_1$. Bản số nhỏ nhất như vậy là $\aleph_{\omega_1}$. Bản số này cho $2^{\aleph_0} = \aleph_{\omega_1}$ và $2^{\aleph_1} = \aleph_{\omega_1 + 1}$.
:::

::: solution exr:east-size
1. Chứng minh của @thm:east-easton chỉ ra rằng $|\mathbb{P}_E^{\le \lambda}| \le \nu$ với $\nu = E(\lambda)$. Với $\alpha < E(\lambda)$, cho $p_\alpha$ có miền xác định $\{\lambda\}$ và giá trị $p_\alpha(\lambda) = \{((\alpha, 0), 0)\}$. Đây là $E(\lambda)$ điều kiện khác nhau.
2. *Chặn trên.* Một điều kiện được xác định bởi giá và các mẩu của nó, và giá là một trong $2^{\aleph_0} = \aleph_1$ tập. Mẩu tại $\aleph_n$ là phần tử của một tập có lực lượng $\aleph_{n + 2}$. Vậy có nhiều nhất $\aleph_1 \cdot \aleph_\omega^{\aleph_0}$ điều kiện, và theo GCH, số này là $\aleph_{\omega + 1}$. *Chặn dưới.* Ở đây không có bản số giới hạn chính quy không đếm được nào, nên mọi giá đều được phép. Với mỗi hàm $h$ thỏa mãn $h(n) < \omega_{n + 2}$, cho $p_h(\aleph_n) = \{((h(n), 0), 0)\}$. Số các hàm $h$ này là $\prod_n \aleph_{n + 2}$. Theo @thm:cof-konig, số này lớn hơn $\sum_n \aleph_{n + 1} = \aleph_\omega$.
:::

::: solution exr:east-constant
1. Cho $E(\aleph_n) = \aleph_{\omega + 1}$ với mọi $n \in \omega$. Hàm này là hằng, và $\aleph_{\omega + 1}$ là chính quy và lớn hơn mỗi $\aleph_n$. Vậy đây là một hàm Easton, và @thm:east-easton cho mô hình cần tìm. Bản số $\aleph_{\omega + 1}$ là chính quy và không thuộc miền xác định. Lũy thừa của nó là $\nu > \aleph_{\omega + 1}$ nhỏ nhất có độ đồng cuối lớn hơn $\aleph_{\omega + 1}$. Bản số đó là $\aleph_{\omega + 2}$.
2. Ta có $2^{<\aleph_\omega} = \aleph_{\omega + 1} = 2^{\aleph_0}$. Theo @eq:east-singular-power, ta được $2^{\aleph_\omega} = (2^{\aleph_0})^{\aleph_0} = 2^{\aleph_0} = \aleph_{\omega + 1}$. Lập luận này không cần thông tin nào về mô hình.
:::

::: solution exr:east-strong-limit
Bản số $\kappa$ là một bản số giới hạn có độ đồng cuối $\omega_1$. Nếu nó kỳ dị, thì @thm:east-silver cho $2^\kappa = \kappa^+$. Bản số này quả thật kỳ dị: nếu $\kappa$ chính quy thì $\kappa$ là $\omega_1$, mà $\omega_1$ không phải là bản số giới hạn mạnh. Theo @thm:cof-power-cof, ta có $\kappa^+ \le \kappa^{\aleph_1} \le \kappa^\kappa = 2^\kappa = \kappa^+$.

Mỗi hàm từ $\omega$ vào $\kappa$ đều bị chặn, vì $\operatorname{cf}(\kappa) > \omega$. Vậy $\kappa^{\aleph_0} \le \sum_{\alpha < \kappa} |\alpha|^{\aleph_0}$. Mỗi số hạng không vượt quá $2^{\mu}$ với một $\mu < \kappa$ vô hạn nào đó, và do đó nhỏ hơn $\kappa$. Vậy tổng này không vượt quá $\kappa$.
:::

::: solution exr:east-konig-check
Trước hết, $\operatorname{cf}(\aleph_\pi) > \aleph_\beta$. Trong bước 2.1, giá trị này là một giá trị của bảng, và bảng đã vượt qua bước 1, hoặc là một bản số được chọn để có tính chất này. Trong bước 2.2, đó là $\aleph_\sigma$ với tính chất này, hoặc là bản số chính quy $\aleph_{\sigma + 1}$ với $\sigma \ge \beta$.

- *Bước 3 trả lời.* Khi đó $\alpha \le \pi$ và câu trả lời là $\pi$. Ta có $\operatorname{cf}(\aleph_\pi) > \aleph_\beta = \operatorname{cf}(\aleph_\alpha)$, nên $\pi \ne \alpha$. Do đó $\pi > \alpha$.
- *Bước 4 trả lời.* Ở đây $\aleph_\beta = \operatorname{cf}(\aleph_\alpha)$ không nhỏ hơn $\operatorname{cf}(\aleph_\alpha)$. Vậy câu trả lời là $\alpha + 1$.
:::

::: solution exr:east-gimel
1. Với $\kappa$ chính quy, ta có $\kappa^{\operatorname{cf}(\kappa)} = \kappa^\kappa = 2^\kappa$.
2. Theo @eq:east-singular-power, ta có $2^\kappa = \rho^{\operatorname{cf}(\kappa)}$. Trong trường hợp thứ nhất, lấy một $\mu < \kappa$ thỏa mãn $\mu \ge \operatorname{cf}(\kappa)$ và $2^\mu = \rho$. Khi đó $\rho^{\operatorname{cf}(\kappa)} = 2^\mu = \rho$. Trong trường hợp thứ hai, $\rho$ là cận trên nhỏ nhất của các giá trị $2^{\kappa_\alpha}$ với một dãy đồng cuối có độ dài $\operatorname{cf}(\kappa)$, và $\rho$ không bằng giá trị nào trong số đó. Vậy $\operatorname{cf}(\rho) = \operatorname{cf}(\kappa)$, và $2^\kappa = \rho^{\operatorname{cf}(\rho)}$.

Bằng quy nạp theo $\kappa$, từ đó ta tính được $2^\kappa$ từ hàm gimel: khi đến $\kappa$, ta đã biết $2^\mu$ với mọi $\mu < \kappa$, và vì vậy ta biết $\rho$ và biết mình ở trường hợp nào.
:::

::: solution exr:east-count-lists
1. Chương trình `Allowed` trong `examples/F9/easton` kiểm tra một danh sách, và `Lists(4, 6)` duyệt qua tất cả $6^4 = 1296$ danh sách. Chương trình tìm được 90 danh sách.
2. Mỗi danh sách tốt cho $\aleph_0, \dots, \aleph_{n + 1}$ với chỉ số cuối cùng $v$ có được từ một danh sách tốt với một chỉ số cuối cùng $u \le v$, và luật thứ hai đòi hỏi $v > n + 1$. Vậy $a_{n + 1}(v) = \sum_{u \le v} a_n(u)$ nếu $v > n + 1$, và $a_{n + 1}(v) = 0$ nếu không. Hàng đầu tiên là $a_0(v) = 1$.

| $v$ | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| $a_0(v)$ | 1 | 1 | 1 | 1 | 1 | 1 |
| $a_1(v)$ | 0 | 2 | 3 | 4 | 5 | 6 |
| $a_2(v)$ | 0 | 0 | 5 | 9 | 14 | 20 |
| $a_3(v)$ | 0 | 0 | 0 | 14 | 28 | 48 |

Tổng của hàng cuối cùng là $14 + 28 + 48 = 90$.
:::

::: solution exr:east-inaccessible
1. Cho $E$ có miền xác định $\{\theta\}$ và giá trị $E(\theta) = \theta^{++}$. Giá trị này là chính quy và lớn hơn $\theta$. Vậy đây là một hàm Easton. Theo @thm:east-easton, các bản số và các độ đồng cuối được bảo toàn, và $2^\theta = \theta^{++}$ trong $M[G]$. Poset này là $\theta$-đóng trong $M$. Vậy các bản số $\mu < \theta$ không có tập con mới, và $2^\mu = \mu^+$ đúng như trong $M$. Do đó GCH không đúng tại $\theta$ và đúng tại mọi chỗ ở dưới $\theta$. Bản số $\theta$ vẫn là một bản số giới hạn mạnh, chính quy và không đếm được, nên nó là không đạt tới được. Cho $\mu < \theta$ là không đạt tới được trong $M[G]$. Khi đó $\mu$ là chính quy trong $M$, và $2^\eta < \mu$ với $\eta < \mu$ cũng đúng trong $M$. Vậy $\mu$ sẽ là không đạt tới được trong $M$. Điều đó là không thể, và $\theta$ là bản số không đạt tới được đầu tiên.
2. Có. Các bản số và các độ đồng cuối được bảo toàn, nên $\theta$ là chính quy và không đếm được trong $M[G]$. Cho $\mu < \theta$. Khi đó có một bản số chính quy $\kappa$ thỏa mãn $\mu \le \kappa < \theta$, và $2^\mu \le 2^\kappa = \kappa^{++} < \theta$. Vậy $\theta$ là một bản số giới hạn mạnh. Bản số này không thuộc miền xác định của $E$. Theo phần 3 của định lý, $2^\theta$ là $\nu > \theta$ nhỏ nhất thỏa mãn $\operatorname{cf}(\nu) > \theta$ và $\nu \ge \kappa^{++}$ với mọi $\kappa < \theta$ chính quy. Bản số đó là $\theta^+$.
:::

::: solution exr:east-class-countable
1. Cho $\alpha > 0$ là một số thứ tự của $M$, và đặt $g_\alpha(n) = \bigcup G(\alpha, n)$. Các điều kiện xác định tại $(\alpha, n)$ tạo thành một lớp trù mật. Vậy $g_\alpha$ là một hàm từ $\omega$ vào $\alpha$. Với $\gamma < \alpha$, các điều kiện $p$ thỏa mãn $p(\alpha, n) = \gamma$ với một $n$ nào đó tạo thành một lớp trù mật. Vậy $g_\alpha$ là hàm lên $\alpha$. Hàm này thuộc $M[G]$, vì tập mọi cặp gồm tên của $(n, \gamma)$ và điều kiện $\{((\alpha, n), \gamma)\}$ là một tên của nó. Các số thứ tự của $M[G]$ là các số thứ tự của $M$, vì hạng của giá trị của một tên không vượt quá hạng của tên đó.
2. Cho $\mathbb{P}_\beta$ là tập mọi $p \in \mathbb{P}$ thỏa mãn $\operatorname{dom}(p) \subseteq \beta \times \omega$. Đây là một tập trong $M$. Cho $D \in M$ là trù mật trong $\mathbb{P}_\beta$. Lớp mọi $p \in \mathbb{P}$ có thu hẹp trên $\beta \times \omega$ thuộc $D$ là trù mật trong $\mathbb{P}$, và lớp này định nghĩa được. Vậy $G$ gặp lớp này, và $G_\beta$ gặp $D$. Do đó $G_\beta$ là generic trên $\mathbb{P}_\beta$ đối với $M$, và $M[G_\beta]$ là một mô hình của ZFC theo @thm:fnam-zfc. Mỗi tên $\tau \in M$ là một tập. Vậy mọi điều kiện trong $\tau$, và trong các tên nằm bên trong $\tau$, đều thuộc cùng một $\mathbb{P}_\beta$, và giá trị của $\tau$ thuộc $M[G_\beta]$. Vậy $M[G] = \bigcup_\beta M[G_\beta]$.
3. Giả sử $X \in M[G]$ là tập mọi tập con của $\omega$ thuộc $M[G]$. Khi đó $X \in M[G_\beta]$ với một $\beta$ nào đó. Mô hình này là bắc cầu, nên mọi phần tử của $X$ đều thuộc $M[G_\beta]$. Cho $\delta$ là số thứ tự không đếm được đầu tiên của $M[G_\beta]$. Theo phần 1, trong $M[G]$ có một hàm $g_\delta$ từ $\omega$ lên $\delta$. Cho $R$ là tập mọi cặp $(m, n)$ thỏa mãn $g_\delta(m) < g_\delta(n)$. Bằng một song ánh giữa $\omega \times \omega$ và $\omega$ trong $M$, ta mã hóa $R$ thành một tập con của $\omega$. Mã này thuộc $M[G]$, nên nó thuộc $X$, và $R \in M[G_\beta]$. Trong $M[G_\beta]$, quan hệ $R$ cho một ánh xạ từ $\omega$ lên một số thứ tự. Ta đồng nhất $m$ với $n$ nếu cả $(m, n)$ và $(n, m)$ đều không thuộc $R$, và cho ứng $n$ với kiểu thứ tự của tập các phần tử đứng trước nó. Ánh xạ này chính là $g_\delta$. Vậy $\delta$ là đếm được trong $M[G_\beta]$, và ta có một mâu thuẫn.
:::

::: solution exr:east-silver-two
Cho $\kappa = \aleph_{\omega_1}$, $\theta = \omega_1$ và $\kappa_\alpha = \aleph_\alpha$. Dãy này là liên tục, và $2^\mu < \kappa$ với mọi $\mu < \kappa$.

*Bổ đề.* Cho $F$ là một họ hầu rời nhau gồm các hàm $f$ thỏa mãn $f(\alpha) \in A_\alpha$, và giả sử tập $S = \{\alpha < \theta : |A_\alpha| \le \kappa_\alpha^{++}\}$ là dừng. Khi đó $|F| \le \kappa^{++}$.

*Chứng minh.* Ta có thể giả sử $A_\alpha \subseteq \kappa_\alpha^{++}$ với $\alpha \in S$. Ta định nghĩa $F_{f, T}$ và $F_f$ như trong chứng minh của @lem:east-next-values. Với $\alpha \in T$, các giá trị $g(\alpha) \le f(\alpha)$ với $g \in F_{f, T}$ thuộc một tập có lực lượng không vượt quá $\kappa_\alpha^+$. Vậy bổ đề đó cho $|F_{f, T}| \le \kappa^+$, và $|F_f| \le 2^\theta \cdot \kappa^+ = \kappa^+$. Giả sử $|F| > \kappa^{++}$, và cho $F' \subseteq F$ có lực lượng $\kappa^{++}$. Khi đó $\bigcup_{f \in F'} F_f$ có lực lượng không vượt quá $\kappa^{++}$, và có một $g \in F$ nằm ngoài hợp này. Với mỗi $f \in F'$, tập $\{\alpha \in S : g(\alpha) \le f(\alpha)\}$ không phải là tập dừng. Vậy $f(\alpha) < g(\alpha)$ trên một tập dừng, và $f \in F_g$. Do đó $\kappa^{++} = |F'| \le |F_g| \le \kappa^+$, và ta có một mâu thuẫn.

*Kết quả.* Các hàm $f_X(\alpha) = X \cap \kappa_\alpha$ với $X \subseteq \kappa$ là hầu rời nhau. Các giá trị của chúng tại $\alpha$ thuộc $\mathcal{P}(\kappa_\alpha)$, và tập này có lực lượng $\aleph_{\alpha + 2} = \kappa_\alpha^{++}$. Vậy $2^\kappa \le \kappa^{++} = \aleph_{\omega_1 + 2}$.
:::

::: solution exr:east-increasing
1. Viết $B = \bigcup_n B_n$ với $B_0 \subseteq B_1 \subseteq \dots$ và $|B_n| \le \aleph_n$. Đặt $g(0) = 0$, và với $n \ge 1$, cho $g(n)$ là cận trên nhỏ nhất của $f(n) + 1$ với mọi $f \in B_{n - 1}$. Đó là nhiều nhất $\aleph_{n - 1}$ số thứ tự nhỏ hơn bản số chính quy $\omega_n$, nên $g(n) < \omega_n$. Nếu $f \in B_m$, thì $f \in B_{n - 1}$ với mọi $n > m$. Vậy $f(n) < g(n)$ với mọi $n > m$.
2. Ta dùng đệ quy theo $\xi$. Giả sử đã có $f_\eta$ với mọi $\eta < \xi$, trong đó $\xi < \omega_{\omega + 1}$. Tập $B = \{f_\eta : \eta < \xi\}$ có nhiều nhất $\aleph_\omega$ phần tử. Phần 1 cho một hàm $f_\xi$ thỏa mãn $f_\eta <^* f_\xi$ với mọi $\eta < \xi$.
3. Ta có $|\Pi| \le \aleph_\omega^{\aleph_0} \le 2^{\aleph_\omega} = \aleph_{\omega + 1}$. Cho $(h_\xi)_{\xi < \omega_{\omega + 1}}$ là một danh sách mọi phần tử của $\Pi$, có lặp lại nếu cần. Trong phần 2, ta lấy $B = \{f_\eta : \eta < \xi\} \cup \{h_\xi\}$. Khi đó $h_\xi <^* f_\xi$ với mỗi $\xi$.
4. Cho $(f_\xi)$ là dãy của Shelah, và giả sử $|C| \le \aleph_\omega$. Với mỗi $h \in C$, chọn $\xi(h)$ thỏa mãn $h <^* f_{\xi(h)}$. Bản số $\aleph_{\omega + 1}$ là chính quy, nên có một $\xi < \omega_{\omega + 1}$ thỏa mãn $\xi(h) \le \xi$ với mọi $h \in C$. Theo cách chọn $C$, có một $h \in C$ thỏa mãn $f_\xi <^* h$. Khi đó $f_\xi <^* h <^* f_{\xi(h)}$, và $f_{\xi(h)}$ bằng $f_\xi$ hoặc $<^* f_\xi$. Vậy $f_\xi <^* f_\xi$, và đây là điều không thể. Cuốn sách của Shelah [@shelah1994] chứng minh sự tồn tại của dãy này, và nhiều kết quả khác nữa về những tích như vậy.
:::

::: solution exr:east-lean
```lean
import Mathlib.SetTheory.Cardinal.Cofinality.Ordinal

open Cardinal Ordinal

theorem law_of_order {κ μ : Cardinal} (h : κ ≤ μ) :
    (2 : Cardinal) ^ κ ≤ 2 ^ μ :=
  power_le_power_left two_ne_zero h

theorem law_of_cofinality {κ : Cardinal} (h : ℵ₀ ≤ κ) :
    κ < ((2 : Cardinal) ^ κ).ord.cof :=
  lt_cof_ord_power h one_lt_two

example : (2 : Cardinal) ^ ℵ₀ ≠ ℵ_ ω := by
  intro h
  have h1 := law_of_cofinality le_rfl
  rw [h, ord_aleph, cof_omega isSuccLimit_omega0, cof_omega0] at h1
  exact lt_irrefl _ h1
```

Trong Mathlib, kiểu của mọi bản số là `Cardinal`. Hàm độ đồng cuối `cof` của Mathlib nhận một số thứ tự, nên ta viết `.ord.cof`, trong đó `ord` cho số thứ tự đầu tiên có lực lượng $2^\kappa$. Luật thứ tự là một bổ đề của Mathlib, và luật độ đồng cuối cũng vậy. Giả thiết của luật thứ hai là $\kappa$ vô hạn. Với khẳng định cuối cùng, ta giả sử $2^{\aleph_0} = \aleph_\omega$. Khi đó `h1` nói rằng $\aleph_0 < \operatorname{cf}(2^{\aleph_0})$, và ta viết lại vế phải: `ord_aleph` biến vế này thành độ đồng cuối của $\omega_\omega$, `cof_omega` biến nó thành độ đồng cuối của $\omega$, và `cof_omega0` biến nó thành $\aleph_0$. Vậy `h1` trở thành $\aleph_0 < \aleph_0$.
:::
