---
title: "Các tập trở thành phần tử"
source: content/F8-model-theory/01-structures-theories/09-mstr-imaginaries.md
source_hash: "6bf85fb6"
translator: agent
reviewed_by: ""
---

Một đường thẳng qua gốc tọa độ của một mặt phẳng là một tập điểm. Trong hình học xạ ảnh, chính đường thẳng ấy là một điểm của một không gian mới. Lý thuyết mô hình thường thực hiện sự thay đổi này: một lớp của một quan hệ tương đương trở thành một phần tử. Mục này thêm các phần tử ấy vào một cấu trúc và xét xem chúng có cần thiết hay không.

## Các đường thẳng trở thành điểm

::: example ex:mstr-lines (Các đường thẳng qua gốc tọa độ)
Cho $K$ là một trường, trong ngôn ngữ có $+$ và $\cdot$. Với các cặp $x = (x_1, x_2)$ và $y = (y_1, y_2)$ trong $K^2$, đặt
$$ \varepsilon(x, y) = \exists t \, (t \neq 0 \wedge y_1 = t \cdot x_1 \wedge y_2 = t \cdot x_2) . $$
Đây là một quan hệ tương đương. Lớp của $(0, 0)$ có một phần tử. Lớp của một cặp $x$ bất kỳ khác cặp này là đường thẳng qua gốc tọa độ và $x$, bỏ đi gốc tọa độ. Với $K = \mathbb{F}_3$, có 8 cặp khác $(0, 0)$, mỗi đường thẳng chứa 2 cặp trong số đó, nên có 4 đường thẳng. Trong @fig:mstr-imaginary, mỗi lớp trở thành một điểm mới.
:::

::: figure fig:mstr-imaginary {fig=f8-mstr-imaginary width=0.95}
Dưới: 8 cặp khác không trên $\mathbb{F}_3$. Các cặp của cùng một đường thẳng có cùng hình dạng, và các hình tô đặc là các cặp $(1, m)$ và $(0, 1)$. Trên: loại điểm mới, mỗi điểm ứng với một đường thẳng. Ánh xạ $\pi_E$ đưa một cặp tới đường thẳng của nó. Lớp của $(0, 0)$ không được vẽ.
:::

## Một cấu trúc chứa mọi lớp

Cho $T$ là một tập $\mathcal{L}$-câu. Lấy mọi $\mathcal{L}$-công thức $\varepsilon(x, y)$ không có tham số, trong đó $x$ và $y$ là các bộ gồm $n$ biến với một $n \geq 1$ nào đó, sao cho công thức định nghĩa một quan hệ tương đương trên các bộ $n$ phần tử trong mỗi mô hình của $T$. Gọi $\mathcal{E}$ là tập các công thức này. Ta viết $E$ cho quan hệ của $\varepsilon$ và $a/E$ cho lớp của $a$. Khi chỉ xét một cấu trúc $\mathfrak{M}$, ta lấy $T = \operatorname{Th}(\mathfrak{M})$. Nếu $\mathfrak{M}$ là một mô hình của $T$, cả hai cách chọn cho cùng các quan hệ $E$ trên các bộ trong $M$. Nếu $\varepsilon$ định nghĩa một quan hệ tương đương trong $\mathfrak{M}$ nhưng có mô hình của $T$ trong đó $\varepsilon$ không định nghĩa một quan hệ tương đương, ta thay nó bằng công thức “$\varepsilon$ định nghĩa một quan hệ tương đương và $\varepsilon(x, y)$ đúng, hoặc $\varepsilon$ không định nghĩa một quan hệ tương đương và $x = y$”.

Các cấu trúc của F2 chỉ có một miền. Vì thế ta đặt mọi lớp vào cùng một miền và đánh dấu mỗi loại phần tử bằng một ký hiệu quan hệ một ngôi, và ta gọi ký hiệu này là một *loại* (sort). Nhiều cuốn sách dùng các cấu trúc có nhiều miền thay cho cách này.

::: definition def:mstr-eq (Phần tử ảo)
Ngôn ngữ $\mathcal{L}^{\mathrm{eq}}$ là $\mathcal{L}$ cùng với một ký hiệu quan hệ một ngôi mới $P$ và, với mỗi $E \in \mathcal{E}$ trên các bộ $n$ phần tử, một ký hiệu quan hệ một ngôi mới $P_E$ và một ký hiệu hàm $n$ ngôi mới $\pi_E$. Với một mô hình $\mathfrak{M}$ của $T$, gọi $\mathfrak{M}^{\mathrm{eq}}$ là $\mathcal{L}^{\mathrm{eq}}$-cấu trúc sau đây.

