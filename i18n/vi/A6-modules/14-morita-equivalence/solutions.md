---
title: Lời giải
source: content/A6-modules/14-morita-equivalence/solutions.md
source_hash: "c94df2df"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mrt-matrices
1. Chính môđun $R$: môđun cột $R^3$ là $M^3$ với $M = R$.
2. Sáu. Theo @ex:mrt-lattices, có $q + 3$ iđêan trái với $q = 3$: $0$, toàn bộ vành, và một iđêan cho mỗi đường thẳng trong bốn đường thẳng của $\mathbb{F}_3^2$.
3. Với $M = R^2$, môđun $M^2$ là tập các ma trận $2 \times 2$ có các hàng thuộc $R^2$, nên nó là $M_2(R)$ xét như môđun trái trên chính nó.
:::

::: answer chk:mrt-equivalences
1. $GF(f) = \eta_{M'} f \eta_M^{-1}$, nên $F(f) = 0$ kéo theo $f = 0$.
2. Tính đơn và tính hữu hạn sinh là bất biến Morita, theo @thm:mrt-keeps. Tính tự do thì không, theo @prop:mrt-free-not-kept. Số chiều $2$ cũng không: $k^2$ được gửi tới $M_2(k)$, có số chiều $4$.
3. Môđun $(k^3)^3$, tức là $M_3(k)$ xét như môđun trái trên chính nó.
:::

::: answer chk:mrt-progenerators
1. Không. Mỗi ánh xạ $\mathbb{Z}/3 \to \mathbb{Z}$ đều bằng $0$, vì $\mathbb{Z}$ không có phần tử cấp $3$. Do đó không có tổng nào của các bản sao của $\mathbb{Z}/3$ có toàn ánh lên $\mathbb{Z}$.
2. Có: $E_{ij} = E_{i2}E_{22}E_{2j}$ với mọi $i, j$.
3. $\operatorname{End}_R(R) \cong (1R1)^{\mathrm{op}} = R^{\mathrm{op}}$, đây chính là @thm:lmod-end-of-r.
:::

::: answer chk:mrt-theorem
1. $\operatorname{End}_R(R^2)^{\mathrm{op}} \cong M_2(R^{\mathrm{op}})^{\mathrm{op}} \cong M_2(R)$.
2. Bước 1: $\operatorname{Hom}_R(P, -)$ giao hoán với tổng trực tiếp vô hạn vì $P$ hữu hạn sinh.
3. Không. Vành này giao hoán, nên $ReR = Re = k \times 0$, không chứa $(0, 1)$.
:::

::: answer chk:mrt-invariants
1. Không. Các tâm $\mathbb{Q} \times \mathbb{Q}$ và $\mathbb{Q}$ của chúng không đẳng cấu, vì $\mathbb{Q}$ không có lũy đẳng nào khác $0$ và $1$. Dùng @thm:mrt-center.
2. $M_3(\mathbb{Q} \times \mathbb{Q}) \sim \mathbb{Q} \times \mathbb{Q}$, nên tâm đẳng cấu với $\mathbb{Q} \times \mathbb{Q}$: đó là các ma trận vô hướng với phần tử thuộc $\mathbb{Q} \times \mathbb{Q}$.
3. Bốn, bằng số iđêan hai phía của $\mathbb{Z}/6$, theo @prop:mrt-ideals: $0$, $2\mathbb{Z}/6$, $3\mathbb{Z}/6$ và $\mathbb{Z}/6$.
:::

::: answer chk:mrt-basic
1. $\mathbb{H}$: với $e = E_{11}$, vành $eM_4(\mathbb{H})e$ là $\mathbb{H}E_{11}$.
2. Có. Các môđun $(k \times k)e_1$ và $(k \times k)e_2$ không đẳng cấu, vì $e_1$ tác động như $1$ trên môđun thứ nhất và như $0$ trên môđun thứ hai.
3. Có, $M_1(M_2(\mathbb{H})) \cong M_2(\mathbb{H})$; chúng cũng tương đương Morita với nhau trên $\mathbb{R}$ theo @thm:mrt-matrix.
:::

## Bài tập

::: solution exr:mrt-simple-modules
Theo @thm:mrt-matrix, mỗi môđun là $M^3$ với $M$ là một không gian vectơ trên $\mathbb{Q}$, và $M^3$ đơn khi và chỉ khi $M$ đơn, tức là khi $\dim M = 1$. Do đó $\mathbb{Q}^3$ là môđun đơn duy nhất. Xét như môđun trái, $M_3(\mathbb{Q}) = M^3$ với $M = \mathbb{Q}^3$, tức là các ma trận có các hàng thuộc $\mathbb{Q}^3$. Các môđun con của nó là các $L^3$, tức là các ma trận có các hàng thuộc một không gian con $L$. Do đó các iđêan trái đơn là các tập $\{cv^{\mathsf{T}} : c \in \mathbb{Q}^3\}$, mỗi tập ứng với một đường thẳng $\mathbb{Q}v^{\mathsf{T}}$ của các vectơ hàng, và có vô hạn tập như vậy.
:::

::: solution exr:mrt-center-matrix
Ma trận $AE_{ij}$ có cột $j$ bằng cột $i$ của $A$ và bằng $0$ ở các chỗ khác, còn $E_{ij}A$ có hàng $i$ bằng hàng $j$ của $A$. Nếu chúng bằng nhau với mọi $i, j$, thì $a_{ki} = 0$ với $k \neq i$ và $a_{ii} = a_{jj}$. Do đó tâm là tập các $aI$ với $a \in \mathbb{Z}$, đẳng cấu với $\mathbb{Z} = Z(\mathbb{Z})$, đúng như @thm:mrt-center dự đoán cho $M_n(\mathbb{Z}) \sim \mathbb{Z}$.
:::

::: solution exr:mrt-z2-columns
Môđun cột $\mathbb{Z}^2$ là $SE_{11}$, tức là các ma trận có cột thứ hai bằng $0$, với $S = M_2(\mathbb{Z})$. Theo @ex:mrt-matrix-progenerator, $E_{11}$ là lũy đẳng đầy đủ, nên $SE_{11}$ là một môđun sinh xạ ảnh, và $\operatorname{End}_S(SE_{11}) \cong (E_{11}SE_{11})^{\mathrm{op}} \cong \mathbb{Z}$. Một $S$-môđun tự do $S^{(I)}$ là một nhóm abel tự do hạng $4|I|$, hoặc hạng vô hạn. Nhóm $\mathbb{Z}^2$ có hạng $2$, nên nó không tự do trên $S$.
:::

::: solution exr:mrt-count-f3
$N = M^2$ với $M = \mathbb{F}_3^3$ là môđun các hàng, nên theo @thm:mrt-matrix các môđun con của nó là các $L^2$ với $L$ chạy qua các không gian con của $\mathbb{F}_3^3$. Có $1 + 13 + 13 + 1 = 28$ môđun con: không gian $0$, $(27 - 1)/2 = 13$ đường thẳng, $13$ mặt phẳng và toàn bộ không gian.
:::

::: solution exr:mrt-two-units
$e$ là một lũy đẳng, và $E_{11} = E_{11}eE_{11}$ nằm trong $SeS$. Theo @ex:mrt-matrix-progenerator, $SE_{11}S = S$, nên $SeS = S$. Vành $eSe$ là tập các ma trận có các phần tử bằng $0$ ở ngoài khối $2 \times 2$ ở góc trên bên trái, tức là $M_2(R)$. @cor:mrt-corner cho $M_3(R) \sim M_2(R)$ qua $N \mapsto eN$. Với $N = R^3$, $eN$ là tập các cột $(a, b, 0)$, tức là môđun cột $R^2$ trên $M_2(R)$.
:::

::: solution exr:mrt-basic-product
Các lũy đẳng nguyên thủy $(E_{ii}, 0)$ đều cho môđun cột $k^2$, còn các $(0, E_{jj})$ cho $k^3$; hai môđun này không đẳng cấu, vì $(1, 0)$ tác động như $1$ trên môđun thứ nhất và như $0$ trên môđun thứ hai. Do đó ta lấy $e = (E_{11}, E_{11})$. Khi đó $eRe = kE_{11} \times kE_{11} \cong k \times k$.
:::

::: solution exr:mrt-k-kk
Một tương đương $F$ gửi môđun đơn tới môđun đơn (@thm:mrt-keeps). Nếu $FM \cong FM'$, thì $M \cong GFM \cong GFM' \cong M'$, và sai khác một đẳng cấu, mỗi $S$-môđun đơn $N$ là ảnh qua $F$ của môđun đơn $G(N)$. Do đó $F$ cho một song ánh giữa các lớp môđun đơn. Một $k$-môđun đơn có số chiều $1$, nên chỉ có một lớp. Một $(k \times k)$-môđun đơn $M$ là $e_1M \oplus e_2M$, nên nó là $k \times 0$ hoặc $0 \times k$, và hai môđun này không đẳng cấu, vì $e_1$ tác động như $1$ trên môđun thứ nhất và như $0$ trên môđun thứ hai. Do đó có hai lớp, và $k \not\sim k \times k$.
:::

::: solution exr:mrt-z6
Theo @prop:proj-crt-summands, $R = 3R \oplus 4R$ với $3R \cong \mathbb{Z}/2$ và $4R \cong \mathbb{Z}/3$. Do đó $\mathbb{Z}/2$ là một hạng tử của $R$, hữu hạn sinh và xạ ảnh. Mỗi ánh xạ $(\mathbb{Z}/2)^n \to R$ có ảnh nằm trong tập các phần tử $x$ với $2x = 0$, tức là trong $\{0, 3\}$. Do đó nó không phải là toàn ánh, và $\mathbb{Z}/2$ không phải là môđun sinh. Vành $R \cong \mathbb{F}_2 \times \mathbb{F}_3$ là nửa đơn, và theo @prop:mrt-semisimple cùng chứng minh của nó, các môđun sinh xạ ảnh là $(\mathbb{Z}/2)^a \oplus (\mathbb{Z}/3)^b$ với $a, b \geq 1$. Với $a = 2$, $b = 1$, vành là $M_2(\mathbb{F}_2) \times \mathbb{F}_3$, vì mỗi ánh xạ giữa $\mathbb{Z}/2$ và $\mathbb{Z}/3$ đều bằng $0$.
:::

::: solution exr:mrt-t3
Bước chính là $E_{ai}E_{ii}E_{ib} = E_{ab}$, trong đó $E_{ai} \in \Lambda$ đòi hỏi $a \leq i$ và $E_{ib} \in \Lambda$ đòi hỏi $i \leq b$. Do đó $\Lambda E_{ii}\Lambda$ được sinh bởi các $E_{ab}$ với $a \leq i \leq b$:

- $\Lambda E_{11}\Lambda$: $E_{11}, E_{12}, E_{13}$, hàng thứ nhất;
- $\Lambda E_{22}\Lambda$: $E_{12}, E_{13}, E_{22}, E_{23}$;
- $\Lambda E_{33}\Lambda$: $E_{13}, E_{23}, E_{33}$, cột thứ ba;
- $\Lambda(E_{11} + E_{33})\Lambda = \Lambda E_{11}\Lambda + \Lambda E_{33}\Lambda$, được sinh bởi mọi $E_{ab}$ trừ $E_{22}$.

Với $e = \sum_{i \in I} E_{ii}$, mỗi $E_{ii} = E_{ii}eE_{ii}$ với $i \in I$ nằm trong $\Lambda e\Lambda$, nên $\Lambda e\Lambda = \sum_{i \in I} \Lambda E_{ii}\Lambda$. Iđêan này chứa $E_{jj}$ chỉ khi $j \in I$, nên chỉ có $e = 1$ là đầy đủ. Các môđun $\Lambda E_{jj}$ có số chiều $1$, $2$, $3$, nên không có hai môđun nào đẳng cấu với nhau. Mỗi môđun đều không phân tích được, vì $\operatorname{End}(\Lambda E_{jj}) \cong (E_{jj}\Lambda E_{jj})^{\mathrm{op}} = k$ không có lũy đẳng nào khác $0$ và $1$. Do đó $\Lambda$ là cơ bản.
:::

::: solution exr:mrt-converse
$S$ là một $S$-môđun xạ ảnh hữu hạn sinh, nên $P = G(S)$ hữu hạn sinh và xạ ảnh theo @thm:mrt-keeps. Môđun $F(R)$ hữu hạn sinh và xạ ảnh, nên nó là một hạng tử của một $S^n$ nào đó. Khi đó $R \cong GF(R)$ là một hạng tử của $G(S^n) \cong P^n$, theo phần 5 của @thm:mrt-keeps, và $P$ là một môđun sinh. Vì $F$ đầy đủ và trung thành, $\operatorname{End}_R(P) \cong \operatorname{End}_S(FG(S)) \cong \operatorname{End}_S(S) \cong S^{\mathrm{op}}$, nhờ $\varepsilon_S$ và @thm:lmod-end-of-r. Cuối cùng
$$ \operatorname{Hom}_R(GS, M) \cong \operatorname{Hom}_S(FGS, FM) \cong \operatorname{Hom}_S(S, FM) \cong FM , $$
qua $f \mapsto F(f)\varepsilon_S^{-1}(1)$. Mỗi bước đều tự nhiên theo $M$, và là $S$-tuyến tính đối với tác động của $S$ thông qua $S \cong \operatorname{End}_R(P)^{\mathrm{op}}$.
:::

::: solution exr:mrt-artinian
Cho $F$, $G$ là một tương đương giữa $R\text{-Mod}$ và $S\text{-Mod}$, và giả sử $R$ là vành Artin trái. Môđun $G(S)$ hữu hạn sinh và xạ ảnh (@thm:mrt-keeps), nên nó là một hạng tử của một $R^n$ nào đó. Khi đó $S \cong FG(S)$ là một hạng tử của $F(R^n)$. Môđun $R^n$ là Artin, nên $F(R^n)$ là Artin theo @thm:mrt-keeps, và hạng tử $S$ của nó cũng vậy. Do đó $S$ là vành Artin trái. Các bước tương tự cũng đúng cho tính Noether.
:::

::: solution exr:mrt-local
Theo @thm:mrt-morita và @exr:mrt-converse, các vành tương đương Morita với $R$ là các vành $\operatorname{End}_R(P)^{\mathrm{op}}$ với $P$ là một môđun sinh xạ ảnh. Bước chính: theo @prop:jrad-local-free, $P$ tự do, $P \cong R^n$, và $n \geq 1$ vì $0$ không phải là môđun sinh. Khi đó @thm:lmod-end-free và phép chuyển vị cho $\operatorname{End}_R(R^n)^{\mathrm{op}} \cong M_n(R^{\mathrm{op}})^{\mathrm{op}} \cong M_n(R)$.
:::

::: solution exr:mrt-trace
1. Ảnh của một ánh xạ $R$-tuyến tính $f \colon P \to R$ là một iđêan trái, và $x \mapsto f(x)r$ là $R$-tuyến tính với ảnh $f(P)r$. Do đó $\tau(P)$ là một iđêan hai phía. Nếu $P$ là một môđun sinh, một toàn ánh $P^n \to R$ có ảnh nằm trong $\tau(P)$, nên $\tau(P) = R$. Nếu $\tau(P) = R$, thì $1 = \sum_{i=1}^n f_i(p_i)$, và $(x_i) \mapsto \sum_i f_i(x_i)$ ánh xạ $P^n$ lên $R$. Do đó $P$ là một môđun sinh theo @lem:mrt-generator.
2. $P$ là một hạng tử của một môđun tự do $R^{(I)}$. Cho $f_i \colon P \to R$ là các tọa độ của phép nhúng, và $p_i \in P$ là hình chiếu của vectơ cơ sở $e_i$. Khi đó $x = \sum_i f_i(x)p_i$ với $x \in P$, một tổng hữu hạn, với mỗi $f_i(x) \in \tau(P)$. Do đó $P \subseteq \tau(P)P \subseteq P$.
3. $\mathbb{Z}/2 \cong Re$ với lũy đẳng $e = 3$, vì $9 = 3$ trong $\mathbb{Z}/6$. Các ánh xạ $Re \to R$ là $x \mapsto xc$ với $c \in eR$, theo @prop:mrt-full-idempotent, nên $\tau(\mathbb{Z}/2) = ReR = 3R = \{0, 3\}$.
:::

::: solution exr:mrt-basic-unique
Vành $R$ có độ dài hữu hạn theo @thm:jrad-hopkins-levitzki. Theo @thm:flen-krull-schmidt, hai cách phân tích $R = \bigoplus Re_i = \bigoplus Rf_j$ thành các môđun không phân tích được chính có cùng các lớp với cùng bội. Do đó với hai lựa chọn $e$ và $e'$, các môđun $Re$ và $Re'$ đều là tổng của một môđun từ mỗi lớp, và $Re \cong Re'$. Theo @prop:mrt-full-idempotent, $eRe \cong \operatorname{End}_R(Re)^{\mathrm{op}} \cong \operatorname{End}_R(Re')^{\mathrm{op}} \cong e'Re'$.

