---
title: "Hàm tử dẫn xuất của một giới hạn"
source: content/A10-homological-algebra/04-derived-functors/05-drvf-lim.md
source_hash: "61091e26"
translator: agent
reviewed_by: ""
---

## Tháp

Một *tháp* các môđun trên một vành $R$ là một dãy các môđun với các đồng cấu
$$ \cdots \to M_2 \xrightarrow{f_1} M_1 \xrightarrow{f_0} M_0 , $$
gọi là các *ánh xạ chuyển tiếp*. Một cấu xạ của các tháp là một họ các đồng cấu $M_n \to N_n$ giao hoán với các ánh xạ chuyển tiếp. Các tháp là các hàm tử từ tập có thứ tự các số tự nhiên, với thứ tự đảo ngược, đến các môđun. Vậy chúng lập thành một phạm trù abel, với hạt nhân, đối hạt nhân và tính khớp ở từng vị trí $n$. Giới hạn
$$ \lim M_n = \{ (x_n) \in \textstyle\prod_n M_n : f_n(x_{n+1}) = x_n \text{ với mọi } n \} $$
là hạt nhân của đồng cấu
$$ \Delta\colon \prod_n M_n \to \prod_n M_n, \qquad \Delta(x)_n = x_n - f_n(x_{n+1}) . $$ {#eq:drvf-delta-lim}
Vậy $\lim$ là một hàm tử khớp trái. Nó không khớp. Nhóm $\mathbb{Z}$ đi toàn ánh lên mọi $\mathbb{Z}/p^n$. Là một ánh xạ từ tháp hằng $\mathbb{Z}$ đến tháp $\mathbb{Z}/p^n$, đây là một toàn cấu, nhưng trên các giới hạn nó là $\mathbb{Z} \to \mathbb{Z}_p$, trong đó $\mathbb{Z}_p = \lim \mathbb{Z}/p^n$ là vành các số nguyên $p$-adic. Nó không là toàn ánh, vì $\mathbb{Z}_p$ không đếm được: có $p$ cách nâng một phần tử của $\mathbb{Z}/p^n$ lên $\mathbb{Z}/p^{n+1}$.

::: theorem thm:drvf-lim (Các hàm tử dẫn xuất của giới hạn của một tháp) {lean="none: Mathlib không có các hàm tử dẫn xuất của giới hạn của một tháp"}
Phạm trù các tháp $R$-môđun có đủ vật nội xạ. **Hàm tử dẫn xuất thứ nhất của giới hạn** là $R^1\lim M_n = \operatorname{coker} \Delta$, và $R^i\lim = 0$ với $i \geq 2$. Nếu mọi ánh xạ chuyển tiếp $f_n$ là toàn ánh, thì $R^1\lim M_n = 0$.
:::

::: proof
Với một môđun $N$ và một vị trí $k$, cho $N(k)$ là tháp có $N$ ở các vị trí $n \geq k$, với các đồng nhất giữa chúng, và $0$ ở các vị trí $n < k$. Một cấu xạ $M \to N(k)$ chính là một đồng cấu $M_k \to N$, mà ta hợp thành với $M_n \to M_k$ với $n \geq k$. Vậy $N \mapsto N(k)$ là liên hợp phải của hàm tử khớp $M \mapsto M_k$. Theo @prop:resl-adjoint, tháp $N(k)$ là nội xạ khi $N$ là nội xạ. Với một tháp $M$, chọn các phép nhúng $M_k \to N_k$ vào các môđun nội xạ (@thm:injf-enough-injectives). Chúng cho một đơn cấu $M \to \prod_k N_k(k)$, và một tích các vật nội xạ là nội xạ. Vậy có đủ vật nội xạ. Ở vị trí $n$, tích này là $N_0 \times \cdots \times N_n$, và các ánh xạ chuyển tiếp của nó là các phép chiếu, nên chúng là toàn ánh.

Nếu mọi $f_n$ là toàn ánh, thì $\Delta$ là toàn ánh: với $y$ cho trước, đặt $x_0 = 0$ và lần lượt chọn $x_{n+1}$ với $f_n(x_{n+1}) = x_n - y_n$.

Bây giờ cho $T^0 = \lim$, $T^1 = \operatorname{coker} \Delta$ và $T^i = 0$ với $i \geq 2$. Một tích các dãy khớp các môđun là khớp. Vậy một dãy khớp ngắn các tháp cho hai hàng khớp với các ánh xạ dọc $\Delta$, và @thm:chcx-snake cho dãy khớp
$$ 0 \to \lim A_n \to \lim B_n \to \lim C_n \xrightarrow{\ \delta\ } T^1(A) \to T^1(B) \to T^1(C) \to 0 $$ {#eq:drvf-lim-sequence}
với một $\delta$ tự nhiên. Vậy $T$ là một $\delta$-hàm tử. Ta đã nhúng mọi tháp vào một tháp với $T^1 = 0$, nên $T$ là xóa được ở các bậc dương. Theo @cor:drvf-universal, $T^i \cong R^i\lim$.
:::

Vậy một hệ phương trình $x_n - f_n(x_{n+1}) = y_n$ với vô hạn ẩn có nghiệm đúng khi lớp của $y$ trong $R^1\lim$ là $0$.

::: example ex:drvf-lim-p (Nhân với p ở mỗi bước)
Cho $M$ là tháp $\cdots \to \mathbb{Z} \xrightarrow{p} \mathbb{Z} \xrightarrow{p} \mathbb{Z}$. Các ánh xạ $p^n\colon M_n \to \mathbb{Z}$ lập thành một đơn cấu từ $M$ đến tháp hằng $\mathbb{Z}$, với tháp thương $\mathbb{Z}/p^n$. Tháp hằng có $R^1\lim = 0$. Vậy @eq:drvf-lim-sequence là
$$ 0 \to \lim M_n \to \mathbb{Z} \to \mathbb{Z}_p \to R^1\lim M_n \to 0 . $$
Một số nguyên chia hết cho mọi $p^n$ là $0$, nên $\lim M_n = 0$ và $R^1\lim M_n \cong \mathbb{Z}_p/\mathbb{Z}$. Mọi nhóm của tháp là $\mathbb{Z}$, giới hạn là $0$, và giới hạn dẫn xuất không đếm được. Các phương trình $x_n - p x_{n+1} = y_n$ giải thích điều này. Chúng cho $x_0 = y_0 + p y_1 + \cdots + p^{n} y_{n} + p^{n+1} x_{n+1}$. Vậy $x_0$ phải là số $p$-adic $\sum p^n y_n$, và có nghiệm đúng khi số này là một số nguyên.
:::

## Khi không có cản trở

::: definition def:drvf-mittag-leffler (Điều kiện Mittag-Leffler)
Một tháp $M$ thỏa **điều kiện Mittag-Leffler** khi với mỗi $n$ có một $m \geq n$ sao cho $M_k \to M_n$ và $M_m \to M_n$ có cùng ảnh với mọi $k \geq m$.
:::

::: lean def:drvf-mittag-leffler
:::

Các ảnh của các $M_k$ trong $M_n$ lập thành một dây chuyền giảm, và điều kiện nói rằng mỗi dây chuyền này là hằng từ một vị trí nào đó trở đi. Nó đúng khi mọi ánh xạ chuyển tiếp là toàn ánh, khi mọi $M_n$ hữu hạn, và khi chúng là các không gian vectơ hữu hạn chiều. Nó sai trong @ex:drvf-lim-p, như @fig:drvf-tower cho thấy.

::: figure fig:drvf-tower {fig=a10-drvf-tower width=0.95}
Các ảnh của $M_k$ trong $M_0$ với hai tháp. Trái: các ánh xạ của $\cdots \to \mathbb{Z} \to \mathbb{Z}$ là phép nhân với $2$, và các ảnh $2^k\mathbb{Z}$ co lại mãi. Phải: các ánh xạ của $\cdots \to \mathbb{Z}/8 \to \mathbb{Z}/8$ là phép nhân với $2$. Các ảnh trở thành $0$ sau ba bước, và điều kiện Mittag-Leffler đúng.
:::

::: proposition prop:drvf-mittag-leffler (Mittag-Leffler) {lean="none: phát biểu dùng các hàm tử dẫn xuất của giới hạn của một tháp, mà Mathlib không có"}
Nếu một tháp $M$ thỏa điều kiện Mittag-Leffler, thì $R^1\lim M_n = 0$.
:::

Chứng minh là @exr:drvf-mittag-leffler. Các ảnh còn lại lập thành một tháp với các ánh xạ toàn ánh, và trong tháp thương mọi hợp thành đủ dài là $0$. Một chương trình có thể so sánh các ảnh, với các nhóm tự do thì bằng dạng chuẩn Smith.

::: algorithm alg:drvf-lim1 (Các ảnh trong một tháp các nhóm tự do)
Đầu vào: các ma trận nguyên của các ánh xạ $\mathbb{Z}^{r_k} \to \mathbb{Z}^{r_{k-1}}$ với $1 \leq k \leq N$, và một vị trí $n$. Đầu ra: các vị trí $k > n$ mà tại đó ảnh của $M_k$ trong $M_n$ nhỏ hơn ảnh của $M_{k-1}$.

1. Với mỗi $k \geq n$, tính ma trận $D_k$ của $M_k \to M_n$, hạng $\rho_k$ của nó, và cấp $t_k$ của nhóm xoắn của $\operatorname{coker} D_k$, từ dạng chuẩn Smith.
2. Trả về các $k > n$ với $(\rho_k, t_k) \neq (\rho_{k-1}, t_{k-1})$.
:::

Nếu hai nhóm con $L' \subseteq L$ của $\mathbb{Z}^r$ có cùng hạng, thì nhóm xoắn của $\mathbb{Z}^r/L'$ có số phần tử gấp $[L : L']$ lần nhóm xoắn của $\mathbb{Z}^r/L$. Vậy các số trong bước 2 bằng nhau đúng khi các ảnh bằng nhau. Một phần hữu hạn của một tháp không bao giờ chứng minh được điều kiện, nhưng nó có thể gợi ý một câu trả lời.

## Tháp các phức

::: theorem thm:drvf-milnor (Dãy khớp Milnor) {lean="none: phát biểu dùng các hàm tử dẫn xuất của giới hạn của một tháp, mà Mathlib không có"}
Cho $\cdots \to C_2 \to C_1 \to C_0$ là một tháp các phức $R$-môđun có các ánh xạ chuyển tiếp là toàn ánh ở mỗi bậc. Với mỗi $i$ có một dãy khớp
$$ 0 \to R^1\lim H^{i-1}(C_n) \to H^i(\lim C_n) \to \lim H^i(C_n) \to 0 . $$ {#eq:drvf-milnor}
:::

::: proof
Ở mỗi bậc, tháp có $R^1\lim = 0$ theo @thm:drvf-lim. Vậy $0 \to \lim C_n \to \prod C_n \xrightarrow{\Delta} \prod C_n \to 0$ là một dãy khớp các phức. Tích các môđun là khớp, nên $H^i(\prod C_n) = \prod H^i(C_n)$, và $\Delta$ cảm sinh ánh xạ @eq:drvf-delta-lim của tháp $H^i(C_n)$. Theo @thm:lexh-long-exact, dãy
$$ \prod H^{i-1}(C_n) \xrightarrow{\Delta} \prod H^{i-1}(C_n) \to H^i(\lim C_n) \to \prod H^i(C_n) \xrightarrow{\Delta} \prod H^i(C_n) $$
là khớp. Đối hạt nhân của ánh xạ thứ nhất là $R^1\lim H^{i-1}(C_n)$, và hạt nhân của ánh xạ cuối cùng là $\lim H^i(C_n)$.
:::

**Dãy khớp Milnor** nói rằng đối đồng điều giao hoán với giới hạn này sai khác một phần hiệu chỉnh, đến từ bậc ngay dưới. Trong tôpô, các $C_n$ là các đối xích của một dãy tăng các không gian con. Ở đây chúng sẽ là các lát cắt của các bó trên một dãy tăng các tập mở.

::: check chk:drvf-lim
1. Tìm $\lim$ và $R^1\lim$ của tháp $\cdots \to \mathbb{Q} \xrightarrow{p} \mathbb{Q} \xrightarrow{p} \mathbb{Q}$.
2. Tháp $\cdots \to \mathbb{Z}/8 \xrightarrow{2} \mathbb{Z}/8$ có giới hạn khác $0$ không?
3. Trong @ex:drvf-lim-p với $p = 2$, giải $x_n - 2x_{n+1} = 1$ với mọi $n$.
:::
