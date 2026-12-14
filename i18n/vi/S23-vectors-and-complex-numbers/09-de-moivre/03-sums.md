---
title: Tổng các côsin và các sin
source: content/S23-vectors-and-complex-numbers/09-de-moivre/03-sums.md
source_hash: "a10c61c1"
translator: agent
reviewed_by: ""
---

$\cos\theta + \cos 2\theta + \dots + \cos 10\theta$ bằng bao nhiêu? Nếu chỉ dùng số thực, tổng này khó tính. Với số phức, nó là phần thực của tổng một cấp số nhân, và ta đã biết cách tính tổng của cấp số nhân.

## Một cấp số nhân

Cho $z = \cos\theta + i\sin\theta$ với $z \ne 1$. Với số nguyên dương $n$,
$$ 1 + z + z^2 + \dots + z^{n - 1} = \frac{z^n - 1}{z - 1}. $$ {#eq:moivre-geometric}
Để kiểm tra, ta nhân cả hai vế với $z - 1$. Theo @thm:moivre-formula, vế trái bằng
$$ \sum_{k = 0}^{n - 1} \cos k\theta + i \sum_{k = 0}^{n - 1} \sin k\theta. $$
Vậy hai tổng cần tìm là phần thực và phần ảo của vế phải của @eq:moivre-geometric. Để tìm hai phần này, ta viết tử số và mẫu số ở dạng lượng giác. Bổ đề sau làm việc đó.

::: lemma lem:moivre-half-angle (Góc chia đôi)
Với mọi số thực $\varphi$,
$$ 1 - (\cos\varphi + i\sin\varphi) = -2i\sin\frac{\varphi}{2}\left(\cos\frac{\varphi}{2} + i\sin\frac{\varphi}{2}\right). $$
:::

::: proof
Đặt $u = \cos\frac{\varphi}{2} + i\sin\frac{\varphi}{2}$. Theo @thm:moivre-formula, $u^2 = \cos\varphi + i\sin\varphi$, và theo @prop:moivre-z-plus-inverse, $u^{-1} - u = -2i\sin\frac{\varphi}{2}$. Do đó
$$ 1 - u^2 = u(u^{-1} - u) = -2i\sin\frac{\varphi}{2} \cdot u. $$
:::

::: lean lem:moivre-half-angle
:::

## Công thức tính tổng

::: theorem thm:moivre-cos-sum (Tổng các côsin và các sin)
Cho $\theta$ là một số thực không phải là bội của $2\pi$, và $n$ là một số nguyên dương. Khi đó
$$ \sum_{k = 0}^{n - 1} \cos k\theta = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \cos\frac{(n - 1)\theta}{2}, \qquad \sum_{k = 0}^{n - 1} \sin k\theta = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \sin\frac{(n - 1)\theta}{2}. $$ {#eq:moivre-cos-sum}
:::

::: proof
Đặt $z = \cos\theta + i\sin\theta$. Vì $\theta$ không phải là bội của $2\pi$ nên $z \ne 1$ và $\sin(\theta/2) \ne 0$. Trong chứng minh này, ta viết $\operatorname{cis}\varphi$ thay cho $\cos\varphi + i\sin\varphi$. Theo @thm:moivre-formula, $z^n = \operatorname{cis} n\theta$. Theo @lem:moivre-half-angle với $\varphi = n\theta$ và với $\varphi = \theta$,
$$ \frac{z^n - 1}{z - 1} = \frac{1 - z^n}{1 - z} = \frac{-2i\sin(n\theta/2)\operatorname{cis}(n\theta/2)}{-2i\sin(\theta/2)\operatorname{cis}(\theta/2)} = \frac{\sin(n\theta/2)}{\sin(\theta/2)} \operatorname{cis}\frac{(n - 1)\theta}{2}. $$
Ở bước cuối ta đã dùng @prop:polar-quotient. Phần thực và phần ảo của số này là hai vế phải của @eq:moivre-cos-sum. Theo @eq:moivre-geometric, chúng bằng hai tổng cần tìm.
:::

::: lean thm:moivre-cos-sum
:::

::: example ex:moivre-sum-30
Cho $n = 6$ và $\theta = \pi/6$. Khi đó $n\theta/2 = \pi/2$ và $(n - 1)\theta/2 = 5\pi/12$. Vậy
$$ \sum_{k = 0}^{5} \cos\frac{k\pi}{6} = \frac{\cos(5\pi/12)}{\sin(\pi/12)} = 1, \qquad \sum_{k = 0}^{5} \sin\frac{k\pi}{6} = \frac{\sin(5\pi/12)}{\sin(\pi/12)} = 2 + \sqrt{3}. $$
Giá trị thứ nhất bằng $1$ vì $\cos 75^\circ = \sin 15^\circ$. Với giá trị thứ hai, $\sin 75^\circ/\sin 15^\circ = \cot 15^\circ = 2 + \sqrt{3}$. Kiểm tra trực tiếp tổng thứ nhất: $1 + \frac{\sqrt{3}}{2} + \frac{1}{2} + 0 - \frac{1}{2} - \frac{\sqrt{3}}{2} = 1$.
:::

@fig:moivre-sum-arc cho thấy ý nghĩa hình học. Các mũi tên $1, z, \dots, z^{n - 1}$ có độ dài $1$, và mỗi mũi tên quay thêm $\theta$ so với mũi tên trước. Khi nối đuôi nhau, chúng đi theo các cạnh của một đa giác đều. Các tổng riêng bằng $\frac{1 - z^k}{1 - z} = \frac{1}{1 - z} - \frac{z^k}{1 - z}$, nên chúng đều cách điểm $\frac{1}{1 - z}$ một khoảng $\frac{1}{|1 - z|}$. Tổng là dây cung đi từ $0$ đến điểm cuối cùng.

::: figure fig:moivre-sum-arc {fig=s23-moivre-sum-arc width=0.95}
Tổng $1 + z + \dots + z^5$ với $z = \cos 30^\circ + i\sin 30^\circ$. (a) Sáu mũi tên đơn vị nối đuôi nhau, mỗi mũi tên quay $30^\circ$ so với mũi tên trước. (b) Các điểm cuối của chúng nằm trên một đường tròn tâm $\frac{1}{1 - z}$. (c) Tổng là dây cung đi từ $0$ đến điểm cuối cùng, có độ dài $1/\sin 15^\circ$.
:::

## Một vòng trọn

::: corollary cor:moivre-full-turn (Một vòng trọn)
Cho $n \ge 2$ và $\theta = 2\pi/n$. Khi đó
$$ \sum_{k = 0}^{n - 1} \cos\frac{2\pi k}{n} = 0 \quad\text{và}\quad \sum_{k = 0}^{n - 1} \sin\frac{2\pi k}{n} = 0. $$
:::

::: proof
Ở đây $\theta$ không phải là bội của $2\pi$, và $\sin(n\theta/2) = \sin\pi = 0$. Vậy cả hai tổng trong @eq:moivre-cos-sum đều bằng $0$.
:::

::: lean cor:moivre-full-turn
:::

Trên hình vẽ, tổng cộng $n$ mũi tên quay đúng một vòng trọn, nên chúng khép lại thành một đa giác đều $n$ cạnh và quay về $0$ (@fig:moivre-closed-polygon). Đây cũng là một khẳng định về lực: $n$ lực bằng nhau có hướng theo các cạnh của một đa giác đều thì cân bằng.

::: figure fig:moivre-closed-polygon {fig=s23-moivre-closed-polygon width=0.8}
Với $\theta = 2\pi/n$, các mũi tên $1, z, \dots, z^{n - 1}$ nối đuôi nhau khép lại thành một đa giác đều, nên tổng của chúng bằng $0$. (a) $n = 5$. (b) $n = 8$.
:::

::: check chk:moivre-sums
1. Tính $1 + i + i^2 + \dots + i^7$.
2. Dùng @cor:moivre-full-turn với $n = 5$ để chứng minh $\cos 72^\circ + \cos 144^\circ = -\frac{1}{2}$.
3. Vì sao @thm:moivre-cos-sum loại trừ $\theta = 2\pi$? Với $\theta = 2\pi$, hai tổng bằng bao nhiêu?
:::
