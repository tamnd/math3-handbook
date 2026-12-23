---
title: "Các hàm tử dẫn xuất của một hợp thành"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/03-grss-theorem.md
source_hash: "16362786"
translator: agent
reviewed_by: ""
---

## Định lý

::: theorem thm:grss-grothendieck (Dãy phổ Grothendieck) {lean="none: Mathlib không có dãy phổ Grothendieck"}
Cho $F\colon \mathcal{A} \to \mathcal{B}$ và $G\colon \mathcal{B} \to \mathcal{C}$ là các hàm tử khớp trái giữa các phạm trù abel, và cho $\mathcal{A}$ và $\mathcal{B}$ có đủ vật nội xạ. Giả sử $F$ gửi các vật nội xạ đến các vật $G$-acyclic. Với mỗi vật $A$ của $\mathcal{A}$ có một dãy phổ ở góc phần tư thứ nhất
$$ E_2^{p,q} = (R^pG)(R^qF(A)) \Rightarrow R^{p+q}(GF)(A) , $$ {#eq:grss-grothendieck}
và nó tự nhiên theo $A$ từ trang $2$ trở đi.
:::

::: proof
Cho $A \to I$ là một giải thức nội xạ. Ta áp dụng @thm:grss-hyperderived vào hàm tử $G$ và phức $C = F(I)$ trong $\mathcal{B}$, phức này có $C^p = 0$ với $p < 0$.

*Dãy phổ thứ nhất.* Ở đây ${}^{I}E_2^{p,q} = H^p(R^qG(F(I)))$. Mỗi $F(I^p)$ là $G$-acyclic, nên nó bằng $0$ với $q > 0$. Với $q = 0$ nó là $H^p(GF(I)) = R^p(GF)(A)$. Chỉ còn lại một hàng, nên $R^nG(F(I)) \cong R^n(GF)(A)$.

*Dãy phổ thứ hai.* Ở đây ${}^{II}E_2^{p,q} = (R^pG)(H^q(F(I))) = (R^pG)(R^qF(A))$. Giới hạn của nó là $R^{p+q}G(F(I))$, tức là $R^{p+q}(GF)(A)$ theo bước thứ nhất.

Một cấu xạ $A \to A'$ nâng được lên một cấu xạ $I \to I'$, duy nhất sai khác đồng luân. Vậy $F(I) \to F(I')$ là duy nhất sai khác đồng luân, và tính tự nhiên suy ra từ tính tự nhiên trong @thm:grss-hyperderived.
:::

Đây là **dãy phổ Grothendieck** [@grothendieck1957]. @fig:grss-two-pages cho thấy chứng minh. Một trang được biết là nhỏ, và trang kia là trang mà ta muốn. Cả hai có cùng giới hạn.

::: figure fig:grss-two-pages {fig=a10-grss-two-pages width=0.95}
Hai trang thứ hai của phức $F(I)$. Trái: hàm tử $G$ không có hàm tử dẫn xuất bậc cao nào trên $F(I^p)$, nên chỉ có hàng $q = 0$, và hàng này là giới hạn. Phải: các vật $(R^pG)(R^qF(A))$ lấp đầy góc phần tư.
:::

Làm sao kiểm tra giả thiết? Nếu $F$ có một hàm tử liên hợp trái khớp, thì $F$ gửi các vật nội xạ đến các vật nội xạ theo @prop:resl-adjoint. Đây sẽ là lý do của ta trong mọi ứng dụng.

Nếu $F$ là khớp, thì chỉ có hàng $q = 0$, và $R^n(GF)(A) \cong (R^nG)(F(A))$. Nếu $G$ là khớp, thì chỉ có cột $p = 0$, và $R^n(GF)(A) \cong G(R^nF(A))$. Đây lại là @prop:drvf-exact-composite. Chẳng hạn, $\operatorname{Coind}_H^G$ là khớp, và hàm tử liên hợp trái của nó, phép thu hẹp về $H$, cũng khớp. Vì $(\operatorname{Coind}_H^GB)^G = B^H$, ta được bổ đề Shapiro.

## Các cạnh và năm số hạng

::: proposition prop:grss-edges (Góc thấp) {lean="none: phát biểu dùng dãy phổ Grothendieck, mà Mathlib không có"}
Trong tình huống của @thm:grss-grothendieck, cho $F$ gửi các vật nội xạ đến các vật nội xạ.

1. Cấu xạ cạnh $R^n(GF)(A) \to G(R^nF(A))$ là ánh xạ $H^n(GF(I)) \to G(H^n(F(I)))$ gửi lớp của một đối chu trình $z \in G(Z^n(F(I)))$ đến ảnh của nó qua $Z^n(F(I)) \to H^n(F(I))$.
2. Cho $F(A) \to J$ là một giải thức nội xạ, và cho $\varphi\colon J \to F(I)$ là một cấu xạ phức mở rộng ánh xạ đồng nhất của $F(A)$. Cấu xạ cạnh $(R^nG)(FA) \to R^n(GF)(A)$ là $H^n(G(\varphi))$.
3. Dãy
$$ 0 \to (R^1G)(FA) \to R^1(GF)(A) \to G(R^1F(A)) \xrightarrow{\ d_2\ } (R^2G)(FA) \to R^2(GF)(A) $$ {#eq:grss-five-term}
là khớp. Ở đây $d_2$ là hợp thành của hai cấu xạ nối của các dãy khớp $0 \to B^1 \to Z^1 \to R^1F(A) \to 0$ và $0 \to FA \to F(I^0) \to B^1 \to 0$, trong đó $B^1$ và $Z^1$ là các đối bờ và các đối chu trình của $F(I)$.
:::

::: proof
Cho $K$ là một giải thức Cartan-Eilenberg của $F(I)$, với các mảnh $J_B$, $J_Z$ và $J_H$. Ta viết các phần tử cho các vật của $\mathcal{C}$. Một phần tử của $G(K^{p',q'})$ thuộc về tầng $q'$ của bộ lọc thứ hai.

*Phần 1.* Phần tử $\eta(z)$ của $G(K^{n,0})$ đại diện cho lớp của $z$ trong $H^n(\operatorname{Tot}(G(K)))$. Nó nằm trong tầng $0$. Lớp của nó trong ${}^{II}E_2^{0,n}$ là ảnh của nó trong $G(J_H^{n,0})$. Theo định nghĩa của $\eta$, đây là ảnh của $z$ trong $G(H^n(F(I)))$.

*Phần 2.* Vì $B^0(F(I)) = 0$, phức $J = J_H^{0,\bullet}$ là một giải thức nội xạ của $F(A)$ bên trong cột $K^{0,\bullet}$. Trên nó $d_I = 0$, nên phép nhúng $J \to \operatorname{Tot}(K)$ là một cấu xạ phức. Hàm tử $G$ tạo ra cấu xạ cạnh từ phép nhúng này. Hợp thành của $\varphi$ và $\eta\colon F(I) \to \operatorname{Tot}(K)$ là một cấu xạ khác $J \to \operatorname{Tot}(K)$. Cả hai trùng nhau trên $F(A)$, nên chúng đồng luân với nhau theo @prop:resl-qis-hom.

*Phần 3.* Dãy này là @eq:spsq-five-term. Cho $x \in G(R^1F(A))$, xem như một phần tử của $G(J_H^{1,0})$ với $d_{II}x = 0$. Lấy $z \in G(J_Z^{1,0})$ nằm trên $x$. Khi đó $d_{II}z \in G(J_B^{1,1})$, và nó đại diện cho cấu xạ nối thứ nhất tại $x$. Lấy $w \in G(K^{0,1})$ với $d_Iw = d_{II}z$. Khi đó $d_{II}w \in G(J_Z^{0,2})$, và nó đại diện cho cấu xạ nối thứ hai. Trong phức toàn phần
$$ D(z + w) = d_Iz - d_{II}z + d_Iw + d_{II}w = d_{II}w . $$
Phần tử $z + w$ nằm trong tầng $0$ với lớp $x$, và vi phân của nó nằm trong tầng $2$. Vậy $d_2x$ là lớp của $d_{II}w$.
:::

Các chứng minh của Phần 1 và Phần 3 chỉ dùng việc $F$ gửi các vật nội xạ đến các vật $G$-acyclic. Trong Phần 2, giả thiết mạnh hơn là cần thiết để $\varphi$ tồn tại.

## Hàm tử dẫn xuất trái

Với các hàm tử khớp phải, ta chuyển sang các phạm trù đối. Cho $F$ và $G$ là khớp phải, cho $\mathcal{A}$ và $\mathcal{B}$ có đủ vật xạ ảnh, và cho $F$ gửi các vật xạ ảnh đến các vật $G$-acyclic. Khi đó
$$ E^2_{p,q} = (L_pG)(L_qF(A)) \Rightarrow L_{p+q}(GF)(A) , \qquad d^r\colon E^r_{p,q} \to E^r_{p-r,\,q+r-1} , $$ {#eq:grss-left}
và năm số hạng bậc thấp là dãy khớp
$$ L_2(GF)(A) \to (L_2G)(FA) \xrightarrow{\ d^2\ } G(L_1F(A)) \to L_1(GF)(A) \to (L_1G)(FA) \to 0 . $$ {#eq:grss-left-five}

::: check chk:grss-theorem
1. Cho $R^qF(A) = 0$ với $q \geq 2$. Bạn được dãy khớp dài nào?
2. Cho $A$ là $F$-acyclic. Chỉ ra rằng $R^n(GF)(A) \cong (R^nG)(FA)$.
3. Cho $\mathcal{B}$ là phạm trù các không gian vectơ trên một trường. Vì sao dãy phổ không có ích gì với một hàm tử $G$ trên $\mathcal{B}$?
:::
