---
title: "Đại số Boole đầy đủ"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/08-stn-complete.md
source_hash: "1d776069"
translator: agent
reviewed_by: ""
---

Một đại số Boole là *đầy đủ* khi mỗi tập con $M$ có một cận trên nhỏ nhất $\bigvee M$. Khi đó $M$ cũng có một cận dưới lớn nhất, là phần bù của $\bigvee \{a' : a \in M\}$. Các tập lũy thừa là đầy đủ, còn $\operatorname{FC}(\mathbb{N})$ thì không (@sec:stn-opening). Trong $\mathbb{N}^*$, tập các số chẵn là mở, nhưng bao đóng của nó, tức là tập đó có thêm điểm $\infty$, không mở. Đây là bức tranh chung.

::: definition def:stn-extremally-disconnected (Không gian cực không liên thông) {lean="none: Mathlib has ExtremallyDisconnected at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
Một **không gian cực không liên thông** là một không gian tôpô trong đó bao đóng của mỗi tập mở là mở.
:::

::: proposition prop:stn-complete (Đại số đầy đủ) {lean="none: Mathlib has ExtremallyDisconnected and Stonean at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch03Stone.lean"}
Một đại số Boole $A$ là đầy đủ khi và chỉ khi không gian Stone $S(A)$ của nó là cực không liên thông.
:::

::: proof
Đặt $S = S(A)$, và ký hiệu bao đóng của $O$ là $\overline{O}$. Nhắc lại rằng $a \le b$ khi và chỉ khi $\widehat{a} \subseteq \widehat{b}$ (@thm:stn-stone-space).

Cho $A$ đầy đủ, cho $O$ mở, cho $M$ là tập các $a$ với $\widehat{a} \subseteq O$, và cho $s = \bigvee M$. Khi đó $O = \bigcup_{a \in M} \widehat{a} \subseteq \widehat{s}$, và $\widehat{s}$ đóng, nên $\overline{O} \subseteq \widehat{s}$. Giả sử $U \in \widehat{s} \setminus \overline{O}$. Có một tập cơ sở $\widehat{b}$ chứa $U$ và rời nhau với $O$, và ta có thể thay $b$ bằng $b \wedge s$. Khi đó $b \ne 0$ và $b \le s$. Với mỗi $a \in M$, ta có $\widehat{a} \cap \widehat{b} = \varnothing$, nên $a \le b'$. Do đó $s \le b'$, và $b = b \wedge s = 0$, điều này sai. Vậy $\overline{O} = \widehat{s}$, một tập mở.

Ngược lại, cho $S$ cực không liên thông và $M \subseteq A$. Tập $\overline{O}$ với $O = \bigcup_{a \in M} \widehat{a}$ vừa mở vừa đóng, nên $\overline{O} = \widehat{s}$ với ít nhất một $s$. Mỗi $a \in M$ thỏa mãn $\widehat{a} \subseteq \widehat{s}$, nên $a \le s$. Nếu $t \ge a$ với mọi $a \in M$, thì $O \subseteq \widehat{t}$, và $\widehat{t}$ đóng, nên $\widehat{s} \subseteq \widehat{t}$ và $s \le t$. Vậy $s = \bigvee M$.
:::

Không gian $\beta \mathbb{N}$ là cực không liên thông, vì $\mathcal{P}(\mathbb{N})$ đầy đủ. Tập Cantor thì không, như ví dụ tiếp theo chỉ ra.

::: example ex:stn-cantor-join (Một hội bị thiếu trong các tập vừa mở vừa đóng của tập Cantor)
Với $n \ge 1$, cho $P_n = C \cap [2 \cdot 3^{-n}, 3^{-n+1}]$, một mảnh mức $n$ (@ex:stn-cantor-clopen). Các mảnh này đôi một rời nhau, và $P_n \subseteq [0, 3^{-n+1}]$. Cho $M$ là tập các mảnh $P_n$ với $n$ lẻ. Ta chứng minh rằng $M$ không có hội trong $\operatorname{Clop} C$.

Cho $K$ là một cận trên vừa mở vừa đóng của $M$. Các điểm $3^{-n+1}$ với $n$ lẻ nằm trong $K$ và dần tới $0$. Vì $K$ đóng, $0 \in K$. Vì $K$ mở, nó chứa một mảnh $C \cap [0, 3^{-m}]$, nên nó chứa $P_n$ với mỗi $n > m$. Chọn một số chẵn $n > m$. Tập $K \setminus P_n$ vừa mở vừa đóng, và nó vẫn là một cận trên của $M$, vì $P_n$ rời nhau với mỗi thành viên của $M$. Tập này nhỏ hơn $K$. Vậy không có cận trên nào là nhỏ nhất, và $\operatorname{Clop} C$ không đầy đủ. Theo @prop:stn-complete và @thm:stn-recover, tập Cantor không là không gian cực không liên thông. Thật vậy, bao đóng của $\bigcup M$ có thêm điểm $0$, và bao đóng này không mở.
:::

## Tập mở chính quy

Mỗi không gian cho một đại số Boole đầy đủ. Với một tập mở $O$ của một không gian $X$, đặt $O^\perp = X \setminus \overline{O}$, tập mở lớn nhất rời nhau với $O$. Gọi $O$ là *mở chính quy* khi $O = O^{\perp\perp}$, tức là khi $O$ là phần trong của bao đóng của nó. Trong $\mathbb{R}$, tập $(0, 1) \cup (1, 2)$ là mở nhưng không mở chính quy, vì phần trong của bao đóng của nó là $(0, 2)$. Cho $\operatorname{RO}(X)$ là tập các tập mở chính quy.

::: proposition prop:stn-regular-open (Đại số các tập mở chính quy) {lean="none: Mathlib at commit fc4f59e577f has no algebra of regular open sets; the tie waits for Math3/A14/Ch03Stone.lean"}
Cho $X$ là một không gian tôpô. Khi đó $\operatorname{RO}(X)$, sắp thứ tự theo quan hệ bao hàm, là một đại số Boole đầy đủ. Giao của hai phần tử là $O \cap P$, hội của một họ là $(\bigcup_i O_i)^{\perp\perp}$, và phần bù của $O$ là $O^\perp$.
:::

::: proof
Cho $O$, $P$ và $W$ là các tập mở.

1. Nếu $O \subseteq P$ thì $P^\perp \subseteq O^\perp$, vì $\overline{O} \subseteq \overline{P}$.
2. Nếu $O \cap W = \varnothing$ thì $O \subseteq W^\perp$, vì một tập mở rời nhau với $W$ thì rời nhau với $\overline{W}$. Đặc biệt, $O \subseteq O^{\perp\perp}$.
3. $O^{\perp\perp\perp} = O^\perp$. Thật vậy, áp dụng (2) cho $O^\perp$ ta được $O^\perp \subseteq O^{\perp\perp\perp}$, và áp dụng (1) cho $O \subseteq O^{\perp\perp}$ ta được $O^{\perp\perp\perp} \subseteq O^\perp$. Vậy mỗi $O^{\perp\perp}$ là mở chính quy.
4. $(O \cup P)^\perp = O^\perp \cap P^\perp$, vì $\overline{O \cup P} = \overline{O} \cup \overline{P}$.
5. $O \cap W^{\perp\perp} \subseteq (O \cap W)^{\perp\perp}$. Thật vậy, tập mở $V = O \cap (O \cap W)^\perp$ rời nhau với $W$. Vậy $V \subseteq W^\perp$ theo (2), và $V \cap W^{\perp\perp} = \varnothing$. Do đó $O \cap W^{\perp\perp}$ rời nhau với $(O \cap W)^\perp$, và (2) cho khẳng định.
6. $(O \cap P)^{\perp\perp} = O^{\perp\perp} \cap P^{\perp\perp}$. Dùng (1) hai lần, vế trái nằm trong vế phải. Dùng (5) hai lần, rồi (1) và (3), ta có $O^{\perp\perp} \cap P^{\perp\perp} \subseteq (O^{\perp\perp} \cap P)^{\perp\perp} \subseteq (O \cap P)^{\perp\perp}$.

Với $O, P \in \operatorname{RO}(X)$, (6) cho $(O \cap P)^{\perp\perp} = O \cap P$, nên $O \cap P$ là mở chính quy. Cho $J = (\bigcup_i O_i)^{\perp\perp}$. Nó là mở chính quy theo (3), và nó chứa mỗi $O_i$ theo (2). Nếu $R \in \operatorname{RO}(X)$ chứa mỗi $O_i$, thì $J \subseteq R^{\perp\perp} = R$ theo (1). Vậy $J$ là hội, và $\operatorname{RO}(X)$ là một dàn đầy đủ với phần tử nhỏ nhất $\varnothing$ và phần tử lớn nhất $X$.

Tiếp theo, $O^\perp$ là mở chính quy theo (3), $O \cap O^\perp = \varnothing$, và theo (4), $O \vee O^\perp = (O \cup O^\perp)^{\perp\perp} = (O^\perp \cap O^{\perp\perp})^\perp = \varnothing^\perp = X$. Vậy $O^\perp$ là một phần bù của $O$.

Về tính phân phối, cho $O, P, Q \in \operatorname{RO}(X)$. Khi đó (5) với $W = P \cup Q$ cho
$$ O \cap (P \vee Q) \subseteq ((O \cap P) \cup (O \cap Q))^{\perp\perp} = (O \cap P) \vee (O \cap Q) . $$
Bao hàm ngược lại đúng trong mỗi dàn. Theo @sec:stn-recall, một dàn phân phối có phần bù là một đại số Boole.
:::

Hội trong $\operatorname{RO}(X)$ không phải là hợp, và phần bù không phải là phần bù tập hợp. Với một đại số Boole $A$, đại số $\operatorname{RO}(S(A))$ là đầy đủ, và @exr:stn-completion chỉ ra rằng nó chứa một bản sao của $A$.

## Không gian xạ ảnh

Một không gian Hausdorff compact $P$ là *xạ ảnh* khi nó có tính chất nâng sau. Với mỗi toàn ánh liên tục $f \colon X \to Y$ giữa hai không gian Hausdorff compact và mỗi ánh xạ liên tục $g \colon P \to Y$, có một ánh xạ liên tục $k \colon P \to X$ với $f \circ k = g$.

::: theorem thm:stn-gleason (Định lý Gleason) {lean="none: Mathlib has CompHaus.Gleason at commit fc4f59e577f; the tie waits for Math3/A14/Ch03Stone.lean"}
Một không gian Hausdorff compact là xạ ảnh khi và chỉ khi nó cực không liên thông.
:::

Cuốn sách này không chứng minh định lý. Mathlib chứng minh nó với tên `CompHaus.Gleason` và `CompactT2.projective_iff_extremallyDisconnected` [@mathlib2026]. Phần chú thích (docstring) của `CompactT2.ExtremallyDisconnected.projective`, định lý chứng minh rằng các không gian cực không liên thông là xạ ảnh, dẫn Định lý 2.5 trong bài báo năm 1958 của Gleason. Mathlib cũng chứng minh, với tên `StoneCech.projective`, rằng $\beta D$ là xạ ảnh với mỗi không gian rời rạc $D$. Mathlib gọi các không gian Hausdorff compact cực không liên thông là *Stonean*, và chúng lập thành phạm trù `Stonean` của Mathlib. Theo @prop:stn-complete và @exr:stn-ed-zero-dim, các không gian này chính là các không gian Stone của các đại số Boole đầy đủ.

::: check chk:stn-complete

1. Những tập con nào của một không gian rời rạc là mở chính quy?
2. Tìm $(0, 1)^\perp$ và $((0, 1) \cup (1, 2))^{\perp\perp}$ trong $\mathbb{R}$.
:::
