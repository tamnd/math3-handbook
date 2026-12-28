---
title: "Ảnh trực tiếp bậc cao"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/07-shfc-direct-images.md
source_hash: "0f988e79"
translator: agent
reviewed_by: ""
---

Một cấu xạ $f : X \to Y$ cắt $X$ thành các tập $f^{-1}(V)$ trên các tập mở $V$ của $Y$. Bạn có thể tính đối đồng điều của $X$ theo hai bước, trước hết trên các $V$ nhỏ rồi trên $Y$ hay không? Mục này đưa ra các bó trên $Y$ chứa kết quả của bước thứ nhất.

## Định nghĩa

Cho $f : X \to Y$ là một cấu xạ của các không gian vành. Ảnh trực tiếp $f_\ast$ biến các $\mathcal{O}_X$-môđun thành các $\mathcal{O}_Y$-môđun, với $(f_\ast\mathcal{F})(V) = \mathcal{F}(f^{-1}(V))$, và là một hàm tử khớp trái.

::: definition def:shfc-direct-image (Ảnh trực tiếp bậc cao) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Hàm tử **ảnh trực tiếp bậc cao** thứ $i$, viết là $R^if_\ast : \mathsf{Mod}(\mathcal{O}_X) \to \mathsf{Mod}(\mathcal{O}_Y)$, là hàm tử dẫn xuất phải thứ $i$ của $f_\ast$.
:::

Nếu $Y$ là một điểm với vành $\Gamma(X, \mathcal{O}_X)$ thì $R^if_\ast\mathcal{F}$ là $H^i(X, \mathcal{F})$. Với $Y$ tổng quát, đó là một họ các nhóm như vậy, mỗi nhóm ứng với một tập mở nhỏ của $Y$.

::: proposition prop:shfc-direct-image (Các quy tắc cho ảnh trực tiếp bậc cao) {lean="none: Mathlib có ảnh trực tiếp của các môđun, còn phát biểu về các hàm tử dẫn xuất của nó được để lại cho một lượt sau"}
Cho $f : X \to Y$ là một cấu xạ của các không gian vành, $\mathcal{F}$ là một $\mathcal{O}_X$-môđun và $i \geq 0$.

1. Bó $R^if_\ast\mathcal{F}$ là bó hóa của tiền bó $V \mapsto H^i(f^{-1}(V), \mathcal{F})$. Có thể tính bó này bằng một giải thức bất kỳ của $\mathcal{F}$ gồm các môđun nhão. Xem như bó nhóm abel, nó là $R^if_\ast$ của A10. Nếu $\mathcal{F}$ là nhão thì $R^if_\ast\mathcal{F} = 0$ với $i > 0$.
2. Với $V \subseteq Y$ là mở và $g : f^{-1}(V) \to V$ là thu hẹp của $f$, ta có $(R^if_\ast\mathcal{F})|_V = R^ig_\ast(\mathcal{F}|_{f^{-1}(V)})$.
3. Nếu $f$ là một phép đồng phôi lên một tập con đóng của $Y$, chẳng hạn một phép nhúng đóng, thì $R^if_\ast\mathcal{F} = 0$ với $i > 0$.
:::

::: proof

1. Cho $\mathcal{F} \to \mathcal{G}^\bullet$ là một giải thức gồm các môđun nhão. Bó đối đồng điều bậc $i$ của phức $f_\ast\mathcal{G}^\bullet$ là bó hóa của tiền bó $V \mapsto H^i(\mathcal{G}^\bullet(f^{-1}(V)))$, và nhóm này là $H^i(f^{-1}(V), \mathcal{F})$ theo @thm:drvf-flasque. Một giải thức nội xạ thuộc loại này (@lem:shfc-injective-flasque), và nó tính $R^if_\ast\mathcal{F}$. Với $\mathcal{F}$ nhão, tiền bó bằng $0$ ở các bậc $i > 0$. Vậy các môđun nhão là acyclic đối với $f_\ast$, và mọi giải thức gồm các môđun ấy đều tính được $R^if_\ast$ (@thm:drvf-acyclic). Trong A10 có cùng mô tả này cho các bó nhóm abel (@thm:grss-leray).
2. Cả hai vế đều là bó hóa của cùng một tiền bó trên $V$.
3. Trong trường hợp này $f_\ast$ là khớp: các thớ của ảnh là các thớ của $\mathcal{F}$ tại các điểm của $f(X)$, và bằng $0$ tại các điểm khác.
:::

Theo phần 2, bạn có thể tính $R^if_\ast\mathcal{F}$ trên từng tập của một phủ mở của $Y$. Đó là cách các chương sau nghiên cứu bó này: trước hết, các chương ấy xét $Y$ afin.

## Từ đích quay về nguồn

Các bó $R^qf_\ast\mathcal{F}$ và nhóm $H^n(X, \mathcal{F})$ được nối với nhau bằng dãy phổ Leray $E_2^{p,q} = H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-leray). Trong chương này, hai hệ quả của nó là đủ.

::: corollary cor:shfc-leray (Hai đầu của dãy phổ Leray) {lean="none: phát biểu dùng ảnh trực tiếp bậc cao, mà thư viện này chưa phát biểu"}
Cho $f : X \to Y$ là một cấu xạ của các không gian vành và $\mathcal{F}$ là một $\mathcal{O}_X$-môđun.

