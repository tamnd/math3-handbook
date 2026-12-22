---
title: "Bài tập"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/exercises.md
source_hash: "1722a84e"
translator: agent
reviewed_by: ""
---

::: exercise exr:nrmd-one-plus {level=1}
Cho $\theta = \sqrt[3]{2}$ và $K = \mathbb{Q}(\theta)$. Tìm chuẩn và vết của $1 + \theta$, một lần bằng @eq:nrmd-cubic-form và một lần từ đa thức tối tiểu của $1 + \theta$.
:::

::: exercise exr:nrmd-not-defined {level=1}
Cho $K = \mathbb{Q}(\sqrt3)$.

1. Vì sao $\operatorname{disc}(1, 2\sqrt3, 5)$ không được định nghĩa?
2. Chứng tỏ rằng $\operatorname{disc}(1, 5\sqrt3) = 300$. Chỉ số của $5\sqrt3$ là gì?
:::

::: exercise exr:nrmd-cubic-formula {level=1}
Viết @eq:nrmd-trinomial với $n = 3$, và so sánh kết quả với A5, @prop:cgal-cubic-formula. Với những số nguyên $b$ nào thì biệt thức của $x^3 - 3x + b$ dương?
:::

::: exercise exr:nrmd-unit-test {level=1}
$2 + \sqrt3$ có phải là một phần tử khả nghịch của vành các số nguyên của $\mathbb{Q}(\sqrt3)$ không? Tìm nghịch đảo của nó. Trả lời cùng câu hỏi đó cho $1 + \sqrt3$.
:::

::: exercise exr:nrmd-units {level=2}
Chứng minh @prop:nrmd-units.

1. Cho $\alpha \in \mathcal{O}_K$ với $\alpha \neq 0$. Chứng tỏ rằng $\operatorname{N}(\alpha)/\alpha$ là một tích các số nguyên đại số và là một phần tử của $K$.
2. Chứng tỏ rằng một phần tử khả nghịch có chuẩn $1$ hoặc $-1$.
3. Chứng tỏ điều ngược lại bằng phần 1.
:::

::: exercise exr:nrmd-biquadratic {level=2}
Cho $\alpha = a + b\sqrt2 + c\sqrt3 + d\sqrt6$, với $a, b, c, d \in \mathbb{Q}$, là một số nguyên của $\mathbb{Q}(\sqrt2, \sqrt3)$.

1. Lấy vết xuống mỗi trường con trong ba trường con bậc hai, và chứng tỏ rằng $2a$, $2b$, $2c$ và $2d$ là số nguyên.
2. Lấy chuẩn xuống $\mathbb{Q}(\sqrt2)$. Chứng tỏ rằng $a$ và $c$ là số nguyên, và $2b \equiv 2d \pmod 2$.
3. Suy ra rằng $1, \sqrt2, \sqrt3, \frac{\sqrt2 + \sqrt6}{2}$ là một cơ sở nguyên.
:::

::: exercise exr:nrmd-minus-283 {level=2}
Cho $a$ là một nghiệm của $x^4 - x - 1$. Chứng tỏ rằng đa thức này bất khả quy, rằng $K = \mathbb{Q}(a)$ có biệt thức $-283$, và rằng $\mathcal{O}_K = \mathbb{Z}[a]$. Đa thức này có bao nhiêu nghiệm thực?
:::

::: exercise exr:nrmd-sign {level=2}
Chứng minh @prop:nrmd-sign. Cho $S = (\sigma_i(w_j))$. So sánh ma trận $\overline{S}$ gồm các liên hợp phức với $S$, và tìm một hệ thức giữa $\overline{\det S}$ và $\det S$.
:::

::: exercise exr:nrmd-one-minus-zeta {level=2}
Cho $\zeta = \zeta_5$ và $K = \mathbb{Q}(\zeta)$.

