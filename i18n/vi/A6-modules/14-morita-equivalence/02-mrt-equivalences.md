---
title: Tương đương giữa các phạm trù môđun
source: content/A6-modules/14-morita-equivalence/02-mrt-equivalences.md
source_hash: "c6393040"
translator: agent
reviewed_by: ""
---

@thm:mrt-matrix cho hai phép chuyển, $M \mapsto M^n$ và $N \mapsto E_{11}N$, ngược nhau sai khác các đẳng cấu tự nhiên.

## Tương đương Morita

Viết $R\text{-Mod}$ cho phạm trù các $R$-môđun trái. Một hàm tử $F \colon R\text{-Mod} \to S\text{-Mod}$ là cộng tính khi $F(f + g) = F(f) + F(g)$ với mọi $f, g \colon M \to M'$.

::: definition def:mrt-equivalence (Tương đương Morita)
Hai vành $R$ và $S$ là **tương đương Morita với nhau** khi có các hàm tử cộng tính $F \colon R\text{-Mod} \to S\text{-Mod}$ và $G \colon S\text{-Mod} \to R\text{-Mod}$ và các đẳng cấu tự nhiên $\eta \colon 1 \to GF$ và $\varepsilon \colon FG \to 1$. Khi đó $F$ và $G$ là các phép tương đương. Với các đại số trên một vành giao hoán $k$, các vành là tương đương Morita trên $k$ khi có thể chọn $F$ và $G$ là $k$-tuyến tính trên mỗi tập ánh xạ. Ta viết $R \sim S$.
:::

::: lean def:mrt-equivalence
:::

Các vành đẳng cấu là tương đương Morita với nhau, và $R$ với $M_n(R)$ cũng vậy theo @thm:mrt-matrix. Quan hệ này có tính phản xạ, đối xứng và bắc cầu, vì các đẳng cấu tự nhiên hợp thành được với nhau.

Cố định một phép tương đương $F$, $G$, $\eta$, $\varepsilon$. Với $f \colon M \to M'$, tính tự nhiên của $\eta$ nói rằng $GF(f) = \eta_{M'} f \eta_M^{-1}$. Vậy $F(f) = 0$ kéo theo $f = 0$, và $F$ là đơn ánh trên mỗi tập ánh xạ. Với $h \colon FM \to FM'$, đặt $f = \eta_{M'}^{-1}G(h)\eta_M$. Khi đó $GF(f) = G(h)$, và $G$ là đơn ánh trên các ánh xạ theo cùng lý do với $\varepsilon$, nên $F(f) = h$. Do đó $F$ là đầy đủ và trung thành: nó cho các song ánh $\operatorname{Hom}_R(M, M') \to \operatorname{Hom}_S(FM, FM')$, và các song ánh này là cộng tính. Mỗi $S$-môđun $N$ đẳng cấu với $F(GN)$ qua $\varepsilon_N$.

## Những gì một phép tương đương bảo toàn

Một tính chất của môđun là bất biến Morita khi mỗi phép tương đương $F$ biến các môđun có tính chất đó thành các môđun có tính chất đó.

::: theorem thm:mrt-keeps (Các phép tương đương bảo toàn lý thuyết môđun) {lean="none: thư viện này mới chỉ phát biểu phần 1, về các ánh xạ đơn ánh và toàn ánh"}
Cho $F \colon R\text{-Mod} \to S\text{-Mod}$ là một phép tương đương với $G$, $\eta$, $\varepsilon$ như trên, và cho $f \colon M \to M'$ là $R$-tuyến tính.