Cho $F \colon R\text{-Mod} \to S\text{-Mod}$ là một tương đương giữa các vành Artin trái. Trên một vành Artin trái, vốn có độ dài hữu hạn theo @thm:jrad-hopkins-levitzki, các môđun xạ ảnh hữu hạn sinh không phân tích được, sai khác một đẳng cấu, đúng là các môđun không phân tích được chính, theo @thm:flen-krull-schmidt áp dụng cho các hạng tử của $R^n$. Theo @thm:mrt-keeps, $F$ gửi các môđun này của $R$ tới các môđun này của $S$, và nó là một song ánh trên các lớp, như trong @exr:mrt-k-kk. Do đó $F(Re) \cong Sf$, trong đó $f$ là một lựa chọn lũy đẳng cho $S$ như trong @thm:mrt-basic. Khi đó $eRe \cong \operatorname{End}_R(Re)^{\mathrm{op}} \cong \operatorname{End}_S(Sf)^{\mathrm{op}} \cong fSf$.
:::

::: solution exr:mrt-morita1958
Với một $R$-môđun trái $M$, $\operatorname{Hom}_R(M, P)$ là một $S$-môđun phải với $(f \cdot s)(m) = s(f(m))$. Ở đây $\operatorname{Hom}_R(R, P) \cong P_S$ qua $f \mapsto f(1)$, và $\operatorname{Hom}_R(P, P) = S_S$.