1. Miền là hợp rời của $M$ và của các tập $M^n / E$ với mọi $E \in \mathcal{E}$.
2. Ký hiệu $P$ được diễn giải là $M$, và $P_E$ là $M^n / E$. Với $a \in M^n$, ta có $\pi_E(a) = a / E$.
3. Trên $M$, các ký hiệu của $\mathcal{L}$ có cùng nghĩa như trong $\mathfrak{M}$.
4. Nếu có ít nhất một đối số không nằm trong $M$, thì một ký hiệu quan hệ của $\mathcal{L}$ là sai, và một ký hiệu hàm của $\mathcal{L}$ hoặc $\pi_E$ trả về đối số đầu tiên của nó.

Các phần tử của $M$ gọi là các phần tử *thực*. Một **phần tử ảo** (imaginary element) của $\mathfrak{M}$ là một phần tử $a / E$ của $\mathfrak{M}^{\mathrm{eq}}$. Các từ “thực” và “ảo” ở đây chỉ cho biết một phần tử thuộc loại cũ hay một loại mới, và không liên quan gì tới các số thực hay số ảo.
:::

::: lean def:mstr-eq
:::

Gọi $T^{\mathrm{eq}}$ là tập các $\mathcal{L}^{\mathrm{eq}}$-câu nói những điều sau.

- Tập $P$ không rỗng, đóng với các hàm của $\mathcal{L}$, và chứa các hằng. Các tiên đề của $T$ đúng khi mọi lượng từ được giới hạn vào $P$.
- Các tập $P$ và $P_E$ đôi một rời nhau.
- Hàm $\pi_E$ ánh xạ $P^n$ lên toàn bộ $P_E$. Với $x, y$ trong $P$, $\pi_E(x) = \pi_E(y)$ đúng khi và chỉ khi $\varepsilon(x, y)$ đúng, với các lượng từ được giới hạn vào $P$.
- Quy tắc 4 đúng.

Nếu $\mathfrak{M}$ là một mô hình của $T$, thì $\mathfrak{M}^{\mathrm{eq}}$ là một mô hình của $T^{\mathrm{eq}}$. Ngược lại, cho $\mathfrak{K}$ là một mô hình của $T^{\mathrm{eq}}$. Các phần tử của $P$ tạo thành một mô hình $\mathfrak{N}$ của $T$, gọi là *phần gồm các phần tử thực* của $\mathfrak{K}$, và các phần tử trong $P_E$ tương ứng với các lớp trong $N^n / E$. Vậy $\mathfrak{K}$ là $\mathfrak{N}^{\mathrm{eq}}$, sai khác một phép đổi tên, và có thể có thêm một số phần tử không nằm trong loại nào. Theo tính compact, không tiên đề nào có thể cấm chúng, vì $\mathcal{E}$ vô hạn. Chứng minh tiếp theo chỉ ra rằng không công thức nào có thể dùng đến chúng.

::: proposition prop:mstr-eq-formulas (Công thức về các lớp là công thức về các đại diện)
Cho $\varphi(z_1, \dots, z_k)$ là một $\mathcal{L}^{\mathrm{eq}}$-công thức, và với mỗi $i$ chọn một loại $P_{E_i}$, trong đó $E_i$ là quan hệ trên các bộ $n_i$ phần tử. Khi đó có một $\mathcal{L}$-công thức $\varphi^*(x_1, \dots, x_k)$, trong đó $x_i$ là một bộ gồm $n_i$ biến, sao cho với mỗi mô hình $\mathfrak{K}$ của $T^{\mathrm{eq}}$ có phần gồm các phần tử thực là $\mathfrak{N}$ và với mọi $x_i \in N^{n_i}$,
$$ \mathfrak{K} \models \varphi(\pi_{E_1}(x_1), \dots, \pi_{E_k}(x_k)) \iff \mathfrak{N} \models \varphi^*(x_1, \dots, x_k) . $$
Điều tương tự đúng nếu một số biến trong các biến $z_i$ thuộc loại $P$. Khi đó $x_i$ là một biến, và nó thay cho $\pi_{E_i}(x_i)$.
:::

