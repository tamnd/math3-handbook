---
title: "Họ là ánh xạ"
source: content/F11-homotopy-type-theory/04-univalence-and-function-extensionality/07-uafe-families.md
source_hash: "e3cbdccb"
translator: agent
reviewed_by: ""
---

Một họ $P : A \to \mathcal{U}$ cho một ánh xạ đi vào $A$: phép chiếu từ không gian toàn phần của nó. Một ánh xạ $f : X \to A$ cho một họ trên $A$: các thớ của nó. Chương 3 đã chứng minh một nửa của vòng đi và về mà không dùng tiên đề nào. Các thớ của phép chiếu là các kiểu $P(a)$, và không gian toàn phần của các thớ của $f$ là $X$, sai khác một tương đương (@prop:eqvt-fibre-projection, @prop:eqvt-total-fibres). Với tính đơn trị, các tương đương này trở thành các đường, và hai phép dựng trở thành nghịch đảo của nhau.

## Thớ và không gian toàn phần

Cố định $A : \mathcal{U}_i$. Hai kiểu của mục này là

$$ A \to \mathcal{U}_i \qquad \text{và} \qquad \sum_{X : \mathcal{U}_i} (X \to A). $$

Cả hai đều nằm trong $\mathcal{U}_{i+1}$, cao hơn $A$ một vũ trụ, vì $\mathcal{U}_i : \mathcal{U}_{i+1}$. Các thớ $\mathrm{fib}_f(a)$ và các không gian toàn phần $\sum_{a : A} P(a)$ vẫn ở trong $\mathcal{U}_i$. Định nghĩa

$$ \chi(X, f) := \lambda a.\, \mathrm{fib}_f(a), \qquad \psi(P) := \Bigl(\sum_{a : A} P(a), \ \mathrm{pr}_1\Bigr). $$

::: theorem thm:uafe-families-maps (Họ là ánh xạ) {lean="none: univalence is false in Lean, so the statement in Lean is empty"}
Với $A : \mathcal{U}_i$, các ánh xạ $\chi$ và $\psi$ là các tương đương nghịch đảo của nhau
$$ \Bigl(\sum_{X : \mathcal{U}_i} (X \to A)\Bigr) \simeq (A \to \mathcal{U}_i). $$
Chứng minh dùng tiên đề cho $\mathcal{U}_i$ và cho $\mathcal{U}_{i+1}$.
:::

Kế hoạch có hai phần, mỗi hợp thành một phần. Với $\chi \circ \psi$, ta so sánh hai họ trên $A$ tại từng điểm, dùng tính đơn trị cho mỗi thớ rồi dùng tính ngoại diên cho các họ. Với $\psi \circ \chi$, ta so sánh hai cặp $(Y, k)$ và $(X, f)$. Một đường giữa chúng là một đường $Y = X$, ở đây là $\mathrm{ua}$ của một tương đương, cùng với một đường nằm trên nó. Kết quả tính phép vận chuyển dọc theo $\mathrm{ua}$ cho phần thứ hai.

::: proof
Phần 1. Cho $P : A \to \mathcal{U}_i$. Khi đó $\chi(\psi(P)) \equiv \lambda a.\, \mathrm{fib}_{\mathrm{pr}_1}(a)$. @prop:eqvt-fibre-projection cho một tương đương $\mathrm{fib}_{\mathrm{pr}_1}(a) \simeq P(a)$ với mỗi $a$. Tiên đề cho $\mathcal{U}_i$ biến nó thành một đường $\mathrm{fib}_{\mathrm{pr}_1}(a) = P(a)$ trong $\mathcal{U}_i$. Các đường này tạo thành một đồng luân giữa hai hàm $A \to \mathcal{U}_i$. Các kiểu $A$ và $\mathcal{U}_i$ đều nằm trong $\mathcal{U}_{i+1}$, nên @thm:uafe-funext, với tiên đề cho $\mathcal{U}_{i+1}$, cho một đường $\chi(\psi(P)) = P$.