1. $R$ là một hạng tử của $P^n$, nên $P_S = \operatorname{Hom}_R(R, P)$ là một hạng tử của $\operatorname{Hom}_R(P^n, P) \cong S^n$: hữu hạn sinh và xạ ảnh. $P$ là một hạng tử của $R^m$, nên $S_S = \operatorname{Hom}_R(P, P)$ là một hạng tử của $\operatorname{Hom}_R(R^m, P) \cong P^m$, và $P_S$ là một môđun sinh.
2. Bước chính là ánh xạ $\alpha_M \colon M \to \operatorname{Hom}_S(\operatorname{Hom}_R(M, P), P)$, $m \mapsto (f \mapsto f(m))$. Nó tự nhiên và cộng tính theo $M$, và $\alpha_R$ là $r \mapsto (p \mapsto rp)$ qua $\operatorname{Hom}_R(R, P) \cong P$. Với $M = P$, đích là $\operatorname{Hom}_S(S_S, P_S) \cong P$ qua $\varphi \mapsto \varphi(1)$, và $\alpha_P(p)$ được gửi tới $p$; do đó $\alpha_P$ là song ánh. Khi đó $\alpha$ là song ánh trên $P^n$ và trên mỗi hạng tử của $P^n$, nói riêng là trên $R$. Ánh xạ $r \mapsto (p \mapsto rp)$ là nhân tính, nên nó là một đẳng cấu vành.
:::

