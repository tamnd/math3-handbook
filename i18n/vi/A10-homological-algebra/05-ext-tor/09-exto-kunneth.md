---
title: "Hệ số phổ dụng và Künneth"
source: content/A10-homological-algebra/05-ext-tor/09-exto-kunneth.md
source_hash: "a2c7d44a"
translator: agent
reviewed_by: ""
---

## Đối đồng điều của một tích tensor

Cho $R$ là một miền iđêan chính, và cho $C$ và $D$ là các phức các $R$-môđun. $H(C)$ và $H(D)$ có xác định $H(C \otimes_R D)$ không? Nếu $R$ là một trường, thì $H^n(C \otimes D) \cong \bigoplus_{p+q=n} H^p(C) \otimes H^q(D)$. Nói chung Tor cho một số hạng thứ hai, và không có gì thêm, vì $\operatorname{Tor}_i$ là $0$ với $i \geq 2$.

::: theorem thm:exto-kunneth (Định lý Künneth cho phức) {lean="none: phát biểu dùng tích tenxơ của các phức, mà Mathlib không có"}
Cho $C$ là một phức các môđun phẳng trên một miền iđêan chính $R$, và $D$ là một phức các $R$-môđun. Với mỗi $n$ có một dãy khớp tự nhiên
$$ 0 \to \bigoplus_{p+q=n} H^p(C) \otimes_R H^q(D) \to H^n(C \otimes_R D) \to \bigoplus_{p+q=n+1} \operatorname{Tor}_1^R(H^p(C), H^q(D)) \to 0 . $$ {#eq:exto-kunneth}
Nó chẻ ra khi mọi môđun $C^p$ và $D^q$ là xạ ảnh. Đây là **định lý Künneth cho phức**.
:::

::: proof
Cho $Z^p \subseteq C^p$ là các đối chu trình và $B^p$ là các đối bờ. Các môđun con của các môđun phẳng trên $R$ là không xoắn, nên chúng phẳng (@thm:injf-flat-torsion-free). Cho $Z$ và $B$ là các phức với các môđun này và với các vi phân bằng không. Sai khác dấu của $d$ trên $B[1]$, vốn là $0$, vi phân của $C$ cho một dãy khớp các phức
$$ 0 \to Z \to C \xrightarrow{\ d\ } B[1] \to 0 . $$ {#eq:exto-zb}
Các môđun $B^{p+1}$ là phẳng, nên dãy vẫn khớp sau $- \otimes_R D$. Các môđun $Z^p$ là phẳng và $Z$ có các vi phân bằng không, nên $H^n(Z \otimes_R D) = \bigoplus_{p+q=n} Z^p \otimes_R H^q(D)$, và theo cùng cách $H^n(B[1] \otimes_R D) = \bigoplus_{p+q=n+1} B^p \otimes_R H^q(D)$.

Ánh xạ nối $H^n(B[1] \otimes_R D) \to H^{n+1}(Z \otimes_R D)$ được cảm sinh bởi các phép nhúng $B^p \to Z^p$. Thật vậy, cho $b = dc \in B^p$ và cho $z \in D^q$ là một đối chu trình. Khi đó $c \otimes z$ nâng $b \otimes z$, và $d(c \otimes z) = dc \otimes z = b \otimes z$.

Dãy $0 \to B^p \to Z^p \to H^p(C) \to 0$ là một giải thức phẳng của $H^p(C)$. Vậy $B^p \otimes_R H^q(D) \to Z^p \otimes_R H^q(D)$ có đối hạt nhân $H^p(C) \otimes_R H^q(D)$ và hạt nhân $\operatorname{Tor}_1^R(H^p(C), H^q(D))$ (@thm:exto-tor-balance). Dãy khớp dài nói rằng $H^n(C \otimes_R D)$ là một mở rộng của hạt nhân của ánh xạ nối ở bậc $n$ bởi đối hạt nhân của ánh xạ nối ở bậc $n - 1$. Đây là @eq:exto-kunneth. Mọi bước là tự nhiên theo $C$ và $D$.

*Việc chẻ ra.* Cho mọi $C^p$ là xạ ảnh. Khi đó $B^{p+1}$ là xạ ảnh (@cor:exto-pid), nên $C^p = Z^p \oplus L^p$ với một môđun con $L^p$. Định nghĩa $\rho\colon C \to H(C)$ là phép chiếu đến $Z^p$ rồi đến $Z^p \to H^p(C)$, trong đó $H(C)$ có các vi phân bằng không. Khi đó $\rho d = 0$, nên $\rho$ là một cấu xạ của các phức, và nó cảm sinh đồng nhất trên đối đồng điều. Lấy $\rho'\colon D \to H(D)$ theo cùng cách. Khi đó $\rho \otimes \rho'$ cảm sinh một ánh xạ $H^n(C \otimes_R D) \to \bigoplus H^p(C) \otimes_R H^q(D)$ làm ánh xạ thứ nhất chẻ ra.
:::

Với các chỉ số đồng điều, số hạng Tor của $H_n(C \otimes_R D)$ có $p + q = n - 1$ (@fig:exto-kunneth).

::: figure fig:exto-kunneth {fig=a10-exto-kunneth width=0.95}
Hai tổng trong định lý Künneth cho đồng điều, với $C = D$ là phức của mặt phẳng xạ ảnh. Một chấm tại $(p, q)$ là tích tensor của $H_p$ và $H_q$, và nó được tính cho $n = p + q$. Một vòng có màu là $\operatorname{Tor}_1$ của chúng, và nó được tính cho $n = p + q + 1$.
:::

::: example ex:exto-projective-planes (Hai mặt phẳng xạ ảnh)
Cho $C$ là phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{0} \mathbb{Z}$ ở các bậc đồng điều $2, 1, 0$. Nó tính đồng điều của mặt phẳng xạ ảnh thực: $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ và $H_2 = 0$. Trong @fig:exto-kunneth ta đọc
$$ H_0(C \otimes C) = \mathbb{Z}, \quad H_1 = (\mathbb{Z}/2)^2, \quad H_2 = \mathbb{Z}/2, \quad H_3 = \operatorname{Tor}_1(\mathbb{Z}/2, \mathbb{Z}/2) = \mathbb{Z}/2, \quad H_4 = 0 . $$
Tích tensor của $H(C)$ với chính nó không thấy $H_3$.
:::

## Hệ số phổ dụng

::: theorem thm:exto-universal-coefficients (Hệ số phổ dụng) {lean="none: phát biểu dùng tích tenxơ của các phức, mà Mathlib không có"}
Cho $R$ là một miền iđêan chính, $M$ là một $R$-môđun và $C$ là một phức các $R$-môđun xạ ảnh. Với mỗi $n$ có các dãy khớp, tự nhiên theo $C$ và $M$,
$$ 0 \to H_n(C) \otimes_R M \to H_n(C \otimes_R M) \to \operatorname{Tor}_1^R(H_{n-1}(C), M) \to 0 , $$ {#eq:exto-uct-homology}
$$ 0 \to \operatorname{Ext}_R^1(H_{n-1}(C), M) \to H^n(\operatorname{Hom}^\bullet(C, M)) \to \operatorname{Hom}_R(H_n(C), M) \to 0 . $$ {#eq:exto-uct-cohomology}
Cả hai chẻ ra. Đây là **định lý hệ số phổ dụng cho phức**.
:::

::: proof
Dãy thứ nhất là @eq:exto-kunneth với $D = M$ ở bậc $0$. Ánh xạ $\rho \otimes 1$ của chứng minh vừa rồi làm nó chẻ ra, kể cả khi $M$ không là xạ ảnh.

Với dãy thứ hai, viết $C_n$, $Z_n$ và $B_n$ cho các môđun, các chu trình và các bờ ở bậc đồng điều $n$. Tất cả là xạ ảnh, nên @eq:exto-zb chẻ ra ở từng bậc. Hàm tử $\operatorname{Hom}(-, M)$ cho một dãy khớp các phức với các số hạng
$$ 0 \to \operatorname{Hom}(B_{n-1}, M) \to \operatorname{Hom}(C_n, M) \to \operatorname{Hom}(Z_n, M) \to 0 , $$
và các phức ở ngoài có các vi phân bằng không. Sai khác một dấu, ánh xạ nối $\operatorname{Hom}(Z_n, M) \to \operatorname{Hom}(B_n, M)$ là phép hạn chế: mở rộng $f\colon Z_n \to M$ lên $C_n$ và hợp thành với $d$. Theo giải thức xạ ảnh $0 \to B_n \to Z_n \to H_n(C) \to 0$, hạt nhân của nó là $\operatorname{Hom}(H_n(C), M)$ và đối hạt nhân của nó là $\operatorname{Ext}_R^1(H_n(C), M)$. Dãy khớp dài cho @eq:exto-uct-cohomology. Hợp thành với $\rho$ gửi $\operatorname{Hom}(H_n(C), M)$ đến các lớp trong $H^n(\operatorname{Hom}^\bullet(C, M))$ và làm ánh xạ thứ hai chẻ ra.
:::

Với $M = \mathbb{Z}/m$ và $R = \mathbb{Z}$ dãy @eq:exto-uct-homology là @eq:lexh-bockstein của @sec:lexh-bockstein. Định lý thêm rằng nó chẻ ra.

::: example ex:exto-not-natural (Các phép chẻ không tự nhiên)
Cho $C$ là phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc đồng điều $1$ và $0$, và cho $C'$ là $\mathbb{Z}$ ở bậc $1$. Đồng nhất ở bậc $1$ là một cấu xạ $f\colon C \to C'$. Ta có $H_1(C) = 0$ và $H_0(C') = 0$, nên $f$ là $0$ trên đồng điều. Nhưng $H_1(C \otimes \mathbb{Z}/2) \to H_1(C' \otimes \mathbb{Z}/2)$ là đồng nhất của $\mathbb{Z}/2$. Với một phép chẻ tự nhiên, $f \otimes \mathbb{Z}/2$ sẽ tác động lên hai hạng tử bằng các ánh xạ mà $f$ cảm sinh trên đồng điều, và do đó nó sẽ là $0$.
:::

Vậy các nhóm đồng điều của $C$ xác định các nhóm với hệ số, nhưng các ánh xạ trên đồng điều không xác định các ánh xạ với hệ số.

::: check chk:exto-kunneth
1. Cho $C$ là phức của mặt phẳng xạ ảnh. Tìm $H_n(C \otimes \mathbb{Z}/2)$ và $H^n(\operatorname{Hom}^\bullet(C, \mathbb{Z}))$ với mọi $n$.
2. Cho $C$ và $D$ là các phức các nhóm abel tự do với $H(C) = \mathbb{Z}/3$ và $H(D) = \mathbb{Z}/5$, mỗi nhóm ở một bậc. Tìm $H(C \otimes D)$.
3. Chứng minh dùng giả thiết $R$ là một miền iđêan chính ở đâu?
:::
