---
title: "Bài tập"
source: content/G17-geometric-group-theory/08-property-t/exercises.md
source_hash: "5daa0a60"
translator: agent
reviewed_by: ""
---

::: exercise exr:kazh-integers {level=1}
Với $\theta \in \mathbb{R}$, cho $k \in \mathbb{Z}$ tác động lên $\mathbb{C}$ bằng phép nhân với $e^{ik\theta}$. Cho $S \subseteq \mathbb{Z}$ hữu hạn và $\varepsilon > 0$. Tìm một $\theta$ sao cho $v = 1$ là $(S, \varepsilon)$-bất biến và không có vectơ $\neq 0$ nào bất động.
:::

::: exercise exr:kazh-free {level=1}
Chứng tỏ rằng $F_2$ không có tính chất (T), trước hết bằng một thương và sau đó bằng một tác động lên một cây.
:::

::: exercise exr:kazh-complete {level=1}
Tính khe phổ của đồ thị đầy đủ có $n \geq 2$ đỉnh. Vì sao các đồ thị đầy đủ không tạo thành một họ đồ thị giãn nở?
:::

::: exercise exr:kazh-constant-one {level=1}
Tính số $\varepsilon$ của @eq:kazh-zuk-constant với $\lambda_1 = 1$. Chứng tỏ rằng đồ thị hai phía đầy đủ có $m \geq 2$ đỉnh ở mỗi phía có $\lambda_1 = 1$.
:::

::: exercise exr:kazh-generators {level=2}
Cho $(S, \varepsilon)$ là một cặp Kazhdan của $G$, và cho $S'$ là một tập hữu hạn sinh ra $G$. Tìm một $\varepsilon' > 0$ sao cho $(S', \varepsilon')$ là một cặp Kazhdan.
:::

::: exercise exr:kazh-plane {level=2}
Một mặt phẳng xạ ảnh cấp $q \geq 2$ có $q^2 + q + 1$ điểm và cũng chừng ấy đường thẳng. Mỗi đường thẳng có $q + 1$ điểm, mỗi điểm nằm trên $q + 1$ đường thẳng, và hai điểm bất kỳ nằm trên đúng một đường thẳng. Nối mỗi điểm với các đường thẳng đi qua nó. Tìm các trị riêng của $A$ đối với đồ thị này và chứng tỏ rằng $\lambda_1 > \frac12$.
:::

::: exercise exr:kazh-index {level=2}
Cho $H$ là một nhóm con có chỉ số hữu hạn trong một nhóm $G$ có tính chất (T). Chứng tỏ rằng $H$ có tính chất (T). Gợi ý: cho $H$ tác động lên $\mathcal{H}$ bởi $\alpha$, và xét các ánh xạ $f \colon G \to \mathcal{H}$ với $f(gh) = \alpha(h)^{-1}f(g)$ với $h \in H$.
:::

::: exercise exr:kazh-one-end {level=2}
Chứng tỏ rằng một nhóm vô hạn có tính chất (T) có đúng một đầu.
:::

::: exercise exr:kazh-extension {level=3}
Cho $N$ là một nhóm con chuẩn tắc của $G$. Chứng tỏ rằng $G$ có tính chất (T) nếu $N$ và $G/N$ có tính chất đó.
:::

::: exercise exr:kazh-embedding {level=3}
Cho $\Gamma$ là một đồ thị hữu hạn liên thông có $n$ đỉnh, $d \geq 2$ cạnh tại mỗi đỉnh và khe phổ $\lambda_1$. Cho $\varphi$ đưa các đỉnh của nó vào một không gian Hilbert với $a\,d(x, y) \leq \|\varphi(x) - \varphi(y)\| \leq b\,d(x, y)$ với mọi $x, y$, trong đó $a > 0$. Chứng tỏ rằng $\frac ba \geq r\sqrt{\lambda_1/2}$ với mỗi số nguyên $r \geq 1$ có $d^{r+1} \leq \frac n2$. Điều này nói gì về một họ đồ thị giãn nở?
:::

::: exercise exr:kazh-free-pair {level=3}
Cho $F \subseteq SL(2, \mathbb{Z})$ là nhóm mà $u^2$ và $l^2$ sinh ra. Nó là tự do theo @ex:hypg-sanov. Chứng tỏ rằng $(\{ e_1, e_2, u^2, l^2 \}, \frac15)$ là một cặp Kazhdan của $(\mathbb{Z}^2 \rtimes F, \mathbb{Z}^2)$.
:::

::: exercise exr:kazh-explicit {level=4 source=shalom1999}
Chứng tỏ rằng có thể thay $\frac15$ trong @thm:kazh-relative bằng $\sin 15^\circ = \frac{\sqrt6 - \sqrt2}{4} = 0.2588$. Gợi ý: thay các độ đo bằng các phép chiếu ứng với các tập, và dùng việc các phần của một vectơ trong các tập rời nhau trực giao với nhau.
:::

::: exercise exr:kazh-frobenius {level=2 compute=true}
Cho $G$ là nhóm có $21$ phần tử sinh bởi $a$ và $t$ với $a^7 = t^3 = 1$ và $tat^{-1} = a^2$, và cho $S = \{ a, a^{-1}, t, t^{-1} \}$. Tìm $\varepsilon$ lớn nhất sao cho $\Delta^2 - \varepsilon\Delta$ là một tổng các bình phương trong $\mathbb{R}[G]$. Sau đó dùng @alg:kazh-squares với $\varepsilon = 1.835$ và các mẫu số $10^2$, $10^3$ và $10^6$. Những số $\varepsilon'$ nào được chứng minh?
:::

::: exercise exr:kazh-lean-gap {level=2 lean=true}
Giả thiết của @cor:kazh-triangular đối với nhóm có bảy phần tử sinh là $\frac12 < 1 - \frac{\sqrt2}{3}$. Chứng minh điều này trong Lean.
:::

## Cùng trao đổi

1. Hãy giải thích mà không dùng công thức vì sao một nhóm có mọi phần tử đều chỉ dịch chuyển một vectơ rất ít thì phải giữ cố định một vectơ nào đó.
2. Một người bạn tính khe phổ của $SL(3, \mathbb{Z}/p)$ cho mười số nguyên tố $p$ và nói rằng điều này chứng minh tính chất (T) cho $SL(3, \mathbb{Z})$. Bạn trả lời thế nào?
