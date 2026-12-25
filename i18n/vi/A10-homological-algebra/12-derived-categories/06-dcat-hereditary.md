---
title: "Khi đối đồng điều là đủ"
source: content/A10-homological-algebra/12-derived-categories/06-dcat-hereditary.md
source_hash: "f173e817"
translator: agent
reviewed_by: ""
---

## Vành di truyền

Một phức nhóm abel là tổng của các nhóm đối đồng điều của nó, mỗi nhóm ở bậc của mình. Lý do là một tính chất của $\mathbb{Z}$ mà Chương 5 đã phát biểu là $\operatorname{Ext}^2 = 0$.

::: definition def:dcat-hereditary (Vành di truyền) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Một vành $R$ là một **vành di truyền** (trái) nếu mọi môđun con của một $R$-môđun trái xạ ảnh đều xạ ảnh.
:::

Nếu $K \subseteq P$ với $P$ xạ ảnh, thì $K$ là xạ ảnh đúng khi $\operatorname{pd}(P/K) \leq 1$ (@thm:resl-syzygy). Mọi môđun đều là một môđun thương như vậy. Vậy $R$ là di truyền đúng khi $\operatorname{Ext}_R^2(M, N) = 0$ với mọi $M$ và $N$ (@prop:exto-dimension). Các trường và các miền iđêan chính là di truyền. Các vành $\mathbb{Z}/4$ và $k[x, y]$ thì không.

::: theorem thm:dcat-hereditary (Các phức trên một vành di truyền) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $R$ là di truyền, và cho $X$ và $Y$ là các phức $R$-môđun.