1. Chứng tỏ rằng $\operatorname{N}(1 - \zeta) = 5$.
2. Chứng tỏ rằng $(1 - \zeta^2)/(1 - \zeta)$ là một phần tử khả nghịch của $\mathcal{O}_K$, và tìm nghịch đảo của nó dưới dạng một đa thức theo $\zeta$.
3. Suy ra rằng $5$ bằng $(1 - \zeta)^4$ nhân với một phần tử khả nghịch.
:::

::: exercise exr:nrmd-cube-root-12 {level=2}
Cho $\theta = \sqrt[3]{12}$. Tìm một cơ sở nguyên và biệt thức của $\mathbb{Q}(\theta)$ mà không dùng @prop:nrmd-pure-cubic. Dùng số $\theta^2/2$ và @lem:nrmd-eisenstein cho hai đa thức.
:::

::: exercise exr:nrmd-trinomial {level=3}
Chứng minh @prop:nrmd-trinomial. Cho $f(x) = x^n + ax + b$ có các nghiệm $a_1, \dots, a_n$.

1. Với $b \ne 0$ chứng tỏ rằng $a_if'(a_i) = -(n - 1)a\,a_i - nb$.
2. Tính tích theo $i$, trước hết với $a \neq 0$ rồi với $a = 0$.
3. Làm trực tiếp trường hợp $b = 0$.
:::

::: exercise exr:nrmd-pure-cubic {level=3}
Chứng minh @prop:nrmd-pure-cubic. Cho $\theta' = \theta^2/k$ và $\Lambda = \mathbb{Z} + \mathbb{Z}\theta + \mathbb{Z}\theta'$.