::: proof
Bằng cách thêm các lượng từ, ta có thể giả sử rằng mỗi công thức nguyên tử trong $\varphi$ có một trong các dạng $z = z'$, $c = z$, $P(z)$, $P_E(z)$, $R(z, z', \dots)$ hoặc $f(z, z', \dots) = z''$, trong đó $f$ thuộc $\mathcal{L}$ hoặc là một $\pi_E$ nào đó. Chẳng hạn, $R(f(z))$ trở thành $\exists z' \, (f(z) = z' \wedge R(z'))$. Gọi $F$ là một tập hữu hạn các loại chứa $P$, các loại đã chọn, và mọi $P_E$ mà $P_E$ hoặc $\pi_E$ xuất hiện trong $\varphi$. Ta nói một phần tử của $\mathfrak{K}$ *ở ngoài* nếu nó không nằm trong loại nào của $F$. Có vô hạn phần tử ở ngoài, vì $\mathcal{E}$ vô hạn và mỗi loại có ít nhất một phần tử.

Một *vị trí* của một số biến cho biết, với mỗi biến trong số đó, biến ấy nằm trong loại nào của $F$ hoặc biến ấy ở ngoài, và cho biết những biến nào trong các biến ở ngoài bằng nhau. Ta khẳng định: với mỗi công thức con $\psi$ của $\varphi$ và mỗi vị trí của các biến của $\psi$, có một $\mathcal{L}$-công thức $\psi^*$ quyết định $\psi$. Các biến của $\psi^*$ là các đại diện của những biến của $\psi$ không ở ngoài. Với các phần tử ở vị trí này, $\psi$ đúng trong $\mathfrak{K}$ khi và chỉ khi $\psi^*$ đúng trong $\mathfrak{N}$ đối với các đại diện. Mệnh đề là trường hợp $\psi = \varphi$ và không có biến nào ở ngoài. Ta quy nạp theo $\psi$. Với $\psi$ nguyên tử, ta có các trường hợp sau, tùy theo vị trí.

- Công thức $z = z'$ trong cùng một loại $P_E$ trở thành $\varepsilon(x, x')$, còn trong $P$ thì nó giữ nguyên. Nếu hai biến ở hai loại khác nhau, hoặc nếu đúng một trong hai biến ở ngoài, thì nó sai. Với hai biến ở ngoài, vị trí quyết định công thức.
- Các công thức $P(z)$ và $P_E(z)$ do vị trí quyết định. Công thức $c = z$ giữ nguyên nếu $z$ nằm trong $P$, và sai trong các trường hợp khác.
- Công thức $R(z, z', \dots)$ giữ nguyên nếu mọi biến nằm trong $P$, và sai trong các trường hợp khác.
- Công thức $f(z, z', \dots) = z''$ là công thức $z = z''$ nếu có một đối số không nằm trong $P$. Bây giờ giả sử mọi đối số nằm trong $P$. Với $f$ thuộc $\mathcal{L}$, công thức giữ nguyên nếu $z''$ nằm trong $P$, và sai trong các trường hợp khác. Với $f = \pi_E$, nó trở thành $\varepsilon((z, z', \dots), x'')$ nếu $z''$ nằm trong $P_E$, và sai trong các trường hợp khác.

Ta viết “đúng” và “sai” thành $\forall x \, (x = x)$ và phủ định của nó. Với các phép nối, ta kết hợp các công thức. Bây giờ cho $\psi = \exists z \, \chi$. Phần tử $z$ có một trong hữu hạn vị trí so với các biến khác. Nó nằm trong một trong các loại của $F$, hoặc bằng một trong các biến ở ngoài, hoặc ở ngoài và khác tất cả các biến đó. Vậy $\psi^*$ là tuyển của các công thức $\chi^*$ ứng với các vị trí này, với một lượng từ $\exists x$ trên một bộ đại diện nếu $z$ nằm trong một loại của $F$. Với vị trí cuối cùng không cần lượng từ, vì luôn có một phần tử như vậy và $\chi^*$ không phụ thuộc vào nó.
:::

::: lean prop:mstr-eq-formulas
:::

Mệnh đề này có ba hệ quả.

- *Không có cấu trúc mới trên $M$.* Một tập các bộ phần tử thực định nghĩa được trong $\mathfrak{M}^{\mathrm{eq}}$ thì định nghĩa được trong $\mathfrak{M}$, với các đại diện của các lớp làm tham số.
- *Nếu $T$ đầy đủ, thì $T^{\mathrm{eq}}$ đầy đủ.* Một câu $\sigma$ đúng trong $\mathfrak{K}$ khi và chỉ khi $\sigma^*$ đúng trong $\mathfrak{N}$, và $T$ quyết định $\sigma^*$.
- *Nếu $\mathfrak{M} \preccurlyeq \mathfrak{N}$, thì $a / E \mapsto a / E$ là một phép nhúng sơ cấp của $\mathfrak{M}^{\mathrm{eq}}$ vào $\mathfrak{N}^{\mathrm{eq}}$,* vì $\varphi^*$ là như nhau đối với cả hai.

