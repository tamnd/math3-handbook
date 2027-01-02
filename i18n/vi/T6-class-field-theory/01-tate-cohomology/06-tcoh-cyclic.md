---
title: "Các nhóm cyclic"
source: content/T6-class-field-theory/01-tate-cohomology/06-tcoh-cyclic.md
source_hash: "a60841b7"
translator: agent
reviewed_by: ""
---

Với một nhóm cyclic, ta có thể chọn giải thức đầy đủ với $\mathbb{Z}[G]$ ở mọi bậc. Vậy các nhóm Tate lặp lại với chu kỳ $2$, và dãy khớp dài gập lại thành một lục giác với sáu nhóm.

Trong mục này $G$ là nhóm cyclic cấp $n$, với một phần tử sinh cố định $\sigma$, và $N = N_G = 1 + \sigma + \dots + \sigma^{n-1}$. Vì $G$ là abel, phép nhân với một phần tử của $\mathbb{Z}[G]$ là $G$-tuyến tính. Mỗi phần tử $\sigma^i - 1$ bằng $(\sigma - 1)(1 + \sigma + \dots + \sigma^{i-1})$, nên $I_G = (\sigma - 1)\mathbb{Z}[G]$ và
$$ I_GM = (\sigma - 1)M \quad \text{với mọi } G\text{-môđun } M . $$ {#eq:tcoh-cyclic-ig}

::: theorem thm:tcoh-periodic (Tính tuần hoàn cho các nhóm cyclic) {lean="none: Mathlib tính các nhóm thông thường của một nhóm cyclic hữu hạn trong Rep.FiniteCyclicGroup.groupCohomologyIsoEven và groupCohomologyIsoOdd, nhưng không tính các nhóm Tate ở mọi bậc"}
Cho $M$ là một $G$-môđun.

1. Với mọi $q \in \mathbb{Z}$,
$$ \begin{aligned} \widehat{H}^{q}(G, M) &\cong M^G/NM && (q \text{ chẵn}) , \\ \widehat{H}^{q}(G, M) &\cong \ker(N)/(\sigma - 1)M && (q \text{ lẻ}) . \end{aligned} $$ {#eq:tcoh-periodic}
Ở các bậc $0$ và $-1$, đây là các phép đồng nhất của @prop:tcoh-agree.
2. Có các đẳng cấu $\widehat{H}^q(G, M) \cong \widehat{H}^{q+2}(G, M)$ với mọi $q$, tự nhiên theo $M$ và giao hoán với các đồng cấu nối.
3. Một dãy khớp $0 \to A \to B \to C \to 0$ các $G$-môđun cho một lục giác khớp
$$ \begin{aligned} & \widehat{H}^0(G, A) \to \widehat{H}^0(G, B) \to \widehat{H}^0(G, C) \xrightarrow{\ \delta\ } \widehat{H}^1(G, A) \\ & \qquad \to \widehat{H}^1(G, B) \to \widehat{H}^1(G, C) \xrightarrow{\ \delta\ } \widehat{H}^0(G, A) . \end{aligned} $$ {#eq:tcoh-hexagon}
:::

::: proof
*Một giải thức đầy đủ tuần hoàn.* Cho $X^{\mathrm{per}}$ là phức có $X_q = \mathbb{Z}[G]$ với mọi $q$, và $\partial_q$ bằng phép nhân với $\sigma - 1$ khi $q$ lẻ và phép nhân với $N$ khi $q$ chẵn. Lấy $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ là ánh xạ bổ sung và $\eta(1) = N$. Khi đó $\eta\varepsilon(x) = \varepsilon(x)N = Nx$, vì $gN = N$ với mọi $g$. Vậy $\partial_0 = \eta\varepsilon$. Chứng minh của @thm:grco-cyclic cho thấy rằng hạt nhân của $\sigma - 1$ là ảnh của $N$, và hạt nhân của $N$ là ảnh của $\sigma - 1$. Vậy $X^{\mathrm{per}}$ là khớp, và nó là một giải thức đầy đủ của $G$. Theo @prop:tcoh-independent, ta có thể tính các nhóm Tate bằng nó.

*Phần 1.* Ánh xạ $f \mapsto f(1)$ là một đẳng cấu $\operatorname{Hom}_G(\mathbb{Z}[G], M) \cong M$, và $f \mapsto f\partial_{q+1}$ trở thành $m \mapsto (\sigma - 1)m$ với $q$ chẵn và $m \mapsto Nm$ với $q$ lẻ. Vậy $\operatorname{Hom}_G(X^{\mathrm{per}}, M)$ là phức
$$ \cdots \xrightarrow{\ N\ } M \xrightarrow{\ \sigma - 1\ } M \xrightarrow{\ N\ } M \xrightarrow{\ \sigma - 1\ } M \xrightarrow{\ N\ } \cdots , $$
trong đó $\sigma - 1$ xuất phát từ các bậc chẵn. Ở một bậc chẵn, đối đồng điều là $\ker(\sigma - 1)/NM = M^G/NM$, và ở một bậc lẻ, nó là $\ker(N)/(\sigma - 1)M$.

Ta so sánh với giải thức đầy đủ chuẩn $X(P)$ cho giải thức bar $P$, trong đó $P_0 = \mathbb{Z}[G]$ với cơ sở $[\,]$ và $\varepsilon([\,]) = 1$. Qua $\mathbb{Z}[G]^* \cong \mathbb{Z}[G]$ của @eq:tcoh-dual-basis, phần tử $\varepsilon = \sum_g e_g^*$ trở thành $N$. Vậy các chỗ nối $P_0 \to \mathbb{Z} \to P_0^*$ và $X_0 \to \mathbb{Z} \to X_{-1}$ trùng nhau, và ta có thể lấy $\Phi_0$ và $\Phi_{-1}$ là ánh xạ đồng nhất trong chứng minh của @prop:tcoh-independent. Bước của chứng minh @thm:resl-comparison (@fig:resl-lift) mở rộng $\Phi_0$ lên nửa bên trái, và đối ngẫu của nó mở rộng $\Phi_{-1}$ lên nửa bên phải. Ở bậc $0$, đối chu trình $m \in M^G$ của $X^{\mathrm{per}}$ là ánh xạ $x \mapsto xm = \varepsilon(x)m$, tức là $j(m)$. Ở bậc $-1$, đối chu trình $m \in \ker N$ là ánh xạ $f$ với $f(e_1^*) = m$, tức là $\Psi(1 \otimes m)$ theo @lem:tcoh-dual-tensor, và $(\varepsilon \otimes 1)(1 \otimes m) = m$. Cùng với @eq:tcoh-cyclic-ig, điều này cho khẳng định cuối cùng của phần 1.

*Phần 2.* Phức $\operatorname{Hom}_G(X^{\mathrm{per}}, M)$ không thay đổi khi mọi bậc được dời đi $2$. Phép dời này là một đẳng cấu phức. Nó tự nhiên theo $M$, nên với một dãy khớp ngắn, nó là một đẳng cấu của các dãy khớp ngắn của các phức. Vậy @prop:lexh-natural cho thấy rằng nó giao hoán với các đồng cấu nối.

*Phần 3.* Lấy phần của @thm:tcoh-long-exact từ $\widehat{H}^0(G, A)$ đến $\widehat{H}^2(G, A)$, và thay $\widehat{H}^2(G, A)$ bằng $\widehat{H}^0(G, A)$ nhờ phần 2.
:::

Với $q \geq 1$, phần 1 là @thm:grco-cyclic. @fig:tcoh-hexagon cho thấy lục giác cho dãy $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to \mathbb{Z}^- \to 0$ của Mục 1, với $G$ cấp $2$.

::: figure fig:tcoh-hexagon {fig=t6-tcoh-hexagon width=0.75}
Lục giác khớp @eq:tcoh-hexagon với $A = \mathbb{Z}$, $B = \mathbb{Z}[G]$ và $C = \mathbb{Z}^-$, với $G$ cấp $2$. Dưới mỗi nhóm là cấp của nó. Môđun ở giữa là cảm sinh, nên hai nhóm của nó bằng $0$, và cả hai đồng cấu nối $\delta$ đều là đẳng cấu. Ánh xạ $\widehat{H}^1(G, C) \to \widehat{H}^0(G, A)$ đi giữa hai nhóm cấp $2$, và ánh xạ $\widehat{H}^0(G, C) \to \widehat{H}^1(G, A)$ đi giữa hai nhóm bằng $0$.
:::

::: example ex:tcoh-cx-all (Nhóm nhân của các số phức)
Cho $G = \{1, c\}$ là nhóm Galois của $\mathbb{C}/\mathbb{R}$, với phép liên hợp phức $c$. Theo @ex:tcoh-low-examples, $\widehat{H}^0(G, \mathbb{C}^\times) = \mathbb{R}^\times/\mathbb{R}_{>0}$ có cấp $2$. Ở bậc $1$, hạt nhân của $N(z) = z\bar z$ là đường tròn đơn vị. Mỗi $w$ với $\lvert w \rvert = 1$ có dạng $w = \bar z/z$: lấy $z$ với $z^2 = w^{-1}$, khi đó $\bar z = z^{-1}$ và $\bar z/z = z^{-2} = w$. Vậy $\widehat{H}^1(G, \mathbb{C}^\times) = 0$, như @thm:grco-hilbert-90 cũng nói. Theo phần 2, $\widehat{H}^q(G, \mathbb{C}^\times)$ có cấp $2$ với $q$ chẵn và bằng $0$ với $q$ lẻ. Với nhóm cộng, $\widehat{H}^q(G, \mathbb{C}) = 0$ với mọi $q$ theo @cor:tcoh-additive.
:::

::: pitfall pit:tcoh-periodic-cyclic (Tính tuần hoàn cần một nhóm cyclic)
Phần 2 không đúng với các nhóm khác. Với $G = (\mathbb{Z}/2)^2$, chương trình của Mục 9 cho $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/4$ và $\widehat{H}^2(G, \mathbb{Z}) \cong (\mathbb{Z}/2)^2$. Ngoài ra, đẳng cấu của phần 2 đến từ phức $X^{\mathrm{per}}$, và phức này phụ thuộc vào $\sigma$. Chương 2 cho thấy rằng đẳng cấu đó là tích cup với một phần tử sinh của $\widehat{H}^2(G, \mathbb{Z})$.
:::

::: check chk:tcoh-cyclic
1. Cho $G$ là nhóm cyclic cấp $n$, tác động lên $\mathbb{Z}/n$ bằng tác động tầm thường. Tìm $\widehat{H}^q(G, \mathbb{Z}/n)$ với mọi $q$.
2. Cho $G$ là nhóm cyclic cấp $4$ và $M = \mathbb{Z}[G]/\mathbb{Z}[G]N = J_G$. Dùng lục giác cho $0 \to \mathbb{Z} \to \mathbb{Z}[G] \to J_G \to 0$ để tìm cấp của $\widehat{H}^0(G, J_G)$ và của $\widehat{H}^1(G, J_G)$.
3. Cho $G$ có cấp $2$ và tác động lên $\mathbb{Z}^2$ bằng cách đổi chỗ hai tọa độ. Tìm $\widehat{H}^0$ và $\widehat{H}^1$ từ @eq:tcoh-periodic.
:::
