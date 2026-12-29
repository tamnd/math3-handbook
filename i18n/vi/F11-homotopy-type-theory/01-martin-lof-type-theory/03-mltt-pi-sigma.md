---
title: "Hàm phụ thuộc và cặp phụ thuộc"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/03-mltt-pi-sigma.md
source_hash: "4689b9e4"
translator: agent
reviewed_by: ""
---

Hai phép tạo kiểu gánh phần lớn công việc của lý thuyết. Một hàm phụ thuộc cho, với mỗi $x : A$, một phần tử của một kiểu $B(x)$ có thể thay đổi theo $x$. Một cặp phụ thuộc là một phần tử $a : A$ cùng với một phần tử của $B(a)$. F7 đã đưa ra cả hai (@def:dept-pi, @def:dept-sigma). Mục này cố định các dạng mà cuốn sách dùng, và thêm một quy tắc vào các quy tắc của F7: quy tắc η cho hàm.

## Hàm phụ thuộc

Cho $A$ là một kiểu và $B(x)$ là một họ kiểu trên $A$. Kiểu của các *hàm phụ thuộc* là $\prod_{x : A} B(x)$, trong dòng văn bản viết là $\Pi(x : A)\, B(x)$. Một phần tử của nó được tạo ra bằng phép trừu tượng λ, và được dùng bằng phép áp dụng:

$$ \dfrac{\Gamma, x : A \vdash b : B(x)}{\Gamma \vdash \lambda x.\, b : \prod_{x : A} B(x)} \qquad \dfrac{\Gamma \vdash f : \prod_{x : A} B(x) \quad \Gamma \vdash a : A}{\Gamma \vdash f(a) : B(a)} $$

Hai quy tắc tính là quy tắc β và quy tắc η:

