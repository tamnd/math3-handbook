---
title: "Bài tập"
source: content/T5-local-fields/09-witt-vectors/exercises.md
source_hash: "88b4500b"
translator: agent
reviewed_by: ""
---

::: exercise exr:lwit-add-three {level=1}
Hãy tính $(1, 0) + (1, 0)$ trong $W_2(\mathbb{F}_3)$ bằng $S_1$. Vectơ này là số nào trong $\mathbb{Z}/9$? Hãy kiểm tra câu trả lời của bạn.
:::

::: exercise exr:lwit-ghost-teichmuller {level=1}
Cho $A$ là một vành và $a \in A$. Hãy tìm các thành phần ma của $[a]$ và của $[a] + [-a]$. Sau đó hãy tính hai thành phần đầu tiên của $[1] + [-1]$ trong $W(\mathbb{Z})$ khi $p = 2$.
:::

::: exercise exr:lwit-z-four {level=1}
Hãy viết bảng cộng của $W_2(\mathbb{F}_2)$. Từ bảng đó, hãy chỉ ra một đẳng cấu đến $\mathbb{Z}/4$.
:::

::: exercise exr:lwit-two {level=1}
Đặt $x = 2 \in W(\mathbb{F}_2) = \mathbb{Z}_2$. Hãy tìm các thành phần của $F(x)$, $V(x)$ và $V(x) + 1$. Đó là các số $2$-adic nào?
:::

::: exercise exr:lwit-product-one {level=2}
Hãy tính $P_1$ với mỗi số nguyên tố $p$. Cho $pA = 0$ và cho $a \in A$ là một phần tử khả nghịch. Hãy tìm nghịch đảo của $(a, b)$ trong $W_2(A)$.
:::

::: exercise exr:lwit-s-two {level=2}
Lấy $p = 2$. Hãy tính $S_2$ từ $S_0$ và $S_1$. Hãy kiểm tra @eq:lwit-s-two-short, và dùng $S_2$ để tính $(1, 1, 1) + (1, 0, 0)$ trong $W_3(\mathbb{F}_2)$.
:::

::: exercise exr:lwit-p-invertible {level=2}
Giả sử $p$ khả nghịch trong $A$. Hãy chứng tỏ rằng ánh xạ ma là một đẳng cấu $W(A) \to A^{\mathbb{N}}$. Những ánh xạ nào của $A^{\mathbb{N}}$ ứng với $F$ và $V$? Vành $W(\mathbb{Q})$ có phải là một miền nguyên không?
:::

::: exercise exr:lwit-torsion {level=2}
Lấy $A = \mathbb{F}_2[x]/(x^2)$. Hãy tìm một $y \in W(A)$ khác không với $2y = 0$. Sau đó cho $A$ là một vành bất kỳ có $pA = 0$. Hãy chứng tỏ rằng $W(A)$ có một phần tử khác không $y$ với $py = 0$ khi và chỉ khi $A$ có một phần tử lũy linh khác không.
:::

::: exercise exr:lwit-units {level=2}
Cho $pA = 0$.

1. Hãy chứng tỏ rằng $V^iW(A) \cdot V^jW(A) \subseteq V^{i + j}W(A)$.
2. Hãy chứng tỏ rằng $x \in W(A)$ khả nghịch khi và chỉ khi $x_0$ khả nghịch trong $A$.
3. Vành $W_n(\mathbb{F}_q)$ có bao nhiêu phần tử khả nghịch?
:::

::: exercise exr:lwit-v-additive {level=2}
Hãy dùng ánh xạ ma để chứng tỏ rằng $V$ là cộng tính. Từ đó hãy suy ra rằng
$$ S_n(0, X_0, \dots, X_{n - 1}; \, 0, Y_0, \dots, Y_{n - 1}) = S_{n - 1}(X_0, \dots, X_{n - 1}; \, Y_0, \dots, Y_{n - 1}) , \qquad n \geq 1 . $$
Có quy tắc tương tự với $P_n$ thay cho $S_n$ không?
:::

::: exercise exr:lwit-f-minus-one {level=2}
Hãy chứng tỏ rằng $F - 1$ là một toàn ánh từ $W(\bar{\mathbb{F}}_p)$ lên chính nó, và hạt nhân của nó là $\mathbb{Z}_p$. Ánh xạ $F - 1$ trên $W(\mathbb{F}_p)$ là gì?
:::

::: exercise exr:lwit-domain {level=3}
Cho $A$ là một miền nguyên có đặc số $p$. Hãy chứng tỏ rằng $W(A)$ là một miền nguyên có đặc số $0$. Không được giả sử rằng $A$ là hoàn chỉnh.
:::

::: exercise exr:lwit-section {level=3}
Cho $\mathcal{O}$ là vành các số nguyên của mở rộng không phân nhánh $K_f$ của $\mathbb{Q}_p$, với trường thặng dư $k$ và tự đẳng cấu $\varphi$ trong @cor:lwit-unramified.

