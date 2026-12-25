---
title: "Phức có lọc"
source: content/A10-homological-algebra/09-double-filtered/02-dbcx-filtered.md
source_hash: "df9393c2"
translator: agent
reviewed_by: ""
---

## Bộ lọc

Chúng ta làm việc với các môđun trên một vành.

::: definition def:dbcx-filtered (Phức có lọc)
Một **phức có lọc** là một phức $C$ với các phức con $F^pC$ với $p \in \mathbb{Z}$ sao cho $F^pC \supseteq F^{p+1}C$ với mọi $p$. Thương $F^pC/F^{p+1}C$ là *tầng* $p$ của nó. Bộ lọc này là

1. một **bộ lọc bị chặn** khi với mỗi $n$ có $s \leq t$ với $F^sC^n = C^n$ và $F^tC^n = 0$;
2. *bị chặn dưới* khi với mỗi $n$ có một $t$ với $F^tC^n = 0$;
3. *vét cạn* khi $\bigcup_p F^pC = C$.

Một cấu xạ của các phức có lọc là một cấu xạ phức $f\colon C \to C'$ với $f(F^pC) \subseteq F^pC'$ với mọi $p$.
:::

::: lean def:dbcx-filtered
:::

Các số $s$ và $t$ có thể phụ thuộc vào $n$. Một bộ lọc bị chặn thì bị chặn dưới và vét cạn. @fig:dbcx-filtration cho thấy các tầng. Bộ lọc của $C$ cho một bộ lọc của đối đồng điều:
$$ F^pH^n(C) = \operatorname{im}\big(H^n(F^pC) \to H^n(C)\big) . $$ {#eq:dbcx-limit-filtration}
Đây là các lớp có một đối chu trình trong $F^pC$.

::: figure fig:dbcx-filtration {fig=a10-dbcx-filtration width=0.95}
Một phức có lọc với ba tầng. Mỗi cột là một số hạng $C^n$, được cắt thành các phần của các tầng $0$, $1$ và $2$. Vi phân đi đến cùng tầng hoặc đến một tầng sau, không bao giờ đi ngược lại.
:::

## Các trang

Chương 8 lấy được một dãy phổ từ cặp khớp của các nhóm $H(F^pC)$. Với một phức có lọc, các trang có một mô tả chỉ dùng các phần tử của $C$. Với $r \geq -1$, cho
$$ Z_r^{p,q} = \{x \in F^pC^{p+q} : dx \in F^{p+r}C\} . $$ {#eq:dbcx-cycles}
Các phần tử của $Z_r^{p,q}$ không là đối chu trình, nhưng vi phân của chúng rơi xuống ít nhất $r$ tầng, như trong @fig:dbcx-cycles. Với $r = 0$ và $r = -1$, điều kiện là rỗng, và $Z_r^{p,q} = F^pC^{p+q}$.

::: figure fig:dbcx-cycles {fig=a10-dbcx-cycles width=0.9}
Các phần tử có vi phân rơi xuống $r$ tầng. Phần tử $x$ nằm trong $Z_2^{p,q}$, vì $dx$ ở xa hơn hai tầng. Phần tử $z$ bắt đầu sớm hơn $r - 1 = 1$ tầng, và $dz$ nằm trong $F^pC$. Trên trang $2$, lớp của $dz$ là $0$.
:::

::: theorem thm:dbcx-filtered (Dãy phổ của một phức có lọc) {lean="none: Mathlib có dãy phổ của một vật phổ, nhưng không có dãy phổ của một phức có lọc với các trang của nó"}
Cho $C$ là một phức có lọc. Với $r \geq 0$, đặt
$$ E_r^{p,q} = Z_r^{p,q} \,\big/\, \big( Z_{r-1}^{p+1,q-1} + d Z_{r-1}^{p-r+1,\,q+r-2} \big) . $$ {#eq:dbcx-page}
Khi đó $d$ cảm sinh các đồng cấu $d_r\colon E_r^{p,q} \to E_r^{p+r,\,q-r+1}$, và đây là các trang của một dãy phổ bắt đầu ở $0$. Hai trang đầu tiên của nó là
$$ E_0^{p,q} = F^pC^{p+q}/F^{p+1}C^{p+q}, \qquad E_1^{p,q} = H^{p+q}(F^pC/F^{p+1}C) . $$ {#eq:dbcx-first-pages}
Một cấu xạ của các phức có lọc cảm sinh một cấu xạ của các dãy phổ.
:::

::: proof
Ta chỉ viết chỉ số thứ nhất, vì bậc toàn phần cho chỉ số thứ hai. Cho $N_r^p = Z_{r-1}^{p+1} + dZ_{r-1}^{p-r+1}$ là mẫu. Cả hai phần của nó nằm trong $Z_r^p$.

*Ánh xạ $d_r$.* Nếu $x \in Z_r^p$, thì $dx \in F^{p+r}C$ và $ddx = 0$, nên $dx \in Z_r^{p+r}$. Ánh xạ $d$ gửi $Z_{r-1}^{p+1}$ đến $dZ_{r-1}^{(p+r)-r+1}$, là một phần của $N_r^{p+r}$, và nó gửi $dZ_{r-1}^{p-r+1}$ đến $0$. Vậy $d_r[x] = [dx]$ được định nghĩa tốt, và $d_rd_r = 0$.

*Hạt nhân.* Cho $d_r[x] = 0$. Khi đó $dx = y + dz$ với $y \in Z_{r-1}^{p+r+1}$ và $z \in Z_{r-1}^{p+1}$. Vậy $x - z \in F^pC$ và $d(x - z) = y \in F^{p+r+1}C$. Do đó $x - z \in Z_{r+1}^p$, và nó có cùng lớp với $x$. Ngược lại, nếu $x \in Z_{r+1}^p$, thì $dx \in Z_{r-1}^{p+r+1}$ và $d_r[x] = 0$. Vậy hạt nhân là ảnh của $Z_{r+1}^p$ trong $E_r^p$.

*Đối đồng điều.* Ảnh của $d_r$ đi đến là ảnh của $dZ_r^{p-r}$. Ta có $dZ_{r-1}^{p-r+1} \subseteq dZ_r^{p-r}$. Vậy đối đồng điều tại vị trí này là $Z_{r+1}^p$ modulo giao của nó với $Z_{r-1}^{p+1} + dZ_r^{p-r}$. Vì $dZ_r^{p-r} \subseteq Z_{r+1}^p$, giao này là
$$ \big(Z_{r-1}^{p+1} \cap Z_{r+1}^p\big) + dZ_r^{p-r} = Z_r^{p+1} + dZ_r^{p-r} = N_{r+1}^p . $$
Vậy đối đồng điều là $E_{r+1}^p$.

*Các trang đầu tiên.* Với $r = 0$, mẫu là $F^{p+1}C + dF^{p+1}C = F^{p+1}C$. Với $r = 1$, ta có $E_1^p = Z_1^p/(F^{p+1}C + dF^pC)$. Tử gồm các phần tử của $F^pC$ là đối chu trình modulo $F^{p+1}C$, và mẫu gồm các phần tử là đối bờ modulo $F^{p+1}C$.

Một cấu xạ $f$ của các phức có lọc gửi các $Z_r^p$ và các $N_r^p$ của $C$ vào các $Z_r^p$ và $N_r^p$ của $C'$.
:::

Vậy một lớp trên trang $r$ có một phần tử đại diện $x$ với $dx \in F^{p+r}C$, và $d_r$ gửi nó đến lớp của $dx$. Một phần tử $x$ có vi phân chỉ rơi xuống một tầng có thể có một phần tử đại diện tốt hơn, khác nó một phần tử của một tầng sau.

::: proposition prop:dbcx-first-differential (Vi phân thứ nhất) {lean="none: phát biểu dùng dãy phổ của một phức có lọc trong một phạm trù abel, mà Mathlib không có"}
Ánh xạ $d_1\colon H^{p+q}(F^pC/F^{p+1}C) \to H^{p+q+1}(F^{p+1}C/F^{p+2}C)$ là cấu xạ nối của
$$ 0 \to F^{p+1}C/F^{p+2}C \to F^pC/F^{p+2}C \to F^pC/F^{p+1}C \to 0 . $$ {#eq:dbcx-two-layers}
:::

::: proposition prop:dbcx-couple-agrees (Sự phù hợp với cặp khớp) {lean="none: phát biểu dùng các cặp khớp, mà Mathlib không có"}
Dãy phổ của cặp khớp @eq:spsq-filtered-couple có các trang @eq:dbcx-page với $r \geq 1$, với cùng các vi phân.
:::

@exr:dbcx-first-differential và @exr:dbcx-couple-agrees yêu cầu các chứng minh.

::: example ex:dbcx-two-adic (Các lũy thừa của hai)
Cho $C$ là $\mathbb{Z}/8 \xrightarrow{m} \mathbb{Z}/8$ ở các bậc $0$ và $1$, với $F^pC = 2^pC$ với $0 \leq p \leq 3$. Có ba tầng, và mỗi tầng là $\mathbb{Z}/2$ ở cả hai bậc. Phần tử sinh của tầng $p$ là lớp của $2^p$.

Với $m = 2$, vi phân là $0$ trong mỗi tầng, nên $E_1 = E_0$. Ta có $d(2^p) = 2^{p+1}$, nên $d_1$ là một đẳng cấu từ tầng $p$ ở bậc $0$ đến tầng $p + 1$ ở bậc $1$, với $p = 0, 1$. Phần còn lại trên trang $2$ là lớp của $4$ ở bậc $0$ và tầng $2$, và lớp của $1$ ở bậc $1$ và tầng $0$. Đây là $E_\infty$. Thật vậy, $H^0(C) = \{0, 4\}$ và $H^1(C) = (\mathbb{Z}/8)/2$.

Với $m = 4$, ta có $d(2^p) = 2^{p+2}$. Vậy $d_1 = 0$, và $d_2$ là một đẳng cấu từ tầng $0$ đến tầng $2$. Trang $E_3 = E_\infty$ có các tầng $1$ và $2$ ở bậc $0$ và các tầng $0$ và $1$ ở bậc $1$. Vậy $H^0(C)$ và $H^1(C)$ có cấp $4$. Cả hai là cyclic, nhưng các trang không nói điều này.
:::

## Sự hội tụ

::: theorem thm:dbcx-convergence (Bộ lọc bị chặn) {lean="none: phát biểu dùng dãy phổ của một phức có lọc trong một phạm trù abel, mà Mathlib không có"}
Cho $C$ là một phức với một bộ lọc bị chặn. Khi đó, với mỗi vị trí $(p, q)$, các trang $E_r^{p,q}$ là như nhau với mọi $r$ lớn, và
$$ E_\infty^{p,q} \cong F^pH^{p+q}(C)/F^{p+1}H^{p+q}(C) . $$ {#eq:dbcx-limit}
Bộ lọc của mỗi $H^n(C)$ là hữu hạn. Vậy $E_1^{p,q} = H^{p+q}(F^pC/F^{p+1}C) \Rightarrow H^{p+q}(C)$, và điều này là tự nhiên theo phức có lọc $C$.
:::

::: proof
Cho $n = p + q$. Cho $F^tC^{n+1} = 0$, và cho $F^sC^{n-1} = C^{n-1}$. Với $r > t - p$, các phần tử của $Z_{r-1}^{p+1}$ và $Z_r^p$ là đối chu trình. Với $r > p - s$, ta có $dZ_{r-1}^{p-r+1} = dC^{n-1} \cap F^pC$. Cho $Z$ là môđun các đối chu trình bậc $n$ và $B = dC^{n-1}$. Với mọi $r$ lớn, ta được
$$ E_r^{p,q} = (Z \cap F^pC) \,/\, \big( (Z \cap F^{p+1}C) + (B \cap F^pC) \big) , $$ {#eq:dbcx-stable}
và $d_r = 0$ tại vị trí này. Mặt khác, $F^pH^n(C) = \big((Z \cap F^pC) + B\big)/B$. Vậy
$$ F^pH^n(C)/F^{p+1}H^n(C) = (Z \cap F^pC) \,/\, \big( (Z \cap F^pC) \cap ((Z \cap F^{p+1}C) + B) \big) . $$
Vì $Z \cap F^{p+1}C \subseteq Z \cap F^pC$, giao này là $(Z \cap F^{p+1}C) + (B \cap F^pC)$. Đây là mẫu của @eq:dbcx-stable. Bộ lọc của $H^n(C)$ là hữu hạn vì bộ lọc của $C^n$ là hữu hạn.
:::

Nếu $C^n$ là tổng trực tiếp của vô hạn tầng, bộ lọc không bị chặn. Định lý tiếp theo chỉ cần một cận ở một phía.

::: theorem thm:dbcx-bounded-below (Bộ lọc vét cạn và bị chặn dưới) {lean="none: phát biểu dùng dãy phổ của một phức có lọc trong một phạm trù abel, mà Mathlib không có"}
Cho bộ lọc của $C$ là vét cạn và bị chặn dưới. Với mỗi vị trí $(p, q)$, các vi phân $d_r$ đi ra là $0$ với mọi $r$ lớn, và $E_\infty^{p,q}$ là đối giới hạn của các toàn cấu $E_r^{p,q} \to E_{r+1}^{p,q}$. Đẳng cấu @eq:dbcx-limit đúng. Với mỗi $n$, ta có $F^tH^n(C) = 0$ với một $t$ nào đó, và $\bigcup_p F^pH^n(C) = H^n(C)$.
:::

::: proof
Như trước, các phần tử của $Z_r^p$ và $Z_{r-1}^{p+1}$ là đối chu trình với $r > t - p$. Vậy $d_r = 0$ trên $E_r^p$, và $E_r^p$ là $Z \cap F^pC$ modulo $(Z \cap F^{p+1}C) + dZ_{r-1}^{p-r+1}$. Ở đây $dZ_{r-1}^{p-r+1} = d(F^{p-r+1}C^{n-1}) \cap F^pC$. Các môđun con này tăng theo $r$, và hợp của chúng là $B \cap F^pC$, vì bộ lọc là vét cạn. Vậy đối giới hạn là thương trong @eq:dbcx-stable, và nửa sau của chứng minh trước áp dụng được. Nếu $F^tC^n = 0$, thì $F^tH^n(C) = 0$. Mỗi đối chu trình nằm trong một $F^pC$ nào đó, nên các $F^pH^n(C)$ lấp đầy $H^n(C)$.
:::

Chúng ta cũng viết $E_1^{p,q} \Rightarrow H^{p+q}(C)$ trong trường hợp này, dù trang giới hạn có thể có vô hạn vị trí trong một bậc toàn phần.

::: proposition prop:dbcx-comparison (So sánh các phức có lọc) {lean="none: phát biểu dùng dãy phổ của một phức có lọc trong một phạm trù abel, mà Mathlib không có"}
Cho $f\colon C \to C'$ là một cấu xạ của các phức có lọc với các bộ lọc vét cạn và bị chặn dưới. Nếu $f$ cảm sinh một đẳng cấu trên $E_r$ với một $r \geq 0$, thì $f$ là một tựa đẳng cấu.
:::

::: proof
Đẳng cấu trên $E_r$ giao hoán với $d_r$, nên $f$ là một đẳng cấu trên mọi trang sau và trên các đối giới hạn $E_\infty$. Theo @eq:dbcx-limit, nó là một đẳng cấu trên $F^pH^n/F^{p+1}H^n$ với mọi $p$ và $n$. Chọn $t$ với $F^tH^n(C) = F^tH^n(C') = 0$. Theo bổ đề năm (@thm:chcx-five) và quy nạp giảm theo $p$, ánh xạ $F^pH^n(C) \to F^pH^n(C')$ là một đẳng cấu với mọi $p \leq t$. Hợp theo $p$ là $H^n(C) \to H^n(C')$.
:::

::: check chk:dbcx-filtered
1. Trong @ex:dbcx-two-adic, cho $m = 1$. Các trang nào là $0$?
2. Chứng minh của @thm:dbcx-filtered dùng ở đâu điều kiện $F^{p+1}C$ là một phức con?
3. Một bộ lọc có $F^pC = C$ với $p \leq 0$ và $F^pC = 0$ với $p \geq 3$. Các vi phân $d_r$ nào có thể khác không?
:::