Một phép diễn giải cũng thực hiện bước chuyển này từ các bộ tới các lớp, nhưng chỉ cho một quan hệ $E$ (@def:dfn-interpretation, @prop:dfn-interpretation-transfer). Lý thuyết $T^{\mathrm{eq}}$ thực hiện nó đồng thời cho mọi $E$.

Các tập định nghĩa được cũng trở thành phần tử. Cho $\varphi(x, w)$ là một $\mathcal{L}$-công thức. Các bộ $w$ và $w'$ tương đương với nhau nếu $\varphi(x, w)$ và $\varphi(x, w')$ định nghĩa cùng một tập. Quan hệ này thuộc $\mathcal{E}$, và lớp của $b$ ứng với tập $\varphi(\mathfrak{M}, b)$.

## Mã

Một đường thẳng không thẳng đứng được xác định bởi hệ số góc $m$ của nó, và $m$ được xác định bởi đường thẳng. Vậy một bộ các phần tử cũ có thể làm thay công việc của lớp.

::: definition def:mstr-elimination-imaginaries (Mã và khử phần tử ảo)
Cho $e$ là một phần tử ảo của $\mathfrak{M}$. Một *mã* của $e$ là một bộ hữu hạn $d$ trong $M$ sao cho, trong cấu trúc $\mathfrak{M}^{\mathrm{eq}}$, $e \in \operatorname{dcl}(d)$ và mỗi thành phần của $d$ nằm trong $\operatorname{dcl}(e)$. Bộ rỗng là một mã nếu $e \in \operatorname{dcl}(\emptyset)$.

Cấu trúc $\mathfrak{M}$ có tính **khử phần tử ảo** nếu mỗi phần tử ảo của $\mathfrak{M}$ có một mã. Một lý thuyết có tính khử phần tử ảo nếu mỗi mô hình của nó có tính ấy.
:::

::: lean def:mstr-elimination-imaginaries
:::

::: lemma lem:mstr-codes (Một tiêu chuẩn cho mã)
Cho $X \subseteq M^n$ là lớp của $a$ đối với $E \in \mathcal{E}$, và cho $d \in M^m$. Khi đó $d$ là một mã của $a / E$ khi và chỉ khi có một $\mathcal{L}$-công thức $\psi(x, w)$ không có tham số sao cho $d$ là bộ $w \in M^m$ duy nhất với $\psi(\mathfrak{M}, w) = X$.
:::

::: proof
Đặt $e = a / E$. Giả sử đã có $\psi$. Trong $\mathfrak{M}^{\mathrm{eq}}$, $d$ là bộ phần tử thực $w$ duy nhất sao cho với mọi bộ phần tử thực $x$, các công thức $\psi(x, w)$ và $\pi_E(x) = e$ tương đương với nhau. Vậy $d$ được xác định bởi một công thức với tham số $e$, và mỗi thành phần của $d$ nằm trong $\operatorname{dcl}(e)$. Ngoài ra, $e$ là phần tử $z$ duy nhất sao cho $z = \pi_E(x)$ với một bộ phần tử thực $x$ nào đó thỏa mãn $\psi(x, d)$. Vậy $e \in \operatorname{dcl}(d)$.

Ngược lại, cho $d$ là một mã. Có các $\mathcal{L}^{\mathrm{eq}}$-công thức $\theta(z, w)$ và $\eta(w, z)$ sao cho $e$ là nghiệm duy nhất của $\theta(z, d)$ và $d$ là nghiệm duy nhất của $\eta(w, e)$ trong $M^m$. Theo @prop:mstr-eq-formulas có các $\mathcal{L}$-công thức $\theta^*(x, w)$ và $\eta^*(w, x)$ mà trên các bộ phần tử thực chúng nói cùng một điều như $\theta(\pi_E(x), w)$ và $\eta(w, \pi_E(x))$. Đặt $\psi(x, w)$ là $\theta^*(x, w) \wedge \eta^*(w, x)$. Công thức $\theta^*(x, d)$ định nghĩa $X$, và $\eta^*(d, x)$ đúng với mọi $x \in X$. Vậy $\psi(\mathfrak{M}, d) = X$. Nếu $\psi(\mathfrak{M}, w) = X$, thì $\eta^*(w, a)$ đúng, nên $w = d$.
:::

::: lean lem:mstr-codes
:::