1. $f$ là đơn ánh đúng khi $F(f)$ là đơn ánh, và $f$ là toàn ánh đúng khi $F(f)$ là toàn ánh.
2. $F$ cho một song ánh bảo toàn quan hệ bao hàm từ các môđun con của $M$ tới các môđun con của $FM$.
3. $M$ là đơn, nửa đơn, Noether hay Artin đúng khi $FM$ có tính chất đó, và $M$ và $FM$ có cùng độ dài.
4. $M$ là hữu hạn sinh, xạ ảnh hay nội xạ đúng khi $FM$ có tính chất đó.
5. $F(M_1 \oplus M_2) \cong FM_1 \oplus FM_2$, và $M$ là không phân tích được đúng khi $FM$ là không phân tích được.
:::

::: proof
Chỉ cần chứng minh mỗi phần “chỉ khi” cho mọi phép tương đương. Áp dụng cho $G$, với $M \cong GFM$, nó cho phần “khi”.

1. Một ánh xạ $f$ là đơn ánh đúng khi $fa = 0$ kéo theo $a = 0$ với mọi ánh xạ $a \colon U \to M$; lấy $U = \ker f$ cho phần “khi”. Mỗi $b \colon V \to FM$ bằng $F(a)\varepsilon_V^{-1}$ với một $a \colon GV \to M$, vì $F$ là đầy đủ và $\varepsilon_V$ là một đẳng cấu. Khi đó $F(f)b = 0$ cho $F(fa) = 0$, nên $fa = 0$, $a = 0$ và $b = 0$. Vậy $F(f)$ là đơn ánh. Với toàn ánh, dùng $af = 0 \Rightarrow a = 0$ cho các ánh xạ $a \colon M' \to U$, với $U = \operatorname{coker} f$, theo cùng cách.

