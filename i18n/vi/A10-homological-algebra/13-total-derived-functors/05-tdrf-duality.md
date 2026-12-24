---
title: "Đối ngẫu và đổi vành"
source: content/A10-homological-algebra/13-total-derived-functors/05-tdrf-duality.md
source_hash: "2098ee80"
translator: agent
reviewed_by: ""
---

## Đối ngẫu của một phức hoàn hảo

Với một phức $X$ các $R$-môđun trái, đặt
$$ X^\vee = \mathbf{R}\operatorname{Hom}_R(X, R) . $$ {#eq:tdrf-dual}
Đây là một phức $R$-môđun phải, với $(\xi r)(x) = \xi(x)r$. Tương tự, một phức môđun phải có một đối ngẫu gồm các môđun trái. Với một môđun xạ ảnh hữu hạn sinh, $P^\vee$ là môđun đối ngẫu ở bậc $0$. Các quy tắc của đại số tuyến tính hữu hạn chiều mở rộng được cho các phức hoàn hảo (@def:dcat-perfect).

::: theorem thm:tdrf-perfect-dual (Đối ngẫu của các phức hoàn hảo) {lean="none: phát biểu dùng các phức hoàn hảo, mà Mathlib không có"}
Cho $P$ là một phức $R$-môđun trái hoàn hảo.

1. $P^\vee$ là một phức $R$-môđun phải hoàn hảo, và có một đẳng cấu tự nhiên $P \to P^{\vee\vee}$ trong $\mathsf{D}(R)$.
2. Với mọi $X$ trong $\mathsf{D}(R)$ có một đẳng cấu tự nhiên
$$ P^\vee \otimes^{\mathbf{L}}_R X \cong \mathbf{R}\operatorname{Hom}_R(P, X) . $$ {#eq:tdrf-evaluation}
:::

::: proof
Ta có thể lấy $P$ là một phức bị chặn gồm các môđun xạ ảnh hữu hạn sinh. Khi đó $P^\vee = \operatorname{Hom}^\bullet_R(P, R)$, với số hạng $\operatorname{Hom}_R(P^{-n}, R)$ ở bậc $n$. Đây là các môđun phải xạ ảnh hữu hạn sinh, vì $R$ đi đến $R$ và tổng trực tiếp đi đến tổng trực tiếp. Ngoài ra $P$ và $P^\vee$ là K-xạ ảnh.

*Phần 2.* Với $\xi$ trong $P^\vee$ và $x$ trong $X$, đặt
$$ \vartheta(\xi \otimes x)(p) = (-1)^{|x||p|}\xi(p)x . $$ {#eq:tdrf-evaluation-sign}
Đây là một cấu xạ $P^\vee \otimes_R X \to \operatorname{Hom}^\bullet_R(P, X)$. Để kiểm tra, cho $|\xi| = m$ và $|x| = j$. Trong $\vartheta(d(\xi \otimes x))$, số hạng $\xi(p)\,dx$ có dấu $(-1)^m(-1)^{(j+1)m} = (-1)^{jm}$, vì ở đó $|p| = -m$. Đây là dấu trong $d(\vartheta(\xi \otimes x)(p))$. Số hạng $\xi(dp)x$ có dấu $-(-1)^m(-1)^{j(m+1)}$ trong $\vartheta(d\xi \otimes x)$. Trong $-(-1)^{m+j}\vartheta(\xi \otimes x)(dp)$ nó có dấu $-(-1)^{m+j}(-1)^{jm}$, và dấu này giống như vậy.

Ở từng bậc, $\vartheta$ là một tổng trực tiếp hữu hạn của các ánh xạ $\operatorname{Hom}_R(P^i, R) \otimes_R X^j \to \operatorname{Hom}_R(P^i, X^j)$. Một ánh xạ như vậy là song ánh với $P^i = R$, nên nó cũng vậy với các tổng hữu hạn và các hạng tử trực tiếp của chúng. Vậy $\vartheta$ là một đẳng cấu của các phức.

*Phần 1.* Ánh xạ $\operatorname{ev}(p)(\xi) = (-1)^{|p||\xi|}\xi(p)$ là một cấu xạ $P \to P^{\vee\vee}$, theo cùng kiểu đếm dấu. Ở từng bậc, sai khác một dấu, nó là ánh xạ từ một môđun xạ ảnh hữu hạn sinh đến đối ngẫu thứ hai của nó. Nó là một đẳng cấu với $R$, nên nó là một đẳng cấu với mọi môđun này.
:::

::: example ex:tdrf-dual-cyclic (Đối ngẫu của một nhóm cyclic hữu hạn)
Cho $R = \mathbb{Z}$ và $P = (\mathbb{Z} \xrightarrow{n} \mathbb{Z})$ ở các bậc $-1$ và $0$, một giải thức của $\mathbb{Z}/n$. Khi đó $P^\vee$ là $\mathbb{Z} \xrightarrow{-n} \mathbb{Z}$ ở các bậc $0$ và $1$, nên
$$ \mathbf{R}\operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z}) \cong \mathbb{Z}/n[-1] . $$ {#eq:tdrf-dual-cyclic}
Môđun đối ngẫu $\operatorname{Hom}(\mathbb{Z}/n, \mathbb{Z})$ là $0$ và quên đi nhóm. Phức đối ngẫu không quên nó, và đối ngẫu thứ hai lại là $\mathbb{Z}/n$ (@fig:tdrf-dual).
:::

::: figure fig:tdrf-dual {fig=a10-tdrf-dual width=0.9}
Đối ngẫu là một tấm gương tại bậc $0$. Phức $P$ của $\mathbb{Z}/n$ nằm ở các bậc $-1$ và $0$. Ảnh gương của nó có đối đồng điều $\mathbb{Z}/n$ ở bậc $1$, và phép phản xạ thứ hai cho một phức đẳng cấu với $P$.
:::

@exr:tdrf-duality-groups xét mọi phức có các nhóm đối đồng điều hữu hạn sinh.

## Đổi vành

Cho $\varphi\colon R \to S$ là một đồng cấu vành. Một phức $S$-môđun là một phức $R$-môđun qua $\varphi$, và phép hạn chế $\mathsf{D}(S) \to \mathsf{D}(R)$ này là khớp. Theo hướng ngược lại, ta có $S \otimes^{\mathbf{L}}_R -$.

::: proposition prop:tdrf-base-change (Công thức chiếu và đổi vành) {lean="none: phát biểu dùng tích tenxơ dẫn xuất của các phức môđun, mà Mathlib không có"}
1. $S \otimes^{\mathbf{L}}_R -\colon \mathsf{D}(R) \to \mathsf{D}(S)$ là liên hợp trái của phép hạn chế, và nó gửi các phức hoàn hảo đến các phức hoàn hảo.
2. **Công thức chiếu trong phạm trù dẫn xuất** đúng: với $M$ trong $\mathsf{D}(S^{\mathrm{op}})$ và $A$ trong $\mathsf{D}(R)$
$$ M \otimes^{\mathbf{L}}_S (S \otimes^{\mathbf{L}}_R A) \cong M \otimes^{\mathbf{L}}_R A . $$ {#eq:tdrf-projection}
3. Cho $R$ là giao hoán, cho $R'$ và $S$ là các $R$-đại số giao hoán, và cho $S' = R' \otimes_R S$. Nếu $\operatorname{Tor}_i^R(R', S) = 0$ với mọi $i > 0$, thì với mọi $N$ trong $\mathsf{D}(S)$
$$ R' \otimes^{\mathbf{L}}_R N \cong S' \otimes^{\mathbf{L}}_S N \quad \text{trong } \mathsf{D}(R') . $$ {#eq:tdrf-base-change}
:::

@exr:tdrf-base-change yêu cầu chứng minh. Phần thứ nhất là @thm:tdrf-adjunction cho song môđun $M = S$. Dãy phổ @eq:dbcx-change-tor của Chương 9 là phần còn lại của @eq:tdrf-projection khi ta chỉ biết đối đồng điều của $S \otimes^{\mathbf{L}}_R A$.

::: example ex:tdrf-base-change (Điều kiện về Tor)
Cho $R = \mathbb{Z}$ và $R' = S = N = \mathbb{Z}/2$, nên $S' = \mathbb{Z}/2$. Khi đó $S' \otimes^{\mathbf{L}}_S N = \mathbb{Z}/2$, vì $S$ là một trường. Nhưng $R' \otimes^{\mathbf{L}}_R N \cong \mathbb{Z}/2 \oplus \mathbb{Z}/2[1]$. Ở đây $\operatorname{Tor}_1^{\mathbb{Z}}(\mathbb{Z}/2, \mathbb{Z}/2) \neq 0$, và @eq:tdrf-base-change không đúng.
:::

::: check chk:tdrf-duality
1. Tìm $(P[1])^\vee$ với một phức hoàn hảo $P$.
2. Cho $P$ là hoàn hảo. Chỉ ra rằng $\mathbf{R}\operatorname{Hom}_R(P, -)$ gửi một tổng trực tiếp các phức đến tổng trực tiếp của các giá trị.
3. Cho $R = \mathbb{Z}/4$. Chỉ ra rằng $\mathbb{Z}/2$ đẳng cấu với đối ngẫu thứ hai của nó trong $\mathsf{D}(R)$. Nó có là một phức hoàn hảo không?
:::
