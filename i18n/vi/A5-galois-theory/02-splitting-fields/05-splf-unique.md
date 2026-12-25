---
title: Tính duy nhất của trường phân rã
source: content/A5-galois-theory/02-splitting-fields/05-splf-unique.md
source_hash: "30dcaacb"
translator: agent
reviewed_by: ""
---

Phép dựng Kronecker phải đưa ra các lựa chọn: dùng nhân tử bất khả quy nào trước, và gọi nghiệm nào là $\alpha_1$. Trên $\mathbb{Q}$ ta cũng có thể lấy các nghiệm trong $\mathbb{C}$. Mục này chỉ ra rằng mọi lựa chọn đó đều cho các trường đẳng cấu với nhau. Chứng minh lặp lại @thm:splf-extension một lần cho mỗi nghiệm, theo ba bước:

1. ghép thêm một nghiệm $\alpha$ của một nhân tử bất khả quy $p$ của $f$ có bậc ít nhất 2;
2. mở rộng $\sigma$ tới $K(\alpha)$ theo @thm:splf-extension, theo một trong nhiều nhất $\deg p$ cách;
3. áp dụng quy nạp cho $L$ trên trường cơ sở lớn hơn $K(\alpha)$, với bậc $[L : K(\alpha)]$ nhỏ hơn.

::: theorem thm:splf-uniqueness (Tính duy nhất của trường phân rã)
Cho $\sigma \colon K \to K'$ là một đẳng cấu trường và $f \in K[x]$ có bậc ít nhất 1. Cho $L$ là một trường phân rã của $f$ trên $K$ và $L'$ là một trường phân rã của $f^\sigma$ trên $K'$. Khi đó:

1. $\sigma$ mở rộng được thành một đẳng cấu $L \to L'$;
2. số các đẳng cấu $L \to L'$ mở rộng $\sigma$ nhiều nhất là $[L : K]$;
3. số đó bằng $[L : K]$ khi các nghiệm của $f^\sigma$ trong $L'$ phân biệt.
:::

::: proof
Quy nạp theo $[L : K]$. Nếu $[L : K] = 1$, thì $L = K$ và $f$ tách được hoàn toàn trên $K$, dưới dạng $c\prod(x - \alpha_i)$. Khi đó $f^\sigma = \sigma(c)\prod(x - \sigma(\alpha_i))$ tách được hoàn toàn trên $K'$. Vì $L'$ sinh trên $K'$ bởi các nghiệm $\sigma(\alpha_i)$, nên $L' = K'$. Vậy chính $\sigma$ là mở rộng duy nhất, và cả ba phần đều đúng.

Cho $[L : K] > 1$. Có một nghiệm của $f$ trong $L$ không nằm trong $K$, vì $L$ sinh bởi các nghiệm. Đa thức tối tiểu $p$ của nó là một nhân tử bất khả quy của $f$ có bậc $d \geq 2$. Chọn một nghiệm $\alpha \in L$ của $p$. Đa thức $p^\sigma$ chia hết $f^\sigma$, nên nó tách được hoàn toàn trên $L'$ (@prop:splf-split-factors). Cho $\alpha'_1, \dots, \alpha'_r$ là các nghiệm phân biệt của nó trong $L'$, khi đó $1 \le r \le d$.

Theo @thm:splf-extension, mỗi $\alpha'_j$ cho một đẳng cấu $\tau_j \colon K(\alpha) \to K'(\alpha'_j)$ mở rộng $\sigma$. Bây giờ $L$ là một trường phân rã của $f$ trên $K(\alpha)$, vì nó sinh trên $K(\alpha)$ bởi cùng các nghiệm đó. Theo cùng cách đó, $L'$ là một trường phân rã của $f^{\tau_j} = f^\sigma$ trên $K'(\alpha'_j)$. Theo công thức tháp, $[L : K(\alpha)] = [L : K]/d < [L : K]$. Vậy theo giả thiết quy nạp, mỗi $\tau_j$ mở rộng được thành một đẳng cấu $L \to L'$, điều này chứng minh phần 1. Nó cũng mở rộng được theo nhiều nhất $[L : K]/d$ cách, với dấu bằng khi các nghiệm của $f^\sigma$ phân biệt.

