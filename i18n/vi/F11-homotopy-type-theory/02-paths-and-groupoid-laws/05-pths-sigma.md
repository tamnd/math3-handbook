---
title: "Các đường giữa các cặp và trong các tích"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/05-pths-sigma.md
source_hash: "423b0612"
translator: agent
reviewed_by: ""
---

Một điểm của $\sum_{x : A} P(x)$ là một điểm $x$ của đáy cùng với một điểm $u$ của thớ phía trên nó. Một đường giữa hai điểm như vậy phải đưa điểm ở đáy đi dọc theo một đường $p$, và đưa điểm trong thớ đi dọc theo một đường nằm trên $p$. Mục này chứng minh rằng một đường trong một kiểu $\Sigma$ đúng là như thế, và tính phép vận chuyển trong một họ các kiểu hàm.

## Các đường trong một kiểu gồm các cặp

Cố định $P : A \to \mathcal{U}$ và viết $S := \sum_{x : A} P(x)$. Với $w, w' : S$, ta đặt tên cho kiểu của các cặp gồm một đường và một đường nằm trên nó:
$$\mathrm{Pair}(w, w') := \sum_{p : \mathrm{pr}_1(w) = \mathrm{pr}_1(w')} \mathrm{pr}_2(w) =^P_p \mathrm{pr}_2(w').$$

::: theorem thm:pths-sigma-paths (Các đường trong một kiểu Σ) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Với $w, w' : S$, có các ánh xạ $\mathrm{split} : (w = w') \to \mathrm{Pair}(w, w')$ và $\mathrm{pair}^{=} : \mathrm{Pair}(w, w') \to (w = w')$ là nghịch đảo của nhau sai khác các đường. Vậy $(w = w') \simeq \mathrm{Pair}(w, w')$. Ánh xạ $\mathrm{split}$ được định nghĩa bởi $\mathrm{split}(\mathrm{refl}_w) := (\mathrm{refl}, \mathrm{refl})$, và $\mathrm{pair}^{=}(\mathrm{refl}_x, \mathrm{refl}_u) := \mathrm{refl}_{(x, u)}$.
:::

::: proof
*Ánh xạ split.* Ta định nghĩa $\mathrm{split}(e)$ với $e : w = w'$ bằng quy nạp đường có gốc theo $e$. Khi $e \equiv \mathrm{refl}_w$, ta cần một phần tử của $\mathrm{Pair}(w, w)$. Thành phần thứ nhất của nó là $\mathrm{refl}_{\mathrm{pr}_1(w)}$. Thành phần thứ hai của nó phải có kiểu $(\mathrm{refl})_*(\mathrm{pr}_2(w)) = \mathrm{pr}_2(w)$, và kiểu này là $\mathrm{pr}_2(w) = \mathrm{pr}_2(w)$ theo quy tắc của phép vận chuyển. Vậy $\mathrm{refl}_{\mathrm{pr}_2(w)}$ là phần tử cần tìm.

*Ánh xạ pair.* Nhờ hàm khử của $\Sigma$ áp dụng cho $w$ và cho $w'$ (@sec:mltt-pi-sigma), ta có thể lấy $w \equiv (x, u)$ và $w' \equiv (y, v)$. Nhờ hàm khử của $\Sigma$ áp dụng cho đối số, ta cũng có thể lấy một cặp $(p, q)$ với $p : x = y$ và $q : p_*(u) = v$. Mục tiêu là $(x, u) = (y, v)$, với mọi $y$, $p$, $v$ và $q$. Theo quy nạp đường có gốc theo $p$, ta lấy $p \equiv \mathrm{refl}_x$. Khi đó $q : u = v$. Theo quy nạp đường có gốc theo $q$, ta lấy $q \equiv \mathrm{refl}_u$, và mục tiêu là $(x, u) = (x, u)$. Ta đặt $\mathrm{pair}^{=}(\mathrm{refl}_x, \mathrm{refl}_u) := \mathrm{refl}_{(x, u)}$.

*Hợp thành thứ nhất.* Ta chỉ ra rằng $\mathrm{pair}^{=}(\mathrm{split}(e)) = e$ với $e : w = w'$. Theo quy nạp đường có gốc theo $e$, mục tiêu là $\mathrm{pair}^{=}(\mathrm{refl}, \mathrm{refl}) = \mathrm{refl}_w$, với mọi $w : S$. Hạng thức $\mathrm{pair}^{=}$ chỉ tính được trên các cặp, nên ta dùng hàm khử của $\Sigma$ cho $w$ và lấy $w \equiv (x, u)$. Khi đó vế trái là $\mathrm{refl}_{(x, u)}$ theo định nghĩa, và $\mathrm{refl}$ chứng minh mục tiêu.

*Hợp thành thứ hai.* Ta chỉ ra rằng $\mathrm{split}(\mathrm{pair}^{=}(r)) = r$ với $r : \mathrm{Pair}(w, w')$. Như trong định nghĩa của $\mathrm{pair}^{=}$, ta có thể lấy $w \equiv (x, u)$, $w' \equiv (y, v)$ và $r \equiv (p, q)$, rồi $p \equiv \mathrm{refl}_x$ và $q \equiv \mathrm{refl}_u$. Vế trái là $\mathrm{split}(\mathrm{refl}_{(x, u)}) \equiv (\mathrm{refl}_x, \mathrm{refl}_u)$, chính là vế phải. Vậy $\mathrm{refl}$ chứng minh mục tiêu.

Do đó $\mathrm{pair}^{=}$ vừa là nghịch đảo bên trái vừa là nghịch đảo bên phải của $\mathrm{split}$, với hai họ đường đã dựng ở trên. Đó là dữ liệu của @def:idty-equivalence.
:::

Thành phần thứ nhất của $\mathrm{split}(e)$ là $\mathrm{ap}_{\mathrm{pr}_1}(e)$ sai khác một đường. Để thấy điều này, chỉ cần một lần quy nạp đường theo $e$. Chứng minh trên không hề cần tới công thức này, và nhờ vậy mọi hợp thành trong đó đều tính được.

Một trường hợp riêng là phép nâng một đường. Với $p : x = y$ và $u : P(x)$, cặp $(p, \mathrm{refl}_{p_*(u)})$ là một phần tử của $\mathrm{Pair}((x, u), (y, p_*(u)))$. Vậy
$$\mathrm{pair}^{=}(p, \mathrm{refl}_{p_*(u)}) : (x, u) = (y, p_*(u))$$
là một đường trong $S$ ở phía trên $p$. Ở đây, “ở phía trên $p$” có nghĩa là $\mathrm{ap}_{\mathrm{pr}_1}$ chuyển đường này thành $p$ sai khác một đường. Điều đó suy ra từ công thức vừa nêu và từ $\mathrm{split}(\mathrm{pair}^{=}(p, q)) = (p, q)$. Trong hình vẽ của @fig:pths-over, nó là đường cong từ $u$ tới $p_*(u)$.

::: example ex:pths-constant-pair (Cặp (p, refl) trong một họ hằng)
Cho $P$ là họ hằng với giá trị $B$, nên $S$ là tích $A \times B$. Lấy $p : x = y$ và $b : B$. Đường nâng của $p$ là một đường $(x, b) = (y, p_*(b))$. Đầu cuối của nó không bằng $(y, b)$ theo định nghĩa, vì $p_*(b)$ bị kẹt khi $p$ là một biến, dù họ này không thay đổi. Khi $p \equiv \mathrm{refl}_x$, đầu cuối là $(x, b)$, vì $(\mathrm{refl})_*(b) \equiv b$. @exr:pths-transport-const cho một đường $p_*(b) = b$ với mọi $p$. Nhờ đó, cặp gồm $p$ và đường này là một phần tử của $\mathrm{Pair}((x, b), (y, b))$, và $\mathrm{pair}^{=}$ cho một đường $(x, b) = (y, b)$ ở phía trên $p$.
:::

Với một tích, thành phần thứ hai của một cặp trở thành một đường thông thường, và $(a, b) = (a', b')$ tương đương với $(a = a') \times (b = b')$. Hai ánh xạ là $e \mapsto (\mathrm{ap}_{\mathrm{pr}_1}(e), \mathrm{ap}_{\mathrm{pr}_2}(e))$ và phép ghép hai đường thành một đường giữa các cặp, định nghĩa bằng quy nạp theo cả hai. @exr:pths-product yêu cầu bạn viết đầy đủ chứng minh.

## Phép vận chuyển trong một họ các hàm

Cho $P, Q : A \to \mathcal{U}$. Họ $z \mapsto (P(z) \to Q(z))$ có các thớ gồm những hàm. Để chuyển $f : P(x) \to Q(x)$ dọc theo $p : x = y$, ta chỉ có một cách: đưa $v : P(y)$ ngược về $P(x)$, áp dụng $f$, rồi đưa kết quả đi xuôi trở lại.

::: proposition prop:pths-transport-functions (Vận chuyển một hàm) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P, Q : A \to \mathcal{U}$, $p : x = y$ và $f : P(x) \to Q(x)$. Khi đó có một đường trong $P(y) \to Q(y)$
$$\mathrm{transport}^{z \mapsto P(z) \to Q(z)}(p, f) = \lambda v.\, \mathrm{transport}^Q\bigl(p, f(\mathrm{transport}^P(p^{-1}, v))\bigr).$$
:::

::: proof
Theo quy nạp đường có gốc theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_x$. Vế trái là $f$. Ở vế phải, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ và cả hai phép vận chuyển đều tính được, nên vế phải là $\lambda v.\, f(v)$. Hạng thức này là $f$ theo quy tắc $\eta$ cho các hàm. Vậy $\mathrm{refl}_f$ chứng minh mục tiêu.
:::

Chứng minh này cho một đường giữa hai hàm mà không dùng tính ngoại diên của hàm, vì quy tắc $\eta$ là một đẳng thức phán đoán.

::: check chk:pths-sigma

1. Trong @thm:pths-sigma-paths, $\mathrm{split}(\mathrm{refl}_{(x, u)})$ là gì?
2. Cho $P$ là một họ trên $\mathbf{2}$ và $p := \mathrm{refl}_{0_{\mathbf{2}}}$. Xét một phần tử của $\mathrm{Pair}((0_{\mathbf{2}}, u), (0_{\mathbf{2}}, v))$ có thành phần thứ nhất là $p$. Thành phần thứ hai của nó có kiểu gì?
3. Trong @prop:pths-transport-functions, lấy $Q$ là họ hằng với giá trị $C$. Hãy viết vế phải.
:::
