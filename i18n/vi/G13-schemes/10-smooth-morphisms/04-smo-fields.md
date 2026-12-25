---
title: "Các vi phân của trường"
source: content/G13-schemes/10-smooth-morphisms/04-smo-fields.md
source_hash: "932303a5"
translator: agent
reviewed_by: ""
---

Trường thặng dư của một điểm là một mở rộng hữu hạn sinh của trường cơ sở, và về sau ta so sánh các vi phân của nó với các vi phân của lược đồ. Khi nào $\Omega_{K/k}$ đo số tham số độc lập của $K$? Trong đặc số $p$, câu hỏi này cần sự cẩn thận: đạo hàm của $x^p - t$ là $0$.

::: proposition prop:smo-fields (Vi phân của một mở rộng trường) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K/k$ là một mở rộng trường hữu hạn sinh.

1. Cho $k \subseteq L \subseteq K$ với $K/L$ hữu hạn và tách được. Khi đó $K \otimes_L \Omega_{L/k} \to \Omega_{K/k}$ là một đẳng cấu. Nói riêng, $\Omega_{K/L} = 0$.
2. Nếu $k$ là hoàn chỉnh thì $\dim_K \Omega_{K/k} = \operatorname{trdeg}_k K$.
3. Nếu $\Omega_{K/k} = 0$ thì $K/k$ là hữu hạn và tách được.
:::

::: proof
1. Theo A5, @thm:sepn-primitive-element, $K = L[x]/(g)$ với $g$ bất khả quy và tách được. Gọi $\theta$ là lớp của $x$, nên $g'(\theta) \neq 0$. Cho $D : L \to M$ là một $k$-phép suy dẫn vào một $K$-không gian vectơ, và cho $g^D \in M[x]$ có các hệ số $D(g_i)$. Một mở rộng của $D$ lên $K$ được xác định bởi $D(\theta)$, và điều kiện duy nhất là $g^D(\theta) + g'(\theta)D(\theta) = 0$. Điều kiện này có đúng một nghiệm. Vậy mỗi phép suy dẫn mở rộng theo đúng một cách. Theo @thm:smo-sequences, $\alpha$ là đơn ánh với ảnh là một hạng tử trực tiếp. Mỗi ánh xạ tuyến tính trên đối hạt nhân $\Omega_{K/L}$ là một mở rộng của phép suy dẫn $0$, nên nó là $0$. Do đó $\Omega_{K/L} = 0$.
2. Theo G7, @lem:vdim-separating, có một cơ sở siêu việt $x_1, \dots, x_d$ của $K/k$ sao cho $K$ là hữu hạn và tách được trên $L = k(x_1, \dots, x_d)$. Trường $L$ là một địa phương hóa của một vành đa thức. Vậy $dx_1, \dots, dx_d$ là một cơ sở của $\Omega_{L/k}$ theo @prop:smo-jacobian và @prop:smo-base-change. Theo phần 1, nó cũng là một cơ sở của $\Omega_{K/k}$.
3. Trong đặc số $0$, trường $k$ là hoàn chỉnh. Theo phần 2, mở rộng là đại số, nên nó hữu hạn, và nó tách được. Bây giờ cho đặc số là $p$.

    *Khẳng định:* $K = k(K^p)$. Nếu không, ta thu được $K$ từ $k(K^p)$ bằng cách lần lượt thêm vào hữu hạn phần tử, và ta bỏ đi mỗi phần tử không cần đến. Gọi $\theta$ là phần tử cuối cùng, được thêm vào trường $L$. Khi đó $\theta \notin L$ và $\theta^p \in L$, nên $K = L[x]/(x^p - \theta^p)$. Đạo hàm của $x^p - \theta^p$ là $0$, nên $\Omega_{K/L} \cong K$. Nhưng $\Omega_{K/L}$ là một thương của $\Omega_{K/k} = 0$. Điều này chứng minh khẳng định.

    Lặp lại khẳng định, ta được $K = k(K^{p^m})$ với mọi $m$. Cho $x_1, \dots, x_d$ là một cơ sở siêu việt của $K/k$ và $L = k(x_1, \dots, x_d)$. Đa thức tối tiểu của một phần tử $\theta \in K$ trên $L$ là $h(x^{p^m})$ với $h$ tách được, theo A5, @prop:sepn-inseparable-form, áp dụng nhiều lần. Vậy $\theta^{p^m}$ tách được trên $L$. Vì $K/L$ là hữu hạn nên cùng một $m$ dùng được cho một tập sinh hữu hạn, và khi đó cho mọi phần tử của $K$. Do đó $K = k(K^{p^m})$ tách được trên $L$. Theo phần 1, $\Omega_{K/k}$ có số chiều $d$. Vậy $d = 0$, và $K$ là hữu hạn và tách được trên $k$.
:::

::: example ex:smo-inseparable-field (Một mở rộng trường có vi phân)
Cho $k = \mathbb{F}_p(t^p) \subset K = \mathbb{F}_p(t)$. Khi đó $K = k[x]/(x^p - t^p)$, và đạo hàm của $x^p - t^p$ là $0$. Vậy $\Omega_{K/k} = K\,dt$ có số chiều $1$, nhưng bậc siêu việt là $0$. Trường $k$ không hoàn chỉnh, nên phần 2 không áp dụng được. Hàm $t$ không phải là hằng theo nghĩa của các phép suy dẫn, mặc dù $t^p \in k$.

Về mặt hình học, đây là ánh xạ Frobenius của đường thẳng, $t \mapsto t^p$, tại điểm tổng quát. Nó là song ánh trên các điểm, nhưng đạo hàm của nó bằng $0$ tại mỗi điểm.
:::

::: check chk:smo-fields
1. Tìm một cơ sở của $\Omega_{K/k}$ với $k = \mathbb{Q}$ và $K = \mathbb{Q}(x, \sqrt{x^3 - x})$. Biểu diễn $dy$ với $y = \sqrt{x^3 - x}$.
2. Cho $K = \mathbb{F}_p(s, t)$. Tìm số chiều của $\Omega_{K/k}$ với $k = \mathbb{F}_p$, $\mathbb{F}_p(s)$, $\mathbb{F}_p(s^p, t^p)$.
3. Chứng minh của phần 1 dùng giả thiết $K/L$ tách được ở đâu?
:::
