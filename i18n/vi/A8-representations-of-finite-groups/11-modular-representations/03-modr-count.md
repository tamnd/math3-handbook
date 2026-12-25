---
title: "Phép đếm của Brauer"
source: content/A8-representations-of-finite-groups/11-modular-representations/03-modr-count.md
source_hash: "dc14b30e"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{C}$, số biểu diễn bất khả quy bằng số lớp (@thm:chor-basis). Trong đặc số $p$, một số lớp bị loại khỏi phép đếm.

## Các lớp p-chính quy

::: definition def:modr-p-regular (Phần tử p-chính quy)
Cho $p$ là một số nguyên tố. Một phần tử $g \in G$ là một **phần tử p-chính quy** nếu $p$ không chia hết cấp của nó. Một lớp là $p$-chính quy nếu mọi phần tử của nó đều như vậy.
:::

::: lean def:modr-p-regular
:::

Mỗi $g$ là một tích $g = g_pg_{p'}$ của các lũy thừa giao hoán của $g$, trong đó cấp của $g_p$ là một lũy thừa của $p$ và $g_{p'}$ là $p$-chính quy. Thật vậy, cho $g$ có cấp $p^bc$ với $p \nmid c$, và lấy các số nguyên $u, v$ với $up^b + vc = 1$. Đặt $g_{p'} = g^{up^b}$ và $g_p = g^{vc}$.

Các lớp của $S_4$ là các lớp của $1$, $(1\,2)$, $(1\,2)(3\,4)$, $(1\,2\,3)$ và $(1\,2\,3\,4)$. Với $p = 2$, các lớp $p$-chính quy là các lớp của $1$ và $(1\,2\,3)$. Với $p = 3$, mọi lớp trừ lớp của $(1\,2\,3)$ đều là $p$-chính quy (@fig:modr-regular-classes).

::: figure fig:modr-regular-classes {fig=a8-modr-regular-classes width=0.9}
Năm lớp của $S_4$, cùng với cỡ của chúng, được tô đậm khi chúng là $p$-chính quy. Với $p = 2$ có hai lớp được tô, và với $p = 3$ có bốn lớp.
:::

## Phép đếm

::: theorem thm:modr-number-simples (Phép đếm các môđun đơn của Brauer) {lean="none: Mathlib chưa có lý thuyết đặc trưng Brauer và biểu diễn modular của nhóm hữu hạn, và chứng minh được để lại cho một lượt sau"}
Cho $k$ là một trường đóng đại số có đặc số $p$. Khi đó số các $k[G]$-môđun đơn, sai khác đẳng cấu, bằng số lớp $p$-chính quy của $G$.
:::

Chứng minh so sánh hai không gian. Với một đại số $A$, cho $[A, A]$ là không gian sinh bởi các phần tử $ab - ba$, và cho $T(A)$ là tập các $a \in A$ với $a^{p^n} \in [A, A]$ cho một $n \ge 0$ nào đó.

::: proof
Bước 1. Cho $a, b \in A$. Khai triển $(a + b)^p$ thành $2^p$ từ có độ dài $p$ theo $a$ và $b$. Quay vòng một từ cho một từ có cùng ảnh modulo $[A, A]$, vì $xy \equiv yx$. Một từ khác $a^p$ và $b^p$ có $p$ phép quay vòng phân biệt, vì $p$ nguyên tố. Vậy các từ này chia thành các nhóm gồm $p$ số hạng đồng dư, và tổng của mỗi nhóm bằng $0$ vì $p = 0$ trong $k$. Do đó
$$ (a + b)^p \equiv a^p + b^p \pmod{[A, A]} . $$
Hơn nữa $(ab)^p = a\bigl(b(ab)^{p-1}\bigr) \equiv \bigl(b(ab)^{p-1}\bigr)a = (ba)^p$, nên $(ab - ba)^p \equiv (ab)^p - (ba)^p \equiv 0$, nhờ $(-1)^p \equiv -1$. Vậy $c^p \in [A, A]$ với $c \in [A, A]$, và $x \equiv y$ kéo theo $x^p \equiv y^p$. Nếu $a^{p^n}$ thuộc $[A, A]$ thì $a^{p^N}$ cũng vậy với mỗi $N \ge n$. Vậy $T(A)$ là một không gian con chứa $[A, A]$. Nó chứa mọi phần tử lũy linh, nên nó chứa $J(A)$.

Bước 2. Cho $A = k[G]$ và $B = A/J \cong M_{n_1}(k) \times \dots \times M_{n_l}(k)$, như trong @sec:modr-indecomposable. Cho $\pi: A \to B$ là ánh xạ thương. Khi đó $\pi(T(A)) \subseteq T(B)$. Ngược lại, nếu $\pi(a)^{p^n} \in [B, B] = \pi([A, A])$ thì $a^{p^n} = c + j$ với $c \in [A, A]$ và $j \in J$. Với $N$ đủ lớn, $j^{p^N} = 0$, nên $a^{p^{n+N}} \equiv c^{p^N} \equiv 0$ theo bước 1. Vậy $T(A) = \pi^{-1}(T(B))$, và $A/T(A) \cong B/T(B)$.

Bước 3. Với $M = M_n(k)$, các hoán tử $E_{ij} = E_{ij}E_{jj} - E_{jj}E_{ij}$ với $i \ne j$ và $E_{ii} - E_{jj} = E_{ij}E_{ji} - E_{ji}E_{ij}$ sinh ra các ma trận có vết $0$. Vết triệt tiêu $[M, M]$, nên $[M, M]$ là không gian các ma trận có vết $0$. Nếu $a$ có các trị riêng $\lambda_i$ thì $\operatorname{tr}(a^p) = \sum \lambda_i^p = (\operatorname{tr} a)^p$. Vậy $a \in T(M)$ đúng khi $\operatorname{tr} a = 0$, và $T(M)$ có đối chiều $1$. Vì $T(B)$ là tích của các không gian $T(M_{n_i}(k))$, ta có $\dim B/T(B) = l$, là số môđun đơn.

Bước 4. Trong $A = k[G]$, ta có $gh - hg = x - hxh^{-1}$ với $x = gh$. Vậy $[A, A]$ là không gian sinh bởi hiệu của các phần tử liên hợp, và các lớp cho một cơ sở của $A/[A, A]$. Cho $g = g_pg_{p'}$, trong đó $g_p$ có cấp $p^b$. Khi đó $(g - g_{p'})^{p^b} \equiv g^{p^b} - g_{p'}^{p^b} = 0$, nên $g \equiv g_{p'} \pmod{T(A)}$. Vậy các lớp $p$-chính quy sinh $A/T(A)$. Cho $x_1, \dots, x_l$ là các đại diện của chúng, và cho $a = \sum \lambda_ix_i \in T(A)$. Khi đó $a^{p^n} \in [A, A]$ với mọi $n$ đủ lớn. Lấy một $n$ như vậy với $x^{p^n} = x$ cho mọi phần tử $p$-chính quy $x$. Theo bước 1, $a^{p^n} \equiv \sum \lambda_i^{p^n}x_i$, nên mỗi $\lambda_i^{p^n} = 0$. Vậy các lớp $p$-chính quy cho một cơ sở của $A/T(A)$, và bước 2 cùng bước 3 kết thúc chứng minh.
:::