Phần 2. Cho $f : X \to A$, và đặt $Y := \sum_{a : A} \mathrm{fib}_f(a)$. Khi đó $\psi(\chi(X, f)) \equiv (Y, \mathrm{pr}_1)$. Gọi $e : Y \simeq X$ là tương đương của @prop:eqvt-total-fibres, với $e((a, (x, q))) := x$, và đặt $p := \mathrm{ua}(e) : Y = X$. Theo @thm:pths-sigma-paths, chỉ cần đưa ra một đường
$$ \mathrm{transport}^{Z \mapsto (Z \to A)}(p, \mathrm{pr}_1) = f. $$
Ta tính vế trái tại $v : X$ theo bốn bước.

Bước 1. Dùng @prop:pths-transport-functions, với họ $Z \mapsto Z$ ở miền xác định và họ hằng $A$ ở miền đích. Mệnh đề này cho một đường từ vế trái tới $\lambda v.\, \mathrm{transport}^{Z \mapsto A}(p, \mathrm{pr}_1(w_v))$, trong đó $w_v := \mathrm{transport}^{Z \mapsto Z}(p^{-1}, v)$. Phép vận chuyển trong một họ hằng không làm gì cả, sai khác một đường (@exr:pths-transport-const), nên tại $v$ ta tới được $\mathrm{pr}_1(w_v)$.

Bước 2. Với mỗi $w : Y$ có một đường $\mathrm{pr}_1(w) = f(e(w))$. Nhờ quy nạp Σ, lấy $w \equiv (a, (x, q))$ với $q : f(x) = a$. Khi đó $\mathrm{pr}_1(w) \equiv a$ và $f(e(w)) \equiv f(x)$, và $q^{-1}$ là đường cần tìm.

Bước 3. Có một đường $e(w_v) = v$. Theo phần 1 của @lem:uafe-transport-ua, có một đường từ $e(w_v)$ tới $\mathrm{transport}^{Z \mapsto Z}(p, w_v)$, và phần 2 của @prop:pths-transport-laws cho một đường từ đó tới $v$.

Bước 4. Các bước 1 đến 3 và $\mathrm{ap}_f$ của bước 3 cho một đường từ vế trái tại $v$ tới $f(v)$, với mỗi $v : X$. Đây là các hàm $X \to A$ giữa các kiểu của $\mathcal{U}_i$. @thm:uafe-funext, với tiên đề cho $\mathcal{U}_i$, cho đường giữa các hàm mà ta cần.

Vậy $\psi$ là một nghịch đảo của $\chi$ kèm hai đồng luân, và phần 2 của @lem:eqvt-biinv-inverse cho $\mathrm{biinv}(\chi)$.
:::

@fig:uafe-families cho thấy hai chiều với một ánh xạ giữa các kiểu hữu hạn.

::: figure fig:uafe-families {fig=f11-uafe-families width=0.85}
Một ánh xạ $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ ở bên trái, và họ các thớ của nó ở bên phải. Thớ trên $a$ là cột của các điểm $x$ với $f(x) = a$. Theo chiều ngược lại, không gian toàn phần của các cột, cùng với phép chiếu tới $\mathrm{Fin}(3)$, cho lại ánh xạ này, sai khác tương đương của @prop:eqvt-total-fibres.
:::

