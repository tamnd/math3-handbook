---
title: Ghép thêm phần tử
source: content/A5-galois-theory/01-field-extensions/03-fext-adjoin.md
source_hash: "85a910e1"
translator: agent
reviewed_by: ""
---

Ký hiệu $\mathbb{Q}(\sqrt 2, \sqrt 3)$ của @sec:fext-examples gọi tên một trường bằng các phần tử dựng nên nó. $\mathbb{Q}(\sqrt 2 + \sqrt 3)$ có phải là một trường nhỏ hơn không? Nó chứa $\sqrt 2 + \sqrt 3$, nhưng thoạt nhìn không chứa $\sqrt 2$ và cũng không chứa $\sqrt 3$. Mục này định nghĩa trường sinh bởi một tập các phần tử, và chỉ ra rằng hai trường đó bằng nhau.

## Trường sinh bởi một tập

::: definition def:fext-adjoin (Ghép thêm phần tử)
Cho $L/K$ là một mở rộng và cho $S \subseteq L$. Trường $K(S)$ là giao của mọi trường con của $L$ chứa $K$ và $S$. Với $S = \{\alpha_1, \dots, \alpha_n\}$ ta viết $K(\alpha_1, \dots, \alpha_n)$, và ta nói rằng $K(S)$ nhận được bằng cách ghép thêm $S$ vào $K$. Một mở rộng $L/K$ là một **mở rộng đơn** khi $L = K(\alpha)$ với một phần tử $\alpha$ nào đó.
:::

::: lean def:fext-adjoin
:::

Theo @sec:fext-extensions, một giao của các trường con là một trường con. Vậy $K(S)$ là trường con nhỏ nhất của $L$ chứa $K$ và $S$: nó là một trong các trường của giao đó, và nó nằm trong mỗi trường đó. Trường này chỉ phụ thuộc vào $L$ qua các phần tử của $S$: nếu $L \subseteq L'$, thì $K(S)$ là như nhau trong $L$ và trong $L'$, theo @prop:fext-adjoin-quotients dưới đây.

Bên cạnh $K(S)$ là vành $K[S]$, vành con nhỏ nhất của $L$ chứa $K$ và $S$. Với một phần tử, $K[\alpha]$ là tập các giá trị $f(\alpha)$ của các đa thức $f \in K[x]$. Mệnh đề tiếp theo mô tả $K(S)$ theo cùng cách đó.

::: proposition prop:fext-adjoin-quotients (Các phần tử của K(S))
Cho $L/K$ là một mở rộng và $\alpha_1, \dots, \alpha_n \in L$.

1. $K(\alpha_1, \dots, \alpha_n)$ là tập các thương $f(\alpha_1, \dots, \alpha_n)/g(\alpha_1, \dots, \alpha_n)$ với $f, g \in K[x_1, \dots, x_n]$ và $g(\alpha_1, \dots, \alpha_n) \neq 0$.
2. $K(\alpha_1, \dots, \alpha_n) = K(\alpha_1, \dots, \alpha_{n-1})(\alpha_n)$.
3. Với mọi $S \subseteq L$, $K(S)$ là hợp của các trường $K(T)$ với $T$ chạy qua các tập con hữu hạn của $S$.
:::

::: proof
1. Gọi $Q$ là tập các thương. Mỗi trường con chứa $K$ và các $\alpha_i$ đều chứa các giá trị $f(\alpha_1, \dots, \alpha_n)$ và các thương của chúng, nên nó chứa $Q$. Và $Q$ là một trường con: các quy tắc $f/g + f'/g' = (fg' + f'g)/(gg')$ và $(f/g)(f'/g') = (ff')/(gg')$ giữ nguyên dạng đó, và $(f/g)^{-1} = g/f$ khi $f(\alpha_1, \dots, \alpha_n) \neq 0$. Nó chứa $K$ và mỗi $\alpha_i$. Vậy $Q$ là trường con nhỏ nhất như vậy, tức là $K(\alpha_1, \dots, \alpha_n)$.
2. Cả hai vế đều là các trường con chứa $K$ và $\alpha_1, \dots, \alpha_n$, nên mỗi vế chứa trường con nhỏ nhất như vậy, tức là vế trái. Vế phải là trường con nhỏ nhất chứa $K(\alpha_1, \dots, \alpha_{n-1})$ và $\alpha_n$. Vế trái chứa cả hai, nên nó chứa vế phải.
3. Mỗi $K(T)$ nằm trong $K(S)$. Hợp $U$ của các $K(T)$ là một trường con, vì hai phần tử bất kỳ của $U$ cùng nằm trong một $K(T \cup T')$. Nó chứa $K$ và $S$, nên $U = K(S)$.
:::

::: lean prop:fext-adjoin-quotients
:::

Phần 2 nói rằng ta có thể ghép thêm các phần tử lần lượt từng phần tử một, theo thứ tự bất kỳ. Vậy $\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2)(\sqrt 3)$ là trường của @sec:fext-examples: một trường gồm các số dạng $u + v\sqrt 3$ với $u, v \in \mathbb{Q}(\sqrt 2)$, chứa $\mathbb{Q}(\sqrt 2)$ và $\sqrt 3$, và nằm trong mọi trường con chứa chúng. Theo cùng cách đó, $\mathbb{Q}(\sqrt[3]{2})$ là trường các số $a + b\sqrt[3]{2} + c\sqrt[3]{4}$, và $\mathbb{F}_2(\alpha) = \mathbb{F}_4$.

## Một trường với hai phần tử sinh và với một

::: proposition prop:fext-sqrt2-sqrt3 (Một phần tử sinh cho hai căn bậc hai)
$\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2 + \sqrt 3)$. Nói riêng, $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ là một mở rộng đơn.
:::

