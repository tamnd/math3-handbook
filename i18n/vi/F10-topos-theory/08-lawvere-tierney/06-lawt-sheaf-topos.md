---
title: "Một topos các bó"
source: content/F10-topos-theory/08-lawvere-tierney/06-lawt-sheaf-topos.md
source_hash: "62f9ae79"
translator: agent
reviewed_by: ""
---

Các $j$-bó đóng đối với việc lấy giới hạn và vật lũy thừa, và $\Omega_j$ phân loại các vật con của chúng. Vậy chúng tạo thành một topos, và hàm tử bó liên kết làm cho topos đó thành một phần của $\mathcal{E}$. Mục này chỉ ra rằng mỗi phần như vậy của $\mathcal{E}$ đến từ đúng một toán tử.

## Topos

::: theorem thm:lawt-sheaf-topos (Các bó đối với một toán tử tạo thành một topos) {lean="none: chương này không có liên kết với Lean"}
Cho $j$ là một toán tử trên một topos $\mathcal{E}$. Khi đó $\mathsf{Sh}_j(\mathcal{E})$ là một topos. Các giới hạn hữu hạn và các vật lũy thừa của nó là các giới hạn hữu hạn và các vật lũy thừa của $\mathcal{E}$. Các vật con của một bó $F$ trong $\mathsf{Sh}_j(\mathcal{E})$ là các vật con đóng của nó trong $\mathcal{E}$, và $\top_j \colon 1 \to \Omega_j$ là một bộ phân loại vật con. Cặp $(\mathbf{a}, i)$, trong đó $i$ là phép bao hàm, là một cấu xạ hình học $\mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$.
:::

::: proof
Theo @prop:lawt-sheaf-facts, các giới hạn hữu hạn và các vật lũy thừa $Y^X$ của các bó là các bó. Chúng cũng có các tính chất phổ dụng của chúng trong phạm trù con đầy $\mathsf{Sh}_j(\mathcal{E})$. Một ánh xạ $m \colon C \to F$ giữa các bó là một đơn cấu khi và chỉ khi cặp hạt nhân của nó là đường chéo, và các cặp hạt nhân của các bó là như nhau trong cả hai phạm trù. Vậy các vật con của $F$ trong $\mathsf{Sh}_j(\mathcal{E})$ là các vật con của nó trong $\mathcal{E}$ mà là bó. Theo @prop:lawt-sheaf-facts, phần 3 và phần 4, đây là các vật con đóng, vì một bó là tách.

Theo @prop:lawt-closed-classifier, các ánh xạ $F \to \Omega_j$ tương ứng với các vật con đóng của $F$. Vật con mà $\varphi \colon F \to \Omega_j$ cho là kéo lùi của $\top$ theo $F \to \Omega_j \rightarrowtail \Omega$, và đó là kéo lùi của $\top_j$ theo $\varphi$. Vậy $\top_j$ là một bộ phân loại vật con, và $\Omega_j$ là một bó. Một phạm trù có các giới hạn hữu hạn, một bộ phân loại vật con và các vật lũy thừa là một topos (@thm:etop-ccc). Hàm tử $\mathbf{a}$ là một liên hợp trái của $i$ và bảo toàn các giới hạn hữu hạn (@thm:lawt-associated-sheaf).
:::

Vật tập lũy thừa của một bó $X$ trong $\mathsf{Sh}_j(\mathcal{E})$ là $\Omega_j^X$, theo @lem:etop-power-exponential. Các đối giới hạn hữu hạn trong $\mathsf{Sh}_j(\mathcal{E})$ là ảnh qua $\mathbf{a}$ của các đối giới hạn hữu hạn trong $\mathcal{E}$ (@cor:etop-finite-colimits), vì $\mathbf{a}$ là một liên hợp trái và $\mathbf{a} i \cong 1$. Topos $\mathsf{Sh}_j(\mathcal{E})$ có thể tầm thường: với $j = \top \, !_\Omega$, các bó là các vật cuối.

## Các phép nhúng và các topos con

::: definition def:lawt-embedding (Phép nhúng hình học và topos con) {lean="none: chương này không có liên kết với Lean"}
Một cấu xạ hình học $f \colon \mathcal{F} \to \mathcal{E}$ (@def:gmor-geometric-morphism) là một **phép nhúng hình học** nếu $f_\ast$ là đầy đủ và trung thành. Hai phép nhúng $e \colon \mathcal{F} \to \mathcal{E}$ và $e' \colon \mathcal{F}' \to \mathcal{E}$ là *tương đương* nếu có một phép tương đương $\varphi \colon \mathcal{F} \to \mathcal{F}'$ với $e'_\ast \varphi \cong e_\ast$. Một **topos con** của $\mathcal{E}$ là một lớp tương đương của các phép nhúng vào $\mathcal{E}$.
:::