1. Chứng tỏ rằng $\operatorname{disc}(1, \theta, \theta') = -27h^2k^2$.
2. Chứng tỏ rằng $\mathbb{Z}[\theta]$ và $\mathbb{Z}[\theta']$ nằm trong $\Lambda$, và không số nguyên tố $p \mid hk$ nào chia hết $[\mathcal{O}_K : \Lambda]$.
3. Cho $3 \nmid m$. Chứng tỏ rằng đa thức $(x + m)^3 - m$ là Eisenstein tại $3$ khi và chỉ khi $m \not\equiv \pm 1 \pmod 9$.
4. Cho $m \equiv \varepsilon = \pm 1 \pmod 9$. Đặt $\eta = \varepsilon\theta$ và $\nu = (\eta - 1)^2/3$, và viết $\eta^3 = 1 + 9t$. Chứng tỏ rằng $\nu$ là một nghiệm của $x^3 - x^2 + (1 + 6t)x - 3t^2$. Sau đó tìm phần tử cơ sở thứ ba trong $k(\nu + \eta)$, và hoàn tất chứng minh.
:::

::: exercise exr:nrmd-no-sum {level=3}
Cho $M = \mathbb{Q}(i, \sqrt5)$ và $\omega = \frac{1 + \sqrt5}{2}$. Theo @ex:nrmd-i-sqrt5 các số $1, i, \omega, i\omega$ là một cơ sở nguyên của $M$.

1. Cho $\alpha = a + b$ là một số nguyên của $M$ với $a \in \mathbb{Q}(i)$ và $b \in \mathbb{Q}(\sqrt5)$. Chứng tỏ rằng $\alpha = x + yi + z\omega$ với $x, y, z \in \mathbb{Z}$.
2. Chứng tỏ rằng $\operatorname{disc}(1, \alpha, \alpha^2, \alpha^3) = 400\,\bigl(y^2z^2(4y^2 + 5z^2)\bigr)^2$. Suy ra rằng $\mathcal{O}_M \neq \mathbb{Z}[\alpha]$.
3. Chứng tỏ rằng $\mathcal{O}_M = \mathbb{Z}[i\omega]$. Vậy $M$ có một cơ sở gồm các lũy thừa, nhưng phần tử sinh của nó không có dạng $a + b$.
:::

::: exercise exr:nrmd-81 {level=3}
Cho $a$ là một nghiệm của $f(x) = x^3 - 3x + 1$ và $K = \mathbb{Q}(a)$.

1. Chứng tỏ rằng $d_K = 81$ và $\mathcal{O}_K = \mathbb{Z}[a]$.
2. Chứng tỏ rằng $a^2 - 2$ cũng là một nghiệm của $f(x)$. Tìm nghiệm thứ ba, và suy ra rằng $K$ là một mở rộng Galois của $\mathbb{Q}$.
3. Chứng tỏ với mọi trường số bậc ba $K$: nếu $K$ là Galois trên $\mathbb{Q}$, thì $d_K$ là một số chính phương.
:::

::: exercise exr:nrmd-zeta-9 {level=3}
Cho $\zeta = \zeta_9$, với đa thức tối tiểu $\Phi_9(x) = x^6 + x^3 + 1$. Chứng tỏ rằng $\operatorname{disc}\mathbb{Z}[\zeta] = -3^9 = -19683$, và rằng $\mathbb{Z}[\zeta]$ là vành các số nguyên của $\mathbb{Q}(\zeta)$.
:::

::: exercise exr:nrmd-many-monogenic {level=4 source=kedlaya2012}
Cho $n \ge 2$. Chứng tỏ rằng có vô hạn trường số $K$ bậc $n$ với $\mathcal{O}_K = \mathbb{Z}[a]$ với một $a$ nào đó.

Kedlaya chứng minh nhiều hơn: với mọi $n$ có vô hạn đa thức monic bất khả quy bậc $n$ có biệt thức không có nhân tử bình phương, và cũng có vô hạn đa thức như vậy với đúng $r$ nghiệm thực, với mọi $r \le n$ mà $n - r$ chẵn. Với phát biểu ở đây có một con đường sơ cấp. Lấy $x^n - m$ với một số $m > 1$ không có nhân tử bình phương sao cho $m \equiv 1 + q \pmod{q^2}$ với mọi số nguyên tố $q \mid n$.

1. Chứng tỏ rằng có vô hạn số $m$ như vậy.
2. Chứng tỏ rằng không ước nguyên tố nào của $m$ chia hết chỉ số của $\theta = \sqrt[n]{m}$.
3. Chứng tỏ rằng không số nguyên tố $q \mid n$ nào chia hết chỉ số. Với $n = q^e$ dùng một phép tịnh tiến theo $m$. Trong trường hợp tổng quát cho $n = q^el$ với $q \nmid l$, và dùng vết xuống $\mathbb{Q}(\theta^l)$.
:::

::: exercise exr:nrmd-all-cubics {level=2 compute=true}
Lấy mọi đa thức bất khả quy $x^3 + ax + b$ với $a, b \in \mathbb{Z}$, $\lvert a\rvert \le 5$ và $\lvert b\rvert \le 5$.

1. Tính một cơ sở nguyên và biệt thức của mỗi trường bằng @alg:nrmd-basis.
2. Bao nhiêu đa thức có chỉ số $1$, và các chỉ số khác là gì?
3. Có bao nhiêu biệt thức khác nhau xuất hiện? Kiểm tra @prop:nrmd-sign và @thm:nrmd-stickelberger cho mỗi biệt thức đó.
:::

::: exercise exr:nrmd-lean {level=2 lean=true}
Cho $T$ là ma trận của phép nhân với $\sqrt[3]{2}$ trong cơ sở $1, \sqrt[3]{2}, \sqrt[3]{4}$. Ma trận gồm vết của các tích của ba phần tử cơ sở có các phần tử $\operatorname{tr}(T^{i+j})$ với $0 \le i, j \le 2$. Chứng minh trong Lean rằng định thức của nó là $-108$.

```lean
import Mathlib

example :
    (Matrix.of fun i j : Fin 3 =>
      Matrix.trace ((!![0, 0, 2; 1, 0, 0; 0, 1, 0] :
        Matrix (Fin 3) (Fin 3) ℤ) ^ (i.val + j.val))).det = -108 := by
  sorry
```
:::
