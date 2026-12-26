---
title: "Ba mô hình"
source: content/G6-riemann-surfaces/09-uniformization/01-unfm-models.md
source_hash: "4d9c2954"
translator: agent
reviewed_by: ""
---

Mặt cầu $\mathbb{P}^1$, mặt phẳng $\mathbb{C}$ và đĩa đơn vị $\mathbb{D}$ là các mặt mà định lý của chương này cần đến. Mục này chứng tỏ rằng chúng khác nhau, và trình bày kế hoạch của chứng minh.

## Các mô hình và các tự đẳng cấu của chúng

::: proposition prop:unfm-models (Ba mô hình) {lean="none: Mathlib không có cấu trúc phức trên mặt cầu Riemann, nên thiếu các khẳng định về nó và phần 3, và Lean không chứng minh rằng ánh xạ Cayley là toàn ánh lên đĩa"}
1. Các mặt $\mathbb{P}^1$, $\mathbb{C}$ và $\mathbb{D}$ đơn liên (@def:fgrp-simply-connected), và không có hai mặt nào trong số đó song chỉnh hình với nhau.
2. Nửa mặt phẳng trên $H = \{ \operatorname{Im} z > 0 \}$ song chỉnh hình với $\mathbb{D}$ qua $z \mapsto \frac{z - i}{z + i}$.
3. Mỗi tự đẳng cấu của $\mathbb{P}^1$ có một điểm bất động. Các tự đẳng cấu của $\mathbb{C}$ không có điểm bất động là các phép tịnh tiến $z \mapsto z + b$ với $b \neq 0$.
:::

::: proof
1. Mặt cầu $S^2$ đơn liên theo @prop:fgrp-sphere. Các tập $\mathbb{C}$ và $\mathbb{D}$ lồi, nên chúng đơn liên. Chỉ có $\mathbb{P}^1$ là compact. Một ánh xạ chỉnh hình $\mathbb{C} \to \mathbb{D}$ là một hàm nguyên bị chặn, nên nó là hằng theo định lý Liouville (@thm:cif-liouville), và nó không song chỉnh hình.
2. Ta có $|z - i| < |z + i|$ đúng khi $z$ gần $i$ hơn $-i$, tức là khi $\operatorname{Im} z > 0$. Ánh xạ ngược là $w \mapsto i \frac{1 + w}{1 - w}$.
3. Ta dùng @thm:rsurf-automorphisms. Một tự đẳng cấu của $\mathbb{P}^1$ là một ánh xạ Möbius $\frac{az + b}{cz + d}$. Nếu $c = 0$ thì nó cố định $\infty$. Nếu $c \neq 0$ thì phương trình $c z^2 + (d - a) z - b = 0$ có một nghiệm trong $\mathbb{C}$, và nghiệm đó là một điểm bất động. Một tự đẳng cấu của $\mathbb{C}$ có dạng $az + b$ với $a \neq 0$. Nếu $a \neq 1$ thì nó cố định $\frac{b}{1 - a}$.
:::

Mặt phẳng và đĩa đồng phôi với nhau, chẳng hạn qua $z \mapsto z/(1 + |z|)$ từ $\mathbb{C}$ lên $\mathbb{D}$. Vậy tôpô không phân biệt được chúng, nhưng cấu trúc phức thì có. Đĩa có những hàm chỉnh hình bị chặn khác hằng, còn mặt phẳng thì không có hàm nào như vậy. Các tự đẳng cấu cho thấy cùng sự khác biệt đó. Các tự đẳng cấu của $\mathbb{P}^1$, của $\mathbb{C}$ và của $H$ lần lượt được cho bởi $3$ số phức, $2$ số phức và $3$ số thực.

## Kế hoạch của chứng minh

Cho $X$ là một mặt Riemann đơn liên. Ta muốn có một ánh xạ chỉnh hình đơn ánh từ $X$ vào $\mathbb{P}^1$. Nhờ [[riemann-mapping-theorem|định lý ánh xạ Riemann]] (@thm:rmt-riemann-mapping), ta biết các miền đơn liên trong $\mathbb{C}$, nên một ánh xạ như vậy giải quyết được vấn đề.

Hãy tìm một ánh xạ $f$ vào đĩa với $f(p) = 0$ tại một điểm $p$ và không có không điểm nào khác. Khi đó $G = - \log |f|$ điều hòa và dương trên $X \setminus \{ p \}$, với một cực lôgarit tại $p$. Theo ngôn ngữ vật lý, $G$ là thế vị của một điện tích điểm tại $p$ khi biên của $X$ được giữ ở thế vị $0$. Trên $\mathbb{D}$ với $p = 0$, thế vị này là $- \log |z|$. Vậy trước hết ta tìm $G$, rồi tìm $f$ từ $G$.

Cách này chỉ dùng được khi $G$ tồn tại. Trên $\mathbb{P}^1$ nó không tồn tại, vì một hàm điều hòa trên một mặt compact với một cực lôgarit sẽ có một điện tích không có điện tích đối ứng. Trên $\mathbb{C}$ nó cũng không tồn tại. Thế vị cho đĩa $|z| < R$ là $\log(R/|z|)$, dần tới $\infty$ khi $R \to \infty$. Mục 9.4 đưa ra chứng minh. Trong các trường hợp này ta dùng một hàm thứ hai, lưỡng cực của Mục 4.6 với một cực điểm giống $1/z$, và nhận được trực tiếp một ánh xạ vào $\mathbb{P}^1$.

Để tìm $G$, ta cần nghiệm của các bài toán biên trên một mặt. Ta không giả thiết rằng trên $X$ có sẵn một hàm chỉnh hình nào. Ý tưởng của Perron là dựng các hàm điều hòa như bao trên của những hàm dễ viết ra. Các Mục 9.2 và 9.3 giải thích ý tưởng này.

::: check chk:unfm-models
1. Tìm một ánh xạ song chỉnh hình từ dải $\{ 0 < \operatorname{Im} z < \pi \}$ lên $\mathbb{D}$.
2. Chứng minh rằng $\mathbb{C} \setminus \{ 0 \}$ và $\mathbb{D} \setminus \{ 0 \}$ không song chỉnh hình.
3. Tìm một tự đẳng cấu của $H$ không có điểm bất động trong $H$, và một tự đẳng cấu có đúng một điểm bất động.
:::
