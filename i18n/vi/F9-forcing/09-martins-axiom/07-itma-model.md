---
title: "Một mô hình của tiên đề Martin"
source: content/F9-forcing/09-martins-axiom/07-itma-model.md
source_hash: "bac8d7df"
translator: agent
reviewed_by: ""
---

Bây giờ ta xây dựng một mở rộng mà trong đó tiên đề đúng và CH sai. Ta đi qua $\kappa$ bước, và ở mỗi bước, ta lấy một poset nhỏ có ccc và thêm một bộ lọc generic cho poset đó. Cuối cùng, mỗi poset nhỏ có ccc đều đã đến lượt. Khó khăn là phần lớn các poset này chưa tồn tại khi ta bắt đầu.

## Cho mỗi nhiệm vụ một lượt

Ở bước $\alpha$, ta thấy được mọi poset của mô hình $M[G_\alpha]$, và có thể có $\kappa$ poset như vậy. Ta xử lý một poset và phải quay lại để xử lý các poset khác, trong khi ở mỗi bước lại có thêm các poset mới. Vậy một nhiệm vụ có hai tọa độ: bước $\beta$ mà ở đó nhiệm vụ xuất hiện, và số thứ tự $\gamma$ của nhiệm vụ trong danh sách mà ta lập ở bước đó. Một hàm phân lượt cho mỗi nhiệm vụ một lượt.

::: lemma lem:itma-bookkeeping (Sổ phân lượt)
Cho $\kappa$ là một bản số vô hạn. Có một hàm $\pi: \kappa \to \kappa \times \kappa$ sao cho

1. nếu $\pi(\alpha) = (\beta, \gamma)$, thì $\beta \le \alpha$;
2. với mỗi $(\beta, \gamma) \in \kappa \times \kappa$, có một $\alpha$ với $\pi(\alpha) = (\beta, \gamma)$.
:::

::: proof
Theo @thm:crd-hessenberg, có một song ánh $f$ từ $\kappa$ lên $\kappa \times \kappa \times \kappa$. Cho $f(\alpha) = (\beta, \gamma, \delta)$. Nếu $\beta \le \alpha$, đặt $\pi(\alpha) = (\beta, \gamma)$, còn trong trường hợp khác, đặt $\pi(\alpha) = (0, 0)$. Như vậy ta có quy tắc 1. Với $\beta$ và $\gamma$ cho trước, có $\kappa$ số thứ tự $\alpha$ mà $f(\alpha)$ có dạng $(\beta, \gamma, \delta)$. Trong số đó có ít hơn $\kappa$ số thứ tự nhỏ hơn $\beta$. Vậy có một $\alpha \ge \beta$ trong số đó, và khi ấy $\pi(\alpha) = (\beta, \gamma)$.
:::

Quy tắc 1 nói rằng không có nhiệm vụ nào được xử lý trước khi nó xuất hiện. Quy tắc 2 nói rằng mỗi nhiệm vụ đều có một lượt. Với $\kappa = \omega$, @fig:itma-bookkeeping cho thấy một hàm thuộc loại này, với một quy tắc mà một chương trình có thể dùng. Mục 9.9 nghiên cứu hàm này.

::: figure fig:itma-bookkeeping {fig=f9-itma-bookkeeping width=0.8}
Đây là 25 lượt đầu tiên của một hàm phân lượt trên $\omega \times \omega$. Số trong ô $(\beta, \gamma)$ là lượt mà ở đó nhiệm vụ được xử lý. Số này không bao giờ nhỏ hơn $\beta$.
:::

## Cách xây dựng

::: theorem thm:itma-solovay-tennenbaum (Solovay và Tennenbaum)
Cho $M$ là một mô hình bắc cầu đếm được của ZFC, và cho $\kappa$ là một bản số chính quy không đếm được của $M$ với $2^{<\kappa} = \kappa$ trong $M$. Khi đó có một poset $\mathbb{P} \in M$ có ccc trong $M$, sao cho với mỗi bộ lọc generic $G$ trên $\mathbb{P}$ đối với $M$, mô hình $M[G]$ có cùng các bản số với $M$, và
$$ \mathrm{MA} \quad \text{và} \quad 2^{\aleph_0} = \kappa \quad \text{đúng trong } M[G] . $$
:::

Chứng minh có ba phần: một phép đếm, việc chọn các tên, và việc kiểm tra rằng mô hình cuối cùng đúng như ta muốn. Khi đọc lần đầu, bạn có thể công nhận phép đếm.