Mọi đẳng cấu $\rho \colon L \to L'$ mở rộng $\sigma$ đều gửi $\alpha$ tới một nghiệm của $p^\sigma$, nên nó mở rộng đúng một $\tau_j$. Do đó số các mở rộng của $\sigma$ nhiều nhất là
$$ r \cdot \frac{[L : K]}{d} \le d \cdot \frac{[L : K]}{d} = [L : K] . $$
Khi các nghiệm của $f^\sigma$ phân biệt, các nghiệm của nhân tử $p^\sigma$ của nó cũng phân biệt. Khi đó $r = d$, mọi phép đếm ở trên đều có dấu bằng, và số đó là $[L : K]$.
:::

::: lean thm:splf-uniqueness
:::

::: corollary cor:splf-unique-over-k (Các trường phân rã trên cùng một trường)
Hai trường phân rã bất kỳ $L_1$ và $L_2$ của $f \in K[x]$ trên $K$ đẳng cấu với nhau qua một đẳng cấu giữ cố định mọi phần tử của $K$.
:::

::: proof
Áp dụng @thm:splf-uniqueness với $K' = K$ và $\sigma$ là ánh xạ đồng nhất, khi đó $f^\sigma = f$.
:::

::: lean cor:splf-unique-over-k
:::

Vậy ta có thể nói về trường phân rã của $f$ trên $K$, miễn là ta nhớ rằng đẳng cấu giữa hai bản sao không duy nhất. Với $f$ trên $\mathbb{Q}$, ta lấy bản sao nằm trong $\mathbb{C}$.

::: example ex:splf-two-routes (Hai con đường tới trường phân rã của x³ − 2)
Phép dựng Kronecker có thể bắt đầu với một nghiệm bất kỳ. Bắt đầu với $\theta = \sqrt[3]{2}$ cho tháp $\mathbb{Q} \subset \mathbb{Q}(\theta) \subset \mathbb{Q}(\theta, \omega)$. Bắt đầu với $\omega\theta$ cho $\mathbb{Q} \subset \mathbb{Q}(\omega\theta) \subset \mathbb{Q}(\omega\theta, \theta)$, cũng là trường đó trong $\mathbb{C}$. Bắt đầu với một nghiệm trừu tượng $t$ của $x^3 - 2$ cho trường $K_2$ của @ex:splf-kronecker-cbrt2. Hệ quả nói rằng $K_2 \cong \mathbb{Q}(\theta, \omega)$. Định lý nói nhiều hơn: có đúng $6 = [K_2 : \mathbb{Q}]$ đẳng cấu như vậy, vì $x^3 - 2$ có các nghiệm phân biệt.
:::

Phép đếm trong phần 2 là điểm khởi đầu của lý thuyết Galois. Khi $L' = L$, các đẳng cấu $L \to L$ giữ cố định $K$ tạo thành một nhóm, và phần 2 chặn trên cấp của nhóm đó. Nhóm đó là chủ đề của mục tiếp theo.

::: pitfall pit:splf-not-canonical (Đẳng cấu không chính tắc)
Hai trường phân rã đẳng cấu với nhau, nhưng không có đẳng cấu nào được ưu tiên. Trường $\mathbb{Q}(\theta, \omega)$ có sáu đẳng cấu tới chính nó giữ cố định $\mathbb{Q}$, và mỗi đẳng cấu đó hợp với một đẳng cấu $K_2 \to \mathbb{Q}(\theta, \omega)$ cho một đẳng cấu khác. Vậy nghiệm “duy nhất” $t$ của $x^3 - 2$ trong $K_2$ không ứng với một căn bậc ba phức nào cố định. Nó có thể được gửi tới bất kỳ căn nào trong ba căn.
:::

::: check chk:splf-unique
1. Trong chứng minh, vì sao $L$ là một trường phân rã của $f$ trên $K(\alpha)$?
2. Cho $f = (x^2 - 2)^2$. Có bao nhiêu đẳng cấu $\mathbb{Q}(\sqrt 2) \to \mathbb{Q}(\sqrt 2)$ giữ cố định $\mathbb{Q}$? So sánh với cận của định lý.
3. Trên $\mathbb{F}_2$, đa thức $x^2 + x + 1$ có trường phân rã $\mathbb{F}_4$. Có bao nhiêu đẳng cấu $\mathbb{F}_4 \to \mathbb{F}_4$ giữ cố định $\mathbb{F}_2$?
:::