Theo @thm:adj-reflective, $f$ là một phép nhúng khi và chỉ khi đối đơn vị $f^\ast f_\ast \to 1$ là một đẳng cấu. Phép bao hàm $i \colon \mathsf{Sh}_j(\mathcal{E}) \to \mathcal{E}$ là một phép nhúng.

Mỗi cấu xạ hình học cho một toán tử. Cho $f \colon \mathcal{F} \to \mathcal{E}$ có đơn vị $\eta \colon 1 \to f_\ast f^\ast$. Cả $f^\ast$ và $f_\ast$ đều bảo toàn các đơn cấu và các tích thớ, nên $f_\ast f^\ast A$ là một vật con của $f_\ast f^\ast X$ với $A \le X$.

::: lemma lem:lawt-operator-of-morphism (Toán tử của một cấu xạ hình học) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một cấu xạ hình học. Với một vật con $A$ của $X$ trong $\mathcal{E}$, cho
$$ \overline{A} = \eta_X^{-1} (f_\ast f^\ast A) . $$
Đây là một toán tử bao đóng phổ dụng. Ta gọi toán tử $j_f$ của nó là toán tử của $f$. Hơn nữa:

1. $f^\ast \overline{A} = f^\ast A$ như các vật con của $f^\ast X$;
2. $f^\ast$ gửi mỗi đơn cấu trù mật đối với $j_f$ đến một đẳng cấu;
3. $f_\ast G$ là một $j_f$-bó với mỗi vật $G$ của $\mathcal{F}$.
:::

::: proof
Cho $m \colon A \rightarrowtail X$. Theo tính tự nhiên, $\eta_X m = f_\ast f^\ast (m) \, \eta_A$, nên $A \le \overline{A}$. Với $g \colon Y \to X$, tính tự nhiên cho $\eta_X g = f_\ast f^\ast (g) \, \eta_Y$, và $f_\ast f^\ast$ bảo toàn các tích thớ, nên
$$ g^{-1} (\overline{A}) = \eta_Y^{-1} \bigl( (f_\ast f^\ast g)^{-1} (f_\ast f^\ast A) \bigr) = \eta_Y^{-1} \bigl( f_\ast f^\ast (g^{-1} A) \bigr) = \overline{g^{-1} A} . $$
Các giao là các tích thớ, và $f_\ast f^\ast$ và $\eta_X^{-1}$ bảo toàn chúng, nên $\overline{A \wedge B} = \overline{A} \wedge \overline{B}$.

Với phần 1, $f^\ast$ bảo toàn các tích thớ, nên $f^\ast \overline{A} = (f^\ast \eta_X)^{-1} (f^\ast f_\ast f^\ast A)$. Cho $k \colon f^\ast \overline{A} \rightarrowtail f^\ast X$ là đơn cấu, với $f^\ast \eta_X \, k = f^\ast f_\ast (f^\ast m) \, b$ với một ánh xạ $b$. Cho $\varepsilon$ là đối đơn vị. Đẳng thức tam giác $\varepsilon_{f^\ast X} \, f^\ast \eta_X = 1$ và tính tự nhiên của $\varepsilon$ cho
$$ k = \varepsilon_{f^\ast X} \, f^\ast \eta_X \, k = \varepsilon_{f^\ast X} \, f^\ast f_\ast (f^\ast m) \, b = f^\ast m \, \varepsilon_{f^\ast A} \, b . $$
Vậy $f^\ast \overline{A} \le f^\ast A$, và $f^\ast A \le f^\ast \overline{A}$ vì $A \le \overline{A}$. Phần 1 cho $\overline{\overline{A}} = \eta_X^{-1} (f_\ast f^\ast \overline{A}) = \overline{A}$. Vậy bao đóng này là một toán tử bao đóng phổ dụng.

Với phần 2, nếu $A$ trù mật trong $X$, thì $f^\ast A = f^\ast \overline{A} = f^\ast X$. Với phần 3, cho $m \colon A \rightarrowtail X$ là trù mật. Phép liên hợp biến phép hạn chế dọc theo $m$, từ $\mathcal{E}(X, f_\ast G)$ đến $\mathcal{E}(A, f_\ast G)$, thành phép hạn chế dọc theo $f^\ast m$, từ $\mathcal{F}(f^\ast X, G)$ đến $\mathcal{F}(f^\ast A, G)$. Đây là một song ánh theo phần 2.
:::