::: proof
*Phép đếm.* Ta làm việc trong $M$. Cho $\mu < \kappa$ là một bản số vô hạn. Vì $\kappa$ chính quy, mỗi hàm từ $\mu$ vào $\kappa$ đều bị chặn. Ta cũng có $|\alpha|^\mu \le 2^{|\alpha| \cdot \mu} \le 2^{<\kappa}$ (@eq:pcar-weak-power). Vậy
$$ \kappa^\mu \le \sum_{\alpha < \kappa} |\alpha|^\mu \le \kappa \cdot 2^{<\kappa} = \kappa . $$ {#eq:itma-count}

Ta xây dựng một phép lặp giá hữu hạn có độ dài $\kappa$, và ta chọn mỗi $\dot{\mathbb{Q}}_\alpha$ là tên chính tắc của một bản số $\mu_\alpha$ với $0 < \mu_\alpha < \kappa$, có phần tử lớn nhất $\check{0}$. Chỉ có thứ tự là một tên mới. Khi đó $p(\alpha)$ luôn là $\check{\xi}$ với một $\xi < \mu_\alpha$ nào đó. Vậy một điều kiện trong $\mathbb{P}_\alpha$ được cho bởi một tập con hữu hạn của $\alpha$ và hữu hạn số thứ tự nhỏ hơn $\kappa$. Do đó $|\mathbb{P}_\alpha| \le \kappa$ với mỗi $\alpha \le \kappa$.

*Các danh sách.* Giả sử $\mathbb{P}_\beta$ đã được định nghĩa và có ccc. Xét mọi cặp $(\mu, \rho)$, trong đó $\mu$ là một bản số với $0 < \mu < \kappa$ và $\rho$ là một $\mathbb{P}_\beta$-tên đẹp của một tập con của $\mu \times \mu$. Có không quá $\kappa^{\aleph_0} = \kappa$ tập con đếm được của $\mathbb{P}_\beta$. Vậy theo @eq:itma-count, có không quá $\kappa$ tên $\rho$ với mỗi $\mu$, và có không quá $\kappa$ cặp. Ta cố định một danh sách các cặp này, trong đó các cặp có thể lặp lại:
$$ (\mu_{\beta\gamma}, \rho_{\beta\gamma}) \quad \text{với } \gamma < \kappa . $$ {#eq:itma-list}

*Một bước.* Giả sử $\mathbb{P}_\alpha$ đã được định nghĩa và có ccc, và cho $\pi(\alpha) = (\beta, \gamma)$ với hàm $\pi$ của @lem:itma-bookkeeping. Khi đó $\beta \le \alpha$, nên danh sách của bước $\beta$ đã có. Đặt $\mu_\alpha = \mu_{\beta\gamma}$. Cho $\rho'$ là $\mathbb{P}_\alpha$-tên mà ta được từ $\rho_{\beta\gamma}$ khi thay mỗi điều kiện $p \in \mathbb{P}_\beta$ trong đó bằng $i_{\beta\alpha}(p)$. Theo phần 4 của @lem:itma-restriction, giá trị của $\rho'$ ứng với $G_\alpha$ là giá trị của $\rho_{\beta\gamma}$ ứng với $G_\beta$. Trong mỗi mở rộng $M[G_\alpha]$, khẳng định sau đây đúng.

> Có một quan hệ $R$ trên $\mu_\alpha$ sao cho $(\mu_\alpha, R, 0)$ là một poset có ccc, và nếu $(\mu_\alpha, \rho', 0)$ là một poset có ccc, thì $R = \rho'$.

Thật vậy, nếu $\rho'$ không cho một poset có ccc, thì ta có thể lấy $R = \mu_\alpha \times \mu_\alpha$. Trong poset này, mọi phần tử đều tương thích. Theo @lem:fnam-maximum, có một tên $\dot{\le}_\alpha$ sao cho $\mathbb{1}$ cưỡng bức rằng $R = \dot{\le}_\alpha$ có tính chất này. Bước này đã xong. Theo @thm:itma-ccc-iteration, mọi $\mathbb{P}_\alpha$ với $\alpha \le \kappa$ đều có ccc. Đặt $\mathbb{P} = \mathbb{P}_\kappa$.

*Mô hình cuối cùng: các bản số.* Cho $G$ generic trên $\mathbb{P}$ đối với $M$. Theo @thm:cnch-ccc-cardinals, mô hình $M[G]$ có cùng các bản số với $M$. Mỗi số thực của $M[G]$ là giá trị của một tên đẹp của một tập con của $\omega$. Trong $M$ có không quá $(\kappa^{\aleph_0})^{\aleph_0} = \kappa$ tên như vậy. Vậy $2^{\aleph_0} \le \kappa$ trong $M[G]$.

*Mô hình cuối cùng: tiên đề.* Cho $\lambda < \kappa$ là một bản số vô hạn. Ta chứng minh $\mathrm{MA}(\lambda)$ trong $M[G]$. Theo @lem:itma-small, chỉ cần xét một poset có ccc với lực lượng $\mu \le \lambda$. Ta chuyển poset này sang tập $\mu$, với $0$ là phần tử lớn nhất. Vậy cho $(\mu, R, 0)$ là một poset có ccc trong $M[G]$, và cho $(D_\xi)_{\xi < \lambda}$ là một họ các tập trù mật trong $M[G]$. Đặt
$$ E = \{(\xi, x) \in \lambda \times \mu : x \in D_\xi\} . $$
Với các hàm ghép cặp của $M$, ta có thể mã hóa $R$ và $E$ bằng các tập con của những số thứ tự nhỏ hơn $\kappa$. Vậy theo @lem:itma-reals-last-stage, có một $\beta < \kappa$ với $R, E \in M[G_\beta]$.

Theo @prop:fnam-nice-names, $R$ là giá trị của một $\mathbb{P}_\beta$-tên đẹp. Vậy có một $\gamma < \kappa$ sao cho $\mu = \mu_{\beta\gamma}$ và $R$ là giá trị của $\rho_{\beta\gamma}$. Theo @lem:itma-bookkeeping, có một $\alpha$ với $\pi(\alpha) = (\beta, \gamma)$, và $\alpha \ge \beta$. Poset $(\mu, R, 0)$ có ccc trong $M[G_\alpha]$. Thật vậy, một phản xích không đếm được trong $M[G_\alpha]$ cũng sẽ là một phản xích trong $M[G]$, và sẽ không đếm được ở đó, vì hai mô hình có cùng $\omega_1$. Vậy ở bước $\alpha$, giá trị của $\dot{\le}_\alpha$ là $R$. Mô hình $M[G_{\alpha + 1}]$ chứa một bộ lọc $H_\alpha$ generic trên $(\mu, R, 0)$ đối với $M[G_\alpha]$. Mọi tập $D_\xi$ đều thuộc $M[G_\beta] \subseteq M[G_\alpha]$. Vậy $H_\alpha$ gặp mỗi tập này.

Do đó $\mathrm{MA}(\lambda)$ đúng trong $M[G]$ với mỗi bản số vô hạn $\lambda < \kappa$. Theo @prop:itma-bounds, $\lambda < 2^{\aleph_0}$ với mọi $\lambda$ này, nên $2^{\aleph_0} \ge \kappa$. Kết hợp lại, ta có $2^{\aleph_0} = \kappa$, và $\mathrm{MA}$ đúng.
:::

Mỗi nhiệm vụ chỉ cần một lượt là đủ. Các tập trù mật xuất hiện sau lượt đó không gây hại gì. Nếu muốn có một bộ lọc cho các tập này, ta lấy một $\beta$ lớn hơn, và ở đó cũng poset ấy có một tên mới và một số thứ tự mới trong danh sách.

## Giả thuyết Suslin

::: corollary cor:itma-suslin-independent (Tính độc lập của giả thuyết Suslin)
Nếu ZFC phi mâu thuẫn, thì ZFC với $\mathrm{MA}$ và $2^{\aleph_0} = \aleph_2$ cũng phi mâu thuẫn. Vậy nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được giả thuyết Suslin, và cũng không bác bỏ được giả thuyết này.
:::

::: proof
Theo @thm:gchl-consistency, ZFC với GCH phi mâu thuẫn. Ta dùng @thm:fnam-consistency cho lý thuyết nền là ZFC với GCH, như trong Mục 6.5. Cho $M$ là một mô hình bắc cầu đếm được của đủ nhiều tiên đề của lý thuyết này, và đặt $\kappa = \omega_2^M$. Bản số này chính quy, và $2^{<\kappa} = 2^{\aleph_1} = \aleph_2 = \kappa$ trong $M$. Khi đó @thm:itma-solovay-tennenbaum cho một mở rộng với $\mathrm{MA}$ và $2^{\aleph_0} = \aleph_2$. Trong mở rộng đó, $\mathrm{MA}(\aleph_1)$ đúng, nên không có đường thẳng Suslin nào (@thm:itma-suslin). Do đó ZFC không bác bỏ được giả thuyết Suslin. Theo @cor:gchl-suslin-in-l, ZFC không chứng minh được giả thuyết này.
:::

Cũng trong mô hình này, mỗi tập gồm $\aleph_1$ số thực đều có độ đo không và là tập gầy, theo Mục 9.3, mặc dù có $\aleph_2$ số thực. Điều đó trả lời các câu hỏi của Mục 9.1 theo một chiều.

::: pitfall
Các bộ lọc $H_\alpha$ là generic đối với các mô hình $M[G_\alpha]$. Với một poset không có nguyên tử, không có bộ lọc nào trong $M[G]$ mà generic đối với chính $M[G]$. Từ MA, ta có một bộ lọc gặp ít hơn $2^{\aleph_0}$ tập trù mật cho trước, và không bao giờ có một bộ lọc gặp tất cả các tập trù mật.
:::

::: check chk:itma-model
1. Trong chứng minh, vì sao ta không thể lập một danh sách mọi poset nhỏ có ccc của $M$ ngay từ đầu và chỉ xử lý các poset đó?
2. Ta dùng việc poset có ccc trong mô hình *cuối cùng* ở đâu?
3. Định lý nói gì với $\kappa = \omega_1^M$?
4. Cho GCH đúng trong $M$. Ta có thể lấy $\kappa = \omega_\omega^M$ không? Trong một mở rộng nào đó, $\mathrm{MA}$ có thể đúng cùng với $2^{\aleph_0} = \aleph_{\omega + 1}$ không?
:::
