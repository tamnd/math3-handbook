---
title: "Một cận không cần nhân"
source: content/N15-several-complex-variables/05-l2-estimates/01-dbar-opening.md
source_hash: "98064bb7"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, một nhân giải được phương trình $\bar\partial$. Cho $f$ là một hàm thuộc lớp $C^1$ có giá compact trong đĩa đơn vị $\Delta$. Biến đổi Cauchy @eq:hart-transform của hàm này là một hàm $u$ thỏa mãn $\frac{\partial u}{\partial \bar z} = f$. Với $z \in \Delta$, đĩa $\Delta$ là tập con của đĩa $D(z, 2)$, nên
$$ \lvert u(z) \rvert \le \frac{\sup \lvert f \rvert}{\pi} \int_{D(z, 2)} \frac{d\lambda(\zeta)}{\lvert z - \zeta \rvert} = \frac{\sup \lvert f \rvert}{\pi} \cdot 2\pi \cdot 2 = 4 \sup \lvert f \rvert . $$ {#eq:dbar-disc-sup}
Cận này phụ thuộc vào kích thước của đĩa.

## Toàn mặt phẳng

Trên toàn bộ $\mathbb{C}$, nhân không giúp được gì. Với $f = 1$, tích phân của $\frac{1}{\lvert z - \zeta \rvert}$ trên mặt phẳng bằng vô cùng. Có một nghiệm là $u = \bar z$, nhưng nghiệm này không bị chặn.

Mọi nghiệm khác cũng không bị chặn. Cho $u$ là một nghiệm thuộc lớp $C^1$. Khi đó $h = u - \bar z$ là một hàm nguyên. Nếu $u$ bị chặn thì $\lvert h(z) \rvert \le \lvert z \rvert + C$ với một hằng số $C$ nào đó, và theo ước lượng Cauchy ta có $h(z) = a + b z$. Trên đường tròn $\lvert z \rvert = r$, các số $\bar z + b z = \bar z (1 + b z^2 / r^2)$ có môđun $r \lvert 1 + b z^2 / r^2 \rvert$. Điểm $z^2 / r^2$ chạy khắp đường tròn đơn vị, nên ta có thể chọn điểm này sao cho $\lvert 1 + b z^2 / r^2 \rvert \ge 1$. Vậy $\lvert u \rvert \ge r - \lvert a \rvert$ tại một điểm nào đó của mỗi đường tròn.

Vì vậy ta đo theo một cách khác. Ta cho các điểm ở xa một trọng nhỏ, như trong @fig:dbar-weights, và so sánh các tích phân. Trong tọa độ cực,
$$ \int_{\mathbb{C}} \lvert \bar z \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda = 2\pi \int_0^\infty r^3 e^{-r^2} \, dr = \pi , \qquad \int_{\mathbb{C}} \lvert 1 \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda = 2\pi \int_0^\infty r e^{-r^2} \, dr = \pi . $$ {#eq:dbar-pi-pi}
Nghiệm $\bar z$ và vế phải 1 có cùng chuẩn có trọng.

## Đây có phải là một sự trùng hợp?

Ta đổi trọng thành $e^{-t \lvert z \rvert^2}$ với $t > 0$. Phép thế $z \to z / \sqrt t$ cho ta
$$ \int_{\mathbb{C}} \lvert \bar z \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi}{t^2} , \qquad \int_{\mathbb{C}} e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi}{t} . $$ {#eq:dbar-pi-t}
Bây giờ thương bằng $\frac1t$. Số $t$ là đạo hàm cấp hai $\frac{\partial^2 \varphi}{\partial z \, \partial \bar z}$ của $\varphi = t \lvert z \rvert^2$, tức là phần tử duy nhất của dạng Levi của hàm này. Trọng càng cong thì nghiệm càng nhỏ.

Không có nghiệm nào khác tốt hơn. Cho $h$ là một hàm nguyên. Hàm $z \, h(z)$ bằng 0 tại 0, nên trung bình của hàm này trên mỗi đường tròn tâm 0 bằng 0. Do đó
$$ \int_{\lvert z \rvert < R} \lvert \bar z + h \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda = \int_{\lvert z \rvert < R} \lvert z \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda + \int_{\lvert z \rvert < R} \lvert h \rvert^2 e^{-t \lvert z \rvert^2} \, d\lambda $$ {#eq:dbar-pythagoras}
với mỗi $R$, vì $\lvert \bar z + h \rvert^2 = \lvert z \rvert^2 + \lvert h \rvert^2 + 2 \operatorname{Re}(z h)$. Cho $R \to \infty$, ta thấy rằng $\bar z$ có chuẩn nhỏ nhất trong tất cả các nghiệm, và rằng $\bar z$ trực giao với các hàm nguyên trong không gian có trọng.

Còn lại hai câu hỏi. Có phải mỗi hàm $f$ thỏa mãn $\int \lvert f \rvert^2 e^{-\lvert z \rvert^2} d\lambda < \infty$ đều có một nghiệm $u$ sao cho
$$ \int_{\mathbb{C}} \lvert u \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda \le \int_{\mathbb{C}} \lvert f \rvert^2 e^{-\lvert z \rvert^2} \, d\lambda \ ? $$ {#eq:dbar-question}
Và có một cận như vậy trong trường hợp nhiều biến, trên những miền mà ta không biết nhân nào, hay không?

Câu trả lời cho cả hai câu hỏi là “có”, và chứng minh không viết ra một nghiệm nào. Đó là một nguyên lý của đại số tuyến tính. Đối với một ma trận $T$, phương trình $T u = g$ có một nghiệm thỏa mãn $\lvert u \rvert \le C$ khi và chỉ khi $\lvert \langle g, f \rangle \rvert \le C \, \lvert T^* f \rvert$ với mọi vectơ $f$. Vì vậy ta không đi tìm $u$. Ta chứng minh một bất đẳng thức cho toán tử liên hợp $T^*$. Đối với toán tử $\bar\partial$, toán tử liên hợp lại là một toán tử vi phân, và bất đẳng thức có được nhờ tích phân từng phần.

::: check chk:dbar-opening
1. Tìm một nghiệm của $\frac{\partial u}{\partial \bar z} = 1$ trên $\mathbb{C}$ thỏa mãn $u(1) = 0$, và tính $\int \lvert u \rvert^2 e^{-\lvert z \rvert^2} d\lambda$.
2. Lấy $f = z$ và $u = z \bar z$. Tính hai tích phân của @eq:dbar-question. Bất đẳng thức có đúng không?
3. Cho $T$ là ma trận có các hàng $(1, 0)$ và $(0, 0)$, và $g = (0, 1)$. Với những $f$ nào thì bất đẳng thức cho $T^* f$ không đúng?
:::
