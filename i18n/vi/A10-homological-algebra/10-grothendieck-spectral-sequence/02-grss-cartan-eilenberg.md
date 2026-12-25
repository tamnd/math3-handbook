---
title: "Giải một phức hai lần"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/02-grss-cartan-eilenberg.md
source_hash: "b5825612"
translator: agent
reviewed_by: ""
---

Cho $F$ và $G$ là hai hàm tử mà ta áp dụng lần lượt. Các hàm tử dẫn xuất của $F$ tại $A$ là đối đồng điều của một phức $F(I)$. Khi đó hàm tử thứ hai phải được áp dụng vào một phức, chứ không phải vào một vật. Vậy trước hết ta mở rộng các hàm tử dẫn xuất lên các phức. Trong mục này $\mathcal{A}$ và $\mathcal{B}$ là các phạm trù abel, $\mathcal{A}$ có đủ vật nội xạ, $F\colon \mathcal{A} \to \mathcal{B}$ là cộng tính, và các phức bị chặn dưới.

## Các hàm tử dẫn xuất của một phức

Theo @thm:resl-complex-injective, có một tựa đẳng cấu $u\colon C \to I$ đến một phức các vật nội xạ bị chặn dưới.

::: definition def:grss-hyperderived (Hàm tử siêu dẫn xuất) {lean="none: Mathlib không có các hàm tử siêu dẫn xuất"}
**Hàm tử siêu dẫn xuất** bậc $n$ của $F$ tại một phức $C$ là $R^nF(C) = H^n(F(I))$, trong đó $C \to I$ là một tựa đẳng cấu đến một phức $I$ các vật nội xạ bị chặn dưới.
:::

Cho $u'\colon C' \to I'$ là một tựa đẳng cấu thứ hai như vậy, và cho $f\colon C \to C'$ là một cấu xạ. Theo @prop:resl-qis-hom, có một cấu xạ $\varphi\colon I \to I'$ với $\varphi u \simeq u'f$, và nó là duy nhất sai khác đồng luân. Vậy $R^nF(f) = H^n(F(\varphi))$ được định nghĩa tốt, và $R^nF$ là một hàm tử. Với $f = 1$ nó là một đẳng cấu, nên $R^nF(C)$ không phụ thuộc vào $I$. Nếu $f$ là một tựa đẳng cấu, thì $\varphi$ cũng vậy. Theo @thm:resl-injective-qis, khi đó $\varphi$ là một tương đương đồng luân, và $R^nF(f)$ là một đẳng cấu. Nếu $C$ là một vật $A$ ở bậc $0$, thì $R^nF(C) = R^nF(A)$. Trong Chương 13, chính phức $F(I)$ sẽ là hàm tử dẫn xuất.

## Một giải thức của mọi mảnh

Để tính $R^nF(C)$, ta muốn một giải thức $I$ cũng chứa các giải thức của đối đồng điều của $C$. Ta viết $B^p$, $Z^p$ và $H^p$ cho các đối bờ, các đối chu trình và đối đồng điều của $C$.

::: definition def:grss-cartan-eilenberg (Giải thức Cartan-Eilenberg) {lean="none: Mathlib không có các giải thức Cartan Eilenberg"}
Một **giải thức Cartan-Eilenberg** của $C$ là một phức kép $I$ gồm các vật nội xạ sao cho $I^{p,q} = 0$ nếu $q < 0$ hoặc $C^p = 0$, cùng với một cấu xạ phức $\eta\colon C \to I^{\bullet,0}$ sao cho $d_{II}\eta = 0$. Với mỗi $p$, các đối bờ, các đối chu trình và đối đồng điều của các hàng của $I$ tại vị trí $p$ tạo thành các phức theo hướng $q$. Ta yêu cầu rằng ba phức này, và cột $I^{p,\bullet}$, là các giải thức nội xạ của $B^p$, $Z^p$, $H^p$ và $C^p$ qua các ánh xạ mà $\eta$ cảm sinh.
:::

::: theorem thm:grss-cartan-eilenberg (Giải thức Cartan-Eilenberg tồn tại) {lean="none: phát biểu dùng các giải thức Cartan Eilenberg, mà Mathlib không có"}
1. Mọi phức $C$ bị chặn dưới đều có một giải thức Cartan-Eilenberg $I$.
2. Ánh xạ $\eta\colon C \to \operatorname{Tot}(I)$ là một tựa đẳng cấu. Vậy $R^nF(C) \cong H^n(\operatorname{Tot}(F(I)))$.
3. Cho $I'$ là một giải thức Cartan-Eilenberg của $C'$. Mọi cấu xạ $C \to C'$ đều mở rộng được thành một cấu xạ phức kép $I \to I'$.
:::