Định lý vẫn đúng khi $k$ chứa một căn nguyên thủy bậc $m$ của đơn vị, trong đó $m$ là ước lớn nhất của $|G|$ nguyên tố cùng nhau với $p$ [@serre1977, Part III]. Ta không chứng minh dạng này.

## Các ví dụ

Với $S_3$ và $p = 2$, các lớp $p$-chính quy là các lớp của $1$ và $(1\,2\,3)$: các môđun đơn là môđun tầm thường và $V_0$. Với $p = 3$, đó là các lớp của $1$ và $(1\,2)$: môđun tầm thường và môđun dấu. Với $S_4$ và $p = 2$, có hai môđun đơn: môđun tầm thường và $V_0$ qua $S_4 \to S_3$, như trong @sec:modr-indecomposable.

Với $S_4$ và $p = 3$, có bốn môđun đơn. Hai trong số đó là môđun tầm thường và môđun dấu. Cho $W \subset k^4$ là không gian các vectơ có tổng $0$. Vì $4 \ne 0$ trong $k$, vectơ $(1, 1, 1, 1)$ không thuộc $W$. Nhóm $V_4$ tác động trên $k^4$ như trên chính nó. Vậy $k^4$ là tổng của bốn đường thẳng, trên đó $V_4$ tác động bởi bốn đặc trưng của nó với các giá trị $\pm 1$, và $W$ là tổng của ba đường thẳng ứng với các đặc trưng không tầm thường. Một môđun con của $W$ là tổng của một số đường thẳng trong đó, và các $3$-chu trình hoán vị chúng thành một quỹ đạo. Vậy $W$ là môđun đơn có số chiều $3$, và $W \otimes \operatorname{sgn}$ cũng vậy. Chúng khác nhau, vì $(1\,2)$ có vết $1$ trên $W$ và $-1$ trên $W \otimes \operatorname{sgn}$. Các số chiều $1, 1, 3, 3$ là các số chiều của @alg:modr-brauer trong @sec:modr-decomposition.

Với $A_4$ và $p = 2$, các lớp $2$-chính quy là các lớp của $1$, $(1\,2\,3)$ và $(1\,3\,2)$. Theo @prop:modr-p-group, $V_4$ tác động như ánh xạ đồng nhất, nên các môđun đơn là các môđun đơn của $C_3$. Trên $\mathbb{F}_4$ có ba môđun, đều có số chiều $1$, trên đó $(1\,2\,3)$ tác động như $1$, $\omega$ và $\omega^2$, với $\omega^2 + \omega + 1 = 0$. Trên $\mathbb{F}_2$ chỉ có hai, vì $\omega \notin \mathbb{F}_2$.

::: check chk:modr-count
1. Hãy liệt kê các lớp $3$-chính quy của $A_4$.
2. Hãy viết $g = (1\,2\,3)(4\,5)$ trong $S_5$ dưới dạng $g_pg_{p'}$ với $p = 2$ và với $p = 3$.
3. Có bao nhiêu $\overline{\mathbb{F}}_5[S_5]$-môđun đơn?
:::