::: example ex:uafe-family-fin (Một họ trên Fin 3)
Cho $f : \mathrm{Fin}(5) \to \mathrm{Fin}(3)$ có các giá trị $0, 0, 1, 2, 2$ tại $0, 1, 2, 3, 4$. Họ $\chi(\mathrm{Fin}(5), f)$ có thớ $\mathrm{fib}_f(0)$ với hai phần tử $(0, \mathrm{refl})$ và $(1, \mathrm{refl})$. Thớ $\mathrm{fib}_f(1)$ có một phần tử $(2, \mathrm{refl})$, và $\mathrm{fib}_f(2)$ có hai phần tử $(3, \mathrm{refl})$ và $(4, \mathrm{refl})$. Sai khác các đường, không có phần tử nào khác. Theo @thm:pths-coproduct, áp dụng cho $\mathrm{Fin}(3) = ((\mathbf{0} + \mathbf{1}) + \mathbf{1}) + \mathbf{1}$, mỗi kiểu đường giữa hai phần tử của $\mathrm{Fin}(3)$ là rỗng hoặc co rút được. Không gian toàn phần có $2 + 1 + 2 = 5$ phần tử, và $e$ của chứng minh đưa chúng về $0, \dots, 4$. Chương trình của `examples/F11/univalence` tính cỡ các thớ của tất cả $3^5 = 243$ ánh xạ và kiểm tra rằng tổng của chúng luôn là $5$.
:::

## Họ phổ dụng

Kiểu $\mathcal{U}_\bullet := \sum_{X : \mathcal{U}_i} X$ của các kiểu có điểm gốc (@def:pths-pointed) có phép chiếu $\mathrm{pr}_1 : \mathcal{U}_\bullet \to \mathcal{U}_i$. Thớ của nó trên $X$ là chính $X$, sai khác một tương đương, theo @prop:eqvt-fibre-projection cho họ $X \mapsto X$. Áp dụng @thm:uafe-families-maps ở vũ trụ cao hơn một bậc, với $A := \mathcal{U}_i : \mathcal{U}_{i+1}$. Khi đó $\mathrm{pr}_1$ tương ứng với họ $X \mapsto X$ trên $\mathcal{U}_i$.

::: remark rem:uafe-object-classifier (Bộ phân loại các họ)
Với mỗi họ $P : A \to \mathcal{U}$, phép chiếu $\sum_{a : A} P(a) \to A$ là một tích thớ của $\mathrm{pr}_1 : \mathcal{U}_\bullet \to \mathcal{U}$ dọc theo $P$, theo nghĩa của @def:eqvt-pullback [@hottbook2013, Section 4.8]. Ta phát biểu điều này mà không chứng minh. Vậy mỗi ánh xạ đi vào $A$ với các thớ trong $\mathcal{U}$ là một tích thớ của cùng một ánh xạ $\mathrm{pr}_1$, dọc theo một ánh xạ $A \to \mathcal{U}$. Theo @thm:uafe-families-maps, ánh xạ này là duy nhất, sai khác một đường. Ánh xạ $P : A \to \mathcal{U}$ là **ánh xạ phân loại của một họ kiểu**. Với một ánh xạ $f$ đi vào $A$, ánh xạ phân loại là $a \mapsto \mathrm{fib}_f(a)$. F10 có cùng bức tranh cho một topos: ở đó, bộ phân loại vật con giữ vai trò của $\mathcal{U}_\bullet \to \mathcal{U}$ đối với các ánh xạ một-một.
:::

Họ và ánh xạ là hai cách nhìn của cùng một thứ. Chương 3 thường phải tự chuyển từ cách nhìn này sang cách nhìn kia, còn từ đây ta có thể tự do đi lại giữa chúng.

::: check chk:uafe-families

1. Vì sao $A \to \mathcal{U}_i$ nằm trong $\mathcal{U}_{i+1}$ chứ không nằm trong $\mathcal{U}_i$?
2. Trong phần 1 của chứng minh, tiên đề cho $\mathcal{U}_{i+1}$ được dùng ở đâu, và tiên đề cho $\mathcal{U}_i$ được dùng ở đâu?
3. Hãy đưa ra họ $\chi(\mathrm{Fin}(2), f)$ cho ánh xạ hằng $f : \mathrm{Fin}(2) \to \mathrm{Fin}(3)$ với giá trị $1$. Các thớ của nó có cỡ bao nhiêu?
:::