1. $X \cong \bigoplus_i H^i(X)[-i]$ trong $\mathsf{D}(R)$.
2. Có một đẳng cấu
$$ \operatorname{Hom}_{\mathsf{D}(R)}(X, Y) \cong \prod\nolimits_i \operatorname{Hom}_R(H^i(X), H^i(Y)) \times \prod\nolimits_i \operatorname{Ext}_R^1(H^i(X), H^{i-1}(Y)) . $$ {#eq:dcat-hereditary-hom}
:::

::: proof
*Phần 1.* Theo @thm:dcat-unbounded ta có thể thay $X$ bằng một phức $P$ có các số hạng xạ ảnh. Môđun $B^{i+1} \subseteq P^{i+1}$ là xạ ảnh, nên $d\colon P^i \to B^{i+1}$ có một lát cắt. Vậy $P^i = Z^i \oplus L^i$, trong đó $d$ bằng $0$ trên $Z^i$ và ánh xạ $L^i$ đẳng cấu lên $B^{i+1} \subseteq Z^{i+1}$. Vậy $P$ là tổng trực tiếp của các phức $L^{i-1} \to Z^i$ ở các bậc $i - 1$ và $i$ (@fig:dcat-hereditary). Mũi tên này là đơn cấu với đối hạt nhân $H^i(P)$. Vậy mảnh này tựa đẳng cấu với $H^i(X)[-i]$.

*Phần 2.* Phức $\bigoplus_j H^j(Y)[-j]$ có một số hạng ở từng bậc, nên nó cũng là tích của các $H^j(Y)[-j]$. Theo phần 1 và @lem:dcat-coproducts, vế trái là tích của các nhóm $\operatorname{Hom}(H^i(X)[-i], H^j(Y)[-j]) \cong \operatorname{Ext}_R^{i-j}(H^i(X), H^j(Y))$ trên mọi $i$ và $j$. Chỉ $i - j = 0$ và $i - j = 1$ cho các nhóm khác không.
:::

::: figure fig:dcat-hereditary {fig=a10-dcat-hereditary width=0.95}
Một phức môđun xạ ảnh trên một vành di truyền. Trái: mỗi số hạng là $Z^i \oplus L^i$, và vi phân là một đẳng cấu từ $L^i$ đến các đối bờ trong $Z^{i+1}$. Phải: cùng phức đó như một tổng của các phức có hai số hạng, mỗi môđun đối đồng điều ứng với một phức.
:::

Đẳng cấu của phần 1 phụ thuộc vào cách chọn các $L^i$, nên nó không tự nhiên. Đó là lý do một cấu xạ có thành phần thứ hai trong @eq:dcat-hereditary-hom, thành phần mà đối đồng điều không nhìn thấy. Với các nhóm tự do hạng hữu hạn, chứng minh này là một thuật toán.

::: algorithm alg:dcat-split (Tách một phức nhóm tự do)
Đầu vào: một phức bị chặn $C$ gồm các nhóm tự do hữu hạn sinh, cho bằng các ma trận của nó. Đầu ra: với mỗi $i$ một cơ sở của $C^i$ gồm hai phần $L^i$ và $Z^i$. Ở đây $d$ gửi phần tử cơ sở thứ $j$ của $L^{i-1}$ đến một bội $t_{ij}$ của phần tử cơ sở thứ $j$ của $Z^i$. Khi đó $H^i(C) \cong \bigoplus_j \mathbb{Z}/t_{ij}$, với $t_{ij} = 0$ cho các phần tử còn lại của $Z^i$.

Với $i$ từ bậc thấp nhất đến bậc cao nhất:

1. Tìm dạng chuẩn Smith $pd^iq$ của $d^i$ và hạng $r$ của nó. $r$ cột đầu của $q$ là một cơ sở của $L^i$, và các cột còn lại là một cơ sở của $Z^i$.
2. Viết $d^{i-1}$ thành một ma trận $m$ từ cơ sở của $L^{i-1}$ đến cơ sở của $Z^i$.
3. Tìm dạng chuẩn Smith của $m$, và đổi hai cơ sở này theo nó.
:::

```go file=examples/A10/dcat/dcat.go region=split
// The last n-r columns of q are a basis of the cocycles.
_, q, r := normal(c.D(i), c.Dim(i+1), n)
s.Rest[i], s.Cocycles[i] = columns(q, 0, r), columns(q, r, n)
// m is the differential from Rest[i-1] to Cocycles[i].
m := chcx.Mul(inverse(q, n), chcx.Mul(c.D(i-1), s.Rest[i-1], k), k)[r:]
p, v, _ := normal(m, n-r, k)
s.Cocycles[i] = chcx.Mul(s.Cocycles[i], inverse(p, n-r), n-r)
s.Rest[i-1] = chcx.Mul(s.Rest[i-1], v, k)
s.Order[i] = diagonal(chcx.Mul(p, chcx.Mul(m, v, k), k))
```

Bước 3 thay đổi cơ sở của $L^{i-1}$. Điều này không làm hỏng bước trước đó, vì $d^{i-2}$ có giá trị trong $Z^{i-1}$, với cơ sở được giữ nguyên. Cơ sở mới của $Z^i$ không làm hỏng bước tiếp theo, vì $d^i$ bằng $0$ trên $Z^i$.

## Hai vật đối đồng điều

Bây giờ cho $\mathcal{A}$ là một phạm trù abel bất kỳ có đủ vật nội xạ hoặc đủ vật xạ ảnh. Một phức khác tổng của đối đồng điều của nó bao xa?

::: proposition prop:dcat-two-degrees (Lớp của một phức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $m \geq 1$, và cho $X$ là một phức với $H^0(X) = A$, $H^m(X) = B$ và không có đối đồng điều nào khác.

1. Cấu xạ thứ ba của tam giác cắt cụt của $X$ là một lớp $e(X) \in \operatorname{Hom}(B[-m], A[1]) = \operatorname{Ext}^{m+1}(B, A)$. Phức $X$ đẳng cấu với $A \oplus B[-m]$ trong $\mathsf{D}(\mathcal{A})$ đúng khi $e(X) = 0$.
2. Cho $X$ là một phức $X^0 \to X^1$, nên $m = 1$. Khi đó, sai khác dấu, $e(X)$ là lớp trong $\operatorname{Ext}^2(B, A)$ của dãy khớp $0 \to A \to X^0 \to X^1 \to B \to 0$.
:::

::: proof
*Phần 1.* Ta có $\tau^{\le 0}X \cong A$ và $\tau^{\ge 1}X \cong B[-m]$. Nếu $e(X) = 0$, thì $X \cong A \oplus B[-m]$ theo @prop:tria-mono-splits và @exr:tria-split. Tam giác cắt cụt là tự nhiên theo $X$. Vậy một đẳng cấu từ $X$ đến $A \oplus B[-m]$ mang $e(X)$ đến lớp của tổng, và lớp này bằng $0$.

*Phần 2.* Cho $K$ là ảnh của $d$. Phức $K \to X^1$ ở các bậc $0$ và $1$ là một thương của $X$ với hạt nhân $A$, và nó tựa đẳng cấu với $B[-1]$. Vậy $e(X)$ là cấu xạ thứ ba của tam giác của $0 \to A \to X \to (K \to X^1) \to 0$. Phép chiếu lên bậc $0$ là một cấu xạ từ dãy này đến $0 \to A \to X^0 \to K \to 0$. Theo @thm:dcat-triangulated các cấu xạ thứ ba tương thích với nó. Vậy $e(X)$ là hợp thành của phép chiếu $(K \to X^1) \to K$ và lớp của dãy thứ hai. Sai khác dấu, phép chiếu này là lớp của $0 \to K \to X^1 \to B \to 0$, dịch chuyển $-1$ bước. Hợp thành là tích Yoneda của hai lớp theo @thm:dcat-ext.
:::

::: example ex:dcat-z4-complex (Hai vành, hai câu trả lời)
Cho $X$ là phức $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ ở các bậc $0$ và $1$. Đối đồng điều của nó là $\mathbb{Z}/2$ ở cả hai bậc. Trên $\mathbb{Z}$ nó đẳng cấu với $\mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$ theo @thm:dcat-hereditary.

Trên $\mathbb{Z}/4$ phức $X$ là một phức bị chặn gồm các môđun tự do. Vậy $\operatorname{Hom}_{\mathsf{D}(\mathbb{Z}/4)}(X, \mathbb{Z}/2[n])$ là đối đồng điều của $\operatorname{Hom}^\bullet(X, \mathbb{Z}/2)$, và nó bằng $0$ với $n > 0$. Với tổng ta tìm được $\operatorname{Ext}^n(\mathbb{Z}/2, \mathbb{Z}/2) \oplus \operatorname{Ext}^{n+1}(\mathbb{Z}/2, \mathbb{Z}/2)$, có cấp $4$ với mọi $n \geq 0$. Vậy $X$ không phải là tổng, và $e(X)$ là phần tử khác không của $\operatorname{Ext}^2_{\mathbb{Z}/4}(\mathbb{Z}/2, \mathbb{Z}/2)$. Dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ là dãy ghép của mở rộng $\mathbb{Z}/4$ với chính nó. Vậy cấu xạ $h$ của @ex:dcat-extension thỏa mãn $h[1]h \neq 0$ trên $\mathbb{Z}/4$.
:::

::: example ex:dcat-two-variables (Hai biến)
Cho $R = k[x, y]$ với một trường $k$, và cho $X$ là phức
$$ R/(x^2, y) \to R/(x, y^2) , \qquad 1 \mapsto y , $$ {#eq:dcat-two-variables}
ở các bậc $0$ và $1$. Môđun thứ nhất có cơ sở $1, x$, môđun thứ hai có cơ sở $1, y$. Hạt nhân được sinh bởi $x$ và đối hạt nhân được sinh bởi $1$, nên $H^0(X) \cong H^1(X) \cong k$. Ta tìm lớp trong $\operatorname{Ext}_R^2(k, k)$ bằng giải thức Koszul $K$ của Chương 5. Đó là $R \to R^2 \to R$, trong đó $de = x\,e_y - y\,e_x$, $de_x = x$ và $de_y = y$. Một cấu xạ đến dãy khớp là
$$ \varphi_0(1) = 1 , \qquad \varphi_1(e_x) = 0 , \quad \varphi_1(e_y) = 1 , \qquad \varphi_2(e) = x . $$
Vậy $e$ đi đến một phần tử sinh của hạt nhân $k$. Các vi phân của $\operatorname{Hom}(K, k)$ bằng $0$, nên lớp này khác $0$, và $X$ không đẳng cấu với $k \oplus k[-1]$. Nhưng trên mỗi vành $k[x]$ và $k[y]$, cùng phức đó chẻ ra (@fig:dcat-not-split).
:::

::: figure fig:dcat-not-split {fig=a10-dcat-not-split width=0.95}
Phức @eq:dcat-two-variables. Từ phần tử sinh của $H^1$, một bước với $y$ đi đến ảnh của $d$. Đi ngược theo $d$ rồi thêm một bước với $x$ dẫn đến phần tử sinh của $H^0$. Mỗi bước là một mở rộng của $k$ bởi $k$, và lớp trong $\operatorname{Ext}_R^2(k, k)$ là tích của chúng.
:::

::: check chk:dcat-hereditary
1. Những phức nhóm abel nào đẳng cấu trong $\mathsf{D}(\mathsf{Ab})$ với một phức có các vi phân bằng không?
2. Tìm $\operatorname{Hom}_{\mathsf{D}(\mathsf{Ab})}(X, X)$ với $X = \mathbb{Z}/2 \oplus \mathbb{Z}/2[-1]$.
3. Cho $X$ có $H^0(X) = \mathbb{Z}/2$, $H^1(X) = \mathbb{Z}/2$ và không có đối đồng điều nào khác, trên $\mathbb{Z}/4$. Có bao nhiêu lớp đẳng cấu của những $X$ như vậy?
:::