::: proof
Đặt $\theta = \sqrt 2 + \sqrt 3$. Vì $\theta \in \mathbb{Q}(\sqrt 2, \sqrt 3)$, trường $\mathbb{Q}(\theta)$ nằm trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$. Với chiều bao hàm kia, ta viết $\sqrt 2$ và $\sqrt 3$ dưới dạng các đa thức theo $\theta$. Hãy khai triển lập phương:
$$ \theta^3 = 2\sqrt 2 + 3 \cdot 2 \cdot \sqrt 3 + 3 \cdot \sqrt 2 \cdot 3 + 3\sqrt 3 = 11\sqrt 2 + 9\sqrt 3 . $$
Vậy $\theta^3 - 9\theta = 2\sqrt 2$ và $11\theta - \theta^3 = 2\sqrt 3$, tức là
$$ \sqrt 2 = \frac{\theta^3 - 9\theta}{2}, \qquad \sqrt 3 = \frac{11\theta - \theta^3}{2} . $$ {#eq:fext-sqrt2-from-theta}
Cả hai đều nằm trong $\mathbb{Q}(\theta)$, nên $\mathbb{Q}(\sqrt 2, \sqrt 3) \subseteq \mathbb{Q}(\theta)$.
:::

::: lean prop:fext-sqrt2-sqrt3
:::

Ý tưởng của chứng minh dùng được trong nhiều trường hợp. Các lũy thừa của $\theta$ là các vectơ trong không gian $\mathbb{Q}(\sqrt 2, \sqrt 3)$ có số chiều 4. Khi $1, \theta, \theta^2, \theta^3$ độc lập tuyến tính, chúng sinh ra không gian đó, và mọi phần tử đều là một đa thức theo $\theta$. @sec:fext-finite-algebraic biến điều này thành một chương trình. Chương 4 chứng minh định lý phần tử nguyên thủy: trong đặc số 0, mọi mở rộng hữu hạn đều là mở rộng đơn. Ví dụ, chương trình của @sec:fext-finite-algebraic chỉ ra rằng $\mathbb{Q}(\sqrt[3]{2}, \omega) = \mathbb{Q}(\sqrt[3]{2} + \omega)$.

::: example ex:fext-not-generator (Một phần tử không sinh ra trường)
Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, phần tử $\sqrt 6$ không sinh ra trường: $\mathbb{Q}(\sqrt 6)$ là tập các số $a + b\sqrt 6$, và nó không chứa $\sqrt 2$ (@exr:fext-sqrt6-sqrt3). Phần tử $\sqrt 2 \cdot \sqrt 3 + 1$ cũng vậy. Một phần tử sinh ra trường khi và chỉ khi các lũy thừa $1, \theta, \theta^2, \theta^3$ của nó độc lập tuyến tính trên $\mathbb{Q}$. Với $\theta = \sqrt 6$ thì chúng không độc lập, vì $\theta^2 = 6$.
:::

## Ghép thêm một phần tử siêu việt

Một số phần tử sinh ra một trường không phải là một không gian vectơ hữu hạn chiều. Trong $\mathbb{R}$, trường $\mathbb{Q}(\pi)$ là tập các thương $f(\pi)/g(\pi)$ của các đa thức có hệ số hữu tỉ. Năm 1882 Lindemann đã chứng minh rằng $\pi$ không phải là nghiệm của một đa thức khác không nào có hệ số hữu tỉ [@lindemann1882]. Vậy các lũy thừa $1, \pi, \pi^2, \dots$ độc lập tuyến tính trên $\mathbb{Q}$, và $[\mathbb{Q}(\pi) : \mathbb{Q}] = \infty$. Vành $\mathbb{Q}[\pi]$ các đa thức theo $\pi$ không phải là một trường, vì $1/\pi$ không phải là một đa thức theo $\pi$ (@exr:fext-pi-ring). @sec:fext-algebraic chỉ ra rằng $\mathbb{Q}(\pi)$ là một bản sao của trường $\mathbb{Q}(x)$ các hàm hữu tỉ.

::: pitfall pit:fext-two-generators (Hai phần tử sinh không nhất thiết nhân đôi bậc)
Ghép thêm một phần tử thứ hai có thể không thêm gì cả. $\mathbb{Q}(\sqrt 2, \sqrt 8) = \mathbb{Q}(\sqrt 2)$, vì $\sqrt 8 = 2\sqrt 2$, và nó có bậc 2, không phải 4. Theo cùng cách đó, $\mathbb{Q}(\sqrt[3]{2}, \sqrt[3]{4}) = \mathbb{Q}(\sqrt[3]{2})$. Hãy luôn kiểm tra xem một phần tử sinh mới đã nằm trong trường hay chưa.
:::

::: check chk:fext-adjoin
1. Chứng tỏ rằng $\mathbb{Q}(\sqrt 2, \sqrt 3) = \mathbb{Q}(\sqrt 2, \sqrt 6)$.
2. $\mathbb{Q}(\sqrt 2 - \sqrt 3)$ có bằng $\mathbb{Q}(\sqrt 2, \sqrt 3)$ không?
3. $\mathbb{R}(i)$, xét bên trong $\mathbb{C}$, là trường nào?
:::
