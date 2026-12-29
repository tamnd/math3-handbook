---
title: "Một hàm hai biến"
source: content/D9-boolean-functions/10-majority-is-stablest/03-mjst-matrix.md
source_hash: "b562995d"
translator: agent
reviewed_by: ""
---

Định lý Borell trong @sec:mjst-borell so sánh $\mathbb{E}[J(f(G), g(G'))]$ với $J(\mathbb{E} f, \mathbb{E} g)$ khi $J = \Lambda_\rho$. Nếu $J$ lõm và $G = G'$, thì bất đẳng thức Jensen sẽ cho ngay điều này. Nhưng $J$ không lõm, và $G \ne G'$. Mục này tìm tính chất của $J$ thay thế cho tính lõm.

Một phép tính nhỏ cho thấy tính chất đó phải là gì. Ta cố định $a, b \in (0, 1)$ và các vectơ $u, v \in \mathbb{R}^n$, và cho $f(x) = a + \varepsilon \langle u, x \rangle$ và $g(y) = b + \varepsilon \langle v, y \rangle$. Với một cặp tương quan với hệ số $\rho$, ta có $\mathbb{E}\langle u, G \rangle = 0$, $\mathbb{E}\langle u, G \rangle^2 = \lvert u \rvert^2$ và $\mathbb{E}[\langle u, G \rangle \langle v, G' \rangle] = \rho \langle u, v \rangle$. Vậy công thức Taylor gợi ý rằng
$$ \mathbb{E}[J(f(G), g(G'))] \approx J(a, b) + \frac{\varepsilon^2}{2} \Big( J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, v \rangle + J_{bb} \lvert v \rvert^2 \Big) , $$
với các đạo hàm cấp hai của $J$ tại $(a, b)$. Các hàm $f$ và $g$ này ra khỏi $[0, 1]$ khi $x$ lớn, nên đây chỉ là một gợi ý: biểu thức trong ngoặc phải không lớn hơn $0$ với mọi $u$ và $v$. Với $n = 1$, điều này nói rằng một ma trận $2 \times 2$ là nửa xác định âm. Các phần tử của ma trận này là $J_{aa}$, $\rho J_{ab}$, $\rho J_{ab}$ và $J_{bb}$, không phải các phần tử của ma trận Hesse.

::: lemma lem:mjst-matrix (Ma trận của hàm góc phần tư) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Cho $-1 < \rho < 1$, $J = \Lambda_\rho$, và $(a, b) \in (0, 1)^2$ với $s = \Phi^{-1}(a)$ và $t = \Phi^{-1}(b)$.

1. $J$ có các đạo hàm cấp hai liên tục trên $(0, 1)^2$, và
$$ J_{aa} = -\frac{\rho \, \varphi_\rho(s, t)}{\varphi(s)^2} , \qquad J_{ab} = \frac{\varphi_\rho(s, t)}{\varphi(s) \varphi(t)} , \qquad J_{bb} = -\frac{\rho \, \varphi_\rho(s, t)}{\varphi(t)^2} . $$
2. Với mọi $u, v \in \mathbb{R}^n$,
$$ J_{aa} \lvert u \rvert^2 + 2 \rho J_{ab} \langle u, v \rangle + J_{bb} \lvert v \rvert^2 = -\rho \, \varphi_\rho(s, t) \, \Big\lvert \frac{u}{\varphi(s)} - \frac{v}{\varphi(t)} \Big\rvert^2 . $$ {#eq:mjst-matrix}
Vậy với $0 \le \rho < 1$, vế trái không lớn hơn $0$, và ma trận có các hàng $(J_{aa}, \rho J_{ab})$ và $(\rho J_{ab}, J_{bb})$ là nửa xác định âm. Với $-1 < \rho < 0$, ma trận này là nửa xác định dương.
:::

::: proof
*Phần 1.* Hàm $\Phi$ có đạo hàm $\varphi > 0$, nên hàm ngược của nó khả vi với $ds/da = 1/\varphi(s)$, và điều tương tự đúng với $t$. Đặt $\sigma = \sqrt{1 - \rho^2}$ và $q = (t - \rho s)/\sigma$. Theo @eq:mjst-derivatives, $J_a = \Phi(q)$. Quy tắc dây chuyền cho
$$ J_{aa} = \varphi(q) \cdot \frac{-\rho}{\sigma} \cdot \frac{1}{\varphi(s)} , \qquad J_{ab} = \varphi(q) \cdot \frac{1}{\sigma} \cdot \frac{1}{\varphi(t)} . $$
Theo phần 1 của @prop:jd-bivariate-normal, $\varphi_\rho(s, t) = \varphi(s) \varphi(q)/\sigma$. Vậy $\varphi(q)/\sigma = \varphi_\rho(s, t)/\varphi(s)$, và điều này cho $J_{aa}$ và $J_{ab}$. Tính đối xứng $J(a, b) = J(b, a)$ cho $J_{bb}$. Cả ba đạo hàm đều liên tục, vì $s$, $t$ và $\varphi_\rho$ liên tục.

*Phần 2.* Ta viết $p = \varphi_\rho(s, t)$, $\alpha = 1/\varphi(s)$ và $\beta = 1/\varphi(t)$. Theo phần 1, vế trái của @eq:mjst-matrix là
$$ -\rho p \alpha^2 \lvert u \rvert^2 + 2 \rho p \alpha \beta \langle u, v \rangle - \rho p \beta^2 \lvert v \rvert^2 = -\rho p \, \lvert \alpha u - \beta v \rvert^2 . $$
Ở đây $p > 0$. Vậy dấu của vế trái là dấu của $-\rho$, hoặc vế trái bằng $0$. Với $n = 1$, vế trái là dạng toàn phương của ma trận tại vectơ $(u, v)$, và điều này cho hai khẳng định về ma trận.
:::

Theo phần 1, ma trận Hesse của $J$ có định thức $J_{aa} J_{bb} - J_{ab}^2 = (\rho^2 - 1) \varphi_\rho(s, t)^2/(\varphi(s)^2 \varphi(t)^2) < 0$. Vậy $J$ không lõm trên bất kỳ tập con mở khác rỗng nào của $(0, 1)^2$ (@exr:mjst-not-concave). Sách của O'Donnell gọi một hàm có tính chất của phần 2 là *$\rho$-lõm* và có bổ đề này dưới dạng bài tập [@odonnell2014, Exercise 11.28]. Với $\rho = 1$, ma trận này là ma trận Hesse, và tính chất này là tính lõm.

Với $\rho = \frac{1}{2}$, tại tâm $a = b = \frac{1}{2}$, phần 1 cho $J_{aa} = J_{bb} = -1/\sqrt{3}$ và $J_{ab} = 2/\sqrt{3}$, nên $J$ cong lên dọc theo đường chéo. Thật vậy, trên đường chéo, hàm $a \mapsto \Lambda_\rho(a, a)$ có đạo hàm cấp hai $J_{aa} + 2J_{ab} + J_{bb} = 2(1 - \rho) \varphi_\rho(s, s)/\varphi(s)^2 > 0$ với mọi $a$, nên hàm này lồi. @fig:mjst-surface vẽ $J$ với $\rho = \frac{1}{2}$ qua các đường mức của nó, và hai thiết diện của đồ thị của nó.

::: figure fig:mjst-surface {fig=d9-mjst-surface width=0.9 panels=2}
Hàm $J = \Lambda_{1/2}$ trên hình vuông đơn vị. (a) Các đường mức $J = 0.1, 0.2, \dots, 0.9$, với đường chéo $a = b$ vẽ nét đứt. (b) Hai thiết diện: $a \mapsto J(a, \frac{1}{2})$, nét liền, là hàm lõm, và $a \mapsto J(a, a)$, nét đứt, là hàm lồi. Cả hai đều đi qua $J(\frac{1}{2}, \frac{1}{2}) = \frac{1}{3}$.
:::

::: check chk:mjst-matrix

Cho $-1 < \rho < 0$. Hãy dùng @eq:mjst-matrix để tìm dấu của $J_{aa}$. Thiết diện nào trong hai thiết diện của @fig:mjst-surface đổi tính lồi lõm?
:::
