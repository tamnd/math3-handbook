---
title: "Các đối giới hạn không cần tiên đề"
source: content/F10-topos-theory/05-elementary-toposes/04-etop-colimits.md
source_hash: "9dd8419b"
translator: agent
reviewed_by: ""
---

Các tiên đề của một topos chỉ nói về các giới hạn. Mục này chứng minh định lý Paré: hàm tử vật tập lũy thừa $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ có tính đơn tử. Một phạm trù các đại số có các giới hạn của phạm trù nền, nên $\mathcal{E}^{\mathrm{op}}$ có các giới hạn hữu hạn, và đó là các đối giới hạn hữu hạn của $\mathcal{E}$.

## Hàm tử vật tập lũy thừa

Cho $\mathcal{E}$ là một topos, và cho $f \colon X \to Y$ là một ánh xạ. Cho $Pf \colon PY \to PX$ là tên của vật con $(1_{PY} \times f)^{-1}(\in_Y)$ của $PY \times X$. Trong các tập hợp, $Pf(S) = f^{-1}(S)$. Tổng quát hơn, cho $R \rightarrowtail T \times Y$ có tên $\rho$. Khi đó
$$ Pf \, \rho \text{ là tên của } (1_T \times f)^{-1}(R) . \tag{P1} $$
Thật vậy, $(Pf \rho \times 1_X)^{-1}(\in_X) = (\rho \times 1_X)^{-1} (1_{PY} \times f)^{-1}(\in_Y)$, và $(1_{PY} \times f)(\rho \times 1_X) = (\rho \times 1_Y)(1_T \times f)$, nên vật con này là $(1_T \times f)^{-1}(\rho \times 1_Y)^{-1}(\in_Y) = (1_T \times f)^{-1}(R)$. Lấy $\rho = Pg$ với một ánh xạ $g \colon Y \to Z$. Khi đó (P1) chỉ ra rằng $Pf \, Pg$ là tên của $(1 \times gf)^{-1}(\in_Z)$, nên $Pf \, Pg = P(gf)$. Ngoài ra $P(1_X) = 1_{PX}$. Vậy $P$ là một hàm tử $\mathcal{E}^{\mathrm{op}} \to \mathcal{E}$.

Cho $m \colon A \rightarrowtail X$ là một đơn cấu. Hợp của $\in_A$ với đơn cấu $1_{PA} \times m$ là một vật con $(1 \times m)(\in_A)$ của $PA \times X$. Cho $\exists_m \colon PA \to PX$ là tên của nó. Trong các tập hợp, $\exists_m(S) = m(S)$, ảnh của $S$. Ta chỉ dùng $\exists_m$ cho các đơn cấu, nên không cần phân tích ảnh. Cho $R \rightarrowtail T \times A$ có tên $\rho$. Khi đó
$$ \exists_m \rho \text{ là tên của } (1_T \times m)(R) . \tag{E1} $$
Chứng minh của (E1) cần một sự kiện về các tích thớ.

*Sự kiện.* Cho hình vuông bên trái là một hình vuông tích thớ, với $m$ là một đơn cấu, và cho $U \rightarrowtail A$ là một vật con:
$$ \begin{array}{ccc} A' & \xrightarrow{\ k\ } & A \\ {\scriptstyle m'} \downarrow & & \downarrow {\scriptstyle m} \\ X' & \xrightarrow{\ h\ } & X \end{array} \qquad h^{-1}\bigl(m(U)\bigr) = m'\bigl(k^{-1}(U)\bigr) . $$
Để thấy điều này, đặt hình vuông tích thớ của $U$ theo $k$ lên trên hình vuông đã cho. Theo @prop:lim-pasting hình chữ nhật ngoài là một hình vuông tích thớ, nên $m'(k^{-1}(U))$ là kéo lùi của $m(U)$ theo $h$.

Với (E1), hình vuông có các ánh xạ $\rho \times 1_A$, $1_T \times m$, $1_{PA} \times m$ và $\rho \times 1_X$ là một hình vuông tích thớ. Thật vậy, một cặp ánh xạ $(t, x) \colon Z \to T \times X$ và $(p, a) \colon Z \to PA \times A$ với $(\rho t, x) = (p, m a)$ cũng chính là cặp $(t, a)$, vì $m$ là một đơn cấu. Sự kiện trên với $U = \in_A$ cho $(\rho \times 1_X)^{-1}((1 \times m)(\in_A)) = (1_T \times m)(R)$, và đây là (E1).

