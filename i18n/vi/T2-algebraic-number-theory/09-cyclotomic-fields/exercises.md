---
title: "Bài tập"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/exercises.md
source_hash: "1644710f"
translator: agent
reviewed_by: ""
---

::: exercise exr:cyfd-norm-seven {level=1}
Chứng tỏ rằng chuẩn của $1 - \zeta_7$ là $7$, và $7$ là một đơn vị nhân $(1 - \zeta_7)^6$.
:::

::: exercise exr:cyfd-disc-fifteen {level=1}
Chứng tỏ rằng biệt thức của $\mathbb{Q}(\zeta_{15})$ là $1265625$, một lần với @eq:cyfd-discriminant và một lần với @eq:nrmd-composite. Những số nguyên tố nào phân nhánh?
:::

::: exercise exr:cyfd-split-five {level=1}
$2$ và $11$ phân rã như thế nào trong $\mathbb{Q}(\zeta_5)$? Cho chuẩn của các nguyên tố trên chúng, và một phần tử sinh cho mỗi nguyên tố trên $11$.
:::

::: exercise exr:cyfd-forty-nine {level=1}
Chứng tỏ rằng $1 + 2^7 \equiv 3^7 \pmod{49}$. Điều này nói gì về một chứng minh trường hợp thứ nhất với $p = 7$ bằng một đồng dư modulo $49$?
:::

::: exercise exr:cyfd-one-plus-zeta {level=2}
Cho $n > 1$ lẻ. Chứng tỏ rằng $1 + \zeta_n$ là một đơn vị của $\mathbb{Z}[\zeta_n]$. Viết nó thành một lũy thừa của $\zeta_n$ nhân một số thực. Với những $n$ chẵn nào thì $1 + \zeta_n$ không phải một đơn vị?
:::

::: exercise exr:cyfd-one-minus-zeta {level=2}
Cho $n > 1$ là một số nguyên không phải lũy thừa của một số nguyên tố. Chứng tỏ rằng $1 - \zeta_n$ là một đơn vị.
:::

::: exercise exr:cyfd-discriminant {level=2}
Chứng minh @prop:cyfd-discriminant.

1. Cho $q = p^k > 2$ và $m = \varphi(q)$. Dùng phương trình $q\zeta_q^{q-1} = \Phi_q'(\zeta_q)(\zeta_q^{q/p} - 1)$ để chứng tỏ rằng giá trị tuyệt đối của biệt thức là $q^m/p^{q/p}$.
2. Chứng minh công thức cho mọi $n \geq 3$ bằng quy nạp theo số các ước nguyên tố.
:::

::: exercise exr:cyfd-small-units {level=2}
Với $x \in \mathbb{Z}[\zeta_5]$, cho $T(x) = \sum_{a=1}^{4}\lvert\sigma_a(x)\rvert^2$. Số này đo độ lớn của $x$ trong cả bốn phép nhúng cùng nhau.

1. Chứng tỏ rằng $T(x) \geq 4$ với $x \neq 0$.
2. Tìm mọi đơn vị $u$ với $T(u) < 14$. Có bao nhiêu đơn vị như vậy?
:::

::: exercise exr:cyfd-eleven {level=2}
Cho $x, y, z$ là các số nguyên.

1. Chứng tỏ rằng $x^5 + y^5 = z^5$ kéo theo $11 \mid xyz$.
2. Chứng tỏ rằng $x^7 + y^7 = z^7$ kéo theo $29 \mid xyz$.
:::

::: exercise exr:cyfd-b32 {level=2}
Tử số của $B_{32}$ là $-7709321041217$, và
$$ B_{14} = \tfrac76, \quad B_{16} = -\tfrac{3617}{510}, \quad B_{18} = \tfrac{43867}{798}, \quad B_{20} = -\tfrac{174611}{330} . $$

1. Chứng tỏ rằng $37$ không chính quy.
2. Chứng tỏ rằng $17$, $19$ và $23$ là chính quy.
3. Vì sao $B_{36}$ không có trong danh sách với $p = 37$?
:::

::: exercise exr:cyfd-euclidean-five {level=3}
Chứng minh @prop:cyfd-euclidean với $p = 5$. Cho $x = \sum_{i=0}^{4}x_i\zeta_5^i$ với các $x_i$ hữu tỉ, và cho $T(x) = \sum_{a=1}^{4}\lvert\sigma_a(x)\rvert^2$.

1. Chứng tỏ rằng $T(x) = \sum_{i < j}(x_i - x_j)^2$.
2. Chứng tỏ rằng ta có thể thay đổi các $x_i$ một lượng nguyên để tất cả chúng nằm trong một khoảng có độ dài $\frac45$.
3. Chứng tỏ rằng khi đó $T(x) \leq \frac{96}{25}$ và $\lvert\operatorname{N}(x)\rvert < 1$, và hoàn thành chứng minh.
:::

::: exercise exr:cyfd-jacobi {level=3}
Chứng minh @prop:cyfd-jacobi. Với (c) và (d), nhân hai tổng Gauss và gom các số hạng $\chi(s)\psi(t)\zeta_p^{s+t}$ có cùng tổng $s + t$.
:::

