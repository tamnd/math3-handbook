---
title: "Làm việc với dãy khớp dài"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/03-shfc-sequences.md
source_hash: "dd6b46ee"
translator: agent
reviewed_by: ""
---

Phần lớn các phép tính với đối đồng điều của bó bắt đầu bằng một dãy khớp ngắn $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$. Bạn đặt bó mà bạn muốn biết bên cạnh hai bó mà bạn biết rõ hơn. Mục này cho thấy những dãy như vậy đến từ đâu.

## Đọc dãy khớp

Dãy khớp dài được vẽ thành một cầu thang trong @fig:shfc-sequence. Tính khớp cho ta ba quy tắc, và mỗi quy tắc chỉ cần đến một vài nhóm trong dãy.

::: figure fig:shfc-sequence {fig=g14-shfc-sequence width=0.95}
Dãy khớp dài của $0 \to \mathcal{F} \to \mathcal{G} \to \mathcal{H} \to 0$. Mỗi hàng là một bậc, và các cấu xạ nối $\delta$ đi từ cuối một hàng đến đầu hàng tiếp theo. Bước được đánh dấu là bước quyết định một lát cắt của $\mathcal{H}$ có nâng được lên một lát cắt của $\mathcal{G}$ hay không.
:::

1. *Nâng.* Đối hạt nhân của $H^0(X, \mathcal{G}) \to H^0(X, \mathcal{H})$ là một môđun con của $H^1(X, \mathcal{F})$. Môđun con này là toàn bộ $H^1(X, \mathcal{F})$ nếu $H^1(X, \mathcal{G}) = 0$.
2. *Giữa hai số không.* Nếu $H^i(X, \mathcal{F}) = 0$ và $H^i(X, \mathcal{H}) = 0$ thì $H^i(X, \mathcal{G}) = 0$.
3. *Dịch chuyển.* Nếu $H^i(X, \mathcal{G}) = 0$ và $H^{i+1}(X, \mathcal{G}) = 0$ thì $\delta : H^i(X, \mathcal{H}) \to H^{i+1}(X, \mathcal{F})$ là một đẳng cấu. Đây là phép [[dimension-shifting|dịch chuyển số chiều]].

Quy tắc 2 chỉ xét một bậc. Ta sẽ dùng quy tắc này với một $i$ cố định và không cần biết gì về các bậc khác.

## Nguồn thứ nhất: các lược đồ con đóng