## Điều kiện Beck-Chevalley

Phép kéo lùi và phép lấy ảnh theo một đơn cấu giao hoán với nhau khi hình vuông là một hình vuông tích thớ. Đây là **điều kiện Beck-Chevalley**, và @fig:etop-beck-chevalley cho thấy điều kiện này trong các tập hợp.

::: lemma lem:etop-beck-chevalley (Điều kiện Beck-Chevalley) {lean="none: chương này không có liên kết với Lean"}
Trong một topos, cho hình vuông sau là một hình vuông tích thớ, với $m$ là một đơn cấu:
$$ \begin{array}{ccc} A' & \xrightarrow{\ f'\ } & A \\ {\scriptstyle m'} \downarrow & & \downarrow {\scriptstyle m} \\ X' & \xrightarrow{\ f\ } & X \end{array} $$
Khi đó $m'$ là một đơn cấu, và
$$ Pf \, \exists_m = \exists_{m'} \, Pf' \colon PA \to PX' . $$
Nói riêng $Pm \, \exists_m = 1_{PA}$.
:::

::: proof
Ánh xạ $m'$ là một đơn cấu theo @prop:lim-mono-pullback. Cả hai vế là tên của các vật con của $PA \times X'$. Theo (E1) với $\rho = 1_{PA}$, ánh xạ $\exists_m$ là tên của $(1 \times m)(\in_A)$. Theo (P1), $Pf \, \exists_m$ là tên của $(1_{PA} \times f)^{-1}((1 \times m)(\in_A))$. Tích của hình vuông với $PA$, có các ánh xạ $1 \times f'$, $1 \times m'$, $1 \times m$ và $1 \times f$, lại là một hình vuông tích thớ. Vậy sự kiện trên cho
$$ (1 \times f)^{-1}\bigl((1 \times m)(\in_A)\bigr) = (1 \times m')\bigl((1 \times f')^{-1}(\in_A)\bigr) . $$
Theo định nghĩa, ánh xạ $Pf'$ là tên của $(1 \times f')^{-1}(\in_A)$, nên theo (E1) ánh xạ $\exists_{m'} Pf'$ là tên của vế phải. Các tên là duy nhất, nên hai ánh xạ bằng nhau.

Với khẳng định cuối, lấy $f = m$. Vì $m$ là một đơn cấu, hình vuông với $A' = A$ và $f' = m' = 1_A$ là một hình vuông tích thớ. Ánh xạ $\exists_{1_A}$ là tên của $\in_A$, nên nó là $1_{PA}$, và $P(1_A) = 1_{PA}$.
:::

::: figure fig:etop-beck-chevalley {fig=f10-etop-beck-chevalley width=0.9}
Điều kiện Beck-Chevalley trong các tập hợp. Ở đây $f \colon X' \to X$ gửi bốn điểm lên ba điểm, $A$ là một tập con của $X$, và $A' = f^{-1}(A)$. Với một tập con $U$ của $A$, hai đường đi quanh hình vuông cho cùng một tập con $f^{-1}(U) = f'^{-1}(U)$ của $X'$. Chương trình kiểm tra đẳng thức này cho mỗi tập con $U$ của $A$.
:::

## Các giới hạn của các đại số

Cho $T = (T, \eta, \mu)$ là một đơn tử trên một phạm trù $\mathcal{C}$ (@def:mnd-monad), với phạm trù $\mathcal{C}^T$ các đại số và hàm tử quên $U^T$ (@def:mnd-eilenberg-moore).

::: lemma lem:etop-algebra-limits (Các đại số có các giới hạn của phạm trù nền) {lean="none: Mathlib có điều này dưới tên CategoryTheory.Monad.forgetCreatesLimits, và chương này không có liên kết với Lean"}
Cho $D \colon \mathcal{J} \to \mathcal{C}^T$ là một biểu đồ với $D_j = (X_j, a_j)$, và cho $(L, p_j)$ là một giới hạn của $U^T D$ trong $\mathcal{C}$. Khi đó $L$ có đúng một cấu trúc đại số $a$ sao cho mỗi $p_j$ là một ánh xạ đại số. Với cấu trúc ấy, $((L, a), p_j)$ là một giới hạn của $D$ trong $\mathcal{C}^T$. Vậy $U^T$ tạo giới hạn (@def:lim-preserves).
:::

::: proof
Với $u \colon j \to k$ trong $\mathcal{J}$, viết $x_u = U^T D(u)$. Nó là một ánh xạ đại số, nên $x_u a_j T(p_j) = a_k T(x_u) T(p_j) = a_k T(p_k)$. Do đó các ánh xạ $a_j T(p_j) \colon TL \to X_j$ tạo thành một nón. Vì $L$ là một giới hạn, có đúng một $a \colon TL \to L$ với $p_j a = a_j T(p_j)$ cho mỗi $j$. Đẳng thức này nói rằng $p_j$ là một ánh xạ đại số (@def:mnd-algebra), nên $a$ là duy nhất.

Các luật của đại số đúng. Theo tính tự nhiên của $\eta$ và luật đơn vị cho $a_j$,
$$ p_j \, a \, \eta_L = a_j T(p_j) \eta_L = a_j \eta_{X_j} p_j = p_j . $$
Theo tính tự nhiên của $\mu$ và luật thứ hai cho $a_j$,
$$ p_j \, a \, \mu_L = a_j \mu_{X_j} T^2(p_j) = a_j T(a_j) T^2(p_j) = a_j T(p_j a) = p_j \, a \, T(a) . $$
Các ánh xạ vào một giới hạn bằng nhau khi chúng trùng nhau sau mỗi $p_j$, nên $a \eta_L = 1_L$ và $a \mu_L = a T(a)$.

Cho $(q_j \colon (M, b) \to (X_j, a_j))$ là một nón các ánh xạ đại số. Có đúng một ánh xạ $h \colon M \to L$ trong $\mathcal{C}$ với $p_j h = q_j$. Nó là một ánh xạ đại số, vì $p_j h b = q_j b = a_j T(q_j) = a_j T(p_j) T(h) = p_j a T(h)$ với mỗi $j$. Vậy $((L, a), p_j)$ là một giới hạn. Cuối cùng, cho một nón các ánh xạ đại số $((M, b), q_j)$ đi tới một nón giới hạn trong $\mathcal{C}$. Khi đó $b$ là cấu trúc duy nhất của phần thứ nhất, nên nón ấy là một giới hạn. Đây là phần phản ánh của việc tạo giới hạn.
:::

## Tính đơn tử với các cặp phản xạ

Một **cặp phản xạ** là một cặp ánh xạ $f, g \colon B \to C$ có một nghịch đảo phải chung $s \colon C \to B$, tức là $f s = g s = 1_C$. Một bộ đối cân bằng của một cặp phản xạ là một *bộ đối cân bằng phản xạ*. F6 đã chứng minh định lý Beck với các cặp chẻ (@thm:mnd-beck). Ở đây ta cần một dạng với các cặp phản xạ.

::: lemma lem:etop-reflexive-monadicity (Tính đơn tử với các cặp phản xạ) {lean="none: Mathlib có một dạng của điều này dưới tên CategoryTheory.Monad.monadicOfHasPreservesReflexiveCoequalizersOfReflectsIsomorphisms, và chương này không có liên kết với Lean"}
Cho $G \colon \mathcal{D} \to \mathcal{C}$ có một liên hợp trái $F$, với đơn vị $\eta$ và đối đơn vị $\varepsilon$, và cho $T = GF$ là đơn tử của @thm:mnd-from-adjunction. Giả sử ba điều kiện sau được thỏa mãn.

1. $\mathcal{D}$ có một bộ đối cân bằng của mỗi cặp phản xạ.
2. $G$ bảo toàn các bộ đối cân bằng này.
3. $G$ phản ánh đẳng cấu.

Khi đó $G$ có tính đơn tử (@def:mnd-monadic).
:::

::: proof
*Kế hoạch.* Hàm tử so sánh $K \colon \mathcal{D} \to \mathcal{C}^T$ gửi $Y$ đến $(GY, G\varepsilon_Y)$ (@thm:mnd-initial-terminal). Ta dựng một liên hợp trái $L$ của $K$ và chứng minh rằng đơn vị và đối đơn vị của nó là các đẳng cấu. Viết $\varphi \colon \mathcal{D}(FB, Y) \cong \mathcal{C}(B, GY)$ cho song ánh của phép liên hợp, $\varphi(k) = G(k) \eta_B$. Nhắc lại rằng $\mu_B = G \varepsilon_{FB}$.

*Bước 1: vật $L(B, b)$.* Cho $(B, b)$ là một đại số. Các ánh xạ $F b$ và $\varepsilon_{FB}$ đi từ $FGFB$ đến $FB$. Chúng có nghịch đảo phải chung $F\eta_B$, vì $F(b) F(\eta_B) = F(b \eta_B) = 1$, và $\varepsilon_{FB} F(\eta_B) = 1$ theo một đẳng thức tam giác. Theo điều kiện 1, chúng có một bộ đối cân bằng $q \colon FB \to L(B, b)$.

*Bước 2: các ánh xạ đi ra từ $L(B, b)$.* Cho $Y$ là một vật của $\mathcal{D}$ và $k \colon FB \to Y$. Theo tính tự nhiên của $\eta$, $\varphi(k \, Fb) = G(k) \, GF(b) \, \eta_{TB} = G(k) \eta_B b = \varphi(k) b$. Theo đẳng thức tam giác $G(\varepsilon_{FB}) \eta_{GFB} = 1$, ta có $\varphi(k \varepsilon_{FB}) = G(k)$. Theo tính tự nhiên của $\varepsilon$, $\varepsilon_Y \, FG(k) = k \, \varepsilon_{FB}$, nên
$$ G(\varepsilon_Y) \, T(\varphi(k)) = G\bigl(\varepsilon_Y \, FG(k) \, F(\eta_B)\bigr) = G\bigl(k \, \varepsilon_{FB} \, F(\eta_B)\bigr) = G(k) . $$
Vì $\varphi$ là một song ánh, $k \, Fb = k \, \varepsilon_{FB}$ đúng khi và chỉ khi $\varphi(k) b = G(\varepsilon_Y) T(\varphi(k))$, tức là khi và chỉ khi $\varphi(k)$ là một ánh xạ đại số $(B, b) \to KY$.

*Bước 3: phép liên hợp.* Đặt $\theta = \varphi(q) = G(q) \eta_B$. Nó là một ánh xạ đại số $(B, b) \to K L(B, b)$ theo bước 2. Cho $\alpha \colon (B, b) \to KY$ là một ánh xạ đại số. Theo bước 2, $\alpha = \varphi(k)$ với một $k$ có $k Fb = k \varepsilon_{FB}$, nên $k = k' q$ với đúng một $k' \colon L(B, b) \to Y$. Và $\varphi(k' q) = G(k') G(q) \eta_B = K(k') \theta$. Vậy mỗi $\alpha$ là $K(k') \theta$ với đúng một $k'$. Theo @thm:adj-universal-arrows, $L$ là một hàm tử và $L \dashv K$, với đơn vị $\theta$.

*Bước 4: đơn vị là một đẳng cấu.* Theo điều kiện 2, $G(q)$ là một bộ đối cân bằng của $GF(b) = T(b)$ và $G(\varepsilon_{FB}) = \mu_B$. Theo ví dụ thứ nhất sau @def:mnd-split-coequalizer, ánh xạ $b \colon TB \to B$ là một bộ đối cân bằng chẻ của cùng cặp ấy, với các nghịch đảo phải $\eta_B$ và $\eta_{TB}$. Vậy có một đẳng cấu $j \colon B \to GL(B, b)$ với $j b = G(q)$. Khi đó $j = j b \eta_B = G(q) \eta_B = \theta$, và $\theta$ là một đẳng cấu của $\mathcal{C}$. Nghịch đảo của một ánh xạ đại số như vậy là một ánh xạ đại số, nên $\theta$ là một đẳng cấu của các đại số.

*Bước 5: đối đơn vị là một đẳng cấu.* Cho $Y$ là một vật của $\mathcal{D}$, và cho $q \colon FGY \to LKY$ là bộ đối cân bằng của $FG\varepsilon_Y$ và $\varepsilon_{FGY}$. Đối đơn vị $\varepsilon'_Y \colon LKY \to Y$ tương ứng với $1_{KY}$. Theo bước 3 nó là ánh xạ có $\varphi(\varepsilon'_Y q) = 1_{GY}$, nên $\varepsilon'_Y q = \varepsilon_Y$, và $G(\varepsilon'_Y) G(q) = G(\varepsilon_Y)$. Theo điều kiện 2, $G(q)$ là một bộ đối cân bằng của $T G \varepsilon_Y$ và $G \varepsilon_{FGY}$. Ánh xạ $G\varepsilon_Y$ là một bộ đối cân bằng chẻ của cùng cặp ấy, với $s = \eta_{GY}$ và $t = \eta_{TGY}$. Thật vậy, $G\varepsilon_Y \, G\varepsilon_{FGY} = G\varepsilon_Y \, TG\varepsilon_Y$ theo tính tự nhiên của $\varepsilon$, $G(\varepsilon_Y) \eta_{GY} = 1$ và $G(\varepsilon_{FGY}) \eta_{TGY} = 1$ theo đẳng thức tam giác, và $TG(\varepsilon_Y) \eta_{TGY} = \eta_{GY} G(\varepsilon_Y)$ theo tính tự nhiên của $\eta$. Vậy $G(\varepsilon'_Y)$ là ánh xạ so sánh giữa hai bộ đối cân bằng của một cặp, và nó là một đẳng cấu. Theo điều kiện 3, $\varepsilon'_Y$ là một đẳng cấu.

*Bước 6.* Vậy $L \dashv K$ là một tương đương liên hợp, và $K$ là một tương đương phạm trù (@def:eqv-equivalence). Vì $G$ có liên hợp trái $F$, nó có tính đơn tử.
:::

## Định lý Paré

Cho $\mathcal{E}$ là một topos. Theo (P1), phép hợp với $Pf$ là ảnh ngược $(1 \times f)^{-1}$ trên các quan hệ. Vậy các song ánh
$$ \mathcal{E}(Y, PX) \cong \operatorname{Sub}(Y \times X) \cong \operatorname{Sub}(X \times Y) \cong \mathcal{E}(X, PY) $$
tự nhiên theo $X$ và theo $Y$. Vế trái là $\mathcal{E}^{\mathrm{op}}(PX, Y)$. Vậy hàm tử $P^{\mathrm{op}} \colon \mathcal{E} \to \mathcal{E}^{\mathrm{op}}$, gửi $X$ đến $PX$, là một liên hợp trái của $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$.

::: theorem thm:etop-pare (Paré) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một topos. Hàm tử $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ có tính đơn tử.
:::

::: proof
*Kế hoạch.* Ta kiểm tra ba điều kiện của @lem:etop-reflexive-monadicity cho $G = P$ và $\mathcal{D} = \mathcal{E}^{\mathrm{op}}$. Cần chú ý đến chiều của các mũi tên. Một cặp phản xạ trong $\mathcal{E}^{\mathrm{op}}$ là một cặp $f, g \colon X \to Y$ trong $\mathcal{E}$ có một phép co rút chung $r \colon Y \to X$, tức là $r f = r g = 1_X$. Bộ đối cân bằng của nó trong $\mathcal{E}^{\mathrm{op}}$ là bộ cân bằng của nó trong $\mathcal{E}$.

*Điều kiện 1.* Topos $\mathcal{E}$ có các bộ cân bằng.

*Điều kiện 2.* Cho $f, g, r$ như trên, và cho $e \colon Z \to X$ là một bộ cân bằng của $f$ và $g$. Ta phải chỉ ra rằng $Pe \colon PX \to PZ$ là một bộ đối cân bằng của $Pf, Pg \colon PY \to PX$ trong $\mathcal{E}$. Các ánh xạ $f$ và $g$ là các đơn cấu, vì $r$ là một phép co rút của cả hai. Hình vuông có các cạnh $e$, $e$, $f$, $g$ là một hình vuông tích thớ. Thật vậy, cho $a, b \colon W \to X$ thỏa mãn $f a = g b$. Khi đó $a = r f a = r g b = b$, và $f a = g a$, nên $a$ phân tích qua $e$ theo đúng một cách. Bây giờ @lem:etop-beck-chevalley, cho đơn cấu $f$ kéo lùi theo $g$, cho
$$ Pg \, \exists_f = \exists_e \, Pe . $$
Cùng bổ đề ấy cho $Pf \, \exists_f = 1_{PX}$ và $Pe \, \exists_e = 1_{PZ}$. Ngoài ra $Pe \, Pf = P(fe) = P(ge) = Pe \, Pg$. Đây là bốn đẳng thức của @def:mnd-split-coequalizer, với bộ đối cân bằng $Pe$ và các nghịch đảo phải $\exists_e$ và $\exists_f$. Vậy $Pe$ là một bộ đối cân bằng chẻ, và do đó là một bộ đối cân bằng.

*Điều kiện 3.* Cho $f \colon X \to Y$ là một ánh xạ sao cho $Pf$ là một đẳng cấu. Theo (P1), với mỗi $T$ ảnh ngược $(1_T \times f)^{-1} \colon \operatorname{Sub}(T \times Y) \to \operatorname{Sub}(T \times X)$ là một song ánh.

Thứ nhất, $f$ là một toàn cấu. Cho $u, v \colon Y \to W$ thỏa mãn $u f = v f$, và cho $E \rightarrowtail Y$ là bộ cân bằng của chúng. Ánh xạ $f$ phân tích qua $E$, nên $f^{-1}(E) = X = f^{-1}(Y)$. Lấy $T = 1$: ảnh ngược $f^{-1}$ là đơn ánh, nên $E = Y$, và $u = v$.

Thứ hai, $f$ là một đơn cấu. Lấy $T = X$. Vì ảnh ngược là toàn ánh, $\Delta_X = (1 \times f)^{-1}(S)$ với một $S \rightarrowtail X \times Y$ nào đó. Cho $a, b \colon W \to X$ thỏa mãn $f a = f b$. Ánh xạ $(a, a)$ phân tích qua $\Delta_X$, nên $(a, f a)$ phân tích qua $S$. Ánh xạ này bằng $(a, f b) = (1 \times f)(a, b)$, nên $(a, b)$ phân tích qua $(1 \times f)^{-1}(S) = \Delta_X$, và $a = b$.

Một topos là cân bằng (@prop:etop-balanced), nên $f$ là một đẳng cấu. Vì $P$ có liên hợp trái $P^{\mathrm{op}}$, ta áp dụng được @lem:etop-reflexive-monadicity.
:::

::: corollary cor:etop-finite-colimits (Một topos có các đối giới hạn hữu hạn) {lean="none: Mathlib không có các topos sơ cấp, và chương này không có liên kết với Lean"}
Mỗi topos $\mathcal{E}$ có mọi đối giới hạn hữu hạn. Một bộ đối cân bằng $q \colon Y \to Q$ của $f, g \colon X \to Y$ có tính chất sau: $Pq \colon PQ \to PY$ là một bộ cân bằng của $Pf, Pg \colon PY \to PX$.
:::

::: proof
Theo @thm:etop-pare, $\mathcal{E}^{\mathrm{op}}$ tương đương với $\mathcal{E}^T$ cho đơn tử $T = P P^{\mathrm{op}}$ trên $\mathcal{E}$. Topos $\mathcal{E}$ có các giới hạn hữu hạn, và theo @lem:etop-algebra-limits $\mathcal{E}^T$ cũng vậy. Một tương đương bảo toàn các giới hạn (@thm:adj-adjoint-equivalence và @thm:adj-preserves-limits), nên $\mathcal{E}^{\mathrm{op}}$ có các giới hạn hữu hạn. Đó là các đối giới hạn hữu hạn của $\mathcal{E}$. Bộ đối cân bằng $q$ là một bộ cân bằng trong $\mathcal{E}^{\mathrm{op}}$. Hàm tử $P$ là một liên hợp phải, nên nó bảo toàn bộ cân bằng này.
:::

Ta được các đối giới hạn hữu hạn, và không hơn, vì ta chỉ dùng các giới hạn hữu hạn của $\mathcal{E}$. Điều này đúng như phải thế: $\mathsf{FinSet}$ là một topos, và nó không có các tổng vô hạn.

::: example ex:etop-coequalizer (Một bộ đối cân bằng từ các ảnh ngược)
Trong $\mathsf{FinSet}$, cho $Y = \{0, 1, 2, 3, 4\}$, $X = \{0, 1\}$, $f(0) = 0$, $f(1) = 1$, và $g(0) = 1$, $g(1) = 2$. Một tập $S \subseteq Y$ có $f^{-1}(S) = g^{-1}(S)$ khi $0 \in S \Leftrightarrow 1 \in S$ và $1 \in S \Leftrightarrow 2 \in S$. Vậy $S \cap \{0, 1, 2\}$ là rỗng hoặc là toàn bộ $\{0, 1, 2\}$, và có $2 \cdot 2^2 = 8$ tập như vậy. Theo hệ quả, chúng tạo thành $PQ$. Các phần tử khác rỗng cực tiểu của nó là $\{0, 1, 2\}$, $\{3\}$ và $\{4\}$, và đó là các lớp của bộ đối cân bằng $Q$, tập này có $3$ phần tử. Hàm dưới đây tìm $8$ tập và $3$ tập cực tiểu, và @fig:etop-colimit-dual cho thấy chúng.

```go file=examples/F10/finitetopos/sets.go region=coequalizer
// InverseImage returns f^{-1}(S) as a bit mask, for a function f given by
// its list of values and a set S given as a bit mask.
func InverseImage(f []int, S int) int {
    out := 0
    for x, y := range f {
        if S>>y&1 == 1 {
            out |= 1 << x
        }
    }
    return out
}

// EqualizerOfInverseImages returns the sets S ⊆ Y, with |Y| = ny, such that
// f^{-1}(S) = g^{-1}(S), and the nonempty ones that are minimal among them.
func EqualizerOfInverseImages(ny int, f, g []int) (eq, atoms []int) {
    for S := 0; S < 1<<ny; S++ {
        if InverseImage(f, S) == InverseImage(g, S) {
            eq = append(eq, S)
        }
    }
    for _, S := range eq {
        if S == 0 {
            continue
        }
        minimal := true
        for _, T := range eq {
            if T != 0 && T != S && T&^S == 0 {
                minimal = false
            }
        }
        if minimal {
            atoms = append(atoms, S)
        }
    }
    return eq, atoms
}
```
:::

::: figure fig:etop-colimit-dual {fig=f10-etop-colimit-dual width=0.9}
Bộ đối cân bằng của @ex:etop-coequalizer nhìn từ hai phía. Bên trái: các ánh xạ $f$ và $g$ từ hai điểm vào năm điểm, và ba lớp của bộ đối cân bằng $Q$. Bên phải: tám tập con $S$ của $Y$ có $f^{-1}(S) = g^{-1}(S)$, sắp thứ tự theo quan hệ bao hàm, và chúng tạo thành $PQ$. Chương trình kiểm tra rằng các tập này chính là tất cả các hợp của các lớp.
:::

::: example ex:etop-permutations (Một topos không có các tổng vô hạn)
Cho $\mathcal{P}$ là topos các tập hữu hạn có một hoán vị (@prop:etop-examples, phần 3). Cho $C_n$ là chu trình có $n$ điểm. Vật tập lũy thừa $P C_3$ là tập $8$ tập con của $C_3$, được hoán vị di chuyển. Tập rỗng và cả tập $C_3$ là cố định. Ba tập một điểm tạo thành một chu trình, và ba tập hai điểm cũng vậy. Vậy $P C_3$ có kiểu chu trình $1, 1, 3, 3$.

Họ $(C_n)_{n \geq 1}$ không có tổng trong $\mathcal{P}$. Cho $2$ là tập $\{0, 1\}$ với hoán vị đồng nhất. Một ánh xạ $C_n \to 2$ là hằng trên chu trình, nên có hai ánh xạ như vậy. Giả sử $S$ là một tổng của mọi $C_n$. Khi đó các ánh xạ $S \to 2$ sẽ là các họ ánh xạ $C_n \to 2$, và có vô hạn họ như vậy. Nhưng $S$ hữu hạn, nên nó có nhiều nhất $2^{|S|}$ ánh xạ đến $2$. Hàm `PowerPerm` trong `examples/F10/finitetopos` tính $P C_n$.
:::

::: check chk:etop-colimits
1. Trong các tập hợp, tính $\exists_m$ và $Pm$ cho phép bao hàm $m \colon \{1\} \to \{1, 2\}$, và kiểm tra $Pm \, \exists_m = 1$. Có $\exists_m Pm = 1$ không?
2. Cho một cặp phản xạ trong $\mathsf{Set}$ và bộ đối cân bằng của nó.
3. Trong chứng minh của @thm:etop-pare, vì sao $f$ và $g$ là các đơn cấu, và điều này được dùng ở đâu?
:::
