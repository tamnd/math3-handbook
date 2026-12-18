---
title: Mở rộng Galois
source: content/A6-modules/05-tensor-modules/08-tnsm-link-a5.md
source_hash: "a03cad09"
translator: agent
reviewed_by: ""
---

## Mở rộng Galois {#sec:tnsm-a5-link link=A5}

Mục tùy chọn này nối với lý thuyết Galois. A5, Chương 4 và Chương 6 nghiên cứu một mở rộng hữu hạn $K/k$ qua các đa thức tối tiểu và các tự đẳng cấu. @sec:tnsm-fields gợi ý một góc nhìn thứ hai, qua đại số $K \otimes_k K$. Nó là $K \times K$ trong @ex:tnsm-sqrt2, là tích của $K$ với một trường lớn hơn trong @ex:tnsm-cube-root, và có một phần tử lũy linh khác không trong @ex:tnsm-inseparable.

Một vành giao hoán là rút gọn khi phần tử lũy linh duy nhất của nó là $0$.

1. Một mở rộng hữu hạn $K/k$ là [[separable-extension|tách được]] khi và chỉ khi $K \otimes_k K$ rút gọn.
2. Một mở rộng hữu hạn $K/k$ bậc $n$ là [[galois-extension|mở rộng Galois]] khi và chỉ khi $K \otimes_k K \cong K^n$ như các $K$-đại số, với $K$ tác động lên nhân tử bên phải.

Với phần 1, cho $K/k$ tách được (@def:sepn-separable). Theo @thm:sepn-primitive-element, $K = k(\alpha) \cong k[x]/(f)$, với $f$ là đa thức tối tiểu của $\alpha$. Vì $f$ không có nghiệm bội, @thm:tnsm-fields cho thấy $K \otimes_k K$ là một tích các trường. Ngược lại, cho $\beta \in K$ không tách được, với đa thức tối tiểu $m_\beta$ trên $k$. Khi đó $k$ có đặc số $p > 0$, và @prop:sepn-inseparable-form cho $m_\beta = q(x^p)$ với $q(\beta^p) = 0$. Vậy $y - \beta^p$ chia hết $q(y)$ trong $K[y]$, và $(x - \beta)^p = x^p - \beta^p$ chia hết $m_\beta$ trong $K[x]$. Theo @thm:tnsm-fields, $K \otimes_k k(\beta) \cong K[x]/(m_\beta)$ có một phần tử lũy linh khác không. Một cơ sở của $K$ trên $k$ mở rộng một cơ sở của $k(\beta)$ làm cho $K \otimes_k k(\beta)$ thành một vành con của $K \otimes_k K$ (@prop:tnsm-direct-sums), nên $K \otimes_k K$ không rút gọn.

Với phần 2, cho $K/k$ là mở rộng Galois với nhóm $G$. Khi đó $K = k(\alpha)$, và đa thức tối tiểu $f$ của $\alpha$ tách trên $K$ thành $n$ nhân tử phân biệt $x - \sigma(\alpha)$, $\sigma \in G$. Vậy @thm:tnsm-fields cho
$$ K \otimes_k K \cong K[x]/(f) \cong K^n, \qquad a \otimes b \mapsto \bigl(\sigma(a)b\bigr)_{\sigma \in G} . $$
Ngược lại, cho $K \otimes_k K \cong K^n$ như các $K$-đại số. Một ánh xạ $K$-đại số $K^n \to K$ biến một phần tử lũy đẳng chuẩn thành $1$ và các phần tử còn lại thành $0$, nên các ánh xạ này chính là $n$ phép chiếu. Mỗi phép chiếu cho một ánh xạ $K$-đại số $\pi : K \otimes_k K \to K$. Khi đó $\sigma(a) = \pi(a \otimes 1)$ là một phép $k$-nhúng $K \to K$, là toàn ánh vì $K$ có số chiều hữu hạn, và $\pi(a \otimes b) = \sigma(a)b$. Vậy $n$ ánh xạ $\pi$ cho $n$ tự đẳng cấu phân biệt, và $|\operatorname{Aut}(K/k)| \geq n = [K : k]$. Chặn $|\operatorname{Aut}(K/k)| \leq [K : k]$ của @prop:sepn-aut-equality cho đẳng thức. Theo điều kiện (c) của @thm:ftgt-galois-equiv, $K/k$ là mở rộng Galois.

@ex:tnsm-cube-root là trường hợp ở giữa: $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ tách được nhưng không phải mở rộng Galois. Bình phương tensor của nó là một tích các trường, với một nhân tử $K$ ứng với tự đẳng cấu duy nhất của nó.