2. Gửi một môđun con $L \subseteq M$ tới ảnh của $F(\iota_L)$, trong đó $\iota_L$ là phép nhúng; $F(\iota_L)$ là đơn ánh theo 1. Nếu $L \subseteq L'$, thì $\iota_L$ phân tích qua $\iota_{L'}$, nên các ảnh có cùng thứ tự. Ngược lại, giả sử ảnh của $F(\iota_L)$ nằm trong ảnh của $F(\iota_{L'})$. Khi đó $F(\iota_L) = F(\iota_{L'})h$, và $h = F(c)$ vì $F$ là đầy đủ. Vậy $\iota_L = \iota_{L'}c$ vì $F$ là trung thành, và $L \subseteq L'$. Do đó ánh xạ này bảo toàn và phản ánh quan hệ bao hàm, và là đơn ánh. Bây giờ cho $\iota_U \colon U \to FM$ là phép nhúng của một môđun con. Ánh xạ $a = \eta_M^{-1}G(\iota_U) \colon GU \to M$ là đơn ánh theo 1 áp dụng cho $G$; cho $L$ là ảnh của nó. Tính tự nhiên của $\varepsilon$ cho $FG(\iota_U) = \varepsilon_{FM}^{-1}\iota_U\varepsilon_U$, nên $F(a) = \theta\iota_U\varepsilon_U$ với $\theta = (\varepsilon_{FM}F(\eta_M))^{-1}$, và ảnh của $F(\iota_L)$ là $\theta(U)$. Tự đẳng cấu $\theta$ bằng $F(c)$ với một tự đẳng cấu $c$ của $M$, vì $F$ là đầy đủ và trung thành. Khi đó $c^{-1}(L)$ là một môđun con, và ảnh của $F(\iota_{c^{-1}(L)})$ là $\theta^{-1}\theta(U) = U$.

3. Tính đơn, tính Noether, tính Artin và độ dài là các tính chất của dàn môđun con, nên 2 cho các tính chất đó. Một môđun là nửa đơn khi mỗi môđun con là một hạng tử trực tiếp (@thm:ssm-equivalent). Các môđun con $L$, $L'$ thỏa mãn $L \cap L' = 0$ và $L + L' = M$ đúng khi $0$ và $M$ là cận dưới đúng và cận trên đúng của chúng trong dàn, nên 2 cũng bảo toàn điều này.

4. $M$ là hữu hạn sinh đúng khi mỗi họ có hướng các môđun con có hợp bằng $M$ đều chứa $M$. Với phần “khi”, dùng họ các môđun con hữu hạn sinh. Trong một họ có hướng, hợp chính là cận trên đúng, nên đây là một tính chất của dàn, và 2 cho tính chất đó. $M$ là xạ ảnh khi mỗi ánh xạ từ $M$ nâng được dọc theo mỗi ánh xạ toàn ánh. Cho $g \colon N \to N'$ là một ánh xạ $S$-tuyến tính toàn ánh và $h \colon FM \to N'$. Theo 1 áp dụng cho $G$, $G(g)$ là toàn ánh, nên $G(h)\eta_M$ nâng được thành $u \colon M \to GN$. Khi đó $l = \varepsilon_N F(u)F(\eta_M)^{-1}\varepsilon_{FM}^{-1}$ thỏa mãn $gl = h$, nhờ tính tự nhiên của $\varepsilon$. Nội xạ là phát biểu đối ngẫu.

5. $M = M_1 \oplus M_2$ đúng khi có các ánh xạ $\iota_i \colon M_i \to M$ và $\pi_i \colon M \to M_i$ với $\pi_i\iota_i = 1$, $\pi_2\iota_1 = 0$, $\pi_1\iota_2 = 0$ và $\iota_1\pi_1 + \iota_2\pi_2 = 1$. Một hàm tử cộng tính bảo toàn các đẳng thức này. Một môđun khác không là không phân tích được đúng khi $0$ và $1$ là các tự đồng cấu lũy đẳng duy nhất của nó, và $F$ cho một đẳng cấu vành $\operatorname{End}_R(M) \to \operatorname{End}_S(FM)$. Ngoài ra $M = 0$ đúng khi $\operatorname{End}_R(M) = 0$, nên $M \neq 0$ đúng khi $FM \neq 0$.
:::

## Một tính chất không được bảo toàn

::: proposition prop:mrt-free-not-kept (Tính tự do không là bất biến Morita) {lean="none: chứng minh cần ảnh của trường như một môđun trên vành ma trận và một lập luận số chiều rằng nó không tự do, một lập luận dài mà Lean chưa có"}
Cho $k$ là một trường và $F(M) = M^2$ là phép tương đương từ $k\text{-Mod}$ tới $M_2(k)\text{-Mod}$ của @thm:mrt-matrix. Khi đó $F(k)$ không tự do, và môđun tự do $M_2(k)$ hạng $1$ là $F(k^2)$.
:::

::: proof
$F(k)$ là môđun cột $k^2$, có số chiều $2$ trên $k$. Một $M_2(k)$-môđun tự do có số chiều $4r$ trên $k$ với một $r$ nào đó, nên $k^2$ không tự do; đây là @prop:proj-columns. Đẳng cấu $M_2(k) \cong (k^2)^2$ nằm trong @ex:mrt-lattices.
:::

Hạng cũng không được bảo toàn (@fig:mrt-not-free): $k^2$ có hạng $2$, còn ảnh của nó có hạng $1$.

::: figure fig:mrt-not-free {fig=a6-mrt-not-free width=0.85}
Phép tương đương $M \mapsto M^2$ từ các không gian vectơ trên $k$ tới các môđun trên $M_2(k)$, xét trên số chiều. Các môđun tự do của $k$ có mọi số chiều $r$; các môđun tự do của $M_2(k)$ có số chiều $4r$. Ảnh của $k^r$ có số chiều $2r$, nên nó tự do chỉ khi $r$ chẵn.
:::

::: check chk:mrt-equivalences
1. Vì sao một tương đương Morita là đơn ánh trên mỗi tập ánh xạ?
2. Những tính chất nào sau đây là bất biến Morita: đơn, tự do, hữu hạn sinh, có số chiều $2$ trên $k$?
3. Môđun nào trên $M_3(k)$ tương ứng với $k^3$?
:::