::: proof
*Phần 1.* Chọn các giải thức nội xạ $J_B^p$ của $B^p$ và $J_H^p$ của $H^p$, và lấy $0$ cho vật $0$. Theo @thm:resl-horseshoe, các dãy khớp
$$ 0 \to B^p \to Z^p \to H^p \to 0 , \qquad 0 \to Z^p \to C^p \to B^{p+1} \to 0 $$ {#eq:grss-pieces}
có các giải thức nội xạ $0 \to J_B^p \to J_Z^p \to J_H^p \to 0$ và $0 \to J_Z^p \to I^{p,\bullet} \to J_B^{p+1} \to 0$. Cho $d_I$ là hợp thành
$$ I^{p,\bullet} \to J_B^{p+1} \to J_Z^{p+1} \to I^{p+1,\bullet} . $$ {#eq:grss-horizontal}
Tất cả các ánh xạ này là các cấu xạ phức, nên $d_I$ giao hoán với $d_{II}$. Hợp thành $J_Z^{p+1} \to I^{p+1,\bullet} \to J_B^{p+2}$ bằng $0$, nên $d_I^2 = 0$. Ánh xạ đầu tiên trong @eq:grss-horizontal là toàn cấu và các ánh xạ khác là đơn cấu. Vậy các đối chu trình của một hàng là $J_Z^{p,q}$, các đối bờ tại $p + 1$ là $J_B^{p+1,q}$, và đối đồng điều là $J_H^{p,q}$. Các ánh xạ bổ sung $\eta$ khớp với nhau thành một cấu xạ $C \to I^{\bullet,0}$.

*Phần 2.* Xem $C$ như một phức kép nằm trong hàng $q = 0$. Cấu xạ $\eta$ là một tựa đẳng cấu trên mọi cột. Theo @cor:chcx-rows-qis, $C \to \operatorname{Tot}(I)$ là một tựa đẳng cấu. Các vật của $\operatorname{Tot}(I)$ là các tổng hữu hạn của các vật nội xạ, nên @def:grss-hyperderived áp dụng được cho nó. Một hàm tử cộng tính giao hoán với các tổng hữu hạn, nên $F(\operatorname{Tot}(I)) = \operatorname{Tot}(F(I))$.

*Phần 3.* Trước hết cho $f$ là một cấu xạ từ một dãy khớp $0 \to A' \to A \to A'' \to 0$ đến một dãy khớp thứ hai $0 \to D' \to D \to D'' \to 0$. Cho $0 \to J' \to J \to J'' \to 0$ và $0 \to K' \to K \to K'' \to 0$ là các dãy khớp gồm các giải thức nội xạ của chúng, và cho $\varphi'\colon J' \to K'$ là một phép nâng của $f'$. Ta khẳng định rằng $\varphi'$ mở rộng được thành một phép nâng $\varphi\colon J \to K$ của $f$. Tổng $A + J'$ bên trong $J$ là một phức con, và $A \cap J' = A'$. Vậy $f$ và $\varphi'$ xác định một cấu xạ $g\colon A + J' \to K$. Thương $J/(A + J') = J''/A''$ là acyclic, nên $A + J' \to J$ là một tựa đẳng cấu. Theo @prop:resl-qis-hom, có $\varphi_0\colon J \to K$ mà hạn chế về $A + J'$ là $g + ds + sd$ với một $s$ nào đó. Vì $K$ gồm các vật nội xạ, $s$ mở rộng được lên $J$, và $\varphi = \varphi_0 - ds - sd$ là cấu xạ mà ta muốn.

Bây giờ đi qua các dãy @eq:grss-pieces từ trái sang phải, và bắt đầu ở nơi cả hai phức bằng $0$. Một phép nâng trên $J_B^p$ mở rộng được lên $J_Z^p$, rồi lên $I^{p,\bullet}$, và phép nâng này cảm sinh một phép nâng trên $J_B^{p+1}$. Theo cách xây dựng, các phép nâng giao hoán với @eq:grss-horizontal.
:::

@fig:grss-resolution cho thấy các mảnh. Một dãy khớp gồm các vật nội xạ thì chẻ ra. Vậy $I^{p,q}$ là tổng của các vật nội xạ $J_B^{p,q}$, $J_H^{p,q}$ và $J_B^{p+1,q}$, và $d_I$ là ánh xạ đồng nhất từ mảnh cuối đến mảnh đầu của vật tiếp theo.

::: figure fig:grss-resolution {fig=a10-grss-resolution width=0.95}
Một hàng của một giải thức Cartan-Eilenberg. Mỗi hộp là một vật $I^{p,q}$ với ba mảnh của nó. Vi phân $d_I$ đưa mảnh trên của một hộp đến mảnh dưới của hộp tiếp theo. Các mảnh giữa là đối đồng điều của hàng.
:::

## Hai dãy phổ

::: theorem thm:grss-hyperderived (Hai dãy phổ của một phức) {lean="none: phát biểu dùng các hàm tử siêu dẫn xuất, mà Mathlib không có"}
Cho $F$ là cộng tính và cho $C$ bị chặn dưới. Có hai dãy phổ hội tụ
$$ {}^{I}E_2^{p,q} = H^p(R^qF(C)) \Rightarrow R^{p+q}F(C) , \qquad {}^{II}E_2^{p,q} = (R^pF)(H^q(C)) \Rightarrow R^{p+q}F(C) . $$ {#eq:grss-two}
Ở đây $R^qF(C)$ bên trái là phức gồm các vật $R^qF(C^p)$. Từ trang $2$ trở đi, cả hai đều là hàm tử theo $C$.
:::

::: proof
Cho $I$ là một giải thức Cartan-Eilenberg của $C$. Hai dãy phổ là các dãy phổ của phức kép $F(I)$ trong @thm:dbcx-double. Cả hai hội tụ đến $H^{p+q}(\operatorname{Tot}(F(I))) = R^{p+q}F(C)$, vì $C$ bị chặn dưới.

Với dãy thứ nhất, ta lấy đối đồng điều của các cột trước. Cột $I^{p,\bullet}$ là một giải thức nội xạ của $C^p$, nên điều này cho $R^qF(C^p)$. Đối đồng điều theo hướng $p$ là $H^p(R^qF(C))$.

Với dãy thứ hai, ta lấy đối đồng điều của các hàng trước. Các dãy $0 \to J_Z \to I \to J_B \to 0$ và $0 \to J_B \to J_Z \to J_H \to 0$ chẻ ra tại mỗi vị trí, nên $F$ giữ cho chúng khớp. Vậy đối đồng điều của hàng $F(I^{\bullet,q'})$ tại vị trí $p'$ là $F(J_H^{p',q'})$. Phức $J_H^{p',\bullet}$ là một giải thức nội xạ của $H^{p'}(C)$. Vậy đối đồng điều của nó theo hướng $q'$ là $(R^{q'}F)(H^{p'}(C))$. Trong dãy phổ thứ hai, hướng $q'$ được đếm bằng $p$, và $p'$ bằng $q$.

Một cấu xạ $C \to C'$ cho một cấu xạ phức kép theo @thm:grss-cartan-eilenberg, và do đó cho các cấu xạ của cả hai dãy phổ và của các giới hạn. Trên trang $2$ và trên giới hạn, chúng là các cấu xạ mà các hàm tử trong @eq:grss-two cảm sinh. Vậy chúng không phụ thuộc vào cách chọn, và các trang sau cũng vậy.
:::

::: example ex:grss-two-terms (Một phức có hai số hạng)
Cho $C$ là phức $\mathbb{Z} \xrightarrow{2} \mathbb{Z}$ ở các bậc $0$ và $1$, và $F = \operatorname{Hom}(M, -)$ với một nhóm abel $M$. Đối đồng điều của $C$ là $\mathbb{Z}/2$ ở bậc $1$. Vậy ${}^{II}E_2$ có một hàng, $q = 1$, và $R^nF(C) \cong \operatorname{Ext}^{n-1}(M, \mathbb{Z}/2)$. Dãy phổ thứ nhất có các cột $0$ và $1$ và các hàng $0$ và $1$. Với $\operatorname{Ext}^q$ thay cho $\operatorname{Ext}^q(M, \mathbb{Z})$, theo @prop:spsq-two-columns nó nói rằng
$$ 0 \to \operatorname{Ext}^{q}/2\operatorname{Ext}^{q} \to \operatorname{Ext}^q(M, \mathbb{Z}/2) \to {}_2\operatorname{Ext}^{q+1} \to 0 $$
là khớp, trong đó ${}_2\operatorname{Ext}^{q+1}$ là hạt nhân của phép nhân với $2$. Đây là một phần của dãy khớp dài của $0 \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to \mathbb{Z}/2 \to 0$.
:::

::: check chk:grss-cartan-eilenberg
1. Cho mọi vi phân của $C$ bằng $0$. Mô tả một giải thức Cartan-Eilenberg của $C$ và $R^nF(C)$.
2. Cho $C$ là acyclic. Dãy nào trong hai dãy phổ cho thấy ngay rằng $R^nF(C) = 0$ với mọi $n$?
3. Cho mọi $C^p$ là $F$-acyclic, với $F$ khớp trái. ${}^{I}E_2$ nói gì về $R^nF(C)$?
:::
