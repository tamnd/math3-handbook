---
title: "Các hàm tử đồng điều"
source: content/A10-homological-algebra/11-triangulated-categories/04-tria-homological.md
source_hash: "a92811ad"
translator: agent
reviewed_by: ""
---

## Hai loại hàm tử

::: definition def:tria-homological (Hàm tử đồng điều và hàm tử tam giác)
Cho $\mathcal{T}$ và $\mathcal{T}'$ là các phạm trù tam giác.

1. Một hàm tử cộng tính $H$ từ $\mathcal{T}$ đến một phạm trù abel là một **hàm tử đồng điều** nếu $H(X) \to H(Y) \to H(Z)$ là khớp với mỗi tam giác phân biệt $X \to Y \to Z \to X[1]$.
2. Một **hàm tử tam giác** là một hàm tử cộng tính $F\colon \mathcal{T} \to \mathcal{T}'$ với một đẳng cấu tự nhiên $\varphi_X\colon F(X[1]) \to F(X)[1]$, sao cho $(Fu,\ Fv,\ \varphi_X \circ Fw)$ là phân biệt với mỗi tam giác phân biệt $(u, v, w)$.
:::

::: lean def:tria-homological
:::

Theo TR2, một hàm tử đồng điều cho một dãy khớp dài
$$ \cdots \to H(X[n]) \to H(Y[n]) \to H(Z[n]) \to H(X[n+1]) \to \cdots . $$ {#eq:tria-homological}
Các hàm tử $\operatorname{Hom}(W, -)$ là hàm tử đồng điều theo @prop:tria-long-exact. Với một phạm trù abel $\mathcal{A}$, hàm tử $H^0$ trên $\mathsf{K}(\mathcal{A})$ là hàm tử đồng điều theo @prop:lexh-cone-sequence, và $H^0(C[n]) = H^n(C)$. Một hàm tử cộng tính $F\colon \mathcal{A} \to \mathcal{B}$ cho một hàm tử tam giác $\mathsf{K}(\mathcal{A}) \to \mathsf{K}(\mathcal{B})$ với $\varphi = 1$, vì nó gửi các nón đến các nón. Nó không cần là khớp.

## Các hàm tử liên hợp

Giữa các phạm trù abel, một liên hợp phải của một hàm tử khớp chỉ là khớp trái. Giữa các phạm trù tam giác, ta không mất gì.

::: theorem thm:tria-adjoint (Các hàm tử liên hợp là tam giác)
Cho $F\colon \mathcal{S} \to \mathcal{T}$ là một hàm tử tam giác với một liên hợp phải $G$. Khi đó $G$ là một hàm tử tam giác, với các đẳng cấu tự nhiên $\psi_T\colon G(T[1]) \to G(T)[1]$. Điều tương tự đúng với một liên hợp trái.
:::

::: proof
$G$ là cộng tính, vì các song ánh của phép liên hợp phù hợp với các tổng. Viết $h^\flat\colon S \to GT$ cho chuyển vị của $h\colon FS \to T$, và $\varepsilon_T\colon FGT \to T$ cho đối đơn vị (@def:adj-unit-counit).

*Phép dịch chuyển.* Cho $\chi_T\colon G(T)[1] \to G(T[1])$ là chuyển vị của $\varepsilon_T[1] \circ \varphi_{GT}\colon F(G(T)[1]) \to T[1]$. Nó là tự nhiên theo $T$. Với $h\colon FS \to T$, chuyển vị của $h[1] \circ \varphi_S\colon F(S[1]) \to T[1]$ là $\chi_T \circ h^\flat[1]$, vì
$$ \varepsilon_T[1] \circ \varphi_{GT} \circ F(h^\flat[1]) = \bigl(\varepsilon_T \circ F(h^\flat)\bigr)[1] \circ \varphi_S = h[1] \circ \varphi_S . $$
Vậy phép hợp thành với $\chi_T$ là song ánh
$$ \operatorname{Hom}(S[1], G(T)[1]) \cong \operatorname{Hom}(FS, T) \cong \operatorname{Hom}(F(S[1]), T[1]) \cong \operatorname{Hom}(S[1], G(T[1])) . $$
Mọi vật của $\mathcal{S}$ là một $S[1]$. Vậy $\chi_T$ là một đẳng cấu, và ta đặt $\psi_T = \chi_T^{-1}$.

*Các tam giác.* Cho $X \xrightarrow{u} Y \xrightarrow{v} Z \xrightarrow{w} X[1]$ là phân biệt trong $\mathcal{T}$. Chọn một tam giác phân biệt
$$ GX \xrightarrow{\ Gu\ } GY \xrightarrow{\ v'\ } C \xrightarrow{\ w'\ } G(X)[1] . $$
$F$ gửi nó đến một tam giác phân biệt trong $\mathcal{T}$. Vì $\varepsilon_Y F(Gu) = u\varepsilon_X$, TR3 cho một $c\colon FC \to Z$ với
$$ c\,F(v') = v\varepsilon_Y, \qquad wc = \varepsilon_X[1]\,\varphi_{GX}\,F(w') . $$ {#eq:tria-adjoint}
Ta lấy các chuyển vị. Phương trình thứ nhất trở thành $c^\flat v' = Gv$. Trong phương trình thứ hai, vế trái trở thành $G(w)c^\flat$ và vế phải trở thành $\chi_X w'$. Vậy $\psi_X G(w) c^\flat = w'$, và $(1, 1, c^\flat)$ là một cấu xạ của các tam giác
$$ (Gu, v', w') \longrightarrow (Gu,\ Gv,\ \psi_X G(w)) . $$

Ta chỉ ra rằng $c^\flat$ là một đẳng cấu. Áp dụng $\operatorname{Hom}(S, -)$. Tam giác thứ nhất cho một dãy khớp. Theo phép liên hợp và $\psi$, tam giác thứ hai cho dãy @eq:tria-hom-out với $W = FS$ và tam giác $(u, v, w)$. Dãy này cũng khớp. Theo bổ đề năm, $\operatorname{Hom}(S, c^\flat)$ là song ánh với mỗi $S$, nên $c^\flat$ là một đẳng cấu. Theo TR1, tam giác thứ hai là phân biệt.

Phạm trù đối của một phạm trù tam giác là tam giác, với phép dịch chuyển ngược. Vậy khẳng định cho một liên hợp trái suy ra được.
:::

::: lean thm:tria-adjoint
:::

## Các vật compact

::: definition def:tria-compact (Vật compact và vật sinh) {lean="none: Mathlib không có các vật compact của một phạm trù tam giác"}
Cho $\mathcal{T}$ là một phạm trù tam giác có mọi đối tích. Một vật $C$ là một **vật compact** nếu ánh xạ
$$ \bigoplus_i \operatorname{Hom}(C, X_i) \to \operatorname{Hom}\Bigl(C, \bigoplus_i X_i\Bigr) $$
là song ánh với mỗi họ $(X_i)$. Một tập $\mathcal{G}$ các vật *sinh ra* $\mathcal{T}$ nếu $X = 0$ là vật duy nhất với $\operatorname{Hom}(G, X[n]) = 0$ với mọi $G \in \mathcal{G}$ và mọi $n$.
:::

Trong $\mathsf{K}(\mathsf{Ab})$, ta có $\operatorname{Hom}(\mathbb{Z}, X[n]) = H^n(X)$, và đối đồng điều giao hoán với các tổng trực tiếp. Vậy $\mathbb{Z}$ là một vật compact. Nó không sinh ra $\mathsf{K}(\mathsf{Ab})$: phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2$ là acyclic, nhưng không co rút được. Chương 12 làm cho mọi phức acyclic trở thành không, và khi đó $\mathbb{Z}$ sinh ra phạm trù.

## Nhóm của một phạm trù tam giác

::: definition def:tria-k0 (Nhóm Grothendieck) {lean="none: Mathlib không có nhóm Grothendieck của một phạm trù tam giác"}
Cho $\mathcal{T}$ là một phạm trù tam giác có các lớp đẳng cấu lập thành một tập. *Nhóm Grothendieck* $K_0(\mathcal{T})$ là nhóm abel với một phần tử sinh $[X]$ cho mỗi lớp đẳng cấu và một quan hệ $[Y] = [X] + [Z]$ cho mỗi tam giác phân biệt $X \to Y \to Z \to X[1]$.
:::

Tam giác của $1_X$ cho $[0] = 0$. Tam giác $X \to 0 \to X[1] \to X[1]$ cho $[X[1]] = -[X]$.

::: example ex:tria-k0 (Các phức bị chặn của các nhóm abel tự do)
Cho $\mathcal{T}$ là $\mathsf{K}^b$ của phạm trù các nhóm abel tự do hữu hạn sinh. Khi đó $K_0(\mathcal{T}) \cong \mathbb{Z}$, qua đặc trưng Euler $\chi(C) = \sum_i (-1)^i \operatorname{rank} C^i$.

Số $\chi(C)$ cũng là tổng đan dấu của các hạng của các $H^i(C)$, nên nó chỉ phụ thuộc vào lớp đẳng cấu. Theo @eq:lexh-cone, $\chi(\operatorname{cone}(f)) = \chi(B) - \chi(A)$. Vậy $\chi$ là một đồng cấu $K_0(\mathcal{T}) \to \mathbb{Z}$, và nó gửi $[\mathbb{Z}]$ đến $1$. Còn phải chỉ ra rằng $[\mathbb{Z}]$ sinh ra nhóm. Cho $n$ là bậc cuối cùng với $C^n \neq 0$. Các số hạng $C^i$ với $i < n$ lập thành một phức $C'$, và $C^n[-n] \to C \to C'$ là một dãy chẻ ra ở từng bậc. Theo @thm:lexh-split-cone, nó cho một tam giác phân biệt. Vậy $[C] = [C'] + (-1)^n [C^n]$, và $[C] = \chi(C)[\mathbb{Z}]$ theo quy nạp.
:::

Ta cần một điều kiện nào đó về cỡ. Nếu $\mathcal{T}$ có các đối tích đếm được, thì $X^{(\mathbb{N})} \cong X \oplus X^{(\mathbb{N})}$ cho $[X] = 0$ với mỗi $X$.

::: check chk:tria-homological
1. Cho $F\colon \mathcal{T} \to \mathcal{T}'$ là một hàm tử tam giác. Chỉ ra rằng các vật $X$ với $F(X) = 0$ chứa vật thứ ba của một tam giác nếu chúng chứa hai vật còn lại.
2. Một nhóm abel tự do hữu hạn sinh ở bậc $0$ có là một vật compact của $\mathsf{K}(\mathsf{Ab})$ không? $\mathbb{Z}^{(\mathbb{N})}$ có là vật compact không?
3. Tính lớp của $P_6$ trong $K_0$ của @ex:tria-k0. Ta có $P_6 \cong 0$ không?
:::