::: exercise exr:cyfd-quadratic-subfield {level=3}
Không dùng tổng Gauss trong bài tập này.

1. Cho $p$ là một số nguyên tố lẻ. Chứng tỏ rằng $\mathbb{Q}(\zeta_p)$ có đúng một trường con bậc hai $E$. Dùng các số nguyên tố phân nhánh để chứng tỏ rằng $E = \mathbb{Q}(\sqrt{p^*})$ với $p^* = (-1)^{(p-1)/2}p$.
2. Tìm ba trường con bậc hai của $\mathbb{Q}(\zeta_8)$ theo cùng cách.
:::

::: exercise exr:cyfd-two-forms {level=3}
Dùng vành $\mathbb{Z}[\omega]$ với $\omega = \zeta_3$.

1. Chứng tỏ rằng một số nguyên tố $p$ có dạng $x^2 + xy + y^2$ với các số nguyên $x, y$ khi và chỉ khi $p = 3$ hoặc $p \equiv 1 \pmod 3$.
2. Chứng tỏ rằng cùng các số nguyên tố đó có dạng $x^2 + 3y^2$. Một trong ba phần tử liên kết $\alpha$, $\omega\alpha$, $\omega^2\alpha$ nằm trong $\mathbb{Z}[\sqrt{-3}]$.
:::

::: exercise exr:cyfd-infinitely-many {level=3}
Chứng minh @thm:cyfd-infinite. Bạn có thể dùng tiêu chuẩn Kummer và hai định lý, tất cả không cần chứng minh.

- *Von Staudt và Clausen.* Với $n \geq 2$ chẵn, mẫu số của $B_n$ là tích các số nguyên tố $p$ có $p - 1 \mid n$.
- *Các đồng dư Kummer.* Cho $p \geq 5$ là một số nguyên tố, và cho $m, n \geq 2$ chẵn với $m \equiv n \not\equiv 0 \pmod{p - 1}$. Khi đó $p$ không chia hết mẫu số của $\frac{B_m}{m}$ và $\frac{B_n}{n}$, và $\frac{B_m}{m} \equiv \frac{B_n}{n} \pmod p$.

1. Dùng N5, @eq:gz-zeta-even để chứng tỏ rằng $\left\lvert \frac{B_n}{n} \right\rvert$ tiến tới vô cực với $n \to \infty$ chẵn.
2. Cho $p_1, \dots, p_s$ là các số nguyên tố không chính quy. Chọn một bội $n$ của $2(p_1 - 1) \cdots (p_s - 1)$ với $\left\lvert \frac{B_n}{n} \right\rvert > 1$, và tìm một số nguyên tố không chính quy không có trong danh sách.
:::

::: exercise exr:cyfd-class-number-one {level=4 source=masleymontgomery1976}
Masley và Montgomery chứng minh rằng với $n \not\equiv 2 \pmod 4$, vành $\mathbb{Z}[\zeta_n]$ có tính phân tích duy nhất đúng với $n = 1$ và $29$ giá trị sau:
$$ \begin{gathered} 3, 4, 5, 7, 8, 9, 11, 12, 13, 15, 16, 17, 19, 20, 21, 24, 25, 27, 28, 32, \\ 33, 35, 36, 40, 44, 45, 48, 60, 84 . \end{gathered} $$

1. Cho $23 \mid n$ và $3 \nmid \varphi(n)$. Bằng phương pháp của @prop:cyfd-twenty-three, chứng tỏ rằng $\mathbb{Z}[\zeta_n]$ không có tính phân tích duy nhất.
2. Chứng tỏ rằng $\mathbb{Z}[\zeta_{47}]$ không có tính phân tích duy nhất. Dùng $\mathbb{Q}(\sqrt{-47})$ và số $\frac{9 + \sqrt{-47}}{2}$.
3. Vì sao phương pháp này không nói gì về $\mathbb{Z}[\zeta_{31}]$?
4. Đọc bài báo [@masleymontgomery1976], và tìm hiểu những ước lượng nào chỉ để lại hữu hạn $n$.
:::

::: exercise exr:cyfd-compute-irregular {level=2 compute=true}
Tính mọi số nguyên tố không chính quy dưới $1000$ cùng với các chỉ số $k$. Có bao nhiêu số như vậy, và những số nào có nhiều hơn một chỉ số? So sánh tỉ lệ các số nguyên tố có $0$, $1$, $2$ và $3$ chỉ số với phân phối Poisson có kỳ vọng $\frac12$.
:::

::: exercise exr:cyfd-lean {level=2 lean=true}
Chứng minh trong Lean rằng $x^3 + y^3 = z^3$ không có nghiệm nguyên nào với $3 \nmid xyz$. Làm việc trong `ZMod 9`, ở đó `decide` có thể kiểm tra lập phương của mỗi lớp.

```lean
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

theorem first_case_three (x y z : ℤ) (h : ¬ (3 : ℤ) ∣ x * y * z) :
    x ^ 3 + y ^ 3 ≠ z ^ 3 := by
  sorry
```
:::