Các toán tử được sắp thứ tự theo các bao đóng của chúng: $j \le k$ nếu $\overline{A}^j \le \overline{A}^k$ với mọi $A$, trong đó $\overline{A}^j$ là bao đóng đối với $j$. Theo $(\ast)$ trong chứng minh của @thm:lawt-closure, $\overline{A}^j = \chi_A^{-1}(J_j)$, trong đó $J_j$ là vật con mà $j$ phân loại. Vậy $j \le k$ khi và chỉ khi $J_j \le J_k$. Với các tiền bó, đây là thứ tự của @thm:lawt-grothendieck.

::: lemma lem:lawt-order (Các toán tử lớn hơn có ít bó hơn) {lean="none: chương này không có liên kết với Lean"}
Với các toán tử $j$ và $k$ trên $\mathcal{E}$, ta có $j \le k$ khi và chỉ khi mỗi $k$-bó là một $j$-bó. Đặc biệt, $j = k$ khi và chỉ khi $\mathsf{Sh}_j(\mathcal{E}) = \mathsf{Sh}_k(\mathcal{E})$.
:::

::: proof
Nếu $j \le k$, thì mỗi đơn cấu trù mật đối với $j$ là trù mật đối với $k$, nên một $k$-bó có tính chất mở rộng đối với mỗi đơn cấu trù mật đối với $j$. Ngược lại, giả sử mỗi $k$-bó là một $j$-bó, và cho $A \rightarrowtail X$ trù mật đối với $j$. Hai vật con $\overline{A}^k$ và $X$ của $X$ đều đóng đối với $k$, nên chúng có các ánh xạ phân loại $X \to \Omega_k$. Trên $A$, cả hai ánh xạ phân loại chính $A$, vì $A \wedge \overline{A}^k = A$. Vật $\Omega_k$ là một $k$-bó, nên là một $j$-bó, và hai ánh xạ bằng nhau. Vậy $\overline{A}^k = X$, và mỗi đơn cấu trù mật đối với $j$ là trù mật đối với $k$. Với $A \le X$ bất kỳ, vật con $A$ trù mật đối với $j$ trong $\overline{A}^j$, nên nó trù mật đối với $k$ ở đó: $\overline{A}^j \wedge \overline{A}^k = \overline{A}^j$. Vậy $j \le k$.
:::

::: theorem thm:lawt-embedding (Các phép nhúng là các phép bao hàm của các bó) {lean="none: chương này không có liên kết với Lean"}
Cho $f \colon \mathcal{F} \to \mathcal{E}$ là một phép nhúng hình học với toán tử $j = j_f$.

1. $f_\ast$ là một phép tương đương giữa $\mathcal{F}$ và $\mathsf{Sh}_j(\mathcal{E})$, và $j$ là toán tử duy nhất mà đối với nó $f_\ast$ là một phép tương đương lên topos các bó của toán tử đó.
2. Toán tử của phép bao hàm $\mathsf{Sh}_k(\mathcal{E}) \to \mathcal{E}$ là $k$. Hai phép nhúng cho cùng một topos con khi và chỉ khi chúng có cùng toán tử. Vậy các topos con của $\mathcal{E}$ tương ứng với các toán tử trên $\mathcal{E}$.
:::

::: proof
1. Theo @lem:lawt-operator-of-morphism, $f_\ast$ nhận giá trị trong các $j$-bó, và nó là đầy đủ và trung thành. Cho $F$ là một $j$-bó. Ta chỉ ra rằng $\eta_F \colon F \to Y = f_\ast f^\ast F$ là một đẳng cấu, và từ đó $F$ nằm trong ảnh của $f_\ast$ sai khác đẳng cấu.

*Đơn cấu.* Hàm tử $f_\ast f^\ast$ bảo toàn các tích và đường chéo, và $\eta_{F \times F} = \eta_F \times \eta_F$. Vậy cặp hạt nhân của $\eta_F$ là $\eta_{F \times F}^{-1} (f_\ast f^\ast \Delta_F) = \overline{\Delta}_F$, bao đóng đối với $j$. Một bó là tách, nên $\overline{\Delta}_F = \Delta_F$ (@prop:lawt-separated), và $\eta_F$ là một đơn cấu.

