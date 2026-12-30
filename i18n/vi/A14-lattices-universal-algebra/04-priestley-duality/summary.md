---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/04-priestley-duality/summary.md
source_hash: "03ba282f"
translator: agent
reviewed_by: ""
---

- Riêng một tôpô không phân biệt được xích $\mathbf{3}$ với $\mathbf{2} \times \mathbf{2}$. Thứ tự bao hàm giữa các lọc nguyên tố thì phân biệt được.
- Một không gian Priestley là một không gian compact có một thứ tự bộ phận, trong đó các tập trên vừa mở vừa đóng tách $x$ khỏi $y$ khi $x \not\le y$. Mỗi không gian như thế là một không gian Boole (@prop:prd-hausdorff). Các tập sắp thứ tự hữu hạn, $\omega + 1$ và các khối lập phương $2^S$ là các ví dụ.
- Không gian đối ngẫu $X(L)$ là tập các lọc nguyên tố của $L$, sắp thứ tự theo quan hệ bao hàm, với tôpô của $2^L$. Nó là một không gian Priestley (@thm:prd-dual-space).
- Ánh xạ $a \mapsto \widehat{a}$ là một đẳng cấu từ $L$ lên $\operatorname{ClopUp} X(L)$. Mỗi không gian Priestley $X$ đồng phôi và đẳng cấu thứ tự với $X(\operatorname{ClopUp} X)$ (@thm:prd-recover). Cả hai chứng minh đều dùng tính compact: phần 1 qua @lem:prd-separate, và phần 2 qua tính chất giao hữu hạn.
- Các đồng cấu bị chặn $L \to M$ tương ứng với các ánh xạ liên tục $X(M) \to X(L)$ bảo toàn thứ tự. Các đồng cấu đơn ánh cho các toàn ánh, và các đồng cấu toàn ánh cho các phép nhúng thứ tự (@thm:prd-maps).
- Với một dàn hữu hạn, $X(L)$ là $J(L)$ với thứ tự đảo ngược, và đối ngẫu này cho định lý Birkhoff (@prop:prd-finite).
- Một dàn là dàn Boole khi và chỉ khi thứ tự của $X(L)$ là quan hệ bằng nhau, và khi đó đối ngẫu Priestley là đối ngẫu Stone (@prop:prd-boolean). Dàn phân phối bị chặn tự do trên $S$ có không gian đối ngẫu $2^S$ (@prop:prd-free). Các lọc tương ứng với các tập trên đóng (@prop:prd-filters).
- Đối ngẫu Esakia mô tả các đại số Heyting bằng điều kiện: $\mathord{\downarrow} K$ vừa mở vừa đóng với mỗi tập vừa mở vừa đóng $K$ (@thm:prd-esakia).
- Các tập trên mở của một không gian Priestley lập thành một tôpô phổ, và điều này cho một song ánh với các không gian phổ. Các không gian phổ là phổ của các vành giao hoán (@thm:prd-spectral, trong đó phần 3 chỉ được phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ClopUp} X$ | dàn các tập trên vừa mở vừa đóng của một không gian Priestley $X$ | @sec:prd-ordered-spaces |
| $e(s)$ | tập các điểm $x$ của khối lập phương với $x(s) = 1$ | @sec:prd-ordered-spaces |
| $X(L)$ | không gian đối ngẫu của một dàn phân phối bị chặn $L$ | @sec:prd-dual-space |
| $\widehat{a}$ | tập các lọc nguyên tố chứa $a$ | @sec:prd-dual-space |
| $\varepsilon(x)$ | lọc nguyên tố gồm các tập trên vừa mở vừa đóng chứa $x$ | @sec:prd-recover |
| $h^*$ | ánh xạ đối ngẫu của một đồng cấu bị chặn $h$ | @sec:prd-maps |
| $J(L)$ | tập các phần tử bất khả quy đối với hội của một dàn hữu hạn $L$ | @sec:prd-maps |
| $a \to b$ | phần tử $c$ lớn nhất với $a \wedge c \le b$, trong một đại số Heyting | @sec:prd-heyting |
| $\mathord{\downarrow} K$ | tập các điểm nằm dưới ít nhất một điểm của $K$ | @sec:prd-heyting |
| $V(I)$ | tập các iđêan nguyên tố chứa một iđêan $I$ của một vành | @sec:prd-spectral |
