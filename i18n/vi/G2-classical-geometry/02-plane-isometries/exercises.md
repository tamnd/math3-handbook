---
title: Bài tập
source: content/G2-classical-geometry/02-plane-isometries/exercises.md
source_hash: "876c483b"
translator: agent
reviewed_by: ""
---

::: exercise exr:ipl-reflection-matrix {level=1}
Viết phép phản xạ qua đường thẳng $y = 2x + 1$ dưới dạng một công thức $(x, y) \mapsto (\ldots, \ldots)$. Kiểm tra rằng nó giữ nguyên $(0, 1)$ và $(1, 3)$.
:::

::: exercise exr:ipl-two-meeting {level=1}
Cho $\ell$ là trục $x$ và $m$ là đường thẳng $y = x$. Tìm $\sigma_m \sigma_\ell$ và $\sigma_\ell \sigma_m$ dưới dạng công thức, và gọi tên chúng.
:::

::: exercise exr:ipl-type {level=1}
Tìm loại của mỗi phép đẳng cự. Với một phép quay, hãy cho tâm, và với một phép phản xạ hoặc một phép đối xứng trượt, hãy cho trục.

1. $(x, y) \mapsto (y, x)$.
2. $(x, y) \mapsto (-x + 4, -y + 2)$.
3. $(x, y) \mapsto (y + 2, x)$.
4. $(x, y) \mapsto (x + 1, y - 3)$.
:::

::: exercise exr:ipl-glide-three {level=2}
Viết phép đối xứng trượt $(x, y) \mapsto (x + 2, -y)$ thành một tích của ba phép phản xạ. Chứng tỏ rằng nó không phải là tích của ít phép phản xạ hơn. Bạn có thể chọn ba gương sao cho không gương nào là trục $x$ không?
:::

::: exercise exr:ipl-conj-translation {level=2}
Chứng tỏ rằng các phép quay quanh $O$ không tạo thành một nhóm con chuẩn tắc của $E(2)$. Tìm liên hợp của $\rho_{O, \theta}$ bởi $\tau_{\mathbf{v}}$.
:::

::: exercise exr:ipl-rotation-centre {level=2}
Tìm loại của $\rho_{(1, 0), \pi/2}\, \rho_{(0, 0), \pi/2}$ bằng một phép tính với ma trận. Sau đó kiểm tra kết quả bằng @prop:ipl-rotation-product.
:::

::: exercise exr:ipl-similarity-fixed {level=2}
Tìm tỉ số, góc và tâm của phép đồng dạng xoắn $z \mapsto (1 + i)z + 2$. Viết nó dưới dạng $\delta_{c, k} \rho_{c, \theta}$.
:::

::: exercise exr:ipl-segment-isometries {level=2}
Cho $s$ là đoạn thẳng từ $(-1, 0)$ đến $(1, 0)$. Tìm mọi phép đẳng cự $f$ với $f(s) = s$, và chứng tỏ rằng chúng tạo thành một nhóm có bốn phần tử.
:::

::: exercise exr:ipl-two-fixed {level=2}
Cho $f$ là một phép đẳng cự giữ nguyên hai điểm phân biệt $P$ và $Q$. Chứng tỏ rằng $f$ là ánh xạ đồng nhất hoặc phép phản xạ qua đường thẳng $PQ$.
:::

::: exercise exr:ipl-three-concurrent {level=3}
Cho $\ell$, $m$ và $n$ là ba đường thẳng đi qua một điểm $P$. Chứng tỏ rằng $\sigma_n \sigma_m \sigma_\ell$ là phép phản xạ qua một đường thẳng đi qua $P$. Chứng tỏ điều tương tự cho ba đường thẳng song song, với một đường thẳng song song với chúng.
:::