::: solution exr:mrt-bass1968
1. Ánh xạ này xác định tốt, vì $(p \cdot s, f)$ và $(p, sf)$ đều được gửi tới $f(s(p))$, và nó là một ánh xạ của các $(R, R)$-song môđun. Ảnh của nó là $\tau(P) = R$ theo @exr:mrt-trace. Về tính đơn ánh, ta viết $1 = \sum_j g_j(q_j)$ với $g_j \in Q$, $q_j \in P$. Cho $s_{ij} \in S$ là ánh xạ $x \mapsto f_i(x)q_j$. Khi đó $f_i g_j(q_j) = s_{ij}g_j$, và nếu $\sum_i f_i(p_i) = 0$ thì
$$ \sum_i p_i \otimes f_i = \sum_{i,j} p_i \otimes s_{ij}g_j = \sum_{i,j} p_i \cdot s_{ij} \otimes g_j = \sum_j \Bigl(\sum_i f_i(p_i)\Bigr)q_j \otimes g_j = 0 . $$
2. $P$ là một hạng tử của một $R^m$ nào đó; cho $\iota$ và $\pi$ là phép nhúng và phép chiếu, $f_k$ là tọa độ thứ $k$ của $\iota$ và $p_k = \pi(e_k)$. Khi đó $x = \sum_k f_k(x)p_k$ với mọi $x \in P$. Do đó $1_P$ là ảnh của $\sum_k f_k \otimes p_k$, và ảnh, vốn là một iđêan hai phía của $S$, bằng $S$. Nếu $\sum_i f_i(x)p_i = 0$ với mọi $x$, thì
$$ \sum_i f_i \otimes p_i = \sum_{i,k} f_i f_k(p_i) \otimes p_k = 0 , $$
vì $\sum_i f_i(x)f_k(p_i) = f_k\bigl(\sum_i f_i(x)p_i\bigr) = 0$ với mỗi $x$.
3. Tích tensor có tính kết hợp, nhờ các ánh xạ cân bằng trên các tensor thuần. Do đó $Q \otimes_R (P \otimes_S N) \cong (Q \otimes_R P) \otimes_S N \cong S \otimes_S N \cong N$ và $P \otimes_S (Q \otimes_R M) \cong R \otimes_R M \cong M$, một cách tự nhiên, theo 1, 2 và @prop:tnsm-unit.
:::

