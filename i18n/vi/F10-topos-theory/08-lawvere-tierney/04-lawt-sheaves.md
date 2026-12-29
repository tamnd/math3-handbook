---
title: "Các bó đối với một toán tử"
source: content/F10-topos-theory/08-lawvere-tierney/04-lawt-sheaves.md
source_hash: "1d352208"
translator: agent
reviewed_by: ""
---

Trong mục này $j$ là một toán tử trên một topos $\mathcal{E}$, và “trù mật” và “đóng” là đối với $j$. Một bó trên một không gian là một tiền bó mà đối với nó, mỗi họ tương thích cho trên một phủ dán được theo đúng một cách. Với một toán tử, một vật con trù mật đóng vai trò của phủ.

::: definition def:lawt-sheaf (Bó đối với một toán tử) {lean="none: chương này không có liên kết với Lean"}
Một vật $F$ của $\mathcal{E}$ là *tách* đối với $j$ nếu, với mỗi đơn cấu trù mật $m \colon A \rightarrowtail X$, hai ánh xạ $X \to F$ trùng nhau trên $A$ thì bằng nhau. Nó là một *bó* đối với $j$, hay một $j$-bó, nếu với mỗi đơn cấu trù mật $m \colon A \rightarrowtail X$, ánh xạ
$$ \mathcal{E}(X, F) \to \mathcal{E}(A, F) , \qquad \psi \mapsto \psi m $$
là một song ánh. Vậy mỗi ánh xạ $A \to F$ mở rộng được theo đúng một cách đến $X$. Ta viết $\mathsf{Sh}_j(\mathcal{E})$ cho phạm trù con đầy của các $j$-bó.
:::

@fig:lawt-sheaf-condition vẽ điều kiện này.

::: figure fig:lawt-sheaf-condition {fig=f10-lawt-sheaf-condition width=0.9}
Điều kiện bó đối với một toán tử. Một phần trù mật $A$ của $X$, một ánh xạ $\varphi$ từ $A$ vào một bó $F$, được thể hiện bằng màu của các đỉnh, và mở rộng duy nhất $\psi$ của nó đến $X$. Ví dụ là toán tử $\neg\neg$ trên các đồ thị: $A$ có mọi đỉnh của $X$ và chỉ một số cạnh của nó, và $F$ là một đồ thị đầy đủ. Chương trình kiểm tra rằng $A$ trù mật, rằng $F$ là một bó, và rằng có đúng một mở rộng.
:::

Với $j = 1_\Omega$, chỉ $X$ là trù mật trong $X$, nên mỗi vật là một bó. Với $j = \top \, !_\Omega$, đơn cấu $0 \rightarrowtail X$ là trù mật, nên một bó $F$ có đúng một ánh xạ $X \to F$ với mỗi $X$, và $F$ là vật cuối. Mỗi vật cuối là một bó đối với mỗi toán tử.

## Các tiền bó

Với các tiền bó, khái niệm mới chính là bó của Chương 2.

::: proposition prop:lawt-sheaves-presheaves (Các bó đối với một toán tử trên các tiền bó) {lean="none: chương này không có liên kết với Lean"}
Cho $j$ là một toán tử trên $\mathsf{PSh}(\mathcal{C})$ và $J = J_j$ là tôpô của nó (@thm:lawt-grothendieck). Một tiền bó là một $j$-bó khi và chỉ khi nó là một $J$-bó (@def:gtop-sheaf), và nó là tách đối với $j$ khi và chỉ khi nó là tách đối với $J$.
:::

::: proof
Một sàng $S$ trên $c$ là một tiền bó con của $\mathsf{y}(c)$ với $\chi_S(f) = f^\ast S$. Theo @thm:lawt-grothendieck, $f \in \overline{S}$ khi và chỉ khi $f^\ast S$ phủ. Vậy $\overline{S} = \mathsf{y}(c)$ khi và chỉ khi $S$ phủ $c$: các sàng phủ là các vật con trù mật của các hàm tử biểu diễn được. Theo @prop:gtop-matching-map, các ánh xạ $S \to F$ là các họ tương thích trên $S$, và các mở rộng của chúng đến $\mathsf{y}(c)$ là các phần tử dán của chúng. Vậy một $j$-bó là một $J$-bó, và điều tương tự đúng với các vật tách.

