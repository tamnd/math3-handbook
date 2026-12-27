---
title: Ánh xạ bảo giác
source: content/N5-complex-analysis/09-conformal/01-conf-conformal.md
source_hash: "d3f44aa9"
translator: agent
reviewed_by: ""
---

Cho $\gamma_1$ và $\gamma_2$ là hai đường cong đi qua một điểm $a$, với $\gamma_1(0) = \gamma_2(0) = a$ và các vận tốc khác không $v_1 = \gamma_1'(0)$ và $v_2 = \gamma_2'(0)$. Góc từ $\gamma_1$ đến $\gamma_2$ tại $a$ là góc từ $v_1$ đến $v_2$, tức là một acgumen của $\frac{v_2}{v_1}$. Nó là một số theo môđun $2\pi$, và nó có dấu: góc từ $\gamma_2$ đến $\gamma_1$ là số đối của nó.

## Các ánh xạ bảo toàn góc

Cho $U \subseteq \mathbb{C}$ mở và cho $f \colon U \to \mathbb{C}$ khả vi tại $a$ như một ánh xạ của $\mathbb{R}^2$. Đạo hàm của nó là một ánh xạ tuyến tính thực $Df(a)$, với [[jacobian-matrix|ma trận Jacobi]] là ma trận của nó. Theo quy tắc dây chuyền, đường cong $f \circ \gamma_j$ có vận tốc $Df(a) v_j$ tại $f(a)$. Vậy các góc tại $a$ được bảo toàn khi ánh xạ tuyến tính $Df(a)$ bảo toàn góc giữa các vectơ.

::: definition def:conf-conformal (Ánh xạ bảo giác)
Cho $U \subseteq \mathbb{C}$ mở. Một hàm $f \colon U \to \mathbb{C}$ là *bảo giác tại* $a \in U$ nếu $f$ khả vi tại $a$ như một ánh xạ của $\mathbb{R}^2$ và ánh xạ tuyến tính $Df(a)$ khả nghịch. Ngoài ra, với mọi $v_1, v_2 \in \mathbb{C}$ khác không, góc từ $Df(a) v_1$ đến $Df(a) v_2$ bằng góc từ $v_1$ đến $v_2$. Một **ánh xạ bảo giác** trên $U$ là một hàm bảo giác tại mọi điểm của $U$.
:::

::: lean def:conf-conformal
:::

Góc trong định nghĩa có dấu. Một ánh xạ giữ nguyên độ lớn của mỗi góc và đổi dấu của nó, như $z \mapsto \bar z$, không bảo giác theo nghĩa này. Một số sách gọi những ánh xạ như vậy là phản bảo giác.

::: theorem thm:conf-holomorphic-conformal (Ánh xạ chỉnh hình là bảo giác) {lean="none: phát biểu dùng các ánh xạ bảo giác bảo toàn góc có hướng, mà thư viện này chưa định nghĩa"}
Cho $U$ mở, cho $f \colon U \to \mathbb{C}$ khả vi tại $a \in U$ như một ánh xạ của $\mathbb{R}^2$, và cho $Df(a)$ khả nghịch. Khi đó $f$ bảo giác tại $a$ đúng khi $f$ khả vi phức tại $a$. Trong trường hợp đó $f'(a) \ne 0$, và $Df(a)$ là phép nhân với $f'(a)$, một phép quay một góc $\arg f'(a)$ theo sau bởi một phép co giãn với hệ số $|f'(a)|$.
:::

::: proof
Viết $L = Df(a)$. Nếu $f$ khả vi phức tại $a$, thì $L v = f'(a) v$ với mọi $v$ (@thm:hol-cauchy-riemann), và $f'(a) \ne 0$ vì $L$ khả nghịch. Khi đó $\frac{L v_2}{L v_1} = \frac{v_2}{v_1}$, nên các góc được bảo toàn.

Ngược lại, cho $L$ bảo toàn góc, và đặt $w = L(1) \ne 0$. Góc từ $1$ đến $i$ là $\frac{\pi}{2}$, nên $\frac{L(i)}{w}$ có acgumen $\frac{\pi}{2}$, và $L(i) = t i w$ với một $t > 0$ nào đó. Góc từ $1$ đến $1 + i$ là $\frac{\pi}{4}$. Vì $L(1 + i) = w (1 + ti)$, số $1 + ti$ có acgumen $\frac{\pi}{4}$, nên $t = 1$. Khi đó $L(x + iy) = x w + y i w = w (x + iy)$ với $x$ và $y$ thực. Vậy $L$ là phép nhân với $w$, và $f$ khả vi phức tại $a$ với $f'(a) = w$ (@def:hol-complex-differentiable).
:::

Vậy một [[holomorphic-function|hàm chỉnh hình]] là bảo giác tại mỗi điểm nơi đạo hàm của nó khác $0$. @fig:conf-angles cho thấy ánh xạ $z \mapsto z^2$ gần $a = 1 + 0.5i$. Hai đường thẳng qua $a$ đi tới hai parabol qua $a^2$, và các parabol gặp nhau theo cùng góc như các đường thẳng.

