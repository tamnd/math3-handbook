---
title: "Một đường cong lấp đầy có thể trơn đến mức nào?"
source: content/G27-dimension-and-continua/01-peano-curves/08-pean-more-curves.md
source_hash: "38923c70"
translator: agent
reviewed_by: ""
---

Đường cong Hilbert thỏa một điều kiện Hölder với số mũ $\tfrac12$ (@prop:pean-hilbert-onto). Đường cong Peano cũng vậy (@exr:pean-peano-holder). Không đường cong phẳng nào làm tốt hơn.

::: proposition prop:pean-holder-limit (Số mũ một nửa là giới hạn) {lean="none: this library has not stated it yet"}
Cho $\gamma \colon I \to \mathbb{R}^2$ thỏa $\lvert \gamma(s) - \gamma(t) \rvert \le M \lvert s - t \rvert^{\alpha}$ với $\alpha > \tfrac12$. Khi đó $\gamma(I)$ không chứa tập mở khác rỗng nào.
:::

::: proof
Cắt $I$ thành $m$ đoạn có độ dài $1/m$. Ảnh của mỗi đoạn nằm trong một hình vuông cạnh $M m^{-\alpha}$, nên $\gamma(I)$ nằm trong $m$ hình vuông có tổng diện tích $M^2 m^{1 - 2 \alpha}$. Nếu $\gamma(I)$ chứa một hình vuông có diện tích $A > 0$, thì $A \le M^2 m^{1 - 2\alpha}$ với mọi $m$. Vì $1 - 2\alpha < 0$, điều này sai khi $m$ lớn.
:::

Cùng phép đếm này chứng minh @lem:pean-thin-image, với $n - 1$ thay cho $1$. Trong $\mathbb{R}^n$, cùng phép đếm này dùng được cho mỗi số mũ lớn hơn $1/n$.

Một đường cong có thể là đơn ánh mà vẫn lớn. Năm 1903, Osgood đã dựng một đường cong Jordan, tức là một ảnh đồng phôi của một đường tròn trong mặt phẳng, có diện tích ngoài dương [@osgood1903]. Một đường cong như vậy không chứa tập mở khác rỗng nào của mặt phẳng, vì một tập mở nhỏ nằm trong nó sẽ đồng phôi với một khoảng mở, trái với @cor:pean-invariance-dimension. Vậy diện tích của một tập không quyết định việc nó có lấp đầy không gian hay không.

Một kiểu trơn khác thì có thể có: đường cong Lebesgue của @ex:pean-lebesgue-curve khả vi tại mỗi điểm nằm ngoài tập Cantor.

::: check chk:pean-more-curves
1. Có ánh xạ Lipschitz nào từ $I$ lên $I^2$ không?
2. @prop:pean-holder-limit có chỉ ra rằng ảnh của một đường cong Hölder với số mũ $\tfrac23$ có diện tích bằng $0$ hay không?
:::