::: exercise exr:ipl-chasles-synthetic {level=3}
Cho $\ell$, $m$ và $n$ là ba đường thẳng không cùng đi qua một điểm và không cùng song song. Chứng tỏ, không dùng tọa độ, rằng $\sigma_n \sigma_m \sigma_\ell$ là một phép đối xứng trượt. Hãy dùng sự tự do trong cách chọn các cặp đường thẳng ở @prop:ipl-two-reflections.
:::

::: exercise exr:ipl-dihedral-mirrors {level=3}
Cho $\ell$ và $m$ là các đường thẳng qua $O$ tạo với nhau góc $\pi/k$, với $k \ge 2$. Chứng tỏ rằng $\sigma_\ell$ và $\sigma_m$ sinh ra một nhóm có $2k$ phần tử, và nhóm này là nhóm nhị diện $D_k$ của @thm:ipl-leonardo.
:::

::: exercise exr:ipl-finite-order {level=3}
Một phép đẳng cự $f$ có cấp hữu hạn khi $f^n = \mathrm{id}$ với một $n \ge 1$ nào đó. Chứng tỏ rằng một phép đẳng cự có cấp hữu hạn là ánh xạ đồng nhất, một phép phản xạ hoặc một phép quay một góc là bội hữu tỉ của $2\pi$.
:::

::: exercise exr:ipl-decompose-random {level=3 compute=true}
Thêm một phép thử vào `examples/G2/isom` để kiểm tra rằng @alg:ipl-decompose trả về $0$ phép phản xạ cho ánh xạ đồng nhất, $1$ cho một phép phản xạ, $2$ cho một phép tịnh tiến hoặc một phép quay và $3$ cho một phép đối xứng trượt. Chạy nó trên $1000$ tích ngẫu nhiên của các phép phản xạ, và đếm xem mỗi loại xuất hiện bao nhiêu lần với các tích của $1$, $2$ và $3$ phép phản xạ.
:::

::: exercise exr:ipl-chasles-motion {level=4 source=chasles1830}
Chasles phát biểu định lý của ông cho không gian. Cho $f(x) = Ax + b$ là một phép đẳng cự của $\mathbb{R}^3$ với $\det A = 1$. Chứng tỏ rằng $f$ là một phép tịnh tiến hoặc một chuyển động đinh vít: một phép quay quanh một đường thẳng, theo sau là một phép tịnh tiến dọc theo cùng đường thẳng đó.
:::

::: exercise exr:ipl-bounded-orbit {level=4 source=weyl1952}
Weyl giải thích rằng mỗi đối xứng của một hình bị chặn, như một hoa văn hình hoa thị, giữ nguyên tâm của nó. Cho $G$ là một nhóm các phép đẳng cự của mặt phẳng, hữu hạn hoặc vô hạn, sao cho quỹ đạo $\{ g(P) : g \in G \}$ của một điểm $P$ bị chặn. Chứng tỏ rằng mọi phần tử của $G$ giữ nguyên một điểm. Hãy dùng hình tròn đóng nhỏ nhất chứa quỹ đạo, và chứng tỏ rằng nó là duy nhất.
:::

::: exercise exr:ipl-napoleon {level=4 source=coxeter1967}
Trên các cạnh của một tam giác $ABC$, dựng ba tam giác đều ở phía ngoài nó. Chứng tỏ rằng các tâm của chúng là các đỉnh của một tam giác đều. Hãy dùng tích của ba phép quay một góc $2\pi/3$ quanh các tâm đó.
:::

## Cùng trao đổi

- Euclid dời một tam giác lên một tam giác khác để chứng minh c.g.c, còn Hilbert biến c.g.c thành một tiên đề. Sau chương này, bạn thích cách nào hơn trong hai cách đó, và vì sao?
- Một giấy dán tường lặp lại một hoa văn theo hai hướng, còn một đường diềm lặp lại nó theo một hướng. Những loại nào trong năm loại phép đẳng cự có thể là đối xứng của một đường diềm?
- Dự án: chụp ảnh một tòa nhà hoặc một cái cây có một nhóm đối xứng hữu hạn, và tìm nhóm đó bằng @thm:ipl-leonardo.