*Trù mật.* Đối đơn vị $\varepsilon$ là một đẳng cấu, và $\varepsilon_{f^\ast F} \, f^\ast \eta_F = 1$, nên $f^\ast \eta_F$ là một đẳng cấu. Vậy $f^\ast F = f^\ast Y$ như các vật con của $f^\ast Y$, và bao đóng của $F$ trong $Y$ là $\eta_Y^{-1} (f_\ast f^\ast F) = \eta_Y^{-1} (f_\ast f^\ast Y) = Y$.

*Đẳng cấu.* Ánh xạ đồng nhất của $F$ mở rộng dọc theo đơn cấu trù mật $\eta_F$ thành $r \colon Y \to F$ với $r \eta_F = 1$. Các ánh xạ $\eta_F r$ và $1_Y$ trùng nhau trên $F$, và $Y$ là một bó, nên $\eta_F r = 1$.

Vậy ảnh của $f_\ast$, đóng đối với đẳng cấu, là $\mathsf{Sh}_j(\mathcal{E})$. Nếu $f_\ast$ cũng là một phép tương đương lên $\mathsf{Sh}_k(\mathcal{E})$, thì $\mathsf{Sh}_k(\mathcal{E}) = \mathsf{Sh}_j(\mathcal{E})$, và $k = j$ theo @lem:lawt-order.

2. Phần 1 áp dụng cho phép bao hàm của $\mathsf{Sh}_k(\mathcal{E})$ nói rằng toán tử $j$ của nó có $\mathsf{Sh}_j(\mathcal{E}) = \mathsf{Sh}_k(\mathcal{E})$, nên $j = k$. Nếu $e'_\ast \varphi \cong e_\ast$ với một phép tương đương $\varphi$, thì $e_\ast$ và $e'_\ast$ có cùng ảnh sai khác đẳng cấu, nên theo phần 1 các toán tử của chúng có cùng các bó và bằng nhau. Ngược lại, các phép nhúng có cùng toán tử $j$ đều tương đương với phép bao hàm của $\mathsf{Sh}_j(\mathcal{E})$, theo phần 1.
:::

::: corollary cor:lawt-subtoposes-presheaves (Các topos Grothendieck là các topos con của các topos tiền bó) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathcal{C}$ là một phạm trù nhỏ. Các topos con của $\mathsf{PSh}(\mathcal{C})$ tương ứng với các tôpô Grothendieck trên $\mathcal{C}$, và topos con của $J$ là $\mathsf{Sh}(\mathcal{C}, J)$. Một topos là một topos Grothendieck khi và chỉ khi nó có một phép nhúng hình học vào $\mathsf{PSh}(\mathcal{C})$ với một phạm trù nhỏ $\mathcal{C}$ nào đó.
:::

::: proof
Theo @thm:lawt-embedding, các topos con tương ứng với các toán tử, và theo @thm:lawt-grothendieck, các toán tử tương ứng với các tôpô. Với $j$ có tôpô $J_j$, các $j$-bó là các $J_j$-bó (@prop:lawt-sheaves-presheaves). Một topos Grothendieck tương đương với một $\mathsf{Sh}(\mathcal{C}, J)$ nào đó (@def:shfs-grothendieck-topos), và phép tương đương này, tiếp theo là phép bao hàm, là một phép nhúng. Ngược lại, một topos có một phép nhúng vào $\mathsf{PSh}(\mathcal{C})$ thì tương đương với $\mathsf{Sh}_j(\mathsf{PSh}(\mathcal{C})) = \mathsf{Sh}(\mathcal{C}, J_j)$ theo @thm:lawt-embedding.
:::

Chứng minh không dùng phần nào của định lý Giraud. Một topos con nhiều hơn một topos sai khác tương đương. Topos các đồ thị có bốn topos con. Với $1_\Omega$, đó là mọi đồ thị, với $\neg\neg$ là các đồ thị đầy đủ, và với $v \vee {-}$ là các đồ thị có một đỉnh. Với $\top \, !_\Omega$, đó chỉ là các đồ thị có một đỉnh và một cạnh. Topos con thứ hai và thứ ba đều tương đương với $\mathsf{Set}$, qua các đỉnh và qua các cạnh. Chúng là các phần khác nhau của topos các đồ thị.

::: check chk:lawt-sheaf-topos
Với toán tử $v \vee {-}$ trên các đồ thị, hãy liệt kê các sàng đóng trên $V$ và trên $E$, và vẽ $\Omega_j$ như một đồ thị. Kiểm tra rằng nó là một đồ thị có một đỉnh, như mỗi bó đối với $v \vee {-}$ phải là.
:::