::: figure fig:conf-angles {fig=n5-conf-angles width=0.66 panels=2}
(a) Đường thẳng nằm ngang qua $a = 1 + 0.5i$ và đường thẳng qua $a$ theo góc $\frac{\pi}{3}$. (b) Ảnh của chúng qua $z \mapsto z^2$, là các parabol qua $a^2 = 0.75 + i$. Các tiếp tuyến của chúng tại $a^2$ có hướng $\arg f'(a) = 0.464$ và $0.464 + \frac{\pi}{3}$, nên chúng gặp nhau theo góc $\frac{\pi}{3}$.
:::

Tại một không điểm của $f'$ các góc không được bảo toàn. Nếu $f(z) - f(a)$ có một không điểm cấp $m \ge 2$ tại $a$, thì $f(z) - f(a) = (z - a)^m g(z)$ với $g(a) \ne 0$ (@prop:cif-factor). Một đường cong rời $a$ theo hướng $v$ đi tới một đường cong rời $f(a)$ theo hướng $g(a) v^m$, và mọi góc tại $a$ được nhân với $m$. Với $z \mapsto z^2$ tại $0$, góc giữa hai trục, $\frac{\pi}{2}$, trở thành góc $\pi$ giữa trục thực dương và trục thực âm.

## Tương đương bảo giác

Một ánh xạ bảo giác không nhất thiết đơn ánh: hàm mũ bảo giác trên $\mathbb{C}$, và nó có chu kỳ $2\pi i$. Để so sánh hai miền ta đòi hỏi một ánh xạ đồng thời là một song ánh.

::: definition def:conf-equivalent (Tương đương bảo giác)
Hai miền $U$ và $V$ là **tương đương bảo giác** nếu có một ánh xạ chỉnh hình song ánh $f \colon U \to V$ với $f'(z) \ne 0$ với mọi $z \in U$. Một ánh xạ như vậy là một ánh xạ bảo giác từ $U$ lên $V$. Một ánh xạ bảo giác từ $U$ lên chính nó là một *tự đẳng cấu* của $U$.
:::

::: lean def:conf-equivalent
:::

Chương 7 chứng minh rằng một hàm chỉnh hình đơn ánh có đạo hàm không có không điểm, nên điều kiện $f' \ne 0$ suy ra từ các điều kiện khác. Ở đây ta giữ nó trong định nghĩa.

::: proposition prop:conf-inverse (Hàm ngược là chỉnh hình)
Cho $f \colon U \to V$ là một ánh xạ bảo giác từ $U$ lên $V$. Khi đó $f^{-1} \colon V \to U$ chỉnh hình, và $(f^{-1})'(f(z)) = \frac{1}{f'(z)}$. Vậy tương đương bảo giác có tính đối xứng, và có tính bắc cầu, vì hợp của các ánh xạ bảo giác là bảo giác.
:::

::: proof
Đặt $b = f(a)$. Đạo hàm $f'$ liên tục (@cor:cif-smooth), nên $f$ thuộc lớp $C^1$ như một ánh xạ của $\mathbb{R}^2$, và $Df(a)$ là phép nhân với $f'(a) \ne 0$, một ánh xạ khả nghịch. Theo định lý hàm ngược (@thm:inverse-function), $f$ có một hàm ngược lớp $C^1$ gần $b$, và hàm ngược này là $f^{-1}$, vì $f$ đơn ánh. Đạo hàm của nó tại $b$ là nghịch đảo của $Df(a)$, tức là phép nhân với $\frac{1}{f'(a)}$. Một ánh xạ tuyến tính thực là phép nhân với một số phức thì thỏa mãn các phương trình Cauchy-Riemann, nên $f^{-1}$ khả vi phức tại $b$ với đạo hàm $\frac{1}{f'(a)}$.
:::

::: lean prop:conf-inverse
:::

::: example ex:conf-plane-disc (Mặt phẳng và đĩa)
Mặt phẳng $\mathbb{C}$ và đĩa đơn vị $\mathbb{D}$ không tương đương bảo giác. Một ánh xạ chỉnh hình $f \colon \mathbb{C} \to \mathbb{D}$ là một hàm nguyên bị chặn, nên nó là hằng theo định lý Liouville (@thm:cif-liouville), và nó không phải là một song ánh. Tuy vậy $z \mapsto \frac{z}{1 - |z|}$ là một phép đồng phôi từ $\mathbb{D}$ lên $\mathbb{C}$.
:::

Chương này tìm các ánh xạ tường minh từ các nửa mặt phẳng, các dải, các hình quạt, các nửa đĩa và các đa giác lên đĩa. Chương 10 chứng minh định lý ánh xạ Riemann: mọi miền đơn liên khác $\mathbb{C}$ đều tương đương bảo giác với $\mathbb{D}$.

::: check chk:conf-conformal
1. $f(z) = z^3 - 3z$ bảo giác ở đâu? Tại một điểm nơi nó không bảo giác, nó nhân các góc với hệ số nào?
2. $f(z) = z |z|^2$ có bảo giác tại $1$ không? Dùng đạo hàm của nó như một ánh xạ của $\mathbb{R}^2$.
3. Chứng tỏ rằng dải $\{ z : 0 < \operatorname{Im} z < \pi \}$ và nửa mặt phẳng trên tương đương bảo giác, bằng @prop:cps-exp-strip.
:::
