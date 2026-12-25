---
title: "Bài tập"
source: content/A10-homological-algebra/07-lie-hochschild/exercises.md
source_hash: "b5d1a423"
translator: agent
reviewed_by: ""
---

::: exercise exr:lieh-abelian {level=1}
Cho $\mathfrak{g}$ là abel có số chiều $n$. Tìm $\dim H^q(\mathfrak{g}, k)$ với mọi $q$.
:::

::: exercise exr:lieh-d-squared {level=1}
Chứng minh $d^2m = 0$ với $m \in M = C^0(\mathfrak{g}, M)$ từ @eq:lieh-low. Móc có mặt ở đâu?
:::

::: exercise exr:lieh-center {level=1}
Tính $HH^0(M_n(k))$ từ định nghĩa.
:::

::: exercise exr:lieh-kxk {level=1}
Cho $A = k \times k$ với cơ sở $1$ và $e = (1, 0)$. Cho một biến dạng cấp một có phần tử đơn vị $1$. Khi đó nó được cho bởi $e \ast e = e + t(\alpha + \beta e)$. Tìm $e' = e + t(\gamma + \delta e)$ với $e' \ast e' = e'$. Kết luận rằng biến dạng là tầm thường.
:::

::: exercise exr:lieh-commutator {level=2}
Tính $\dim H^1(\mathfrak{g}, k)$ với đại số Lie gồm mọi ma trận $n \times n$, và với đại số Lie gồm các ma trận tam giác trên ngặt, với $n \geq 2$.
:::

::: exercise exr:lieh-inner {level=2}
Cho $D$ là một phép suy dẫn của $M_n(k)$. Chỉ ra rằng $D(a) = ba - ab$ với $b = \sum_i D(E_{i1})E_{1i}$. Không gian các phép suy dẫn có số chiều bằng bao nhiêu?
:::

::: exercise exr:lieh-euler {level=2}
Cho $\dim \mathfrak{g} \geq 1$ và cho $\dim M$ hữu hạn. Chỉ ra rằng $\sum_q (-1)^q\dim H^q(\mathfrak{g}, M) = 0$.
:::

::: exercise exr:lieh-affine {level=2}
Viết ra các móc của một mở rộng của $\mathfrak{b}$ bởi môđun $k_1$ của @ex:lieh-affine không chẻ ra. Chứng minh trực tiếp rằng nó không chẻ ra.
:::

::: exercise exr:lieh-trace {level=2}
Chỉ ra rằng vết cho một đẳng cấu $HH_0(M_n(k)) \cong k$. Tìm $\dim HH_0(k[G])$ với một nhóm hữu hạn $G$.
:::

::: exercise exr:lieh-product {level=2}
Chỉ ra rằng $HH^n(A \times B) \cong HH^n(A) \oplus HH^n(B)$ với mọi $n$.
:::

::: exercise exr:lieh-truncated {level=3}
Cho $A = k[x]/(x^m)$ với $m \geq 2$. Mở rộng chứng minh của @prop:lieh-dual-numbers để tìm $\dim HH^n(A)$ với mọi $n$. Với các trường nào thì mọi số chiều này bằng nhau?
:::

::: exercise exr:lieh-obstructed {level=3}
Cho $S = k[x, y, z]$ và $m_1(a, b) = y\,\frac{\partial a}{\partial y}\frac{\partial b}{\partial z} + \frac{\partial a}{\partial x}\frac{\partial b}{\partial y}$. Chỉ ra rằng $m_1$ là một đối chu trình. Chỉ ra rằng biến dạng $ab + tm_1(a, b)$ không mở rộng lên $S[t]/(t^3)$.
:::

::: exercise exr:lieh-char-p {level=3}
Cho $k$ có đặc số $p > 2$, cho $V = V(p)$, và cho $W$ là không gian sinh bởi $u^p$ và $v^p$. Chỉ ra rằng $W$ là một môđun con tầm thường của $\mathfrak{sl}_2$-môđun $V$ và không có phần bù. Vậy nhóm $H^1(\mathfrak{sl}_2, M)$ nào khác $0$?
:::

::: exercise exr:lieh-morita {level=3}
Chỉ ra rằng $HH^n(M_r(A)) \cong HH^n(A)$ với mọi $n$ và $r \geq 1$.
:::

::: exercise exr:lieh-poisson {level=4 source=kontsevich2003}
Một *móc Poisson* trên $S = \mathbb{R}[x_1, \dots, x_n]$ là một móc Lie là phép suy dẫn theo từng biến. Chỉ ra rằng $m_1 = \tfrac12\{\ ,\ \}$ là một đối chu trình, và rằng có một biến dạng với $m_1$ này nếu mọi $\{x_i, x_j\}$ là hằng. Kontsevich chứng minh rằng mọi đa tạp Poisson có số chiều hữu hạn có một lượng tử hóa biến dạng chính tắc. Định lý của ông nói gì về các cản trở của $m_1$?
:::

::: exercise exr:lieh-happel {level=4 source=buchweitzgreenmadsensolberg2005}
Cho $q \in k$ khác $0$ và không là một căn của đơn vị. Cho $A$ có các phần tử sinh $x, y$ và các hệ thức $x^2 = y^2 = 0$ và $xy = -qyx$. Chỉ ra rằng $\dim A = 4$, rằng $A$ có chiều toàn cục vô hạn, và rằng $\dim HH^0(A) = 2$. Happel hỏi liệu một đại số có số chiều hữu hạn với $HH^n(A) = 0$ với mọi $n$ lớn có chiều toàn cục hữu hạn hay không. Bài báo được trích dẫn trả lời là không. So sánh ví dụ của nó với $A$.
:::

::: exercise exr:lieh-nilpotent {level=2 compute=true}
Các đại số Lie lũy linh có số chiều $4$ là đại số abel, $\mathfrak{h} \oplus k$, và đại số với cơ sở $x, y, z, w$ và các móc $[x, y] = z$, $[x, z] = w$. Tính $\dim H^q(\mathfrak{g}, k)$ cho cả ba bằng @alg:lieh-ce, trên $\mathbb{Q}$ và trên $\mathbb{F}_p$ với $p = 2, 3, 5$. Bạn thấy tính đối xứng nào?
:::

::: exercise exr:lieh-lean {level=2 lean=true}
Mathlib có các phần tử bất biến của một môđun Lie dưới tên `LieModule.maxTrivSubmodule`. Chứng minh trong Lean rằng một đồng cấu của các môđun Lie gửi các phần tử bất biến đến các phần tử bất biến.
:::

::: lean exr:lieh-lean
:::
