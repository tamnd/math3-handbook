---
title: Tóm tắt
source: content/A5-galois-theory/04-separability-normality/summary.md
source_hash: "3c7d718b"
translator: agent
reviewed_by: ""
---

- Đạo hàm hình thức của $f = \sum a_ix^i$ là $f' = \sum ia_ix^{i-1}$ (@def:sepn-formal-derivative). Nó tuyến tính và tuân theo quy tắc tích (@prop:sepn-derivative-rules). Trong đặc số $p$, nó có thể bằng 0 với một $f$ khác hằng, như với $x^p$.
- Một nghiệm $\alpha$ của $f$ là nghiệm bội khi và chỉ khi $f'(\alpha) = 0$. Ước chung lớn nhất của $f$ và $f'$ là như nhau trên mọi mở rộng, và các nghiệm của nó là các nghiệm bội của $f$ (@thm:sepn-multiple-root). Chẳng hạn $\gcd(f, f') = (x - 1)^2(x + 1)$ với $f = (x - 1)^3(x + 1)^2$.
- Một đa thức là tách được khi nó không có nghiệm bội, tức là khi $\gcd(f, f') = 1$. Một phần tử là tách được khi đa thức tối tiểu của nó tách được, và một mở rộng đại số là tách được khi mọi phần tử của nó tách được (@def:sepn-separable).
- Một $f$ bất khả quy là tách được khi và chỉ khi $f' \neq 0$. Trong đặc số 0, mọi đa thức bất khả quy đều tách được (@thm:sepn-char-zero). Trong đặc số $p$, $f' = 0$ khi và chỉ khi $f = g(x^p)$ (@prop:sepn-inseparable-form). Trên $\mathbb{F}_p(t)$, $x^p - t = (x - \beta)^p$ bất khả quy và không tách được (@ex:sepn-xp-t).
- Thuật toán Yun lặp lại phép lấy ước chung lớn nhất với đạo hàm để viết $f = c\,a_1a_2^2\cdots a_k^k$ với các $a_i$ không có nhân tử bình phương (@alg:sepn-squarefree). Trên $\mathbb{F}_p$, nó thêm một bước lấy căn bậc $p$.
- Một trường là hoàn chỉnh khi mọi đa thức bất khả quy trên nó đều tách được (@def:sepn-perfect). Các trường đặc số 0 và các trường hữu hạn là hoàn chỉnh, và một trường đặc số $p$ là hoàn chỉnh khi và chỉ khi ánh xạ Frobenius của nó là toàn ánh (@thm:sepn-perfect-fields). $\mathbb{F}_p(t)$ không hoàn chỉnh.
- Tính tách được truyền xuống trong một tháp (@prop:sepn-tower), và cũng truyền lên: $L/K$ tách được khi và chỉ khi $L/E$ và $E/K$ tách được (@cor:sepn-separable-tower).
- Một mở rộng đại số là chuẩn tắc khi mọi đa thức bất khả quy có một nghiệm trong nó đều phân rã trong nó (@def:sepn-normal). Một mở rộng hữu hạn là chuẩn tắc khi và chỉ khi nó là một trường phân rã (@thm:sepn-normal-splitting). $\mathbb{Q}(\sqrt[3]{2})$ không chuẩn tắc trên $\mathbb{Q}$, và trong $\mathbb{Q} \subset \mathbb{Q}(\sqrt 2) \subset \mathbb{Q}(\sqrt[4]{2})$ mỗi bước là chuẩn tắc còn cả tháp thì không (@ex:sepn-not-transitive).
- Bao đóng chuẩn tắc của $L = K(\alpha_1, \dots, \alpha_n)$ là trường phân rã của $m_{\alpha_1}\cdots m_{\alpha_n}$, mở rộng chuẩn tắc nhỏ nhất của $K$ chứa $L$ (@def:sepn-normal-closure).
- Số các phép K-nhúng của một $L/K$ hữu hạn vào một trường đủ lớn là $[L : K]_s \leq [L : K]$, với dấu bằng khi và chỉ khi $L/K$ tách được (@thm:sepn-embeddings). Khi đó $\lvert\operatorname{Aut}(L/K)\rvert \leq [L : K]_s$, và $\lvert\operatorname{Aut}(L/K)\rvert = [L : K]$ khi và chỉ khi $L/K$ chuẩn tắc và tách được (@prop:sepn-aut-equality).
- Mọi mở rộng tách được hữu hạn đều là mở rộng đơn (@thm:sepn-primitive-element). Trên một trường vô hạn, $\alpha + c\beta$ dùng được với mọi $c$ trừ hữu hạn giá trị. $\sqrt 2 + \sqrt 3$ sinh ra $\mathbb{Q}(\sqrt 2, \sqrt 3)$, và $\sqrt[3]{2} + \omega$ với đa thức tối tiểu $x^6 + 3x^5 + 6x^4 + 3x^3 + 9x + 9$ sinh ra $\mathbb{Q}(\sqrt[3]{2}, \omega)$.
- $\mathbb{F}_p(s, t)/\mathbb{F}_p(s^p, t^p)$ có bậc $p^2$ và không có phần tử nguyên thủy, vì mọi phần tử có bậc không quá $p$ (@prop:sepn-no-primitive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f'$ | đạo hàm hình thức của một đa thức $f$ trên một trường | @sec:sepn-derivative |
| $[L : K]_s$ | bậc tách được của một mở rộng hữu hạn $L/K$, số các phép K-nhúng của nó vào một trường đủ lớn | @sec:sepn-embeddings |