1. Hãy chứng tỏ rằng có đúng một ánh xạ $s: \mathcal{O} \to W(\mathcal{O})$ sao cho $w_n(s(x)) = \varphi^n(x)$ với mọi $x$ và $n$, và $s$ là một đồng cấu vành đơn ánh.
2. Hãy chứng tỏ rằng $\mathcal{O} \to W(\mathcal{O}) \to W(k)$ là một đẳng cấu, và là nghịch đảo của đẳng cấu trong @cor:lwit-unramified.
3. Hãy tìm hai thành phần đầu tiên của $s(p)$.
:::

::: exercise exr:lwit-not-noetherian {level=3}
Cho $k$ là một trường có đặc số $p$ và không hoàn chỉnh, và đặt $\mathfrak{a} = VW(k)$.

1. Hãy chứng tỏ rằng $\mathfrak{a}^2 = V(pW(k))$.
2. Với $n \geq 1$, gọi $M_n \subseteq \mathfrak{a}/\mathfrak{a}^2$ là ảnh của $V^nW(k)$. Hãy chứng tỏ rằng $M_{n + 1} \neq M_n$ với $n \geq 2$. Hãy dùng một phần tử $b \in k$ không phải là lũy thừa bậc $p$.
3. Hãy suy ra rằng $\mathfrak{a}$ không hữu hạn sinh. Do đó $W(k)$ không phải là vành Noether.
:::

::: exercise exr:lwit-fixed-vectors {level=3}
Đặt $W = W(\bar{\mathbb{F}}_p)$, và cho $M$ là một $W$-môđun tự do hạng $2$. Cho $\Phi: M \to M$ là một song ánh cộng tính sao cho $\Phi(xm) = F(x)\Phi(m)$ với mọi $x \in W$, $m \in M$.

1. Hãy tìm một cơ sở của $M/pM$ gồm các vectơ cố định của $\Phi$. Hãy bắt đầu với một vectơ cố định khác không.
2. Hãy nâng cơ sở này thành một cơ sở của $M$ gồm các vectơ cố định của $\Phi$.
3. Hãy chứng tỏ rằng các vectơ cố định của $\Phi$ lập thành một $\mathbb{Z}_p$-môđun tự do hạng $2$.
:::

::: exercise exr:lwit-upper-breaks {level=4 source=thomas2005}
Cho $K = \mathbb{F}_p((t))$ và $a = (a_0, a_1) \in W_2(K)$. Giả sử $a_0$ và $a_1$ là các đa thức theo $t^{-1}$, trong đó chỉ xuất hiện các số mũ nguyên tố cùng nhau với $p$. Gọi $m_0$ là bậc của $a_0$ theo $t^{-1}$, và giả sử $a_0 \neq 0$. Gọi $m_1$ là bậc của $a_1$, và đặt $m_1 = 0$ nếu $a_1 = 0$. Cho $\wp(y) = a$. Hãy chứng tỏ rằng $K(y)/K$ phân nhánh hoàn toàn bậc $p^2$ và các điểm nhảy của nó theo cách đánh số trên của @def:lrmg-upper là
$$ m_0 \qquad \text{và} \qquad \max(p\,m_0, m_1) . $$

1. Hãy xét bước phía dưới $K_1 = K(y_0)$.
2. Khi $a_1 = 0$, hãy tìm định giá của $y_1^p - y_1$ trong $K_1$, sau đó tìm điểm nhảy dưới của $K(y)/K_1$ và điểm nhảy trên thứ hai.
3. Hãy dùng $a = [a_0] + V[a_1]$ cho trường hợp tổng quát.
:::

::: exercise exr:lwit-compute {level=2 compute=true}
Hãy tính $S_0, \dots, S_4$ khi $p = 2$. Hãy đếm các hạng tử và tìm giá trị tuyệt đối lớn nhất của một hệ số. Sau đó hãy xem $S_n$ là một hàm trên $\mathbb{F}_2$: rút gọn các hệ số modulo $2$ và thay mỗi lũy thừa $x^m$, $m \geq 1$, bằng $x$. Còn lại bao nhiêu hạng tử? Hãy giải thích con số này.
:::

::: exercise exr:lwit-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy phát biểu rằng `WittVector p (ZMod p)` và `ℤ_[p]` là hai vành đẳng cấu, và chứng minh điều đó bằng `WittVector.equiv`. Sau đó hãy chứng minh rằng đẳng cấu này biến `verschiebung x` thành `p` lần ảnh của `x`.
:::

::: lean exr:lwit-lean
:::

## Thảo luận

- *Dạy lại.* Hãy giải thích cho một người bạn đã biết số nhớ thông thường vì sao số nhớ của $[a] + [b]$ là một đa thức. Hãy dùng $\mathbb{Z}_5$ và @fig:lwit-carry.
- Các chứng minh của chương này dùng giả thiết $k$ hoàn chỉnh ở đâu? Không có giả thiết đó thì mỗi kết quả còn lại gì?
- Dự án: hãy viết một chương trình tô màu bảng của số nhớ đầu tiên $c(a, b)$ với các số nguyên tố đến $31$. Bạn thấy những tính đối xứng nào, và bạn có thể chứng minh những tính đối xứng nào trong số đó từ @eq:lwit-carry?
