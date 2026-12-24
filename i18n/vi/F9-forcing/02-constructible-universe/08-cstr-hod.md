---
title: "Định nghĩa được từ các số thứ tự"
source: content/F9-forcing/02-constructible-universe/08-cstr-hod.md
source_hash: "6e0af438"
translator: agent
reviewed_by: ""
---

Có một cách thứ hai để thu được một mô hình của tiên đề chọn bên trong một mô hình của ZF không? Tiên đề chọn đòi hỏi một thứ tự tốt cho mỗi tập. Các số thứ tự có sẵn một thứ tự tốt ngay từ đầu. Vậy ta hãy gom các tập mà có thể gọi tên bằng các số thứ tự. Nếu mỗi phần tử của $A$ có một tên, và các tên có một thứ tự tốt, thì $A$ cũng có một thứ tự tốt.

Số $\omega_1$ có một tên: “số thứ tự nhỏ nhất không đếm được”. Tập $\mathcal{P}(\omega)$ cũng có tên, tập $V_{\omega + 5}$ có tên với tham số $\omega + 5$, và mỗi số thứ tự $\gamma$ có tên “$x = \gamma$” với tham số $\gamma$. Một tên là một công thức với hữu hạn số thứ tự làm tham số, và nó đúng với đúng một tập trong $\mathbf{V}$.

## Một công thức cho mọi tên

Có một khó khăn. Trong ngôn ngữ của lý thuyết tập hợp, ta không thể nói “có một công thức $\varphi$ chỉ đúng với $x$”, vì tính đúng trong $\mathbf{V}$ không định nghĩa được, cũng theo định lý Tarski. Nhưng tính đúng trong một tập $V_\beta$ là một quan hệ giữa các tập. Vậy ta chỉ xét những tên dùng được trong một $V_\beta$ nào đó.