Ngược lại, cho $F$ là một $J$-bó, $A \rightarrowtail X$ trù mật và $\varphi \colon A \to F$. Với $x \in X(c)$, sàng $S = \chi_A(x)$ phủ $c$, và $(\varphi(x \cdot f))_{f \in S}$ là một họ tương thích, vì $\varphi(x \cdot f) \cdot g = \varphi(x \cdot f g)$. Cho $\psi(x)$ là phần tử dán của nó. Với một mũi tên $g$ vào $c$ và mỗi $h \in g^\ast S$, ta có $\psi(x) \cdot g h = \varphi(x \cdot g h)$. Vậy $\psi(x) \cdot g$ và $\psi(x \cdot g)$ là các phần tử dán của cùng một họ trên sàng phủ $g^\ast S = \chi_A(x \cdot g)$, nên chúng bằng nhau. Vậy $\psi$ là một ánh xạ tiền bó. Nếu $x \in A(c)$, thì $S = \top_c$ và $\psi(x) = \varphi(x)$. Mỗi mở rộng $\psi'$ của $\varphi$ có $\psi'(x) \cdot f = \varphi(x \cdot f)$ với $f \in S$, nên $\psi'(x) = \psi(x)$. Cùng lập luận đó với “nhiều nhất một phần tử dán” xử lý các vật tách.
:::

Với các toán tử trên đồ thị của @ex:lawt-graph-operators, các bó là các bó của bảng trong Mục 2.6. Với $\neg\neg$, chúng là các đồ thị có đúng một cạnh từ mỗi đỉnh đến mỗi đỉnh, và với $v \vee {-}$, chúng là các đồ thị có đúng một đỉnh.

## Các vật tách và đường chéo

::: proposition prop:lawt-separated (Các vật tách) {lean="none: chương này không có liên kết với Lean"}
Một vật $F$ là tách đối với $j$ khi và chỉ khi đường chéo $\Delta \colon F \rightarrowtail F \times F$ là đóng.
:::

::: proof
Cho $\Delta$ là đóng, và cho $u, v \colon X \to F$ trùng nhau trên một vật con trù mật $A \rightarrowtail X$. Bộ cân bằng của chúng là $E = (u, v)^{-1} (\Delta)$. Theo tính ổn định, $\overline{E} = (u, v)^{-1} (\overline{\Delta}) = E$, nên $E$ là đóng. Vì $A \le E$, ta được $X = \overline{A} \le \overline{E} = E$. Vậy $u = v$.

Ngược lại, cho $F$ là tách. Bao đóng của $\Delta$ trong $\overline{\Delta}$ là $\overline{\Delta} \wedge \overline{\Delta} = \overline{\Delta}$ (Mục 8.2), nên $\Delta$ trù mật trong $\overline{\Delta}$. Hai phép chiếu $\overline{\Delta} \to F$ trùng nhau trên $\Delta$, nên chúng bằng nhau. Một vật con của $F \times F$ có hai phép chiếu bằng nhau thì nằm trong $\Delta$. Vậy $\overline{\Delta} = \Delta$.
:::

::: proposition prop:lawt-sheaf-facts (Các giới hạn, các vật lũy thừa và các vật con của các bó) {lean="none: chương này không có liên kết với Lean"}
1. Một giới hạn trong $\mathcal{E}$ của một biểu đồ các $j$-bó là một $j$-bó.
2. Nếu $Y$ là một $j$-bó, thì $Y^X$ là một $j$-bó với mỗi vật $X$.
3. Một vật con đóng của một $j$-bó là một $j$-bó.
4. Nếu $F$ là tách và một vật con $C$ của $F$ là một $j$-bó, thì $C$ đóng trong $F$.
:::