$$ (\lambda x.\, b)(a) \equiv b[x := a], \qquad f \equiv \lambda x.\, f(x). $$ {#eq:mltt-beta-eta}

Quy tắc β nói một hàm tạo ra bằng λ được tính như thế nào. Quy tắc η nói rằng mỗi hàm đều được tạo ra bằng λ, sai khác đẳng thức phán đoán. F7 có quy tắc β nhưng không có quy tắc η (@def:dept-conversion). Ở đây cả hai đều là phán đoán, như trong cuốn sách năm 2013 [@hottbook2013, Section 1.4]. Khi $B$ không phụ thuộc vào $x$, ta viết $A \to B := \Pi(x : A)\, B$, và gọi đó là *kiểu hàm*. Một hàm hai đối số là một hàm trả về một hàm, và ta viết $f(a, b)$ thay cho $f(a)(b)$.

## Cặp phụ thuộc

Kiểu của các *cặp phụ thuộc* là $\sum_{x : A} B(x)$, trong dòng văn bản viết là $\Sigma(x : A)\, B(x)$. Các phần tử của nó được tạo ra bằng phép ghép cặp: từ $a : A$ và $b : B(a)$ ta được $(a, b) : \Sigma(x : A)\, B(x)$. Kiểu của thành phần thứ hai phụ thuộc vào thành phần thứ nhất. @fig:mltt-sigma vẽ ý tưởng này. Kiểu đáy $A$ là một đường thẳng, họ kiểu đặt một thớ $B(x)$ phía trên mỗi điểm, và một cặp là một điểm của một thớ.

::: figure fig:mltt-sigma {fig=f11-mltt-sigma width=1.0}
Hai hình vẽ của một kiểu Σ. Bên trái, đáy $A$ là một đường thẳng, họ $B$ đặt một thớ thẳng đứng $B(x)$ phía trên mỗi điểm $x$, và cặp $(a, b)$ là một điểm trong thớ phía trên $a$. Phép chiếu thứ nhất đưa nó xuống $a$. Bên phải, đáy là $\mathrm{Fin}(4)$ và thớ phía trên $x$ là $\mathrm{Fin}(x)$, nên các thớ có $0$, $1$, $2$ và $3$ điểm. Kiểu Σ này có $0 + 1 + 2 + 3 = 6$ phần tử, và cặp $(3, 1)$ được đánh dấu.
:::

Ta dùng một cặp nhờ hàm khử của nó. Hàm khử nói rằng: để chứng minh một phát biểu về mỗi phần tử của một kiểu Σ, chỉ cần chứng minh nó cho mỗi cặp. Cho $C(w)$ là một họ trên $\Sigma(x : A)\, B(x)$, và cho

$$ g : \prod_{x : A} \prod_{y : B(x)} C((x, y)). $$

Khi đó $\mathrm{ind}_{\Sigma}(C, g) : \Pi(w : \Sigma(x : A)\, B(x))\, C(w)$, với quy tắc tính

$$ \mathrm{ind}_{\Sigma}(C, g, (a, b)) \equiv g(a, b). $$ {#eq:mltt-sigma-rule}

Đây là hàm khử phụ thuộc của F7, trong đó trường hợp được viết như một hàm. Hai phép chiếu là các trường hợp riêng của nó, như trong @prop:dept-projections:

$$ \begin{aligned} \mathrm{pr}_1(w) &:= \mathrm{ind}_{\Sigma}(\lambda w.\, A,\ \lambda x\, y.\, x,\ w) : A, \\ \mathrm{pr}_2(w) &:= \mathrm{ind}_{\Sigma}(\lambda w.\, B(\mathrm{pr}_1(w)),\ \lambda x\, y.\, y,\ w) : B(\mathrm{pr}_1(w)). \end{aligned} $$

Định nghĩa thứ hai có kiểu đúng, vì $\mathrm{pr}_1((x, y)) \equiv x$ theo @eq:mltt-sigma-rule. Do đó, theo quy tắc chuyển đổi, trường hợp $\lambda x\, y.\, y$ có kiểu $\Pi(x : A)\, \Pi(y : B(x))\, B(\mathrm{pr}_1((x, y)))$. Trên một cặp, các phép chiếu tính được: $\mathrm{pr}_1((a, b)) \equiv a$ và $\mathrm{pr}_2((a, b)) \equiv b$.

Khi $B$ không phụ thuộc vào $x$, ta viết $A \times B := \Sigma(x : A)\, B$, và gọi đó là *tích*. Các phần tử của nó là các cặp $(a, b)$ với $a : A$ và $b : B$.

## Hàm khử và các phép chiếu

Vì sao lý thuyết lấy hàm khử làm quy tắc, mà không lấy hai phép chiếu? Hãy thử định nghĩa hàm khử từ các phép chiếu. Cách thử tự nhiên là $\lambda w.\, g(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$. Kiểu của nó là $\Pi(w)\, C((\mathrm{pr}_1(w), \mathrm{pr}_2(w)))$, chứ không phải $\Pi(w)\, C(w)$. Hai kiểu này chỉ trùng nhau nếu $w \equiv (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ với một biến $w$. Phán đoán đó là quy tắc η của các kiểu Σ, và lý thuyết của ta không có nó.

Thay vào đó, @sec:mltt-identity dùng hàm khử để chứng minh một đường $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ (@prop:mltt-sigma-eta). Như vậy từ hàm khử ta được cả các phép chiếu lẫn quy tắc η, trong đó quy tắc η chỉ đúng nhờ một đường. Còn từ các phép chiếu, ta chỉ được hàm khử khi có thêm một dạng nào đó của quy tắc η. Cuốn sách năm 2013 gọi quy tắc η theo phán đoán cho các kiểu Σ là một lựa chọn hợp lý mà nó không theo [@hottbook2013, Chapter 1, Notes]. Ta làm theo cuốn sách đó.

## Phép Curry hóa

Một hàm trên các cặp cũng chính là một hàm hai đối số. Ta kiểm tra điều này bằng các quy tắc ở trên. Cho $C(w)$ là một họ trên $\Sigma(x : A)\, B(x)$, và viết $\Sigma := \Sigma(x : A)\, B(x)$. Định nghĩa

$$ \begin{aligned} \mathrm{cur}(f) &:= \lambda x\, y.\, f((x, y)) \quad \text{với } f : \Pi(w : \Sigma)\, C(w), \\ \mathrm{unc}(g) &:= \mathrm{ind}_{\Sigma}(C, g) \quad \text{với } g : \Pi(x : A)\, \Pi(y : B(x))\, C((x, y)). \end{aligned} $$

Hàm $\mathrm{unc}$ chính là hàm khử. Một trong hai hợp thành là ánh xạ đồng nhất chỉ nhờ phép tính. Với $g$ như trên,

$$ \mathrm{cur}(\mathrm{unc}(g)) \equiv \lambda x\, y.\, \mathrm{ind}_{\Sigma}(C, g, (x, y)) \equiv \lambda x\, y.\, g(x, y) \equiv g. $$

Bước thứ nhất là định nghĩa và quy tắc β, bước thứ hai là @eq:mltt-sigma-rule, và bước cuối là quy tắc η dùng hai lần. Với hợp thành kia, ta được $\mathrm{unc}(\mathrm{cur}(f))((a, b)) \equiv f((a, b))$ trên mỗi cặp. Với một biến $w$, ta chỉ được một đường $\mathrm{unc}(\mathrm{cur}(f))(w) = f(w)$, nhờ hàm khử của Σ với trường hợp $\lambda x\, y.\, \mathrm{refl}_{f((x, y))}$. Một đường giữa chính hai hàm này cần tính ngoại diên của hàm, một định lý của Chương 4. Ta còn gặp lại khuôn mẫu này nhiều lần: một chiều đúng chỉ nhờ phép tính, chiều kia đúng nhờ một đường tại mỗi điểm.

::: check chk:mltt-pi-sigma

1. Hãy nêu kiểu của $\lambda x.\, (x, x)$ với $x : A$, và tính $\mathrm{pr}_2((\lambda x.\, (x, x))(a))$ từng bước.
2. Cho $f : A \to B$. Quy tắc nào cho $\lambda x.\, f(x) \equiv f$? Đó có phải là một quy tắc của F7 không?
3. Hãy định nghĩa $\mathrm{swap} : A \times B \to B \times A$ bằng hàm khử của Σ, và phát biểu quy tắc tính của nó trên một cặp.
:::
