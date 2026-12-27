---
title: Sao chép và xóa
source: content/F14-monoidal-categories/05-braided-categories/07-brcr-copy.md
source_hash: "5b5a6945"
translator: agent
reviewed_by: ""
---

Với các tập hợp, ta có thể sao chép một phần tử, $x \mapsto (x, x)$, và ta có thể xóa nó. Với các không gian vectơ, công thức $e_i \mapsto e_i \otimes e_i$ sao chép các vectơ của một cơ sở, nhưng không sao chép các tổng của chúng. Với một số ngẫu nhiên, từ "sao chép" cũng cần được dùng cẩn thận: bản sao của một đồng xu không phải là một đồng xu thứ hai. Những phạm trù nào có một ánh xạ sao chép tốt cho mỗi vật?

## Sao chép tự nhiên nghĩa là có tích

Theo @prop:hpfm-set-comonoid, tích của một phạm trù có các tích hữu hạn có một ánh xạ sao chép tự nhiên. Một định lý của Fox cho chiều ngược lại: nếu phép sao chép là tự nhiên thì tích tensor ngay từ đầu đã là một tích trong phạm trù [@fox1976].

Để phát biểu chính xác, cho $\mathcal{C}$ là một phạm trù monoidal đối xứng. Nếu $I$ là vật cuối, ta viết $\varepsilon_A \colon A \to I$ cho cấu xạ duy nhất, và ta có hai ánh xạ
$$ p = 1_A \otimes \varepsilon_B \colon A \otimes B \to A , \qquad q = \varepsilon_A \otimes 1_B \colon A \otimes B \to B , $$ {#eq:brcr-projections}
trong đó ta bỏ các phép đơn vị.

::: theorem thm:brcr-fox (Định lý Fox)
Với một phạm trù monoidal đối xứng $\mathcal{C}$, các điều sau là tương đương.

1. Vật đơn vị $I$ là vật cuối, và với mọi vật $A$ và $B$, vật $A \otimes B$ cùng với các ánh xạ $p$ và $q$ của @eq:brcr-projections là một tích của $A$ và $B$.
2. Mỗi vật $A$ có một cấu trúc đối vị nhóm đối giao hoán $(\Delta_A, \varepsilon_A)$ (@def:hpfm-comonoid) sao cho:
   - mọi cấu xạ $f \colon A \to B$ là cấu xạ đối vị nhóm: $\Delta_B \circ f = (f \otimes f) \circ \Delta_A$ và $\varepsilon_B \circ f = \varepsilon_A$;
   - cấu trúc này tương thích với $\otimes$: $\varepsilon_{A \otimes B} = \varepsilon_A \otimes \varepsilon_B$ và $\Delta_{A \otimes B} = (1_A \otimes \sigma_{A, B} \otimes 1_B) \circ (\Delta_A \otimes \Delta_B)$;
   - cấu trúc trên $I$ là tầm thường: $\varepsilon_I = 1_I$ và $\Delta_I$ là đẳng cấu đơn vị $I \to I \otimes I$.

Trong trường hợp này, $\Delta_A$ là cấu xạ duy nhất thỏa $p \circ \Delta_A = 1_A = q \circ \Delta_A$.
:::

::: proof
*Từ 2 suy ra 1.* Vật $I$ là vật cuối. Thật vậy, có một cấu xạ $\varepsilon_A \colon A \to I$, và mỗi $f \colon A \to I$ thỏa $f = \varepsilon_I \circ f = \varepsilon_A$, do $\varepsilon_I = 1_I$ và tính tự nhiên của $\varepsilon$.

Cho $f \colon T \to A$ và $g \colon T \to B$. Ta đặt $h = (f \otimes g) \circ \Delta_T$. Theo tính tự nhiên của $\varepsilon$ và luật đối đơn vị, ta có
$$ p \circ h = (f \otimes (\varepsilon_B \circ g)) \circ \Delta_T = f \circ (1_T \otimes \varepsilon_T) \circ \Delta_T = f , $$
và theo cùng cách, ta có $q \circ h = g$. Để chứng minh tính duy nhất, trước hết ta tính
$$ \begin{aligned} (p \otimes q) \circ \Delta_{A \otimes B} &= (1_A \otimes \varepsilon_B \otimes \varepsilon_A \otimes 1_B) \circ (1_A \otimes \sigma_{A, B} \otimes 1_B) \circ (\Delta_A \otimes \Delta_B) \\ &= (1_A \otimes \varepsilon_A \otimes \varepsilon_B \otimes 1_B) \circ (\Delta_A \otimes \Delta_B) = 1_{A \otimes B} . \end{aligned} $$ {#eq:brcr-fox-key}
Ở đây ta dùng tính tương thích của $\Delta$, rồi tính tự nhiên của $\sigma$ với $\sigma_{I, I} = 1$, và sau đó là các luật đối đơn vị. Bây giờ giả sử $k \colon T \to A \otimes B$ thỏa $p \circ k = f$ và $q \circ k = g$. Tính tự nhiên của $\Delta$ đối với $k$ cho $(f \otimes g) \circ \Delta_T = (p \otimes q) \circ (k \otimes k) \circ \Delta_T = (p \otimes q) \circ \Delta_{A \otimes B} \circ k = k$.

*Từ 1 suy ra 2.* Một cấu xạ tới $A \otimes B$ được cho bởi hai thành phần của nó, tức là các hợp thành của nó với $p$ và $q$. Cho $\Delta_A \colon A \to A \otimes A$ có các thành phần $1_A$ và $1_A$. Theo @eq:brcr-projections, hai điều kiện này là các luật đối đơn vị. Vậy không có lựa chọn nào khác.

- *Tính tự nhiên.* Với $\varepsilon$, tính chất này đúng vì $I$ là vật cuối. Với $f \colon A \to B$, ta có $p \circ (f \otimes f) = f \circ p$ và $q \circ (f \otimes f) = f \circ q$. Vậy $(f \otimes f) \circ \Delta_A$ và $\Delta_B \circ f$ đều có các thành phần $f$ và $f$.
- *Tính đối giao hoán.* Theo tính tự nhiên và @prop:brcr-unit, $p \circ \sigma_{A, B} = \sigma_{I, B} \circ (\varepsilon_A \otimes 1_B) = q$, trong đó $\sigma_{I, B}$ là một cấu xạ đồng nhất khi ta bỏ các vật đơn vị, và theo cùng cách, ta có $q \circ \sigma_{A, B} = p$. Vậy $\sigma_{A, A} \circ \Delta_A$ có các thành phần $1_A$ và $1_A$.
- *Tính đối kết hợp.* Một cấu xạ tới $A \otimes A \otimes A$ được cho bởi ba thành phần, và ta được chúng bằng cách xóa hai trong ba nhân tử. Với $(\Delta_A \otimes 1) \circ \Delta_A$ và với $(1 \otimes \Delta_A) \circ \Delta_A$, cả ba thành phần đều là $1_A$, theo các luật đối đơn vị.
- *Tính tương thích.* Ta hợp thành $(1 \otimes \sigma_{A, B} \otimes 1) \circ (\Delta_A \otimes \Delta_B)$ với $p$ của vật $A \otimes B$. Phép này xóa hai nhân tử cuối trong các nhân tử $A, B, A, B$. Theo tính tự nhiên của $\sigma$, kết quả là $(1_A \otimes \varepsilon_A) \Delta_A \otimes (1_B \otimes \varepsilon_B) \Delta_B = 1$. Điều tương tự đúng cho $q$. Vậy ánh xạ này là $\Delta_{A \otimes B}$. Các đẳng thức cho $\varepsilon_{A \otimes B}$, $\varepsilon_I$ và $\Delta_I$ đúng vì đích của chúng là vật cuối: $I \otimes I \cong I$.
:::

Bước từ 2 tới 1 dùng các luật đối đơn vị, tính tự nhiên của cả hai ánh xạ, công thức cho $\Delta_{A \otimes B}$ và $\varepsilon_I = 1_I$. Bước này không dùng tính đối kết hợp hay tính đối giao hoán, nên hai tính chất này suy ra từ những điều còn lại.

Trong $\mathsf{Vect}_K$, không gian $V \otimes W$ không phải là tích của $V$ và $W$. Vậy không có cách chọn các cấu trúc đối đại số trên mọi không gian vectơ nào vừa tự nhiên vừa tương thích.

## Khi phép sao chép không tự nhiên

Bây giờ ta giữ các ánh xạ sao chép và bỏ đi một đẳng thức.

::: definition def:brcr-markov (Phạm trù Markov)
Một **phạm trù Markov** là một phạm trù monoidal đối xứng trong đó mỗi vật $X$ có một cấu trúc đối vị nhóm đối giao hoán, viết là $\operatorname{copy}_X \colon X \to X \otimes X$ và $\operatorname{del}_X \colon X \to I$. Cấu trúc này tương thích với $\otimes$ và tầm thường trên $I$, như trong phần 2 của @thm:brcr-fox, và $\operatorname{del}$ là tự nhiên: $\operatorname{del}_Y \circ f = \operatorname{del}_X$ với mỗi $f \colon X \to Y$. Một cấu xạ $f$ là *tất định* nếu $\operatorname{copy}_Y \circ f = (f \otimes f) \circ \operatorname{copy}_X$.
:::

Đây là định nghĩa trong [@fritz2020]. Theo định lý Fox, $\otimes$ là một tích trong phạm trù với các ánh xạ @eq:brcr-projections khi và chỉ khi mọi cấu xạ đều tất định.

::: example ex:brcr-coin (Tập hữu hạn và ánh xạ ngẫu nhiên)
Các vật là các tập hữu hạn. Một cấu xạ $f \colon X \to Y$ là một ma trận với các phần tử $f(y \mid x) \ge 0$ và $\sum_y f(y \mid x) = 1$ với mỗi $x$. Số $f(y \mid x)$ là xác suất của $y$ nếu đầu vào là $x$. Hợp thành là tích ma trận. Với $X = Y$, đây là một [[stochastic-matrix|ma trận ngẫu nhiên]] (@def:stochastic-matrix). Tích tensor của $X$ và $X'$ là $X \times X'$, và các phần tử được nhân với nhau: $(f \otimes f')(y, y' \mid x, x') = f(y \mid x) \, f'(y' \mid x')$. Ánh xạ $\operatorname{copy}$ gửi $x$ tới $(x, x)$ với xác suất 1, và $\operatorname{del}$ gửi mỗi $x$ tới điểm duy nhất của $I$. Phép xóa là tự nhiên vì mỗi cột có tổng bằng 1. Các đẳng thức khác đúng vì chúng đúng cho các ánh xạ giữa các tập hợp.

Một đồng xu cân đối là cấu xạ $c \colon I \to \{h, t\}$ với cột $(\tfrac12, \tfrac12)$. Theo thứ tự $hh, ht, th, tt$, ta được
$$ \operatorname{copy} \circ c = (\tfrac12, \, 0, \, 0, \, \tfrac12) , \qquad (c \otimes c) \circ \operatorname{copy}_I = (\tfrac14, \, \tfrac14, \, \tfrac14, \, \tfrac14) . $$
Ở bên trái, ta tung một đồng xu và ghi kết quả hai lần. Ở bên phải, ta tung hai đồng xu. Vậy $c$ không tất định (@fig:brcr-copy). Nếu ta xóa một trong hai kết quả, cả hai phân phối đều để lại một đồng xu cân đối. Vậy hai thành phần không xác định một phân phối đồng thời, và $\otimes$ không phải là một tích trong phạm trù.
:::

::: figure fig:brcr-copy {fig=f14-brcr-copy width=0.95}
Tính tự nhiên của ánh xạ sao chép và chỗ tính chất này không còn đúng. Bên trái: đẳng thức cho một $f$ tất định. Dấu chấm là ánh xạ sao chép. Bên phải: hai vế cho một đồng xu cân đối, dưới dạng các bảng xác suất của $hh$, $ht$, $th$ và $tt$.
:::

::: check chk:brcr-copy
1. Một đồng xu có cột $(p, 1 - p)$. Với $p$ nào nó là tất định?
2. Ánh xạ $\Delta(e_i) = e_i \otimes e_i$ trên $K^n$ vi phạm đẳng thức nào trong phần 2 của @thm:brcr-fox đối với cấu xạ $e_1 \mapsto e_1 + e_2$, nếu ta lấy một cấu trúc như thế trên mỗi không gian $K^n$?
3. Trong một phạm trù Markov, $I$ có phải là vật cuối không?
:::