::: solution exr:mrt-compute-basic
Chương trình cho:

| $p$ | các cỡ | $\dim R$ | $\dim ReR$ | $\dim eRe$ |
|---|---|---|---|---|
| $2$ | $2, 2, 3$ | $17$ | $17$ | $3$ |
| $3$ | $1, 2, 2$ | $9$ | $9$ | $3$ |
| $5$ | $3, 1, 1, 2$ | $15$ | $15$ | $4$ |

Ở đây $\dim R = \sum_i n_i^2$. Vành $eRe$ là tích của các vành $E_{11}M_{n_i}(\mathbb{F}_p)E_{11} = \mathbb{F}_pE_{11}$, nên nó là $\mathbb{F}_p^r$, có số chiều $r$, và $ReR = R$ như trong @ex:mrt-matrix-progenerator. Với $e = 1$, $eRe = R$ không giao hoán khi có một $n_i > 1$, vì $E_{12}E_{21} \neq E_{21}E_{12}$; khi đó $R$ không phải là cơ bản, và phép kiểm tra rằng $eRe$ giao hoán thất bại.
:::

::: solution exr:mrt-lean
Tích của các ma trận đơn vị cơ sở là `Matrix.single_mul_single_same`, và sau đó $1 \cdot 1 = 1$.

```lean
example : IsIdempotentElem (Matrix.single (0 : Fin 2) (0 : Fin 2) (1 : ℚ)) := by
  rw [IsIdempotentElem, Matrix.single_mul_single_same, mul_one]
```
:::