::: proof
1. Cho $F = \lim F_i$. Với mỗi $X$, $\mathcal{E}(X, F) \cong \lim_i \mathcal{E}(X, F_i)$, tự nhiên theo $X$. Phép hạn chế dọc theo một đơn cấu trù mật $m$ là một giới hạn của các song ánh, nên nó là một song ánh.
2. Cho $m \colon A \rightarrowtail B$ là trù mật. Các ánh xạ $B \to Y^X$ tương ứng với các ánh xạ $B \times X \to Y$, tự nhiên theo $B$. Đơn cấu $m \times 1 \colon A \times X \rightarrowtail B \times X$ là $\pi^{-1}(A)$ với phép chiếu $\pi \colon B \times X \to B$. Theo tính ổn định, bao đóng của nó là $\pi^{-1}(\overline{A}) = B \times X$, nên nó trù mật. Vì $Y$ là một bó, phép hạn chế dọc theo $m \times 1$ là một song ánh.
3. Cho $C \rightarrowtail F$ là đóng, $m \colon A \rightarrowtail X$ trù mật và $\varphi \colon A \to C$. Mở rộng $\varphi$, xem như một ánh xạ vào $F$, thành $\psi \colon X \to F$. Khi đó $\psi^{-1}(C)$ là đóng theo tính ổn định và chứa $A$, nên nó là $X$, và $\psi$ phân tích qua $C$. Mở rộng này là duy nhất, vì $C \rightarrowtail F$ là một đơn cấu và $F$ là tách.
4. $C$ trù mật trong $\overline{C}$. Ánh xạ đồng nhất của $C$ mở rộng thành một ánh xạ $r \colon \overline{C} \to C$. Đơn cấu $\overline{C} \rightarrowtail F$ và hợp thành $\overline{C} \to C \rightarrowtail F$ trùng nhau trên $C$, và $F$ là tách, nên chúng bằng nhau. Do đó $\overline{C} \le C$.
:::

## Bó các giá trị chân lý đóng

::: proposition prop:lawt-closed-classifier (Bó các giá trị chân lý đóng) {lean="none: chương này không có liên kết với Lean"}
Cho $\Omega_j \rightarrowtail \Omega$ là bộ cân bằng của $j$ và $1_\Omega$.

1. Ánh xạ $j$ phân tích qua $\Omega_j$, và $\top$ phân tích qua $\Omega_j$ thành $\top_j \colon 1 \to \Omega_j$.
2. Với mỗi $X$, các ánh xạ $X \to \Omega_j$ tương ứng với các vật con đóng của $X$, qua $\varphi \mapsto$ vật con mà $\varphi$ phân loại khi xem như một ánh xạ vào $\Omega$. Sự tương ứng này tự nhiên theo $X$.
3. $\Omega_j$ là một $j$-bó.
:::

::: proof
1. $j j = j$ và $j \top = \top$.
2. Một ánh xạ $\varphi \colon X \to \Omega$ phân loại một vật con đóng $A$ khi và chỉ khi $j \chi_A = \chi_A$, tức là khi $\varphi$ phân tích qua bộ cân bằng $\Omega_j$. Phép phân tích này là duy nhất, vì $\Omega_j \rightarrowtail \Omega$ là một đơn cấu. Tính tự nhiên là $\chi_A f = \chi_{f^{-1} A}$.
3. Cho $m \colon A \rightarrowtail X$ là trù mật. Theo phần 2, phép hạn chế dọc theo $m$ trở thành ánh xạ $C \mapsto C \wedge A$ từ các vật con đóng của $X$ đến các vật con đóng của $A$. Gửi một vật con đóng $D$ của $A$ đến bao đóng $\overline{D}$ của nó trong $X$. Bao đóng của $D$ trong $A$ là $\overline{D} \wedge A$, và nó là $D$ vì $D$ đóng trong $A$. Với $C$ đóng trong $X$, $\overline{C \wedge A} = \overline{C} \wedge \overline{A} = C \wedge X = C$. Vậy hai ánh xạ là các song ánh ngược nhau.
:::

Cho $i \colon \Omega_j \rightarrowtail \Omega$ là đơn cấu, và viết $j = i r$ với $r \colon \Omega \to \Omega_j$. Khi đó $j i = i$. Nếu $j$ phân tích qua một vật con $B$ của $\Omega$, thì $i = j i$ cũng vậy. Vậy $\Omega_j$ là vật con nhỏ nhất mà $j$ phân tích qua, tức là ảnh của $j$ (@thm:etop-image). Ánh xạ $r$ gửi một giá trị chân lý đến bao đóng của nó.

::: check chk:lawt-sheaves
Cho $u$ là một vật dưới cuối. Chỉ ra rằng đối với toán tử $u \vee {-}$, đơn cấu $0 \rightarrowtail u$ là trù mật. Từ đó suy ra rằng mỗi ánh xạ $u \to F$ vào một bó $F$ cũng chính là ánh xạ duy nhất $0 \to F$, tức là $\mathcal{E}(u, F)$ có đúng một phần tử.
:::