1. Nếu $R^qf_\ast\mathcal{F} = 0$ với mọi $q > 0$ thì $H^i(X, \mathcal{F}) \cong H^i(Y, f_\ast\mathcal{F})$ với mọi $i \geq 0$. Đẳng cấu này là tuyến tính trên $\Gamma(Y, \mathcal{O}_Y)$.
2. Không cần giả thiết nào, ta có dãy khớp
$$ 0 \to H^1(Y, f_\ast\mathcal{F}) \to H^1(X, \mathcal{F}) \to H^0(Y, R^1f_\ast\mathcal{F}) \to H^2(Y, f_\ast\mathcal{F}) \to H^2(X, \mathcal{F}) . $$ {#eq:shfc-low-corner}
:::

::: proof

1. Trong dãy phổ, chỉ hàng $q = 0$ khác không (@fig:shfc-leray). Mọi vi phân đều bắt đầu hoặc kết thúc ở một số không, nên $E_2^{i,0} = E_\infty^{i,0} = H^i(X, \mathcal{F})$. Bạn cũng có thể thấy điều này trên một giải thức, và cách này cho ta cấu trúc tuyến tính. Cho $\mathcal{F} \to \mathcal{G}^\bullet$ là một giải thức gồm các môđun nhão. Phức $f_\ast\mathcal{G}^\bullet$ có các bó đối đồng điều $R^qf_\ast\mathcal{F}$, nên là một giải thức của $f_\ast\mathcal{F}$, và các số hạng của nó là nhão. Cả hai nhóm đều là đối đồng điều của $\Gamma(Y, f_\ast\mathcal{G}^\bullet) = \Gamma(X, \mathcal{G}^\bullet)$.
2. Đây là @eq:grss-five-term cho các hàm tử $f_\ast$ và $\Gamma(Y, -)$.
:::

::: figure fig:shfc-leray {fig=g14-shfc-leray width=0.95}
Trang $E_2$ của dãy phổ Leray. Trái: góc thấp, với vi phân duy nhất quyết định một lớp của $H^0(Y, R^1f_\ast\mathcal{F})$ có đến từ $H^1(X, \mathcal{F})$ hay không. Phải: chỉ hàng $q = 0$ khác không. Vậy hàng này là đối đồng điều của $X$.
:::

::: example ex:shfc-double-cover (Một phủ kép của đường thẳng)
Cho $k$ là một trường có đặc số khác $2$ và $f : X \to Y$ là cấu xạ $\mathbb{A}^1_k \to \mathbb{A}^1_k$, $t \mapsto s = t^2$. Một đa thức theo $t$ viết được dưới dạng $a(s) + b(s)t$ theo đúng một cách. Vậy $f_\ast\mathcal{O}_X = \mathcal{O}_Y \oplus \mathcal{O}_Y t$. Môđun này tự do có hạng $2$, và mỗi thớ của $f$ có bậc $2$.

Các thớ là hữu hạn, nhưng $R^1f_\ast$ không nhất thiết triệt tiêu đối với một bó nhóm abel. Đặt $\mathcal{F} = j_!\underline{\mathbb{Z}}_U$ với $U = X \setminus \{1, -1\}$. Khi đó $H^1(X, \mathcal{F}) = \mathbb{Z}$ theo @ex:shfc-sharp. Với một tập mở khác rỗng $V$ của $Y$, ta tính theo cùng cách đó trên $f^{-1}(V)$. Nếu $1 \in V$ thì $f^{-1}(V)$ chứa cả hai điểm, và $H^1(f^{-1}(V), \mathcal{F}) = \mathbb{Z}$. Nếu $1 \notin V$ thì $\mathcal{F}$ là bó hằng trên $f^{-1}(V)$, và $H^1(f^{-1}(V), \mathcal{F}) = 0$. Vậy $R^1f_\ast\mathcal{F}$ là bó chọc trời $\mathbb{Z}$ tại điểm $1$ của $Y$.

Các lát cắt của $f_\ast\mathcal{F}$ trên một tập mở khác rỗng $V$ là $0$ nếu $1 \in V$ và là $\mathbb{Z}$ nếu $1 \notin V$. Đây là bó thác triển bởi 0 của $\underline{\mathbb{Z}}$ từ $Y \setminus \{1\}$. Với một điểm thì không thiếu chiều nào, nên $H^1(Y, f_\ast\mathcal{F}) = 0$. Dãy @eq:shfc-low-corner là $0 \to 0 \to \mathbb{Z} \to \mathbb{Z} \to 0$: lớp trên $X$ được thấy trên một điểm của $Y$.
:::

## Những điều ta chưa biết

Ta chưa biết liệu $H^i(X, \mathcal{F}) = 0$ có đúng cho một bó tựa mạch lạc trên một lược đồ afin hay không. Ta đã tìm được các không gian con của $H^1(\mathbb{P}^1_k, \mathcal{O}(-r))$, nhưng chưa tìm được chính các nhóm ấy. Chương 2 chứng minh rằng các lược đồ afin không có đối đồng điều bậc cao. Khi đó một phủ gồm hữu hạn tập mở afin cho ta một phức đủ nhỏ để tính toán.

::: check chk:shfc-direct-images

1. Cho $j : U \to X$ là phép bao hàm của điểm mở trong không gian của @ex:shfc-two-point. Tính $j_\ast\mathcal{F}$ và $R^ij_\ast\mathcal{F}$ với mọi $i > 0$.
2. Cho $f : X \to Y$ và $g : Y \to W$ là các cấu xạ của các không gian vành sao cho $R^if_\ast\mathcal{F} = 0$ với $i > 0$. Chỉ ra rằng $R^i(gf)_\ast\mathcal{F} \cong R^ig_\ast(f_\ast\mathcal{F})$.
3. Trong @ex:shfc-double-cover, lấy $U = X \setminus \{0\}$. Tính $R^1f_\ast(j_!\underline{\mathbb{Z}}_U)$ và $H^1(X, j_!\underline{\mathbb{Z}}_U)$.
:::