::: example ex:mstr-codes-field (Các mã trong một trường)
Cho $K$ là một trường với $+$ và $\cdot$. Các phần tử $0$ và $1$ định nghĩa được không cần tham số.

*Đường thẳng.* Một đường thẳng qua gốc tọa độ chứa đúng một cặp có dạng $(1, m)$ hoặc $(0, 1)$. Cặp này là một mã của đường thẳng trong @ex:mstr-lines. Công thức $\psi(x, w)$ nói rằng $w$ có một trong hai dạng ấy và $\varepsilon(w, x)$ đúng. Lớp của $(0, 0)$ có bộ rỗng làm mã.

*Cặp không có thứ tự.* Cho $E$ là quan hệ trong đó $(a, b)$ chỉ tương đương với $(a, b)$ và với $(b, a)$. Lớp này ứng với tập $\{a, b\}$. Mã của nó là $d = (a + b, a \cdot b)$, với công thức $\psi(x, w)$ nói rằng $x_1 + x_2 = w_1$ và $x_1 \cdot x_2 = w_2$. Thật vậy, từ $\psi(x, d)$ suy ra rằng các đa thức $(t - x_1)(t - x_2)$ và $(t - a)(t - b)$ bằng nhau. Vậy chúng có cùng các nghiệm với cùng các bội, và $x$ là $(a, b)$ hoặc $(b, a)$. Nếu $\psi(x, w)$ định nghĩa lớp này, thì $(a, b)$ là một nghiệm, nên $w = d$. Lập luận này cũng bao gồm trường hợp $a = b$ và các trường có đặc số 2.
:::

Vậy một trường có mã cho các cặp của nó. Một tập vô hạn không có cấu trúc thì không có mã nào cho các cặp gồm hai phần tử khác nhau.

::: proposition prop:mstr-pairs (Một cặp không có mã)
Cho $M$ là một tập vô hạn, trong ngôn ngữ không có ký hiệu nào, và cho $a \neq b$ trong $M$. Cho $E$ là quan hệ trên $M^2$ sao cho $(x_1, x_2) E (y_1, y_2)$ khi và chỉ khi $\{x_1, x_2\} = \{y_1, y_2\}$. Khi đó lớp của $(a, b)$ không có mã. Vậy lý thuyết của các tập vô hạn không có tính khử phần tử ảo.
:::

::: proof
Lớp ấy là $X = \{(a, b), (b, a)\}$. Giả sử $d$ là một mã, và cho $\psi$ là công thức của @lem:mstr-codes. Một song ánh $\sigma \colon M \to M$ là một tự đẳng cấu, nên nó ánh xạ $\psi(\mathfrak{M}, d)$ lên $\psi(\mathfrak{M}, \sigma(d))$. Do đó $\sigma(X) = \psi(\mathfrak{M}, \sigma(d))$. Nếu $\sigma(X) = X$, thì $\sigma(d) = d$, vì $d$ là bộ duy nhất cho $X$.

Trước hết, cho $\sigma$ đổi chỗ $a$ và $b$ và giữ cố định mọi điểm khác. Khi đó $\sigma(X) = X$, nên $\sigma(d) = d$, và cả $a$ lẫn $b$ đều không phải là thành phần của $d$. Bây giờ chọn $c \in M$ khác $a$, khác $b$ và khác mọi thành phần của $d$. Cho $\tau$ đổi chỗ $a$ và $c$. Khi đó $\tau(d) = d$, nên $\tau(X) = X$. Nhưng $\tau(X) = \{(c, b), (b, c)\}$, mâu thuẫn. Lập luận này bao gồm cả trường hợp $d$ là bộ rỗng.
:::

::: lean prop:mstr-pairs
:::

Chương 5 chứng minh rằng các trường đóng đại số có tính khử phần tử ảo. Chương 10 và Chương 12 làm việc trong $T^{\mathrm{eq}}$ vì lý do này: ở đó mỗi tập định nghĩa được có một mã.

::: check chk:mstr-imaginaries
1. Phần tử nào của $\mathcal{E}$ cho một bản sao thứ hai của $M$ trong $\mathfrak{M}^{\mathrm{eq}}$?
2. Mặt phẳng trên $\mathbb{F}_5$ có bao nhiêu đường thẳng qua gốc tọa độ? Viết ra các mã của chúng.
3. Cho $V$ là một không gian vectơ vô hạn trên $\mathbb{F}_3$ và $v \neq 0$. Những bộ nào có thể là một mã của $\{v, -v\}$? Dùng tự đẳng cấu $x \mapsto -x$.
:::