Cho $i : Z \to X$ là một lược đồ con đóng với bó iđêan $\mathcal{I}_Z$. Nguồn thứ nhất là dãy @eq:qcoh-ideal-sequence, tức là dãy $0 \to \mathcal{I}_Z \to \mathcal{O}_X \to i_\ast\mathcal{O}_Z \to 0$. Dãy này so sánh các hàm trên $X$ với các hàm trên $Z$. Bó thứ ba là một bó trên $X$, nhưng đối đồng điều của nó là đối đồng điều trên $Z$. Theo @prop:drvf-closed, với mỗi $\mathcal{O}_Z$-môđun $\mathcal{G}$ có một đẳng cấu tự nhiên
$$ H^i(X, i_\ast\mathcal{G}) \cong H^i(Z, \mathcal{G}) \qquad (i \geq 0) . $$ {#eq:shfc-closed}
Đẳng cấu này tuyến tính trên $\Gamma(X, \mathcal{O}_X)$. Để thấy điều đó, ta lấy một giải thức của $\mathcal{G}$ gồm các $\mathcal{O}_Z$-môđun nhão. Với một tập con đóng, hàm tử $i_\ast$ là khớp, nó gửi các bó nhão đến các bó nhão, và $\Gamma(X, i_\ast\mathcal{G}^n) = \Gamma(Z, \mathcal{G}^n)$. Vậy cả hai vế đều là đối đồng điều của cùng một phức. Vì lý do này, ta thường viết $\mathcal{G}$ thay cho $i_\ast\mathcal{G}$.

Dãy vẫn khớp sau khi lấy tích tensor với một [[invertible-sheaf|bó khả nghịch]] $\mathcal{L}$, vì $\mathcal{L}$ đẳng cấu địa phương với $\mathcal{O}_X$. Vậy ta cũng có dãy $0 \to \mathcal{I}_Z \otimes \mathcal{L} \to \mathcal{L} \to \mathcal{L}|_Z \to 0$, trong đó $\mathcal{L}|_Z = i_\ast i^\ast\mathcal{L}$. Dãy này so sánh các lát cắt của một phân thớ đường trên $X$ với các lát cắt của nó trên $Z$.

## Nguồn thứ hai: một lát cắt của một phân thớ đường

Cho $\mathcal{L}$ là một bó khả nghịch trên $X$, và cho $s \in \Gamma(X, \mathcal{L})$ là một lát cắt *chính quy*: một cách địa phương, $s = f \cdot e$ với một cơ sở $e$ và một hàm $f$ không phải là ước của không. Gọi $D = Z(s)$ là lược đồ con đóng các không điểm của $s$. Theo @prop:lbd-zeros, đây là một ước Cartier hữu hiệu, và bó iđêan của nó đẳng cấu với $\mathcal{L}^{-1}$ qua phép nhân với $s$. Ta được hai dãy:
$$ 0 \to \mathcal{L}^{-1} \xrightarrow{\ s\ } \mathcal{O}_X \to \mathcal{O}_D \to 0 , \qquad 0 \to \mathcal{O}_X \xrightarrow{\ s\ } \mathcal{L} \to \mathcal{L}|_D \to 0 . $$ {#eq:shfc-section}
Dãy thứ hai là dãy thứ nhất sau khi lấy tích tensor với $\mathcal{L}$. Dãy đầu tiên của Mục 1.1 thuộc loại này, với $s = xy$ và $\mathcal{L} = \mathcal{O}(2)$.

::: example ex:shfc-points (Các giá trị tại r điểm của đường thẳng)
Cho $X = \mathbb{P}^1_k$, và cho $Z$ là một tập gồm $r \geq 1$ điểm khác nhau có tọa độ thuộc $k$. Một tích $s$ của $r$ dạng tuyến tính triệt tiêu tại các điểm này, mỗi điểm đều với cấp một. Với mọi số nguyên $d$, lát cắt $s$ cho ta dãy
$$ 0 \to \mathcal{O}(d - r) \xrightarrow{\ s\ } \mathcal{O}(d) \to \mathcal{O}(d)|_Z \to 0 . $$ {#eq:shfc-points}
Bó ở bên phải có không gian các lát cắt là $k^r$, mỗi điểm ứng với một giá trị. Theo @thm:qcoh-sections, không gian $\Gamma(X, \mathcal{O}(d))$ các dạng bậc $d$ có số chiều $d + 1$ với $d \geq 0$, và bằng $0$ với $d < 0$.

Cho $0 \leq d < r$. Một dạng khác không có bậc $d$ có nhiều nhất $d$ không điểm, nên ánh xạ $\Gamma(X, \mathcal{O}(d)) \to k^r$ là đơn ánh. Theo quy tắc 1, không gian $H^1(X, \mathcal{O}(d - r))$ chứa một không gian con có số chiều $r - d - 1$. Với $d = 0$, đây là phép đếm của Mục 1.1: hai điểm thiếu $1$ chiều và ba điểm thiếu $2$ chiều. Với $d = r - 1$ thì không thiếu gì. Có đúng một dạng bậc $r - 1$ nhận $r$ giá trị cho trước, và đó là công thức nội suy Lagrange. Với $d = -1$ thì không có dạng nào, và $H^1(X, \mathcal{O}(-1 - r))$ chứa $k^r$.
:::

## Nguồn thứ ba: một bộ lọc

Một bó thường được dựng từ các tầng. Khi đó các tầng kiểm soát đối đồng điều của bó.

::: lemma lem:shfc-filtration (Các tầng) {lean="none: phát biểu được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathcal{F}$ là một bó nhóm abel trên một không gian $X$ với một bộ lọc hữu hạn gồm các bó con
$$ 0 = \mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots \subseteq \mathcal{F}_m = \mathcal{F} . $$ {#eq:shfc-filtration}
Cố định một số nguyên $i \geq 0$.

1. Nếu $H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1}) = 0$ với $j = 1, \dots, m$ thì $H^i(X, \mathcal{F}) = 0$.
2. Giả sử các $\mathcal{F}_j$ là các bó không gian vectơ trên một trường $k$, với các phép bao hàm $k$-tuyến tính. Khi đó $\dim_k H^i(X, \mathcal{F}) \leq \sum_{j=1}^m \dim_k H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1})$.
:::

::: proof
Ta dùng các dãy
$$ 0 \to \mathcal{F}_{j-1} \to \mathcal{F}_j \to \mathcal{F}_j/\mathcal{F}_{j-1} \to 0 \qquad (j = 1, \dots, m) $$ {#eq:shfc-layers}
lần lượt, từng dãy một. Đoạn $H^i(X, \mathcal{F}_{j-1}) \to H^i(X, \mathcal{F}_j) \to H^i(X, \mathcal{F}_j/\mathcal{F}_{j-1})$ là khớp. Vậy $H^i(X, \mathcal{F}_j) = 0$ nếu hai nhóm ở hai bên bằng $0$, và trong phần 2, số chiều của nó không vượt quá tổng hai số chiều của chúng. Bước đầu là $H^i(X, \mathcal{F}_0) = 0$, và phép quy nạp theo $j$ kết thúc với $\mathcal{F}_m = \mathcal{F}$. Trong phần 2, các dãy là những dãy môđun trên bó hằng $\underline{k}$, nên mọi ánh xạ là $k$-tuyến tính.
:::

Phép quy nạp với ba tầng được minh họa trong @fig:shfc-filtration.

::: figure fig:shfc-filtration {fig=g14-shfc-filtration width=0.95}
Một bó $\mathcal{F}$ có ba tầng, và hai dãy dựng nên bó đó. Trước hết, $\mathcal{F}_1$ và tầng thứ hai cho ta $\mathcal{F}_2$, sau đó $\mathcal{F}_2$ và tầng thứ ba cho ta $\mathcal{F}$. Nếu mọi tầng có $H^i = 0$ với một $i$ cố định thì số không đi lên qua cả hai dãy.
:::

Trong phần 2, không thể thay dấu $\leq$ bằng dấu $=$. Một cấu xạ nối giữa hai tầng có thể khử một lớp ở bậc $i$ với một lớp ở bậc $i + 1$, và một bài tập dựng một bó như vậy.

Bổ đề được dùng chủ yếu cho các lược đồ có hàm lũy linh. Cho $\mathcal{J}$ là một bó iđêan tựa mạch lạc trên $X$ sao cho $\mathcal{J}^r = 0$ với một $r \geq 1$ nào đó. Lược đồ con đóng $X_0$ của nó có cùng các điểm với $X$, vì một hàm lũy linh thuộc mọi iđêan nguyên tố. Trên một lược đồ Noether $X$, bó iđêan gồm mọi hàm lũy linh có dạng này, và khi đó $X_0 = X_{\mathrm{red}}$. Thật vậy, $X$ được phủ bởi hữu hạn tập mở afin, và trên mỗi tập đó iđêan có hữu hạn phần tử sinh.

::: proposition prop:shfc-thickening (Các hàm lũy linh) {lean="none: phát biểu dùng đối đồng điều của các bó tựa mạch lạc, mà Mathlib không có"}
Cho $X$ là một lược đồ, $\mathcal{J}$ là một bó iđêan tựa mạch lạc sao cho $\mathcal{J}^r = 0$ với một $r \geq 1$ nào đó, và $X_0$ là lược đồ con đóng của $\mathcal{J}$. Cố định một số nguyên $i > 0$. Các khẳng định sau tương đương.

1. Ta có $H^i(X_0, \mathcal{G}) = 0$ với mọi bó tựa mạch lạc $\mathcal{G}$ trên $X_0$.
2. Ta có $H^i(X, \mathcal{F}) = 0$ với mọi bó tựa mạch lạc $\mathcal{F}$ trên $X$.

Nếu $X$ là Noether thì kết quả vẫn đúng khi thay “tựa mạch lạc” bằng “mạch lạc” trong cả hai khẳng định.
:::

::: proof
Gọi $\iota : X_0 \to X$ là phép nhúng đóng. Giả sử có 2, và cho $\mathcal{G}$ là một bó tựa mạch lạc trên $X_0$. Khi đó $\iota_\ast\mathcal{G}$ là tựa mạch lạc trên $X$, và nó là mạch lạc nếu $X$ là Noether và $\mathcal{G}$ là mạch lạc. Theo @eq:shfc-closed, ta được $H^i(X_0, \mathcal{G}) = H^i(X, \iota_\ast\mathcal{G}) = 0$.

Giả sử có 1, và cho $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Với $m \geq 0$, gọi $\mathcal{J}^m\mathcal{F}$ là ảnh của $\mathcal{J}^{\otimes m} \otimes \mathcal{F} \to \mathcal{F}$. Ảnh này là tựa mạch lạc (@prop:qcoh-operations). Trên một tập mở afin $\operatorname{Spec} A$ với $\mathcal{F} = \widetilde{M}$ và $\mathcal{J} = \widetilde{J}$, nó là bó của môđun $J^mM$. Ta được bộ lọc
$$ 0 = \mathcal{J}^r\mathcal{F} \subseteq \mathcal{J}^{r-1}\mathcal{F} \subseteq \cdots \subseteq \mathcal{J}\mathcal{F} \subseteq \mathcal{F} . $$ {#eq:shfc-powers}
Các tầng $\mathcal{Q}_m = \mathcal{J}^m\mathcal{F}/\mathcal{J}^{m+1}\mathcal{F}$ của bộ lọc là tựa mạch lạc, và $\mathcal{J}\mathcal{Q}_m = 0$. Vậy $\mathcal{O}_X$ tác động trên $\mathcal{Q}_m$ qua $\mathcal{O}_X/\mathcal{J} = \iota_\ast\mathcal{O}_{X_0}$. Hai không gian $X_0$ và $X$ trùng nhau, nên $\mathcal{Q}_m = \iota_\ast\mathcal{G}_m$ với một $\mathcal{O}_{X_0}$-môđun $\mathcal{G}_m$. Trên $\operatorname{Spec} A$, đó là bó của $A/J$-môđun $J^mM/J^{m+1}M$ trên $\operatorname{Spec} A/J$, nên $\mathcal{G}_m$ là tựa mạch lạc. Theo 1 và @eq:shfc-closed, ta có $H^i(X, \mathcal{Q}_m) = H^i(X_0, \mathcal{G}_m) = 0$ với mọi $m$. Bây giờ @lem:shfc-filtration cho ta $H^i(X, \mathcal{F}) = 0$.

Nếu $X$ là Noether và $\mathcal{F}$ là mạch lạc thì $M$ hữu hạn sinh trên vành Noether $A$. Các môđun con của $M$ và các thương của chúng cũng vậy, nên mọi bó trong chứng minh đều mạch lạc.
:::

Chứng minh cần giả thiết rằng nhóm đối đồng điều bằng $0$ với mọi bó $\mathcal{G}$ trên $X_0$, chứ không chỉ với $\mathcal{O}_{X_0}$. Cho $X_0$ là một lược đồ với một bó khả nghịch $\mathcal{L}$, và cho $X$ là cùng không gian đó với bó vành $\mathcal{O}_{X_0} \oplus \mathcal{L}\varepsilon$, trong đó $\varepsilon^2 = 0$. Khi đó $H^i(X, \mathcal{O}_X) = H^i(X_0, \mathcal{O}_{X_0}) \oplus H^i(X_0, \mathcal{L})$. Với $X_0 = \mathbb{P}^1_k$ và $\mathcal{L} = \mathcal{O}(-2)$, hạng tử thứ hai khác không khi $i = 1$, bất kể hạng tử thứ nhất là gì.

## Hai tập mở

Công cụ thứ tư không thay đổi bó mà cắt không gian. Với $X = U \cup V$, trong đó $U$ và $V$ là mở, ta có dãy Mayer-Vietoris của @thm:drvf-mayer-vietoris.

::: example ex:shfc-two-origins (Đường thẳng có hai gốc)
Cho $X$ là đường thẳng có hai gốc trên một trường $k$ (@ex:schm-two-origins). Đây là hợp của hai tập mở $U_1$ và $U_2$, cả hai đều bằng $\mathbb{A}^1_k = \operatorname{Spec} k[t]$, và $U_1 \cap U_2$ là đường thẳng bỏ đi gốc của nó. Phần đầu của dãy Mayer-Vietoris đối với $\mathcal{O}_X$ là
$$ 0 \to \Gamma(X, \mathcal{O}_X) \to k[t] \oplus k[t] \xrightarrow{\ (f, g) \mapsto f - g\ } k[t, t^{-1}] \xrightarrow{\ \delta\ } H^1(X, \mathcal{O}_X) . $$ {#eq:shfc-two-origins}
Vậy $\Gamma(X, \mathcal{O}_X) = k[t]$, và không có hàm nào phân biệt được hai gốc. Ảnh của ánh xạ ở giữa là $k[t]$. Vậy $H^1(X, \mathcal{O}_X)$ chứa không gian $k[t, t^{-1}]/k[t]$, có cơ sở vô hạn $t^{-1}, t^{-2}, \dots$.

Hãy so sánh với đường thẳng $\mathbb{P}^1_k$. Hai tập mở của nó được dán theo $t \mapsto t^{-1}$, nên ánh xạ ở giữa là $k[t] \oplus k[t^{-1}] \to k[t, t^{-1}]$. Ánh xạ này là toàn ánh, và ta không thấy lớp nào.
:::

Trong cả hai trường hợp, số hạng tiếp theo của dãy là $H^1(\mathbb{A}^1_k, \mathcal{O})^2$. Chương 2 chứng minh rằng nhóm này bằng $0$. Vậy ta đã thấy mọi lớp.

::: check chk:shfc-sequences

1. Giả sử $H^i(X, \mathcal{F}) = 0$ với mọi $i > 0$. Bạn biết gì về ánh xạ $H^i(X, \mathcal{G}) \to H^i(X, \mathcal{H})$ với $i = 0$ và với $i > 0$?
2. Trong @ex:shfc-points, lấy $r = 4$ và $d = 1$. Với các điểm $(1 : 0)$, $(1 : 1)$, $(1 : -1)$, $(0 : 1)$ và đặc số khác $2$, hãy nêu một vectơ của $k^4$ không phải là vectơ giá trị của dạng tuyến tính nào. Dùng các giá trị của $\alpha x + \beta y$ tại các tọa độ này.
3. Cho $X = \operatorname{Spec} k[t]/(t^3)$ và $\mathcal{J}$ là bó của iđêan $(t)$. Viết bộ lọc @eq:shfc-powers với $\mathcal{F} = \mathcal{O}_X$ và nêu các tầng của nó.
:::
