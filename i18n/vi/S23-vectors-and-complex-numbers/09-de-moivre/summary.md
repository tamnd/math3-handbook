---
title: Tóm tắt
source: content/S23-vectors-and-complex-numbers/09-de-moivre/summary.md
source_hash: "2cc73ebd"
translator: agent
reviewed_by: ""
---

1. Công thức De Moivre: nếu $z = r(\cos\theta + i\sin\theta)$ với $r > 0$ thì $z^n = r^n(\cos n\theta + i\sin n\theta)$ với mọi số nguyên $n$.
2. Để tính $z^n$, nâng $|z|$ lên lũy thừa $n$ và nhân một acgumen với $n$. Kết quả $n\theta$ là một acgumen của $z^n$, thường không phải là acgumen chính.
3. Công thức chỉ đúng với $n$ nguyên. Hai góc cho cùng một số có thể cho hai số khác nhau sau khi chia cho $2$.
4. Khai triển $(\cos\theta + i\sin\theta)^n$ và so sánh từng phần cho $\cos n\theta$ và $\sin n\theta$, chẳng hạn $\cos 3\theta = 4\cos^3\theta - 3\cos\theta$.
5. Với $|z| = 1$, $z^n + z^{-n} = 2\cos n\theta$ và $z^n - z^{-n} = 2i\sin n\theta$. Khai triển $(z + z^{-1})^n$ viết $\cos^n\theta$ qua các côsin của các bội của $\theta$.
6. Tổng $\sum_{k = 0}^{n - 1} \cos k\theta$ là phần thực của một cấp số nhân, và nó bằng $\frac{\sin(n\theta/2)}{\sin(\theta/2)} \cos\frac{(n - 1)\theta}{2}$ khi $\theta$ không phải là bội của $2\pi$.
7. Với $\theta = 2\pi/n$, tổng các $\cos k\theta$ và tổng các $\sin k\theta$ đều bằng $0$: các mũi tên khép lại thành một đa giác đều.
8. Theo định nghĩa, $e^{i\theta} = \cos\theta + i\sin\theta$, và $z = re^{i\theta}$ là dạng mũ của $z$. Khi đó $e^{i\alpha}e^{i\beta} = e^{i(\alpha + \beta)}$ và $(e^{i\theta})^n = e^{in\theta}$.
9. $e^{i\alpha} = e^{i\beta}$ khi và chỉ khi $\alpha - \beta$ là một bội của $2\pi$.
10. $\cos\theta = \frac{1}{2}(e^{i\theta} + e^{-i\theta})$ và $\sin\theta = \frac{1}{2i}(e^{i\theta} - e^{-i\theta})$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e^{i\theta}$ | số $\cos\theta + i\sin\theta$ trên đường tròn đơn vị | @sec:exponential-form |
