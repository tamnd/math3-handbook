---
title: "Xoay tam giác"
source: content/A10-homological-algebra/02-long-exact-sequences/06-lexh-rotation.md
source_hash: "a7a5aacb"
translator: agent
reviewed_by: ""
---

## Tam giác của một cấu xạ

Một cấu xạ phức $f\colon A \to B$ trong một phạm trù cộng tính cho dãy
$$ A \xrightarrow{\ f\ } B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] . $$ {#eq:lexh-triangle}
Ta gọi nó là *tam giác nón* của $f$. Trên đối đồng điều, nó là @eq:lexh-cone-long, trong đó không số hạng nào là đặc biệt. Bây giờ ta chỉ ra rằng điều này đúng cho chính các phức, trong $\mathsf{K}(\mathcal{A})$. Tam giác nón của $\iota\colon B \to \operatorname{cone}(f)$ có phức thứ ba là $\operatorname{cone}(\iota)$, chứa $B$ hai lần.

::: theorem thm:lexh-rotation (Phép xoay)
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù cộng tính, và cho $\iota\colon B \to \operatorname{cone}(f)$ như trong @eq:lexh-iota-pi. Cấu xạ
$$ \rho\colon \operatorname{cone}(\iota) \to A[1], \qquad \rho(b', a, b) = a , $$
là một tương đương đồng luân, với nghịch đảo $\sigma(a) = (-fa, a, 0)$. Hợp thành của $\operatorname{cone}(f) \to \operatorname{cone}(\iota)$ với $\rho$ là $\pi$, và hợp thành của $\sigma$ với $\operatorname{cone}(\iota) \to B[1]$ là $-f[1]$. Vậy tam giác nón của $\iota$ đẳng cấu trong $\mathsf{K}(\mathcal{A})$ với
$$ B \xrightarrow{\ \iota\ } \operatorname{cone}(f) \xrightarrow{\ \pi\ } A[1] \xrightarrow{\ -f[1]\ } B[1] . $$ {#eq:lexh-rotated}
:::

::: proof
Theo @eq:lexh-cone, $\operatorname{cone}(\iota)^i = B^{i+1} \oplus A^{i+1} \oplus B^i$ với
$$ d(b', a, b) = (-db',\ -da,\ b' + fa + db) . $$
Vậy $\rho d = -d\rho$, và $\rho$ là một cấu xạ đến $A[1]$. Với $\sigma$, ta tính $d\sigma(a) = (dfa,\ -da,\ -fa + fa) = (fda,\ -da,\ 0) = \sigma(-da)$, nên $\sigma$ là một cấu xạ từ $A[1]$. Ta có $\rho\sigma = 1$. Đặt $h(b', a, b) = (b, 0, 0)$. Khi đó
$$ \begin{aligned} (dh + hd)(b', a, b) &= (-db,\ 0,\ b) + (b' + fa + db,\ 0,\ 0) \\ &= (b' + fa,\ 0,\ b) = (1 - \sigma\rho)(b', a, b) . \end{aligned} $$
Cấu xạ $\operatorname{cone}(f) \to \operatorname{cone}(\iota)$ là $(a, b) \mapsto (0, a, b)$, và $\rho$ gửi phần tử này đến $a$. Cấu xạ $\operatorname{cone}(\iota) \to B[1]$ là $(b', a, b) \mapsto b'$, và nó gửi $\sigma(a)$ đến $-fa$.
:::

::: lean thm:lexh-rotation
:::

Dấu trừ là cần thiết: số hạng $b'$ trong vi phân phải triệt tiêu $fa$. @fig:lexh-rotation cho thấy ba lần xoay.

::: figure fig:lexh-rotation {fig=a10-lexh-rotation width=0.95}
Ba lần xoay của một tam giác nón. Mỗi lần xoay đi một bước sang phải. Cấu xạ cuối cùng mới là cấu xạ thứ nhất được dịch chuyển, với một dấu trừ. Sau ba lần xoay, ba vật trở lại, được dịch chuyển $1$ bước, và cả ba cấu xạ đã đổi dấu.
:::

Sau ba lần xoay, ta có tam giác
$$ A[1] \xrightarrow{-f[1]} B[1] \xrightarrow{-\iota[1]} \operatorname{cone}(f)[1] \xrightarrow{-\pi[1]} A[2] . $$
Điều này phù hợp với một phép tính trực tiếp: phức $\operatorname{cone}(-f[1])$ bằng $\operatorname{cone}(f)[1]$, vì cả hai có vi phân $(a, b) \mapsto (da,\ -fa - db)$. Chương 11 lấy các tính chất này làm tiên đề cho một phạm trù tam giác.

## Dãy khớp dài của các lớp đồng luân

Theo @thm:chcx-hom-cohomology, $H^n(C) = \operatorname{Hom}_{\mathsf{K}}(R, C[n])$ với một phức $C$ các $R$-môđun. Vậy kết quả tiếp theo chứa @eq:lexh-cone-long, và nó đúng trong mọi phạm trù cộng tính.

::: corollary cor:lexh-hom-sequence (Các lớp đồng luân và nón)
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù cộng tính $\mathcal{A}$, và cho $X$ là một phức. Viết $[X, Y]$ cho $\operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(X, Y)$. Các dãy nhóm abel
$$ \cdots \to [X, A[n]] \to [X, B[n]] \to [X, \operatorname{cone}(f)[n]] \to [X, A[n+1]] \to [X, B[n+1]] \to \cdots $$ {#eq:lexh-hom-out}
$$ \cdots \to [A[1], X[n]] \to [\operatorname{cone}(f), X[n]] \to [B, X[n]] \to [A, X[n]] \to [\operatorname{cone}(f), X[n+1]] \to \cdots $$ {#eq:lexh-hom-into}
là khớp. Các cấu xạ là phép hợp thành với các dịch chuyển của $f$, $\iota$ và $\pi$, sai khác dấu trong @eq:lexh-hom-into.
:::

::: proof
Với dãy thứ nhất, ta chỉ ra rằng $\operatorname{Hom}^\bullet(X, \operatorname{cone}(f))$ là nón của cấu xạ $f_*\colon \operatorname{Hom}^\bullet(X, A) \to \operatorname{Hom}^\bullet(X, B)$. Một phần tử bậc $n$ là một cặp $(u, v)$ với $u \in \operatorname{Hom}^{n+1}(X, A)$ và $v \in \operatorname{Hom}^n(X, B)$. Theo @eq:chcx-hom-complex, vi phân của nó là
$$ \bigl(-d_A u - (-1)^n u d_X,\ fu + d_B v - (-1)^n v d_X\bigr) = (-d(u),\ f_*u + d(v)) , $$
vì $d(u) = d_A u - (-1)^{n+1} u d_X$. Đây là @eq:lexh-cone. Bây giờ @prop:lexh-cone-sequence và @thm:chcx-hom-cohomology cho @eq:lexh-hom-out.

Với dãy thứ hai, hợp thành với $\pi$ và $\iota$. Dãy các phức
$$ 0 \to \operatorname{Hom}^\bullet(A[1], X) \to \operatorname{Hom}^\bullet(\operatorname{cone}(f), X) \to \operatorname{Hom}^\bullet(B, X) \to 0 $$
khớp ở từng bậc, vì $\operatorname{cone}(f)^i = A^{i+1} \oplus B^i$. Dãy khớp dài của nó chứa cấu xạ nối $[B, X[n]] \to [A[1], X[n+1]] = [A, X[n]]$. Một đối chu trình $v\colon B \to X$ bậc $n$ nâng lên $(0, v)$, có vi phân với thành phần $-(-1)^n vf$ trên $A[1]$. Vậy cấu xạ này là $v \mapsto (-1)^{n+1} vf$.
:::

::: lean cor:lexh-hom-sequence
:::

Trường hợp $n = 0$ của @eq:lexh-hom-into có một ý nghĩa trực tiếp: một cấu xạ $v\colon B \to X$ mở rộng được lên $\operatorname{cone}(f)$ đúng khi $vf$ đồng luân với $0$. Các mở rộng là các cặp $(s, v)$ với $vf = ds + sd$.

Hệ quả này biến @thm:lexh-cone-contractible thành một khẳng định về mọi $X$ cùng một lúc. Các nhóm $[X, \operatorname{cone}(f)[n]]$ là $0$ với mọi $X$ và $n$ đúng khi mọi $[X, A[n]] \to [X, B[n]]$ là song ánh. Theo bổ đề Yoneda, điều này nói rằng $f$ là một đẳng cấu trong $\mathsf{K}(\mathcal{A})$.

## Các dấu của chương này {#sec:lexh-signs}

Các hàng này nối tiếp bảng của @sec:chcx-signs.

| Đối tượng | Quy ước |
| --- | --- |
| Nón | $\operatorname{cone}(f)^i = A^{i+1} \oplus B^i$ và $d(a, b) = (-da,\ fa + db)$; $\iota(b) = (0, b)$ và $\pi(a, b) = a$ |
| Cấu xạ nối của một dãy khớp dài | $\delta[c] = [a]$ với $gb = c$ và $fa = db$, không có dấu; với dãy của một nón, nó là $H(f)$ |
| Tam giác của một dãy khớp ngắn | cấu xạ thứ ba là $\pi$ đi qua $\varphi^{-1}$, và nó là $-\delta$ trên đối đồng điều và $-\theta$ khi dãy chẻ ra ở từng bậc |
| Phép xoay | $(f, \iota, \pi)$ xoay thành $(\iota, \pi, -f[1])$ |

Mathlib và Weibel dùng các dấu khác, và @sec:lexh-other-books so sánh chúng.

::: check chk:lexh-rotation
1. Cho $A = 0$ trong @thm:lexh-rotation. Định lý nói gì?
2. Cho $f\colon \mathbb{Z} \to \mathbb{Z}$ là phép nhân với $n$, ở bậc $0$. Viết dãy khớp @eq:lexh-hom-out với $X = \mathbb{Z}$.
3. Chỉ ra từ @eq:lexh-hom-out rằng $\iota f$ đồng luân với $0$, và tìm đồng luân đó.
:::
