---
title: Tỉ lệ thức
source: content/S11-expressions-and-equations/08-fractions-brackets/04-proportions.md
source_hash: "1104c11a"
translator: agent
reviewed_by: ""
---

Một tấm ảnh rộng 3 cm và cao 2 cm. Bạn phóng to nó mà giữ nguyên hình dạng, và tấm ảnh mới rộng 9 cm. Tấm ảnh mới cao bao nhiêu? @fig:fra-ratios vẽ các hình chữ nhật có cùng hình dạng. Ở mỗi hình, chiều cao chia cho chiều rộng đều bằng cùng một số, $\frac{2}{3}$. Các đỉnh của chúng nằm trên một đường thẳng đi qua đỉnh ở gốc tọa độ.

::: figure fig:fra-ratios {fig=s11-fra-ratios width=0.55}
Các hình chữ nhật $3$ nhân $2$, $6$ nhân $4$ và $9$ nhân $6$ có cùng hình dạng. Ở mỗi hình, chiều cao chia cho chiều rộng là $\frac{2}{3} = \frac{4}{6} = \frac{6}{9}$, và đỉnh ở xa nằm trên đường nét đứt.
:::

Gọi $x$ là chiều cao mới, cùng hình dạng cho ta phương trình $\frac{x}{9} = \frac{2}{3}$. Một phương trình nói rằng hai phân số bằng nhau là một [tỉ lệ thức]{.idx}. Nhân hai vế với 9: $x = \frac{18}{3} = 6$. Tấm ảnh mới cao 6 cm.

## Nhân chéo

Trong tỉ lệ thức $\frac{4}{6} = \frac{10}{15}$, hãy nhân mỗi tử số với mẫu số ở vế bên kia: $4 \cdot 15 = 60$ và $6 \cdot 10 = 60$. Hai tích bằng nhau. @fig:fra-cross vẽ hai tích này thành hai mũi tên bắt chéo nhau.

::: figure fig:fra-cross {fig=s11-fra-cross width=0.8}
(a) Trong $\frac{4}{6} = \frac{10}{15}$, nhân theo mỗi mũi tên: $4 \cdot 15 = 60$ và $6 \cdot 10 = 60$. (b) Cùng quy tắc đó với chữ: $\frac{a}{b} = \frac{c}{d}$ cho $ad = bc$.
:::

::: definition def:fra-cross (Nhân chéo) {lean="none: a name for a step; the fact behind it is the proposition below"}
Trong một tỉ lệ thức $\frac{a}{b} = \frac{c}{d}$, **nhân chéo** là thay tỉ lệ thức bằng phương trình $ad = bc$. Bước này gọi là **phép nhân chéo**.
:::

Bước này được phép nhờ mệnh đề sau.

::: proposition prop:fra-cross (Nhân chéo)
Cho $a$, $b$, $c$ và $d$ là các số với $b \ne 0$ và $d \ne 0$. Khi đó $\frac{a}{b} = \frac{c}{d}$ đúng khi và chỉ khi $ad = bc$ đúng.
:::

::: proof
Giả sử $\frac{a}{b} = \frac{c}{d}$. Nhân hai vế với $bd$. Ở vế trái, $\frac{a}{b} \cdot bd = ad$, vì $b$ được giản ước. Ở vế phải, $\frac{c}{d} \cdot bd = bc$, vì $d$ được giản ước. Vậy $ad = bc$. Bây giờ giả sử $ad = bc$. Số $bd$ khác 0, vì $b \ne 0$ và $d \ne 0$. Chia hai vế cho $bd$. Ở vế trái bạn được $\frac{ad}{bd} = \frac{a}{b}$, còn ở vế phải được $\frac{bc}{bd} = \frac{c}{d}$. Vậy $\frac{a}{b} = \frac{c}{d}$.
:::

::: lean prop:fra-cross
:::

Vậy nhân chéo cho một [[equivalent-equations|phương trình tương đương]]. Nó cũng chính là khử mẫu với bội chung $bd$.

::: example ex:fra-syrup (Một công thức pha chế)
Một loại nước uống dùng 2 cốc si-rô cho 5 cốc nước. Cần bao nhiêu si-rô cho 20 cốc nước? Tỉ số giữa si-rô và nước giữ nguyên, nên $\frac{x}{20} = \frac{2}{5}$.

$$
\begin{aligned} \frac{x}{20} &= \frac{2}{5} && \text{tỉ lệ thức} \\ 5x &= 40 && \text{nhân chéo: } x \cdot 5 = 20 \cdot 2 \\ x &= 8 && \text{chia cho } 5 \end{aligned}
$$

Thử lại: $\frac{8}{20} = \frac{2}{5}$, vì cả hai đều bằng $0.4$. Vậy cần 8 cốc si-rô.
:::

Chữ cũng có thể nằm ở mẫu số. Khi đó một số giá trị không được phép, vì mẫu số phải khác 0.

::: example ex:fra-letter-below (Chữ ở mẫu số)
Giải $\frac{3}{x + 1} = \frac{2}{x}$. Các mẫu số $x + 1$ và $x$ phải khác 0, nên $x \ne -1$ và $x \ne 0$.

$$
\begin{aligned} \frac{3}{x + 1} &= \frac{2}{x} && \text{tỉ lệ thức} \\ 3x &= 2(x + 1) && \text{nhân chéo} \\ 3x &= 2x + 2 && \text{khai triển} \\ x &= 2 && \text{trừ } 2x \end{aligned}
$$

Số 2 được phép. Thử lại: $\frac{3}{2 + 1} = 1$ và $\frac{2}{2} = 1$.
:::

::: pitfall pit:fra-not-proportion (Chỉ nhân chéo khi một phân số bằng một phân số)
Phương trình $\frac{x}{2} + 1 = \frac{x}{3}$ không phải là tỉ lệ thức: vế trái là một tổng. Nếu bạn nhân chéo các phần mình nhìn thấy, bạn được $3(x + 1) = 2x$, nên $x = -3$. Thử lại: $\frac{-3}{2} + 1 = -\frac{1}{2}$, nhưng $\frac{-3}{3} = -1$. Đáp số sai. Hãy khử mẫu bằng cách nhân với 6: $3x + 6 = 2x$, nên $x = -6$. Thử lại: $-3 + 1 = -2$ và $\frac{-6}{3} = -2$.
:::

Trước khi nhân chéo, hãy nhìn từng vế. Mỗi vế phải là một phân số. Nếu một vế là một tổng, hãy viết nó thành một phân số trước, hoặc khử mẫu cả phương trình.

::: check chk:fra-prop
1. Giải $\frac{x}{15} = \frac{4}{6}$.
2. Giải $\frac{4}{x - 2} = \frac{6}{x}$. $x$ không thể là những số nào?
3. Bạn có thể nhân chéo trong $\frac{x}{4} = \frac{3}{2} + 1$ không? Hãy giải phương trình đó.
:::