::: definition def:cstr-od (Định nghĩa được từ số thứ tự, HOD)
Một tập $x$ là một **tập định nghĩa được từ số thứ tự** nếu có một số thứ tự $\beta$, một mã $\varphi$ của một công thức, và các số thứ tự $\gamma_1, \dots, \gamma_k < \beta$ sao cho $x$ là phần tử duy nhất của $V_\beta$ với
$$ (V_\beta, \in) \models \varphi[x, \gamma_1, \dots, \gamma_k] . $$ {#eq:cstr-od}
Ta viết $\mathrm{OD}$ cho lớp các tập này. Một tập $x$ là một **tập định nghĩa được di truyền từ số thứ tự** nếu $x$ và mọi phần tử của $\operatorname{TC}(x)$ định nghĩa được từ số thứ tự. Ta viết $\mathbf{HOD}$ cho lớp các tập này.
:::

Cả hai lớp được cho bởi các công thức không có tham số. Bổ đề tiếp theo chỉ ra rằng không mất gì cả.

::: lemma lem:cstr-od-meaning (Các tên trong V)
Cho $\varphi(x, z_1, \dots, z_k)$ là một công thức. Lý thuyết ZF chứng minh: nếu $\gamma_1, \dots, \gamma_k$ là các số thứ tự và $x$ là tập duy nhất thỏa $\varphi(x, \gamma_1, \dots, \gamma_k)$ thì $x \in \mathrm{OD}$.
:::

::: proof
Theo nguyên lý phản chiếu (@thm:cum-reflection), có một số thứ tự giới hạn $\beta$ với $x, \gamma_1, \dots, \gamma_k \in V_\beta$ sao cho $V_\beta$ phản chiếu $\varphi$. Cho $y \in V_\beta$. Khi đó $(V_\beta, \in) \models \varphi[y, \bar{\gamma}]$ tương đương với $\varphi(y, \bar{\gamma})$, và điều này chỉ đúng với $y = x$.
:::

Theo chiều kia, bản thân @eq:cstr-od là một công thức của lý thuyết tập hợp. Nó gọi tên $x$ trong $\mathbf{V}$ từ các số thứ tự $\beta$ và $\gamma_1, \dots, \gamma_k$ và từ mã $\varphi$. Mã này là một tập trong $V_\omega$, nên nó là $d(n)$ với một số $n$ nào đó, và $n$ cũng là một số thứ tự.

## Một danh sách mọi tập định nghĩa được từ số thứ tự

Ta sắp thứ tự các dãy hữu hạn những số thứ tự. Trước hết ta so sánh các thành phần lớn nhất, rồi so sánh độ dài, rồi so sánh các thành phần từ trái sang phải. Ví dụ,
$$ (3, 1) < (0, 5) < (5, 0) < (0, 0, 5) < (\omega) . $$
Dãy rỗng đứng đầu. Đây là một thứ tự tốt. Thật vậy, trong một lớp dãy khác rỗng, trước hết ta lấy các dãy mà thành phần lớn nhất nhận giá trị nhỏ nhất, rồi trong số đó lấy các dãy có độ dài nhỏ nhất. Sau đó ta lấy thành phần thứ nhất nhỏ nhất, thành phần thứ hai nhỏ nhất, và cứ thế. Với mỗi số thứ tự $\mu$, các dãy có thành phần lớn nhất không quá $\mu$ tạo thành một tập. Vậy các dãy đứng trước một dãy cho trước tạo thành một tập, và ta có thể đánh số mọi dãy bằng các số thứ tự. Gọi $s_\xi$ là dãy được đánh số $\xi$.

Cho $s_\xi = (\beta, n, \gamma_1, \dots, \gamma_k)$ với $n < \omega$ và một mã $d(n) = \varphi$, và giả sử có đúng một $x \in V_\beta$ thỏa @eq:cstr-od. Khi đó đặt $E(\xi) = x$. Trong mọi trường hợp khác, đặt $E(\xi) = \emptyset$. Vậy $E$ là một hàm lớp trên các số thứ tự, được cho bởi một công thức không có tham số, và
$$ \mathrm{OD} = \{E(\xi) : \xi \in \mathbf{Ord}\} . $$ {#eq:cstr-list}
Ở đây $\emptyset$ định nghĩa được từ số thứ tự, nên trường hợp thứ hai không thêm gì.

::: theorem thm:cstr-hod (HOD là một mô hình của ZFC)
Lý thuyết ZF chứng minh rằng $\mathbf{HOD}$ là một mô hình trong, và rằng tiên đề chọn đúng trong $\mathbf{HOD}$.
:::

Đây là một sơ đồ, với một định lý cho mỗi tiên đề của ZFC.

@fig:cstr-hod cho thấy mô hình này nằm ở đâu.

::: figure fig:cstr-hod {fig=f9-cstr-hod width=0.95}
Ba lớp $\mathbf{L} \subseteq \mathbf{HOD} \subseteq \mathbf{V}$. ZFC không quyết định được có bao hàm nào trong hai bao hàm này là một đẳng thức hay không. Bảng bên phải cho thấy những gì có thể xảy ra.
:::

::: proof
*Một phép thử.* Một tập $x$ thuộc $\mathbf{HOD}$ khi và chỉ khi $x \in \mathrm{OD}$ và $x \subseteq \mathbf{HOD}$, vì $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. Vậy $\mathbf{HOD}$ bắc cầu. Một số thứ tự $\gamma$ thuộc $\mathrm{OD}$, và các phần tử của nó là số thứ tự. Vậy $\mathbf{Ord} \subseteq \mathbf{HOD}$ theo quy nạp.

*Một phần tử hữu ích.* Với mỗi số thứ tự $\beta$, tập $H_\beta = V_\beta \cap \mathbf{HOD}$ thuộc $\mathbf{HOD}$. Nó là một tập con của $\mathbf{HOD}$, và nó được gọi tên bằng công thức “$x = V_\beta \cap \mathbf{HOD}$” với tham số $\beta$.

Ta dùng các phép thử của @prop:absm-axiom-tests. Các tiên đề ngoại diên và chính quy đúng, và $\omega \in \mathbf{HOD}$.

*Cặp, hợp, tập lũy thừa và thay thế.* Trong mỗi trường hợp, ta cần một phần tử của $\mathbf{HOD}$ chứa một số phần tử nhất định của $\mathbf{HOD}$. Với tiên đề cặp, đó là $a$ và $b$. Với tiên đề hợp, đó là các phần tử của $\bigcup A$, và với tiên đề tập lũy thừa, đó là các phần tử của $\mathcal{P}(A) \cap \mathbf{HOD}$. Với tiên đề thay thế, đó là các giá trị $y \in \mathbf{HOD}$ mà một công thức cho với các phần tử $x$ của $A$. Trong mỗi trường hợp, chúng tạo thành một tập trong $\mathbf{V}$, nên hạng của chúng bị chặn, và tất cả chúng thuộc $H_\beta$ với một $\beta$ nào đó.

*Tách.* Cho $A, p_1, \dots, p_m \in \mathbf{HOD}$, và đặt $S = \{x \in A : \varphi^{\mathbf{HOD}}(x, p_1, \dots, p_m)\}$. Khi đó $S \subseteq A \subseteq \mathbf{HOD}$. Các tập $A$ và $p_1, \dots, p_m$ thuộc $\mathrm{OD}$, nên $A = E(\xi_0)$ và $p_i = E(\xi_i)$ với các số thứ tự nào đó. Khi đó $S$ là tập $y$ duy nhất với
$$ \forall x\ \bigl(x \in y \leftrightarrow x \in E(\xi_0) \wedge \varphi^{\mathbf{HOD}}(x, E(\xi_1), \dots, E(\xi_m))\bigr) . $$
Đây là một công thức với các tham số $\xi_0, \dots, \xi_m$, vì $\mathbf{HOD}$ và $E$ được cho bởi các công thức không có tham số. Vậy $S \in \mathrm{OD}$ theo @lem:cstr-od-meaning, và $S \in \mathbf{HOD}$ theo phép thử.

*Chọn.* Cho $A \in \mathbf{HOD}$. Với $x \in A$, cho $\nu(x)$ là số thứ tự $\xi$ nhỏ nhất với $E(\xi) = x$. Số này tồn tại, vì $x \in \mathrm{OD}$. Hàm $\nu = \{(x, \nu(x)) : x \in A\}$ là một đơn ánh. Các phần tử của nó là các cặp gồm những phần tử của $\mathbf{HOD}$, nên chúng thuộc $\mathbf{HOD}$. Với $A = E(\xi_0)$, ta có thể gọi tên $\nu$ từ số thứ tự $\xi_0$. Vậy $\nu \in \mathrm{OD}$, và $\nu \in \mathbf{HOD}$. Trong $\mathbf{HOD}$, nó là một đơn ánh từ $A$ vào các số thứ tự, và nó cho một thứ tự tốt của $A$. Vậy mỗi tập trong $\mathbf{HOD}$ có một thứ tự tốt trong $\mathbf{HOD}$, và theo @thm:cho-equivalence, tiên đề chọn đúng ở đó.
:::

Điều này cho một chứng minh thứ hai rằng tiên đề chọn phi mâu thuẫn tương đối với ZF: ta dùng @thm:absm-relative-consistency với lớp $\mathbf{HOD}$. Chứng minh này không cần tính tuyệt đối, các tầng, hay sự phản chiếu cho một phân cấp mới. Nó ngắn, và nó chỉ dùng một ý tưởng. Cái giá phải trả là ta biết về $\mathbf{HOD}$ ít hơn về $\mathbf{L}$. Chứng minh không cho ta biết gì về lực lượng của $\mathcal{P}(\omega)$ trong $\mathbf{HOD}$.

::: example ex:cstr-hod-reals (Tập các số thực)
Tập $\mathbb{R} = \mathcal{P}(\omega)$ định nghĩa được từ số thứ tự mà không cần tham số nào. Tập này có thuộc $\mathbf{HOD}$ không? Theo phép thử, điều này đúng khi và chỉ khi mỗi số thực định nghĩa được từ số thứ tự. Các số thực trong $\mathbf{HOD}$ có một thứ tự tốt, và thứ tự này định nghĩa được: ta so sánh $\nu(x)$ và $\nu(y)$. Vậy $\mathbb{R} \in \mathbf{HOD}$ kéo theo rằng $\mathbb{R}$ có một thứ tự tốt định nghĩa được.

Nếu ta bỏ các số thứ tự và hỏi về những tập có một tên không có tham số thì ta không thể viết điều này thành một công thức. Giả sử một công thức làm được điều đó trong mỗi mô hình của ZF. Chỉ có đếm được tên. Vậy trong một mô hình có không đếm được số thứ tự, một số thứ tự nào đó không có tên. Khi đó số nhỏ nhất trong các số như vậy sẽ có một tên.
:::

## Những gì đã biết về các bao hàm

Lớp $\mathbf{HOD}$ là một mô hình trong, nên $\mathbf{L} \subseteq \mathbf{HOD}$ theo @thm:cstr-minimal. Nếu $\mathbf{V} = \mathbf{L}$ thì cả ba lớp bằng nhau. Các trường hợp khác cần phương pháp forcing, và ở đây ta chỉ phát biểu chúng.

- Có thể xảy ra $\mathbf{L} = \mathbf{HOD} \ne \mathbf{V}$. Có các mở rộng $\mathbf{L}[G]$ bằng một forcing thuần nhất mà trong đó $\mathbf{HOD}$ vẫn là $\mathbf{L}$ [@fuchshamkinsreitz2015]. Trong một mở rộng như vậy, không công thức nào với các số thứ tự có thể chọn ra một tập số thứ tự mới.
- Có thể xảy ra $\mathbf{L} \ne \mathbf{HOD} = \mathbf{V}$. Ta có thể ghi mỗi tập vào các giá trị của hàm $\kappa \mapsto 2^\kappa$, để nó có một tên từ các số thứ tự. Một chứng minh có trong [@fuchshamkinsreitz2015], và ý tưởng bắt nguồn từ [@mcaloon1971].

Vậy ZFC không quyết định được “$\mathbf{V} = \mathbf{HOD}$”. Lý thuyết ZF cùng với câu này chứng minh tiên đề chọn, và hàm $E$ còn cho một thứ tự tốt định nghĩa được của $\mathbf{V}$. Câu $\mathbf{V} = \mathbf{L}$ đúng trong $\mathbf{L}$. Câu $\mathbf{V} = \mathbf{HOD}$ có đúng trong $\mathbf{HOD}$ không? @exr:cstr-hod-hod hỏi chứng minh cho $\mathbf{L}$ hỏng ở đâu.

Mục 6.8 của cuốn này dùng ý tưởng của $\mathbf{HOD}$ ở một nơi mới. Ở đó các tập được gọi tên bằng các số thứ tự và bằng một số số thực mới, nhưng không phải tất cả, và tiên đề chọn sai trong mô hình mà chúng tạo thành.

::: check chk:cstr-hod
1. Vì sao mỗi số thực có một mô tả hữu hạn, như tập các số nguyên tố, thuộc $\mathbf{HOD}$?
2. Cho $x, y \in \mathrm{OD}$. Chỉ ra rằng $\{x, y\}$ và $x \cup y$ thuộc $\mathrm{OD}$. Có phải mỗi phần tử của $x$ thuộc $\mathrm{OD}$ không?
3. Sắp thứ tự các dãy $(2)$, $(0, 2)$, $(1, 1)$, $(2, 0)$ và $(0, 0, 1)$.
4. Vì sao chứng minh của @lem:cstr-od-meaning cho một định lý với mỗi công thức, mà không phải một định lý duy nhất?
:::
